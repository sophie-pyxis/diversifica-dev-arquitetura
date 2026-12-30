# ideia
## Two questions live in the same queue
The first pass put two subjects into one sentence: criteria first, promise ahead. They look like one because they compete for the same team. Inside, they are different questions, and each needs a calculation of its own.

The first is about **sharing out**: among new requests, who goes first? Here there are legitimate interests in conflict, and no measurement settles it alone. The second is about **delivery**: is what we already promised happening? Here there is a fact to establish, with a number, a deadline and a margin of error.

Mixing the two produces two opposite faults. Treat the promise as one more request, and it loses to something new and shiny. Treat the request as a fact, and a choice of values is presented as if it were a measurement.

::: definicao Measured agreement, in this lesson
A commitment between those who produce a dataset and those who use it, written in four parts: **what** is promised, **how** it is measured, **over what window** of time, and **what happens** to the queue when the measure falls below what was agreed. Without the fourth part you have an indicator, and not an agreement.
:::

The definition belongs to this lesson. It rests on a distinction that Jeffrey Mogul and John Wilkes, of Google, draw clearly: a service objective is a condition on something measured, and it becomes an agreement when it gains a consequence [@mogul2019, p. 1]. They add that the consequence also exists inside a single company, with no fine and no lawyer, and that thinking about it helps you choose what to measure [@mogul2019, p. 2]. The abbreviations SLI, SLO and SLA, and how they enter the list of work, are in [aula:podados]. This lesson takes the next step: what to do when several agreements and several requests arrive together.

## Agreeing beforehand is an idea three fields found separately
Joana's rule, to agree the weights before seeing the requests, has distinguished relatives. Three disciplines reached it by independent routes, and each explains a reason the others do not see.

**Economics speaks of influence costs.** Paul Milgrom and John Roberts asked why an organisation does not decide everything at the centre, using honest and capable people. Their answer: wherever someone has the power to decide case by case, everyone else starts spending time, effort and ingenuity on moving the decision their way [@milgrom1990, p. 80]. The spending happens even if nobody lies and even if the centre cannot be corrupted. There are three costs: the time spent on the contest, the worse decisions that come from slanted information, and the rigid rules created to contain the contest [@milgrom1990, p. 80-83].

One part of the argument lands straight on Joana's desk. Promising “I will ignore the pressure” does not work, because the promise cannot be kept: faced with a good argument, on the day, it pays to make an exception, and everyone knows that in advance [@milgrom1990, p. 81]. What helps is deciding the rule well before it is applied, when nobody knows yet who gains from it. At that moment there is little to fight over [@milgrom1990, p. 88].

**Public health speaks of fair process.** Norman Daniels and James Sabin asked how a health system can refuse a treatment and remain legitimate when people disagree in good faith about what is fair. Their proposal became known as **accountability for reasonableness**. It replaces the search for the correct principle with four conditions: the reasons must be relevant to fair-minded people; they must be public; there must be a route for appeal and revision; and someone must guarantee the first three [@reeleder2005; @badano2017].

**Law speaks of being bound by the published notice.** Brazil's public procurement law lists, among its principles, objective judgement, the duty to give reasons and being bound by the tender notice. When a purchase is judged on technical merit and price, the winner is the highest total that comes out of weighting the scores, using objective factors already written in the notice [@lei14133, art. 5 and 36]. The notice comes out before the bids. Changing the weight after opening the envelopes goes against the rule that attracted the bidders.

| Question | Economics | Health | Law |
|---|---|---|---|
| Why agree beforehand? | To remove the reward for lobbying | So that those who lose can accept the process | To treat bidders as equals |
| What is feared? | Time spent on the contest | A decision with no stated reason | Favouritism |
| Who checks? | The design of the rule itself | A body that guarantees the conditions | Courts, competitors, citizens |
| Where does the idea fail? | The rigid rule loses good information | Vague reasons pass the test | A new fact after the notice |

The last row matters. None of the three traditions believes that agreeing beforehand solves everything, and the part on what goes wrong returns to each failure.

## Porto Alegre wrote the sum into its rules
The best-known example of agreed weights, added up in public and voted on by those who are waiting, was born in Brazil. In 1989 the city government of Porto Alegre began discussing its budget with residents. Two years later the criteria for sharing it out were already in writing, with scores from 1 to 4 and weights from 1 to 3 [@azevedo2012, p. 160-162]. Neimar Azevedo reconstructed the story in a doctoral thesis at the Federal University of Minas Gerais, with the rules from several years attached.

In the 2011 rules, the three general criteria and their weights were these [@azevedo2012, p. 314]:

| Criterion | Weight | Score 1 | Score 4 |
|---|---|---|---|
| Total population of the region | 2 | up to 25,000 residents | above 90,000 |
| Lack of the service | 4 | up to 14.99% | 76% or more |
| Priority the region itself gave the theme | 5 | fourth priority | first priority |

Bernardo Pinheiro found the same weights in the 2018 rules, in a master's dissertation at PUCRS, a university in Porto Alegre [@pinheiro2021, p. 36]. The rule outlived mayors from different parties.

::: exemplo Two invented regions, with the real rule
Region A has 60,000 residents (score 3), lacks 80% of the service (score 4) and ranked the theme second (score 3). Region B has 100,000 residents (score 4), lacks 20% (score 2) and ranked the theme first (score 4).

A: $3 \times 2 + 4 \times 4 + 3 \times 5 = 37$. B: $4 \times 2 + 2 \times 4 + 4 \times 5 = 36$.

The smaller and needier region finishes one point ahead. With a weight of 6 for priority, the two would tie at 40. The weight is a political decision in the form of a number.
:::

Four details of this arrangement teach more than the formula. **The bands are anchored**: lacking 80% scores 4 for any region, whoever is asking. **The rule was revised at the right season**: the rules were discussed and voted on between November and January, after the money had been shared out and before the next cycle [@azevedo2012, p. 168]. **Criteria were dropped**: the item on population in the neediest areas was removed back in the 1990s [@azevedo2012, p. 165]. And **there was an account of the previous period** in the same assembly that chose the new priorities [@azevedo2012, p. 168].

Keep the last detail in mind. It is the public version of the sentence “today's promise goes first”, and what happened when it failed comes later on.

## “Weight” means two things, and confusing them changes the result
When Joana says “value weighs 40”, the people in the room hear “value matters most”. The sum does something else. In an addition, the weight says how many points of one criterion buy a point of another. With 40 and 20, losing one point of value is made up by two points of risk. The weight is an **exchange rate**.

Paolo Paruolo, Michaela Saisana and Andrea Saltelli showed, in six international indices, that the declared importance and the real influence of each component hardly ever match [@paruolo2012, p. 2-3]. A criterion on which everyone gets the same score changes nobody's position, whatever its weight. A widely spread criterion rules the list with a small weight. Their conclusion is harsh: those who build these indices know that weight does not measure importance, and they still ask people for weights as if it did [@paruolo2012, p. 23].

There is a second reason for care. A weight only makes sense together with its scale. “Risk weighs 20” means one thing if a score of 5 is “a fine and a lawsuit”, and another if it is “an awkward email”. Jamie Monat gathered the studies in which people ought to adjust the weight when the range of the scale changes. In every one he found, the adjustment fell short, sometimes by a long way [@monat2009].

::: limite What to take from this
Writing the scale next to the weight is part of the agreement. “Value 40” without saying what a value of 1 and a value of 5 are is half a rule.
:::

## “Internal customer” is a metaphor that works up to a point
The expression came from quality management and invites you to treat the colleague in another department as a customer. It helps because it makes you ask what the other person needs. It misleads in three ways.

The first is the exit. An unhappy customer goes to another shop. Reception at Helping Hands has no other table of appointments to use. The second is money: nobody pays, so the price gives no warning when demand has passed the limit. The third is rank. Peter Mudie argues that the concept is inappropriate for employees, given what is known about life in organisations and their place in it [@mudie2003].

The practical consequence is this. In the market, those who are badly served leave, and the supplier notices. Indoors, those who are badly served go quiet, build their own spreadsheet or pick up the phone, like Otto. **The silence of an internal consumer is not a sign of satisfaction.** That is why the measured agreement partly replaces the warning a price would give.

## Six neighbours that get confused with this lesson
| Subject | Question it answers | Where it is |
|---|---|---|
| Promises become items | What work goes on the list? | [aula:podados] |
| Role of the person who orders it | Who has the final word? | [aula:donosdados3] |
| Data contract | What shape and rules does the data have? | [aula:contrato] |
| Error budget | How much failure fits in a period? | [aula:slo] |
| Cost of delay | How much is lost per week of waiting? | [aula:wsjf] |
| End of a product | Is it worth carrying on with it? | [aula:revisaodados] |

What is left for this lesson is the meeting point: one team, several requests with different criteria, and old promises that may be failing.

# imagine
## The van gets the calendar right and hides who wrote the poster
**Where it works.** The rule was made in January, without knowing who would ask for the van on a Saturday in May. It is what Milgrom and Roberts describe: far from the moment of use, there is less to fight over. And the poster stays on the wall, where those who lost can check it.

**Where it misleads.** The association uses an **order**: first appointments, then shared trips, then first come, first served. Anyone with an appointment goes ahead of any shared trip, however many people it carries. The co-operative uses a **sum**, in which a lot of one criterion makes up for little of another. They are two rules with different consequences, and choosing between them is a decision. The order protects those with an appointment. The sum lets three middling requests beat an appointment.

**What it hides.** Somebody was at the January meeting, and somebody was not. If the carer who takes her mother to physiotherapy works at that hour, “appointment” may have been written without a thought for physiotherapy. A rule made beforehand is impartial towards the requests. It is still partial towards those who wrote it.

# preveja
## We predict that a serious person would not change the criterion, and they do
Most people believe they would notice if they were bending the rule towards their favourite candidate. Eric Uhlmann and Geoffrey Cohen tested this at Yale, on a subject where mistakes are costly: hiring.

In the first experiment, people assessed an application for chief of police. Some received a candidate with plenty of street experience and little schooling; others, the opposite. The name was a man's or a woman's. When the man had an education, education became important for the job. When he did not, education lost importance. The woman was given no such favour [@uhlmann2005, p. 475-476]. People did not lie about anyone's CV. They moved the **weight**.

Two results matter to anyone who prioritises work. The first: those who called themselves most objective were the ones who most favoured the man when building the criterion [@uhlmann2005, p. 476]. Feeling impartial gave no protection. The second came in the third experiment, with 117 visitors to a beach and a fair. Half said what mattered for the job **before** seeing the application. In that group, the difference between the man and the woman was no longer detected [@uhlmann2005, p. 478].

::: limite What the experiment lets you say about your queue
These are small samples of students and visitors, with invented applications, in a single country, and some effects appear in one group and not in another. The subject is people, and not requests for data. What travels is the mechanism: the criterion bends without the person noticing, and prior commitment removes the opportunity. Applying it to a list of work is this lesson's inference.
:::

## We predict that the highest value score will win, and it weighs less than it seems
In the first pass, many people bet on the dashboard, which has 5 for value. The slip of intuition is to look at the largest weight and forget the size of the differences. On value, the dashboard beats the bookings by one point: 40 in the sum. On reuse, it loses by four points: 120. The criterion with a weight of 30 decided the contest because it is the one on which the two requests are furthest apart.

One way to train the eye: before multiplying, write the **difference** between the two requests on each criterion. Then multiply the differences. The whole contest fits on one line.

$$ \text{bookings} - \text{dashboard} = 40(-1) + 30(4) + 20(1) + 10(-1) = 90 $$

```svg alt="Four bars from a centre line: value minus 40 and lightness minus 10 favour the dashboard; reuse plus 120 and risk plus 20 favour the bookings; a balance of 90" legenda="Each bar has already been multiplied by its weight. Reuse alone covers both of the dashboard's advantages, with some left over."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">difference: bookings minus dashboard</text><path d="M200 38V214" stroke="#94a3b8" stroke-width="2"/><rect x="154.0" y="44" width="46.0" height="28" rx="4" fill="#fb8b8b"/><text x="146.0" y="64" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">−40</text><text x="210" y="64" font-size="15" text-anchor="start" fill="#e6edf3">value</text><rect x="200.0" y="87" width="138.0" height="28" rx="4" fill="#34d399"/><text x="346.0" y="107" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">+120</text><text x="190" y="107" font-size="15" text-anchor="end" fill="#e6edf3">reuse</text><rect x="200.0" y="130" width="23.0" height="28" rx="4" fill="#34d399"/><text x="231.0" y="150" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">+20</text><text x="190" y="150" font-size="15" text-anchor="end" fill="#e6edf3">risk</text><rect x="188.5" y="173" width="11.5" height="28" rx="4" fill="#fb8b8b"/><text x="180.5" y="193" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">−10</text><text x="210" y="193" font-size="15" text-anchor="start" fill="#e6edf3">lightness</text><text x="100" y="238" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">for the dashboard</text><text x="300" y="238" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">for the bookings</text><text x="200" y="272" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">balance: 90 points for the bookings</text></svg>
```

## We predict that delivering more makes up for having failed before
When a promise fails, the temptation is to compensate with something bigger: “it was late, but from now on it will be every hour”. Ayelet Gneezy and Nicholas Epley compared promises that were broken, kept and exceeded. Breaking one brings down the rating of whoever promised. Exceeding one adds almost nothing compared with keeping it [@gneezy2014].

In one of the experiments, 60 students were helped by someone who promised to solve ten puzzles and solved five, ten or fifteen [@booth2014]. Those who got fifteen were no happier than those who got ten, and did not think more effort had been made.

For Joana, the reading is direct. Extra effort on the bookings does not erase two late days on the table. Keeping to the 30 minutes earns more trust than promising an hourly refresh. The caveat: these are promises between people, in a laboratory, and here there is an agreement between teams that lasts for years.

## We predict that ten days tell the story
Eight days within the agreement out of ten look like proof that the promise is broken. The opposite reaction is also common: “it was two days, that is bad luck”. Both predictions can be right at the same time, because they answer different questions. The next part separates the two with numbers.

# rodar
## The whole sum fits on one line, and the line reveals the tipping point
Call $s_i(p)$ the score of request $p$ on criterion $i$, and $w_i$ the weight. The total is a weighted sum:

$$ S(p) = \sum_{i=1}^{n} w_i\, s_i(p), \qquad w_i \ge 0, \qquad \sum_i w_i = 100 $$

The totals of the first pass come from there: 380, 310 and 290. The same formula answers a more useful question than “who won”: **which weights would make another one win?**

::: teorema When the dashboard overtakes the bookings
With the scores of the case and weights that add up to 100, the dashboard is ahead of the bookings if, and only if, $5r + 2k < 100$, where $r$ is the weight of reuse and $k$ the weight of risk.
:::
::: demonstracao
Let $v, r, k, l$ be the weights of value, reuse, risk and lightness. The dashboard minus the bookings gives $v(5-4) + r(1-5) + k(1-2) + l(4-3) = v - 4r - k + l$. Since $v + l = 100 - r - k$, the difference is $100 - 5r - 2k$. It is positive exactly when $5r + 2k < 100$.
:::

The inequality says something nobody in the room could see. Value and lightness drop out of the condition: what matters is how much is given, together, to reuse and risk. With risk at 20, the dashboard only gets past if reuse falls below 12. The agreed figure was 30. In the episode of the minutes, with reuse 10 and risk 10, the sum gives 70, and the dashboard wins.

Do the same for the ID number. It overtakes the bookings when $5k + 3l > 200$. With lightness at 10, risk would need to weigh more than 34. That is a conversation worth having with Naira and the legal team: “do you think avoiding this harm should weigh 35 out of 100?”. It is far more honest than arguing over whether the score is 5.

```svg alt="Ruler of the weight of reuse from 0 to 50, with risk at 20: up to 12 the board's dashboard is ahead of the bookings; above 12, the bookings; the agreed weight is 30" legenda="The distance between 30 and 12 shows how much disagreement about the weight this decision can bear."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">weight of reuse, with risk held at 20</text><rect x="30.0" y="80" width="81.6" height="44" fill="#6aaeff"/><rect x="111.6" y="80" width="258.4" height="44" fill="#2b6a53"/><text x="70.8" y="108" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">board</text><text x="172.8" y="108" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">bookings win</text><path d="M30.0 124v10" stroke="#94a3b8" stroke-width="2"/><text x="30.0" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">0</text><path d="M111.6 124v10" stroke="#94a3b8" stroke-width="2"/><text x="111.6" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><path d="M234.0 124v10" stroke="#94a3b8" stroke-width="2"/><text x="234.0" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">30</text><path d="M370.0 124v10" stroke="#94a3b8" stroke-width="2"/><text x="370.0" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">50</text><path d="M111.6 80V58" stroke="#facc15" stroke-width="3"/><text x="111.6" y="52" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">tipping point: 12</text><path d="M234.0 80v44" stroke="#facc15" stroke-width="4"/><path d="M234.0 160v18" stroke="#facc15" stroke-width="3"/><text x="234.0" y="196" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">agreed: 30</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M234.0 70H125.2"/></circle><text x="200" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">Distance to the tipping point: 18 points.</text></svg>
```

## The weights withstand a nudge, and do not withstand a change of values
How much does the order depend on the weights? We drew 400,000 sets of four weights adding up to 100, all equally likely, and counted who came first. Then we repeated the draw close to the agreement, with each weight up to 10 points higher or lower.

| Weights | Bookings 1st | ID number 1st | Dashboard 1st |
|---|---|---|---|
| Any possible set | 40% | 45% | 15% |
| Up to 10 points around the agreement | over 99.9% | under 0.1% | no case |

The two rows seem to contradict each other, and they complete each other. Among people who more or less agree with the co-operative's weights, the bookings are a firm choice. Among all possible opinions about what matters, they are not even the most frequent one. **The firmness of the order comes from the agreement on the weights, and not from the mathematics.** If one day Naira argues that risk and value should swap places, the robustness worked out today is no reply.

And what if nobody wanted to discuss weights? With 25 for each criterion, the bookings and the ID number tie at 350, and the dashboard gets 275. Robyn Dawes showed, for predictions that can be checked later, that equal weights do surprisingly well, close to the optimal ones; the greater merit lies in choosing the criteria well and knowing which way each one points [@dawes1979, p. 572-574]. Treat it as healthy suspicion of anyone fighting over 35 against 40. It is not proof for this lesson: Dawes had a result to compare with, such as the students' ratings years later, and Joana's queue has no answer key.

## The scores wobble more than the weights
Teams discuss weights for hours and accept scores in seconds. The risk is on the other side. Suppose each score may be wrong by one point, up or down, with the same chance, staying between 1 and 5. There are 531,441 combinations, and all of them can be counted.

| What happens | In how many combinations |
|---|---|
| The bookings stay first | 81% |
| The ID number stays ahead of the dashboard | 54% |
| The whole order holds | 40% |

First place holds up well. Second against third is nearly a coin toss. The 20 points between the ID number (310) and the dashboard (290) fit entirely inside a single point of reuse or half a point of value. Anyone presenting “310 against 290” as a real difference is reading noise.

::: exemplo What Joana writes in the minutes
“The bookings come first with room to spare. Between the ID number and the dashboard, the sum cannot tell. We chose the ID number, because the harm of a leak cannot be undone.” The second sentence is honest, and the third is the real decision. The reason matters more than the 20 points.
:::

## The average of the weights hides who disagrees
The co-operative's weights are an agreement. Before it, each department had its own. Imagine these, which are invented, and redo the totals.

| Weights (value, reuse, risk, lightness) | Bookings | ID number | Dashboard | First |
|---|---|---|---|---|
| Reception: 20, 60, 10, 10 | 430 | 310 | 210 | bookings |
| Privacy: 20, 10, 60, 10 | 280 | 410 | 210 | ID number |
| Board: 70, 10, 10, 10 | 380 | 260 | 410 | dashboard |
| Average of the three | 363 | 327 | 277 | bookings |

Each department has a different favourite, and the average picks the bookings. The mathematics is calm: because the sum is linear, the total under the average weights is the average of the totals. The bookings win because they are the second choice of those who did not put them first. That is a good reason to choose them.

What the average hides is the size of the disagreement. With the weights 37, 27, 27 and 10 on the wall, everyone seems to think alike. In fact the board gives value more than three times what the others give it, and privacy gives risk six times as much. Publish the table above as well. Those who read “363” do not know that two of the three departments preferred something else. Those who read the table know, and know why.

## Without reuse, the dashboard wins
Now a test that almost nobody runs: remove one criterion and see what falls. Without reuse, the other three weights rise in the same proportion until they add up to 100. The bookings get 329, the ID number 314 and the dashboard **371**. The last becomes the first.

So the whole decision rests on reuse, and the question becomes what it measures. Reuse is how many departments the work serves. Value is how much it is worth. But worth **to whom**? If the value score already takes in every department served, reuse counts the same thing a second time, and the bookings are collecting double points.

This has a name, **double counting**, and it turns up where there is far more method than in a co-operative. Rob Baltussen and 22 co-authors examined 35 studies that used sums of points to choose health treatments. In 25 of them, at least one criterion was counted twice [@baltussen2019, p. 1286].

The repair is in the definition. Write **value** as “how much it improves the decision of **one** department that uses it, on average”, and **reuse** as “how many departments use it”. The two scores then answer separate questions. Under that definition, the dashboard's 5 and the bookings' 4 have to be redone, and it is better to find that out before the meeting.

## Ten days: the same 8 out of 10 answers two questions
The table promised to be at most 30 minutes late on 95% of days. In ten days, it managed eight. There are two possible questions.

**Question 1: was the agreement met in this window?** This is accounting. Ten days at 95% allow half a day of failure, which means none. There were two failures. The answer is no, with complete certainty, and nobody needs statistics. Notice the hidden effect: over a ten-day window, “95%” means 100%. The number seems to give slack and gives none.

**Question 2: is the process worse than we promised?** This is inference. A process that fails on 5% of days, with nobody having broken anything, produces two or more failures in ten days with this probability:

$$ \Pr[X \ge 2] = 1 - 0.95^{10} - 10 \times 0.05 \times 0.95^{9} \approx 0.086 $$

Almost one window in twelve. Suspicious, and far from proof. The methods for working out the margin do not even agree: for 8 out of 10, the Wilson interval runs from 49% to 94%, and the Clopper-Pearson one from 44% to 97%. One leaves 95% out by a whisker; the other includes it. Lawrence Brown, Tony Cai and Anirban DasGupta compared these intervals and recommend Wilson's for small samples [@brown2001]. When two serious methods diverge about your number, the problem is the size of the sample.

The two questions lead to different actions. The first tells you to warn the users and look at what happened on the two days. The second would decide something larger, such as rewriting the way the table is loaded, and for that ten days are too few. The first pass is right to put the promise first, and right as well to ask for more data.

```svg alt="Ten squares with each day's delay; the fourth, 40, and the eighth, 55, exceed the limit. Below, two boxes: the window was missed; about the process, it is too soon to conclude" legenda="The same ten numbers feed two answers. The top one is a fact about the window. The bottom one is a guess about the process, and still a weak one."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">each day's delay, in minutes; limit 30</text><rect x="18" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="34" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><rect x="55" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="71" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><rect x="92" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="108" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">18</text><rect x="129" y="38" width="32" height="40" rx="5" fill="#fb8b8b"/><text x="145" y="64" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">40</text><text x="145" y="98" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">x</text><rect x="166" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="182" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">22</text><rect x="203" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="219" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">28</text><rect x="240" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="256" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><rect x="277" y="38" width="32" height="40" rx="5" fill="#fb8b8b"/><text x="293" y="64" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">55</text><text x="293" y="98" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">x</text><rect x="314" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="330" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><rect x="351" y="38" width="32" height="40" rx="5" fill="#2b6a53"/><text x="367" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">19</text><rect x="14" y="112" width="372" height="80" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="28" y="137" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1. Was the agreement met in this window?</text><text x="28" y="159" font-size="15" text-anchor="start" fill="#e6edf3">No. The slack was zero, with 2 failures.</text><text x="28" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">That is a fact. Tell people; find the cause.</text><rect x="14" y="206" width="372" height="80" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="28" y="231" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2. Has the process got worse?</text><text x="28" y="253" font-size="15" text-anchor="start" fill="#e6edf3">Perhaps. It happens in 1 out of 12</text><text x="28" y="274" font-size="15" text-anchor="start" fill="#a9b7c6">windows of a process that is healthy.</text></svg>
```

## How many days, then?
It depends on what you want to notice. Choose a limit of failures that a good process, failing 5% of the time, exceeds in no more than 5% of windows. Then ask how likely the alarm is to ring if the process has got worse.

| Days in the window | The alarm rings at | Notices a slide to 10% failure | Notices a slide to 20% |
|---|---|---|---|
| 10 | 3 failures | 7% | 32% |
| 22 | 4 failures | 17% | 67% |
| 60 | 7 failures | 39% | 97% |
| 250 | 19 failures | 92% | almost 100% |

A month of working days catches a disaster two times out of three, and hardly ever catches a moderate slide. To state, with 95% confidence, that the table manages **at least** 95%, you would need 59 days in a row without a single failure, because $0.95^{59} < 0.05 < 0.95^{58}$.

::: limite The sum assumes independent days
The model treats each day as a separate coin. Delays tend to come in groups: the month-end close, the week of the campaign, the full server. When days resemble each other, 60 days are worth less than 60 observations. Look at **when** the failures happen before counting how many there are.
:::

Mogul and Wilkes add that the percentage also hides the shape of the failure: many short delays and one long one can give the same number, and users feel them differently [@mogul2019, p. 3]. In Joana's data, the eight good days fell between 12 and 28 minutes, and the two bad ones at 40 and 55. It is worth asking Otto what changes for him at 40 and what changes at 55.

## A promise on top of another cannot be better than the one below
It remains to explain why the table comes before the bookings. The hourly bookings would be built on the same table.

::: teorema The promise above is limited by the one below
If service $B$ works only on days when $A$ works and $B$'s own step works too, then $\Pr[B] \le \Pr[A]$, whatever the dependence between the failures.
:::
::: demonstracao
The event “$B$ works” is contained in the event “$A$ works”: on every day when $B$ went well, $A$ went well. The probability of a part never exceeds the probability of the whole.
:::

If the table manages 80%, no engineering on the bookings will deliver 95%. If the failures are independent and the bookings' own step manages 95%, the pair ends up at $0.80 \times 0.95 = 76\%$. Promising Otto something that depends on a failing base is manufacturing the next broken promise.

The theorem has a condition, “works only on days when $A$ works”, and it opens a way out. If the bookings can read straight from the appointment system, without passing through the table, the limit disappears. “The promise goes first” stops being a rule when the new request does not depend on it. The part on what goes wrong returns to this.

# linhas
## The sum works only under five conditions, and they can be checked
A weighted sum looks neutral. It assumes a great deal about what people value. Kevin Marsh and colleagues examined the use of such sums in choosing treatments and pointed to three recurring faults: criteria that overlap, weights with no link to the scale, and cost mixed with benefit [@marsh2018]. Put their requirements together with those of the previous part, and you get a checklist.

| Condition | Test question | At Helping Hands |
|---|---|---|
| No overlap | Can you rise on one criterion without rising on the other? | Value and reuse touch; a definition is needed |
| Preferential independence | Does the trade between two criteria change with the level of a third? | Does lightness matter if value is 1? It fails |
| Anchored scale | Do two people give the same score by reading the scale? | The scale was not written down |
| Weight tied to range | Was the weight given while looking at the worst and best case? | Not recorded |
| Effort kept apart from gain | Is the cost being added to the benefit? | Lightness goes in as one more point |

The second condition is the most technical and the most surprising. **Preferential independence** means that how much you would trade between two criteria does not change with the level of the others. In Joana's queue it fails: little work is an advantage when the request is worth something. When the request is worth nothing, little work is irrelevant.

## A scale that two people read the same way
The third condition is the cheapest to repair. This scale was written for the co-operative and can be copied as a starting point. The anchors speak of facts you can check, and not of adjectives.

| Score | Value, to one department | Reuse | Risk avoided | Lightness |
|---|---|---|---|---|
| 1 | No decision identified | One department | No harm described | More than a quarter |
| 2 | Changes a decision once a year | One department and one interested | Internal rework | Six to twelve weeks |
| 3 | Changes a decision once a month | Two departments | Error in care, reversible | Three to five weeks |
| 4 | Changes a decision once a week | Three departments | Harm to people, repairable | One or two weeks |
| 5 | Changes decisions every day | Four departments or more | Harm that cannot be undone | Less than a week |

Now apply the scale to the case. The bookings serve four departments: reuse 5, confirmed. Sérgio's dashboard is for moving people between clinics. Suppose that, when asked, he says he takes that decision once a month. By the scale, its value is 3, and not 5. The total drops from 290 to 210. Nobody demoted Sérgio. The 5 had been given without a scale, and “everyone agreed” because nobody asked what 5 meant.

The scale shows its own limits too. Between “once a month” and “once a week” there is a factor of four; between “once a week” and “every day”, a factor of five. The steps are not the same size, and the sum treats them as if they were. That is tolerable for separating groups of requests, and dangerous for deciding by 10 points.

## The treacle test: can a useless request win?
Marsh and colleagues cite a test proposed by Alec Morton. Treacle does not cure smallpox. If your formula can give a high score to a treatment with no effect at all, the formula is wrong, however participatory the choice of weights was [@marsh2018]. In the case they examine, a treatment with no health gain could reach 0.914 out of a maximum of 1.

Apply it to Helping Hands. Invent a request that improves no decision: value 1. It appears in every department (reuse 5), avoids a risk somebody pointed out (5) and is light (5). A standard header on every report, say.

$$ 40 \times 1 + 30 \times 5 + 20 \times 5 + 10 \times 5 = 340 $$

The header comes second, ahead of the ID number and the dashboard. The sum has failed the treacle test. There are three repairs, from the lightest to the deepest.

1. **A floor.** A request with value 1 does not enter the sum. It goes back to whoever asked, with Joana's question: “which decision does this change?”.
2. **A multiplication.** If value and reuse are “how much each decision improves” and “how many decisions”, the total gain is their product, and not their sum. Twenty departments times zero gives zero. This requires the scores to be real quantities: multiplying scores from 1 to 5, which only show an order, swaps one fault for another.
3. **Keeping effort apart from gain.** Add up only what is gain, and look at the effort beside it, as a price. Dividing gain by effort belongs to [aula:wsjf], with its limits in [aula:wsjfconta].

## Those who score themselves never lose by exaggerating
The formula has another property, and it explains why value scores rise over the years.

::: teorema Exaggerating is a safe strategy
If the total is a sum with positive weights and each department declares the score of its own request, raising that score never worsens the request's position, whatever the others' scores are.
:::
::: demonstracao
Let $w > 0$ be the weight of the criterion. Raising the declared score by $d > 0$ adds $w d$ to the request's own total and changes no other total. Every request that was behind stays behind. Every request that was ahead stays ahead or is overtaken. The position does not get worse.
:::

Now imagine that every department notices this and declares a value of 5. Bookings: 420. ID number: 430. Dashboard: 290. The order has changed, and the criterion with the largest weight no longer separates any request from another. It is the case of the score that is the same for everyone, described by Paruolo and colleagues: a weight of 40 on paper, zero influence on the list.

Nobody needs to act in bad faith. Each department knows its own request best and believes in it. Rupert Freeman and colleagues study the problem in participatory budgets and note that the mean can be manipulated: whoever wants 60% for a cause declares 100% to pull the result [@freeman2021]. They build rules under which telling the truth is the best reply, all of them relatives of the median, and show that those rules charge a price in some other desirable quality. There is no rule without a cost.

A co-operative's remedy is organisational:

- **Whoever asks describes; whoever did not ask gives the score**, reading the anchored scale.
- **Anchors with a real example.** “Value 5: it changed a decision about care every week last quarter.”
- **The median of three assessors** in place of the mean. One extreme score no longer pulls the result.
- **A check afterwards.** Six months after delivery, compare the predicted value with the use. Those who know there will be a check exaggerate less. This last sentence is the lesson's hypothesis, and the research project at the end proposes to test it.

## The request that is average in everything may never win
The first pass warned that a single score hides trade-offs. An extreme case can be shown. Imagine only two criteria and three requests: A scores 5 and 1, B scores 1 and 5, and C scores 2 and 2.

C is not worse than A in everything, because it wins on the second criterion. Nor is it worse than B in everything. Neither dominates C. Even so:

::: teorema There is an undominated request that no weight takes to the top
For weights $w$ and $1-w$, with $0 \le w \le 1$, C's total is always 2, and the larger of the totals of A and B is at least 3.
:::
::: demonstracao
C adds up to $2w + 2(1-w) = 2$. A adds up to $5w + (1-w) = 1 + 4w$. B adds up to $w + 5(1-w) = 5 - 4w$. The average of A and B is $(1 + 4w + 5 - 4w)/2 = 3$. The larger of two numbers is never smaller than their average. So the larger is at least 3, and C is behind for any $w$.
:::

With scores from 1 to 5, C does look weak. But suppose 1 means “unacceptable”. Then A and B each have one unacceptable fault, and C is the only one that works for every department. The sum eliminates it without anyone noticing, whatever weight is chosen. The review by Sali Alsafadi, Sanaa Alwidian and Khalid Elgazzar, already cited in the first pass, found sums or their relatives in 33 of the 56 prioritisation studies it read. None of the 56 measured what that choice does to the stability of the order or the clarity of the decision [@alsafadi2026, p. 15 and 20].

Balanced requests deserve a separate look. Before accepting the order, ask: “is there a request without a single 1 that was left behind?”.

## Three layers instead of one list
Put the pieces together, and the design that holds up best has layers. Baltussen's team calls this analysis with **decision rules**: the committee uses a few short rules for what is not traded, and talks about the rest. The Netherlands and the United Kingdom decide on treatments this way, although they use another name [@baltussen2019, p. 1286].

1. **Gate.** Legal duty, people's safety, an incident in progress. It gets no score. It gets an owner and a date.
2. **Promise.** Agreements below target in the window. They do not compete with requests for points. They take up a reserved part of the work until they are back on target, with a written exception when there is a case for one.
3. **Request.** Here the sum comes in, with a scale, a floor and the criteria on view.

```svg alt="Three stacked bands joined by arrows: gate, with a date; promise, with reserved capacity; request, with a score" legenda="Read from top to bottom. An item competes for points only if it does not belong to either layer above."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="14" y="14" width="372" height="70" rx="10" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="42" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">1. Gate</text><text x="28" y="67" font-size="15" text-anchor="start" fill="#e6edf3">legal duty, safety, incident: gets a date</text><path d="M200 84v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 106l-6 -10h12z" fill="#94a3b8"/><rect x="14" y="106" width="372" height="70" rx="10" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="28" y="134" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">2. Promise</text><text x="28" y="159" font-size="15" text-anchor="start" fill="#e6edf3">agreement below target: reserved capacity</text><path d="M200 176v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 198l-6 -10h12z" fill="#94a3b8"/><rect x="14" y="198" width="372" height="70" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="226" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">3. Request</text><text x="28" y="251" font-size="15" text-anchor="start" fill="#e6edf3">new work: score, scale and conversation</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M370 24V258"/></circle><text x="200" y="308" font-size="15" text-anchor="middle" fill="#e6edf3">Only the third layer uses points.</text></svg>
```

The order of the layers is itself a choice of values. Saying that a legal duty gets no score means that no gain in reuse makes up for it. Almost everyone agrees with that. Saying that any failing promise goes ahead of any request is more debatable, and the next part debates it.

In Brazil, the ID number in the logs is a clear candidate for the gate. The data protection law, the LGPD, requires security measures able to protect personal data from unauthorised access, from the design of the product to its operation [@lgpd, art. 46]. Whether the text requires **that** change, by that date, is a legal question, whose answer depends on who has access, what for, and which measures already exist. That is why Naira asks for the legal team, and not for a better score. The person who answers is a lawyer, and not this lesson.

## The measured agreement, filled in
One sheet is enough. This is the one for the table of appointments, with the data of the fictional case.

| Field | Text |
|---|---|
| Service | Table of appointments, used by reception, billing, pharmacy and transport |
| Promise | Up to 30 minutes behind the appointment system |
| Measure | Time of the last row loaded minus time of the booking, at 7 am, on each working day |
| Who measures | An automatic log that reception can open too |
| Window | 60 working days, rolling; slack of 3 days |
| Not counted | A general network outage at the clinics, logged as an incident |
| Consequence | Slack used up: the team's next item is the cause of the failures, before any new request |
| Exception | Legal duty and risk to people; reason in the minutes, signed by Joana |
| Notice | A message to the four departments by 7.30 am on any day it fails |
| What the table does not promise | To hold after 6 pm; to serve debt collection |
| Review | Every quarter, after one round of requests and before the next |

Four rows are often missing from ready-made templates. **Who measures** stops the team from being the only judge of itself: Mogul and Wilkes recommend measures the customer can verify alone [@mogul2019, p. 3]. **Consequence** turns a number into a decision. **What it does not promise** saves future quarrels. **Notice** looks after those at the sharp end: Otto copes better with an announced delay than with a surprise.

Notice the slack. With 95% of 60 days, 3 failures fit. A 10-day window would have no slack at all, and the promise would turn into another one without anyone noticing.

## How a published slack policy treats the queue
Google's book on reliability practices has a complete example of a policy. When the four-week slack runs out, changes stop, apart from urgent ones and security ones, until the service is back on target [@thurgood2018]. The same text says three things that the shortened versions lose.

**It is not a punishment.** The stated aim is to give the team permission to look after reliability when the data shows that it matters more. **It distinguishes the cause.** If the slack was used up by a network failure across the company, or by another team that has already stopped to repair it, the team may carry on with new items. **It says who breaks the tie.** If there is disagreement about the sum or the action, a person with authority decides, and that person is named.

The co-operative can copy the structure and change the numbers. What it should not copy is the rigidity of stopping everything. The example was written for a game with daily releases, where change is the largest source of failures. A table that is late because a file arrived late does not improve because the team stopped building the dashboard.

## From first come, first served to a criterion: a queue Brazil has already changed
The first pass turned down first come, first served in one line. It is worth looking at a case in which a country made that change, with lives at stake, and the result was measured.

Until July 2006, in the state of São Paulo, waiting time was the main criterion for receiving a liver from a deceased donor. From then on it was severity, worked out from three blood tests, in a score called MELD [@chaib2014]. The federal order dates from May of the same year. First come, first served, in force since 1997, had already been a step forward: before the single list, each team decided alone whom to transplant. In a review published in Cadernos de Saúde Pública, Edison Rodrigues-Filho, Cristiano Franke and José Roque Junges bring together the Brazilian studies. The largest, with almost six thousand people, found a fall in waiting time and in deaths among those on the list. At a centre in Pernambuco, waiting time fell from 487 to 184 days, and survival after the transplant fell too, from 93% to 83% [@rodriguesfilho2018].

This lesson is not comparing a table with a transplant. It compares the design of the two queues, and four lessons carry across.

1. **First come, first served can be manipulated too.** When the United States used waiting time alone, in 1997, early registration appeared: people joined the list before they needed to, in order to build up time [@rodriguesfilho2018]. In the data queue, the equivalent is opening a request “to hold a place”.
2. **A criterion that is good at one point charges at another.** Treating the most serious case first saves those on the list and may worsen the result afterwards. Every rule trades something, and both sides need measuring.
3. **An objective scale can be crooked.** Creatinine, one of the tests, overestimates kidney function in women, and the score underestimated their risk. W. Ray Kim and colleagues proposed a version that corrects this, using data on everyone registered in the United States between 2016 and 2018 [@kim2021]. Nobody had written “women count for less”. The scale did it by itself.
4. **Those who cannot refresh their data drop out of the contest.** In Brazil, a person needs recent tests to stay active on the list, and the teams are concentrated in the South and South-East [@rodriguesfilho2018]. A fair rule on an unequal base reproduces the inequality.

The third lesson translates at once for Joana. If “value” is measured by number of visits, the pharmacy, which opens the table twice a day to check controlled medicines, will always lose to billing, which opens it two hundred times. The count is objective. And it is crooked.

## The quarterly round, in ninety minutes
The first pass says that the price of the score is one meeting a quarter. This plan fits inside it. The timings are the lesson's suggestion.

**A week before.** The scale and the weights in force go to every department. Anyone who wants to change a weight sends the proposal now, with the reason. Each request arrives as half a page: who uses it, which decision it changes, what happens if it is not done.

| Minutes | What happens | What is written down |
|---|---|---|
| 0 to 15 | Account given: each promise, the measure and the slack | Promises below target, with the cause known or to be found |
| 15 to 25 | Gate: what is a duty, who decides and by when | A short list, with no scores |
| 25 to 40 | Proposals for weights, voted for the **next** round | New weights, start date |
| 40 to 65 | Reading of the scores given by those who did not ask; facts corrected | Score, median and a sentence of justification |
| 65 to 80 | Totals, small distances marked, conversation about the ties | Proposed order and the reason for each exception |
| 80 to 90 | Those who lost speak last: what changes for your department? | A written reply within three days |

The order of the blocks carries the argument. The account comes first, as in the assemblies of Porto Alegre. New weights are discussed **before** the scores are read and apply only afterwards. Those who lost have the last word in the meeting.

::: exemplo The reply to Sérgio, as Joana wrote it
“Sérgio, the dashboard came third, with 290. The sum cannot tell second place from third, and we chose the ID number because the harm of a leak cannot be undone. The sheet with the free slots comes out together with the bookings. If the decision about moving people has a date, tell me: that changes the value score in the next round, in March. You can ask Lúcia, in co-ordination, for a review until Friday.”

Those five sentences contain the four conditions of an acceptable process: a relevant reason, a public reason, a route for appeal and someone who guarantees it.
:::

## What is it worth to wait a week for the legal reply?
In the decision challenge of the first pass, the legal team replies in a week, and the team is free today. The choice seems to be between the bookings and the ID number. It has a third dimension: what is lost if the reply goes against the choice.

Draw up a table of what may happen. The numbers are invented, in lost working days, and assume that stopping an item halfway costs one day to pick it up again.

| Start with | If it is a duty now | If it is not |
|---|---|---|
| Bookings | stops halfway: 1 day lost, and 5 more days of the ID number exposed | 0 lost |
| ID number | 0 lost | 0 lost; the bookings wait 5 more days |

The two columns use different currencies: days of work, days of exposure, days of waiting. The temptation is to convert everything into points and add up. Resist. What decides here is an asymmetry: the ID number will be done in both scenarios, because it is second in the queue anyway. Starting with it is never wasted work. Nor is starting with the bookings. The whole difference lies in who waits the week: four departments that are making phone calls today, or people whose document is on show.

Written like that, the question stops being about method and becomes one of responsibility. Joana can choose either and defend it. What she cannot do is present the choice as a result of the sum.

# quebre
## Those who studied the sum of points most have stepped back from it
Public health has tested, at scale, what Helping Hands does in an afternoon. The result is a warning. Baltussen and colleagues found 36 studies between 1990 and 2018 that used explicit criteria to choose health technologies. Almost all, 35, worked out a final score. Only 10 reported any conversation after the sum. And of those 10, the conversation changed the initial order in 3 [@baltussen2019, p. 1284-1286].

The last number has two readings, and the authors give both. Either people agreed with the result, or they leaned on it without thinking. There is no way to know which, and the difference is everything. **A conversation that never changes the order may be agreement or may be decoration.**

The English agency brought specialists together in 2012 and heard from most of them that it was not worth giving weights to the additional criteria: the decision should stay deliberative and flexible. The Dutch agency reached a similar position in 2015 [@baltussen2019, p. 1285-1286]. Notice: these are institutions rich in method, with statisticians to spare. They did not give up explicit criteria. They gave up letting the sum decide.

::: debate Add up, or only show the table?
**For adding up:** the sum relieves the mind when there are many requests, gives consistency from one round to the next and reduces the hold of whoever speaks loudest in the room [@baltussen2019, p. 1285].

**For only showing:** the table of scores by criterion, with no total, keeps the trade-offs in view and stops 310 against 290 from looking like a fact.

**Where each side is right.** With three requests, the table without a total is enough, and the sum adds a precision that does not exist. With forty requests, nobody compares forty rows in their head, and the sum serves to pick out the ten that deserve a conversation. This lesson chooses to use the sum as a sieve and the table as a place to talk.
:::

## Across 32,139 decisions, the criteria on paper worked at different moments
Nearly every study of prioritisation asks people which criteria they use. Richard Berntsson Svensson and Richard Torkar looked at what they did. They extracted 32,139 decisions about 11,110 requirements from one finished project, in one company, with eight recorded criteria [@berntsson2024, p. 1-2].

Three findings deserve a place on the wall.

- **One criterion made no difference at all.** The number of key customers who considered the item important had no detectable effect on the decisions [@berntsson2024, p. 2]. Somebody was collecting that data.
- **Business value counted early and vanished later.** Before iteration planning, a high value helped the item move forward. Afterwards, it did not [@berntsson2024, p. 1].
- **At the start, only internal value counted.** Up to the planning stage, what weighed was business value and internal support. Value to the customer appeared only later [@berntsson2024, p. 16].

The study covers one project in one company and does not say whether the decisions were good. It says something more awkward: the written criterion and the criterion that acts may be two different ones. At Helping Hands, the check is cheap. After four rounds, compare the order of the sum with the order in which things were done. If a criterion never explains anything, either it is decoration or somebody is ignoring it.

## Power does not vanish when the criterion appears
In 1974, Jeffrey Pfeffer and Gerald Salancik studied how an American university shared its budget between departments. Defensible criteria were at hand: workload, national ranking, number of teaching staff. Even allowing for all of that, the departments with more power, measured by interviews and by presence on the important committees, received a larger share [@pfeffer1974].

The finding is old, comes from a single university, and this lesson read it in the abstract. It serves as a warning about method. An order that “comes out of the criteria” may have power hidden in three places: in who chose the criteria, in who gave the scores, and in which requests reached the table. The sum in plain sight takes care of the last step. The other three need questions of their own.

| Where power hides | Question that reveals it |
|---|---|
| In the choice of criteria | Which department proposed each one? Was any refused? |
| In the scores | Who gave them, and could the department concerned correct a fact? |
| At the entrance | Who stopped asking, and why? |
| At the exit | Was the order carried out the order agreed? |

The third row is the most neglected. A department that has lost twice stops asking. The list gets shorter, the meeting calmer, and the silence looks like consensus.

## The message at 10 p.m.
A fictional basketball federation agreed its criteria in January. The April round ended in this order: travel calendar for the youth categories, with 370 points; electronic scoresheet, with 340; audience dashboard, with 255. Leocádia, who looks after the queue, published the sum on Thursday. At 10 p.m. on Friday, a message arrives from Tadeu, in the commercial department:

*“I need the dashboard at the front. Meeting with the sponsor on the 18th. I've already spoken to the president. No need to open this up to the group, ok?”*

It holds three pieces of information, and only the second sounds like an order. The first is a new fact, which the sum did not know: this sponsor pays 40% of the budget. The third asks Leocádia to carry alone the difference between the published list and what is going to be done.

Did the president really say yes? He did, in the lift: “of course, see Leocádia about it”. He thought he was saying “ask whether it can be done”. Tadeu understood “it is approved”. Both are sincere.

**Who is at the other end.** Zuleica looks after the youth teams. The calendar is the first of her requests to win in two years, and the teams of 13-year-old girls travel on coaches booked at the last minute. She does not have the president's number. If the dashboard moves ahead in silence, Zuleica will realise in two weeks, when nothing arrives. And she will conclude what anyone would: the sum was for people who know nobody.

Faced with this, both “no” and “yes” can be defended. **Refusing** protects the rule the first time it costs a lot, which is when a rule proves itself. It risks 40% of the money, including the money for the coaches, out of loyalty to a spreadsheet that knew nothing of the 18th. **Obeying quietly** saves the meeting and spares everyone a fight. It teaches that the real round takes place at 10 p.m. on a Friday.

Leocádia chose to treat the exception as what it was, a request like any other, with a written rule. On Saturday morning she replied: “It can be done, Tadeu, if it comes in through the door. I need you or the president to write it in the group. I'll send a draft”. The record looked like this:

| Field | What was written |
|---|---|
| What goes to the front | A version of the dashboard with three numbers, for the 18th |
| New fact | The sponsor's meeting, arranged after the round |
| What waits, and who pays | The youth calendar slips by 9 days; two trips will be booked at a higher price, out of the commercial budget |
| Who decided | The president |
| Rule that is born | One exception a quarter, for **any** department, requested openly. Once used, it is gone |

The fifth field is the one that changes the meaning of the others. Lai, Rousseau and Chang studied 65 people in 20 research and development groups in which somebody had a working arrangement all their own. Colleagues' acceptance grew when they believed they could obtain something comparable in the future. And it was greater among close friends of the person with the arrangement [@lai2009]. We read the abstract; it is a small study, of association, about individual arrangements, and not about queues of requests. Our reading of it has two sides. An exception with a door open to all gives less offence. And those who are fond of Tadeu will find it reasonable anyway, so they are not the people to ask whether it was fair.

Tadeu wrote in the group, with bad grace, and agreed to pay for the tickets. Zuleica answered with an “ok” and no full stop. In August, she used the quarter's exception for a matter of lodgings, and Tadeu complained that the criterion was being trampled on. A rule that never inconveniences the person who asked for it has not been tested yet.

::: exercicio Write your Saturday reply
Someone with more power asks you, in private, to jump ahead of a published order, and has a reason you think is good. Write the reply, in up to five sentences, and the record with its five fields. Then write what you would say **before** publication to the person who is going to wait.
:::
::: solucao
Reply: “The reason is good, and the sum did not know it. To go to the front, I need it to appear in the group with your name or the president's. What gives way is the youth calendar, by 9 days, and there is a cost in tickets. Will your department cover it? I'll send the draft in ten minutes.” To the person who waits: “Zuleica, your request is still first and slips by 9 days. The decision is the president's, because of the meeting on the 18th. I have asked the commercial department to pay the difference on the tickets. If the 9 days break something I don't know about, tell me today, before I publish”.

**Marking, from 0 to 5.** Recognises the new fact without giving in to the secrecy (1). Makes whoever decided appear (1). Says what gives way, for how long and who pays (1). Tells the loser beforehand, with a real chance of changing something (1). The rule applies to any department, and not to the rank of whoever asked (1).
:::

**One step up.** A principal counts the exceptions each quarter and looks at where they come from: if they all come from the same office, a criterion is missing, or there is one door too many. The federation's president has a different sum to do. His “of course, see her about it” cost 9 days to girls he will never meet, and would have cost the whole round if Leocádia had obeyed quietly. People in charge repeal rules without noticing, in conversations in lifts. The defence is a short sentence: “the reason is good; ask through the door, and I'll sign”. Writing a request so that it is understood without the message at 10 p.m. is the subject of [aula:ticket].

## Porto Alegre: the rule carried on, and the promise stopped
This is the case that weighs most in favour of putting the promise first. Azevedo's thesis shows the rule of weights working for over twenty years. It also shows the other side.

From 1990 to the end of the decade, between 95% and 100% of the chosen priorities were carried out. Between 2001 and 2004, delivery fell to somewhere between 60% and 80%, and in 2005 it got worse [@azevedo2012, p. 169]. The assemblies carried on. The scores carried on. The weights were the same. What ended was the link between the list and what was done.

The effect on people is described in detail. Community leaders began to spend their energy calling the mayor to visit their neighbourhood, hoping for a commitment in front of the residents. There was a survey of the overdue works and a new prioritisation of what had already been prioritised. Rivalry between council members grew, and so did the government's bargaining power [@azevedo2012, p. 175-176].

Read it again through the eyes of Milgrom and Roberts. A list that nobody delivers gives the reward back to those who lobby. The rule existed to take the contest out of the corridor, and the broken promise took it back there. **An agreed criterion without delivery is an invitation to jump the queue.**

Belo Horizonte, in the same thesis, provides the contrast. There the money was fixed beforehand, the list was short, with up to 14 works per region, and there was a technical inspection first. The author considers it more effective at reversing priorities [@azevedo2012, p. 215]. It fell behind as well, from 2008 [@azevedo2012, p. 197]. Promising less and checking first helps, and gives no immunity.

::: limite What the case does not prove
The fall coincided with pressure on the city's finances and, in 2005, with a change of political group. The causes cannot be separated. The author writes from inside a debate about participatory democracy, and the rates come from surveys by the World Bank and by a local organisation that follows the budget. The parallel with a data queue is this lesson's.
:::

## When the gate goes into the sum
A dissertation at the University of Brasília followed the making of a prioritisation method for the technology department of Brazil's Federal Public Prosecution Service. Three people set the criteria and the weights: a technical adviser, a head of office and a deputy secretary [@ribeiro2023, p. 28]. The method is careful, with a test of how coherent the answers are. Two points in the result speak to this lesson. The page numbers are those of the file.

The weights came out at 65% for “support”, 28% for “strategic” and 7% for “stakeholders”, a value the author himself calls out of line [@ribeiro2023, p. 61]. The people who gave the weights were not the stakeholders. That does not make the number wrong. It makes it compulsory to tell the other departments who chose it.

And the twelve requests ordered by score include compliance with the data protection law and adapting the staff system to federal requirements, side by side with management reports and system improvements [@ribeiro2023, p. 62]. In the layered design, the first two would be candidates for the gate: they would get a date, and not a position. A duty that gets a score may, in another round, lose.

## A signed contract does not put people to work
Iisa Paananen interviewed ten people who work with data in three units of a Finnish paper and energy company. There were data contracts, with a specification and a formal agreement. Several said that, even so, development teams sometimes gave no priority to making the data available [@paananen2025, p. 64]. One of them summed up the cause: it is difficult to get people and money for invisible, tedious work, and without them you cannot expect it to happen [@paananen2025, p. 66].

The study by Jan Bode and colleagues, cited in the first pass, heard the same from another angle. Eight of the fifteen people interviewed spoke of the difficulty of passing responsibility to the departments. Preparing data for others is seen as extra work, with no direct reward, and is left for later [@bode2024]. Eleven spoke of a lack of resources.

So the measured agreement needs a fifth line that nobody likes writing: **what part of the capacity is reserved for it**. Without that, the consequence “the next item is the cause of the failures” depends on goodwill. How much to reserve is worked out in [aula:capreal].

## “The promise first” gets it wrong too
The rule of the first pass is good as a default and bad as a dogma. Four situations in which it fails:

1. **The promise has aged.** Nobody uses the table at 7 am any more, because the meeting moved to 10. Repairing the delay would be polishing something unused. Renegotiate the agreement before spending work on it.
2. **The new request does not depend on the base.** If the bookings can read straight from the appointment system, the theorem in the earlier part does not apply, and the two things can run in parallel.
3. **The last fraction costs too much.** Going from 90% to 95% may take two days. From 95% to 99%, two months. At some point it is better to lower the promise openly.
4. **The failure is out of reach.** The delay comes from a file another company sends late. The team can give better notice, and cannot bring the file forward.

In all four, the way out has the same shape: change the agreement **with** those who use it, in writing, before breaking it. What the rule forbids is the fifth case, the most common, in which the promise loses in silence.

## A measure that becomes a target changes its behaviour
When the slack starts to decide what the team does, it acquires interested parties. Three honest ways to hit the number without serving Otto: publish the table at 6.59 am with half the clinics; call a failure “planned maintenance”; change the point at which the clock starts. None of them requires a lie.

The defence comes from the design. Measure at the point where the consumer feels it. Let reception see the log. Follow, alongside it, a measure that moves the other way, such as the share of clinics present in the load. And ask every quarter: “the number improved; did your morning improve?”.

## Who loses when the queue gets organised
A process with criteria has winners and losers of its own, different from those of the shouting match.

**Those who do not know how to write the request.** The board has an analyst who describes value in project language. The transport team sends a voice note. The score ends up measuring the prose. The remedy is someone from the data team helping each department to write.

**Those who are not in the room.** Patients ask Joana for nothing. Their interest appears in Naira's request and in no other. If the only criterion that represents them is “risk”, with a weight of 20, that is a decision about patients, taken without them.

**Those who do the maintenance.** The work that keeps the table standing has no request, no sponsor and no score. The promise layer exists, in part, so that this work shows.

**Those who always lose.** A small department, with low reuse by nature, may come last in every round, and each round may look fair. Look at the history: if somebody has lost four times running, reserve a place or say openly that the department needs another route.

The way of deciding matters, and matters more to those who lose. Joel Brockner and Batia Wiesenfeld reviewed 45 independent samples. A fair process weighs more on people's reactions precisely when the outcome is poor for them [@brockner1996]. Among the elements the literature ties to a fair process are consistency, accurate information, the chance to correct the decision and a clear explanation of the reason [@brockner1996, p. 189]. It is a good script for the conversation with Sérgio.

::: limite The other side of that evidence
If a well-run process makes people accept poor outcomes, it also serves to sell poor outcomes. The same research that guides Joana guides anyone who wants to legitimise a cut already decided. The control question is: “has the conversation ever changed the order?”. If after a year the answer is never, the process has become an anaesthetic.
:::

And public criteria may not settle the root of the disagreement. Gabriele Badano criticises accountability for reasonableness because the relevance condition accepts almost any reason. Since there is no principle for weighing the reasons against each other, the tie-break goes back to the intuition of whoever decides, where interests hide in comfort [@badano2017]. Publishing the weights helps. Publishing why they are these, and who chose them, helps more.

# agora
## Exercises, from the sum to the judgement
::: exercicio 1. A fourth request
Transport asks for an automatic notice when an appointment is moved: value 3, reuse 4, risk 3, lightness 2. With the agreed weights, where does it come in? What would you say about the distance to its nearest neighbour?
:::
::: solucao
$40 \times 3 + 30 \times 4 + 20 \times 3 + 10 \times 2 = 120 + 120 + 60 + 20 = 320$. It comes second, between the bookings (380) and the ID number (310). The distance to the ID number is 10 points, less than the effect of a single point of value, reuse or risk, and equal to one point of lightness. The sum cannot tell the two apart. The order between them needs a written reason.
:::

::: exercicio 2. The weight that changes the winner
Naira proposes raising the weight of risk. With lightness fixed at 10, from what weight does the ID number overtake the bookings? Show that the result does not depend on how value and reuse are divided.
:::
::: solucao
Bookings minus ID number: $v(4-2) + r(5-3) + k(2-5) + l(3-4) = 2(v + r) - 3k - l$. Since $v + r = 100 - k - l$, the difference is $200 - 5k - 3l$. With $l = 10$, it is $170 - 5k$, which reaches zero at $k = 34$. Above 34, the ID number overtakes. Value and reuse appear only through their sum, because the bookings have a two-point advantage on both. If Naira convinces the departments that risk is worth 35, the order changes legitimately, **in the next round**.
:::

::: exercicio 3. The library that counts twice
A library network prioritises improvements to its catalogue with three criteria of equal weight: “how many people use it”, “how many branches use it” and “impact on the service”. Point out the fault, show with an example that it changes a decision, and propose better criteria.
:::
::: solucao
An improvement used in many branches tends to be used by many people: the first two criteria overlap, and size takes two thirds of the weight.

**Example.** Improvement X, a faster search: scores 5, 5 and 2, total 12. Improvement Y, reading aloud for blind people in two branches: scores 1, 2 and 5, total 8. Merge the first two into a single criterion of reach, with the same weight as impact, and X has 5 and 2 (total 7) and Y has 1.5 and 5 (total 6.5). The difference, which was a third, becomes almost nothing.

**Criteria.** “How many people” (reach), “how much it improves for each one” (depth) and “who cannot use it today” (exclusion). The third exists because the first two always favour those who are already the majority. A legal duty of accessibility, if there is one, leaves the sum and goes to the gate.
:::

::: exercicio 4. Sixty days, five failures
The table has a new window: 60 working days, target of 95%. There were 5 failures. Answer the lesson's two questions and write the sentence for the departments. Given: in a process that fails 5% of the time, the chance of 5 or more failures in 60 days is 18%.
:::
::: solucao
**Was the window met?** No. The slack was 3 failures and there were 5; the proportion came to 91.7%.

**Has the process got worse?** You cannot say so. A process exactly on target would produce this in almost one window out of five.

**Sentence:** “Over the last 60 days, the table was late on 5; the agreement allowed 3. So the team's next item is to understand those five dates. We do not know yet whether it is a slide or a bad run, and we will tell you what we find by the 20th.”

The temptation is to use the 18% as an excuse for doing nothing. The agreement was written about the window. The statistics serve to choose the **size** of the reaction, and not to cancel the consequence.
:::

::: exercicio 5. Dominance and weights
A request A dominates B when it is at least as good on every criterion and better on some. (a) Prove that, with all weights positive, A is always ahead of B. (b) Show with an example that the converse does not hold: A can be ahead of B for all the positive weights in a whole region without dominating B. (c) What does this suggest doing before discussing weights?
:::
::: solucao
(a) $S(A) - S(B) = \sum_i w_i (a_i - b_i)$. Each term is greater than or equal to zero, and the one for the criterion on which A is better is positive, because $w_i > 0$. The sum is positive.

(b) Bookings and dashboard. The bookings are ahead for all weights with $5r + 2k > 100$, a large region that includes the agreement, and do not dominate the dashboard, which is better on value and lightness.

(c) Take the dominated requests off the table, with the reason written down, before any conversation about weights. No weight would save them. In the lesson's case nobody is dominated, and that is why the discussion of weights cannot be avoided.
:::

## A qualifying case: the round that changed halfway
::: exercicio 6. The Vale Fundo distributor
Vale Fundo is a fictional electricity distribution co-operative. Weights agreed in January: value 35, reuse 25, risk 25, lightness 15. In March, one person from the data team gave the scores:

| Request | Value | Reuse | Risk | Lightness |
|---|---|---|---|---|
| Map of outages (Maintenance) | 4 | 4 | 3 | 2 |
| Arrears score (Collections) | 5 | 1 | 2 | 4 |
| Classify complaints (Ombudsman) | 3 | 3 | 4 | 3 |

**Facts.** (1) The director of Collections proposes the weights 50, 20, 15 and 15 and shows the strategic plan, which has indeed changed, approved two weeks **after** the scores. (2) The Ombudsman's office did not attend the meeting; its scores were given without anyone asking it anything. (3) The outage table promised to be ready within one hour on 98% of days. In 60 days it failed on 3, and all three were stormy days. (4) The arrears score would use consumption data from low-income families. (5) The team has three people and one quarter.

Write the recommendation in up to one page. Cover: the order under each set of weights; whether changing the weights is legitimate; what the 3 days mean; what is still unknown; your decision, with its price and the condition for review.
:::

::: solucao One defensible answer, with comments
**Orders.** With January's weights: map 345, complaints 325, arrears score 310. With the proposed ones: arrears score 360, map 355, complaints 315. First place changes, by a difference of 5 points, which means nothing.

**The weights.** The change has two faces. The plan really did change, through people with the authority to change it, and pretending otherwise is arbitrary too. But the new weights were proposed by the person who gains from them, after the scores. One way out: apply the new weights from the next round, and record that in this one the two sets give a technical tie at the top. Anyone who argues for applying them at once must also redo the scores, with someone else assessing, because the person who gave them did not know the plan.

**The three days.** The slack was 1.2 failures, which means 1. There were 3: the window was missed. About the process, 3 or more failures in 60 would appear in 12% of the windows of a process on target. The number, though, hides what matters. The failures fell on stormy days, which are the days when the table is useful for something. The percentage treats a sunny Tuesday and a night of storms as equals. The agreement needs rewriting: “ready within one hour on every day with more than so many outages”.

**What is missing.** The Ombudsman's score as given by the Ombudsman. The legal basis, the purpose and the effect of the arrears score on low-income families, with the data protection officer and the legal team. Whether classifying complaints answers to a deadline set by the regulator: if so, it goes to the gate.

**Decision.** First, the failures on stormy days, with half the team for three weeks. That serves the map too, which depends on the same table. Then the map. The arrears score waits for the answer about the data. **Price:** Collections waits a quarter, and the director will disagree. **Review:** if the Ombudsman has a legal deadline, the order changes the same day; the new weights apply in the following round.

**Another answer that stands up:** accept the new weights now, because the approved plan is the best expression of what the co-operative wants, and put the arrears score first, conditional on the analysis of the personal data. It is coherent if the same rule holds when the plan goes against those with power.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Sum | One set of weights only | Both, with the switch | Says that 5 points do not decide |
| Weights | “It cannot change” or “it can change” | Separates the change from its timing | Shows what applying the rule symmetrically would mean |
| Promise | “95% is great” | Counts the slack | Sees that the failures fall when the data matters |
| People | Do not appear | Notes the Ombudsman's absence | Deals with the families being scored and who answers for it |
| Decision | Repeats the order of the sum | Chooses and justifies | Gives a price, a review and the best objection |

## A research project that fits in one semester
**Question.** Does agreeing the criteria before seeing the requests change the order, and does the order become more acceptable to those who lose?

**Method.** An experiment with teams of four people, each playing a department, using the co-operative's case. Half agree the weights before receiving the requests; half receive everything together. A draw decides the group, and the analysis plan is registered beforehand.

**Data.** The weights chosen; the position of the request made by whoever led the conversation; the score, from 1 to 7, that each person gives to the fairness of the process and to the outcome, separately. The main hypothesis compares acceptance among those who came last.

**Size.** Work with the team as the unit, and not the person. Do the sample calculation with a pilot of ten teams. If the budget stretches only to thirty teams, say in advance that small effects will not be seen.

**Threats to validity.** Students do not lose a job or a customer at the end of the session. Those who agree first may spend more time talking, and the talking, not the order, would explain the effect: give both groups the same total time. The wording of the case may suggest the expected answer.

**Observed complement.** In an organisation willing to take part, compare four rounds: calculated order, order carried out, and value checked six months later. It is the study by Berntsson Svensson and Torkar in miniature, with the part it lacked: knowing whether the decision was good.

# lembrar
## What is firm and what is a choice
| Statement | Type |
|---|---|
| With the scores of the case, the bookings win while $5r + 2k > 100$ | Proved here |
| Exaggerating your own score never worsens your position in a sum | Proved here |
| A promise resting on another does not exceed it, if it depends on it every day | Proved here |
| Fixing the criterion beforehand reduces bias | Measured in a hiring experiment; carrying it over to queues is inference |
| A fair process weighs more on those who lose | Measured in 45 samples from various contexts |
| A promise below target goes first | A management choice, with four stated exceptions |
| Value 40, reuse 30, risk 20, lightness 10 | The co-operative's choice |

## The debate that goes on
::: debate Rule or judgement?
**For the rule.** It removes the reward for lobbying, treats departments the same way in different rounds and lets an outsider check. Those with little power gain most from it.

**For judgement.** A rule written in January did not know about the flood in May. The formula does not see what nobody turned into a criterion. Those who know the case decide better than those who apply the table.

**What each side concedes.** Milgrom and Roberts, who argue for limiting discretion, count the good decisions lost among its costs [@milgrom1990, p. 83]. Baltussen's team, which argues for conversation, requires it to be reported with its reasons [@baltussen2019, p. 1287]. The meeting point is this: the rule as default, exceptions allowed, reasons public and exceptions counted. If more than one decision in four is an exception, the rule is wrong or is not in use. The limit of a quarter is the lesson's proposal.
:::

## Open questions
::: aberto Which way of combining criteria produces better decisions?
**Why it is open.** In the 56 studies of the 2026 review, none measured the effect of the way of combining on the stability of the order or the clarity of the decision [@alsafadi2026, p. 20-21].
**How to investigate.** The same requests, three forms: a sum, a table without a total, and decision rules. Measure the order, the time spent and whether people can explain the choice a month later.
**Threat.** Without a result that can be checked, “better” may turn into “closer to what I would do”.
**What would change this lesson's conclusion.** If the table without a total leads to the same decisions with less dispute, the sum loses its place as a sieve.
:::

::: aberto Is a process with the four conditions seen as fairer by those affected?
**Why it is open.** Katharina Kieslich and Peter Littlejohns record that research has asked whether institutions meet the conditions, and hardly at all whether that makes the people affected accept the decisions better [@kieslich2015]. In the study of Ontario hospitals, the people who replied were the leaders, and only 86 of the 160 hospitals took part [@reeleder2005].
**How to investigate.** Ask those who lost, and not those who decided, in real rounds.
**Threat.** Those who have lost many times may have stopped answering.
**What would change the conclusion.** If acceptance rises only with the outcome, the effort spent on process serves other ends, such as checking.
:::

::: aberto When should the internal promise give way to the new request?
**Why it is open.** In this search we did not find a study that followed data teams and compared a promise-first policy with another. The fullest public example is a description of a practice, made by those who use it [@thurgood2018].
**How to investigate.** A time series of one team before and after adopting the policy, with a similar team that did not: parallel spreadsheets created by the departments, support calls, items delivered.
**Threat.** Teams adopt policies when they are already in crisis, and would improve anyway.
**What would change the conclusion.** If departments abandon the table more for lack of the new request than because of the delay, the order of the layers has to change.
:::

## For Monday
Take these six questions with you before the next round:

1. Do the scores have a scale with an example, or does each person use their own?
2. Do two of our criteria count the same thing?
3. Could a useless request get a high score?
4. What weight would make second place win? Is it absurd or reasonable?
5. Which promise is below target, and how much slack does the window really allow?
6. Who lost in the last three rounds, and what did they hear from us?

**When not to use any of this.** With two requests and two people who talk to each other, a conversation settles it, and the spreadsheet only makes work. In an incident, nobody votes on weights: you act, and the sum comes later. And when the decision has already been taken above you, do not build a score to dress it up. Write “the board's decision, for this reason” and carry on. It is shorter, more honest, and leaves the scale clean for next time.
