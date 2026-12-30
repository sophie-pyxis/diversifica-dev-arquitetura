# ideia
## The point was born as a day in disguise
The first pass said that a point isn't an hour. The history of the name shows that it once was.

Ron Jeffries, one of the creators of Extreme Programming, says that stories used to be estimated in time. Then came "ideal days": how long it would take if nobody interrupted. To reach the calendar, people multiplied by a factor that stayed close to three. The trouble was the conversation with whoever was waiting. They didn't understand why a "day" took three days. So the team began to say "points". A three-point item would take about nine days [@jeffries2019]. The name changed to avoid an argument, and not because someone had discovered a new measure.

Jeffries writes that he may have invented the term and that, if he did, he is sorry. He criticises four uses: the poor understanding of relative size, forecasting "when it will be done", comparing estimated with actual and, with the harshest word, comparing teams [@jeffries2019].

The origin explains a confusion that survives today. Half of the room uses the point as a day under another name. The other half uses it as a size with no link to time. Both call the same thing "5".

::: definicao Point and velocity, in this lesson
A team gives each item $i$ a number $p_i$, chosen by comparison with items it already knows. That number is the **point**. The **velocity** of an iteration is the sum of the $p_i$ of the items that finished in it. The team's **ruler** is the habit that links items to numbers. It isn't written down anywhere, and it changes.
:::

We will need the word ruler later on. Almost every mistake with points is a mistake about the ruler: assuming that two people share one, that it doesn't change or that its marks are evenly spaced.

## Three answers to "what does a point measure?"
Ask five teams and at least three answers turn up.

| The point would be | Practical consequence | Where the idea stumbles |
|---|---|---|
| Relative effort | An 8 needs more work than a 5 | Who does it changes the effort |
| Complexity | An 8 is harder to understand | Long, repetitive tasks come out too cheap |
| Size of what is delivered | An 8 gives the user more | Invisible work drops out of the sum |

The doubt is in the literature too. Vali Tawosi's thesis describes the point as an intuitive mixture of complexity and effort [@tawosi2023, p. 5]. For forecasting a date, only the first answer serves directly. If the team adds complexity and divides by complexity, the result only becomes iterations if complexity moves together with effort. It may. That is a hypothesis to check, and the part on what goes wrong brings the data.

Compare it with older measures. **Function points**, proposed by Allan Albrecht, count what the system offers its users, following a manual. COSMIC, from the second generation, does something similar for more kinds of system. The essential difference is that a story point doesn't follow any measurement procedure [@tawosi2022, p. 2]. It is a judgement by the team expressed as a number.

## Which sums can a number like this bear?
There is a precise way to ask. In the 1940s, the psychologist S. S. Stevens proposed classifying measures by what can be done with them without changing the meaning [@velleman1993, p. 65-66].

| Scale | What makes sense | Example | Change that does no harm |
|---|---|---|---|
| Nominal | Same or different | Colour of the stall | Swapping the names |
| Ordinal | Larger or smaller | Small, medium, large | Any that keeps the order |
| Interval | Differences | Temperature in degrees Celsius | Multiplying and adding a value |
| Ratio | "Twice as much" | Kilos, days | Multiplying |

Where does the point fit? When the team says "the basket is bigger than the search", it used order. When it says "the basket is twice the search", it used a ratio. Velocity **adds** points, and the forecast **divides** sums. Both operations ask for more than order. That is worth proving.

::: teorema Stretching the ruler doesn't change the forecast
Let $L$ be the sum of the points left and $V$ the velocity. If all points, past and future, are multiplied by the same $c > 0$, the number of iterations $L/V$ doesn't change.
:::

::: demonstracao
The new sum of what is left is $cL$, because multiplying every term by $c$ multiplies the sum. For the same reason, the new velocity is $cV$. The division gives $cL/cV = L/V$.
:::

This is the exact justification for the sentence in the first pass, "points divided by points give iterations". The team may say the search is worth 3, 8 or 300. The forecast is the same, as long as **everything** uses the same ruler.

::: teorema Keeping only the order may change the forecast
There are two scorings that put the items in the same order and give different forecasts.
:::

::: demonstracao
One example is enough. The team finished two small items in one iteration, and a large one is left. In the first scoring, the small ones are worth 1 and the large one 4: the velocity is 2 and $4/2 = 2$ iterations are left. In the second, the small ones are worth 1 and the large one 10: the order is the same, and $10/2 = 5$ iterations are left. Both agree on which is larger and disagree on the date.
:::

The consequence is direct. A team that treats points as "small, medium and large with numbers" can't add them safely. S, M and L T-shirts are honest precisely because nobody tries to add them.

```svg alt="Two parallel rulers of equal length; the basket falls at 13 on team A's ruler and at 5 on team B's, in the same place" legenda="Compare positions, not numbers. The basket sits in the same place on both rulers; each team marked its own with different spacing."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">team A's ruler</text><path d="M20 56H380" stroke="#f472b6" stroke-width="4"/><path d="M20 50V62" stroke="#f472b6" stroke-width="2"/><path d="M45 50V62" stroke="#f472b6" stroke-width="2"/><path d="M71 50V62" stroke="#f472b6" stroke-width="2"/><path d="M96 50V62" stroke="#f472b6" stroke-width="2"/><path d="M122 50V62" stroke="#f472b6" stroke-width="2"/><path d="M147 50V62" stroke="#f472b6" stroke-width="2"/><path d="M172 50V62" stroke="#f472b6" stroke-width="2"/><path d="M198 50V62" stroke="#f472b6" stroke-width="2"/><path d="M223 50V62" stroke="#f472b6" stroke-width="2"/><path d="M248 50V62" stroke="#f472b6" stroke-width="2"/><path d="M274 50V62" stroke="#f472b6" stroke-width="2"/><path d="M299 50V62" stroke="#f472b6" stroke-width="2"/><path d="M325 50V62" stroke="#f472b6" stroke-width="2"/><path d="M350 50V62" stroke="#f472b6" stroke-width="2"/><path d="M375 50V62" stroke="#f472b6" stroke-width="2"/><text x="20" y="80" font-size="15" fill="#f472b6" text-anchor="middle">0</text><text x="147" y="80" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">5</text><text x="223" y="80" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">8</text><text x="368" y="80" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">13</text><text x="20" y="140" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">team B's ruler</text><path d="M20 166H380" stroke="#6aaeff" stroke-width="4"/><path d="M20 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M86 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M152 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M218 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M284 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M350 160V172" stroke="#6aaeff" stroke-width="2"/><text x="20" y="190" font-size="15" fill="#6aaeff" text-anchor="middle">0</text><text x="152" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><text x="218" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">3</text><text x="350" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">5</text><path d="M350 64V158" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 108H350"/></circle><text x="342" y="100" font-size="15" fill="#facc15" text-anchor="end">the same basket</text><text x="200" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">13 above and 5 below: one single item</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">the length is equal; the marking differs</text></svg>
```

## Turning qualities into one number is a social act
Sociologists have a name for what happens when different things get a common measure: **commensuration**. Wendy Espeland and Mitchell Stevens treat it as a social process, not as a technical step. Putting things on one scale is a form of power. Saying that something has **no** common measure is also a position, with consequences [@espeland1998].

The lens suits Sunflower well. The basket carries a risk of fraud. The search has to be fast for people with a poor connection. Delivery depends on an outside company. These are problems of different natures. Once they receive 13, 8 and 8, they fit into one sum, and the board can ask "how many hours is that?". The sum became possible, and three conversations became more tempting to skip.

There is a real gain in this. Without the sum, Dalva wouldn't know when to start producing. The caution is to remember what the sum erased and who decided to erase it. One habit helps: never show the total without the three items that worry you most, by name.

## A weighty objection: the scale doesn't rule the data
It would be convenient to conclude that adding points is forbidden. Paul Velleman and Leland Wilkinson wrote against that kind of ban. For them, choosing an analysis by the type of scale is dangerous, the classification is too rigid for real data, and obeying it leads people to throw information away. The central argument is practical: experience shows that "forbidden" sums often produce useful results, and Stevens himself admitted it [@velleman1993, p. 67-68].

The critique shifts the question. Instead of "is the point ordinal or ratio?", ask "does adding points, **in this team**, forecast what happens?". That can be tested. Take old iterations, forecast with what was known at the time and compare. If the forecast works, use justifies the sum. If it doesn't, no theory of scales will save it.

The two positions complete each other. Theory says **what can go wrong** and under which condition. The test says **whether it is going wrong** here. This lesson uses both, in that order.

# imagine
## What the bowl shows and what it hides
**Where it gets things right.** The bowl serves its owner very well. Lucia knows how many she sells in a morning and doesn't need scales. It is also true that comparing bowls from different stalls doesn't tell you who sells more fruit.

**Where it misleads.** A plastic bowl has a fixed size. The team's doesn't. Nobody notices when it shrinks, because nobody can put it next to last year's bowl. If Lucia were rewarded by the number of bowls, she would buy smaller ones, and everyone would see it. In a team, the same swap happens inside people's heads, with no bad faith.

**What it hides.** At the market, you can weigh the oranges and settle the doubt. Software has no scales: work only has a known size once it is done, and even then it depends on who did it. The analogy makes the problem look like the lack of a standard. The problem is also the lack of an orange.

# preveja
## The mean says 6, and the full sum says "6 or 7"
Jussara's sheet has one line for the mean and two for the extremes. The usual prediction is to treat the three numbers as equally possible, or else to take the mean as certain. Both readings fail, and we can show by how much.

Suppose each future iteration repeats one of the past five, drawn at random, with equal chances. There is no need to simulate: we count every possible sequence and its weight.

| Iterations to finish the 120 points | Chance |
|---|---|
| 5 | 0.4% |
| 6 | 52.9% |
| 7 | 45.8% |
| 8 | 1.0% |

The ends of the range, 5 and 8, almost never happen. To finish in 5, five iterations would have to add up to 120, and only sequences with many 25s manage it. The surprise is in the middle. The division $120 \div 20$ gives exactly 6, and even so the chance of needing a seventh iteration is almost a half. A single iteration a little below the mean already leaves a remainder, and the remainder costs a whole iteration.

That gives a small improvement for the noticeboard: "6 or 7 iterations, if nothing new comes in". The range from 5 to 8 is still useful as a warning about the extremes. The draw assumes that iterations don't influence one another and that five of them represent the future. Five are few: the deviation between iterations is 3.8 points, and the mean itself carries an uncertainty of about 1.7. [aula:previsao] does this with longer histories.

## Comparing is natural, and the direction of the comparison changes the result
The case for points is usually psychological: people are bad at saying how long something takes and good at saying which is bigger. The second half is less secure than it looks.

Magne Jørgensen ran four studies with software professionals from Ukraine, Vietnam and Thailand. In the one about points, he trained 62 people and split them at random. One group received a **small** story as its reference, worth 10, and estimated the large one. The other received the **large** one, worth 10, and estimated the small one [@jorgensen2013, p. 7].

| Reference | Median answer | What it says about the large one |
|---|---|---|
| The small one is worth 10 | The large one is worth 23 | 2.3 times the small one |
| The large one is worth 10 | The small one is worth 3 | 3.3 times the small one |

The two stories were the same. The ratio changed with the starting point. The explanation comes from Amos Tversky: when we compare, we look at the features of the thing being judged and neglect those that exist only in the reference. As a result, things look more alike than they are [@jorgensen2013, p. 4]. The author calls the effect **assimilation**.

The recommendation that follows contradicts popular advice. Many guides tell you to pick the smallest story and call it 1. Jørgensen suggests avoiding a small reference and cites a replication, unpublished, in which a medium-sized one distorted less [@jorgensen2013, p. 9-10].

::: limite How big this evidence is
The difference in the study on points had $p = 0.06$, with a one-sided test. People had 20 to 30 minutes per task and weren't going to carry out the work. The author himself expects the effect to shrink or disappear when a team knows the items well [@jorgensen2013, p. 3-9]. Treat it as a reason to test your own reference, and not as a law.
:::

## The cards push the answer
The *planning poker* cards don't have every number. The most common scale goes from 0 and ½ to 100, by way of 1, 2, 3, 5, 8, 13, 20 and 40. The justification is good: the larger the item, the lower the precision, so there is no point in offering 21 and 22. The prediction would be that the scale only rounds.

Ritesh Tamrakar and Jørgensen tested it. Students received the same task and circled a number of hours. Half saw the full scale, from 1 to 40. Half saw the scale with gaps. The medians were 20 and 8 hours. Notice: 20 and 8 are the values in the **middle** of each scale [@tamrakar2012, p. 2-3].

In the second study, sixteen professionals in Nepal estimated ten requirements in teams. With the gapped scale, the median fell by 26%. Among teams that considered themselves more skilled in that requirement, the difference vanished [@tamrakar2012, p. 4]. People who don't know look for the centre of what they are offered.

For the Sunflower team, this matters little if the scale is always the same: a constant push stretches the ruler evenly, and the first theorem takes care of the rest. It matters a great deal if the team changes decks midway, or if someone converts points into hours.

## Six heads are worth less than six if they talked first
Why turn the cards over at the same time? Statistics gives a precise answer. Suppose each person errs with deviation $\sigma$ and the errors of two people have correlation $r$. The mean of $n$ votes errs with deviation

$$ \sigma \sqrt{\, r + \frac{1-r}{n} \,} $$

The first term doesn't depend on $n$. It is what the whole group gets wrong together, and no extra person removes it.

| People | Independent errors, $r = 0$ | Similar errors, $r = 0.5$ |
|---|---|---|
| 1 | 1.00 | 1.00 |
| 3 | 0.58 | 0.82 |
| 6 | 0.41 | 0.76 |
| 12 | 0.29 | 0.74 |

With independent votes, six people cut the error to less than half. With errors that move together, the sixth adds almost nothing, and the twelfth even less. Whoever speaks first raises $r$. So does inviting six people with the same training and the same experience. If the whole room only knows the screen, all of them will forget the database at the same moment. Someone from customer service, who errs **for other reasons**, improves the mean more than a seventh specialist does. The values are this lesson's sums, and your team's correlation is unknown.

## The game solves a conversation problem, and only sometimes a precision one
James Grenning described the game in 2002, in three pages. What bothered him wasn't precision. It was the meeting in which two people argued for twenty minutes and the rest nodded off. The solution: everyone writes their estimate without speaking, all turn over together, and those at the extremes explain [@grenning2002, p. 1-2]. His cards weren't even the Fibonacci sequence: they went through 1, 2, 3, 5 and 7 to 10, and then infinity [@tamrakar2012, p. 2].

Turning the cards over together protects against the anchor set by whoever speaks first. The effect on precision depends on what is being estimated. Nils Christian Haugen compared, over four releases of one system, 51 items estimated in open conversation and 50 with the cards. The median error fell from 33% to 25%. When the items were separated, the gain came from **familiar** tasks. On unfamiliar ones, the cards did worse, in a comparison of only twenty items [@haugen2006, p. 14-17].

The most likely reading is that voting quickly works when the group already knows the answer, and gets in the way when investigation is needed. The first two releases used one method and the next two used the other. Accumulated experience may explain part of the improvement. Use the game to discover **where** the group disagrees. Faced with an unknown item, the right card is the one that asks for a short study.

# rodar
## What changes when the list grows
In the first pass's challenge, 4 new points arrived per iteration, and the shop came to need 6, 8 or 11 iterations. There is a formula for this, and it shows where the danger lies.

::: teorema Iterations with constant arrivals
A team finishes $V$ points per iteration. At the end of every iteration in which work is still left, $a$ points come in, with $a < V$. Starting from $L > V$ points, the number of iterations is
$$ n = \left\lceil \frac{L - a}{V - a} \right\rceil $$
:::

::: demonstracao
After $k$ incomplete iterations, $kV$ points have left and $ka$ have come in. What remains is $L - k(V-a)$. The list ends in iteration $n$ when what is left before it fits into one iteration: $L - (n-1)(V-a) \le V$. Rearranging, $n - 1 \ge (L-V)/(V-a)$. Adding 1 to both sides, $n \ge (L-V)/(V-a) + (V-a)/(V-a) = (L-a)/(V-a)$. The smallest integer that satisfies it is the ceiling of the fraction.
:::

Check it with Sunflower. With $V=25$: $116/21 \approx 5.5$, six iterations. With $V=20$: $116/16 = 7.25$, eight. With $V=15$: $116/11 \approx 10.5$, eleven. Those are the challenge's numbers.

The danger lives in the denominator. It is the difference between two similar quantities, and small differences are unstable. With $V = 20$ and $a = 4$, 8 iterations are left. If arrivals double to 8, it takes 10. If they reach 16, it takes 26. Velocity didn't change in any of these cases. A team that only follows velocity sees everything as normal while the date runs away.

So the pair worth writing down is **how much left and how much came in**. Many boards only show the first.

```svg alt="Bars with the chance of finishing in each iteration: without arrivals, 6 at 53% and 7 at 46%; with 4 new points, 7 at 34%, 8 at 55% and 9 at 9%" legenda="Solid bar: nobody adds work. Dashed bar: 4 points arrive per iteration. The ends of the range hardly ever happen."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="30" y="174" width="22" height="2" fill="#6aaeff"/><text x="53" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><rect x="90" y="60" width="22" height="116" fill="#6aaeff"/><rect x="115" y="174" width="22" height="2" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="113" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><rect x="150" y="75" width="22" height="101" fill="#6aaeff"/><rect x="175" y="101" width="22" height="75" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="173" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><rect x="210" y="174" width="22" height="2" fill="#6aaeff"/><rect x="235" y="54" width="22" height="122" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="233" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><rect x="295" y="155" width="22" height="21" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="293" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><rect x="355" y="174" width="22" height="2" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="353" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><path d="M20 176H388" stroke="#94a3b8" stroke-width="2"/><text x="98" y="50" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">53%</text><text x="158" y="66" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">46%</text><text x="236" y="46" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">55%</text><text x="284" y="146" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">9%</text><rect x="22" y="230" width="14" height="14" fill="#6aaeff"/><text x="42" y="243" font-size="15" fill="#6aaeff" text-anchor="start">fixed list</text><rect x="202" y="230" width="14" height="14" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="222" y="243" font-size="15" fill="#facc15" text-anchor="start">4 new points</text><text x="200" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">iterations until finished</text></svg>
```

The drawing joins arrivals with the draw from the previous part. With 4 new points per iteration, the chance gathers at 7 (34%) and 8 (55%), with 9% for 9 iterations. The noticeboard's range of 6 to 11 is honest and wide. The most useful sentence for Dalva would be "7 or 8 iterations; 9 if we are unlucky", with a promise to redo the sum.

## Add points or count items?
If the ruler is so much trouble, why not count items? Martin Fowler reports that several teams looked at their own history and concluded that points forecast no better than plain counting. Large and small items cancel out over time. He adds that he has met teams happy with each of the two ways [@fowler2013]. Huimin Li, from Thoughtworks, showed both charts of a three-month release: the difference can hardly be seen. The team moved to counting and kept the conversation about size [@li2013].

These are reports from practitioners, with no comparison group. We didn't find a controlled study on the subject in our search. A simulation made for this lesson helps to understand when counting loses. A team completes 60 items. After five iterations, it forecasts the total number of iterations in two ways. The table shows the median error of each, over 4 thousand projects drawn per row.

| Size of the items | The team's scoring | Error with points | Error with counting |
|---|---|---|---|
| Similar | Careful | 6% | 6% |
| Similar | Imprecise | 8% | 7% |
| Varied | Careful | 6% | 9% |
| Very varied | Careful | 8% | 12% |
| Very varied | Imprecise | 10% | 13% |

With similar items, counting draws level, or wins when the scoring is poor. With items of very different sizes, points have the edge. The practical rule follows: **split items until they are similar and count them**; if you can't split them, score them. The work of splitting brings an extra gain that the simulation doesn't measure. Smaller items hide fewer surprises.

::: limite What the simulation assumes
The order of the items was random. If the team does all the small ones first, counting misleads by much more, a risk Fowler also points out [@fowler2013]. The numbers depend on the values we chose for the variation. They show the direction of the effect, and not its size in your team.
:::

## From points to money without going through hours
Renato wanted hours because he needed a budget. His question is legitimate, and there is a path that doesn't force the point to become an hour.

An iteration has an almost fixed cost: it is the same people for two weeks. Suppose a Sunflower iteration costs 18 thousand pounds, an invented number. With a forecast of 7 or 8 iterations, the shop costs between 126 and 144 thousand pounds. With bad luck, 9 iterations, 162 thousand. The point came in only to count iterations and vanished in the division.

The temptation is to work out "the cost of a point": 18 thousand divided by 20 gives 900 pounds. The number looks useful and opens three bad doors. Someone multiplies 900 by 13 and asks whether the basket is worth 11,700 pounds. Someone compares 900 with the cost of another team's point, which the theorem on rulers will show to be meaningless. And when the ruler shrinks, the "cost per point" will fall by itself and be celebrated as efficiency.

To decide whether the basket is worth it, a better question is "how many iterations sooner would the shop open if it were left for later?". It gives an answer in weeks and in money, for the whole, where the sum works.

## A scoring session that is good for something
This running order fits into 40 minutes, for eight to ten items. The order comes from the evidence discussed; the times are the lesson's suggestion.

1. **Reread three finished items (5 min).** One small, one medium and one large, with the points they received. It is the only defence against a ruler that shrinks unnoticed.
2. **Start with a medium item (5 min).** Compare it with the medium item in memory, and not with the smallest.
3. **Vote at the same time (2 min per item).** Only the extremes speak. The question for each is "what did you see that we didn't?".
4. **Write down the disagreement.** An item that received 3 and 13 isn't worth 8. It is worth an investigation, with an owner and a date.
5. **Split whatever goes over the limit.** If an item is larger than half of the velocity, it decides on its own whether the iteration works out.
6. **Stop.** If everyone votes the same on five items in a row, the session has already given what it could.
7. **Update what left and what came in.** Two numbers, on the noticeboard, on the same day.

The meeting's main product is in step 4. The number is a by-product of the conversation. Teams that erase the conversation and keep the number are left with the weaker part.

# linhas
## The first line of the sheet hides a decision: what counts as done
"Points finished: 18, 22, 15, 20 and 25." The first pass said that a half-finished item is worth zero. It looks like excessive strictness. It is what stops velocity from turning into fiction.

James Shore wrote a teaching case, assembled from pieces of projects he has seen, about a team that adds points for half-done items. The announced velocity goes from 15 to 17. When the team decides to count only what was finished from start to end, it finds that the last three were 2, 3 and 0 [@shore2008]. One item had been counted in more than one iteration.

The rule of zero has a mathematical reason. If incomplete items count in every iteration in which they appear, the sum of the velocities exceeds the total number of points that existed. The division that gives the date loses its meaning, because numerator and denominator no longer speak of the same work. What "done" means is the subject of [aula:dod].

## The ruler that shrinks without anyone lying
Imagine that the team scores a little higher each time. It may be caution, pressure or because the reference item was forgotten. Suppose 5% per iteration. Velocity starts at 20. Ten iterations later it is close to 33, and the team delivers exactly the same items.

The chart shows a team that is 63% faster. Nothing changed in the world.

The damage to the forecast is subtler. If every remaining item were rescored with the new ruler, the first theorem would guarantee the forecast. In practice, the remaining ones were scored months ago, with the old ruler. The sum divides old points by a new velocity.

::: exemplo Sunflower with an inflated ruler
There are 120 points left, on the old ruler. Per iteration, the team delivers what used to be 20 points and now calls them 26. The sum says $120 \div 26 \approx 4.6$, that is, 5 iterations. The work still needs $120 \div 20 = 6$. The noticeboard promises one iteration fewer, and the inflation that looked harmless has turned into a delay.
:::

The antidote is cheap: every two or three months, rescore three finished items without looking. If they come back with larger numbers, the ruler has shrunk. In that case, correct the velocity or rescore the list. Don't tell the team off. Drift is what to expect when the reference exists only in memory.

## A record card for the ruler
Hardly any team writes down its own ruler. One sheet solves it, and it changes the conversation when someone new arrives. The example below is from Sunflower, which is fictional.

| Field | Filled in |
|---|---|
| What the point is meant to measure | Effort by the whole team until done, tests included |
| Small anchor, 2 points | "Change the text on the contact page", March |
| Medium anchor, 5 points | "Search by name of the piece", April |
| Large anchor, 13 points | "Basket with delivery cost", May |
| What goes into the point | Testing, review, release |
| What stays out | Repair of recent defects, on-call work, meetings |
| Limit for splitting | Above 8 |
| Who scores | Those who will do it, with someone from customer service |
| Last blind check | 10 December: the anchors came back as 2, 5 and 13 |
| What the number is **not** for | Comparing teams, assessing people, demanding growth |

The last row is the most important one to show outside the team. It turns a difficult request ("please don't use this against us") into a rule written before the argument. The anchors are real items, with a name and a month, because each person imagines "a medium item" differently.

## Rounding item by item hardly harms the sum
Another common doubt: if every item is forced to fit into 1, 2, 3, 5, 8, 13 or 21, doesn't the error pile up? Less than people imagine.

::: teorema The error of the sum doesn't exceed the largest relative error
Let $x_1, \dots, x_m > 0$ be the sizes and $r_1, \dots, r_m$ the rounded values. If each rounding is off by at most a fraction $\varepsilon$ of the size, then the sum is also off by at most the fraction $\varepsilon$.
:::

::: demonstracao
The error of the sum is $\left\lvert \sum (r_i - x_i) \right\rvert$. By the triangle inequality, it is at most $\sum \lvert r_i - x_i \rvert$. Each term is at most $\varepsilon x_i$, and they add up to $\varepsilon \sum x_i$. Dividing by the true sum leaves $\varepsilon$.
:::

Between 2 and 21, rounding to the nearest value on the scale is off by at most 25%, and the worst case is halfway between 3 and 5. That is the limit if every error goes the same way. With varied items, they cancel out. In a simulation made for this lesson, with 60 items, nine in ten sums fell between 5.5% below and 1.6% above the true total.

The conclusion has an uncomfortable side. Rounding isn't the problem. Fifteen minutes of discussion on whether an item is a 5 or an 8 has almost no return in the forecast. What harms the sum are errors that **all go the same way**: forgetting tests in every item, for example. Against those, cancellation doesn't help.

## Two teams: why the comparison has no answer, and when it starts to have one
The first pass's picture of two teams shows that 34 and 13 may be the same work. Something stronger remains to be said. With the points and nothing else, the question "who produced more?" has no possible answer.

::: teorema Velocities on unknown rulers are compatible with any ratio
Suppose team A records $V_A = \alpha\, w_A$ and team B records $V_B = \beta\, w_B$, where $w$ is the work done and $\alpha$ and $\beta$ are the rulers, positive and unknown. For any ratio $\rho > 0$, there are rulers for which $w_A / w_B = \rho$.
:::

::: demonstracao
Choose $\beta = 1$ and $\alpha = V_A / (\rho V_B)$. Then $w_B = V_B$ and $w_A = V_A/\alpha = \rho V_B$. The ratio between the amounts of work is $\rho$, and the recorded values are exactly $V_A$ and $V_B$.
:::

No chart, moving average or prettier dashboard escapes this. The information isn't in the data.

It appears if both teams score **items in common**. In the lesson's picture, the four items were the same. The ratios between the scores are $5/2 = 2.5$, $8/3 \approx 2.7$, $13/5 = 2.6$ and $8/3 \approx 2.7$. They are almost constant. The rulers differ by a factor close to 2.6, and A's 34 points are equivalent to B's 13. With anchor items, the conversion exists.

So can teams be compared? **Rulers** can be converted, while the ratio is stable, for the kind of work in the anchors. Comparing productivity is something else. It requires similar contexts: old systems, dependence on other departments, on-call duty, newcomers. The conversion solves the light part and gives the impression of having solved the heavy one.

## The meeting where 52 looked like twice 26
A crop insurance company, fictional, has two teams. The policy team records 52 points a round. The claims team, which handles requests from people who have lost a harvest, records 26. Samira, the technology director, puts both numbers on one slide and asks: "why does one produce twice as much?".

Nobody there wants to humiliate anybody. Samira has two posts to allocate and will defend them to finance on Friday. Otávio, from policies, didn't ask for the comparison, but he likes what it shows: his team really has improved over the past year. Valquíria, from claims, feels her face grow warm. And she has the answer in her notebook.

Both teams pointed three items in common last month. Claims gave 3, 5 and 8, a total of 16. Policies gave 5, 8 and 13, a total of 26. The ratio is 1.6. On the policy team's ruler, Valquíria's 26 becomes about 42. And her team spends one day in five answering harvest calls. Allow for that day and $42 \div 0.8$ comes to almost 53. The difference has gone.

### Winning the argument or changing the question
Valquíria can show the sum now. She would win in two minutes. The price comes later: by converting, she accepts that the contest is held in points. Next quarter somebody will ask for an updated conversion, and both teams will have a reason to haggle over the score of every anchor. Otávio, corrected in front of the director, won't forget it either.

She can keep quiet and look for Samira afterwards. That protects Otávio, and the slide goes to finance as it stands.

She takes a third path, with one sentence: "These numbers use different rulers, and I can show the sum to anyone who wants it. What decision do you need to make with them?". Samira answers: "where to put two people". So the points leave the table. What matters is who is waiting. A claim takes 19 days to get an answer; a policy, 6. Otávio is the first to say that one of the posts shouldn't go to him.

**What it cost.** The tidy slide took ten seconds, and the claims queue needed explaining. Finance approved one post and asked for more data on the second. Valquíria rang Otávio the same day, to say that his team's improvement was real and deserved to be told with a different measure.

### Comparison works, and that is the danger
It would be convenient to say that rankings move nobody. They do. Gary Charness, David Masclet and Marie Claire Villeval paid laboratory participants a flat fee to do a task with no prestige. Telling each person their rank raised average output from 23.15 to 28.84 units [@charness2014, p. 12]. Outside the laboratory, Jordi Blanes i Vidal and Mareike Nossol analysed the records of a firm that paid by the piece and began to tell people where they stood in pay and productivity. Productivity rose, and stayed up [@blanesividal2011].

The other half of the experiment explains the caution. When people could pay to spoil someone else's result, 35% did so at least once, and another 35% did when they could pay to inflate their own number. There was no prize at all [@charness2014, p. 16]. With sabotage possible, final output fell back to 25.09 [@charness2014, p. 12]. These are undergraduates, in groups of three. The bridge to teams is this lesson's: where the number is hard to inflate, comparison may spur people on. A point can be inflated with an opinion.

::: exercicio The answer in thirty seconds
In a meeting, your manager shows a chart in which your team is ahead of another, measured in points. You know the rulers are different. Write what you say on the spot, in up to three sentences, and the message you send afterwards to whoever coordinates the other team.
:::
::: solucao
On the spot: "Thank you, and I need to correct something in our favour: the two teams use different rulers, and this chart doesn't say who does more. If the decision is about priority, I'll bring the waiting time of each queue by Thursday". Afterwards: "I said today that the chart doesn't compare the teams. If you like, we can look together at which number would help you too".

**Marking, from 0 to 5.** Corrects an error that favoured you (1). Explains the ruler in one sentence, without a lecture (1). Asks about or names the decision (1). Offers a measure that answers it, with a date (1). The message neither fishes for gratitude nor speaks ill of whoever made the chart (1).
:::

**One step up.** A principal agrees with her peers, before the meeting, which data each of the board's questions deserves, so that nobody has to defend themselves live. A director looks at what she caused: Samira asked for "one number per team" because finance asks her for one number per department. As long as she passes the question down without translating it, someone below will manufacture the answer.

## The Brazilian government standardised the point
The rule "a point is only valid inside the team" has recently met an official challenge. In 2026, Brazil's Ministry of Management published version 3.0 of its software metrics guide for SISP, the system that brings together the federal executive's technology departments. One of the metrics is the **Standardised Story Point**, or SPP in Portuguese [@sisp2026, p. 206-208].

The document agrees with this lesson's diagnosis. It says that the traditional point comes from the team's perception, depends on context and varies between teams [@sisp2026, p. 208-209]. The proposed solution is to remove perception. Counting takes four steps [@sisp2026, p. 236-241]:

1. Choose the type of story: a simple query is worth 1; entering or changing data, 2; processing with rules, 3; external integration, 4.
2. Add 1 for each technical factor written in the acceptance criteria, such as ten or more fields, a change to a legacy system or a legal requirement.
3. Add type and factors.
4. Convert the total with a table: 1 and 2 become 1; 3 and 4 become 3; 5 and 6 become 5; 7 to 9, 8; 10 to 12, 13; above 12, 21.

```svg alt="Staircase: sums 1 and 2 become 1 point; 3 and 4 become 3; 5 and 6 become 5; 7 to 9 become 8; 10 to 12 become 13; above 12 become 21" legenda="Each step is a band in the official table. The dashed line shows what would happen if a factor were always worth one point."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M44 20V190H388" fill="none" stroke="#64748b" stroke-width="2"/><path d="M44 190L373 84" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/><path d="M57 182H102" stroke="#34d399" stroke-width="6"/><text x="79" y="173" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">1</text><path d="M104 167H149" stroke="#34d399" stroke-width="6"/><text x="126" y="158" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3</text><path d="M151 152H196" stroke="#34d399" stroke-width="6"/><text x="173" y="143" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><path d="M198 129H266" stroke="#34d399" stroke-width="6"/><text x="232" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">8</text><path d="M268 91H337" stroke="#fb8b8b" stroke-width="6"/><text x="302" y="82" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">13</text><path d="M339 30H384" stroke="#fb8b8b" stroke-width="6"/><text x="361" y="21" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">21</text><text x="91" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="138" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="185" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="256" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="326" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="212" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">sum of type and factors</text><text x="52" y="34" font-size="15" fill="#a9b7c6" text-anchor="start">points</text><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">From 9 to 10, one factor is worth 5 points.</text></svg>
```

What does this solve, and what does it leave unsolved? The analysis that follows is this lesson's.

**It solves the hidden ruler.** Two people with the same text and the same table tend to come close. The table is a written ruler, which anyone can challenge.

**It swaps what is measured.** The SPP counts features of the request. It doesn't look at the system the request will go into. A simple query in a thirty-year-old system with no tests is worth 1, or 2 in the sum if the legacy system is mentioned, and it is still worth 1 after conversion. The effort may be ten times greater. The document calls it an estimate of effort based on observable functional complexity [@sisp2026, p. 234]. Those are two things, and the link between them has to be measured in each department.

**It breaks addition.** The table has steps. A story with a total of 5 is worth 5 points. Split into two with a total of 3, it is worth $3 + 3 = 6$. One with a total of 12 is worth 13. Split into two with a total of 6, it is worth $5 + 5 = 10$. The same work changes size depending on the cut. From 9 to 10, a single extra factor adds 5 points. Whoever writes the story gains influence over the measure.

**It depends on the text.** Only written factors count, and inferring is forbidden [@sisp2026, p. 238]. That rewards well-written criteria, which is good. It also rewards **long** criteria, which isn't.

The guide itself sets an important limit: the SPP should not be used exclusively for payment. The recommendation is to support planning and to follow the minimum expected productivity [@sisp2026, p. 208]. The second use is already a form of holding people to account, and the part on what goes wrong shows what tends to happen to measures used that way. We didn't find, in our search, a study that measured whether two people reach the same SPP. The document states that the same input tends to give the same result [@sisp2026, p. 209]. It is a good hypothesis and a cheap one to test.

## What forty years of function points have taught
The idea of a written ruler isn't new, and it has a research history. Function points faced the same accusation of subjectivity. Chris Kemerer did what was missing: he had two people count the same system, without conferring, in real organisations. The counts differed by about 11% on average. Across 27 systems, the correlation between the two was 0.80 [@kemerer1990, p. 24]. With a manual and training, the ruler becomes fairly reliable.

Reliable means that people agree. It doesn't mean that the number forecasts effort. A set of scales that always reads two kilos too many is also reliable.

What links the two measures? The studies contradict each other. A case study in a private company, with 2,191 stories in 18 iterations, found a strong correlation between function points and story points: 0.71. Huijgens and van Solingen repeated the question in a Dutch bank, with two teams and 14 iterations, and found a **negative** correlation: −0.36 and −0.60 [@tawosi2022, p. 9; @huijgens2014]. With so few teams, neither settles the matter. Together, they warn that there is no general exchange rate between the two kinds of point. Anyone who offers a ready-made conversion table is selling an average that may have the opposite sign in your case.

## Medicine has paid by points for decades, and measured the result
There is a giant experiment with relative points that are standardised and used for payment. Medicare, the public health insurance for older people in the United States, works out a good share of what it pays physicians using **relative value units**. Each of about 7 thousand services receives a value that reflects the time and intensity of the work, compared with the others. In 2013, this guided around 70 billion dollars [@gao2015].

The values are suggested by a committee of the medical association. The scoring comes, in part, from questionnaires answered by those who perform the service. It is a whole country's *planning poker*, with two differences: the voters are paid according to the vote, and the game is audited.

Congress's watchdog found problems in the data. The median response rate for the 2015 questionnaires was 2.2%. In 23 of the 231, the number of responses fell below the required minimum. A member of the committee itself said that the specialties' recommendations were probably inflated. The committee knows this and discounts them: it often recommends a value in the lowest quarter of the responses [@gao2015, p. 25-26]. One side pads, the other cuts, and the final number is a settlement.

The natural prediction is that all the times are exaggerated. David Chan, Johnny Huynh and David Studdert went to check. They compared the committee's times with those recorded in real operations, across 108 reviews. The typical error was large, about 20%. And it did **not** lean either way: on average, the times were neither longer nor shorter than the real ones. Even so, the error had winners and losers. Orthopaedic surgeons received around 160 million dollars more over five years. Heart and chest surgeons, 130 million less. And the reviews improved accuracy in only 47% of cases [@chan2019, p. 1546].

Three lessons for anyone thinking of standardising points:

- **An average error of zero doesn't guarantee fairness.** Two teams may be measured with an error of 20% in opposite directions, and the overall spreadsheet balances.
- **Good intentions don't resolve a conflict of interest.** The most promising way out is to bring in time data from outside the group that votes.
- **A table ages.** Reviewing it is expensive, and doesn't always improve it.

::: limite How far the comparison goes
A common operation is repeated thousands of times, with a start and an end marked on the clock. A user story happens once. If a system with so much data and so much scrutiny still errs by 20% per item, expecting more of points in software would be optimistic. The analogy with *planning poker* is this lesson's.
:::

## In a public contract, the point is one of four doors
Brazil's Ordinance SGD/MGI No. 750, of 2023, defines how SISP departments contract software development. It allows four forms of payment [@portaria750, art. 5º]:

- by function points, with hours of technical service as a complement;
- a fixed amount per *sprint* carried out;
- allocation of professionals, tied to results;
- a fixed monthly amount per set of systems, for support.

All of them are tied to minimum service levels. Read the list through this lesson's eyes. The first pays for **size**, with a written ruler. The second, for **time**. The third, for **people**. The fourth, for **keeping things running**. Each creates an incentive: to increase the counted size, to stretch the number of iterations, to keep people busy, to leave alone whatever works. There is no neutral form. What there is, is watching the foreseeable side effect of each. This reading of the incentives is the lesson's, not the ordinance's. It has since been complemented by others; check the version in force before using it.

# quebre
## Points follow time, from a distance
The board in the picture was wrong to compare teams. Within a single team, does the point say how long the item will take? The largest study we found answers with numbers.

Vali Tawosi, Rebecca Moussa and Federica Sarro analysed open source projects that record points and the history of each item. For 32 projects, they measured the correlation between points and the time the item spent in progress [@tawosi2022, p. 5-7].

```svg alt="Thirty-two projects: 6 with a weak link between points and time, 21 with a medium link and 5 with a strong link" legenda="How many projects fell into each band of correlation between points and development time. Points tell you something, and rarely tell you much."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="36" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">weak</text><text x="380" y="36" font-size="15" fill="#fb8b8b" text-anchor="end">6 projects</text><path d="M24 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M41 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M58 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M75 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M92 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M109 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="20" y="98" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">medium</text><text x="380" y="98" font-size="15" fill="#facc15" text-anchor="end">21 projects</text><circle cx="30" cy="116" r="6.5" fill="#facc15"/><circle cx="47" cy="116" r="6.5" fill="#facc15"/><circle cx="64" cy="116" r="6.5" fill="#facc15"/><circle cx="81" cy="116" r="6.5" fill="#facc15"/><circle cx="98" cy="116" r="6.5" fill="#facc15"/><circle cx="115" cy="116" r="6.5" fill="#facc15"/><circle cx="132" cy="116" r="6.5" fill="#facc15"/><circle cx="149" cy="116" r="6.5" fill="#facc15"/><circle cx="166" cy="116" r="6.5" fill="#facc15"/><circle cx="183" cy="116" r="6.5" fill="#facc15"/><circle cx="200" cy="116" r="6.5" fill="#facc15"/><circle cx="217" cy="116" r="6.5" fill="#facc15"/><circle cx="234" cy="116" r="6.5" fill="#facc15"/><circle cx="251" cy="116" r="6.5" fill="#facc15"/><circle cx="268" cy="116" r="6.5" fill="#facc15"/><circle cx="285" cy="116" r="6.5" fill="#facc15"/><circle cx="302" cy="116" r="6.5" fill="#facc15"/><circle cx="319" cy="116" r="6.5" fill="#facc15"/><circle cx="336" cy="116" r="6.5" fill="#facc15"/><circle cx="353" cy="116" r="6.5" fill="#facc15"/><circle cx="370" cy="116" r="6.5" fill="#facc15"/><text x="20" y="160" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">strong</text><text x="380" y="160" font-size="15" fill="#34d399" text-anchor="end">5 projects</text><rect x="24" y="172" width="12" height="12" fill="#34d399"/><rect x="41" y="172" width="12" height="12" fill="#34d399"/><rect x="58" y="172" width="12" height="12" fill="#34d399"/><rect x="75" y="172" width="12" height="12" fill="#34d399"/><rect x="92" y="172" width="12" height="12" fill="#34d399"/><text x="200" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">each mark is an open source project</text></svg>
```

The average correlation was 0.40, ranging from 0.18 to 0.62 depending on the project [@tawosi2022, p. 7]. Zero would mean no link; 1, perfect order. The word "medium" is a little misleading. Another measure in the same study, Kendall's, allows a translation. Its average was 0.31 [@tawosi2022, p. 7]. Leaving ties aside, that means that, in about a third of the pairs of items, the one that received **fewer** points took **more** time.

The second finding matters more to anyone who adds. If the ruler were uniform, an item of 5 would take five times as long as an item of 1. In more than half of the projects, the slope of the large items differs clearly from that of the small ones. The authors recommend splitting large items before scoring them [@tawosi2022, p. 8]. It is the same recommendation we reached with the simulation, arriving by another road.

::: limite What this study really measures
Time in progress isn't effort: it includes lunch, waiting and weekends. Where there was time recorded by people, in four projects, the picture was similar. These are open projects, with contributors working at varied hours, and generalising to companies is uncertain. And a weak correlation per item doesn't prevent a good forecast of the **sum**, because errors cancel out. The study shows that points are poor at saying how long **this** item takes. It didn't test the forecast of a delivery.
:::

That last sentence saves Sunflower. Jussara divides sums. The one in trouble is whoever looks at an item of 5, sees that it took nine days and demands an explanation.

## Why the sum gets right what the item gets wrong
It looks like a contradiction: the point says little about an item and may serve for the whole list. We can prove why, and the proof shows the condition.

::: teorema The relative error of the sum shrinks with the number of items
Take $m$ items with mean time $\mu$, each with an independent error of mean zero and deviation $s$. The relative error of the sum has deviation $\dfrac{s}{\mu\sqrt{m}}$.
:::

::: demonstracao
Independent errors have variances that add up: the variance of the total error is $m s^2$, and its deviation is $s\sqrt{m}$. The expected total time is $m\mu$. The ratio is $s\sqrt{m}/(m\mu) = s/(\mu\sqrt{m})$.
:::

If each item errs by as much as its own size, $s = \mu$, a single item has an error of 100%. Nine items added up, 33%. Thirty, 18%. A hundred, 10%. That is why the forecast for the shop makes sense and the demand about the basket doesn't.

The word that holds everything up is **independent**. If all items run late for the same reason, such as a supplier who doesn't answer, the errors move together and the sum doesn't improve with quantity. A list of a hundred items that depend on the same person is, for this purpose, a list of one item. [aula:dependencia] looks for those common reasons.

## One in ten changes after it was agreed
The sum "120 points left" looks like a fact. It moves on the inside. Jirat Pasuksmit, Patanamon Thongtanunam and Shanika Karunasekera followed 19,349 items from open projects. On average, 10% had their points changed **after** entering a sprint. When the change was upwards, which happened in 57% of the cases, the typical increase was between 58% and 100% [@pasuksmit2022, p. 3].

Another result is more useful day to day. Points that did **not** change reflect time better than those that did, even when compared with the final value [@pasuksmit2022, p. 3]. An item that had to be rescored is an item nobody understood well. The change tends to come with an alteration to the text, often to the scope [@pasuksmit2022, p. 4]. The unstable number is an alarm about the request, and not a failing of those who voted.

## When the measure becomes the target: four ways of breaking
The first pass warned that team B would quickly learn to give higher scores. The phenomenon has a name, Goodhart's law, and is usually quoted in a single sentence. David Manheim and Scott Garrabrant separated four mechanisms [@manheim2019, p. 1-5]. All of them turn up with points. The examples are this lesson's.

| Mechanism | What happens | With points |
|---|---|---|
| Regressional | Choosing the highest value also chooses the largest error | The "team of the quarter" was the one that overestimated most |
| Extremal | The relationship held in the ordinary range and fails outside it | Twice the velocity isn't twice the work |
| Causal | People act on the signal, and not on the cause | Splitting items to raise the count |
| Adversarial | Someone with another goal exploits the measure | A supplier paid by the point writes longer stories |

The distinction matters because the remedies differ. Against regression, use an average over several periods. Against an adversary, that does nothing.

The case of points is more fragile than that of other measures. To inflate a sales figure, someone has to sell or commit fraud. To inflate points, it is enough to believe, sincerely, that the item is difficult. Write velocity as $V = \alpha w$, ruler times work. Whoever demands $V$ offers two ways out: raising $w$, which costs effort, and raising $\alpha$, which costs nothing. Someone who only sees $V$ can't tell one from the other. Under pressure, a rise in velocity stops being news, even when it is true. The team that really improved loses its means of showing it.

## The team of the quarter that gets worse after the prize
The regression mechanism deserves a sum, because it produces injustices nobody notices. Imagine eight identical teams. All have a mean velocity of 20, on the same ruler, with a deviation of 4 per quarter. The board rewards the highest.

The largest of eight draws is, on average, close to 25.7. The winning team receives the prize and, in the following quarter, returns to its 20. The dashboard shows a fall of 22% right after the award. Someone will conclude that the team became complacent. The worst team, which was told off, will "improve" for the same reason. The board learns that telling people off works and praise spoils them. Both lessons were born of chance.

Before rewarding or pressing, ask whether the difference would survive a second quarter. [aula:controle] teaches how to separate common variation from a signal.

## What has no points stops being done
Economics has a model for what happens when a job has several parts and only one of them is convenient to measure. It was proposed by Bengt Holmström and Paul Milgrom in 1991, and the 2016 Nobel committee sums it up like this: rewarding only what is measured concentrates effort there, and the other parts wither. If the part that is hard to measure is important, the best way out may be weak incentives for **everything**, or a fixed salary without a bonus [@nobel2016, p. 11-12]. The committee's example is a teacher paid by the pupils' test scores.

The same text gathers evidence. In Chinese factories, a bonus per piece raised output and brought quality down. In an experiment with teachers, the reward increased coaching for the test, with little sign of better teaching [@nobel2016, p. 13].

A short argument shows how strong this is. A team has 40 hours to divide between new items and care: testing, review, cleaning up. Each hour on a new item earns points. Each hour of care avoids, let us say, two hours of repair the following month. For the company, care is worth double. For someone pressed for **this** iteration's points, it is worth zero. Nobody needs to be lazy or dishonest for care to vanish. The numbers are invented, and the direction doesn't depend on them.

The way out isn't to invent points for care. Then it gets inflated as well. The way out is to set aside part of the capacity before scoring, for example one day in five, and not to demand a number from it.

## Pressure has a cost the chart doesn't record
Jeffries describes the sequence from his own experience. Management asks for more. The team rushes and saves on tests and on careful construction. Defects increase, rework increases, the pace falls, and the pressure goes up [@jeffries2019]. It is the testimony of someone who saw it, not a measurement. The review on time pressure discussed in [aula:estimativa] points the same way: more speed in the short run and less quality.

Points add a layer. In many teams, rework receives points too. A defect created in March and repaired in April counts twice: when the item was delivered and when it was mended. The team that errs more shows a higher velocity. If you can change only one rule, change this one: repairing a recent defect takes up the iteration's capacity, appears on the board and **adds no points**.

## Who pays for other people's ruler
The discussion about points looks technical. It distributes power inside the team and outside it.

- **Those who are new.** A newcomer votes 13 where the veterans vote 3. Both answers may be right: the item takes longer with them. When the group presses them to lower the card, people learn that it is better not to show difficulty.
- **Those who do invisible work.** Helping a colleague, reviewing, being on call, documenting. None of it has points. If appraisal uses points per person, those who help fall behind those who keep to themselves.
- **Those who speak less.** Simultaneous voting protects the first round. The discussion that follows isn't protected. It is worth agreeing that the highest card speaks before the lowest, and that the longest-serving people speak last.
- **Those who wait.** Dalva received "120 points" and had to insist in order to hear weeks. Internal language shown to outsiders works like a closed door.

**Points per person have no legitimate use that we know of.** The item is chosen by the team, helped along by several hands and scored by a vote. Dividing the number by whoever moved the card produces a false portrait and teaches everyone to avoid difficult tasks. This is the lesson's position, and not the result of an experiment.

## When to leave points aside
- **The items are already similar.** Count them.
- **Work arrives unplanned**, as in support. Measure response time and the queue, with [aula:littleproc].
- **The team is less than a month old.** There is no history to give the sum a meaning.
- **There is a contract with payment.** Use a measure with a written, auditable rule, and watch the side effect.
- **Nobody uses the number to decide.** Jeffries suggests dropping as waste whatever brings no value. He also wishes good luck to those who like them and get on well with them [@jeffries2019].

Keep the conversation in every case. The moment when one person turns over a 3 and another turns over a 13 is worth more than both numbers.

::: debate Drop points or repair how they are used?
**Drop them.** The possible author himself is sorry. The link with time is modest. The temptation to compare is, in his words, irresistible for many managers. Counting items gives almost the same result without the risk.

**Repair.** Counting assumes similar items, which demands a skill that new teams don't have. Voting reveals misunderstandings early. The abuse comes from management and would move to the count: a team pressed for the number of items also learns to slice.

**Where each is right.** The last argument on each side cancels out: any measure people are pressed on spoils. What remains is the question about conversation. If your team talks well without cards, drop them. If it only talks because of them, keep the cards and throw the number away after the meeting.
:::

# agora
## Exercises, from the ruler to the contract
::: exercicio 1. Allowed or not?
Say whether each operation makes sense and what it assumes: (a) sorting items by points; (b) adding the points of the last four iterations; (c) saying that an item of 8 takes four times as long as one of 2; (d) averaging the velocities of three teams; (e) comparing the team's velocity today with that of two years ago; (f) dividing the points left by the velocity.
:::

::: solucao
(a) It makes sense and needs only order. (b) It makes sense if the ruler was the same in all four iterations and if only finished items count. (c) It assumes a ratio scale. Check it in the history: in more than half of the projects in the study by Tawosi and colleagues, large and small items don't follow the same proportion. (d) It doesn't make sense: it adds different rulers. The result has no unit. (e) Only with rescored anchor items. Two years are long enough for people and ruler to change. (f) It makes sense if the items left and the items finished use the same ruler. It is the only one of the six that yields iterations.
:::

::: exercicio 2. The choir and its website
The team building a choir's website has 90 points to do. The last four iterations had 12, 15, 18 and 15 points. On average, 3 points come in per iteration. (a) Work out the iterations for the worst, the mean and the best velocity. (b) Arrivals rise to 9. Redo it for the mean. (c) What conversation do the two results call for?
:::

::: solucao
(a) Worst: $\lceil (90-3)/(12-3) \rceil = \lceil 9.67 \rceil = 10$. Mean, 15: $\lceil 87/12 \rceil = \lceil 7.25 \rceil = 8$. Best: $\lceil 87/15 \rceil = \lceil 5.8 \rceil = 6$. (b) $\lceil (90-9)/(15-9) \rceil = \lceil 13.5 \rceil = 14$. (c) Velocity didn't change, and the time almost doubled. The conversation is about what comes in: who asks, by what criterion, and what goes out when something comes in. Asking the team to "speed up" from 15 to 17 would take it from 14 to 11 iterations. Cutting arrivals from 9 to 3 takes it to 8.
:::

::: exercicio 3. Anchors
Teams Cedar and Dahlia scored the same four items. Cedar: 3, 5, 8 and 2. Dahlia: 8, 13, 20 and 5. In the last iteration, Cedar made 24 points and Dahlia 50. (a) What is the factor between the rulers? (b) How much did Dahlia make on Cedar's ruler? (c) The director concludes that "Cedar is 22% more productive". What do you answer?
:::

::: solucao
(a) The ratios are 2.67, 2.6, 2.5 and 2.5. Using the sums, $46/18 \approx 2.56$. (b) $50/2.56 \approx 19.6$. (c) The sum is right and the conclusion isn't. $24/19.6 \approx 1.22$ compares rulers in **one** iteration. What is missing: each team's variation, the difficulty of the system each works on, what came back with defects and what was done without points. Besides, the next time the teams know they will be compared, the anchors stop being trustworthy. Ask the director what decision she wants to make. If it is where to invest, there are better questions: what each team waits for from others, and for how long.
:::

::: exercicio 4. Counting with the official guide
Use the SPP steps described in the lesson. A story involves processing with rules (base 3), changes a legacy system (+1), has more than ten fields (+1), requires an audit record (+1) and queries an external system (+1). (a) What is the final score? (b) The team splits it in two: one with rules, legacy and fields; another with rules, audit and the external query. How much does that give? (c) What does this teach whoever pays by the point?
:::

::: solucao
(a) The text mentions a query to an external system, and the guide says that external integration prevails over the other types. The right base is 4, not 3. The sum is $4 + 4 = 8$, which becomes 8 points. Whoever used base 3 reached 7, which also becomes 8: the band hid the mistake. (b) The first: $3 + 2 = 5$, which becomes 5. The second: base 4, plus audit and query, $4 + 2 = 6$, which becomes 5. Total: 10. (c) The same delivery went from 8 to 10, an increase of 25%, only because of the cut. Splitting stories is good practice, and the contract shouldn't punish it. It should agree beforehand how splits will be made and check a sample.
:::

::: exercicio 5. The error that doesn't cancel out
A team scores 40 items. In each one, rounding is off by up to 25% either way, with no preference. On top of that, the team forgets the tests in all of them, which takes 20% off each item. (a) What is the largest possible error in the sum caused by rounding alone? (b) Which of the two errors is more worrying? (c) Does the second error spoil the forecast in iterations?
:::

::: solucao
(a) 25%, by the theorem, and only if all of them err the same way. In practice, it stays at a few percentage points. (b) The forgetting: it is smaller in each item and always has the same sign, so the sum ends up 20% low. (c) It depends, and this is where many people go wrong. If the **finished** items were also scored without tests, the whole ruler shrank evenly, and the first theorem saves the forecast: $0.8L / 0.8V = L/V$. If the team only began to forget now, the items left are 20% low and the velocity isn't: the forecast comes out optimistic. Constancy is worth more than exactness.
:::

## A qualifying case: the bonus per point
::: exercicio 6. Five months of Aurora
The council of Aurora, a fictional town, hired a supplier to maintain its citizens' portal. Payment is by standardised point, with a bonus if velocity grows 5% a month. The numbers are invented.

| Month | Points | Items delivered | Reopened for defects | Complaints received |
|---|---|---|---|---|
| 1 | 100 | 31 | 3 | 40 |
| 2 | 104 | 30 | 4 | 41 |
| 3 | 118 | 31 | 6 | 44 |
| 4 | 131 | 29 | 9 | 52 |
| 5 | 149 | 30 | 11 | 61 |

Other facts. The supplier explains that "stories became more complex because of the new law". The contract inspector recounted 10 stories from month 5 and reached 39 points, against 50 charged. The complaints mention screens that moved. The department head wants to renew for two years, because "productivity went up 49%". The supplier's team has two people off sick and works on Saturdays.

Write an opinion of up to two pages: (1) what the numbers support; (2) the rival explanations and how to separate them; (3) what to do about the payment already made and the next one; (4) the design of the new contract; (5) what remains to be known.
:::

::: solucao A defensible answer, with comments
**(1) What is supported.** Points rose 49%. Items stayed stable, around 30. Points per item went from 3.2 to 5.0. Reopenings went from 10% to 37% of the items. Complaints grew by about half. No line shows more delivery. "Productivity" is a word these data don't authorise.

**(2) Rival explanations.** First: the ruler shrank. The recount points that way: 39 against 50 is a difference of 28% over the recounted value, well above the 11% or so that Kemerer found between pairs of function point counters. The comparison is loose, because the measure is a different one. Second: the law brought real complexity. To separate them, have 10 stories from month 1 and 10 from month 5, shuffled, recounted blind by two people with no ties to the supplier. If those from month 1 also come out lower, the difference lies in who counts, and not in time. Third: the way stories are split changed. See whether there are more short stories with every factor ticked.

**(3) Payment.** Accuse nobody on the strength of 10 stories. Suspend the bonus, and not the payment for service rendered, until the recount. Provide for an adjustment in both directions: if the recount proves the supplier right, pay with interest. Deductions and sanctions are decided by the contract inspectors together with the legal department.

**(4) New contract.** Remove the bonus for growth: it buys growth in the number. Keep the point for planning and for checking proportion between request and price. Pay for accepted deliveries, with a deduction for items reopened within 60 days and one share tied to a result citizens feel, such as the time it takes to complete a service. Set aside capacity for maintenance without points. Recount 10% of the stories by draw every month, under a known rule. **Price:** more inspection work, which requires trained people at the council. The official guide recommends not using the SPP exclusively for payment.

**(5) What is missing.** The text of the law and when it came into force. The hours worked. The state of the portal before the contract. And the situation of the team: Saturday work and illness are a sign that the bonus is being paid for with health. That has to go into the opinion, even if nobody asked.

**Another answer also stands:** renew for six months under the current contract without the bonus, so as not to interrupt the service during the investigation. It is preferable if changing suppliers would leave the portal without maintenance. **What doesn't stand** is renewing for two years on the basis of the 49%, or terminating for fraud on the present evidence.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Reading the table | "It went up 49%" | Compares points with items | Links points per item, reopenings and complaints |
| Explanations | Picks one | Lists two or three | Says which data separate each one, and designs the blind recount |
| Incentive | Asks for more inspection | Removes the bonus | Foresees the side effect of what it proposes |
| People | Absent | Mentions the team | Treats the illness as part of the result |
| Prudence | Accuses or acquits | Suspends and investigates | Provides for adjustment both ways and says who decides |

## A research project that fits into a semester
**Question.** Do two people who apply the SPP to the same story reach the same value? And does that value follow time better than the team's own scoring?

**Method.** An agreement study with a crossed design, inspired by Kemerer's. Draw 60 stories from two or three departments or open projects in Portuguese. Four trained people count separately, each story by two of them. A team scores the same stories with cards, without seeing the other values.

**Data.** Raw sum, final value, time in progress and text of the story. Keep the sum from before the table of bands: conversion may hide or create disagreement.

**Analysis.** Mean difference between pairs and coefficient of agreement, with an interval, for the sum and for the final value. Then the correlation of each measure with time, within each project.

**Threats to validity.** People trained by the same researcher agree more than in real life. Time in progress isn't effort. Stories from open projects have shorter acceptance criteria than the government's.

**What would change the conclusion.** If agreement is high and the correlation with time equals that of the cards, the written ruler wins: it measures the same and can be audited. If agreement is high and the correlation lower, the SPP is a good measurer of text and a poor forecaster of work.

# lembrar
## The machine that learns to vote
The busiest topic in research is predicting points with machine learning. The story has three acts, and a lesson that holds for other fields.

**First act.** Morakot Choetkiertikul and colleagues trained a neural network to read the item's text and suggest the points [@choetkiertikul2016]. The result excited the field.

**Second act.** Tawosi, Moussa and Sarro redid the study with 31,960 more items. The network beat the most naive guess possible, that of always answering the project's **median**, in only 8 of 42 comparisons with statistical significance [@tawosi2022b, p. 1]. The likely reason is instructive: two items may be about the same subject and need very different amounts of work, one creating the feature and the other changing a detail of it [@tawosi2022b, p. 17]. In his thesis, Tawosi changed the target and tried to predict time. The median came second among all the methods, almost level with the best [@tawosi2023, p. 139-141].

**Third act.** In 2026, a group from the Rochester Institute of Technology reported that language models, with no example from the project, predict points better than networks trained on 80% of the data. With a few examples, they improve further [@shetty2026]. The article itself warns that it ran no statistical tests, for budget reasons, and that it used four models and 16 projects [@shetty2026, p. 10]. In Brazil, Giseldo Néo's thesis, defended in 2025 at the Federal University of Campina Grande, built a dataset from GitLab and reports gains with readability attributes and with language models [@neo2025, p. vi].

Notice what all these studies try to get right: the number that **people** wrote. If that number follows time from a distance, imitating it perfectly reproduces the same mistakes. Tawosi and colleagues say so clearly [@tawosi2022, p. 2]. There is also a loss that accuracy doesn't measure. If the machine votes, nobody turns over a 3 in front of a 13, and the conversation that justified the meeting disappears.

One interesting way out changes the question. Instead of asking for a number, ask for the comparison: which of these two items is more work? A study with 23,313 items trained its model only on such pairs and reached a performance similar to that of the numbers. In the test with people, comparing pairs was slightly faster and brought more confidence. There were few teams, made up of students [@khan2025, p. 25-26]. It is a return to the original idea of the point.

## Open problems, and how to attack each one
::: aberto Does adding points forecast delivery better than counting items?
The reports say it makes no difference, and our simulation says it depends on how much items vary. **Question:** under which condition does each win? **Method:** in Tawosi's open dataset, go back in time, forecast each release with both rules and compare the errors. **Data:** projects with points and release dates. **Threat:** teams that record points for years are the ones that get on well with them. **What would change the conclusion:** if points win even when items are similar, voting carries information that counting loses.
:::

::: aberto Does the ruler shrink by itself, or only under pressure?
Point inflation is well known in practice. We didn't find, in our search, a study that measured it with anchor items. **Question:** how much does the ruler change in a year, with and without a velocity target? **Method:** every quarter, teams rescore old items blind, without knowing they are old. **Data:** ratio of the new score to the original. **Threat:** someone recognises the item; the system changed and the item did become harder. **What would change the conclusion:** equal drift in both groups would point to memory, and not to incentives.
:::

::: aberto Does the standardised point withstand use in contracts?
The SISP guide dates from 2026 and has no evaluation that we have found. **Question:** does the average score per story rise after the SPP enters the contract? **Method:** a time series before and after, with departments that haven't adopted it yet as a comparison. **Data:** archived stories and acceptance criteria, recounted by third parties. **Threat:** departments that adopt first are different. **What would change the conclusion:** two years of stability would be a pleasant surprise, and a reason to revise this lesson's pessimism.
:::

## What would make this lesson change its mind
- If the comparison between points and counting, on release data, favours points by a wide margin, the recommendation to split and count loses strength.
- If a written standard shows high agreement **and** a strong link with effort in several departments, "never compare teams" becomes "compare with care, for this kind of work".
- If teams that abandon the cards start finding misunderstandings later, the value of voting will have been underestimated here.

## Take this into Monday
1. Choose three finished items, one small, one medium and one large. Write down why they received the points they did. It is your ruler, on paper for the first time.
2. On the next noticeboard, put two numbers: what left and what came in.
3. Look at the last ten items. If almost all of them have between 2 and 5 points, make the forecast by counting as well and compare in a month's time.
4. If someone asks for another team's velocity, ask what decision lies behind it. Offer the data that answer it.
5. Find a place where points appear per person and delete it.
