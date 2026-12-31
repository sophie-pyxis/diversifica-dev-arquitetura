# ideia
## Heat is a sum with three opinions inside
The first pass defined heat as the importance times the distance to the target. It is worth writing the sum out in full, because each piece of it has an origin and a defect of its own.

$$ h_c = w_c \times (m_c - a_c) $$

For each capability $c$, $w_c$ is the importance, $a_c$ is today's level and $m_c$ is the target. These are three scores given by people. The product looks like a measurement, like the temperature in the thermal camera, and it is a combination of three judgements.

::: definicao Capability heat map, in this lesson
A list of capabilities that do not overlap, one score per capability obtained by a stated rule, and a colour assigned by bands of that score. These are **three choices**: how to divide the list, how to work out the score and where to cut the bands. Changing any of them changes the picture, while the hospital stands still.
:::

The list itself, with its names and definitions, is the subject of [aula:capacidade]. Here it already exists, and the question is what to do with the colours.

## The idea was born in marketing, in 1977
Separating what matters from what already goes well has a long history outside technology. **Importance-performance analysis** is credited to John Martilla and John James, in 1977. People are asked how much each aspect of a service matters and how it is doing, and each aspect becomes a point on a grid with four parts. Feng and colleagues reviewed this family of methods and count more than thirty reference papers, on ports, hotels, hospitals, schools and banks [@feng2014, p. 3-6].

| | Doing badly | Doing well |
|---|---|---|
| **Matters a lot** | Concentrate effort | Keep up the good work |
| **Matters little** | Low priority | Perhaps too much effort |

The heat map inherited the grid and changed two things. Those who answer are no longer the people served and are, nearly always, the managers. And "doing badly" became "far from the target", which allows something mediocre to need nothing, if the target is mediocre too.

That second change is a real improvement. Not every capability needs to reach 5. "Keep the archive" with a target of 2 says, in writing, that the hospital accepts a modest archive. It is a decision, and the map leaves it in view.

The family has more than one relative. Feng and colleagues applied four variants of the method to the same data on ports. The variants pointed to seven very important aspects. Four of them appeared in three variants, one appeared in two and two in only one. **None was picked by all four** [@feng2014, p. 23]. The data did not change. What changed was the theory hidden inside each sum.

## What companies really colour in
Svyatoslav Kotusev and Ayed Alwadain studied 27 organisations, most of them in Australia. Nineteen used capability models, and the authors found nine uses linked to technology investment [@kotusev2024, p. 207-215]. The table below arranges the nine and counts how many organisations practised each. The count is this lesson's, made from the lists the paper publishes.

| What is marked on the map | Looks at | Organisations |
|---|---|---|
| Known problems | today | 2 |
| Support from technology | today | 6 |
| Overall maturity today | today | 7 |
| Maturity of each component | today | 4 |
| Importance, by the executives' intuition | future | 7 |
| Business objectives | future | 7 |
| Desired maturity | future | 10 |
| Distance between today and the target | future | 9 |
| How much has already been spent on each | past | 3 |

Two numbers deserve a pause. **Nine** coloured in the distance, which is the basis of heat in this lesson. And only **three** went back to see where the money had ended up. Most use the map to promise, and few use it to check.

The study describes uses reported by architecture professionals. It does not compare results. The authors warn that the sample is too small to say which use is the most popular in general [@kotusev2024, p. 216].

## Needing, mattering and being worthwhile are different things
Heat answers one question: where the **need** is greatest, according to those who gave the scores. The decision to invest asks for three more answers, and none of them is in the sum.

1. **How much does it cost** to close the distance? Two points in "Book appointments" may call for a new system. Two points in "Buy supplies" may call for a spreadsheet and a contract.
2. **Does the investment work?** A capability may be hot while nobody knows how to improve it.
3. **What does it depend on?** Better booking, with no bed and no doctor, fills the diary with promises.

Kotusev and Alwadain mention a frequent misunderstanding that starts here: a low maturity does not always rise with more money for systems. Sometimes the system exists and nobody uses what it offers; sometimes training is missing [@kotusev2024, p. 209]. Heat says where it hurts. The remedy is another question.

Lawrence Phillips and Carlos Bana e Costa add the collective reason: the best choice for each unit, added up, is rarely the best choice for the organisation [@phillips2007].

## Neighbours of this lesson
A complete case about credit, with scores justified one by one, is in [aula:capcredito]. Deciding the fate of each system is [aula:racional]. Turning differences into packages of work is [aula:lacuna]. Assessing the practice of architecture itself is in [aula:maturidadeea]. This lesson looks after one thing: **what a score and a colour let you conclude**.

# imagine
## The camera measures, and the map asks
**Where the picture is right.** The camera shows a region and leaves the decision to the family. That is the proper role of colour: to shorten the search.

**Where it misleads.** A thermal camera has a sensor and a unit. Two people with identical cameras see the same red window. In a capability map, the sensor is somebody's opinion. Change the person, and the window may turn blue. A more faithful picture would be this: the whole family close their eyes, each says where they feel cold, and someone paints the house with the average.

**What it hides.** The camera does not show the price of the window. It does not show who sleeps in the back bedroom and was not consulted. And it gives no warning that sealing the gap under the door raises the pressure on the window. Price, absentees and the effect of one thing on another are the three subjects of the rest of this lesson.

# preveja
## The mistake in the question: importance shouts loudest
In the prediction, "Free up beds" is tempting because an importance of 5 is the score most readily defended out loud. Distance asks for a second sum. People who decide in a hurry swap the hard question, "where does the next pound change most?", for the comfortable one, "what matters most?".

There is a similar and less visible mistake: assuming that people can say what matters to them. Greenland, Combe and Farrell followed an international bank that measured customer satisfaction in an African country. The same set of answers was analysed in two ways. In the first, the importance people stated was used. In the second, importance was derived: which aspects moved together with overall satisfaction. In each analysis, one of the four services at the top of the list would receive **no resources at all** if the other had been used [@greenland2016, p. 14].

The authors suggest a reason. People mention what is concrete, such as cash machines and queues, and leave out what affects them without their noticing [@greenland2016, p. 15-16]. In the hospital, everyone sees "Book appointments". "Control infection" shows up only when it fails.

## The mistake in sharing out: the shape of the list pulls the money
Now the prediction that hardly anyone makes. If you ask a group to divide a budget between the boxes on a map, the **number of boxes** changes the division.

The phenomenon is called partition dependence. People tend to spread the resource evenly between the categories they see, even when they know that the categories are arbitrary. In a study cited by Xing and colleagues, five charity funds were shown side by side, and the only international one received 21% on average. When the four local ones were grouped into a single category, the international fund came to receive 55% [@xing2020, p. 2].

Xing and colleagues repeated another version of the experiment, on student grants by income bracket, with people at a college who had a direct interest in the matter. The effect appeared. In a second experiment, they showed both possible divisions and let each participant draw their own, so that nobody could doubt that it was arbitrary. The effect remained, with no reliable sign of a fall [@xing2020, p. 11].

::: limite Not everything that is divided suffers from the effect
The same paper reports that a version with sweets in bowls failed in three attempts at replication, and admits that its own sample was small [@xing2020, p. 3 and 11]. The tasks are done in a laboratory or on paper, with imaginary money. Carrying the result over to a hospital budget is a reasonable hypothesis, and not a measured fact.
:::

The consequence for the map is direct. Whoever draws up the list is already influencing the budget.

| Drawing A | Drawing B |
|---|---|
| Book appointments | Book by phone |
| Buy supplies | Book through the app |
| Free up beds | Book follow-ups |
| | Buy supplies |
| | Free up beds |

```svg alt="Two bars with the same budget. In drawing A, Booking takes one box out of three, 33%. In drawing B, it takes three out of five, 60%" legenda="In yellow, Booking's share in a naive even split. The work is the same in both drawings; what changed is the number of boxes."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="34" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Drawing A: three boxes</text><text x="20" y="144" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Drawing B: five boxes</text><rect x="20" y="46" width="117" height="50" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="78.5" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">Booking</text><rect x="141" y="46" width="117" height="50" rx="6" fill="#232b35" stroke="#94a3b8" stroke-width="2.5"/><text x="199.5" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">Supplies</text><rect x="262" y="46" width="117" height="50" rx="6" fill="#232b35" stroke="#94a3b8" stroke-width="2.5"/><text x="320.5" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">Beds</text><rect x="20" y="156" width="69" height="50" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="54.5" y="187" font-size="15" text-anchor="middle" fill="#e6edf3">Phone</text><rect x="93" y="156" width="69" height="50" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="127.5" y="187" font-size="15" text-anchor="middle" fill="#e6edf3">App</text><rect x="166" y="156" width="69" height="50" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="200.5" y="187" font-size="15" text-anchor="middle" fill="#e6edf3">Return</text><rect x="239" y="156" width="68" height="50" rx="6" fill="#232b35" stroke="#94a3b8" stroke-width="2.5"/><text x="273.0" y="187" font-size="15" text-anchor="middle" fill="#e6edf3">Suppl.</text><rect x="311" y="156" width="68" height="50" rx="6" fill="#232b35" stroke="#94a3b8" stroke-width="2.5"/><text x="345.0" y="187" font-size="15" text-anchor="middle" fill="#e6edf3">Beds</text><text x="78" y="116" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">33%</text><text x="127" y="228" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">60%</text><path d="M22 102H136" stroke="#facc15" stroke-width="3"/><path d="M22 212H234" stroke="#facc15" stroke-width="3"/><text x="200" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">The same budget, split evenly.</text></svg>
```

In a naive even split, booking receives a third in drawing A and three fifths in drawing B. Nobody lied. Somebody gave more detail to the part they knew best, and that is often the part belonging to whoever made the map.

**Defence.** Keep the same degree of detail across the whole level. Ask for the division twice, with two groupings. If the result changes a great deal, the team is still reacting to the drawing.

## The mistake of repeating: last year has already decided
There is a third prediction that often fails: that the new map will move the money. Hall, Lovallo and Musters, in a study by the consultancy McKinsey, followed 1,616 companies in the United States with more than one business, between 1990 and 2005. The correlation between the capital each unit received in one year and in the next was, on average, 0.92. In a third of the units, 0.99 [@hall2012, p. 2-3].

The authors also describe a game with executives. All received the same data about an invented company, and half saw the previous year's budget. That group repeated the past far more, in a case where the past did not help to predict anything [@hall2012, p. 5].

Read this with two precautions. The account of the game gives neither sample nor method. And the consultancy sells the service of reallocating resources. The figure of 0.92 comes from public data and is the firmest piece. It justifies an awkward question in the meeting: "if we take the map off the wall, how does this year's budget differ from the last one?".

# rodar
## Move the yardstick and see who stays in front
The sum from the first pass treated the step from 4 to 5 as equal to the step from 1 to 2. Nobody measured that. Going from "does not work" to "works sometimes" may be cheap, and going from "very good" to "excellent" may be worth more or cost more.

The experiment below tests the assumption. Each of the four steps between levels can be worth 1, 2 or 3. That gives $3^4 = 81$ yardsticks, all of which respect the order of the levels. For each one, we work out the heat again and note the first two.

You can count them without testing each one. "Booking" is almost always in front, so the contest is for the second place. The heat of "Supplies" is 3 times the sum of the first two steps. That of "Beds" is 5 times the last step.

| The last step is worth | Heat of Beds | Combinations of the first two steps in which Supplies wins | Tie | Beds wins |
|---|---|---|---|---|
| 1 | 5 | 9 | 0 | 0 |
| 2 | 10 | 6 | 0 | 3 |
| 3 | 15 | 1 | 2 | 6 |
| **Sum, out of 27** | | 16 | 2 | 9 |
| **Times the 3 values of the third step, out of 81** | | 48 | 6 | 27 |

The word "almost" still has to be corrected for. If the first step is worth 3 and the next two are worth 1, "Supplies" has $3 \times 4 = 12$ and "Booking" falls to $5 \times 2 = 10$. That is three yardsticks, one for each value of the last step. With 1, the pair is the same. With 2, "Beds" and "Booking" tie on 10. With 3, "Beds" and "Supplies" take both places.

| First two | Yardsticks, out of 81 |
|---|---|
| Booking and Supplies | 47 |
| Booking and Beds | 26 |
| Tie for the second place | 7 |
| Beds and Supplies | 1 |

"Booking" and "Supplies", the choice of the first pass, win in 47 of the 81 yardsticks, or 58%. In 26, the second place goes to "Beds". In 7, there is a tie. In a single yardstick, "Beds" and "Supplies" leave "Booking" out.

Two conclusions, one for each side. The presence of "Booking" is firm: it survives nearly any yardstick. The second place is weak: it depends on what the last step to excellence is worth to the hospital. The original map showed 6 against 5 and looked settled. The meeting should spend three minutes on "Booking" and thirty on the second place.

::: limite What the experiment does not say
The 81 yardsticks were chosen by this lesson, and counting them gives no probability. "58% of the yardsticks" does not mean "58% likely to be right". The test shows whether the answer depends on an assumption that nobody discussed.
:::

## One point in one score turns the result round
There is an even quicker test, done with a pencil: which **one-point** changes would replace the capability in second place? "Supplies" has 6 and "Beds" has 5.

| Score that changes | From | To | New heat | Who comes second |
|---|---|---|---|---|
| Importance of Supplies | 3 | 2 | Supplies 4 | Beds |
| Supplies today | 1 | 2 | Supplies 3 | Beds |
| Target for Supplies | 3 | 2 | Supplies 3 | Beds |
| Beds today | 4 | 3 | Beds 10 | Beds, tied with Booking at the top |

The importance and the target of Beds are already at 5 and cannot rise. So the table is complete: **every** one-point change against "Supplies" turns the result round. Four scores, given in one afternoon, hold up the decision, and any one of them brings it down.

Make this table only for the border between what goes in and what stays out. That is where the risk lies. For "Booking", with 10, the margin withstands almost everything.

## Add the price and the order changes again
The family in winter wanted more comfort for the same money. Heat forgot the second half of the sentence. Suppose that closing each distance has these costs, in units of £100,000, and that the budget is 9. The numbers are invented.

| Capability | Heat | Cost | Points per unit spent |
|---|---|---|---|
| Booking | 10 | 9 | 1.1 |
| Supplies | 6 | 3 | 2.0 |
| Beds | 5 | 4 | 1.25 |
| Archive | 1 | 1 | 1.0 |

Now fill the budget of 9 in three ways.

| Way of choosing | What goes in | Points | Cost |
|---|---|---|---|
| From hottest to coldest | Booking | 10 | 9 |
| By what yields most per unit spent | Supplies, Beds, Archive | 12 | 8 |
| The best of all the combinations that fit | Supplies, Beds, Archive | 12 | 8 |

The last row takes little work to check. "Booking" costs 9 and fits with nothing else. Without it, the other three fit together, and there is no way past 6 + 5 + 1 = 12.

In order of heat, "Booking" uses up the whole budget and delivers 10 points. Choosing by points per pound, three capabilities fit, with 12 points, and there is still 1 left over. The hottest capability in the hospital was left out of the best combination.

This is a classic problem, the **knapsack**: choosing items with a value and a weight to fit within a limit. Ranking by the ratio of value to weight tends to do well, and can go wrong when a large item narrowly fails to fit. With four or ten items, checking every combination is possible. With four, there are 16; with ten, 1,024, and then a spreadsheet helps.

::: exemplo When the ratio also goes wrong
Budget 10. Item X is worth 9 and costs 4. Item Y is worth 8 and costs 5. Item W is worth 19 and costs 10. The ratio puts X in front (2.25 per unit), then W (1.9), then Y (1.6). X goes in, W no longer fits, Y goes in: 17 points. The best was W alone, with 19. The defect appears when there is an item that is large and good, which is exactly the case of projects that change an organisation.
:::

The price of treating points as value is high and has to be stated: the sum assumes that 6 points in supplies and 6 points in anything else bring the same benefit. Use the result to find the question, "why spend it all on one?", and not to close the meeting.

## Closing half the distance is a choice too
The sums so far assume all or nothing: either the capability reaches its target, or it receives no money. In the life of the hospital, levels are climbed one at a time, and the first step tends to be cheaper.

Split "Booking" into two steps. From 2 to 3, cost 3. From 3 to 4, cost 6. Each is worth 5 points, and the second requires the first. The others stay as before.

| Combination | Cost | Points |
|---|---|---|
| The whole of Booking | 9 | 10 |
| Supplies, Beds and Archive | 8 | 12 |
| Supplies, first step of Booking and Archive | 7 | 12 |

The third row makes the same number of points for less, and the patient who waits on the phone today receives something this half-year. It appeared only because somebody asked "what if we did the first piece?".

There is one more reason to work in steps: the first one teaches. After it, the cost of the second stops being a guess. Whoever commits to the whole distance buys both uncertainties at once.

## Measure first or decide now?
The nurses say that "Beds" stands at 3 today, and the head says it is 4. Is it worth spending two weeks measuring? You can estimate it, with decision theory.

Call $p$ the chance that the nurses are right. If they are, Beds is worth 10 points; if not, 5. Supplies is worth 6 either way, and there is money for only one. Without measuring, Beds yields on average $10p + 5(1-p) = 5 + 5p$. With $p = 0.2$, that gives 6, the same as Supplies. Below that, choose Supplies; above it, Beds.

If you measure first, you choose Beds when it is worth 10 and Supplies when Beds is worth 5. The average rises to $10p + 6(1-p)$. The gain from measuring is the difference:

$$ V(p) = \begin{cases} 4p & \text{if } p \le 0.2 \\ 1 - p & \text{if } p \ge 0.2 \end{cases} $$

The largest value is 0.8 of a point, exactly at $p = 0.2$, where you were in doubt between the two. If you are already almost certain, measuring changes little. This runs against a habit: teams measure most carefully what they already know to be important, because that is where the interest lies. **Measuring pays most at the border.**

The model assumes perfect measurement and points that are worth the same. If the measurement costs little, such as looking at a record that already exists, always measure. At Santa Aurora, the record of waiting hours was ready, and nobody had opened it.

## A game between two heads of department
A last simulation, on paper this time. Two heads of department share a budget in proportion to the distance each declares. The first declares $g$ and the second, $k$. The first receives the share:

$$ s(g) = \frac{g}{g + k}, \qquad \frac{ds}{dg} = \frac{k}{(g + k)^2} > 0 $$

The derivative is positive for any $k$ greater than zero. Declaring more always pays more, whatever the other one answers.

::: teorema Those paid by distance declare the maximum distance
If the budget is shared in proportion to the declared distance, if nobody checks and if exaggerating costs nothing, declaring the maximum is each head's best answer, whatever the other declares.
:::

::: demonstracao
Fix $k > 0$. Since $s$ grows with $g$, the largest value of $s$ in the permitted interval is at the largest permitted $g$. That holds for every $k$, so the answer does not depend on what the other does. The same argument holds for the second head.
:::

Suppose the true distances are 1 and 3, on a scale that goes up to 4. With honesty, the split would be 25% and 75%. At equilibrium, both declare 4 and each takes half. The budget has lost its aim, and the map has turned entirely red.

The model is stripped down on purpose. Real people have shame, colleagues and memory. It shows where the pressure is. If your heat map turned red from end to end in the second year, do not go looking for a general crisis. Look at the rule for sharing out the money.

# linhas
## What a scale from 1 to 5 allows you to do
The scores look like numbers and work as **labels in order**. Level 4 comes after 3. Nothing guarantees that the difference between 3 and 4 equals the difference between 1 and 2. Measurement theory, since Stanley Smith Stevens, calls this an **ordinal** scale: only the order has meaning. Adding, subtracting and multiplying demand more than it offers. Michael Krisper takes up the argument while listing 24 problems with risk matrices, which perform the same multiplication [@krisper2021, p. 1 and 5].

Heat subtracts and then multiplies labels. The honest question is: what is left of that sum if only the order can be trusted? A good deal is left, and you can prove what.

Call a **yardstick** any function $v$ that gives values to the levels while respecting their order: if $x < y$, then $v(x) < v(y)$. Heat becomes $h_c = w_c\,(v(m_c) - v(a_c))$.

::: definicao One capability dominates another
Capability A **dominates** B when the importance of A is greater than or equal to that of B, A stands today at the same level or below, and the target of A is equal or higher. In symbols: $w_A \ge w_B$, $a_A \le a_B$ and $m_A \ge m_B$.
:::

::: teorema Dominance withstands any yardstick
If A dominates B and $m_B \ge a_B$, then $h_A \ge h_B$ for every yardstick $v$ and any positive weights that respect $w_A \ge w_B$.
:::

::: demonstracao
Since $m_A \ge m_B$ and $v$ respects the order, $v(m_A) \ge v(m_B)$. Since $a_A \le a_B$, $v(a_A) \le v(a_B)$. Subtracting, $v(m_A) - v(a_A) \ge v(m_B) - v(a_B) \ge 0$. Multiplying the larger side by the larger weight and the smaller by the smaller weight keeps the inequality, because none of them is negative. Hence $h_A \ge h_B$.
:::

::: teorema Without dominance, the yardstick decides
If the stretches to be covered differ, with $a_A < m_A$ and $a_B < m_B$, and B's stretch contains at least one step that A's does not, there is a yardstick in which $h_B > h_A$.
:::

::: demonstracao
Give value $t$ to the step that only B covers and value 1 to each of the others. A's distance stays fixed, at most 4. B's is at least $t$. Choose $t$ greater than $4\,w_A / w_B$. Then $h_B \ge w_B\, t > 4\,w_A \ge h_A$.
:::

Apply this to Santa Aurora. The table compares the ten pairs and treats as a separate case whatever is already on target: zero distance is zero on any yardstick.

| Pair | Result | Why |
|---|---|---|
| Booking and Beds | Depends on the yardstick | One covers 2 to 4, and the other, 4 to 5 |
| Booking and Supplies | Depends on the yardstick | Only Supplies covers the step from 1 to 2 |
| Booking and Archive | Depends on the yardstick | Only Archive covers the step from 1 to 2 |
| Beds and Supplies | Depends on the yardstick | No step in common |
| Beds and Archive | Depends on the yardstick | No step in common |
| Supplies above Archive | Firm | Weighs more and covers everything Archive covers |
| Booking above Results | Firm | Results is already on target |
| Beds above Results | Firm | Results is already on target |
| Supplies above Results | Firm | Results is already on target |
| Archive above Results | Firm | Results is already on target |

Five pairs are firm. Four of them only say that "Results", already on target, comes last. The fifth is "Supplies above Archive". **All the rest of the order depends on the yardstick.** That includes the contest that filled the first pass.

The news seems bad and is useful. The map delivered with certainty what does **not** need investment, and one pair. For the others, the team has to decide what each step is worth. That is a conversation about patients, and not about arithmetic.

```svg alt="Booking, Beds and Supplies at the top, joined by dashed lines with question marks; a firm arrow goes from Supplies to Archive, and firm arrows run down from all of them to Results" legenda="A green arrow means: above under any yardstick. A dashed yellow line means: the order depends on what each step is worth. The three that compete for the money are joined only by dashed lines. Archive against Booking or Beds also depends on the yardstick."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M122 62H146M254 62H278" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><path d="M66 40C100 8 300 8 334 40" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><text x="134" y="84" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="266" y="84" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">?</text><g stroke="#34d399" stroke-width="3" fill="none"><path d="M334 84V122M66 84V196M200 84V196M334 168V196"/></g><g fill="#34d399"><path d="M328 121h12l-6 11zM60 195h12l-6 11zM194 195h12l-6 11zM328 195h12l-6 11z"/></g><rect x="10" y="40" width="112" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="66.0" y="68" font-size="16" text-anchor="middle" fill="#e6edf3">Booking</text><rect x="146" y="40" width="108" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="68" font-size="16" text-anchor="middle" fill="#e6edf3">Beds</text><rect x="278" y="40" width="112" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="334.0" y="68" font-size="16" text-anchor="middle" fill="#e6edf3">Supplies</text><rect x="278" y="132" width="112" height="44" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="334.0" y="160" font-size="16" text-anchor="middle" fill="#e6edf3">Archive</text><rect x="10" y="206" width="380" height="44" rx="9" fill="#232b35" stroke="#94a3b8" stroke-width="2.5"/><text x="200.0" y="234" font-size="16" text-anchor="middle" fill="#e6edf3">Results, already on target</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M334 84V122"/></circle><text x="16" y="284" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">arrow: firm</text><text x="384" y="284" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">dashed: depends</text></svg>
```

## Three ways of giving value to the steps
When the decision deserves more than the order, there are paths. From the cheapest to the most demanding:

1. **Compare steps, instead of giving scores.** Ask: "what would change the lives of people who come here more: Booking from 2 to 4, or Beds from 4 to 5?". People answer better about concrete changes than about importance in the abstract. The weight then belongs to the **stretch**, and not to the name of the capability. This is the idea behind decision methods that ask for explicit trade-offs.
2. **Use a natural measure.** If there is a real quantity, use it: days until the appointment, hours until the bed, items out of stock. Then differences have meaning, because 10 days are twice 5.
3. **Estimate value and uncertainty.** Write one interval for the benefit and another for the cost, and simulate. It takes more work and pays off only for large decisions.

Path 1 corrects a deep defect in the formula. Saying that "Free up beds" has importance 5 does not answer "5 for what?". If the target is to go from 4 to 5, the gain may be small, even though beds are vital. The importance of a capability and the importance of **improving it a little more** are different things. Water is vital, and the tenth glass of the day is not.

## Where to cut the colours, and how many reds fit
The band "9 or more is red" came from nowhere. There are three ways of cutting, and each answers a different question.

- **By fixed value.** Red is above a certain number. It lets you compare years, provided the yardstick and the people do not change. It may produce no reds at all or nothing but reds.
- **By position.** The first three are red. There will always be three, even in an excellent hospital. It serves to share out a budget, and not to say whether the situation is good.
- **By consequence.** Red is the level at which something bad and concrete happens: the appointment takes longer than the rules allow, the essential item is missing. It is the most laborious cut and the only one with meaning outside the meeting.

Any cut creates borderline cases. Feng and colleagues found three of them in the ports data and warn that a small change in the score would lead to a very different strategy [@feng2014, p. 24]. Mark those cases with a sign of their own, instead of letting a decimal place choose the colour.

The common mistake is to cut by position and read it as a fixed value. The sentence "we have three critical capabilities" may mean that somebody decided to paint three, and nothing more. Write the type of cut in the legend.

## Scores that two people would give alike
Before discussing yardsticks, the score has to exist. A score without a description measures the mood of whoever gave it. The known remedy is to anchor each level in something observable.

| Level | "Book appointments": what you see |
|---|---|
| 1 | Only in person, at a fixed time; nobody knows how many people give up |
| 2 | Phone in office hours; more than half of the calls end up on hold |
| 3 | Phone and one other channel; confirmation done by hand; missed appointments are counted |
| 4 | Two channels with the same diary; automatic confirmation; people without a mobile are served |
| 5 | Returned slots are offered the same day; the wait for each speciality is published |

The example is invented. Three things make it useful. Each level can be checked with a visit. Level 4 remembers people without a mobile, so that "mature" does not become a synonym for "digital". And the table can be challenged line by line, without questioning anybody's competence.

Descriptions reduce disagreement and do not remove it. Khaled El Emam studied the agreement between professional assessors who saw the same evidence about software processes, with a detailed model in hand. The index of agreement, with chance already discounted, had a median of 0.62 across 70 assessments. A quarter of them fell below 0.45 [@elemam1998, p. 9-12]. A one-afternoon workshop, with scores given off the top of the head, will hardly do better. The sum behind the index is in [aula:capacidade].

On maturity models in general, Lasrado, Vatrapu and Andersen read more than 150 papers and concluded that those with a sound theoretical basis, a rigorous method and empirical validation are rare. Most copy the structure of a few famous models [@lasrado2015]. The five levels are a custom. If three describe your case better, use three.

## A score needs evidence
Describing the levels is not enough: someone has to ask what holds the score up. The author's own practice uses four questions, answered by showing something. At Santa Aurora, for "Free up beds":

| Question | What came up |
|---|---|
| Is there a document? | Yes, the discharge steps; the night shift follows others, which are not written down |
| Is there a service target? | Yes, for the day only |
| Is there monitoring? | The record of hours exists, and nobody opened it |
| Has recovery been tested? | No test was found of how to free beds with the system down |

Lúcia had given it a 4. With these answers, the score that can be defended is 3, and the row in the map now says why: "document and measurement exist; night target and outage test missing". It is the change the first pass foresaw: the heat goes to 10, and the choice comes back to the table.

Do teams tend to raise their own score? That is what the author sees at work, and research asks for a more careful sentence. In 2026, a survey of 110 English local councils compared the data maturity score each gave itself with another, worked out from answers to concrete questions. Within the same theme, those doing worse generally gave themselves a lower score. Between themes, the order was inverted: the one they judged strongest was the weakest in the sum [@lga2026, p. 48, 50-52]. A capability map compares precisely different subjects. The study does not show that every team inflates its score, and the second measure also depended on the council's own answers [@lga2026, p. 47]. The lesson [aula:maturdados] examines this case.

Not everything that is missing is a gap. In the same conversation, someone from technology points to another absence: "we have no model to predict discharges, and other hospitals already do". The author's practice separates the two cases with one question: **without this, what happens, to whom, how often?** Without a night target, people who arrive in the small hours wait longer for a bed, and nobody is alerted. Without the prediction model, nobody in the room could complete the sentence. The first absence counts towards the score. The second goes on a list of ideas, with no colour, and comes back when someone completes the sentence. Measuring what is missing by what the neighbour bought fills the map with red and says nothing about this hospital.

The evidence comes out in individual conversations, 30 to 45 minutes long, with those who do the work. One question opens well: "what does your team do that, if it stopped, would break something important?". Settle the list and the level of detail beforehand, because changing them midway invalidates the scores already given. And tie each score to something outside the map. The 3 given to "Free up beds" becomes four lines:

| Where | What is now in writing |
|---|---|
| Roadmap | A target in hours for the night, next quarter |
| Risks | System down and discharge with no procedure; the head of inpatients answers for it |
| Decision record | The wait accepted at night, and who signed ([aula:adr]) |
| Budget | The hours to test the outage |

A map that appears only in the presentation is already dead.

## A scoring session that leaves a trail
The agreement studies gathered by El Emam followed a protocol: groups with the minimum competence, the same evidence for everyone, scores given separately, no conversation about judgements beforehand and only then the search for consensus [@elemam1998, p. 10]. It was made for research and adapts well to a workshop.

1. **Two days before.** Send the description of the levels and the evidence for each capability: a record, a measurement, three accounts. Anyone without evidence writes "I don't know", which is a valid answer.
2. **In silence.** Each person gives their scores alone and says which evidence they used. This prevents the first to speak, or the most senior, from anchoring the others.
3. **All at once.** Show the scores side by side, with the names of the areas. Discuss only the capabilities with a gap of 2 points or more and those at the border of the budget.
4. **Second round.** Anyone who wishes changes their score and writes down why. Keep the first and the second. A change with no new reason is often tiredness or hierarchy.
5. **Closing.** Record the score, the difference that remained and who disagrees. Forced consensus erases the information you came for.

One important part depends on power. The lowest paid in the room seldom contradict whoever signs their appraisal. If that is the case, collect the scores without names and with the area, and let the executives speak last. The adaptation in five stages is this lesson's and has not been tested in a study.

## Disagreement is data, and the average throws it away
The challenge of the first pass showed three scores for "Free up beds": 2, 4 and 5. The median gave 4. It is worth looking at what each summary does to the sum.

| Summary of today's score | Value | Heat, with importance 5 and target 5 |
|---|---|---|
| Lowest score | 2 | 15 |
| Mean | 3.7 | 6.7 |
| Median | 4 | 5 |
| Highest score | 5 | 0 |

Heat goes from 0 to 15 without a single score changing. The choice of summary, often made by whoever builds the spreadsheet, weighs more than the opinion of any participant.

The median has a technical advantage: it uses only the order, and is therefore legitimate on an ordinal scale. The mean assumes equal distances. Even so, the most valuable information is not the summary. It is the "2". One person sees a hospital in which beds do not turn up. It may be the night shift, the ward at the back or the weekend. Before summarising, ask: **in what situation is the lowest score true?**

A record that works fits on one line: "Beds: 2, 4, 5. The 2 is Sunday night. Measure the hours until a bed by shift before deciding".

## Three sensible people can form a group with no preference
A tempting way out is to give up scores and vote: which capability comes before which? There is a trap here too, which bears the name of Condorcet. Suppose three heads of department with these orders:

| | 1st | 2nd | 3rd |
|---|---|---|---|
| Ivo | Booking | Supplies | Beds |
| Nair | Supplies | Beds | Booking |
| Célia | Beds | Booking | Supplies |

Count the pairs. Booking beats Supplies by 2 to 1 (Ivo and Célia). Supplies beats Beds by 2 to 1 (Ivo and Nair). Beds beats Booking by 2 to 1 (Nair and Célia). The group prefers Booking to Supplies, Supplies to Beds and Beds to Booking. It is a **cycle**: each person has a clear order, and the group has none.

If the meeting votes on one pair at a time, the order of the votes decides. Start with Booking against Supplies, and Beds wins in the end. Start with Supplies against Beds, and Booking wins. Whoever prepares the agenda chooses the result, perhaps without knowing it.

The practical conclusion is to be wary of "the group decided" when nobody saw the individual orders. Show the three lists. If there is a cycle, the disagreement is about what matters, and not about the scores, and whoever answers for the budget has to decide and sign.

## From heat to the order of execution
The hottest may not be the first to be done. If improving A requires B to be ready, the order of execution respects that arrow, whatever B's heat may be.

Suppose that "Book through the app" requires "Identify patients" without duplicates. Identify has a heat of 2 and nobody would paint it red. Without it, the app books two appointments for the same person under two records. The proper heat of Identify includes what it unlocks.

A practical rule, proposed by this lesson: next to each hot capability, write the ones it needs and at what level. Add to the heat of the foundation that of the ones held up without it, and count each only once. The number is still a label, and the arrow is what matters. Building the plan, with packages and dates, is the subject of [aula:fasee] and [aula:fasef].

# quebre
## Colour compresses, and mathematics has already measured how much
The first pass showed 10 and 20 points in the same colour. Louis Anthony Cox called the effect **range compression** and studied it in risk matrices, which cross frequency with severity as the map crosses importance with distance. Among the results: a typical matrix compares correctly and unambiguously only a small fraction of randomly chosen pairs of risks, for example less than 10%. It can give a higher rating to a smaller risk. And, when frequency and severity move in opposite directions, it can decide worse than drawing lots [@cox2008].

Cox also notes that there is little rigorous research on whether matrices improve decisions. Krisper takes the argument to its end and recommends abandoning them in favour of estimates with intervals [@krisper2021, p. 1].

::: limite How far this carries over to the capability map
The theorems are about risk, where there is a real quantity behind the score, the expected loss. In a capability map, that quantity has hardly ever been defined. The criticism about compression carries over whole, because it depends only on the bands. The criticism about the wrong order is even stronger here, because there is no true value to compare with. The bridge between the two cases is this lesson's.
:::

## Colour nudges the decision, a little, and in people who understand numbers
Does colour really change people's choices? A team in Cambridge tested it. Proto and colleagues recruited 5,791 people in the United Kingdom, and 2,249 remained in the analysis after the exclusions. They chose between risk reductions and said how much they would pay for them. For some, the reduction crossed a colour boundary. For others, the same reduction stayed within the same colour, or appeared with no colour at all [@proto2023, p. 5-9].

In the format where the colours cut the cells into bands, crossing the boundary raised the value given to the reduction. The effect appeared, or was stronger, in people who are **better** with numbers. In the other format, with each cell painted whole, the hypothesis was not confirmed consistently. The effects found were very small [@proto2023, p. 12-13].

The study is careful about its own limits: about three in every five people recruited left the analysis, and the proportion of colours changed between the groups. The authors speak of preliminary evidence and suggest avoiding colour when the aim is to inform without tilting [@proto2023, p. 1 and 13].

For the map, take two modest lessons. The first: knowing mathematics does not protect you. The second: someone can learn to play with the boundary. If 9 is the cut for red, an improvement from 9 to 8 "gets out of the red" and wins applause, and one from 20 to 10 changes the colour of nothing. The second was ten times larger.

```svg alt="A line of points cut at 9. A long arrow goes from 20 to 10 inside the red; a short arrow goes from 9 to 8 and passes into the yellow" legenda="The green arrow is an improvement of 10 points and stays in the same colour. The blue one is 1 point and changes colour. Whoever looks at the colour rewards the blue one."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="20.0" y="60" width="148.5" height="130" fill="#332c12"/><rect x="168.5" y="60" width="206.25" height="130" fill="#3a1a1d"/><path d="M168.5 46V200" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 4"/><text x="94.25" y="50" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">yellow</text><text x="275.75" y="50" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">red</text><path d="M350.0 104H196.0" stroke="#34d399" stroke-width="6"/><path d="M185.0 104l13 -9v18z" fill="#34d399"/><text x="267.5" y="88" font-size="15" text-anchor="middle" fill="#e6edf3">from 20 to 10</text><text x="267.5" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">the colour stays</text><path d="M176.75 160H161.0" stroke="#6aaeff" stroke-width="6"/><path d="M149.0 160l13 -9v18z" fill="#6aaeff"/><text x="142.10000000000002" y="165" font-size="15" text-anchor="end" fill="#e6edf3">9 to 8</text><text x="183.35" y="165" font-size="15" text-anchor="start" fill="#a9b7c6">leaves the red</text><text x="20.0" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="168.5" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="350.0" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M350.0 104H196.0"/></circle><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">The smaller step changes the colour.</text></svg>
```

## The average chose one ship, and the simulation chose another
Felipe Salgado, at the Brazilian War College in Rio de Janeiro, compared four research ships for Antarctica. He used capability-based planning and two well-known methods for decisions with several criteria, with 12 specialists. First he worked out the sums with the average of the opinions. Then he drew 10,000 combinations within what people had said [@salgado2021, p. 69-73].

| Ship | With the averages | With the most consistent simulation |
|---|---|---|
| 1 | 0.591 (2nd) | **0.563 (1st)** |
| 2 | 0.237 (4th) | 0.432 (4th) |
| 3 | 0.483 (3rd) | 0.462 (3rd) |
| 4 | **0.740 (1st)** | 0.554 (2nd) |

First place changed hands. And the margin of 0.15 between the top two became 0.01. With the averages, ship 4 looked like a comfortable choice. With the spread of opinions in the sum, the two are tied for any practical purpose.

The author recommends ship 1, because the three versions of the simulation agree. Another reading is also possible: the method's answer is "1 or 4, and what separates them is not in the scores". It is a case study, with chosen specialists, and two of them did not complete the cost criteria [@salgado2021, p. 60]. It does not prove that simulating is always better. It proves that a handsome decimal place can hide a tie.

## Capabilities do not add up like loose boxes
Heat treats each capability as if it could be improved on its own. Edgar Ennen and Ansgar Richter reviewed 73 studies on **complementarity**, when two changes together are worth more than the sum of the two apart. The picture is mixed. Studies that examine isolated pairs find little. Studies that examine the whole system find a good deal more [@ennen2009, p. 23-26].

One of the papers reviewed carries the most important warning for anyone investing in two out of five: adding some practices to an existing set can make performance **worse**, and the full gain comes only with the complete set [@ennen2009, p. 26].

In Brazil, Josilene Monteiro built two models for choosing technology projects while taking account of the synergy between them. In the numerical applications, considering synergy changed the recommendation [@monteiro2016, p. vii]. These are numerical examples, and not a study that followed companies.

Go back to the hospital. "Book appointments" rises to 4, and "Free up beds" stays at 4 with the same structure. More patients arrive, the queue stretches into the corridor, and the level of Beds falls to 3. The investment in one capability changed the score of the other. Yesterday's map did not foresee it, because the sum has no arrows at all.

**A question for each choice:** "if this one improves, which other will receive more work?".

## The method has an owner too
The bank's case brings a detail worth more than the tables. The first analysis was chosen by a marketing director who trusted stated importance. A year later another arrived, who preferred the derived kind and challenged the validity of the previous study. The authors admit that disagreeing with a predecessor may also be a way of marking territory [@greenland2016, p. 8 and 17].

The heat map has the same doors through which power can enter. Whoever chooses the list chooses what can be funded. Whoever chooses the bands chooses how many reds there will be. Whoever calls the workshop chooses the scores. None of this requires bad faith.

| Choice | Who often makes it | What to publish with it |
|---|---|---|
| The list and its degree of detail | Architecture | What was left out and why |
| Who gives the scores | Whoever calls the meeting | Names of the areas present and absent |
| The yardstick and the cut of the colours | Whoever builds the spreadsheet | The order without colours and the test with another yardstick |
| The budget and the number of winners | Executives | What would have got in with 20% more |

The last row has a good example. Luís Augusto Ribeiro, in a master's dissertation at the University of Brasília, helped Brazil's Federal Prosecution Service to choose among 12 technology requests. He varied the budget from R\$ 650,000 to R\$ 900,000 and saw that six requests **always** got in, among them security and data protection [@ribeiro2023, p. vi]. That is the information a board wants: the core that holds and the edge that depends on the money. The result holds for that institution and those criteria.

## At 7.40 pm, a request to change a colour
Start with the research, because it goes against what many people expect. Carolyn Norman, Anna Rose and Jacob Rose gave a fraud risk case to 172 experienced internal auditors. A common recipe for good governance is to have internal audit speak straight to the board's committee, over the heads of management. In the experiment, those who would report a high risk **to the committee** felt more personal threat than those who would report it to management. And they lowered the risk score [@norman2010].

I read the abstract. These are laboratory cases, about fraud, and not hospital capabilities. What stays is a direction: a score can shrink on its way up, and the person who shrinks it may be the one who gave it, before anybody asks.

At Santa Aurora, somebody asked.

### The night before the board
Teodora is closing the map that goes to the board the next morning. The phone rings. It is Raul, the finance director.

"Book appointments is red. Tomorrow they vote on the loan for the new wing. If they see red, they'll discuss telephones for two hours. Make it amber."

"It has 10 points. The cut-off is 9."

"And where did the 9 come from?"

Teodora knows the answer. The 9 came out of her own head, one afternoon in March. The lesson showed it: the band is a choice, and Raul has found the weak spot in the drawing.

### Both are right about something
Raul is not hiding a fire. The board has already put off the new wing once, because of a badly read chart, and 30 beds are waiting for it. He answers for the loan and knows the rate expires in ten days. Iara, who looks after the call centre, gave the score of 2 with three months of missed calls in her hand. If the colour changes overnight, she finds out in the meeting that telling the truth made no difference. The board, which signs the debt, does not know the colour is under discussion.

Teodora sees three routes.

**Change that one colour.** It solves Raul's night. From then on, every colour on the map means "nobody rang to complain".

**Move the cut-off for all of them, from 9 to 11.** It looks honest, because the rule is general. Do the sum: the hospital's scores are 10, 6, 5, 1 and 0. With the cut-off at 11 there is no red left, and no patient has been seen any sooner. A general rule chosen to save one case is the first route in better clothes.

**Take the colour off all of them, on the board's page only.** The number, the order and one sentence per capability remain. For "Book appointments": "more than half of the calls end up on hold; without a change, the new wing opens with the same queue". The last part matters to those voting on the loan.

She chooses the third and adds a condition: the page carries the sentence "the colour bands are under review, and the coloured map is in the annex". The person who approves the swap is the director, who signs the map, and not Teodora or Raul. The message to the director goes out at 8.15 pm, copied to him and to Iara.

**The price.** The meeting gets longer, and the vote may not happen. Raul feels exposed by the copy, and on the next eve he may not ring: he may ask somebody who can edit the file. And Teodora will have to admit to the board, if they ask, that the 9 was a guess.

::: exercicio The request on the eve
A director you like writes, the night before the presentation: "Take out the line about the delay, I'll explain it in person". Answer in up to five sentences. Then say which part of her request can be met.
:::

::: solucao
One example: "I understand that the line could take over the whole meeting. If it goes and someone asks later, the page will look as if it hid something, and the name on it is yours. I can cut it to one sentence, with the reason for the delay and the new date, and place it after the decision you want. Would you like to write the sentence with me now? If the line goes all the same, I need the record to say it was your decision and when the board will be told." The order, the length, the tone and who speaks can all be met. The fact stays.

**Marking, from 0 to 5.** It recognises her worry (1). It states the consequence for her, and not only for the rule (1). It offers a form that meets part of the request (1). It keeps the fact on the page (1). It makes clear who decides and what goes on record (1).
:::

**One step up.** A principal agrees, in calm times, who may change a score, a band and a colour after closing, and sends the map to those in charge two days ahead, so that the shock comes with time to spare. Those who lead can ask why Raul's night happened at all. At the previous meeting, the chair of the board had cut into the first red with "how did you let it get to this?". Everybody in the room took note. Since then the maps have arrived greener, and nobody gave the order. The sentence that changes the next map is spoken in front of a red: "what do you need from us?".

## The improvement that would have happened anyway
A year later, the hospital measures again. The capabilities that received money have risen. Success? It may be, and it may be chance, for a reason that deceives even people who know statistics: **regression to the mean**.

Imagine capabilities that are all the same, with a true level of 3. The score has error: with equal chances, it comes out as 2, 3 or 4. You invest in those that came out as 2, and the investment does nothing. At the next measurement, the scores of those capabilities again come out as 2, 3 or 4, with a mean of 3. The report shows an average rise of 1 point, with a true effect of **zero**.

The heat map creates this situation on purpose, because it chooses precisely the lowest scores. The noisier the score, the larger the false improvement. The reverse happens too: those that were high tend to fall, and somebody will conclude that they "relaxed".

How to defend yourself:

1. Measure twice **before** investing, with different people, and use both measurements to choose.
2. Follow also those that narrowly missed out. If they rise almost as much as the chosen ones, the investment does not explain the rise.
3. Prefer an observed indicator, such as hours until a bed, which errs less than opinion.

Item 2 costs almost nothing and is rare. The comparison between the last one in and the first one out is the fairest a hospital can manage without running an experiment.

## Those who have been cold for ten years
"Keep the archive" has importance 1 and will never receive anything. That is right for one half-year. Repeat the decision for ten years and the archive goes mouldy, disappears, and one day a court case or a person looking for their mother's history discovers that there is no paper left. Heat looks at a snapshot. Some losses build up slowly and then are final.

The second blind spot is about those who are not in the room. The scores come from the people in charge. The patient who gave up on the third phone call does not vote on the importance of "Booking". People who live far away, who do not read well, who can call only after work vanish from the average before the average is taken. A distance worked out for "the patient" may be zero for some and enormous for others.

Three protections, which are this lesson's proposal:

- **A floor.** For each cold capability, write down the level below which it must not fall and who raises the alarm if it does.
- **Duties outside the contest.** Risk to life and legal obligations go in before the sum, as the first pass already said. Add the rights of the people served.
- **Distance by group.** Work out today's score for those who are worst served, and not only the overall one. If the two differ a great deal, show both.

## Where the money went, in one sum
Only three organisations in the study cited checked the spending afterwards. The sum is short. Turn heat into a percentage, do the same with the spending and add up, for each capability, the **smaller** of the two. The result says how much of the money followed the map. The numbers are invented.

| Capability | Share of heat | Share of spending | The smaller |
|---|---|---|---|
| Book appointments | 45% | 20% | 20% |
| Buy supplies | 27% | 10% | 10% |
| Free up beds | 23% | 30% | 23% |
| Keep the archive | 5% | 5% | 5% |
| Deliver results | 0% | 35% | 0% |
| **Total** | 100% | 100% | **58%** |

A third of the money went to "Deliver results", which was already on target. It may be waste. It may be the maintenance of a machine without which the score would fall to 2, and then the spending is right and it is the map that has no place for it. The sum opens the conversation and does not pass sentence.

Do not turn the 58% into a target. In the year when somebody is held to 90%, the spending will be classified so as to give 90%. The art of choosing signals that withstand this is the subject of [aula:medirea].

## What research does not show
In this search we did not find a study that compares organisations that invest by heat map with others that invest in another way and measures the result years later. There are reports of use [@kotusev2024] and cases. Cisco, for example, used heat maps when buying companies, to focus the investigation on the areas in which a difference would threaten the value of the purchase [@toppenberg2015, p. 13 and 32]. One of the authors worked at the company, and there is no comparison.

The Cisco case suggests where the map pays off best: **deciding where to look carefully**. That is less than deciding where to invest, and is closer to what it can support.

# agora
## Exercises, from the sum to the decision

::: exercicio 1. Redo the sum
A school assesses four capabilities, with importance, today and target: Teach reading (5, 3, 5); Provide meals (5, 4, 4); Notify families (3, 2, 4); Look after the garden (2, 1, 3). Work out the heat and the order. What would you say about Meals?
:::

::: solucao
Reading: $5 \times 2 = 10$. Meals: $5 \times 0 = 0$. Notify: $3 \times 2 = 6$. Garden: $2 \times 2 = 4$. The order is Reading, Notify, Garden, Meals.

Meals has zero because it is on target, and not because it matters little. Mark it as "protect": no saving made for the others may bring it down. A map with heat alone would paint school meals and something useless in the same colour.
:::

::: exercicio 2. What is firm?
Use the definition of dominance on the six pairs from exercise 2. Which comparisons withstand any yardstick?
:::

::: solucao
Meals is on target, with zero heat on any yardstick. The other three have a positive distance, so they stand above it: three firm pairs.

Reading and Notify: importance 5 and 3, but Reading starts from 3 and Notify from 2. Notify's stretch has the step from 2 to 3, which Reading's does not. It depends on the yardstick. Reading and Garden: Garden covers the steps from 1 to 3, Reading those from 3 to 5. It depends. Notify and Garden: Notify has the step from 3 to 4 and Garden the one from 1 to 2. It depends.

That makes three firm pairs out of six, and all three say the same thing: Meals is not competing. Among those that are, no order has been demonstrated.
:::

::: exercicio 3. Price
The costs of closing the distances are: Reading 7, Notify 2, Garden 3. The budget is 7. Compare the choice by heat with the best combination. What argument, outside the sum, would change your recommendation?
:::

::: solucao
By heat, Reading uses up 7 and delivers 10. Notify with Garden cost 5 and deliver 10. The sum is a tie in points, and the second group still leaves 2 over.

Most people would choose Reading even so, and rightly. Reading changes a child's whole life, and the points do not know that. What the tie shows is a defect in the yardstick: it treats a point of garden as equal to a point of reading. A good answer: "Reading, because the benefit lasts and does not come back if we miss the right age. The 2 left over by the other group would pay for the notices next year". A weak answer: "it is a tie, so it makes no difference".
:::

::: exercicio 4. The shape of the list
A map has Finance with 7 boxes, Customer service with 2 and Maintenance with 1. The executives are going to ask each manager to share out 100 budget points between the 10 boxes. What do you predict, and what do you propose?
:::

::: solucao
I predict too many points for Finance, partly because of the number of boxes. In a naive even split, it would take 70 of the 100. I propose dividing in two stages: first between the three areas, then within each one. Repeat with the 10 loose boxes for half of the group and compare. If the two ways give similar results, the preference belongs to the people. If they differ a great deal, it belongs to the drawing. Warn them that the evidence comes from laboratory tasks and that, with real money and experienced people, the effect may be smaller. That is why it is worth measuring.
:::

::: exercicio 5. One year later
In year 1, the map had 4 reds out of 20. In year 2, it has 13. Nothing serious has happened. The heads of department learnt, in year 1, that the money followed the red. Explain, and propose a change in the rule without accusing anyone.
:::

::: solucao
The game in the simulation describes the pressure: if the declared distance earns budget and nobody checks, declaring more is the best answer. There may be another explanation: the heads learnt to assess better and saw problems that used to be hidden. Both may be true.

Possible changes: ask for the evidence linked to the description of the level; let those who **use** the result give a score too; review at the end of the year whether the investment moved the level and publish what was learnt; set aside part of the budget under another criterion, to reduce the prize for red. Avoid punishing those who declared a large distance: in year 3 you would have an all-green map and no information.
:::

## A qualifying case: the map that arrives ready-made
::: exercicio 6. Santa Aurora, second half-year
You have joined the hospital as its architect. The consultancy left this map, with the sentence "invest in the three reds". The data are fictional.

| Capability | Importance | Today | Target | Heat | Colour | Cost |
|---|---|---|---|---|---|---|
| Control infection | 5 | 3 | 5 | 10 | red | 4 |
| Book appointments | 5 | 2 | 4 | 10 | red | 9 |
| Identify patients | 3 | 1 | 4 | 9 | red | 3 |
| Buy supplies | 3 | 1 | 3 | 6 | yellow | 3 |
| Free up beds | 5 | 4 | 5 | 5 | yellow | 4 |

The budget is 10. You have found out the following:

- The scores came from a two-hour meeting, with heads from the day shift.
- The night nurses say that beds "are not a 4, not even in a dream". The records show a wait of 5 hours by day and 14 at night.
- The new booking service needs identification without duplicates at level 3.
- The infection committee has a legal obligation due within the half-year. It estimates a cost of 2 to meet the minimum, which takes the level to 4.
- The director promised the press "digital booking by December".

Recommend what to do, on one page. Say what is firm, what depends on assumptions, what is left out and what would change your mind.
:::

::: solucao A defensible answer, with comments
**Before the sum.** The three reds cost 16, and the budget is 10. The consultancy's recommendation does not fit. The legal obligation on infection leaves the contest: 2 set aside, 8 remaining.

**Correct a piece of data.** Beds has two realities. By day, perhaps 4. At night, a 14-hour wait does not match a 4. If the night score is 2, the heat becomes $5 \times 3 = 15$, the highest in the table. The cost of 4 was estimated for climbing one level and will have to be redone. This is the most important information on the page, and it was not on the map.

**Follow the arrow.** Booking costs 9 and no longer fits in the remaining 8. Even if it did, it would fail without Identify at level 3. Identify costs 3 and unlocks it. It comes first.

**Recommendation.** Infection at the legal minimum (2), Identify (3) and a first stage of Beds at night, capped at 4 and with hours measured by shift. Total 9, with 1 in reserve. Booking goes into the next half-year, with identification already in place. Supplies waits, with a stated floor: no essential item out of stock for more than a day.

**Price.** The promise to the press will not be kept in December. Tell the director now, with an honest alternative: announce single identification as the first stage of booking.

**What is firm:** the legal obligation; Booking after Identify; the three reds do not fit. **What depends:** the night score, the cost of Beds and the order between Beds and Supplies.

**What would change my mind:** if the measurement shows that the night wait comes from a shortage of cleaning staff, and not from a system, the investment changes in kind and perhaps in cost.

**Another answer stands up:** meet infection in full (4), Identify (3) and Supplies (3), total 10. It protects more against infection and shortages, and leaves the night as it is for a half-year. Anyone who chooses this one has to write that last sentence in plain words and sign it.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Budget | Repeats "the three reds" | Notices that they do not fit | Separates the obligation and redoes the sum |
| Scores | Accepts the table | Challenges Beds | Shows the absent shift and asks for a measurement |
| Dependency | Ignores it | Puts Identify first | Explains what would fail without it |
| Candour | Hides what was left out | Lists what is left out | Tells the director what will not be delivered and offers a way out |

## A feasible research project
**Question.** Does the shape of the capability list change how public-sector managers share out a budget?

**Method.** A questionnaire experiment with random assignment. Everyone receives the same case and the same budget. Half see area A in one box and area B in four; the other half see the reverse. Register the hypothesis and the analysis before collecting.

**Data.** Percentage given to each area. Work out the sample size from an effect smaller than the published one, because published effects tend to be inflated.

**Analysis.** Difference between the groups, with a confidence interval. Secondary analysis: years of experience with budgets.

**Threats to validity.** An imaginary budget; those who answer may be those who like research; the case may favour one area. Repeat with a second case.

**Why it is worth doing.** If the effect is small among professionals, the map is safer than this lesson suggests. If it is large, the order of budget meetings ought to change.

# lembrar
## What is in dispute
**Repair or abandon.** Krisper and Cox represent those who lost patience with multiplied labels: if the decision matters, estimate values and uncertainties [@krisper2021; @cox2008]. On the other side, Phillips and Bana e Costa treat the decision as a social process. The model exists so that people with different agendas can build understanding and commitment, in a carefully run decision conference [@phillips2007]. The two positions touch: their model is numerical too, and the criticism of the first group is also resolved by people estimating together. What neither side defends is a map painted by one person and presented as a result.

**Simple or complete.** Feng and colleagues want to combine several analyses [@feng2014, p. 23-25]. Greenland and colleagues agree, and point out that time and money seldom allow it [@greenland2016, p. 18]. An intermediate position is this lesson's: do the simple sum, test the yardstick, add the price and spend the time saved talking about the pairs that are not firm.

**Red or grey.** The recommendation to avoid colours comes from preliminary evidence with a small effect [@proto2023, p. 13]. Removing colour has a cost as well: the picture stops guiding the eye. Keeping the colour with the number and the order beside it, as in the repair from the first pass, is a reasonable settlement until there are more data.

## Three open questions
::: aberto Does the map change the budget or only explain it?
**Why it is open:** only 3 of the 19 organisations that used the model checked where the money had gone [@kotusev2024, p. 213-214].
**Method:** compare, in each organisation, the previous year's budget, the map's priorities and the next budget.
**Data:** amounts per capability over at least three years, before and after the first map.
**Threat:** linking spending to a capability takes judgement, and whoever does the linking already knows the map. Ask two independent people.
**What would change the conclusion:** if the next budget resembles the previous one as much as before, the map is decorating inertia.
:::

::: aberto Do those who use the service give different scores from those who operate it?
**Why it is open:** the organisations studied assess in meetings between architects and business owners [@kotusev2024, p. 208-209]; the paper does not describe the presence of the people served.
**Method:** the same level descriptions, applied separately to both groups.
**Data:** scores by capability and by group, with an observed indicator to settle differences.
**Threat:** users know one part of the service; their score measures experience, and not the whole.
**What would change the conclusion:** if the scores match, the workshop of managers is sufficient and cheaper.
:::

::: aberto Do scores proposed by artificial intelligence disagree less or only hide it better?
**Why it is open:** this is the lesson's own question. In this search we did not find a study of it on capability maps.
**Method:** ask a language model for scores with the same evidence given to people, several times and with the list in different orders.
**Data:** agreement between repetitions, between models and with human assessors.
**Threat:** repeating the same answer is consistency, and not correctness.
**What would change the conclusion:** if the model's score predicts the observed indicator better than the managers' score, it is worth using as a declared second opinion.
:::

## The sheet that goes with the map
On Monday, do not show a heat map without this sheet. It fits on half a page and is filled in here with the fictional case.

| Field | Santa Aurora, first half-year |
|---|---|
| To decide what | Two improvements this half-year |
| Who gave the scores | Four heads from the day shift. **Absent:** night shift, patients |
| Rule for the heat | Importance times distance; a convention, with no unit |
| Firm on any yardstick | Results stays out; Supplies above Archive |
| Depends on the yardstick | The second place: Supplies in 47 of 81, Beds in 26 |
| Largest disagreement | Beds: 2, 4 and 5; the 2 is from the night |
| Cost and dependencies | Booking costs more than the others; it needs identification |
| What we protect | Deliver results does not fall below 4 |
| What is left out | Beds. Who feels it: night patients |
| When we check | In 6 months: did the level rise? Did the money go there? |

**When not to use it.** If there is an obligation or a risk to life, act; do not give points. If there are three options, talk about all three, with prices. If there is a natural measure, such as days of waiting, use the measure. And if the choice has already been made, write down the true reasons. A map made after the decision deceives first of all the person who made it.
