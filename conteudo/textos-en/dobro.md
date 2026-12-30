# ideia
## "Volume" is a singular word for several things that grow at different speeds
In the first pass, doubling the volume doubled the use of Caetano's four pieces. That held because the case was built that way: one kind of request, and every request going through each piece once. Outside the exercise, the first question is a different one. **What exactly doubles?**

To work on it, this part of the lesson changes sector. The Cajueiro laboratory network is fictional, and all its numbers are invented. It receives 3,000 test orders a day and is about to buy a competitor that receives another 3,000. In the selection for a principal architect, the panel hands Ondina a sheet and says: "in six months, the volume doubles. What do you do?".

The total does double. The parts do not. Cajueiro handles 150 biopsies a day; the competitor handles 400. Cajueiro gets a quarter of its orders between seven and eight in the morning, when people arrive without breakfast. The competitor collects samples at workplaces, all day long, and only a tenth falls in that hour. One announcement produces four growths.

| Piece | What it feels | Today | After the purchase | Grows |
|---|---|---|---|---|
| Front desk system | orders in the busiest hour | 750 | 1,050 | 1.4 times |
| Analysers | routine tests per day | 2,850 | 5,450 | 1.9 times |
| Night job sent to the insurers | hours of processing | 3.2 h | 11.2 h | 3.5 times |
| Signature on the report | biopsies per day | 150 | 550 | 3.7 times |

::: definicao Volume, unit of load and limiting piece
The **volume** is the number in the announcement. The **unit of load** is whatever uses up a piece: an order in the busiest hour, a row written, a pair compared, a slide read. The **use** is the load divided by the capacity, in the same unit and over the same period. The **limiting piece** is the one with the highest use *after* the growth, and it may not be the one with the highest use today.
:::

The sentence for the panel comes out of that definition: "the total doubles; I will look at what each piece feels". It takes five seconds and already separates you from anyone who starts by drawing servers.

## Four ways to grow, and only one of them is the straight line
When the volume is multiplied by two, the load on a piece can do four things.

1. **Double along with it.** One more test keeps the analyser busy for one more minute. This is the straight line, and the hardest to find in pure form.
2. **Grow less.** The new peak falls at another hour, or the result was already stored, or the work comes in batches.
3. **Grow more, because of the shape of the work.** The night job looks for repeated orders by comparing each one with all the others in the batch. With twice the orders, there are four times the pairs.
4. **Grow more, because of the mix.** Twice the total with three times the expensive part. Nobody lied when they said "it doubled".

The third way has a short sum. If a batch has $n$ items, the number of pairs is $n(n-1)/2$. For 3,000 orders that is 4,498,500; for 6,000 it is 17,997,000. The ratio is 4.0006, and it gets closer to 4 as the batch grows. The result is worth memorising: **whatever is compared with everything quadruples when the volume doubles**. Meetings between teams, reconciliation without a key and searching for duplicates without an index all live here.

What happens when you double the *machines*, with the contention and the conversation between them, is another sum, and all of it is in [aula:escalar].

## The wrong unit has already misled serious people, across 574,000 reports
The difference between "cases" and "work" sounds like a teacher's invention. It has been measured. Michael Bonert and colleagues gathered 574,093 reports from a hospital laboratory in Hamilton, Canada, from 2011 to 2019 [@bonert2021].

The number of cases a year **fell** by 6%, from 66,056 to 61,962. The number of tissue blocks **rose** by 20%. Units of work, in a Canadian system that weighs complexity, rose by 23%. The pathology team went from 30.42 to 30.77 full-time people: 1% more. Divide the units by the team and you find 22% more work per person. That last sum is the lesson's.

Anyone running the hospital by the number of cases saw a fall and could conclude there was room to spare. The authors say plainly that case counts and billing mislead, because the mix changed and each case became more complex [@bonert2021].

::: limite What this study does not prove
It is one laboratory, in one country, with a system of weights designed by pathology bodies. The authors themselves estimate coding errors and incomplete records. And nobody measured how tired people were: what was measured is what came out in writing. Take the idea of checking the unit, and not the figure of 23%.
:::

## Doubling is a date, and not a size
"It doubles in six months" carries two numbers: the factor and the deadline. The factor decides **which** piece fills up. The deadline decides **when**, and that is where almost everyone gets lost.

Suppose growth that multiplies at the same pace every month, and call $T$ the time the volume takes to double. A piece with use $u$ today reaches the limit $L$ at time

$$ t = T \log_2 \frac{L}{u} $$

::: demonstracao
After a time $t$, the use is $u \cdot 2^{t/T}$, because it doubles every period $T$. We want $u \cdot 2^{t/T} = L$. Dividing by $u$ and taking the logarithm in base 2, $t/T = \log_2(L/u)$. Multiply by $T$.
:::

Caetano's database is at 60%, and $T$ is six months. It reaches 100% in 4.4 months, and the 80% of the short solution in 2.5 months. "We have six months" was the date of the doubling, and it was never the date of the problem.

The formula has a case that fits in your memory: **at 50% you have a whole period; at 70% you have half of one**. The logarithm of 2 in base 2 is 1, and that of $1/0{.}7$ is 0.51.

## What stays with the neighbouring lessons
This lesson looks after one panel question: news of a doubling arrives, and you have to find the piece, the date and the missing data, in front of people with different interests. Reworking a whole plan when something changes in the room belongs to [aula:desafio]. Cutting belongs to [aula:corte20], and the new requirement to [aula:regranova]. The law that links queue, time and arrivals is in [aula:little]. The bottleneck that already exists, and what to do with it, is in [aula:restricao]. The growth caused by a migration is in [aula:capacidademig], and estimating with no data at all is in [aula:ordemgrandeza].

And when the panel goes beyond your answers, the way is that of [aula:aprofundar] and [aula:naosei].

# imagine
## The theatre is right about the door and hides who controls the box office
The theatre comparison gets two things right. The narrow door decides, and a new carpet in the foyer helps nobody. The year's average also says nothing about the ten minutes before the show.

It misleads in one. A door has a fixed width, and people are more or less the same width. In the Cajueiro laboratories, the new "audience" brings more wheelchairs, more pushchairs and more instruments. The same count, a different passage. That is the mix, which the picture of the theatre does not show.

And it hides the cheapest choice. The theatre can open its doors half an hour earlier, sell half the seats for another show or announce that the balcony enters from the back street. None of that widens the door. All of it changes the **arrivals**. People who design systems tend to forget that arrivals are also a decision, taken by someone else, in another room: whoever sells, whoever sets the date of the promotion, whoever picks payday. That person is hardly ever invited to the conversation about capacity.

# preveja
## We expect the doubling to take its time
Ask someone to imagine a volume that doubles every six months and to say how large it will be in three years. The answer is 64 times. Hardly anyone gets close.

Martin Schonger and Daniela Sele tested this with 459 students from non-technical fields in Switzerland, in March 2020. The scenario was a disease with 974 cases that would reach about 1 million in 30 days. People were randomly assigned to read the same fact in different ways [@schonger2020].

| How the fact was told and asked | Who underestimated | Middle answer |
|---|---|---|
| "It grows 26% a day. How many cases in 30 days?" | 90% | 15,000 |
| "It doubles every 3 days. How many cases in 30 days?" | 67% | 256,000 |
| "It grows 26% a day. In how many days does it reach 1 million?" | 42% | 30 days |
| "It doubles every 3 days. In how many days does it reach 1 million?" | 21% | 30 days |

The curve is the same in all four rows. In the bottom two, the middle answer is the right one. The first misses by a factor of 67.

Notice what this does for your answer to the panel. "We will have 4 billion rows" invites the mistake. **"It doubles every six months, and we hit the limit in April"** uses both good sides of the table: the doubling time and the date. It is the formula from the previous part, said aloud.

::: limite A virus, and not servers
The participants were students, the question was about contagion and there was no reward for being right. The study compares ways of telling, and the step to the capacity of systems is this lesson's. The direction of the error, though, has been appearing for decades in different settings: the review that opens the article cites more than ten studies.
:::

## It can also be corrected in one sentence, according to three studies done in the heat of the moment
Joris Lammers and colleagues found the same underestimate in the United States, in the second half of March 2020. People estimating the cases of the previous five days drew something close to a straight line, and got the growth wrong by 45.7%, on the low side [@lammers2020].

They then tested two repairs. One was a three-sentence warning about the mistake. The other asked for the estimate in steps: how many in three days' time, then in six, then in nine. Both reduced the error. The authors acknowledge that this goes against much of the earlier literature, in which teaching helped little, and offer an explanation: the subject was in every newspaper [@lammers2020].

Use the steps on the whiteboard. Instead of writing "2^6 = 64", write the sequence: 2, 4, 8, 16, 32, 64. The room follows, and the shock comes at the fourth number.

## We expect yesterday's pace to be tomorrow's
Pix, Brazil's instant payment system, is a good example, because the data is public. In November 2021 there were 1.23 billion transactions; in November 2026, 8.02 billion [@bcb2026]. The right-hand column is the lesson's own sum: how long the volume would take to double if that year's pace went on.

| November of | Transactions | Grew in a year | Would double in |
|---|---|---|---|
| 2022 | 2.50 billion | 104% | 12 months |
| 2023 | 4.21 billion | 69% | 16 months |
| 2024 | 5.79 billion | 38% | 26 months |
| 2025 | 7.16 billion | 24% | 39 months |
| 2026 | 8.02 billion | 12% | 74 months |

Whoever heard "Pix doubles every year" in 2022 heard something true. Whoever repeated it in 2025 was wrong by a factor of three on the deadline, with the same conviction. And growth never stopped: in 2026 the system gained more transactions a month than the whole of Pix had in mid-2021. **The percentage falls while the increase stays large.** That is why a doubling time needs a date, as milk needs a use-by.

## We expect people who know the business to get their own growth right
Nicholas Bloom, Mihai Codreanu and Robert Fletcher asked 7,463 entrepreneurs in the United States to forecast their own company's sales over the next three months, with a reward for accuracy, and checked against the payment system's data. Only 13% came within 10% of the real figure. Repeating the previous quarter's sales would have been right 15% of the time [@bloom2022, p. 1 and 3].

The most useful detail is the **kind** of error. Of the total error, 92.7% was noise, up and down, and 7.3% was optimism. Paying more for accuracy reduced the optimism and left the noise alone. Showing people their own past numbers reduced the noise [@bloom2022, p. 1 and 4]. Before that help, only a third could say how much they had sold.

Another team, with nearly a thousand firms in Utah, found an optimism that looks small and is not: 5% above reality for the next month. Compounded over a year, that is 80%. Showing people their past errors did not fix it, because they began to blame outside factors [@yang2022, p. 2-3].

The two studies agree on something that serves you in the room: **whoever says "it doubles" may be wrong in good faith, in either direction**. The right question is "how much was it over the last three quarters?", and it accuses nobody.

## We expect the peak to grow like the total
In March 2020, millions of people began working and studying at home within a few days. Anja Feldmann and colleagues measured the traffic at one provider and at three exchange points in Europe and the United States. The volume rose by more than 20% in weeks. The network held, and the reason is in the article's abstract: most of the increase fell **outside** the traditional peak hour [@feldmann2020, p. 1-3]. Working days began to look like weekends.

In the same study, in the same months, the share of conferencing and remote-work tools grew by more than 200%, and the traffic of a university network fell by up to 55% [@feldmann2020, p. 3]. One event, three directions. Anyone sizing everything by "the internet grew 20%" would have bought where there was room and run short on the meeting tool.

The opposite also exists, and the short lesson has already warned you: a payday can double the total and triple the peak. Total and peak are two numbers. Ask for both.

## We expect slowness to warn us in advance
With a single server and random arrivals, the delay is multiplied by 2.5 between 50% and 80% of use, and by another 5 between 80% and 96%. Anyone watching the delay alone sees a calm line for months and a cliff in three weeks. Use, measured at the peak, runs ahead. The shape of that curve and the proofs are in [aula:little]. What matters to us is the consequence for what you say: do not promise that "we will notice".

# rodar
## Twelve minutes at Cajueiro: the panel expects a server, and the sum points to a person
There are three assessors in the room. Quirina runs technology. Baltazar runs operations. Leôncio led the purchase of the competitor, and the sentence "the volume doubles" was his. Ondina is the candidate. The panel, the company and the numbers are fictional.

**Baltazar:** "The volume doubles in six months. What do you do?"

**Ondina:** "First, a question. What doubles: orders per day, orders in the busiest hour or work?" *She drew nothing. The question offers three possible answers, which helps anyone who had not thought about it.*

**Leôncio:** "Orders. There are 3,000 of theirs and 3,000 of ours."

**Ondina:** "And how many are biopsies?" *She picked the line where the answer would change the sum the most.*

**Quirina** opens the appendix. "Four hundred there. A hundred and fifty here."

**Ondina:** "So the total doubles and biopsies grow 3.7 times. Who signs the biopsy report?"

**Baltazar:** "Four pathologists. They cope with 180 a day."

**Ondina** writes on the board: *150 ÷ 180 = 83%. 550 ÷ 180 = 306%.* "The front desk system gets to 88% and holds. The analysers sit at 68%. The signature goes over the limit before anything else. If the competitor joins in six equal waves, that happens around **day 14**."

**Leôncio:** "The signature is not an architecture problem."

**Ondina:** "The system that hands out the reports is. And the deadline you promise the insurers goes through it. I can show you what I would change in the system and what I would bring for the three of you to decide."

Baltazar leans forward. It is the first time he has done so.

The program below redoes the sum and adds the date. It assumes the new load arrives gradually, in a straight line, over 180 days.

```python rodar
MONTHS = 6
TODAY = {"routine": 2850, "biopsy": 150}
NEW = {"routine": 2600, "biopsy": 400}


def night(orders):
    x = orders / 3000
    return 0.8 * x + 2.4 * x * x


def loads(m):
    share = m / MONTHS
    routine = TODAY["routine"] + NEW["routine"] * share
    biopsy = TODAY["biopsy"] + NEW["biopsy"] * share
    extra = 3000 * share
    return {
        "front desk, busiest hour": (750 + 0.10 * extra, 1200),
        "analysers": (routine, 8000),
        "night job, in hours": (night(3000 + extra), 8),
        "biopsy signature": (biopsy, 180),
    }


def day_of_limit(piece):
    for day in range(MONTHS * 30 + 1):
        load, ceiling = loads(day / 30)[piece]
        if load > ceiling:
            return f"day {day}"
    return "not reached"


for piece in loads(0):
    before, ceiling = loads(0)[piece]
    after, _ = loads(MONTHS)[piece]
    print(f"{piece}: grows {after / before:.2f} times")
    print(
        f"   use {before / ceiling:.0%} -> {after / ceiling:.0%},", f"limit: {day_of_limit(piece)}"
    )
```

The second piece to go over the limit was not even in the conversation. The night job has an eight-hour window and today uses a little over three. The part that compares pairs quadruples, and the window bursts near day 121. Nobody mentioned it because it is at 40%, and 40% looks like room to spare.

```svg alt="Four bars with the growth of each piece: front desk 1.4 times, analysers 1.9, night job 3.5 and signature 3.7. A white line marks the announced doubling" legenda="Read one piece at a time. The bar is how much its load grows, and the white line is the announced doubling. On the right, the use before and after, and the day it goes over. No bar ends on the line."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">the announcement: twice</text><text x="14" y="58" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">front desk</text><text x="386" y="58" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">62% → 88%</text><rect x="14" y="66" width="92.4" height="20" rx="4" fill="#34d399"/><text x="98.4" y="82" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">1.4x</text><text x="386" y="82" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">fits</text><text x="14" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">analysers</text><text x="386" y="116" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">36% → 68%</text><rect x="14" y="124" width="126.1" height="20" rx="4" fill="#34d399"/><text x="132.06" y="140" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">1.9x</text><text x="386" y="140" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">fits</text><text x="14" y="174" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">night job</text><text x="386" y="174" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">40% → 140%</text><rect x="14" y="182" width="231.0" height="20" rx="4" fill="#facc15"/><text x="237" y="198" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">3.5x</text><text x="386" y="198" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">day 121</text><text x="14" y="232" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">signature</text><text x="386" y="232" font-size="15" text-anchor="end" fill="#d3dde8" font-weight="400">83% → 306%</text><rect x="14" y="240" width="242.2" height="20" rx="4" fill="#fb8b8b"/><text x="248.22" y="256" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">3.7x</text><text x="386" y="256" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">day 14</text><path d="M146 60V92" stroke="#e6edf3" stroke-width="2.5"/><path d="M146 118V150" stroke="#e6edf3" stroke-width="2.5"/><path d="M146 176V208" stroke="#e6edf3" stroke-width="2.5"/><path d="M146 234V266" stroke="#e6edf3" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M146 36V268"/></circle></svg>
```

::: experimento Change the assumption and watch the order change
Copy the program and change one line at a time. First, give the competitor 50 biopsies instead of 400: the signature still goes over the limit, only on day 109. Then go back to 400 and change `0.10` to `0.25`: the front desk system ends at 125% and now has a date. Finally, change `2.4 * x * x` to `2.4 * x`: the night job no longer bursts. Each change matches a question you would ask in the room.
:::

## The rest of the conversation measures whether the person listens
The panel did not stop at the bottleneck. It would have if Ondina had said "hire more pathologists" and sat down.

**Quirina:** "You have not even mentioned the database."

**Ondina:** "I do not have its use at the peak. Without that, I would be guessing. It is the first number I would ask for on Monday. What I do know is that it is not on the sheet, and I noticed."

**Quirina:** "It is at 55%."

**Ondina:** "Measured how?"

**Quirina** smiles. "Daily average."

Look at the order. She said what she did not know, said she had noticed the gap, received a number and asked where it came from. "Measured how?" was put to the director of technology, in front of two of her colleagues, in two words and without irony. Many competent people swallow that question so as not to seem hostile. Later, in the assessment meeting, it was the line Quirina quoted.

**Baltazar:** "And if their 3,000 turn out to be 2,000?"

**Ondina:** "Then there are about 267 new biopsies a day, if the mix is the same. That makes 417, and the limit is 180. The date moves by a few days and the piece does not change." *She tested her own answer against the likeliest error in the number. The decision survived.*

That is the cheapest test in the lesson. **Divide the announced growth by two and redo the sum.** If the first piece stays the same, you can discuss the forecast calmly, because today's decision does not depend on it. If the piece changes, the forecast has become the main subject, and it is wise to ask for the data before buying anything.

## The missing data has a price, and you can say what it is worth
The short lesson told you to ask for the data and warned that measuring can turn into delay. What is missing is the criterion that separates the two.

Go back to Caetano. His team estimates that 70% of requests only read. If the share of reads is 30%, the replicas do not solve it. Suppose these costs, in thousands of pounds, all invented: the replicas cost 40; the bigger database, 90; measuring for two weeks, 6; and setting up the replicas, finding they do not serve and swapping everything in a hurry costs the bigger database plus 30 of patching. Call $q$ the chance that the estimate is wrong in that way.

```python rodar
REPLICAS, BIGGER, MEASURE, PATCH = 40, 90, 6, 30


def costs(q):
    """q: chance that reads are only 30% of requests"""
    act = REPLICAS + q * (BIGGER + PATCH)
    measure = MEASURE + (1 - q) * REPLICAS + q * BIGGER
    return act, BIGGER, measure


print("chance | replicas now | bigger database | measure first")
for q in (0.05, 0.10, 0.20, 0.40, 0.80):
    a, b, c = costs(q)
    print(f"{q:5.0%}  | {a:8.0f}     | {b:10.0f}      | {c:7.0f}")

print(f"measuring beats acting above {MEASURE / (PATCH + REPLICAS):.1%}")
```

Measuring wins when $6 + 40(1-q) + 90q < 40 + 120q$. Both sides have $q$. Moving everything to one side leaves $6 < 70q$, that is, $q$ above 8.6%.

Read it like this: **if you are more than 91% sure that the 70% estimate is right, go ahead; if you are not, measure**. An estimate nobody has measured seldom deserves that much confidence. Look at the 80% row too: there, reads are almost certainly low, and the difference between measuring and going straight to the bigger database vanishes. When you already know the answer, measuring becomes a ceremony.

The sum left time out. Two weeks of measuring are two weeks less of slack. In Caetano's case, with a doubling in six months and 60% of use, the 80% arrives in 2.5 months. Measuring spends a fifth of that. If only three weeks were left, the choice would be different: buy time with the bigger database and measure with it running.

# linhas
## Line 1: "120 now, 240 later" hides three questions
**The peak of what?** Per minute, per hour or per day give different numbers, and choosing the window is the subject of [aula:ordemgrandeza]. Ask for the peak over the shortest interval in which someone waits.

**What kind of growth?** The two people from Google who wrote a capacity guide for the Usenix magazine separate two. The **organic** kind is people arriving over time. The **inorganic** kind comes from something the company does: a new feature, a campaign, a purchase [@torres2020, p. 50 and 53]. Together the two may add up to the doubling. Only the first follows a curve. The second has a date, an owner and sometimes a contract, and it arrives as a step.

**What shape until then?** Caetano was given two points and joined them up. See what changes for his database, going from 60% to 120% in six months, depending on the line between the points.

| Shape of the growth | Reaches 80% | Reaches 100% |
|---|---|---|
| A step, on the last day | on the day of the switch | on the day of the switch |
| A straight line | month 2.0 | month 4.0 |
| Multiplying at a steady pace | month 2.5 | month 4.4 |
| A step, on the first day | already past | already past |

The same announcement gives anything from "today" to "six months from now". That is why the purchase of a company calls for a sentence hardly anyone says: **"in how many waves does it join, and who decides the order?"**. Changing the order of the waves costs a meeting. Doubling a piece costs a project.

## Lines 2 to 5: the capacity was measured with yesterday's traffic
"Copes with 200 a second" sounds like a property of the database, like the height of a table. It is the result of a rehearsal, with a certain mix of requests, run by a certain program. Three things may have aged in it.

- **The mix.** If the new customers look up twelve months of statements instead of one, each request weighs more. The ceiling in requests per second comes down without anyone touching the machine.
- **The size of the data.** Twice the customers also doubles the table. A query with an index barely feels it. One that scans everything feels twice as much, and the load goes up fourfold: twice as many queries, each reading twice as much.
- **The way it was measured.** Bianca Schroeder, Adam Wierman and Mor Harchol-Balter showed that many load generators send a new request only after the previous one comes back. Real people do not wait. At the same load, the mean response time of the open system can exceed that of the closed one by **ten times or more** [@schroeder2006, p. 1-2]. The technical detail is in [aula:capacidademig].

One question covers all three: "when was this test, with what kind of request, and who was sending them?". Someone who cannot answer has done nothing wrong. They have only lost the right to use the number as a ceiling.

## Line 5: "the central system copes with 500", and it is the one everybody fears
The central system stays at 48%, and the meeting tends to spend twenty minutes on it. There is an honest reason. It is old, few people know it, and the last ugly incident was there. Fear keeps records.

Do not say "you are afraid of the wrong piece". Say: "at the new peak it sits at 48%, going by the March test. What would make that 48 false?". If someone has a reason, you have learned something that was not on the sheet. If nobody does, the room has crossed the fear on its own.

## Line 6: "every request goes through all four pieces" is hardly ever true
The line assumes **one** passage per piece. Count the passages. If opening the statement screen makes three queries to the database, each request is worth three there, and the 240 a second become 720.

$$ U_i = \frac{X \cdot V_i}{C_i} $$

$X$ is the number of requests coming in per second, $V_i$ is how many times each one visits piece $i$, and $C_i$ is that piece's capacity in visits per second. Volume moves $X$. Whoever writes the program moves $V_i$, and there lies a way out that is not on any shopping list: **pass through fewer times**. Joining three queries into one has, on that piece, the effect of tripling the machine.

The formula also explains why a piece with room to spare disappears from the map. At GitHub, in 2026, the head of technology described the growth like this: a single proposed change goes through storage, permissions, search, notifications, background jobs, quick copies and databases [@github2026a]. There is one $X$. There are many $V_i$, and some of them nobody has counted.

## The solution asked for an alert at 70%, and the sum says it may be late
The short lesson suggested a warning when the database goes past 70%, with ten points to go before the 80% target. Ten points sound like a lot. How much time are they worth?

With a doubling in six months, going from 70% to 80% takes 1.2 months. If the replica takes two months to request, buy, install and rehearse, the alert fires when there is no time left. The right alert comes from the same formula, read backwards. If the extension takes $D$ and the target is $L$, the warning has to fire at

$$ A = L \cdot 2^{-D/T} $$

```python rodar
from math import log2


def months_until(use, limit, doubles_in):
    return doubles_in * log2(limit / use)


def alert(limit, delay, doubles_in):
    return limit * 2 ** (-delay / doubles_in)


print("use today | reaches 80% | reaches 100%")
for use in (0.50, 0.60, 0.70):
    a = months_until(use, 0.80, 6)
    b = months_until(use, 1.00, 6)
    print(f"  {use:.0%}     | {a:.1f} months  | {b:.1f} months")

print("the extension takes | alert at")
for delay in (1, 2, 3):
    print(f"  {delay} month(s)        | {alert(0.80, delay, 6):.0%}")
```

The solution's 70% serves those who can extend in five weeks. With two months, the alert goes to 63%. With three, to 57%, and Caetano's database, at 60%, **should already be ringing**.

This is the most useful sentence in the lesson to take to a budget meeting: "the alert depends on how long we take to act". Cutting the delay from three months to one buys fourteen points of use. Often what takes long is the approval, and it costs less to fix than a machine.

```svg alt="Curve of use rising from 50% to 100% in six months. The 80% target is crossed at month 4.1; an alert at 70% fires at month 2.9; one at 63%, at month 2.1" legenda="Follow the blue curve. The extension takes two months. The green dot sits two months before the target. The red one sits little more than one month before, and the new machine arrives after the trouble."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 226H386M56 226V22" stroke="#94a3b8" stroke-width="2"/><text x="50" y="231" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">50%</text><text x="50" y="193" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">60%</text><text x="50" y="155" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">70%</text><text x="50" y="117" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">80%</text><text x="50" y="79" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">90%</text><text x="50" y="41" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">100%</text><path d="M56 112.0H386" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="384" y="104" font-size="15" text-anchor="end" fill="#facc15" font-weight="400">target 80%</text><path d="M56.0 226.0L61.4 223.8L66.8 221.6L72.2 219.3L77.6 217.0L83.0 214.7L88.4 212.4L93.8 210.0L99.2 207.6L104.6 205.2L110.0 202.7L115.4 200.3L120.8 197.7L126.2 195.2L131.6 192.6L137.0 190.1L142.4 187.4L147.8 184.8L153.2 182.1L158.6 179.4L164.0 176.6L169.4 173.8L174.8 171.0L180.2 168.2L185.6 165.3L191.0 162.4L196.4 159.4L201.8 156.5L207.2 153.4L212.6 150.4L218.0 147.3L223.4 144.2L228.8 141.0L234.2 137.8L239.6 134.6L245.0 131.3L250.4 128.0L255.8 124.7L261.2 121.3L266.6 117.9L272.0 114.4L277.4 110.9L282.8 107.3L288.2 103.8L293.6 100.1L299.0 96.5L304.4 92.7L309.8 89.0L315.2 85.2L320.6 81.3L326.0 77.5L331.4 73.5L336.8 69.5L342.2 65.5L347.6 61.4L353.0 57.3L358.4 53.2L363.8 48.9L369.2 44.7L374.6 40.4L380.0 36.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="275.7" cy="112.0" r="7" fill="#facc15"/><circle cx="213.3" cy="150.0" r="7" fill="#fb8b8b"/><circle cx="167.7" cy="174.7" r="7" fill="#34d399"/><text x="225.278" y="168" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">70%: late</text><text x="179.695" y="190.7" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">63%: in time</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M56.0 226.0L61.4 223.8L66.8 221.6L72.2 219.3L77.6 217.0L83.0 214.7L88.4 212.4L93.8 210.0L99.2 207.6L104.6 205.2L110.0 202.7L115.4 200.3L120.8 197.7L126.2 195.2L131.6 192.6L137.0 190.1L142.4 187.4L147.8 184.8L153.2 182.1L158.6 179.4L164.0 176.6L169.4 173.8L174.8 171.0L180.2 168.2L185.6 165.3L191.0 162.4L196.4 159.4L201.8 156.5L207.2 153.4L212.6 150.4L218.0 147.3L223.4 144.2L228.8 141.0L234.2 137.8L239.6 134.6L245.0 131.3L250.4 128.0L255.8 124.7L261.2 121.3L266.6 117.9L272.0 114.4L277.4 110.9L282.8 107.3L288.2 103.8L293.6 100.1L299.0 96.5L304.4 92.7L309.8 89.0L315.2 85.2L320.6 81.3L326.0 77.5L331.4 73.5L336.8 69.5L342.2 65.5L347.6 61.4L353.0 57.3L358.4 53.2L363.8 48.9L369.2 44.7L374.6 40.4L380.0 36.0"/></circle><text x="56" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">0</text><text x="110" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">1</text><text x="164" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">2</text><text x="218" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">3</text><text x="272" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">4</text><text x="326" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">5</text><text x="380" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">6</text><text x="220" y="268" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">months, doubling every six</text></svg>
```

## Doubling the machines does not give you yesterday back: the queue gets shorter
Vilma wanted to double everything. There is a technical reason to respect her. If two identical databases serve **a single queue**, with twice the arrivals, the delay does not go back to what it was: it improves.

::: teorema Twice the arrivals, twice the servers, less waiting
With random arrivals and exponentially distributed service of mean $S$, the response time with one server is $S/(1-u)$. With two identical servers, a single queue and twice the arrivals, the use $u$ is the same, and the time is $S/(1-u^2)$.
:::

::: demonstracao
Count how many requests are in the system with two servers. From 0 to 1, arrivals come in at rate $\lambda$ and one server releases at rate $1/S$. The ratio between the chances of there being 1 and 0 requests is $\lambda S = 2u$. From there on both work, and each ratio is $\lambda S/2 = u$. The chances are $p_0$, $2u\,p_0$, $2u^2 p_0$ and so on. They add up to 1, which gives $p_0 = (1-u)/(1+u)$. The mean number is $\sum_n n \cdot 2u^n p_0 = 2u\,p_0/(1-u)^2 = 2u/(1-u^2)$. By Little's law, the time is that number divided by $\lambda = 2u/S$, which leaves $S/(1-u^2)$.
:::

With 5 milliseconds and 60% of use, the delay goes from 12.5 to 7.8. So is Vilma right? Partly. The sum requires that either of the two can serve any request, which holds for reads on copies and does not hold for writes. It requires that the two do not talk to each other, and databases do talk. What that costs is in [aula:escalar]. And it speaks of one piece only: doubling the other three still pays for slack.

## How much slack to buy when nobody knows whether the doubling will come
People who work with systems are trained to avoid shortage. People who look after money are trained to avoid surplus. Both are right, and there is a sum that puts them on the same line.

Call $c_f$ the cost of being one unit of capacity short, and $c_s$ the cost of having one too many. Start small and ask, unit by unit, whether one more is worth buying. It helps if demand $D$ goes beyond what you already have, $k$. Otherwise it is surplus.

$$ c_f \Pr[D > k] > c_s \Pr[D \le k] \quad\Longleftrightarrow\quad \Pr[D \le k] < \frac{c_f}{c_f + c_s} $$

Buy while the inequality holds. Stop at the first $k$ where the chance of coping reaches the fraction on the right.

::: exemplo Three futures and one fraction
Demand may end at 1.3 times (a 30% chance), at twice (50%) or at three times (20%). The cumulative chances are 30%, 80% and 100%.

If a shortage costs **four** times more than a surplus, the fraction is $4/5 = 80\%$, and you buy for twice. If a shortage costs **nine** times more, the fraction is 90%, and you buy for three times. If it is the surplus that costs four times more, the fraction is 20%, and you stay at 1.3.
:::

```svg alt="Three steps with the cumulative chance of coping: 30% when buying 1.3 times, 80% when buying twice and 100% when buying three times. Lines at 20% and 90%" legenda="Choose a dashed line and walk right until you hit a step. The green one, where slack costs four times more, stops at 1.3. The red one stops only at 3."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M56 210H386M56 210V30" stroke="#94a3b8" stroke-width="2"/><rect x="78" y="159.0" width="74" height="51.0" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="115" y="201" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">30%</text><text x="115" y="232" font-size="16" text-anchor="middle" fill="#d3dde8" font-weight="400">1.3x</text><rect x="182" y="74.0" width="74" height="136.0" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="219" y="120" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">80%</text><text x="219" y="232" font-size="16" text-anchor="middle" fill="#d3dde8" font-weight="400">2x</text><rect x="286" y="40.0" width="74" height="170.0" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="323" y="120" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">100%</text><text x="323" y="232" font-size="16" text-anchor="middle" fill="#d3dde8" font-weight="400">3x</text><path d="M56 176.0H386" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><text x="50" y="181" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">20%</text><path d="M56 57.0H386" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="50" y="62" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">90%</text><text x="62" y="49" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">shortage costs nine times more</text><text x="220" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">how much to buy</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M60 57.0H286V204"/></circle></svg>
```

The number that decides is not in the traffic chart. It is in the ratio between two costs that belong to different people. An idle machine hurts finance every month. A late cancer report hurts one family, once, and appears on no dashboard. Say that aloud and the argument about "engineering overdoing it" changes subject.

The sum also has a blind spot: it assumes **one** purchase. If you can buy in three goes, the best answer tends to be buying little now and setting the date of the next decision. That date is $T \log_2(L/u)$ minus the time the extension takes. The value of being able to wait is in [aula:opcoes].

## The sentence Caetano should bring ready
The one-minute answer, written and counted. Compare it with the one in the short lesson: the sums are the same, and what came in is the date and the "measured how".

*"The database is the first to fill up. Today it is at 60% at the peak, measured in the March test. If the volume doubles in six months and grows gradually, it goes past 80% between the second and third month, and not in the sixth. I would add two read-only replicas, with a few seconds of delay on the statement, and the balance at the moment of paying stays on the primary. This depends on a number we do not have: the team estimates that 70% of requests only read. I am asking for two weeks to measure it. If it is less than half, I swap the replicas for a bigger database. And I would like to know where the six months came from."*

That is five commitments in under a minute: the piece, the date, the action with its price, the data with its deadline and what changes. The last sentence is the one people forget, and the next part explains why it deserves care.

## Four answers to the same question, from the weak one to the one that gets hired
The grid below is this lesson's, and not a company's. It is there so that you can listen to yourself.

| Level | What the person says | What the panel concludes |
|---|---|---|
| Weak | "We put it in the cloud and it scales automatically" | Does not know what is behind it |
| Middling | "The database is always the bottleneck; I would add a cache" | Has a repertoire, and did not look at this case |
| Good | "The database goes to 120%. Replicas, with a few seconds of delay. The share of reads still has to be measured" | Calculates, chooses, knows what they do not know |
| Very good | The one above, plus: "it goes past 80% in the third month; the alert has to ring now; and who decides the order of the waves?" | Thinks about time and people, and hands the choice back to its owner |

Between middling and good there is a sum. Between good and very good there is a question put to another person. That is why studying more technology takes many people to the third step and no further.

## Four pieces of data, in this order
The short lesson lists three pieces of data to ask for. If the panel gives you time for only one, which?

1. **The use of each piece today, at the peak.** Without it, there is no sum. It is what is most often missing, because almost every dashboard shows an average.
2. **Where the growth comes from.** New customers similar to the current ones multiply everything equally. A different set of customers changes the mix. The same customers looking things up more often change only the reads.
3. **The shape until then.** Waves, ramp or step, and who decides.
4. **How long it takes to extend each piece.** It is the number that turns use into an alert, and it tends to depend on procurement rather than engineering.

A pattern helps you choose: ask first for the data that **would change the piece**, then for what would change the date, and last for what would change the size. That is what Ondina did with "how many are biopsies?".

Georgios Andreadis and colleagues, in Delft and Amsterdam, interviewed eight people who plan capacity in commercial and scientific clouds. Most described a process full of guesswork and of reading dashboards by eye, and none used a dedicated tool. Among the stories of failure, one kept coming back: getting the **proportion** between resources wrong, so that one ran out long before the others [@andreadis2021, p. 4 and 20]. It is eight interviews, with people the authors chose themselves. Even so, the error they describe is the one in this lesson: right about the total and wrong about the mix.

# quebre
## "Doubles every hundred days": the doubling that helped bring down an industry
In the late 1990s, people in the United States kept saying that internet traffic doubled every hundred days. The sentence was in a government report, in business magazines, in company plans. Doubling every hundred days means multiplying by 12.5 in a year. Andrew Odlyzko, who measured traffic with the data he could gather, found something else: it had been doubling more or less **once a year** since 1997 [@odlyzko2003, p. 1-4].

The two paces look like cousins in the first quarter. Over three years, one multiplies by 8. The other, by almost 2,000.

```svg alt="Bars over three years. Doubling every hundred days: 13, 158 and 1,978 times. Doubling every year: 2, 4 and 8 times" legenda="Compare the two colours in each year. The height counts how many times the volume doubled, and not the volume itself: on an ordinary scale, the blue bar of the third year would vanish."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">doubles every hundred days</text><text x="14" y="48" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">doubles every year</text><rect x="36" y="170.9" width="32" height="51.1" rx="4" fill="#fb8b8b"/><rect x="74" y="208.0" width="32" height="14.0" rx="4" fill="#6aaeff"/><text x="52" y="162.901" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">13x</text><text x="90" y="200" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">2x</text><text x="70" y="244" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">1 year</text><rect x="152" y="119.8" width="32" height="102.2" rx="4" fill="#fb8b8b"/><rect x="190" y="194.0" width="32" height="28.0" rx="4" fill="#6aaeff"/><text x="168" y="111.801" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">158x</text><text x="206" y="186" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">4x</text><text x="186" y="244" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">2 years</text><rect x="268" y="68.7" width="32" height="153.3" rx="4" fill="#fb8b8b"/><rect x="306" y="180.0" width="32" height="42.0" rx="4" fill="#6aaeff"/><text x="284" y="60.7017" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">1,978x</text><text x="322" y="172" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">8x</text><text x="302" y="244" font-size="15" text-anchor="middle" fill="#d3dde8" font-weight="400">3 years</text><path d="M14 222H386" stroke="#94a3b8" stroke-width="2"/></svg>
```

The case teaches because the sentence was not a lie made up out of nothing. In 1995 and 1996, traffic really did grow at that pace, starting from almost nothing. The internet changed pace, and the sentence did not. The government report, from 1998, cited a document from 1997, which showed data up to the end of 1996 [@odlyzko2003, p. 5]. Another part of the confusion was about units: many of the statements by the largest operator were about **installed capacity**, and were repeated as **traffic** [@odlyzko2003, p. 6].

Gregory Sidak, studying the collapse, adds who gained. The company that repeated the number most was almost the only one able to check it, because the data was a trade secret. According to him, its rivals invested billions in networks relying on it [@sidak2003, p. 228-230]. A whole industry bought capacity for growth that existed in a competitor's press release.

Who lost? Odlyzko speaks of enormous financial losses and of working lives thrown into disorder, and of wealth for a few [@odlyzko2003, p. 5]. The technical choice was right for the number received. Nobody asked on what date it had been measured.

::: limite What to argue about in this case
Sidak says in a note that companies in the sector hired him to analyse the fraud and allowed him to use the material. Other causes weighed in: cheap credit, badly designed rules, accounting fraud. Odlyzko says the number was part of the bubble, and not its only cause. His own estimates have wide ranges: 80,000 to 140,000 terabytes a month in 2002.
:::

**The question that would have been worth billions** fits in any room: "doubled when, measured where, and what exactly was counted?".

## Asking where the number came from is a political act
Go back to Cajueiro. Leôncio said "the volume doubles". He led the purchase, and the board approved it on the strength of that doubling. If the number is smaller, the purchase was expensive. Ondina does not know this yet. She is about to ask "where does the 3,000 come from?" in front of his colleagues.

What is at stake for each person, put generously:

| Person | What they are protecting | What the question may cost them |
|---|---|---|
| Leôncio, who led the purchase | The word he gave the board | Looking as though he exaggerated |
| Quirina, technology | A budget that the doubling helps to ask for | Losing the best argument of the year |
| Baltazar, operations | The team that will receive the work | Hearing that people are short and being asked why he gave no warning |
| Ondina, candidate | The job | Seeming suspicious before being hired |

Quirina and Leôncio hope for the doubling for different reasons. Baltazar hopes against it. Nobody is lying. It is the common situation in which **the number is too useful to be examined**.

There is research on this problem. Özalp Özer, Yanchong Zheng and Kay-Yut Chen set up a laboratory game: one company knows the demand, another decides how much capacity to build, and the first has an interest in exaggerating, because it does not pay for the surplus. Theory said nobody would believe anybody. People cooperated more than that, and trust came in degrees rather than as all or nothing [@ozer2011]. We read the abstract only. The reading for the room is this lesson's: exaggeration is to be expected when the forecaster does not pay for the surplus, and a good share of people still speak close to the truth.

The best measured case comes from transport. Bent Flyvbjerg and colleagues compared forecast and actual demand in 210 projects in 14 countries, Brazil among them. For rail, nine in ten forecasts were too high, and the average overestimated by 106%: in practice, about half the people turned up. For roads, the error went both ways, and half the projects were wrong by more than 20% [@flyvbjerg2005, p. 3-9]. The authors' explanation for the difference is the contest for funds: rail projects competed harder for money, and the forecast was part of the competition [@flyvbjerg2005, p. 13-15].

Put that finding beside the one by Bloom, who saw almost nothing but noise. Both may be right. **With little at stake, the error goes in every direction. When the forecast is there to win the budget, it picks a side.** Joining the two is our doing. It gives a practical question: what happens to the person who made the forecast, if it fails?

### Three ways of asking, and the price of each
**"Is that number inflated?"** It may be true. It forces Leôncio to defend himself, and the room starts discussing his honour.

**Do not ask, and sort it out later.** It keeps the mood. If the doubling does not come, the design takes the blame. And the panel notes that she did not notice.

**"I redid the sum with half the growth and the signature is still the first to fill up. So the plan survives a wrong number. To get the date right, I would like their orders, month by month, for the last year. Who has that?"** Here the question comes after proof that the answer will not bring anyone down. Leôncio can say "I will bring it" and lose nothing.

The third is the best, and it charges too. Ondina gave up saying aloud that she has doubts. If the history shows that the competitor was shrinking, she will have known early and spoken softly, and someone may hold that against her.

::: exercicio Rewrite it without accusing and without hiding
In an interview, the commercial director says: "we will triple in a year, the whole market knows it". You think it unlikely. Write what you would say, in up to four sentences.
:::
::: solucao
One version: "Tripling in a year means doubling every seven and a half months or so. I will design for that, and say what changes if it is only twice. How much did you grow over the last four quarters? With that history, I can say what to buy now and what to leave for a decision in June."

The sum: $12 \div \log_2 3 \approx 7.6$ months.

**Marking, from 0 to 5.** Converts the announcement into a doubling time or a date (1). Asks for a past figure and names it (1). Shows what it would do if the number were smaller (1). Does not call the person an exaggerator, not even ironically (1). Does not pretend to agree (1). If the reply is only praise and a question, with no sum at all, give 2 at most.
:::

**One step up.** A principal checks where the number came from. Whoever runs the area looks at themselves: "what did I do to the last person who brought me a low forecast?". If that person lost their budget, the next numbers arrive already high, and that is not the forecasters' fault.

## Four careful people can also manufacture a doubling
Leôncio's number came from outside. There is another that is born at home, and nobody invented it. The commercial team forecasts 1,000 orders and reports 1,200, to be safe. Product receives 1,200 and asks for capacity for 1,440. Engineering adds its 20%, and infrastructure adds its own. The final sum:

$$ 1{.}2^4 = 2{.}07 $$

**Four margins of 20% make a doubling.** Each person acted with care and would say so with pride. Nobody in the chain knows that the number had already been fattened, because the margin travels without a label.

An account from September 2026, written by someone who worked on this process at a large technology company that is not named, describes the same thing: reasonable reserves in each team, added up over hundreds of them, inflated demand with no way of tracing where [@leaddev2026]. It is one person's experience, with no published figure. The mechanism, though, was studied long ago.

Hau Lee, V. Padmanabhan and Seungjin Whang explained in 1997 why orders become more exaggerated at each link of a supply chain, even when everyone is rational. One of the four causes they point to appears when the product runs short: if the supplier shares out the little there is in proportion to what each one ordered, people order more than they need. When the shortage ends, the orders vanish [@lee1997]. Replace "product" with "capacity" and you have the week after a cut is announced.

Notice what this does to Ondina's good intentions. If she says in a meeting "we will run short of signatures", every collection post starts marking biopsies as urgent. The announced shortage **creates** demand. That is why the rule about who waits has to come out together with the news, and not a week later.

Three habits help, and all three are this lesson's. Ask for the number **without a margin**, and the margin in another column, with a name. Put in a single margin, at the end, chosen by whoever pays. And when someone brings a number lower than last year's, thank them aloud and do not cut the budget in the same meeting.

## When the limiting piece has a first name and a surname
"The limit is the signature" means Firmino, Ivone, Custódio and Marta, the four pathologists. The technical sentence lands on people.

Baltazar reacts as many would: "Firmino has always been slow". Ondina has three ways out.

**Take the cue.** "It is a matter of productivity." Baltazar wins and the four lose. And it is wrong: at 83% of use, the team is not slow. It is almost full.

**Step aside.** "That is for you, I look after the system." It is polite, and it abandons the sum she did herself.

**Change the question, number in hand.** "Four people at 83% have no room for 3.7 times, however they work. Before talking about speed, I would look at what goes through their hands without needing to. How much of the day is reporting, and how much is looking for slides, typing and answering the phone?"

The third costs. Baltazar was contradicted in front of two colleagues. And Ondina has committed herself to measuring other people's work, which can turn into surveillance if nobody says what it is for. Whoever measures gives notice first, measures the task and not the person, and shows the result first to those who were measured. [aula:restricao] deals with the constraint that is a person.

There is a limit here that no design crosses. In Brazil, an anatomical pathology report is an act reserved to physicians, and the signature must be that of the person who examined the sample; nobody may hand over a report signed by someone who took no part [@cfm2017, art. 10]. Working at a distance is allowed: telepathology has its own rule, with a specialist physician responsible and the patient's consent [@cfm2019, art. 1 to 4]. So "automate the signature" is off the table. "Send digital slides to specialists in other cities" is on it. We read those articles on 30 December 2026; before deciding, confirm the wording in force with the legal team.

::: exercicio The sentence nobody prepared
The panel asks: "so the answer is to hire eight doctors?". You do not know what it costs, or whether they exist. Answer in up to five sentences.
:::
::: solucao
One version: "By the sum, we are 370 biopsies a day short, which is a little over eight people at today's pace. I do not know whether that can be hired in six months, and I suspect not. I would split it in three: take off their hands what is not reporting, read at a distance with partners and delay the wave that brings the most biopsies. The person who can say how long hiring takes is the medical director, and I would ask before promising. If none of that fits, the date of the purchase has to move, and that is your decision."

The sum: $550 - 180 = 370$; at the pace of $180 \div 4 = 45$ per person, that is $8.2$ people.

**Marking, from 0 to 5.** Does the sum and does not hide it (1). Says what is not known and who knows (1). Offers more than one path, and one of them acts on arrivals (1). Hands the management the choice that is theirs (1). Does not treat the people as a slow piece (1).
:::

**One step up.** Whoever leads the architecture notices that the piece was already at 83% **before** the announcement. Whoever runs the company asks how four people reached that point without anyone taking it to the board that approved the purchase. Perhaps someone did.

## Widening the piece also widens the demand
Suppose all goes well and the report goes from ten days to two. What happens to requests for biopsies? They probably rise. The doctor who avoided asking because it took so long starts asking again.

Gilles Duranton and Matthew Turner measured this where data was plentiful: interstate highways in metropolitan areas of the United States, in 1983, 1993 and 2003. An area with 10% more lanes had close to **10% more kilometres driven**; their preferred estimate is 1.03 to 1 [@duranton2011, p. 35]. The new road fills up. Congestion goes back to what it was. They used old maps of railways and expeditions to separate cause from coincidence, because roads are also built where there is already traffic.

A laboratory is not a motorway, and data in a computer even less so. There are cases where demand does not react: nobody has more tests because the insurer's system became fast. Use the study for one question: **"is this wait holding anyone back?"**. If it is, the doubling you planned for is the floor.

This also changes who needs to be in the room. If demand reacts to speed, the person who answers for the insurer's bill has to know beforehand, and not from the invoice.

## GitHub, 2026: a plan for ten times that became small in four months
In October 2025, GitHub began carrying out a plan for ten times more capacity. In February 2026, the company concluded it had to design for thirty times. The reason given was the use of programming agents, which picked up speed from the second half of December [@github2026a].

On 17 August, the service was in trouble for 7 hours and 47 minutes. Traffic reached a new peak, and a piece of infrastructure in one of the data centres did not keep up. The company says no code change caused the outage: one piece ran out of capacity before the demand arrived. From April until then, monthly code commits had gone from 1.4 to 2.9 billion [@github2026b]. **The volume doubled in four months.**

Three things serve your answer.

- **The plan existed, and it was enormous.** More than 3 million cores had been added since the spring. The doubling found the piece that nobody had put on the list.
- **The way back made it worse.** Errors in one service set off automatic retries in clients' programs, and this had to be contained before switching back on [@github2026b]. The mechanism is in [aula:cascata].
- **What changed afterwards was small and dull.** The company began reviewing its lower-priority alerts, looking for pieces that would fall in a sudden peak. It is Ondina's list, made afterwards.

This is the company telling the story of its own failure, with no outside audit. It has an interest in blaming the fall on the product's success. The facts of date and length can be checked; the full explanation cannot.

## The doubling requested three days before
In 2013, 72 hours before the launch of the United States government's health insurance site, the agency in charge asked the contractor to **double the capacity**. Five times more people came than expected. And, according to the inspectorate's testimony to the Senate, the problems went beyond capacity: the site's entry tool and defects in the software brought people down as they came through [@senado2016].

Read the three sentences together. Doubling did not cover the fivefold. Doubling did not fix the defect. And the request to double, at that moment, was the way people found to act without saying "it is not ready". Asking for machines is the most acceptable way of giving half a piece of bad news. If your answer to everything is "double it", check what you are avoiding saying.

## Who is left out when not everyone fits
Between day 14 and the day the solution is ready, Cajueiro will not cope. Someone will wait. If nobody decides who, the queue decides, and an ordinary queue is unfair in a specific way: it serves whoever arrived first, and whoever lives nearby arrives first.

Ondina can bring the options instead of the answer.

| Rule | Who gains | Who loses | Who has to agree |
|---|---|---|---|
| Order of arrival | Those who have samples taken early, near the main site | Posts in the interior, with transport at ten | Nobody, and that is why it wins by inertia |
| Suspected cancer first | Those with most to lose from the delay | Those with a mild case, for weeks | Medical director |
| Contracts with penalties first | The company's cash | Private patients with no contract | Management, in the minutes |
| Holding back the big wave | The team and current patients | Leôncio's plan | Board |

The third row is legal, common and hard to say aloud. That is why it needs to be in the table. The architect does not choose the row. She **keeps the choice from being made by a system default** that someone typed in a hurry two years ago.

## The same question in a room of directors
Imagine the post were to direct Cajueiro's operations and technology. The panel asks the same question: "the volume doubles in six months, what do you do?". Ondina's answer would still be right, and would sound small.

| Subject | A principal's answer | A director's answer |
|---|---|---|
| The limit | "The signature goes over the ceiling on day 14" | "We bought a problem that nobody put in the price. I am taking it to the board before the first wave" |
| The number | "I want the history month by month" | "I want to know what happens to whoever brought this number if it fails" |
| The people | "Take off their hands what is not reporting" | "I talk to the four of them this week, before they find out from a slide. And I say what I do not know yet" |
| The money | "This costs X and holds up to such a use" | "I have three dates for spending, and only the first needs approval today" |
| What not to do | "I leave the front desk system alone" | "I suspend the promise of a deadline to new insurers, and I take on the conversation with the commercial team" |

The principal shows she can find the piece. The director shows she can **change the arrivals, share out the cost and answer for those who lose**. The common mistake of someone moving from one post to the other is bringing more technical detail to prove they still know. The room already assumes they know. What it wants to hear is whom you would call, what you would stop and what you would say to the four pathologists.

And there is a sentence that sounds good in both rooms, because it is true in both: "I do not know the cost of hiring, and I will find out from the medical director by Thursday. What I already know is that the current date does not add up".

## When this lesson gets in the way
- **Use is at 10%.** Doubling takes it to 20%. Ten minutes of sums are ten minutes lost. Say "it fits" and move on.
- **Extending is instant and cheap.** In a service that grows by itself and charges by use, the question becomes cost, and the lesson is [aula:custo60]. First check what is behind it: there is almost always a piece that does not grow by itself.
- **The announcement is a test of composure.** Sometimes the panel only wants to see whether you ask before you draw. A thirty-second sum settles it, and a lecture on logarithms loses the room.
- **The company may not exist in six months.** For those starting out, spending on a doubling that may come is worse than being slow on the day it does.

# agora
## The half-page sheet you fill in before giving an opinion
Take it blank to practice and fill it in within five minutes. The one for the Cajueiro laboratories serves as an example.

| Field | At Cajueiro |
|---|---|
| What doubles, in the words of whoever announced it | "Orders per day", from 3,000 to 6,000 |
| Who announced it, and when they measured | Leôncio; a number from the contract, with no date |
| Shape until then, and who decides | Six equal waves; the board |
| First piece to fill up, with use and day | Signature, 83% today, day 14 |
| Second piece | Night job, day 121 |
| Redone with half the growth | The signature is still first |
| One action that changes the piece | Take off the pathologists' hands what is not reporting |
| One action that changes the arrivals | Leave the wave with most biopsies until last |
| The data that would change the answer most | Biopsies per month, over the last year, in both companies |
| Who loses while it is not ready | Patients in the interior, through the ordinary queue |

The "redone with half" row saves the most argument. The last one is the row most people leave blank.

## Exercises
::: exercicio 1. Three pieces, one announcement
A bicycle hire service goes from 40 to 80 pick-ups a minute in the busiest hour. The app copes with 300. The lock release copes with 100. Billing copes with 60, and only two thirds of pick-ups generate a charge. Which fills up first?
:::
::: solucao
App: $80 \div 300 = 27\%$. Lock: $80 \div 100 = 80\%$. Billing: two thirds of 80 is 53.3, and $53.3 \div 60 = 89\%$. Billing fills up first, without going over. Anyone who forgot the two thirds finds 133% and buys what is not needed. The number of visits can also **reduce** the load.
:::

::: exercicio 2. The date
Use is 45%, the target is 75%, and the volume doubles every 9 months. In how many months is the target reached? The extension takes 4 months. At what use should the alert fire?
:::
::: solucao
$9 \times \log_2(75/45) = 9 \times 0.737 = 6.6$ months. The alert: $75\% \times 2^{-4/9} = 55\%$. Check: from 55% to 75% takes $9 \times \log_2(75/55) \approx 4$ months.
:::

::: exercicio 3. The piece that quadruples
A night job takes 1 hour on the part that grows in a straight line and 1 hour on the part that compares pairs. The window is 7 hours. How many times can the volume grow before it bursts? And if someone removes the comparison of pairs, replacing it with another hour in a straight line?
:::
::: solucao
With factor $x$, the time is $x + x^2$. Setting it equal to 7, $x = (-1 + \sqrt{29})/2 \approx 2.19$. The next doubling fits, with 6 hours, and the one after would ask for 20. Without the pairs, the time is $2x$, and the limit goes up to 3.5 times. Changing the shape of the growth was worth more than doubling the machine: with twice the speed and the pairs, the limit would be $x + x^2 = 14$, or $x \approx 3.27$.
:::

::: exercicio 4. The spoken answer, in ninety seconds
Record your answer to "the volume doubles in a year, what breaks?", using a system you know. Do not use any company's confidential data: change the names and the proportions. Then listen with the grid.
:::
::: solucao
**Marking, from 0 to 5.** Asks what doubles, or states the assumption (1). Names one piece, with its use today and after the doubling (1). Gives a date different from the date of the doubling, or explains why it is the same (1). States one price of the proposed action (1). Asks for one piece of data and says what changes with it (1).

Lose a point for listing more than three pieces in no order, and one for saying "it scales automatically" without saying what is behind it.
:::

## A qualifying case: the hills, the bank holiday and the new partner
**The data.** Serra Azul is a fictional company running coaches between towns. Today is 1 June.

- On the eve of a holiday, it sells 90 tickets a minute. The year's average is 12.
- The payment service is contracted for 150 a minute. Changing the contract takes three months.
- The database that holds the seat performs 1,000 operations a minute, according to a test from a year and a half ago, with a hundred simulated users who waited for each reply.
- Each sale today makes three seat searches and one booking.
- Jurema, from the commercial team, says: "on 1 October a partner joins, and sales double". The next holiday is 12 October.
- People buying through the partner make eight searches before each purchase. The figure is the partner's own.
- Wagner, from finance, says: "we grow 25% a year, and not 100%". The last four quarters were 5%, 6%, 5% and 7%.

**The questions.** (a) Who is right, Jurema or Wagner? (b) Which pieces go over the limit, and when? (c) What do you decide by the end of June? (d) What will you say to Jurema, who has already announced the date to the partner?

::: solucao One defensible answer, with the sums
**(a)** Both. The compounded history gives $1.05 \times 1.06 \times 1.05 \times 1.07 = 1.25$. Wagner is talking about organic growth; Jurema, about a step. They add up. Whoever picks one of the two loses half the answer.

**(b)** Payment: $90 \div 150 = 60\%$ today, and $180 \div 150 = 120\%$ on the holiday. Seat database: today, $90 \times 4 = 360$ operations, 36%. The partner's purchases are worth nine each, and add $90 \times 9 = 810$. The total is 1,170, or 117%. Whoever doubled the 36% forecast 72% and slept well. The two pieces go over on the same day, 11 October, in a step. And the 1,000 came from a test that waited for the replies: treat it as an optimistic ceiling.

**(c)** Payment rules the calendar. Three months before 1 October is **1 July**. The request goes out in June, before there is any certainty about the partner. For the database, the cheap way out is passing through fewer times: keeping the result of the partner's search for one minute. If four in five searches are served that way, each purchase is worth $1.6 + 1 = 2.6$ operations, and the total is $360 + 234 = 594$, or 59%. The price is that someone sees a free seat that was sold seconds ago, and finds out at the booking. The test must be redone in August, with arrivals that do not wait.

**(d)** "October is possible, and I need two things by the 20th: their purchase history per minute on the eve of a holiday, and your signature on the request to the payment service. If either is late, the safe date is 13 October, after the holiday. I would rather you knew today."

**Another answer that also defends well:** go in on 13 October from the outset, with the following holiday as the big debut. It loses the best weekend of the quarter and removes the risk on both pieces at once. It is better if the penalty for queues on the holiday is high or if the partner does not hand over the history.

**Marking, from 0 to 10.** Joins the two growths instead of picking one (2). Uses the peak (1). Works out the partner's visits separately (2). Distrusts the old test and says why (1). Arrives at 1 July (2). Talks to Jurema without blaming her and without hiding the condition (1). Says what would change its mind (1).
:::

## A small study that fits in three months
**Question.** Do people who receive an announcement of growth pick the right piece more often when it comes as a date than when it comes as a factor?

**Method.** An experiment with 120 people who work with systems, randomly assigned to four groups. All read the same case, with five pieces. The growth comes as "doubles in six months" or "each piece reaches its limit in...", and the mix changes or does not. **Measures:** the piece chosen, the estimated date and the data requested. **Analysis:** proportion of right answers per group, with an interval, and a regression with years of experience.

**Threats to validity.** Reading a case on paper is calmer than listening to a panel. Those who agree to take part may enjoy sums. The group that receives dates receives part of the sum ready made, and so a fifth condition, with the dates shuffled, helps to separate clarity from a handed-over answer. Register the analysis before seeing the data.

## The message on the following day, when the sum came out wrong
You left the room, redid the division on the bus and saw that you had swapped the use of two pieces. Send the correction the same day, in four lines:

*"Thank you for the conversation. I redid the sum in the case and need to correct one point: the piece that fills up first is billing, at 89%, and not the lock, at 80%. The action I proposed would change: I would start with the billing contract, which takes longer. The rest stands as I said it."*

It states the mistake, the right number and **what changes in the decision**. It does not apologise three times, or attach a ten-page study. There is a price: perhaps nobody had noticed. If the swap changes nothing in what you proposed, one line is enough, and silence is acceptable too. If it does change something, send it. [aula:corrigirfonte] deals with the habit, and the decision to speak is the same one you would take at work.

## For Monday
1. Choose one of your services and write down the use of each piece **at the peak**. If only an average exists, that is the finding.
2. For the fullest piece, ask how long it takes to extend it, from request to working.
3. Work out the alert with $L \cdot 2^{-D/T}$ and compare it with the one that is set.
4. Look for the night job that compares everything with everything.
5. Ask those who sell which dates in the coming half-year nobody has told technology about.

# lembrar
## What is firm, what is debated and what is this lesson's
**It is proved.** The date of the limit with growth at a steady pace, the count of pairs and the comparison between one and two servers, within the assumptions written beside each.

**It is measured, with limits.** Many people underestimate growth that multiplies, and giving the doubling time and the date reduces the error. Demand forecasts are very often wrong; for rail, they were almost always too high. Counting cases hid more than 20% of work in one laboratory. Total and peak traffic grew in different ways in 2020.

**It is an account by those who lived it.** What GitHub tells about its own outages and the interviews by Andreadis and colleagues.

**It is this lesson's.** Joining the studies by Bloom and by Flyvbjerg, the test of dividing the growth by two, the order of the four pieces of data, the costs in Caetano's example and the director's table. None has been tested as a recipe.

**How far we read.** Of the 24 works cited in this lesson, two were read only as abstracts: the one by Özer and colleagues and the one by Lee and colleagues. Of the others we read parts or the whole text, and each reference says what.

## Three debates that continue
**Plan or react?** The Google team that wrote about planning by intent calls the traditional plan brittle: any small change brings it down, and redoing it consumes people. The proposal is to declare what the service has to guarantee and let a program hand out the resources [@google2016]. The criticism is a good one for those with thousands of services and interchangeable machines. It does not solve the piece that cannot be bought in an afternoon: the payment contract, the licence, the pathologist. The slower the extension, the more forecasting is worth.

**Err on the high side or the low side?** David Maia, in a master's dissertation at the Federal University of Campina Grande, simulated online commerce companies that reserve machines for a year. The strategy of buying with plenty to spare gave the worst result of the four, in general. Between the two methods he proposed, one did better when the forecast was too high, and the other when it was too low [@maia2012, p. 83-87]. The useful conclusion is that **it is worth knowing which side your company tends to err on** before choosing the method. These are simulations, with cloud prices from 2012 and up to a hundred customers. In health or safety, the sum would have another term: the harm to those who were not served.

**Is spare capacity waste or insurance?** The people Andreadis and colleagues listened to complained of underused systems, and one of the causes was putting risk reduction first [@andreadis2021, p. 20]. One department pays for the surplus, and another pays for the shortage. As long as that holds, the argument about "ideal slack" will be an argument about who takes the blame. Bringing both bills to the same person changes more than any formula.

## Open questions and how to investigate them
**How often is the first piece to fill up one that nobody had listed?** *How to investigate:* gather public accounts of capacity incidents and mark whether the piece appeared in an earlier plan. *Threat:* the company that publishes chooses what to tell.

**Do people who forecast demand improve when they also answer for the surplus?** *How to investigate:* compare forecasts and actual figures before and after a change in internal charging. *Threat:* the change tends to come together with a crisis.

**What does the limiting team feel when it becomes a number on a slide?** *How to investigate:* interviews with people who were called a bottleneck, months later. In this search we found no study that dealt with this in technology.

## What would make this lesson change its advice
If an experiment with professionals showed that giving the date makes the choice of piece worse, the suggested wording would fall. If most announced growth arrived as a step, the logarithm would give way to a calendar. And if extending any piece came to take minutes, the hardest part would remain: the mix and who is left out.

## Take this with you
- "What doubles? Measured where? When?"
- Each piece has its own factor. The announcement brings only one.
- The date of the problem comes before the date of the doubling: $T \log_2(L/u)$.
- Redo it with half the growth before arguing about the forecast.
- The alert is the target minus the delay.
- If the limiting piece is a person, talk to them before the slide.
- For a director's post, answer for those who wait as well.
