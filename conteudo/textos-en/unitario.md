# ideia
## A fraction with four hidden agreements
"Two hundred per thousand lessons" looks like a fact. It is the result of four agreements, and each could have been different.

::: definicao Unit measure, in this lesson
A fraction accompanied by four written answers:
**What is counted.** An event that two people, without talking to each other, would count in the same way.
**What is added up.** Which costs go in, at what price, and what is done with shared cost.
**Over what window.** Do the cost and the event belong to the same period?
**For which decision.** Who will do something different depending on the number?
:::

Change one of the four and the number changes without anything happening at the school. If one learner in five stops halfway, replacing "lesson completed" with "lesson started" lowers the unit cost by 20% in an afternoon. The definition is this lesson's own, and the last line is the one most often missing in practice: a measure without a decision becomes dashboard decoration.

## The official text calls marginal what is average
The FinOps Foundation defines *cloud unit economics* as a system that compares marginal cost with marginal revenue. In brackets within the same sentence, it says marginal cost is "also known as" unit cost metrics [@fofunit].

They are two different things, and the first pass's "Break it on purpose" lives off that difference. **Marginal cost** is what it costs to serve *one more* unit. **Average cost** is the total divided by *all* of them. In June, the school had 80 and 176 per thousand lessons. Whoever uses one in place of the other turns down good contracts or accepts bad ones.

The same page adds to the confusion in its maturity ladder. At the first level, you add up the cloud. At the next ones, licences, your own systems and people's work [@fofunit]. Each step adds cost that does not change with the next unit. The measure becomes more complete and moves **further away** from the marginal cost the definition promised.

Microsoft picks another origin. It presents unit economics as a derivative of activity-based costing, tells you to split shared infrastructure using usage data and treats whatever has no owner as overhead to be reduced separately [@msunit]. That is, without disguise, an average.

| Question | Right number | Pororoca, in June |
|---|---|---|
| is it worth accepting another thousand lessons at this price? | marginal | 80 |
| does the list price pay for the whole operation? | average, with everything in | 176, plus people |
| are we spending better than in May? | neither, on its own | see the next part |

## Three traditions, three reasons to divide
Dividing spending by a unit is older than the cloud, and whoever invented each version wanted something different.

**The engineering tradition** wants to compare machines. In 1985, an article proposed measuring database systems by a standard transaction and dividing price by performance. The report Jim Gray published twenty years later tells what followed: that test became an industry standard, and the price per transaction fell by 37% a year between 1990 and 2005 [@gray2005, p. 2]. The unit is artificial and the same for everyone. It helps to compare suppliers and says nothing about your customer.

**The accounting tradition** wants to know how much each product consumed. Activity-based costing, and the simplified time-driven version the first pass cited, are born here. The unit is internal, and the hard work is linking resource to product.

**The public accounts tradition** wants to know whether the service improved. Hospitals, schools and courts have no selling price. One common way out in official statistics is to assume that the output is worth what it cost, the "inputs equal outputs" convention, still used for defence in the United Kingdom [@ons2025]. With it, unit cost never changes, by construction, and neither does productivity. A British review in 2005 set down the principle that interests us: output should be measured **with a quality adjustment**, taking account of what the service added to the outcome [@ons2025, p. 21].

The cloud mixes all three. Engineering offers cost per request, accounting asks for cost per customer, and senior management wants cost per outcome. Meetings in which nobody understands anybody usually have one tradition in each chair.

## The staircase of units
Every digital organisation can choose among four steps. At Pororoca they look like this:

| Step | Example | Who can move it | What it hides |
|---|---|---|---|
| resource | processor hour, gigabyte | engineering, today | whether anybody needed it |
| operation | video streamed, request | engineering and product | whether the lesson was finished |
| delivery | lesson completed | product, teaching, engineering | whether the person learned |
| outcome | learner who moved up a level | the whole school, over months | why it changed |

Climbing the staircase increases meaning and reduces control. The outcome is what matters; it arrives late, depends on many things, and nobody answers for it alone. The resource responds at once and matters to nobody outside engineering.

```svg alt="Four steps going up from left to right: resource, operation, delivery and outcome. One arrow goes up towards more meaning and another goes down towards more control" legenda="Climb the staircase and the number means more. Go down and somebody can change it sooner. Two neighbouring steps, side by side, make up for each other's blind spots."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><rect x="14" y="190" width="186" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="107.0" y="208" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">resource</text><text x="107.0" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">processor hour</text><rect x="76" y="144" width="186" height="42" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="169.0" y="162" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">operation</text><text x="169.0" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">video streamed</text><rect x="138" y="98" width="186" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="231.0" y="116" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">delivery</text><text x="231.0" y="133" font-size="15" text-anchor="middle" fill="#e6edf3">lesson completed</text><rect x="200" y="52" width="186" height="42" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="293.0" y="70" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">outcome</text><text x="293.0" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">learner moved up</text><path d="M24 160L128 62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M134 56l-12 3 8 8z" fill="#a9b7c6"/><text x="16" y="70" font-size="15" text-anchor="start" fill="#a9b7c6">more</text><text x="16" y="90" font-size="15" text-anchor="start" fill="#a9b7c6">meaning</text><path d="M376 118L300 206" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 212l3 -12 8 7z" fill="#a9b7c6"/><text x="388" y="190" font-size="15" text-anchor="end" fill="#a9b7c6">more</text><text x="388" y="210" font-size="15" text-anchor="end" fill="#a9b7c6">control</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 160L128 62"/></circle><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">use two steps that touch</text></svg>
```

The way out is not to find the perfect step. It is to use **two neighbours at the same time**: one the team can move and the one above it, which says whether it was worth it. If the cost per video falls and the cost per completed lesson rises, somebody saved on picture quality and lost learners halfway through. Alone, neither number would tell the story.

The open standard that measures the carbon emissions of software reached a similar criterion for choosing its unit: the one that best describes how the application scales. The list of suggestions runs from interface call to user and physical site [@sci]. The criterion serves for cost too. Ask what doubles when the business doubles.

## A unit for each kind of house
The same staircase serves very different organisations. The table offers starting points, and not answers. They are this lesson's suggestions.

| Organisation | Delivery almost everyone recognises | The step above that goes with it | Take care |
|---|---|---|---|
| bank | payment completed | payment with no dispute within 30 days | an instant payment and a paper slip cost different amounts |
| shop | order delivered | order with no return | December is another business |
| hospital | appointment held | problem solved with no return that week | severity changes the cost |
| city council | resident's request met | request that does not come back | areas with more problems cost more |
| library | loan | person who came back that quarter | whoever reads on the premises does not appear |
| data team | query used in a decision | decision somebody can name | automated queries inflate the total |
| waste pickers' co-operative | tonne sold | income per hour for those who work | the buyer's unit is not the members' unit |

Read the last row again. The tonne is the buyer's unit. For those who work in the co-operative, what matters is the hour. **To choose the unit is to choose whose question it is**, and that choice deserves to be made out loud.

## Neighbours that are not the same thing
**Margin per customer** compares cost with the revenue from each one. It is [aula:margemunit]. No revenue comes in here.

**Splitting shared cost** decides which part of the network goes to each area. It is [aula:alocar]. Here it appears only as a source of error in the numerator.

**Showing or charging** an area's number is [aula:showback].

**Lead time and cost per transaction** as a link between architecture and results is in [aula:custotransacao].

**Sharing a rise** among volume, use and price, by the logarithm method, is in [aula:finops]. This lesson uses the calculation without repeating the proof.

# imagine
## What the kitchen teaches beyond the two lost meals
The analogy separates making from delivering. Take it further and it shows three things that return in the rest of the lesson.

**The kitchen pays for gas with zero meals.** The rent and the stove exist before the first one. If the kitchen goes from eight to sixteen deliveries, the cost of each falls without anybody having learned to cook better.

**The two lost ones have different reasons.** One burned, and the other waited for somebody who did not come. The first belongs to the cook. The second belongs to whoever organises delivery. "Cost per meal delivered" adds the two and does not say whom to ask.

**Meals are not all the same.** One for a person with a dietary restriction costs more. If the kitchen is judged on average cost, the quickest way to improve is to stop making that one.

## Where it misleads
**Counting meals causes no quarrels.** Counting "lessons completed" does. Did somebody who watched 80% of the video complete it? And somebody who left the video running and walked away? In the kitchen the event is an object. In systems, it is a rule that somebody wrote.

**The kitchen has one product.** Most companies have many, made with the same resources, and the mix between them changes every month. A good part of the errors in this lesson is born there.

# preveja
## How much of the fall was to be expected with nobody doing anything?
The cost per thousand lessons fell by 12%. Joana wanted to celebrate, and Levi asked for calm. We can do better than ask for calm: we can calculate what fall **would have come for free**.

::: teorema The free fall
A service has a fixed cost and a cost per unit, and neither changes. At the start, the fixed part is the fraction $\varphi$ of total cost. If volume grows by the proportion $g$, average cost changes by
$$ -\,\varphi\,\frac{g}{1+g} $$
:::

::: demonstracao
Let $C$ be the initial cost and $q$ the volume. The fixed part is $\varphi C$ and the variable part, $(1-\varphi)C$. With the new volume $(1+g)q$, total cost is $\varphi C + (1-\varphi)(1+g)C$.
Divide by the new volume and compare with $C/q$. The ratio is $\dfrac{\varphi}{1+g} + (1-\varphi)$. Subtract 1: what is left is $\varphi\left(\dfrac{1}{1+g} - 1\right) = -\varphi\,\dfrac{g}{1+g}$.
:::

In May, the fixed part was 6,000 out of 10,000, or 60%. Lessons grew by 25%. The free fall is $0.60 \times 0.25/1.25 = 12\%$. It is the whole fall. **June's efficiency gain was zero**, and now that is a calculation instead of a suspicion.

| Lessons change by | Fixed part of 30% | Fixed part of 60% | Fixed part of 90% |
|---|---|---|---|
| +10% | −2.7% | −5.5% | −8.2% |
| +25% | −6.0% | −12.0% | −18.0% |
| +50% | −10.0% | −20.0% | −30.0% |
| +100% | −15.0% | −30.0% | −45.0% |
| −20% | +7.5% | +15.0% | +22.5% |

The last row is a warning for a bad year. If lessons fall by 20%, unit cost rises by 15% with the same team, the same engineering and the same care. Whoever was praised in June will be called to account in November, and both conversations will be wrong for the same reason.

The practical rule is to subtract. Observed fall minus free fall is what deserves an explanation. A team that shows −15%, when the table predicted −12%, has 3 points to talk about.

## The average enters almost everybody's decision
Swapping marginal for average looks like a beginner's mistake. Research shows that it is the dominant habit.

A survey of more than 14,000 European firms asked how they set prices. Among those that set their own price, around 75% start from **total** cost and add a margin. Only 25% start from variable or marginal cost [@altomonte2015, p. 1].

In the laboratory, the error appears without the excuse of accounting. In a game with two firms, half the groups paid an entry fee before starting. The fee was already paid and changed nothing in the decisions that followed. Prices ended up higher: the margin over marginal cost was 30% larger. The result is by Offerman and Potters, as told by Al-Najjar, Baliga and Besanko [@alnajjar2008, p. 215]; we did not read the original.

The same authors offer an uncomfortable explanation for why the error persists. In markets with differentiated products, firms that put fixed cost into the price end up charging more, competitors follow, and everybody's profit rises. The error is **rewarded** [@alnajjar2008, p. 214]. Whoever expects the market to correct the sum may wait a long time.

The argument is almost a century old. Elmar Nubbemeyer's thesis, at the University of Munich, tells how research in the first half of the twentieth century already showed firms adding a margin to a cost that included the fixed part. A bitter controversy followed. The defenders of the margin won by widening their own theory until the custom fitted inside it, and since then most economists have stopped studying how prices are actually decided [@nubbemeyer2010, p. 13]. The thesis also recalls the argument on the other side: full cost information may play a crucial role in **long-run** choices [@nubbemeyer2010, p. 15-16].

There is an honest defence of the average. Altomonte and others build a case in which charging by total cost is a rational response [@altomonte2015, p. 1]. And a company that accepts only contracts above marginal cost, one after another, discovers one day that nobody is paying the 6,000. The average is no use for the *next* decision, and the decisions taken together have to cover it.

## Unit cost headlines, translated
Sentences like these circulate in presentations. Beside each is the question it left unanswered.

| Sentence | What is missing |
|---|---|
| "We cut the cost per request by 40%" | how many requests does one screen make now? |
| "Each customer costs us 12 a month" | an average of heavy users and people who only have an account? |
| "The new system comes to 0.02 per document" | at what volume, and who checks the wrong ones? |
| "We are 30% cheaper than the sector average" | the same inclusion rule and the same mix? |
| "AI solves it for a tenth of the price of a person" | and the cases that go back to a person? |
| "The cost per lesson has fallen three years running" | how much was volume, and how much was the supplier's price list? |

None of these sentences is a lie. Each is a fraction with an agreement left out. The habit that protects you is short: faced with a unit cost, ask **per unit of what, adding up what, at what volume**. Whoever calculated with care answers at once and is glad of the question.

## Other prediction errors
**Assuming the average adds up similar costs.** It puts together a recorded lesson, which costs next to nothing per learner, and a live one.

**Assuming the denominator is more reliable than the numerator.** The bill comes from outside and has been audited. The count of lessons came out of a query one person wrote in an afternoon.

**Assuming a lower unit cost is a lower bill.** The two can go in opposite directions for years, as the case of language models shows in "Break it on purpose".

# rodar
## The real chart has teeth
The minutes of the meeting asked for the fixed part. Levi found 6,000. Joana added a line: "that holds up to 90 thousand lessons; after that we need one more video server and another licence, 4,000 a month".

The smooth curve of the first pass becomes a saw. Redo it in pencil: for each volume, add the fixed part, the 80 per thousand and, above 90 thousand, another 4,000.

| Lessons, thousands | Month's cost | Cost per thousand | Cost of the next thousand |
|---|---|---|---|
| 40 | 9,200 | 230.0 | 80 |
| 50 | 10,000 | 200.0 | 80 |
| 62.5 | 11,000 | 176.0 | 80 |
| 75 | 12,000 | 160.0 | 80 |
| 90 | 13,200 | 146.7 | **4,080** |
| 91 | 17,280 | 189.9 | 80 |
| 120 | 19,600 | 163.3 | 80 |
| 150 | 22,000 | 146.7 | 80 |

The best unit cost in the table, 146.7, happens at 90 thousand lessons, **one step before** the worst increase. A team celebrating the record is sitting on the edge of the step. And the partner's offer, which paid 100 per thousand, changes sign: with 75 thousand lessons of its own, the extra 20 thousand take the total to 95 and bring in the 4,000. The gain of 400 becomes a loss of 3,600 a month.

```svg alt="Average cost per thousand falls from 238 to 146.7 at 90 thousand lessons, jumps to 191 and falls again. A dashed line at 80 marks the next thousand" legenda="Follow the blue line. The green dot is the best number in the series and sits right before the jump. The dashed line shows that the next thousand costs 80 everywhere except at the step."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M56 200.0H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="205.0" font-size="15" text-anchor="end" fill="#a9b7c6">80</text><path d="M56 140.0H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="145.0" font-size="15" text-anchor="end" fill="#a9b7c6">140</text><path d="M56 80.0H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="85.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="82.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="212.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">90</text><text x="342.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">140</text><text x="214" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">lessons in the month, thousands</text><path d="M76.8 42.1L80.2 47.3L83.6 52.2L86.9 56.8L90.3 61.1L93.7 65.2L97.1 69.0L100.5 72.6L103.8 76.0L107.2 79.3L110.6 82.4L114.0 85.3L117.4 88.1L120.7 90.7L124.1 93.2L127.5 95.7L130.9 98.0L134.3 100.2L137.6 102.3L141.0 104.3L144.4 106.2L147.8 108.1L151.2 109.9L154.5 111.6L157.9 113.3L161.3 114.9L164.7 116.4L168.1 117.9L171.4 119.4L174.8 120.7L178.2 122.1L181.6 123.4L185.0 124.6L188.3 125.8L191.7 127.0L195.1 128.1L198.5 129.2L201.9 130.3L205.2 131.4L208.6 132.4L212.0 133.3" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M212.0 88.9L215.9 90.7L219.8 92.5L223.7 94.2L227.6 95.8L231.5 97.4L235.4 99.0L239.3 100.5L243.2 102.0L247.1 103.4L251.0 104.8L254.9 106.1L258.8 107.4L262.7 108.7L266.6 109.9L270.5 111.1L274.4 112.3L278.3 113.4L282.2 114.5L286.1 115.6L290.0 116.7L293.9 117.7L297.8 118.7L301.7 119.7L305.6 120.6L309.5 121.6L313.4 122.5L317.3 123.4L321.2 124.2L325.1 125.1L329.0 125.9L332.9 126.7L336.8 127.5L340.7 128.3L344.6 129.1L348.5 129.8L352.4 130.6L356.3 131.3L360.2 132.0L364.1 132.7L368.0 133.3" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M212.0 133.3V88.9" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 4"/><path d="M56 200.0H376" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6"/><circle cx="140.5" cy="104.0" r="6" fill="#e6edf3"/><circle cx="212.0" cy="133.3" r="6" fill="#34d399"/><text x="130.5" y="124.0" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">June: 176</text><text x="204.0" y="159.3" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">146.7</text><text x="224.0" y="84.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">next step: 4,000</text><text x="318" y="190.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">next: 80</text></svg>
```

Hence the sentence missing from Joana's reply to the partner. "While the current setup can hold that volume" needs a number: *up to 90 thousand lessons in total*.

## Three ways to find the fixed part, and how far to trust each
"Levi found 6,000." How? There are three routes, and it is worth using two.

**Read the bill line by line.** For each item, ask: *if there are no lessons tomorrow, does this go on being charged?* A reserved database, yes. Video streaming, no. It is the best route and the slowest. It also shows who could switch each item off.

**Compare the busiest month with the quietest.** The school has six months, with lessons in thousands and the bill:

| Lessons | 48 | 50 | 55 | 58 | 60 | 62.5 |
|---|---|---|---|---|---|---|
| Bill | 9,900 | 10,000 | 10,350 | 10,700 | 10,900 | 11,000 |

Between the extremes, 14.5 thousand more lessons cost 1,100 more: 75.9 per thousand. The fixed part is $11{,}000 - 62.5 \times 75.9 = 6{,}259$. It takes a minute and uses only two points. If one of them was a strange month, the whole sum is strange.

**Fit a line to all six.** A spreadsheet does this with its slope and intercept functions. Result: 81 per thousand and 5,973 fixed. The margin of error of the slope is 13 either way, and of the fixed part, 740. The true fixed part could be 5,300 or 6,700.

All three agree at around 6,000, and the agreement is worth more than the precision of any one of them. Three warnings about the line:

- it assumes nothing changed in the period. If the team switched databases in April, there are two lines;
- it sees only the range observed, from 48 to 62.5 thousand. The step at 90 thousand appears in no data at all. Only Joana knew about it;
- if the school grows every month and the cloud raises prices every month, the line blames the price rise on the lessons.

The second warning is the most expensive. **The data shows the slope, and the person who maintains the system shows the step.**

## Separate what is used from what is kept ready
June's average charges each lesson for part of the capacity nobody used. You can take that part out and show it separately. Robert Kaplan and Steven Anderson propose dividing the cost of the structure by its **practical capacity**, what it can deliver under normal conditions, instead of dividing by what was used. As a starting point they suggest 80% to 85% of theoretical capacity, and note that being right to within 5% to 10% is good enough [@kaplan2005].

At Pororoca, practical capacity is 90 thousand lessons.

1. Cost of the structure per thousand *possible* lessons: $6{,}000/90 = 66.7$.
2. Cost of serving a thousand lessons: $66.7 + 80 = 146.7$.
3. Idle capacity in June: $90 - 62.5 = 27.5$ thousand lessons, which cost $27.5 \times 66.7 = 1{,}833$.
4. Check: $62.5 \times 146.7 + 1{,}833 = 11{,}000$.

| | May | June |
|---|---|---|
| cost per thousand, with structure by capacity | 146.7 | 146.7 |
| idle capacity | 2,667 | 1,833 |
| bill | 10,000 | 11,000 |

The first row has not moved. The school makes a lesson exactly as it did before. The second tells the true good news: 833 of slack found a use. These are two messages for two people. Efficiency is a conversation with engineering. Idle capacity is a conversation with whoever decides how much to sell and how much to contract.

Beware of a hasty reading. Slack is also protection for the peak day. The question of how much of it is waste is in [aula:finops].

## Going down costs more than going up
The model assumes the fixed part stays still and the variable part follows. In real companies' accounts, the descent is slower than the climb.

Anderson, Banker and Janakiraman found, in United States firms, that selling and administrative expenses rise on average by 0.55% when revenue rises by 1%, and fall only 0.35% when it drops by 1% [@anderson2003]. In Brazil, Medeiros, Costa and Silva repeated the test with 198 firms over 17 years: 0.55% on the way up and 0.30% on the way down [@medeiros2005, p. 47, 52-53]. Both studies deal with administrative expenses, and not with cloud.

The reason is human before it is technical. Dismissing people, ending contracts and shutting down systems cost money and hurt, and whoever decides waits to see whether volume returns.

In the cloud, the habit takes another form. The automatic adjustment that turns machines on has been tested many times, because without it the service goes down. The one that turns them off has been tested little, because without it nothing goes down. Check yours: compare the cost per unit of a busy day with that of the following Sunday. If Sunday costs three times as much per lesson, the part you call variable only varies upwards.

A consequence for targets: a single unit number punishes twice whoever loses volume, through the arithmetic and through the slowness of the descent. Agree beforehand what is expected in a fall.

## The mix changes, and the average changes with it
The school sells two types of lesson. Made-up figures, per thousand lessons:

| | May | June |
|---|---|---|
| recorded, thousands | 40 | 60 |
| cost per thousand recorded | 150 | 155 |
| live, thousands | 10 | 2.5 |
| cost per thousand live | 400 | 420 |
| **average cost per thousand** | **200** | **165.6** |

Both types became **dearer**, and the average fell by 17%. What fell was the proportion of live lessons. The average tells the story of a school that became efficient. The table tells that of a school that lost three quarters of its live lessons and got worse at both.

The remedy is a question: *what would June have cost if each type cost what it did in May?* With 60 and 2.5, it comes to $60 \times 150 + 2.5 \times 400 = 10{,}000$. The real bill was $60 \times 155 + 2.5 \times 420 = 10{,}350$. With the mix held still, June became 3.5% dearer.

The phenomenon has a name and a lesson of its own, [aula:taxabase]. For unit cost, keep the rule: **if the mix has changed by more than 10%, the average does not go to the meeting without the table by type.** The 10% is ours.

# linhas
## Line 1: four tests for a unit
"Lesson completed, counted the same way by Data and by Finance." The line describes an agreement. These are the tests that tell you whether it holds.

**Double count.** Two areas count the same month, without talking. At Pororoca, Data found 50,000 and Finance, 51,300. The difference of 2.6% has to be explained before it is accepted: they were complimentary lessons. Decide whether they go in, write it down and count again.

**Doubling.** If the business doubles, does the unit double? Registered learners do not: old accounts stay. Completed lessons do.

**Action.** Can somebody on the team change the cost of this unit next month? "Learner who moved up a level" fails. It is still useful for senior management, at another pace.

**Cheap trick.** What is the cheapest way to improve the number without helping anyone? For completed lessons, it is to split each lesson in two. If the trick takes little effort, agree the safeguard now: a lesson lasts between 20 and 60 minutes.

The fourth test is what separates a measure from a target. The whole subject is in [aula:goodhart]. Here one shortcut will do: write the trick on the same sheet as the definition. Whoever reads it knows what to look for.

## Lines 2 and 3: what goes into the numerator, and what left without notice
"10,000 for cloud." The numerator has more choices than it seems.

| Choice | Effect on the number | Agree |
|---|---|---|
| commitment discount | lands in the month of purchase or spreads over the term | spread over the term |
| shared cost | including raises it, excluding lowers it | include, with the rule from [aula:alocar] |
| service that left the cloud | the cloud bill falls, the supplier's rises | add both |
| people's work | raises it a lot and varies little | a separate line |
| promotional credit | falls now, returns later | show the price without the credit |

The third row misleads the most people. The team swaps its own database for a contracted service. The cloud cost per lesson falls by 15%, and nobody adds the new subscription, which another area pays. Keep a **numerator diary**: a dated list of what came in and what went out. Without it, nobody can compare March with September.

There is a case in which changing the way you pay changes the very shape of the cost. A 2025 study compared the price of one processor at Amazon in three forms. Per second, the virtual machine cost 41% of the price of the on-demand function, and the managed container, 48% [@lin2025, p. 1]. The function charges only when it works. The machine charges all the time.

So who wins? Let $u$ be the fraction of the time the machine is working. The cost per *useful* second of the machine is $0.41/u$ of the function's price. The two tie when $u = 41\%$. Below that, the function comes out cheaper per unit; above it, the machine. The sum leaves out the fee per call and the work of maintaining the machine, which pull towards the function.

The same service, with the same code, has a low or high unit cost depending on traffic. In a study of a sensor platform, the pay-per-use option had the lowest cost per thousand requests in every test. In one of them, the fixed set of machines would have had to serve 2.24 times more requests in the same time to break even [@chadha2022, p. 6]. Comparing the unit cost of two architectures without stating the volume is comparing two points on different curves.

## The window: May's cost may have bought August's lessons
"May: 10,000. May: 50,000 lessons." The sheet assumes that one month's cost served the same month's lessons. Often it did not.

In August the school converts 300 new lessons into several video formats. It costs 2,400, all at once. They will be watched for a year. If the conversion goes entirely into August, the cost per thousand rises by 38 that month, with 62.5 thousand lessons, and somebody will ask what happened. Spread over twelve months, it is 200 a month, or 3.2 per thousand.

| Type of cost | Window that makes sense |
|---|---|
| processing a person's request | the same day |
| converting or preparing content | the useful life of the content |
| training a model of your own | the time until the next training |
| migrating to another system | outside the unit, on a project line |
| storing what has already been delivered | grows for ever: track it separately |

The last row is treacherous. Each completed lesson leaves a record that will be stored for years. The cost of storage belongs to the lessons of *all* past months and is divided by *this* month's lessons. In a school that stops growing, unit cost rises every month without anything getting worse. Take storage out, and the curve speaks of the present again.

Spreading a cost over time for an internal decision is a management choice. The accounting rule for the balance sheet is another, covered in [aula:ativo] and [aula:depreciar], and it is the accountants who decide on it.

## Line 4: the average of the ratios and the ratio of the averages
Two rates, one division. But a division of what by what, when there are several parts? Take three classes at the school.

| Class | Cost | Lessons, thousands | Cost per thousand |
|---|---|---|---|
| A | 6,000 | 40 | 150 |
| B | 3,000 | 10 | 300 |
| C | 1,000 | 2 | 500 |
| total | 10,000 | 52 | ? |

Add everything up and divide: $10{,}000/52 = 192$. Take the average of the last column: $(150 + 300 + 500)/3 = 317$. Both sums exist in the spreadsheets of serious people, with the same name in the heading.

::: teorema The distance between the two averages
Let $r_i = c_i/q_i$ be the unit costs of $n$ parts, with simple average $\bar r$, and $\bar q$ the average of the quantities. Let $R = \sum c_i/\sum q_i$. Then
$$ \bar r - R = -\,\frac{\operatorname{cov}(q, r)}{\bar q} $$
with the covariance calculated with divisor $n$.
:::

::: demonstracao
Since $c_i = q_i r_i$, we have $R = \dfrac{\tfrac1n\sum q_i r_i}{\bar q}$. The average of the product is the covariance plus the product of the averages: $\tfrac1n\sum q_i r_i = \operatorname{cov}(q,r) + \bar q\,\bar r$.
Divide by $\bar q$: $R = \bar r + \operatorname{cov}(q,r)/\bar q$. Move $\bar r$ to the other side.
:::

When large parts are cheaper, the covariance is negative, and the simple average sits **above** the overall ratio. That is the more common case, because size dilutes the fixed part.

Which one to use? It depends on the question. "What does one of the school's lessons cost?" asks for the overall ratio: each lesson counts once. "What does a lesson cost in the typical class?" asks for the simple average: each class counts once. Both answer something. The disaster is to switch from one to the other in the middle of a series, and the next part shows a real case in which that seems to have happened.

## Line 4, again: what is the margin of error?
A unit cost looks exact because both numbers are counted rather than estimated. But the question "did it fall?" compares two months, and each month is a sample of good and bad days.

The numerator and the denominator vary together, and that helps. Alex Deng and others, at Microsoft, set out the usual method, called the **delta method**, for the error of a ratio between two averages [@deng2018]. With $n$ independent days, daily cost with deviation $s_c$, daily volume with deviation $s_q$, correlation $\rho$ and average volume $\bar q$:

$$ \mathrm{error}(R) \approx \frac{1}{\bar q\,\sqrt{n}}\,\sqrt{s_c^2 - 2R\,\rho\,s_c\,s_q + R^2 s_q^2} $$

An example with 30 days: average volume of 2,083 lessons a day, deviation of 420, cost with a deviation of 60, correlation of 0.8 and $R = 0.176$ per lesson.

1. $s_c^2 = 3{,}600$.
2. $2R\,\rho\,s_c\,s_q = 2 \times 0.176 \times 0.8 \times 60 \times 420 = 7{,}096$.
3. $R^2 s_q^2 = 0.03098 \times 176{,}400 = 5{,}464$.
4. The square root of $3{,}600 - 7{,}096 + 5{,}464 = 1{,}968$ is 44.4.
5. Divide by $2{,}083 \times \sqrt{30} = 11{,}409$: an error of 0.0039 per lesson, or **3.9 per thousand**.

Twice that gives about 8 per thousand either way. A fall of 24 clears it comfortably. A fall of 5, celebrated the following month, is within the wobble. Consecutive days resemble each other, and so the true error is larger than the formula's. Treat the result as a floor.

Remember the size: with one month of data, changes of 2% or 3% in unit cost rarely deserve a meeting.

## The next thousand costs 80 at what time of day?
"Each extra thousand lessons adds 80" is also an average, hidden inside the word marginal. The school has hours.

In the small hours, the servers are on and empty. A thousand more lessons cost the streaming, say 45. At seven in the evening, when everybody leaves work, a thousand more lessons may require another machine, and cost 45 for streaming plus 130 for capacity. If a quarter of the new lessons arrive at the busy hour, the average is $45 + 0.25 \times 130 = 77.5$, close to Levi's 80.

The partner's offer changes face once you know this. A thousand lessons for a company that trains its night shift are worth having even at 50. The same thousand at seven in the evening lose money at 100, because they cost 175.

You do not need a cost for each hour of the day. You need to know **whether the next unit falls on the peak**, because the peak decides the size of what is kept running. It is the same idea as charging for reserved capacity, in [aula:showback].

## Spend fewer hours, or pay less for the hour
"Bring the next thousand down from 80 to 72" can be done in two ways, and each has an owner. The 80 is a product: 40 machine hours per thousand lessons, at 2 an hour. The economics of production has separated the two factors since Farrell, in 1957. To be **technically efficient** is to be unable to use less input without delivering less. To be **price efficient** is to use the cheapest combination of inputs, given their prices. Together, the two lead to the lowest possible cost per unit [@erol2026, p. 2].

| Route to 72 | What changes | Who does it | Risk |
|---|---|---|---|
| 36 hours at 2.00 | the design of the system | engineering | the lesson freezes |
| 40 hours at 1.80 | the contract | procurement and the central team | being tied to a volume |

Unit cost does not tell the two apart. A team that got worse, from 40 to 44 hours, and obtained a 20% discount shows $44 \times 1.60 = 70.4$ and seems to have met the target. When the contract ends, it will be $44 \times 2 = 88$. Publish hours per thousand lessons beside cost per thousand lessons. The first is what engineering learned. The second includes what the price list did for it. The order between reducing use and reducing price belongs to [aula:otimizar].

## The target that moves with volume
Otto wanted a target for July. The meeting's first two proposals were a ceiling, 10,000, and an average, 176 per thousand. With the fixed part and the next thousand in hand, there is a third, better than both: **the bill expected for whatever volume comes**.

$$ \text{expected}(q) = 6{,}000 + 80\,q $$

| Lessons in July, thousands | Ceiling | Target of 176 per thousand | Expected bill |
|---|---|---|---|
| 50 | 10,000 | 8,800 | 10,000 |
| 62.5 | 10,000 | 11,000 | 11,000 |
| 75 | 10,000 | 13,200 | 12,000 |
| 88 | 10,000 | 15,488 | 13,040 |

Read the rows. With 50 thousand lessons, the average target demands 8,800, impossible without cutting structure. With 88 thousand, it accepts 15,488 when 13,040 would do, and a waste of 2,400 passes for success. The average target is too hard when the school shrinks and slack when it grows.

The expected bill does not have that defect. If July brings 75 thousand lessons and the bill is 12,300, the difference to explain is 300, and not 2,300 or −900. Accounting calls this a flexible budget. Forecasting and variance control have a lesson of their own, [aula:preverc].

An improvement target can now be stated about the parameters: "bring the next thousand down from 80 to 72 by December" or "reduce the fixed part to 5,500 at renewal". Both sentences have an owner. "Lower the unit cost" does not, because half of it depends on how many learners turn up.

## Line 5: "what did it buy?" when the attempt can fail
"Why did we spend 1,000 more?" becomes harder when the unit can go wrong. That is the case of a language model, which the last part of the first pass brought up: each attempt costs money, and only some of them solve the problem.

Researchers at Stanford gave the measure a name. The **cost-of-pass** is the cost of one attempt divided by the chance that it succeeds, $c/p$. The logic is that of repeating until you get it right: with a chance $p$ at each independent attempt, it takes $1/p$ attempts on average [@erol2026, p. 4]. The measure changes the winner. Cheap models win at basic sums, and models that reason longer and cost more per word win on hard problems [@erol2026, p. 7].

The formula assumes two things Pororoca does not have: that repeating helps, and that somebody notices at once that the answer is wrong. At the school, an unsolved question goes to a person, at a cost $h$. The sum becomes a different one.

::: teorema Try once and hand over
With cost $c$ per attempt, chance of success $p$ and human cost $h$ per failure, each solved question costs on average $c + (1-p)\,h$. Between A and B, with $p_A > p_B$, model A wins if, and only if,
$$ h > \frac{c_A - c_B}{p_A - p_B} $$
:::

::: demonstracao
Every question pays $c$. A fraction $1-p$ also pays $h$, and in the end all are solved. A wins when $c_A + (1-p_A)h < c_B + (1-p_B)h$. Collect the terms in $h$: $c_A - c_B < (p_A - p_B)\,h$. Divide by $p_A - p_B$, which is positive.
:::

With A at 0.90 and an 80% success rate, and B at 0.60 and 50%, the border is $0.30/0.30 = 1$.

| | Model A | Model B | Winner |
|---|---|---|---|
| cost-of-pass, $c/p$ | 1.125 | 1.20 | A |
| with a person at 0.50 | 1.00 | 0.85 | **B** |
| with a person at 1 | 1.10 | 1.10 | tie |
| with a person at 4 | 1.70 | 2.60 | A |

The first row and the second disagree. The unit published in a paper is not the unit of your operation, because the failure goes somewhere else. The worst case is still missing: the wrong answer that **nobody** notices. It does not pay $h$. It pays with a learner who memorised the wrong rule, and that cost is in none of the rows. Measure the rate of silent error on a sample before choosing by price.

```svg alt="Two rising lines. Model A starts at 0.90 and reaches 1.70. Model B starts at 0.60 and reaches 2.60. They cross when the person costs 1" legenda="The vertical axis is the cost of each question resolved in the end. To the left of the crossing the cheap attempt wins. To the right, the one that fails less wins. What decides is the cost of the failure."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M56 214H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="219" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M56 148H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="153" font-size="15" text-anchor="end" fill="#a9b7c6">1</text><path d="M56 82H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="87" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><text x="56" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="212" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="290" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="368" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="214" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">cost of a person per failure</text><path d="M56 154.6L368 101.8" stroke="#6aaeff" stroke-width="4"/><path d="M56 174.4L368 42.4" stroke="#f472b6" stroke-width="4" stroke-dasharray="8 5"/><circle cx="134" cy="141.4" r="7" fill="#facc15"/><text x="138" y="123.39999999999998" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">tie at 1</text><text x="314" y="139.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">A: fails less</text><text x="250" y="51.400000000000006" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">B: cheaper to ask</text></svg>
```

# quebre
## The cost of a Brazilian student: a twenty-year-old indicator read from the inside
Brazil has a very rich example of a public unit cost. Since 2002, by a decision of the Federal Court of Accounts, each federal university reports its current cost per **equivalent student** [@tcu2016, p. 1]. The number appears in reports, in the press and in comparisons with private universities. It is worth opening it with the four questions from the definition.

**What is counted?** The name misleads: an equivalent student is not an enrolled student. For undergraduates, the formula starts from those who *graduated* that year: graduates times the length of the course, with an addition for retention. It adds a quarter of the difference between those who entered and those who graduated, times the length. Then it multiplies by the weight of the field. Each master's, doctoral and medical residency student counts as two [@tcu2016, p. 4].

Work it out for a fictional four-year course, with 12% retention and a weight of 1.

| Situation | Entered | Graduated | Equivalent students |
|---|---|---|---|
| mature course | 100 | 60 | 308.8 |
| the same, with more graduations | 100 | 80 | 378.4 |
| the same, with more places | 140 | 60 | 348.8 |
| new course, nobody has graduated | 100 | 0 | 100.0 |

Each additional graduation adds 3.48. Each additional entrant adds 1. The new course has people in the classroom and hardly appears in the denominator: its cost per student looks three times higher. The Ministry of Education itself warns that universities less than ten years old stand apart from the average for this kind of reason [@mec2019, p. 2].

The choice is not a foolish one. Counting graduates means climbing the staircase, from enrolment to delivery. The price is that the number mixes cost with drop-out, and whoever reads "it became expensive" does not know which of the two changed.

**What is added up?** All current expenses, minus pensions, court awards and seconded staff. Of the university hospital, 35% stays in [@tcu2016, p. 2]. The percentage is the same for all, whether the hospital is large or small, more devoted to teaching or to care. Research, outreach, museum and orchestra stay in.

The size of the effect was measured at a single university. For the University of Brasília, in 2002, the court's method gave 12,657 reais per student. The university's own method, which counted only what has a direct impact on teaching and divided by undergraduates, gave 6,291 [@soares2005, p. 9]. Same place, same year, **half the cost**. Soares and Cericato found at least four methodologies in use in the country and conclude that comparing institutions demands caution [@soares2005, p. 1].

## The series that seems to have changed its sum halfway through
The ministry's report for 2018 contains ten years of national averages: current cost, equivalent students and cost per equivalent student, each on its own page [@mec2019, p. 7-12]. With the theorem from the previous part in hand, we can make a check the document does not make: divide the first page by the second and compare with the third.

| Year | Average cost ÷ average students (our sum) | Published cost per student | Difference |
|---|---|---|---|
| 2009 | 14,058 | 12,316 | −12% |
| 2012 | 16,575 | 16,626 | 0% |
| 2014 | 20,229 | 20,130 | 0% |
| 2015 | 19,326 | 20,159 | +4% |
| 2016 | 19,483 | 23,826 | **+22%** |
| 2017 | 20,999 | 20,999 | 0, to the cent |
| 2018 | 21,221 | 21,221 | 0, to the cent |

In 2017 and 2018, the published number is exactly the ratio of the averages, to the second decimal place. From 2009 to 2016, it is not. The pattern is compatible with a change in the way of aggregating: before, the average of each university's unit cost; after, the total divided by the total. **This is our inference, made with the report's rounded figures.** The document does not say so, and there may be another explanation, such as data corrected in one table and not in the other.

The effect is large. Whoever reads the published series sees the cost per student **fall** by 12% from 2016 to 2017. Whoever uses the same sum in both years sees it **rise** by 8%. Nothing suggests bad faith. What was missing was a note beside the chart saying how it was calculated.

```svg alt="Two lines from 2009 to 2018. The published one peaks at 23,826 in 2016 and falls to 20,999 in 2017. The one recalculated here goes from 19,483 to 20,999. In 2017 and 2018 the two coincide" legenda="Look at 2016 and 2017. The red line falls and the green one rises, with the same source tables. From 2017 on they are one line. Source: education ministry report; the green line is this lesson's own division."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M58 216H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="221.0" font-size="15" text-anchor="end" fill="#a9b7c6">12k</text><path d="M58 157H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="162.33333333333334" font-size="15" text-anchor="end" fill="#a9b7c6">16k</text><path d="M58 99H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="103.66666666666667" font-size="15" text-anchor="end" fill="#a9b7c6">20k</text><path d="M58 40H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">24k</text><text x="62" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2009</text><text x="164" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2012</text><text x="266" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2015</text><text x="368" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2018</text><path d="M62 185.8L96 165.5L130 154.1L164 148.9L198 118.6L232 95.3L266 108.6L300 106.2L334 84.0L368 80.8" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="8 5"/><path d="M62 211.4L96 177.6L130 160.7L164 148.2L198 129.6L232 96.8L266 96.3L300 42.6L334 84.0L368 80.8" fill="none" stroke="#fb8b8b" stroke-width="4"/><circle cx="62" cy="211.4" r="4.5" fill="#fb8b8b"/><circle cx="96" cy="177.6" r="4.5" fill="#fb8b8b"/><circle cx="130" cy="160.7" r="4.5" fill="#fb8b8b"/><circle cx="164" cy="148.2" r="4.5" fill="#fb8b8b"/><circle cx="198" cy="129.6" r="4.5" fill="#fb8b8b"/><circle cx="232" cy="96.8" r="4.5" fill="#fb8b8b"/><circle cx="266" cy="96.3" r="4.5" fill="#fb8b8b"/><circle cx="300" cy="42.6" r="4.5" fill="#fb8b8b"/><circle cx="334" cy="84.0" r="4.5" fill="#fb8b8b"/><circle cx="368" cy="80.8" r="4.5" fill="#fb8b8b"/><text x="292" y="40.55199999999999" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">23,826</text><text x="84" y="64" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">published</text><text x="258" y="150" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">our division</text><text x="214" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">reais per equivalent student, nominal</text></svg>
```

## The cost fell, and what else fell?
The same report states that, from 2009 to 2017, equivalent students grew by 89% and current cost, with inflation already taken out, by 68% [@mec2019, p. 4]. Divide: $1.68/1.89 = 0.89$. The real cost per equivalent student **fell by 11%**. By the free fall theorem, a fixed part of 23% would explain the whole fall, with no new efficiency at all: $0.23 \times 0.89/1.89 = 11\%$.

Before repeating that 11%, check where it comes from. In the report's own table, the **average per institution** goes from 17,834 to 26,020 equivalent students over the same period, and that is 46%, not 89% [@mec2019, p. 8]. The 89% may be the total for the network, which gained universities in those years, or it may come from another base. The text doesn't say. Use the sum above as an exercise on the stated numbers, and not as a measure of what happened.

Look at another page. The undergraduate success rate went from 57% to 44% between 2009 and 2018 [@mec2019, p. 20]. The ministry's text recalls that the network expanded fast and cites large intakes and student mobility among the causes of the drop [@mec2019, p. 5].

Nothing here authorises the sentence "it became cheaper because it got worse". These are averages, in years of expansion, and the success rate of a network with many new courses falls for the same arithmetical reason as the course in the table. What can be said is plainer: **unit cost alone does not distinguish efficiency from loss.** The two columns need to be on the same page.

## When the denominator is written by whoever is being measured
In hospitals, the unit of output was created to solve the problem of the different meal. Each admission goes into a group of similar diagnoses, and each group has a weight according to its typical cost. The idea is to compare hospitals that treat different cases.

In 1988, a rule change suddenly altered the payment for groups that made up 43% of admissions in the United States public programme for older people. Leemore Dafny used the change as an experiment. Hospitals did not admit more people in the groups that now paid better, and hardly changed the treatment. They changed the **classification**: they recorded the same patients in dearer groups, and received from 330 to 425 million dollars more a year [@dafny2003, p. 1].

The weight also goes wrong without anybody cheating. Thorpe, Cretin and Keeler tested that system's weights and dealt with a known compression: expensive cases were given too low a weight, and cheap ones too high [@thorpe1988, p. 1]. One of the possible causes is accounting. The cost of nursing was assumed to be equal for everyone per day in hospital, and severely ill patients need more of it.

Translate that to the school. If you give a live lesson a weight of 3 because "it costs about three times as much", two things may happen. The weight is wrong, and one of the teams looks expensive for ever. Or the weight is right, and somebody starts calling "live" a recorded lesson with an open chat.

## Six files become one, and productivity plunges by 86%
The United Kingdom merged six social benefits into one. Where there had been six files per household, there was now one. The intention was to end duplicated work.

The statistics office measured that administration's output by the **number of case files**. The 2025 review worked out the absurdity: if all files cost the same and inputs stood still, the measure would show a fall in productivity of up to 86%. For that reason the office switched the indicator off in 2018, so as not to publish a misleading picture, and returned to the convention of assuming that output is worth what it costs [@ons2025, p. 44].

This happens every week in engineering. The app's home screen made six calls to the server. The team puts them into one. The bill falls by 30%, the app becomes faster, and the **cost per call quadruples**: $0.70 \div (1/6) = 4.2$. Whoever watches the indicator sees a disaster in the best work of the quarter.

The defence is to choose as a unit something the team *does not redesign* while improving the system. Call, query, message and file are pieces of the design. A completed lesson and a family served exist on the outside. When you must use an internal piece, note in the diary the date on which the design changed and do not compare across it.

## Two hospitals, the same procedure
Flávia Colares's dissertation, at the Federal University of Minas Gerais, shows a unit cost done well and what it allows you to ask. She measured the cost of an endoscopic procedure in two public hospitals in Belo Horizonte by the time method: each resource gets a cost per minute of practical capacity, 20% below the theoretical one, and each stage consumes minutes read from patient records.

Hospital A spent 4,994 reais per procedure, and B, 4,582. That is a difference of 9%. The study does not stop at that number. At A, the procedure took 275 minutes on average, against 201 at B. And B did twice as many a year, about 149 against 74 [@colares2022, p. 63].

Return to the queue of explanations. Is B more efficient because it does more, or does it do more because more straightforward cases are sent there? A is a teaching hospital: some of the extra minutes may be training people. With the value per minute laid open, the conversation is about the stages. With a single number, it would be about which hospital to close.

The work also records the cost of measuring: paper records, systems that do not talk to each other, resources with no time log. In our reading, measuring every procedure in a hospital by the minute is not workable. Measuring two well, once, teaches more than an annual average of them all.

## One yardstick for competing and another for buying
The database community has lived for decades with the question "what if the supplier builds a machine to win the test?". Its solution deserves to be copied.

The sorting tests descended from the 1985 article have **two categories**. One is for commercial systems, which anybody can buy and use for other things. The other is for systems made to measure for the test [@gray2005, p. 2]. Both publish results. Nobody pretends they are the same thing.

There is even a measure that turns the fraction upside down: instead of "what does it cost to sort a million records", it asks "how much can be sorted for a penny" [@gray2005, p. 2]. The two say the same in theory. In practice, the second stops a nine-million-dollar machine from winning by brute force.

Bring both ideas home. When a team shows a record unit cost, ask in which category it was obtained: in normal operation, with monitoring, backups and public holidays, or in a demonstration. And try turning the fraction upside down with senior management: "with a thousand, how many lessons do we serve?" Many people who do not react to 0.176 understand 5,700 lessons at once.

## The price of the unit collapses, and the bill rises
Language models offer the most recent case of an old confusion. Researchers at MIT gathered prices and scores in standard tests. For the **same level** of performance, the price fell 5 to 10 times a year. In the same period, the cost of running **frontier** models rose 3 to 18 times a year, because they are bigger and spend more words reasoning [@gundlach2026, p. 1]. It is a paper not yet published in a journal.

Both sentences are true at the same time. The unit "question answered at 2024 quality" became cheaper. The unit "question answered by the best model available" became dearer. A director who hears "AI falls tenfold a year" and sees the bill triple is not looking at a mistake. The team climbed a step, and the unit changed without changing its name.

That is why the unit's agreement needs to state the **minimum quality**, in a test that can be repeated. "Cost per question solved, with at least 90% approval in a sample of 200 checked by teachers." Without it, a change of model becomes a fall or a rise in cost, depending on who is counting.

When the unit gets cheaper, it also gets used more. If each question costs a tenth and learners ask twenty times as many, the bill doubles. Unit cost tells you whether the service became more efficient. It promises nothing about the total.

## Carbon copied the fraction and added two safeguards
The specification for the carbon intensity of software, which became an international standard, has the same shape as this lesson: total emissions divided by a functional unit [@sci]. Whoever wrote it knew the tricks and put in two safeguards that unit cost usually lacks.

**Comparison requires an identical method.** To say that an action reduced the intensity, the baseline must be calculated with the same measurements, assumptions, models and unit, leaving out only the action. It is the answer to the case of the universities.

**Offsetting does not count.** Buying carbon credits does not improve the score. Only emitting less per unit does. For cost, the equivalent would be to forbid a promotional credit, or an expense pushed to another area, from appearing as an improvement.

The standard also asks you to count the energy of what was *reserved*, and not only of what was used, which includes idle capacity. If your organisation already calculates cost per completed lesson, carbon per completed lesson uses the same denominator, and the two curves together show when saving money and saving energy stop walking side by side.

## Why unit cost falls over time
A team presents three years of falls and says "we learned". It may be so. Nagy and others compared six laws that try to predict unit cost, with data on 62 technologies. The one that assumes learning, in which cost falls with *cumulative* production, predicted best. The one that assumes only the passage of time was almost level. The reason is that production tends to grow exponentially, and then the two explanations draw the same curve [@nagy2012, p. 1].

The consequence is uncomfortable. If not even 62 long series separate learning from time well, your twelve months will not. Add to that the supplier who lowers prices and the volume that dilutes the fixed part. Before crediting the fall to the team, go through this queue:

| Explanation | How to test it |
|---|---|
| volume | subtract the free fall |
| mix | redo it with the old mix |
| supplier's price | redo it with the old price list |
| numerator that left | read the numerator diary |
| unit that changed | compare the written definition |
| quality that fell | read the step above |
| improvement somebody made | whatever is left, with the date and name of the change |

The last row receives the remainder, and not the beginning. The order matters: whoever starts there always finds a good story.

## Who loses when the unit becomes a target
**Whoever costs more to serve.** A deaf learner needs an interpreter and checked captions. Under a target per lesson, they worsen the class's indicator. If the unit is going to become a target, take those costs out of the average and protect them on a line of their own, with the name of the right they guarantee.

**Whoever does the work the unit does not count.** The teacher who telephones the learner who disappeared produces no "completed lesson" in that hour. In a hospital, the conversation with the family has no code.

**Whoever receives the cost pushed out.** An automatic assistant that answers fast and badly reduces the school's cost per question and increases the time of whoever asked three times. That time belongs to somebody else, and so it is not in the sum.

**Whoever is small.** Comparing the unit cost of a class of 30 with that of a class of 3,000 measures size. The public health system's price list shows the problem from another side: in public hospitals in Belo Horizonte, a dissertation estimated at 4,788 reais the average cost of an endoscopic procedure for which the list, already raised, paid 2,024 for the entire stay [@colares2022, p. 8, 66]. A single value per unit, below cost, pushes the loss onto those who cannot refuse the patient.

## What the evidence supports today
| Claim | What exists | Confidence |
|---|---|---|
| most companies set prices from the average | survey of 14,000 European firms | high |
| administrative expenses fall less than they rise | large studies in the United States and Brazil | high for administrative expenses |
| paying by unit changes how the unit is classified | a rule change in hospitals | high in that case |
| the way of aggregating changes the conclusion | arithmetic, and the universities' series | high |
| tracking unit cost improves cloud decisions | recommendation from practitioners; we found no comparison in this search | no measurement |

# agora
## The unit's record card
One page, signed by Data and by Finance. The example is Pororoca's.

| Field | Filled in |
|---|---|
| unit | lesson completed: 80% of the video watched, or live presence for 20 minutes |
| what does not count | complimentary lesson, lesson repeated by the same person on the same day |
| minimum quality | average lesson rating above 3.5 in the month |
| cost that goes in | cloud, video and assistant subscriptions, commitment spread over its term |
| cost alongside | support staff, on a line of its own |
| fixed part and how far it holds | 6,000, up to 90 thousand lessons |
| cost of the next one | 80 per thousand |
| how it is aggregated | total divided by total; the table by type goes with it |
| margin of error | 8 per thousand, either way |
| cheapest trick, and safeguard | splitting lessons; a lesson lasts 20 to 60 minutes |
| decision it serves | price of new contracts and quarterly review of the architecture |
| change diary | June: assistant left the cloud, 300 a month on another bill |
| when to review | if the fixed part passes two thirds, or the mix changes by more than 10% |

The diary and the way of aggregating are the two fields people skip. They were the ones missing from the universities' chart.

## Read the number in five minutes, always in the same order
A fixed order stops the most pleasant story from arriving first.

1. **Did the definition change?** Look at the card and the diary.
2. **Is the difference larger than the margin of error?** If not, stop here.
3. **How much was free fall?** Use the fixed part and the growth.
4. **Did the mix change?** Redo it with the previous month's mix.
5. **Did the step above keep up?** Completion, learning, satisfaction.
6. **What is left, and who did what?** Only now look for the cause.

At Pororoca, June stops at the third question. The whole meeting would have fitted into one paragraph: "the cost per thousand fell by 24. The 24 comes from volume. The cost of the next lesson is still 80. We are 27 thousand lessons away from the next step".

## A one-line dashboard
If senior management accepts one line a month, send this one:

| Month | Bill | Lessons, thousands | Average per thousand | Next per thousand | Room before the step | Learners who finish the module |
|---|---|---|---|---|---|---|
| May | 10,000 | 50 | 200 | 80 | 40 thousand | 71% |
| June | 11,000 | 62.5 | 176 | 80 | 27.5 thousand | 70% |

Seven columns, and each prevents a misreading of the others. The average without the next one misleads sales. Both without the room hide the step. And all three without the last column do not say whether the school teaches.

## The conversation that settles the definition
A made-up extract, with the device beside it.

**Sandra:** "For me, a lesson is what brought in revenue." *(each area starts from what it records)*
**Levi:** "For me, it is what was finished. Your number has 1,300 more."
**Sandra:** "Those are the complimentary ones. They create cost."
**Joana:** "They do. And they create no pricing decision." *(back to the question: what is it for?)*
**Sandra:** "So where does their cost go?"
**Levi:** "In the total, on a line called complimentary. It does not vanish, and it stays out of the sum per lesson." *(nothing leaves the numerator without a forwarding address)*
**Joana:** "And if complimentary lessons grow?"
**Levi:** "The line grows, and you will see it before I do."

The agreement took ten minutes because nobody argued over which definition is the true one. They argued over which serves the decision, and gave an address to what was left out.

## Four weeks to the first unit
One person from data and one from finance, with two hours a week each.

**Week 1: the decision.** Write down the decision that is stuck for want of this number. If there is none, stop here and come back when there is. List three candidate units and put each through the four tests.

**Week 2: the count.** The two people count the same month, separately. Compare. The difference shows what the definition forgot. Rewrite until the difference falls below 1%.

**Week 3: the cost.** Classify the ten largest lines on the bill as fixed, per unit and shared. Whatever is left goes on a line called "unclassified", with its value on view. Ask whoever maintains the system where the next step lies.

**Week 4: the test.** Redo the sum for the previous six months. If the number tells a story that nobody on the team recognises, the error is in the sum more often than in people's memory. Show it to three people who will decide with it, and ask what they would do if it were 20% higher. If all three answer "nothing", the unit is no use.

At the end of the month there is one page, six points on a chart and a list of what is still unknown. That is enough to start. An automatic dashboard before week 4 freezes the wrong definition.

## When not to use it
**When almost everything is fixed.** Above two thirds of fixed part, average cost measures volume. Track the total, the idle capacity and the date of the next contract.

**When volume is small.** With 40 cases a month, one difficult case changes the number by 10%. Count the cases and read each one.

**When the service is a right.** Emergency care, accessibility, a whistle-blowing channel. Show cost and quality, and do not make the average a target.

**When the decision has already been made for another reason.** If the law requires the record to be kept for five years, the cost per record serves to choose *how* to keep it, and not *whether*.

## Exercises, from the basics to a qualifying examination
::: exercicio 1. Which step is it on?
Classify as resource, operation, delivery or outcome, and state the cheapest trick. (a) Cost per gigabyte stored. (b) Cost per bill paid. (c) Cost per appointment booked at the health centre. (d) Cost per patient with blood pressure under control for six months.
:::
::: solucao
(a) Resource. Trick: store more cheap things, to lower the average.
(b) Delivery. Trick: split into instalments, to generate more bills.
(c) Operation, because booked is not held. Trick: book without confirming, and count the no-shows as output.
(d) Outcome. Trick: choose patients who were already under control.
In all four cases, the trick disappears if the step above is alongside.
:::

::: exercicio 2. How much was merit?
A service cost 80,000 a month, 70% of it fixed, with 400 thousand requests. Now it costs 82,000, with 500 thousand requests. By how much did unit cost fall? How much was free? What is left to explain?
:::
::: solucao
From 0.200 to 0.164: a fall of 18%.
Free: $0.70 \times 0.25/1.25 = 14\%$. The expected cost was 0.172, or 86,000 for the month.
There is 4,000 a month left, 4 points of the fall, to explain. Before crediting it to the team, check the numerator diary, the mix and the price list.
:::

::: exercicio 3. The two averages
Four teams: costs of 900, 800, 600 and 200, with 30, 20, 10 and 2 thousand requests. Calculate the overall ratio and the simple average of the unit costs. Check the difference with the covariance theorem.
:::
::: solucao
Unit costs: 30, 40, 60 and 100. Simple average: 57.5. Overall ratio: $2{,}500/62 = 40.3$.
Average quantity: 15.5. The average of the products $q_i r_i$ is $2{,}500/4 = 625$. The covariance is $625 - 15.5 \times 57.5 = -266.25$. Divided by 15.5, it gives $-17.2$. And $57.5 - 40.3 = 17.2$, with the opposite sign, as the theorem requires.
:::

::: exercicio 4. The contract at the edge of the step
A company has a fixed 12,000 up to 200 thousand units, 30 per thousand, and another 5,000 a month above that. Today it makes 185 thousand. A customer wants 25 thousand units at 90 per thousand. Accept? And what if they accept 15 thousand?
:::
::: solucao
With 25 thousand, the total goes to 210 thousand and passes the step. Revenue: $25 \times 90 = 2{,}250$. New cost: $25 \times 30 + 5{,}000 = 5{,}750$. A loss of 3,500.
With 15 thousand, it reaches 200 thousand, at the limit. Revenue of 1,350, cost of 450, gain of 900. The company is left with no slack at all, and that risk needs a price.
A third answer: accept the 25 thousand if the company's own growth will pass the step within a few months anyway. In that case, the 5,000 would come regardless.
:::

::: exercicio 5. Qualifying examination: the Jatobá laboratory network
Fictional data, with contradictions on purpose. The technology cost per test fell from 2.00 to 1.70 in a year, and the board wants to reward the team and set the target at 1.45. The bill went from 400 to 425 thousand a month. Tests went from 200 to 250 thousand. The fixed part was 65% at the start. Halfway through the year, the image archive moved to a supplier contracted by the medical area, for 22 thousand a month. Imaging tests, which cost eight times as much as blood tests, fell from 10% to 8% of the total. The rate of tests repeated because of failure rose from 1.5% to 2.4%, and a repeated test counts as a test. Write the recommendation on the reward and the target.
:::
::: solucao
**Observed fall.** 15%.

**Free fall.** $0.65 \times 0.25/1.25 = 13\%$. The expected figure was 1.74 per test, or 435 thousand.

**What left the numerator.** Adding the 22 thousand for the archive, the bill is 447 thousand, or 1.788 per test. It is **above** the expected 1.74. The merit has disappeared and become an excess of 12 thousand a month.

**The mix.** With a weight of 8 for imaging, the average test was equivalent to $0.10 \times 8 + 0.90 = 1.70$ blood tests, and is now $0.08 \times 8 + 0.92 = 1.56$. The mix became 8% lighter. That should have lowered the variable part even further. The weight of 8 needs to be checked before using this number against anybody.

**The denominator.** Of 250 thousand, 2.4% are repeats: 6 thousand. Useful tests: 244 thousand. At the start, 197 thousand. Per useful test, from 2.03 to 1.83, with the archive included.

**Defensible answer A: no reward for cost, no target of 1.45.** The number fell because of volume and because an expense changed address. A target of 1.45 would require cutting the variable part or growing a great deal, and would reward more changes of address. Propose the unit's record card, with useful tests, the cost of the archive and a table by type.
**Defensible answer B: recognise something else.** The team served 25% more tests without enlarging the structure. It is a true operational result and can be celebrated under that name. Repeats because of failure become the quarter's priority, because they affect patients.

| Criterion | Marks |
|---|---|
| calculates the free fall and compares it with the observed one | 2 |
| returns the 22 thousand to the numerator | 2 |
| takes the repeats out of the denominator | 2 |
| deals with the mix and states the limit of the weight of 8 | 1 |
| rejects the target by explaining the behaviour it would create | 1 |
| notes that repeats affect patients, besides cost | 1 |
| offers the board something true to say to the team | 1 |

Marks are lost by whoever concludes that the team worked badly. The data does not show that.
:::

## A feasible research project
**Question.** Do teams that receive unit cost already separated into volume, mix and remainder make better decisions than those that receive a single number?

**Method.** A laboratory experiment. Participants receive six cases with a known answer: accept a contract, reward a team, change supplier. Half see the average cost. Half see the breakdown. The random draw is by person.

**Measures.** The proportion of right decisions, the time spent and the stated confidence. The third matters: a single number may give more certainty and fewer right answers.

**Sample.** Suppose 45% right answers with the single number, and that 60% would be worth detecting. With an 80% chance of seeing the difference and 5% error, the usual sum asks for about 173 people per group, if each answered one case. With six cases per person fewer are needed, and how many fewer depends on how alike the same person's answers are.

**Threats.** A paper case has no pressure and no politics. Students are not managers. Repeat it with professionals and compare.

**What is learned in any case.** If the breakdown does not help, half of this lesson should become an automatic alert instead of a table.

# lembrar
## The debate: one unit for everybody, or one for each decision?
::: debate In favour of only one
An organisation needs a common language. With five units, each area quotes the one that suits it, and the meeting goes back to the beginning. One imperfect and stable number is worth more than five correct ones.
:::

::: debate In favour of several
No fraction serves different questions. The average turns down good contracts, the marginal hides who pays for the building, and the outcome arrives late. Whoever chooses only one also chooses which decisions to get wrong.
:::

This lesson's position: **one definition of the event, several sums about it.** "Lesson completed" is one, written and signed. The average cost, that of the next one, the one by type and the one with people are four readings of the same denominator. The quarrel over the definition ends, and the choice of sum comes to depend on the question.

The FinOps Foundation text itself warns of both risks, a single metric to rule everything and a bunch of clashing metrics, and gives the central team custody of the repository of measures [@fofunit].

::: debate Does people's work go into the sum?
**It goes in.** Without it, the school swaps a server costing 200 for eight hours a month of somebody's time and celebrates. The FinOps Foundation text puts labour at the measure's most advanced level [@fofunit], and a language model's cost-of-pass makes sense only beside the cost of the person who would do the same.
**It stays out.** People do not vary with the next lesson. Adding salaries to the average hides what engineering can change and invites you to treat every hour of a person's time as waste.
:::

Our answer is the line alongside. The work appears on the same page, in hours, without being melted into the fraction. That way the swap of a server for eight hours is visible, and nobody finds out from the unit cost that their own job has become a decimal place.

## What is still unknown
::: aberto How much of cloud cost is fixed, really?
**Why it is open.** Almost everything in this lesson depends on the fixed part. A 2025 study of on-demand functions shows that even there the charge drifts away from use: the resources billed reach 4.35 times actual consumption [@lin2025, p. 1]. We did not find in this search a measure of the fixed part across whole companies.
**How to investigate.** Daily bills from dozens of companies, with the day's business volume, separating rises from falls, as in the studies of administrative expenses.
**Threat.** Volume and architecture change together. A month of growth is also a month of building work.
**What would change the conclusion.** If the fixed part is small in most of them, average and marginal come close, and half of the precautions here lose importance.
:::

::: aberto How do you put quality into the denominator of an AI answer?
**Why it is open.** Cost-of-pass requires knowing what a pass is. In standard tests there is an answer key [@erol2026]. In a learner's question, there is none.
**How to investigate.** Samples checked by two people, with their rate of agreement published beside the cost.
**Threat.** Checking costs money. The sample shrinks exactly when volume grows.
:::

::: aberto Is changing the way of aggregating common in public indicators?
**Why it is open.** This lesson's check found a series in which the published number starts to match a different sum from one year onwards. It is one case, and the explanation is our inference.
**How to investigate.** Redo the division in reports that publish numerator, denominator and ratio, in several countries, and write to the teams responsible.
**Threat.** Many reports do not publish all three columns, and the error stays invisible exactly in those.
:::

## Five questions for next Monday
1. Is the unit cost we show the average or that of the next unit? Do those who decide with it know?
2. What fall would we have had by doing nothing?
3. What has left the numerator in the last twelve months, and who pays for it now?
4. How many units are we from the next step?
5. What is the cheapest trick, and what would give it away?

## Four ideas to take away
**The unit is an agreement.** What is counted, what is added up, over what window and for which decision. Written and signed.

**Take off the free fall.** Fixed part times growth over one plus growth. What is left is worth a conversation.

**Average to judge the whole, next to decide the next one.** And always with the distance to the step.

**The step above goes along.** A cost per unit that falls while the outcome falls is not a saving.
