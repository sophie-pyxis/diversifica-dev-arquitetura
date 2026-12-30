# ideia
## The limit is the definition, and the card is only one way of keeping it
Production engineering argued for twenty years about what makes a system "pull". Some said it was using cards. Others, producing only after the customer's order. Wallace Hopp and Mark Spearman, who taught the subject, grew tired of the confusion in their own classes and wrote a dry answer. A system is **pull** when it explicitly limits the amount of work that can be in progress. If there is no explicit limit it is **push**, even if it uses cards and works to order [@hopp2004].

The word that carries the weight is "explicitly". Every place has a limit: at some point the desk fills up, the manager takes fright and calls a halt. The authors note that this implicit limit is large and arrives late, when the quantity is already out of control [@hopp2004]. Agreeing the number beforehand is what changes things.

::: definicao Limit on work in progress, in this lesson
A whole number $w$, agreed beforehand, and a rule: while there are $w$ items started and not finished, no other starts. The rule has four parts. **What counts** (from which point to which point). **How many** ($w$). **Who authorises an exception**, and how many. **What a person does** when they cannot start anything.
:::

Without the first part, the limit has a back door, as on Omar's Friday. Without the third, it lasts until the first emergency. Without the fourth, it becomes a punishment for whoever finished early. The 2025 guide covers the first three: it defines work in progress as everything between start and finish, requires the quantity to be controlled and asks for accepted exceptions to be in writing [@guide2025].

The distinction also undoes a false opposition. Computer planning, the symbol of the push system, already had a version of the idea in 1970: controlling input by output, so that the queue would not grow. Hopp and Spearman cite it, and show that a planning program with a ceiling on open items becomes a pull system, while a card board with no ceiling is not one [@hopp2004]. The tool does not decide which side you are on. A spreadsheet with the sentence "six at most" pulls. An expensive board, with coloured columns and no number, pushes.

## Why control the quantity, if what you want is speed
Helena could try another way: accept at most four requests a week. That is control by the **rate** of entry. It looks equivalent and is not.

To get the rate right, you have to know the capacity, and nobody can see capacity. It depends on holidays, on badly written requests, on surprises. The number of open items, by contrast, is on the board and can be counted with a finger. Hopp and Spearman treat this difference as a central benefit of the limit: a system that controls quantity stands up much better to an error of adjustment [@hopp2004].

::: exemplo Two errors in the same team
The library team delivers, at best, 0.8 items a day: four people, five days of work per item.

**An error in the rate.** Somebody estimates badly and accepts 0.84 a day, 5% too many. That leaves 0.04 items a day over. In 250 working days, the pile has 10 more items. The following year, 20. Nothing stops it.

**An error in the limit.** Somebody sets 9 instead of 6, 50% too many. By the sum in the next part, the time per item goes from 8.2 to 11.3 days, and stops there. The error is ten times larger, and the damage has a ceiling.
:::

Practical advice follows. You do not need to get the limit right. You need to **have** one and correct it by looking. A team that spends two months arguing over whether the number is 5 or 7 has already lost more than the difference between them.

## One limit for everything, or one for each stage
The limit in this lesson applies to the whole board. Toyota's card applies to each pair of stages. The choice has names in the literature: a single limit, called CONWIP, and a limit per stage, the classic kanban.

Theory favours the first. With the same number of items, a line with no internal blocking delivers more, because a fast stage does not have to stop when its neighbour is full; and a result cited by Hopp and Spearman points to the single limit as the best structure when you want the most deliveries for a limited quantity [@hopp2004]. We simulated a line of three equal stages, with highly variable durations, to see how large the difference is. The numbers are this lesson's.

| Rule | Items in progress, on average | Deliveries per day | Days per item |
|---|---|---|---|
| At most 2 in each stage | 4.5 | 0.67 | 6.8 |
| At most 6 in total | 6.0 | 0.75 | 8.0 |
| At most 4 in total | 4.0 | 0.67 | 6.0 |

Compare the first row with the third. Deliveries are the same, and the single limit manages it with fewer items and fewer days.

Is the question settled, then? No. Stella Bachega, in a doctoral thesis at the Federal University of São Carlos, simulated a Brazilian factory in the motor industry under three systems. In the company's real case, the limit per stage and a mixture of the two did better than the single limit. When times varied more, the limit per stage left fewer items standing in between, and the single one had the worst result. With many bottlenecks, the order was reversed [@bachega2013, p. 150 and 154].

The two are compatible. The theoretical result assumes one measure, deliveries per item in progress, and a simplified line. The factory had several measures and another structure. For an office team, what decides is a less technical question: **can people work on more than one stage?** If everybody can, a single limit is smaller and clearer. If only Bianca reviews, her queue grows hidden inside the general limit, and the stage needs its own number. The case of the stage that rules the whole belongs to [aula:restricao].

## Four neighbours that are not the limit
- **Capacity.** How much the team can deliver. The limit does not raise it. It stops it being spent on switching and waiting.
- **Priority.** Which item comes first. The limit forces a choice, and does not say which to make. For that, see [aula:atrasocusto].
- **Item size.** A limit of 6 with month-long items is heavier than one of 12 with two-day items. Cutting items usually yields more than lowering the number.
- **The sprint goal.** Scrum limits what goes into a period. That is a limit by time, and nothing prevents all eight items of the period from being open on Wednesday.

## What the limit shows when it hurts
There is a second reason to limit, older than the sums. At Toyota, the stock between stages was compared to the water in a river, which covers the rocks. Lower the water a little and a rock appears: a machine that breaks down, a slow set-up, material that arrives wrong. Mend the rock and lower it again. The limit serves to discover problems, and only afterwards to go faster [@hopp2004].

Marvin Lieberman and Lieven Demeester tested the idea with data from 52 Japanese companies in the motor industry. On average, each 10% cut in stock was followed, about a year later, by a 1% rise in productivity. The average hides the most interesting part. In companies affiliated with Toyota, the effect came sooner. In close suppliers of Nissan, it did not appear [@lieberman1999].

The data fit the metaphor and correct it. Lowering the water mends no rock. Those who lowered it and mended nothing ended up with less water, and that was all. For the library team, the question after adopting a limit of 6 is: **what held the team up this week, and what changed because of it?** If nothing changes, the limit has become a mere nuisance.

# imagine
## What the twelve books show and what they hide
**Where it is right.** Reading twelve books in parallel gives a sense of progress in all of them. The day's reading is real. What is missing is the end, and only the end is of any use when somebody is waiting for the book to be returned.

**Where it misleads.** On the shelf, all twelve books are yours. Delaying one harms nobody. At work, each open item belongs to a person who is waiting, and the order in which you read decides who waits longest. The limit is also a decision about people.

**What it hides.** Switching books seems free. Readers know it is not: on coming back, you reread a page to remember who was who. That cost exists at work and is the subject of [aula:multitarefa]. The sums in this lesson leave it out on purpose. Even if switching cost nothing, opening too much would already be bad, and an argument that does not depend on that measure convinces more people.

There is also a case in which reading several at once is right. If one of the twelve is a two-thousand-page dictionary and the others are short stories, finishing the dictionary first makes eleven people wait for it. The section on the queue that moves elsewhere comes back to this point, with numbers.

# preveja
## Working in parallel does not even help the last one
Helena's intuition has a flaw that can be proved. She imagines a trade: the first ones take longer, and in return the last ones come out sooner. For one person working alone, there is no such return.

::: teorema Working in sequence never delays anybody
One person has $n$ items available from the start, with durations $p_1, \dots, p_n$, and alternates between them in any way. There is an order for doing them one at a time, to the end, in which **every** item finishes on the same day or earlier.
:::
::: demonstracao
Number the items in the order they finished under the alternating plan, and let $C_j$ be the moment when the $j$-th finished. By $C_j$, the person had completed items $1, \dots, j$. So they had worked on them for at least $p_1 + \dots + p_j$. Hence $C_j \ge p_1 + \dots + p_j$.

Now do them one at a time, in the same order. The $j$-th finishes at $p_1 + \dots + p_j$, which is at most $C_j$. This holds for every $j$.
:::

Two ten-day items show the size of the effect. Alternating one day on each, they finish on the 19th and 20th days. In sequence, on the 10th and the 20th. The second lost nothing. The first gained nine days. The example comes from Decio Coviello, Andrea Ichino and Nicola Persico, who use it to open a study of judges [@coviello2010, p. 2].

The theorem has three assumptions, and each one warns where it fails. One person: with several, anybody without an item of their own may stand idle. Everything available from the start: if something urgent arrives in the middle, interrupting may be worth it. And nothing gets blocked: a block changes everything, as the next part shows.

## In Milan, a lottery answered what opinion could not
Showing that teams with fewer open items deliver sooner does not prove that the limit causes the speed. Perhaps good teams do both. To tell them apart, somebody would have to draw lots for the amount of parallel work.

In the labour court of Milan, that almost happened. Cases are assigned by lottery. And a rule says that the first hearing must be held within 60 days. When the lottery happens to bring together many cases close to the 60 days, the judge is forced to open more cases at once, willing or not. Coviello and colleagues used that push, in six years of data, with 21 judges who received a full and comparable workload [@coviello2010, p. 3-6].

The result: opening ten fewer cases in the quarter, about 8%, shortened the average duration of the cases received by 8.6 days, or 3%. To achieve the same through effort would take about 15 more hearings a quarter [@coviello2010, p. 24].

The difference between people was enormous. With similar workloads, one took 398 days on average and another 178 [@coviello2010, p. 6].

::: limite What three per cent means
The effect is real, it was measured with a strong design, and it is **modest**. Anybody promising to halve lead times with a limit is talking about something else, usually about a team that was far beyond the point of saturation. The study covers one court, with one kind of case, and holds around the workload those people had. When the authors stop discounting effort, the effect shrinks and loses precision, because people who are given more work also try harder [@coviello2010, p. 26].
:::

## Why everybody opens too much, even knowing better
If finishing sooner is better for all, why does nobody do it? The same authors propose an explanation that accuses no one of being disorganised. Each party in a case presses for **their** case to move. Giving in to one of these pressures helps that person and slightly delays all the others, who are not in the room. Added up, the pressures lead to opening everything [@coviello2010, p. 2-3].

Economics has had a model for this since 1969. Pinhas Naor studied a queue in which each person decides whether to join, and showed that each one's sensible decision can lead to a queue longer than is best for the group; a charge at the entrance can correct it [@naor1969]. We redid the sum with round numbers.

One person serves one request a day on average, and 0.9 arrive a day, at random. Each finished request is worth, to whoever asked, the same as ten days of waiting. Anybody who arrives and finds fewer than ten ahead joins: they still come out better off. But each one who joins pushes back everybody who comes later, and that bill they do not see.

```svg alt="Curve of the collective gain by maximum queue size. It rises to 4 and then falls. A green dot marks 4 and a red one marks 10, lower down" legenda="At the green dot, the group gains the most. At the red one, each person arriving still thinks it is worth joining. The distance between the two is what an agreed limit can recover."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">What is best for each overshoots what is best for all</text><path d="M36 44V226H384" stroke="#94a3b8" stroke-width="2" fill="none"/><polyline points="60,115 84,86 108,77 132,76 156,79 180,83 204,88 228,94 252,101 276,107 300,113 324,120 348,126 372,132" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M132 76V226" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><circle cx="132" cy="76" r="7" fill="#34d399"/><text x="132" y="246" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4</text><path d="M276 107V226" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><circle cx="276" cy="107" r="7" fill="#fb8b8b"/><text x="276" y="246" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">10</text><text x="142" y="163.6" font-size="15" fill="#34d399" text-anchor="start">best for</text><text x="142" y="184.4" font-size="15" fill="#34d399" text-anchor="start">the group</text><text x="286" y="163.6" font-size="15" fill="#fb8b8b" text-anchor="start">each person</text><text x="286" y="184.4" font-size="15" fill="#fb8b8b" text-anchor="start">stops joining</text><text x="44" y="50" font-size="15" fill="#a9b7c6" text-anchor="start">group gain per day</text><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">maximum queue size</text><text x="200" y="290" font-size="15" fill="#e6edf3" text-anchor="middle">Joining does not charge for the wait it causes.</text></svg>
```

What is best for the group is to stop accepting at 4. There the joint gain is 5.8 a day. With everybody deciding for themselves, the queue goes up to 10 and the gain falls to 4.6. The 20% difference is nobody's fault in particular.

Notice the price of the limit of 4: 16% of requests find the door closed, against 5% in the other case. The collective gain is greater **and** more people hear a no. The two sentences have to be said together.

This is why asking for "discipline" tends to fail. A director's request is reasonable. The problem lies in the sum, and the sum is visible only to whoever looks after the board. A written limit relieves Yara of the weight of refusing in her own name: it is the agreement that says "not yet".

# rodar
## A formula that fits on a napkin and redoes the simulation
The first pass brought simulated numbers: with surprises, a limit of 4 delivers 552 items in a thousand days, and a limit of 6 delivers 733. Where do they come from? Each one can be predicted without drawing any lots.

Think of any given day. There are $w$ open items. Each is free with chance $p$ (here, 0.7) and blocked otherwise. The number of free items today, $N_w$, follows the binomial distribution. The $c$ people (here, 4) look after one free item each. So $\min(c, N_w)$ people work. If an item needs $s$ days of work on average (here, 5), deliveries per day are:

$$ X(w) = \frac{E[\min(c, N_w)]}{s} $$

And the time per item is the open quantity divided by the deliveries, $T(w) = w / X(w)$. That division is Little's law, proved in [aula:littleproc]; here it comes in as a tool.

| Limit | Deliveries in 1,000 days, by formula | In the first pass | Days per item, by formula | In the first pass |
|---|---|---|---|---|
| 4 | 560 | 552 | 7.1 | 7.2 |
| 6 | 732 | 733 | 8.2 | 8.1 |
| 8 | 786 | 784 | 10.2 | 10.2 |
| 16 | 800 | 830 | 20.0 | 19.2 |

The first three rows agree. The last does not: 830 is more than four people can manage, on average, with five-day items. We repeated the simulation with 300 draws. The average was 799, and the highest result, 831. The first pass showed **one** draw, and it was among the luckiest. The conclusion survives and becomes stronger: from 8 to 16, the expected gain is 14 items, and not 46.

::: limite A simulation is a sample
A single draw serves to understand the mechanism, and not to compare numbers that are close. With a limit of 6, the 300 draws fell between 695 and 762. When a report brings you a simulation, ask how many times it was repeated and what the range was.
:::

```svg alt="Chart with two curves. Deliveries rise until about limit 6 and go flat. Days per item are flat until 4 and then rise without stopping. A green band marks the stretch from 5 to 8" legenda="The solid line is deliveries in 1,000 days, from 140 to 800. The dashed one is days per item, from 7 to 20. Each has its own scale: compare the shapes. In the green band, one is still rising and the other has not taken off."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Past the knee, only the time goes up</text><rect x="142" y="44" width="62" height="166" fill="#1b3a30"/><path d="M40 40V210H384" stroke="#94a3b8" stroke-width="2" fill="none"/><polyline points="40,210 60,185 81,160 102,134 122,109 142,90 163,78 184,72 204,69 224,67 245,66 266,66 286,66 306,66 327,66 348,66 368,66" fill="none" stroke="#6aaeff" stroke-width="3.5"/><polyline points="60,159 81,159 102,159 122,159 142,156 163,151 184,144 204,137 224,128 245,120 266,111 286,102 306,93 327,84 348,75 368,66" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="8 4"/><text x="122.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="204.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="286.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="368.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="212" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">limit on open items</text><text x="318" y="58" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">deliveries</text><text x="318" y="134" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">days per item</text><text x="174" y="202" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">knee</text><text x="200" y="282" font-size="15" fill="#e6edf3" text-anchor="middle">Deliveries stop at 800; the time does not stop.</text><text x="200" y="304" font-size="15" fill="#a9b7c6" text-anchor="middle">4 people, 30% chance of a block</text></svg>
```

## The extra place is worth less each time, and this can be proved
The first pass asked you to compare each limit with the one before. There is a reason why the gain always shrinks.

::: teorema Diminishing returns of the limit
In the model above, place number $w+1$ adds to each day's deliveries
$$ X(w+1) - X(w) = \frac{p}{s}\, \Pr[N_w \le c-1], $$
and this addition never increases as $w$ grows.
:::
::: demonstracao
Add one item to the $w$. It changes the number of people working only when two things happen together: the new item is free, with chance $p$, and at least one person is spare, that is, $N_w \le c-1$. The two are independent. In that case one more person works, and yields $1/s$ of an item. Hence the formula.

Now, $N_{w+1}$ is $N_w$ plus a number that is 0 or 1. So $N_{w+1} \ge N_w$ always, and the chance that $N_{w+1} \le c-1$ is at most the chance that $N_w \le c-1$.
:::

The sentence in the proof is more useful than the formula. **One more item only helps on a day when it is free and somebody has nothing to do.** With 4 items and 4 people, that happens a lot, because something gets blocked almost every day. With 9, hardly ever.

```svg alt="Falling bars: the fourth place yields 140 deliveries, the fifth 106, the sixth 66, the seventh 36, the eighth 18, the ninth 8, the tenth 4 and the eleventh 2" legenda="Read each bar as a question: if I open only this one more place, how many deliveries do I gain in 1,000 days? The cost of each place is almost the same, one more item waiting. The gain shrinks fast."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Each new place yields less than the one before</text><rect x="22" y="59" width="34" height="147" rx="4" fill="#6aaeff"/><text x="39" y="53.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">140</text><text x="39" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="68" y="95" width="34" height="111" rx="4" fill="#6aaeff"/><text x="85" y="88.69999999999999" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">106</text><text x="85" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="114" y="137" width="34" height="69" rx="4" fill="#6aaeff"/><text x="131" y="130.7" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">66</text><text x="131" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><rect x="160" y="168" width="34" height="38" rx="4" fill="#33506f"/><text x="177" y="162.2" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">36</text><text x="177" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><rect x="206" y="187" width="34" height="19" rx="4" fill="#33506f"/><text x="223" y="181.1" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">18</text><text x="223" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><rect x="252" y="198" width="34" height="8" rx="4" fill="#33506f"/><text x="269" y="191.6" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8</text><text x="269" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><rect x="298" y="202" width="34" height="4" rx="4" fill="#33506f"/><text x="315" y="195.8" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="315" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><rect x="344" y="204" width="34" height="2" rx="4" fill="#33506f"/><text x="361" y="197.9" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="361" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">11</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">place opened on the board</text><text x="200" y="274" font-size="15" fill="#facc15" text-anchor="middle">extra deliveries in 1,000 days</text></svg>
```

On the other side of the scales, time per item never improves when more is opened. If each place yields at most what the one before yielded, the average deliveries per place, $X(w)/w$, can only stay level or fall. Time is its inverse.

## If everything gets blocked together, slack does not help
The model has a hidden assumption, and it is the most dangerous of all: each item gets blocked **on its own account**. That is why having two more items helps. When one stops, there is another.

Change the cause. On 30% of the days, the system that publishes the pages is down, and no item moves. The chance of any given item being blocked is still 30%. But now they all get blocked on the same day. Four people work on 70% of the days and nobody on the others. That is $0.7 \times 4/5 = 0.56$ deliveries a day, with a limit of 4, 6 or 16. The slack in places buys nothing. It only lengthens the time.

| Limit | Deliveries in 1,000 days, separate blocks | Deliveries in 1,000 days, common block |
|---|---|---|
| 4 | 560 | 560 |
| 6 | 732 | 560 |
| 16 | 800 | 560 |

Most teams live between the two columns. So the notes for week 1, in the plan further on, need a second question: **when two items get blocked on the same day, is it for the same reason?** If so, do not raise the limit. Go for the reason. Five items waiting for the same person are not five strokes of bad luck. They are one, counted five times.

## A low limit forgives a bad choice
So far, only averages. People who wait do not live through the average. They live through their own case, and what ruins trust is the forgotten one.

We repeated the model for 60,000 days, with three ways of choosing which free item to work on: the oldest, one drawn at random or the newest. Deliveries are the same in all three. So is the average time. What changes is the tail.

| Limit | Rule for choosing | Half finish within | 85% within | 99% within |
|---|---|---|---|---|
| 6 | oldest first | 8 days | 12 | 17 |
| 6 | newest first | 7 days | 13 | 26 |
| 16 | oldest first | 20 days | 24 | 30 |
| 16 | drawn at random | 19 days | 32 | 51 |
| 16 | newest first | 7 days | 17 | 164 |

Look at the last row. With 16 open, a team that lets itself be carried along by novelty delivers half of the items within a week. It looks splendid. One in a hundred takes more than five months. Nobody decided to forget it. It lost, every day, to something more recent. A report with the median would praise this team.

With a limit of 6, the same habit produces a worst case of 26 days. The old item cannot hide, because there are few ahead of it. This is a benefit of the limit that averages do not show: **it reduces the damage of choosing badly**. A mature team, which always looks after the oldest, gains less from the limit than a distracted one. Since hardly anybody thinks of themselves as distracted, it is worth measuring: look at the age of the oldest item before you conclude that you need no number.

## Choosing the number with a question about money or care
A place is worth it as long as what it yields exceeds what it costs. What it costs is one more item waiting, every day. It remains to compare the two in the same currency, and the currency can be waiting itself: **one extra delivery is worth how many days of an item standing still?**

| Open one more place | Extra deliveries per 1,000 days | Worth it if a delivery is worth more than |
|---|---|---|
| from 4 to 5 | 106 | 9 days of one open item |
| from 5 to 6 | 66 | 15 days |
| from 6 to 7 | 36 | 28 days |
| from 7 to 8 | 18 | 57 days |
| from 8 to 9 | 8 | 123 days |

For the library website, a finished page is worth perhaps two or three weeks of another one's waiting. The limit stays at 6. If each delivery were an operation that prevents loss of sight, the answer would be higher. If each open item took up a bed, it would be lower. The model chooses for nobody. It forces you to say out loud a preference that usually hides behind "the ideal is".

This is also the best argument against ready-made recipes. "Number of people plus one", "one and a half times the team": each of these rules has a chance of blocking and a value for waiting built into it. Yours are different.

## Four weeks to find your number
The plan is this lesson's. It works with paper.

1. **Count everything that has started and not finished (day 1).** Waits included. The number usually comes as a shock.
2. **Estimate the chance of a block (week 1).** Every day, at the same time, count how many items nobody could touch. Divide by the total. A week of notes gives a rough idea.
3. **Choose a starting point.** Look for the smallest $w$ at which, on most days, there is at least one free item per person. With 30% blocked and 4 people, 6 items give you 74% of the days. With 10%, 5 items give 92%.
4. **Do not cut all at once.** If 16 are open and the target is 6, stop opening until you get there. Giving back ten requests already started throws work away and annoys ten people.
5. **Note two numbers a week (weeks 2 to 4).** Items delivered, and days of the oldest item.
6. **Note every exception.** Who asked, why, who authorised it.
7. **Decide together (end of week 4).** If somebody had nothing to help with on many days, go up by one. If nobody did and the age is growing, go down by one. Change one number at a time.

::: experimento Redo the table with your own numbers
In a spreadsheet, the binomial distribution function gives $\Pr[N_w \le 3]$ directly. Put your team in $c$, your chance of being free in $p$ and the average work in $s$. Then compare the predicted time with what the board showed this month. If the real one is much longer, there is a queue the sum leaves out: a stage with a single person, items that turn out larger than people say, or people shared with another team.
:::

# linhas
## The limit does not make the queue vanish: it moves it
Here is the most serious objection to everything said so far, and Bento, from the library, would put it better than anybody. "Before, my request spent 18 days inside the board. Now it spends 8 inside and 10 outside. What did I gain?"

Sometimes, nothing. There is a case in which this can be proved.

::: teorema When the limit only changes the address of the wait
Suppose that requests enter the board in order of arrival, that the $c$ people take items in that same order, that each one carries theirs through to the end without switching and that nothing gets blocked. Then, for any limit $w \ge c$, the delivery date of each request is the same.
:::
::: demonstracao
With $w \ge c$, whenever a person becomes free, the next request in order of arrival is already on the board or can enter it at that instant, because there are at most $c - 1$ items in the hands of the others. So the moment when each request begins to be worked on depends only on the order of arrival, the durations and $c$. The limit does not appear. Since nobody interrupts, the finish does not depend on it either.
:::

The limit is not magic, then. What it changes is behaviour: it stops people from alternating between items. Where they were not alternating already, the gain lies elsewhere.

- **A request outside the board can still change.** Bento can correct the text, give up or let somebody else go first. Inside, each change undoes work.
- **Priority stays alive.** The order outside can be redone at no cost when an emergency arrives.
- **A defect shows up early.** Whoever finishes in a week finds out in a week that they misunderstood.
- **The promise becomes honest.** "You are 12th in line, and four come out a week" is a better answer than "we have started".

None of this happens if the queue outside is invisible. A limit without a public waiting list makes the team look faster and leaves Bento without an answer. **Publish both parts of the time**, outside and inside, with the same prominence.

## When alternating is right: very unequal sizes
We simulated the library's four people with requests arriving at random, 0.7 a day, and the rule of alternating every day. Nothing gets blocked. We measured the **total** time, from request to delivery.

```svg alt="Four bars. With similar requests, a limit of 4 gives 9.5 days and no limit 11.5. With very unequal requests, a limit of 4 gives 17 days and no limit 11.4" legenda="The dashed stretch is the wait before entering the board. Look at the whole bar, which is what the person who asked lives through. In the first pair, the limit helps a little. In the second, it does harm: one huge request keeps the small ones outside."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The limit moves the queue elsewhere</text><text x="14" y="52" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">requests of similar size</text><rect x="92" y="62" width="57" height="34" fill="#23303f" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><rect x="149" y="62" width="63" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="85" font-size="15" fill="#a9b7c6" text-anchor="end">limit 4</text><text x="216.7" y="85" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">9.5 days</text><rect x="92" y="104" width="145" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="127" font-size="15" fill="#a9b7c6" text-anchor="end">no limit</text><text x="241.9" y="127" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">11.5 days</text><text x="14" y="164" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">many small, a few huge</text><rect x="92" y="174" width="151" height="34" fill="#23303f" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><rect x="243" y="174" width="63" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="197" font-size="15" fill="#a9b7c6" text-anchor="end">limit 4</text><text x="311.2" y="197" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">17.0 days</text><rect x="92" y="216" width="144" height="34" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="86" y="239" font-size="15" fill="#a9b7c6" text-anchor="end">no limit</text><text x="240.64" y="239" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">11.4 days</text><rect x="70" y="266" width="20" height="14" fill="#23303f" stroke="#94a3b8" stroke-dasharray="4 3"/><text x="98" y="279" font-size="15" fill="#e6edf3" text-anchor="start">outside the board</text><rect x="230" y="266" width="20" height="14" fill="#173a30" stroke="#34d399"/><text x="258" y="279" font-size="15" fill="#e6edf3" text-anchor="start">inside the board</text></svg>
```

With requests of 2 to 8 days, a limit of 4 gives 9.5 days, and no limit, 11.5. The limit helps, by 17%. In another simulation, the requests had the same average of 5 days, but eight in every ten took 1 day and the others took 21. The result was reversed. A limit of 4 gives 17 days; no limit, 11.4.

The reason lies in the four large ones. When they fill the four places, a queue of one-day requests waits outside for three weeks. With no limit, the small ones come in, get their day and leave.

Queueing theory has known this for a long time. With one server and order of arrival, the average wait is proportional to $1 + c_s^2$, where $c_s^2$ measures how unequal the sizes are [@adan2015, p. 70]. Equal sizes give 1. Very unequal sizes multiply the wait, under the same load.

What to do about it, in order:

1. **Cut the large ones.** A 21-day request is almost always five deliveries. It is the remedy that improves everything at once.
2. **Reserve places by size.** Out of six places, at most three for items of more than a week. The small ones always have a way through.
3. **Only then raise the limit.**

Somebody who reads only that "limiting shortens lead time" applies the rule in an office that receives everything, makes the service worse and concludes that the method is no good. The rule was incomplete: it assumes similar sizes.

## When only one person reviews, the general limit fattens her queue
The model assumes that anybody can look after any item. Change one part. Three people write pages, three days each, with no blocks. Bianca reviews all of them, and a review takes a day and a half. The writers would produce one page a day. Bianca can manage two every three days.

The sum without chance is short. $2/3 \approx 0.67$ pages a day come out, whatever happens. To keep that pace, you need two items being written, on average, and one with Bianca: three. Anything beyond that can only be in one place, on her desk.

| General limit | Being written | With Bianca | Waiting for Bianca | Days per item |
|---|---|---|---|---|
| 3 | 2 | 1 | 0 | 4.5 |
| 6 | 2 | 1 | 3 | 9 |
| 9 | 2 | 1 | 6 | 13.5 |

The general limit worked, in the sense that nobody broke it, and the whole queue gathered at one point. Three consequences. The team looks at Bianca as though she were slow, when she is the only one. The writers look busy and are really feeding a pile. And lowering the limit from 9 to 6 shortens the time without changing deliveries, which leads somebody to think that the problem is over.

The remedy here is not the number. It is teaching a second person to review, taking away what Bianca does and somebody else could do, or changing what needs review. Until that happens, put a limit on her stage, say two waiting, so that the pile shows up on the writers' desks and the talk begins. The full argument about the stage that rules the others belongs to [aula:restricao].

## Those left outside: four possible doorkeepers
A limit creates a door, and every door has a criterion, written or not. When it is not written, it tends to be "whoever insists the most".

| Criterion | For | Against | Who loses |
|---|---|---|---|
| Order of arrival | Everybody understands and can check it | One huge request holds up the small ones | Whoever has an emergency and came later |
| One person decides | Takes in what does not fit a rule | Depends on who has access to that person | Whoever does not know them |
| Places per department | Each department settles its own quarrels | One's empty place is no use to another | The department that has grown |
| Payment, in money or points | Whoever asks feels the cost they cause | Whoever has more points goes first | Whoever already had less |

The fourth row is the way out that Naor's article studied, a charge at the entrance [@naor1969]. It is elegant, and it assumes that a point is worth the same to everybody. Between the library in the centre and the one in the furthest neighbourhood, it is not.

This lesson recommends a mixture. Places reserved for small requests, order of arrival within each kind, and one person entitled to a few exceptions in full view. At Boston airport, order of arrival was kept, and the team still checked, airline by airline, whether anybody was coming off worse [@simaiakis2011, p. 9]. Do the same every three months: sort by department the requests that waited longest, and ask whether the pattern can be defended.

## Counting is the hard part
Three questions decide whether the limit really exists.

**Does a blocked item count?** It does, as Omar's Friday showed. This lesson's sum adds a detail. With a 30% chance of a block, a limit of 6 **already allows for** about two stopped items. The number was worked out with the blocks inside it. Taking blocked items out of the count is using the slack twice.

**What if the block lasts for months?** The model assumes that each day is a new draw. A request waiting for a public tender is not like that: it holds its place until the end of the year. For these, the team may take the item off the board, on three conditions: tell whoever asked, write down what will bring it back, and count the removal as a withdrawal in the report. If giving back becomes a habit, the list of returned items is the new back door.

**Does work without a card count?** Duty rota, questions, meetings. Either it gets a fixed place, or the $c$ in the sum goes down. If one of the four people spends half their time answering calls, there are three and a half, and the limit should be thought out for three.

## Going from 16 down to 6 costs two and a half weeks of "not yet"
Hardly anybody starts with an empty board. The team has 16 open items and agrees on 6. What happens along the way?

If no new item comes in, the team has to finish ten. With a lot open, deliveries are at their maximum, 0.8 a day. That is $10 / 0.8 = 12.5$ working days without opening anything: two and a half weeks. Over that time, everything that arrives hears "not yet", including whatever came from the people in charge.

This is where most attempts die, and not for want of faith in the method. The cost comes all at the beginning, and the benefit afterwards. Whoever announces the limit without announcing those weeks is preparing their own defeat.

Three ways of getting across, with what each one charges:

- **Stop opening.** It is the quickest and the most visible. It works if somebody with authority tells everybody on the same day, with the end date.
- **One for two.** For every two items finished, one comes in. The journey doubles, to 25 days, and complaints go down.
- **Give back.** Take off the board those that have barely started. It is settled in an afternoon, throws away some work and breaks promises. It suits a case where many items were "started" only so that somebody could say yes.

In all three, write on the wall how many are left. Ten, nine, eight. It is the only time when a number that falls every day truly cheers a team.

## An exception costs everybody almost a day
The director asked for a seventh item "only this once". The table gives the price. From 6 to 7 open, the time per item goes from 8.2 to 9.1 days. For as long as the exception lasts, each person waiting for a page waits, on average, 0.9 of a day longer.

Put like that, the conversation changes. "We can't" sounds like ill will. "We can, and the other six will get theirs almost a day later; would you like me to tell them?" is information. Few emergencies stand up to that question, and those that do are the real ones.

The written rule needs four lines:

- who may authorise it, with a name and a deputy;
- how many a month, with the number in view;
- what it displaces: whether the item comes in **in place of** another or **on top of** the limit;
- when it will be reviewed. Three identical exceptions in a month are a kind of work the limit did not foresee.

The guide asks for accepted exceptions to be part of the definition of workflow [@guide2025]. That is the difference between an exception and a leak.

## What somebody does when they cannot start anything
This is the part that decides whether people will respect the number. Hélio has finished his item, the board is full, and four pairs of eyes notice that he is standing still. If the place treats that as laziness, tomorrow he will hold on to an almost finished item so as to have something to do.

Write the list **beforehand**, in order: unblock a stopped item; help to finish the oldest; review whatever is waiting for review; improve something that held the team up this month; study a part that only one person knows. The last yields the most and is the first to be forgotten: each person who learns another stage raises the chance that a free item meets a free person, which is exactly what the formula measures.

There is a theory behind this. Hopp and Spearman remind us that all variation ends up being absorbed by something: stock, time or capacity. Whoever lowers the stock without putting anything in its place pays in delay. When Toyota reduced its stock, it deliberately left a two-hour gap between shifts [@hopp2004]. People's slack, under a limit, plays that part. **It is the price of a short lead time, and not a waste to be removed.** A manager who wants a low limit and nobody idle is asking for two things that exclude each other.

# quebre
## Aircraft at the gate: a limit that worked, and why
At a busy airport, aircraft leave the gate, start their engines and queue for the runway. Beyond a certain number, more aircraft taxiing do not make a single extra one take off. They only burn fuel. It is the "doing" column with wings.

In 2010, a team from MIT and the United States aviation authority tested, in Boston, holding aircraft at the gate when the taxiways already had enough. Instead of a complicated rule, the tower received, every fifteen minutes, a suggestion of how many to release. Over eight congested periods, 247 flights waited at the gate, 4.3 minutes on average. The fuel saved was estimated at between 12 and 15 tonnes [@simaiakis2011, p. 1 and 8-10].

Four things in this case deserve copying.

- **The number was above the minimum.** The target was higher than the point at which the runway saturates, so that it would never be short of aircraft [@simaiakis2011, p. 1]. It is Yara's slack.
- **The wait went where it costs least.** At the gate, the engine is off.
- **Fairness was measured.** The team checked whether any airline was held more than the others. None was: each was held in proportion to its flights [@simaiakis2011, p. 9].
- **The limit acted only when there was a queue.** On quiet days, there was hardly any control.

The fuel saving was worked out from the time at the gate, and not measured in the tanks. And the authors of the trial are those of the method. The mechanism, though, was already in the airport's data before the experiment: the take-off curve rises and goes flat.

## One city switched its limits off for eight weeks
There is an even better case, because somebody **removed** the limit. In Minneapolis and Saint Paul, signals at motorway entrances release cars a few at a time. Many people thought they were only a nuisance. In 2000, the state legislature ordered all of them switched off to see what would happen. They stayed dark from 16 October to 8 December.

Without the signals, the wait at the entrance vanished: 2.3 minutes less per vehicle. And travel time on the motorway rose by 22%. At the peak, the motorway came to carry 14% **less**. Crashes went up by 26%, after allowing for the time of year. Travel time became almost twice as unpredictable [@cambridge2001, p. 9-2 to 9-5].

The figure of 14% teaches something that this lesson's model does not show. In the model, going past the point does not reduce deliveries; they stop growing. On the motorway, it **does**. Too many cars get in each other's way, and capacity falls. Teams have similar mechanisms: changes of context, conflicts between parts that change together, questions from those who wait. Where they exist, excess costs more than the table says.

The report also tells the other side. Fuel consumption **increased** with the signals, the only item on which they lost. And after the trial, more people wanted changes to the system: shorter waits and fewer hours of operation [@cambridge2001, p. 9-4 and 9-5]. The limit was good for the whole and hard on those left on the ramp. The recommendation was to create rules that took the wait at the entrance into account. It is the same conversation Helena needs to have with Bento.

## When the limit pushes the harm outside
Now a case in which everything looks the same and the result is serious. An emergency department has a number of beds. When it is full, nobody else gets in. It is a perfect limit, and the queue forms outside, in the ambulances.

The body that investigates patient safety in England followed the case of a woman taken unconscious to a hospital. The ambulance arrived at 11:46. The emergency department was full, and the first examination took place in the vehicle. The formal handover came at 15:07, three hours and twenty-one minutes later. The national standard asks for 15 minutes at most. That day, the line of ambulances reached six, and one person waited more than seven hours [@hssib2023].

While it waits, an ambulance does not serve the street. Crews told of hearing colleagues ask for help over the radio and being unable to go. One department's limit became another's lack of capacity, with people whom nobody in the hospital could see.

And the cause was at the other end of the building. Patients ready to leave had nowhere to go, for want of places in care outside the hospital; beds did not empty; the emergency department became a ward. The investigation asked for a response from the whole system, and not for more effort at the door [@hssib2023].

Three questions follow for any board. **What happens to those left outside?** If the harm of waiting outside is greater than that of waiting inside, the limit is in the wrong place. **Who pays?** If it is somebody who took no part in the agreement, a person is missing from the room. **What is holding up the exit?** When the next stage does not move, limiting the entrance protects the team and solves nothing.

## Brazil has one of these limits in law, and half its public works at a standstill
Brazil's Fiscal Responsibility Law says, in article 45, that the budget will include new projects only after those in progress have been adequately provided for and money has been set aside to maintain what already exists [@lrf2000]. It is Yara's rule, with the force of law, since 2000. What it lacks is a number: "adequately" is left to each year's budget guidelines law.

In April 2025, the Federal Court of Accounts counted 22,621 public works with federal money. Of these, 11,469 were at a standstill, half of them. Education and health made up 70% of the stoppages. The figure of most interest here is another: of the 5,505 works begun in the previous year, about 1,200 had already stopped [@tcu2025]. Starting was not being held back by the quantity of things left to finish.

A Senate news report carries the explanation of the researchers it interviewed, and it recalls Helena's Monday. Starting brings a plaque, a ceremony and authorship. Resuming brings legal cases, a design to redo and the completion of something somebody else promised [@senado2026]. It is what happens to those who like to say "we have started", on a scale of billions.

Beware of a hasty reading. The recorded causes are many: design faults, licences, abandonment by the contractor, lack of payment, town councils without technical staff. Fewer than half of the stopped works have the reason on record. The criterion for "stopped" varies with the body that reports it [@senado2026]. None of this proves that a limit would solve it. The case allows a smaller claim, and a useful one: **a rule with no number, no owner and no consequence limits nothing**, even when it is the law.

Apply it to your own board. Does the team's agreement have a number? Who says no? What happens when somebody starts anyway? If all three answers are vague, what you have is an article 45.

## The study that contradicts the promise
The first pass cited Dag Sjøberg. He analysed more than 8,000 items from five teams over four years. Fewer open items came with shorter lead times, as promised. More open items came with **more** productivity, contrary to the promise [@sjoberg2018].

This lesson's model says that this is no paradox. Go back to the table: from 4 to 8 open items, deliveries rise from 560 to 786, and days from 7.1 to 10.2. A team that works in that stretch and varies from month to month will show exactly both correlations. The finding would indicate that those teams were **before** the flat point, and not that the limit fails. That reading is ours, and the study's abstract does not test it.

There is another, equally possible: in months with more people or more energy, more gets started and more gets delivered. Then the open quantity is an effect, and not a cause. The author warns that productivity was measured with threats to validity, that data on quality were missing and that indicating an optimal limit there was difficult [@sjoberg2018].

What remains: "a lower limit, more deliveries" is false as a general rule. "A lower limit, a shorter time" is almost arithmetic. Whoever sells the two sentences together is selling one and a half.

Giulio Concas and colleagues took the other road and simulated software maintenance with data from a Microsoft project and a Chinese company. With a limit, the average time to complete requests fell [@concas2013]. The simulation shows that the mechanism is possible with realistic numbers. It does not show that real teams behave like the program.

## More than one each: how far it helps
The question about individuals has its own studies, and they agree on the shape of the curve.

Diwas KC followed physicians in an emergency department. The time to discharge a group of patients is U-shaped: looking after several at once helps at first, because a test runs while another patient is seen, and does harm beyond a certain point. Past it, fewer diagnoses are detected too, and more people come back within 24 hours [@kc2014].

Bogdan Vasilescu and colleagues analysed almost 1,200 people who program in open projects. Working on more projects in the same day came with more output, with diminishing returns, as long as the person did not go beyond four projects a week [@vasilescu2016]. Karina Kohl and Rafael Prikladnicki, from the Catholic University of Rio Grande do Sul, repeated the study with the first author in a Brazilian company, with 372 people. Concentrating on fewer projects and keeping a routine from one day to the next were still associated with more output. The effect of having more projects a day did not appear [@kohl2020, p. 5-6].

Anybody comparing the two should notice two differences that the authors themselves point out: the replication had about 3,000 weeks of data, against 78,000, and measured files touched, and not lines. The absence of an effect may be a lack of data. In both cases, output is a number taken from the repository, and people who produce more may be called to more projects.

What these curves say about the limit: the best number per person is usually greater than one, and small. "One thing at a time" is a useful exaggeration when somebody has nine. When somebody has two, and one of them is always waiting for a reply, it is bad advice.

## A low limit is pressure too
It remains to look at those who work under the limit. Kenneth Schultz and colleagues showed in a laboratory that people speed up when they see that they are the ones holding up the line. The effect was large enough to cancel all the loss that theory predicted for low stocks [@schultz1998].

Managers read that result as good news. Read it again: the system worked because each person, exposed, ran faster. That has a duration. Diwas KC and Christian Terwiesch found, in a hospital, the same impulse and its cost. With 10% more load, stays in cardiac surgery shortened by about 20%. After a prolonged period above normal, speed fell, and a 10% rise in that accumulated excess came with about 2% more mortality [@kc2009, p. 3 and 23].

The limit can go either way. It protects people when it stops work from being piled on them. It squeezes them when it exposes whoever is slow. Robert Conti and colleagues heard from 1,391 people at 21 British sites and concluded that lean production is not stressful by nature: the level of stress depends on the choices of those who design it [@conti2006].

For the library team, the choice fits in one sentence: when the column fills up, do people ask "what is blocking us?" or "who is blocking us?".

## How a limit dies
Gustavo Bagni gathered, in his dissertation, accounts of card systems that failed. One comes from a radiotherapy service. The limit was working, and so the following week's schedule looked empty. Doctors feared that the machine would stand idle, booked patients outside the system, and the queue between the scan and the treatment came back [@bagni2019, p. 88]. The success of the limit looked like a problem.

Other deaths are slower. In the six start-ups interviewed by the São Carlos study, none had a formal limit, only verbal agreements [@santos2022, p. 48]. A verbal agreement does not fail with a bang. It works loose.

| Sign | What it usually is | What to do |
|---|---|---|
| The number goes up at every squeeze | The limit follows the work, instead of the work following the limit | Freeze it for four weeks and note the exceptions |
| A column appears that "doesn't count" | A back door | Count from start to finish |
| Items get larger and larger | The limit counts items, so two are joined into one | Agree a maximum size |
| Nobody ever hits the limit | It is too high to say anything | Lower it until it hurts once a week |
| The board looks splendid and people who ask complain | The queue has moved elsewhere | Publish the wait outside |

## By Wednesday the limit had three holes, all from the same office
The sample room of a shoe factory builds the models that go to the trade fair. The scene is a composite and fictional, with invented numbers. Two models leave each day. Rosângela, who coordinates the room, announced a limit of 8 on the Friday. Ataliba, the sales director, answered the email with a thumbs up.

By Wednesday there are 11 models open. The three extra ones came from him, one at a time, through the door and not through the list. With 8 open and 2 leaving per day, a model spends about 4 days in the room. With 11, it spends 5.5. Vera, the pattern maker, asks the question everybody is keeping to themselves: "is the limit for everyone, or is it for us?".

### What was inside each hole
Rosângela did not go to his office with the sum. She went with a question: "what was at stake in each one?". The answers differ.

- **The first** was for a client who decides at the fair, nine days away. Ataliba had promised the model before the limit existed.
- **The second** was a favour to a long-standing agent, with no date at all.
- **The third** was "only a change of colour". A change of colour takes up the cutting table like any other model.

Ataliba is right about something too. Nobody asked him anything before setting the number. The thumb meant "seen", and Rosângela read "agreed". He lives on orders that arrive without warning, and his team's targets fall due at the end of the fair. She has something else to protect: last week she assured three smaller clients that their turn would not be swapped.

### Three possible answers
| Answer | What is gained | What is lost |
|---|---|---|
| Make all three and say nothing | Peace with the directors this week | The room learns that the number applies to people without an office |
| Refuse all three by the rule | Consistency | The fair client, and a rule Ataliba never accepted |
| Reserve 2 of the 8 slots for sales, for him to choose | He decides what goes in, without going over the total | The other areas are left with 6, and the privilege is now in writing |

She proposed the third, and asked him to announce it. Ataliba put the fair client in one slot and the colour in the other, and telephoned the agent. On Thursday he told the room: "I opened three without asking what I was pushing aside. My slots are two".

**The price.** Two slots with an owner may stand empty in a slow week, and the room cannot use them without asking. A buyer from another area asked, rightly, why sales has a reservation and she does not. The honest answer is that he has more power to break the limit, and that the reservation makes that power visible and countable. That may not be enough for her. The reservation will be reviewed after the fair.

### Why a hole from above costs more
Tony Simons used the name **behavioural integrity** for how far people see a match between what a manager says and what she does. In the article that proposed the idea, he argues that observers tend to explain a mismatch by character, "she is a fake", and not by the situation. He also proposes that, over time, the manager herself pays less attention to the mismatch [@simons2002, p. 14 and 28 of the manuscript]. These are propositions, not measurements. A later meta-analysis, led by the same author, found the match associated with trust, task performance and unprompted help [@simons2015]. We read its abstract. These are associations, and neither text is about work limits.

The theory gives Rosângela a reason to begin by asking. Vera already had the explanation by character ready. The visit turned up a promise older than the rule, a habit and a misunderstanding about the cutting table.

::: exercicio The exception came from the person who signed
Your team agreed on at most 12 open requests and finishes 3 per day. In the first week, the director who approved the limit added 3 more, saying each time "it is only this one". Write what you would say to her, in up to six sentences, and one sentence for the team.
:::
::: solucao
One version: "The three are in, and today there are 15 open. Each request has gone from about 4 days to about 5. I need to understand what each one protects, because the limit may have forgotten a kind of work. If any of them has an outside date, I will tell you what comes out so that it can go in. If this is going to happen again, I would rather reserve slots for you within the 12. Will you tell the team, or shall we tell them together?" To the team: "the director and I will decide by tomorrow what comes out; until then, nobody starts a sixteenth".

**Marking, from 0 to 5.** Brings the right sum, 4 and 5 days (1). Asks what is inside each request before judging (1). Offers a way out that fits the total (1). Asks the director herself to speak to the team (1). Neither exposes her in the message to the team nor pretends that nothing happened (1).
:::

**One step up.** A principal does not announce a limit before talking to whoever has the power to break it, and treats a thumb in an email as a sign of reading, not as an agreement. A director asks herself how many rules she has approved without noticing that they applied to her. The room did not measure what Ataliba said on Friday. It measured who came through the door on Monday.

## When not to use a limit
- **When waiting outside is more dangerous than waiting inside.** The case of the ambulances.
- **When sizes are very unequal and nobody can cut them.** First, places by size.
- **When there are people to spare.** If there is never a queue, the limit is a rule with no function, and rules with no function teach people to ignore rules.
- **When the team does not choose what it starts.** If requests come in by order from outside, the limit punishes those who do not decide. The agreement has to be made with whoever gives the orders.
- **In a real emergency.** During a flood, you start everything that saves somebody. Go back to the limit afterwards, on a set date.

# agora
## For Monday: the agreement on half a page
Filled in for the fictional library team. What protects the limit is the lines at the end.

| Clause | What we agreed |
|---|---|
| What counts | Every request between "somebody has started" and "the page is live", waits included |
| How many | 6, until 27 February |
| Maximum size | 8 days of work. Above that, we split it |
| Who chooses the next one | Helena, on Mondays and Thursdays, from the public list |
| Exception | Helena authorises; when she is away, Yara. Up to 2 a month. It comes in on top of the limit and leaves within 5 days |
| Item blocked for more than 10 days | Goes back to the list outside, with a message to whoever asked and the condition for its return |
| Whoever cannot start anything | 1. unblocks; 2. helps with the oldest; 3. reviews; 4. learns a new stage |
| What we publish every Friday | Delivered this week, age of the oldest, size of the queue outside, this month's exceptions |
| What we do not do | Count items per person |
| When we change the number | On 27 February, one at a time, with the figures on the table |

## The difficult conversations, in words
**With somebody who wants "only a start".** "I start today and deliver in three weeks, or I start on Thursday and deliver in two. Which would you prefer?" The figures are your team's; the question serves any team.

**With a manager who sees somebody without an item.** "She is free because we left that slack on purpose. It is what gets the urgent page out in two days."

**With somebody who heard "not yet".** "Your request is fourth in line, and four come out a week. If anything changes, I will tell you. If the text changes, send it now, while nobody has started."

**With yourself, when the team is under threat.** No limit makes up for too few people. If the queue outside grows every month, demand is greater than capacity, and the only honest function of the limit is to make that visible to whoever can hire, cut or refuse.

## Exercises
::: exercicio 1. Basic: how many are open?
A board shows: to do 9, doing 3, waiting for a reply 4, in test 2, ready to publish 1, published 30. The limit is 8 and runs from the start of the work until publication. Can another be pulled? Who decides the next step?
:::
::: solucao
Doing, waiting, in test and ready to publish all count: $3 + 4 + 2 + 1 = 10$. The limit has been passed by 2, and nothing should be pulled. "To do" stays out because nobody has started it, and "published" because it has finished.

The next step belongs not to whoever pulls but to whoever finishes: publishing what is ready is the cheapest and opens a place today; then chasing the four replies. Even so, 9 remain. The agreement ought to say how the team got to 10.
:::

::: exercicio 2. Basic: the order that delays nobody
One person has three requests, A of 4 days, B of 2 and C of 6, and alternates one day on each, in the order A, B, C. Work out when each finishes. Then do them in sequence, in the order they finished, and compare.
:::
::: solucao
Alternating: day 1 A, 2 B, 3 C, 4 A, 5 B (B finishes on 5), 6 C, 7 A, 8 C, 9 A (A finishes on 9), 10 C, 11 C, 12 C (C finishes on 12). Average: $26/3 \approx 8.7$ days.

In sequence B, A, C: 2, 6 and 12. Average: $20/3 \approx 6.7$. B gained 3 days, A gained 3, C lost nothing. It is the theorem in action. Doing A first would give 4, 6 and 12: still better than alternating, and worse than starting with the smallest.
:::

::: exercicio 3. Intermediate: the price of the exception
The team works with a limit of 7 and has, on average, one permanent exception: there is always an eighth item. Use the lesson's table to say how many deliveries that brings per thousand days and how much longer each item waits. Write the sentence for whoever asks for the exception.
:::
::: solucao
From 7 to 8, deliveries rise from 768 to 786: 18 in a thousand days, less than one every 50 days. Time goes from $7/0.768 \approx 9.1$ to $8/0.786 \approx 10.2$ days: 1.1 days longer for each item.

"We can keep this exception. It adds one delivery every two months, more or less, and delays all the others by a day. If this subject is always going to be here, let us give it one of the seven places."
:::

::: exercicio 4. Intermediate: another team, another number
Three people, items of 4 days of work, a 20% chance of each item being blocked on a given day. Work out deliveries per day for limits of 3, 4 and 5 and the days per item. Which would you choose if a delivery were worth 12 days of one item's waiting?
:::
::: solucao
With $p = 0.8$, $c = 3$ and $s = 4$:

- $w = 3$: $E[N] = 2.4$; deliveries $2.4/4 = 0.60$ a day; time $3/0.60 = 5.0$ days.
- $w = 4$: the gain is $\frac{0.8}{4}\Pr[N_3 \le 2] = 0.2 \cdot (1 - 0.512) = 0.0976$; deliveries 0.698; time 5.7 days.
- $w = 5$: the gain is $0.2 \cdot \Pr[N_4 \le 2] = 0.2 \cdot 0.1808 \approx 0.0362$; deliveries 0.734; time 6.8 days.

The fourth place is worth it if a delivery is worth more than $1/0.0976 \approx 10$ days of waiting; the fifth, if it is worth more than $1/0.0362 \approx 28$. With 12, choose 4. Extra marks for saying that the answer changes with the chance of a block, and that measuring that chance is worth more than arguing over the number.
:::

::: exercicio 5. Advanced: prove that time does not improve
In the lesson's model, prove that $T(w) = w/X(w)$ never decreases as $w$ increases.
:::
::: solucao
Let $g_i = X(i) - X(i-1)$, with $X(0) = 0$. By the theorem on diminishing returns, $g_1 \ge g_2 \ge \dots$. So $X(w) = g_1 + \dots + g_w$, and $X(w)/w$ is the average of the first $w$ terms.

Adding $g_{w+1}$, which is less than or equal to all the earlier ones and therefore to their average, does not raise the average: $X(w+1)/(w+1) \le X(w)/w$. Inverting both sides, which are positive, $T(w+1) \ge T(w)$.

The argument uses only diminishing returns. It holds for any team in which the extra place never yields more than the one before, with or without the binomial distribution.
:::

::: exercicio 6. Advanced: why what is best for each goes past the point
In the lesson's queue model, somebody who arrives joins if there are fewer than 10 ahead. Explain, without formulas, why that number does not depend on how many people arrive a day, and why what is best for the group does. What does this say about asking for "common sense" when demand is high?
:::
::: solucao
Somebody who arrives compares what they gain with how long **they** will wait. That depends on the length of the queue ahead and on the speed of service. How many come afterwards does not affect them, because those are behind.

The group pays for the wait that each entry causes to those who come later. The more people arrive, the more of them suffer that delay, and the lower the limit should be: in our sum, it falls from 5 to 3 when demand goes from 0.5 to 1.2 a day, while the individual one stays at 10.

Each person's common sense does not change exactly when the group's should become stricter. That is why the limit has to be agreed in calm times, and written down.
:::

::: exercicio 7. Advanced: criticise the promise
A course advertises: "Limit work in progress and increase productivity. A study of 8,000 items proves the relationship between WIP and performance". Write a criticism in up to ten lines, with what the study found, an explanation compatible with it and what you would accept saying instead.
:::
::: solucao
The study found a relationship, and the one with productivity has the opposite sign to the advertisement: more open items came with more productivity. The relationship with lead time has the promised sign, but is partly arithmetic.

One compatible explanation: the teams were in the stretch where an extra place still yields something. Another: better months produce more starts and more deliveries. Correlation in five teams of one company does not tell the two apart.

Instead, I would say: "a limit usually shortens the time of each item. Whether it will raise or lower deliveries depends on where the team is today, and you find that out by measuring both numbers for a few weeks". The sentence sells less. The study's author asks for replication in other settings, and the advertisement says "proves".
:::

::: exercicio 8. Qualifying level: the limit that improved everything except the queue
**The case, fictional.** The projects department of an energy cooperative analyses requests to connect solar panels. It has 8 analysts. In January it adopted a limit of 10, counted from the start of the analysis to the decision. The data, before and after six months:

- days inside the board: from 34 to 12;
- decisions a month: from 41 to 40;
- new requests a month: from 40 to 46;
- queue before the board: from 15 to 58 requests; nobody published it;
- 70% of the requests are houses, with 1 to 2 days of analysis; 30% are shops and factories, with 10 to 25 days;
- entry to the board is in order of arrival;
- exceptions: 31 in six months, all authorised by the president's office;
- only 2 of the 8 analysts sign decisions for factories;
- the staff survey shows less tiredness;
- complaints from residents have doubled.

The president's office wants to present the result, "lead time down 65%", at a conference. The ombudsman's office wants to abolish the limit. Write an opinion of up to two pages.
:::
::: solucao
**What happened, as far as the data allow.** Time inside the board fell by 65%, and the sentence is true. The time of those who ask has probably gone up. With 58 in the queue and 40 decisions a month, somebody arriving today waits about a month and a half before getting in, against some 11 days in January. Adding outside and inside: from nearly 45 days to about 55. It is a rough estimate, and it already advises against taking the inside number to a conference.

The limit did not cause the growth of the queue. Demand rose by 15%, and deliveries stayed level. With 46 coming in and 40 going out, the queue grows by 6 a month under any limit. The president's office rewards the wrong part, and the ombudsman's blames the same one.

**What the limit may be making worse.** The mixture of sizes. With entry in order of arrival and only 10 places, a few factory cases occupy the board and keep one-day houses outside. It is the case in which limiting increases the total time. The two signatures for factories make it worse: those items stay longer in each place.

**What the data do not say.** Whether the fall in tiredness comes from the limit. How much the 31 exceptions displaced. Whether the complaints come from the longer wait or from the silence about it. The initial size of the queue, which nobody published, may be an underestimate.

**Recommendation.** (1) Publish the queue outside, with position and likely date, this week. (2) Divide the places: six for houses and four for the large ones, to begin with. (3) Prepare two more analysts to sign for factories. (4) Exceptions: two a month at most, with whoever is displaced told about it. (5) Take to the president's office the sum that matters: six decisions a month are missing, and no limit produces them. Review in eight weeks.

**Another answer you can defend.** Take the houses off the board and deal with them in one joint session a week, with the limit only for the large ones. It is quicker to do, and runs the risk of the session being cancelled in the first difficult week.

**What would change the opinion.** If total time by kind showed houses getting in within a few days, the mixture would not be the problem. If demand went back to 40, the queue would stop growing, and the debt of 58 could be paid with a one-off effort with an end date.

**How to mark it.** Two marks for adding outside and inside; two for noticing that more comes in than goes out; two for linking sizes to order of arrival; one for the two signatures; one for dealing with the exceptions without accusing the president's office; two for proposing something reversible, with a date. Anyone who defends the conference with the 65% figure, unqualified, does not pass. Anyone who says to abolish the limit without explaining what would happen to the 34 days gets three at most.
:::

## A research project that fits in one semester
**Question.** At which point of the curve do teams work: before or after the flat stretch?

**Method.** Twelve teams that already record the start and finish of each item. For four months, every fortnight, each one's limit goes up or down by one, at random, around its usual value. The team knows the limit for the fortnight, and not the next one.

**Data.** Deliveries per fortnight, time of each item, free items per day in a sample of days, estimated size of each item before it starts, queue outside.

**Analysis.** For each team, the effect of one more place on deliveries and on time. Compare it with what the formula predicts from the measured chance of a block. The question is not whether the effect is zero, but whether the prediction gets the sign and the order of magnitude right.

**Threats to validity.** The effect of one fortnight invades the next, because items cross the change; discard the first days. One place changes little: twelve teams may be too few to see the effect on deliveries, and that should be worked out beforehand. And touching the number draws attention to it, which by itself may change behaviour.

**Ethics.** No results per person. Any team may go back to its own number on the day it wishes.

# lembrar
## What is in dispute today
::: debate Does the limit work through mathematics or through behaviour?
Hopp and Spearman give an explanation from flow: beyond a point, more work only lengthens the time, and an explicit ceiling stops you going past it [@hopp2004]. Schultz and colleagues show something else in a laboratory: with little stock, people change speed, and assuming that they are independent gets the prediction wrong [@schultz1998]. The Milan study adds a third: the limit resists pressures that each person, alone, cannot refuse [@coviello2010].

The difference matters when it comes to copying. If it is mathematics, it works even with people who do not believe in it. If it is behaviour, it depends on how people experience it. If it is resistance to pressure, it works only when somebody with power upholds the "not yet". This lesson's position is that lead time is mainly mathematics, the quantity delivered is mainly behaviour, and the survival of the limit is mainly power. No study we found separates the three.
:::

::: debate A number for the team or a number for each person?
The studies of individuals, in the emergency department and in code, find an individual maximum [@kc2014; @vasilescu2016]. This lesson's model is collective and treats people as interchangeable.

A limit per person protects those who find it hard to refuse. It has two costs: it hides help, because finishing a colleague's item opens no place for me, and it invites counting items per person. A team limit favours helping, and lets somebody end up with five without the board showing it. One way out is to have the team's limit on the wall and the individual one only as a question in a private talk: "how many things are with you right now?".
:::

::: debate Is slack waste?
One tradition sees an idle person as a loss. Hopp and Spearman's reading is the opposite: variation will be absorbed by stock, by time or by capacity, and all you choose is which [@hopp2004]. Whoever cuts people's slack does not remove the loss. They transfer it to those who wait, who appear in no cost spreadsheet.
:::

## Open problems, and how to investigate them
::: aberto Is there a limit that serves as a starting point for knowledge teams?
The study of five teams finds it difficult to indicate an optimal value and asks for replication in other settings, with measures of quality [@sjoberg2018]. The Brazilian synthesis finds flow among Kanban's best supported benefits, without saying which limit produces it [@santos2018].

*How to investigate:* the experiment in the earlier part, with the chance of a block measured in each team. *Threat:* item size changes along with the limit, and confuses everything.
:::

::: aberto What happens to those left outside?
Most of the measures we read begin when the work begins. The case of the ambulances shows that the harm may live before that [@hssib2023].

*How to investigate:* follow requests from the first contact, in organisations that adopt the limit on different dates, and record withdrawals as well. *Threat:* people who give up appear in no system. Somebody will have to look for them.
:::

::: aberto What is the limit when programs start work by themselves?
Language agents open tasks in seconds. A 2026 report describes a board for them on which the function of the limit falls to a planner, the only one that can mark a task as ready to start [@hunt2026, p. 2]. The authors work at the company that makes the system, and the choice is not compared with others.

Our inference, from the model: if producing has become cheap and **reviewing** still belongs to people, the $c$ in the formula is the number of reviewers, and not of agents. Ten agents and one reviewer are a team of one person with a great deal open. *How to investigate:* vary at random how many tasks the agents may have waiting for review, and measure time until use, defects found later and the reviewers' tiredness. *Threat:* the technology changes within months, and the result has to be about the human stage.
:::

## What would make this lesson change its conclusion
- **"Start near the number of people, with slack."** It would fall if, in teams drawn at random, limits twice as high gave the same total time, outside and inside, and more deliveries.
- **"Blocked items count."** It would fall if leaving them out did not make the number of blocked items grow.
- **"Slack buys time."** It would fall if teams with everybody busy all the time delivered equally fast. Queueing theory says no. A well-gathered set of data would have the last word.
- **"Publish the queue outside."** It would fall if publishing raised the pressure for exceptions to the point of destroying the limit. It is possible, and worth watching.

## What to take into an interview or a meeting
If somebody asks "what is the ideal limit?", give back three questions: how many people can take on any item? On an ordinary day, what share of the items is blocked? What does one more day cost those who wait? With the three answers, the number comes out in five minutes. Without them, any number is a guess.
