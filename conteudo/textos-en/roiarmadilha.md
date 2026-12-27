# ideia
## An ROI compares two worlds, and only one of them happened
The fraction in the first pass has gain on top and cost underneath. The four statements say how to fill it in. Written out in full, it shows why each one is needed.

::: definicao Return on investment, with everything in sight
Let $B_1$ be the benefit and $C_1$ the cost in the world **with** the project, between dates 0 and $T$. Let $B_0$ and $C_0$ be the same in the world **without** it. Then
$$ \mathrm{ROI}_T = \frac{(B_1 - B_0) - (C_1 - C_0)}{C_1 - C_0} $$
:::

The world with the project can be observed. The world without it, once the project has started, exists nowhere. Someone has to build it. **Every ROI contains a story about what would have happened**, and most presentation numbers do not say which story it was.

Each piece of the fraction belongs to a field that has spent decades arguing about it.

| Statement | Where it sits in the fraction | Who studied the problem | Question it settles |
|---|---|---|---|
| cost base | $C_1 - C_0$ | accounting | which spending changed because of the decision? |
| period | the $T$ | finance | until when are we counting? |
| kind of gain | the unit of $B$ | public sector economics | does this move anyone's budget? |
| baseline | $B_0$ and $C_0$ | medicine and statistics | what would have happened anyway? |

A technology team usually masters one of them. The Ipê clinic's leaflet fails on at least three. This lesson visits the four fields and brings back from each what it learned the hard way. What to do with time inside the fraction, and why the percentage cannot see dates, is in [aula:payback].

## What the British government requires in writing
The distinction between a gain that reaches the bank and one that does not has an official definition. HM Treasury's appraisal guide separates the two. A benefit is **cash-releasing** when it changes the income or spending of a public body, such as a fall in staff costs. It is not when it has a value in money and no budget line moves [@greenbook2026].

The same guide requires a description of business as usual, and warns that this is not "doing nothing": it has costs, benefits and risks of its own. And it names two ideas that the spreadsheet mixes. **Deadweight** is the result that would come anyway. **Additionality** is what happens only because of the intervention [@greenbook2026]. In the clinic's sum, the fall from 100 to 80 at the site without reminders is deadweight. The fall from 80 to 40 is additional.

These are government words, and they suit any company. Try them at the next meeting: "of those 60 of gain, how much is deadweight?". The question accuses nobody and has no ready answer.

## Relatives of ROI that swap one piece of the fraction
Several indicators with similar names change one of the four choices without warning.

**Benefit-cost ratio.** This is the benefit divided by the cost. It equals the ROI plus 1. "A return of 3 to 1" may mean an ROI of 200% or of 300%, depending on who writes it. A review of 52 public health studies found the two formats mixed together and had to present two medians, one for each [@masters2017].

**Return on advertising spend.** Usually sales divided by advertising, without the cost of what was sold. A 4 can be a loss.

**Social return.** This adds up benefits to many people and compares them with the money invested. A review of 40 studies in health found ratios from 1.1 to **65** to 1, and recorded that there was no agreement on who counts as a beneficiary, how to treat what would happen without the project and which horizon to use [@banke2015]. Those are three of our four statements. Only 8 of the 40 used a control group and another 8 used before and after; the rest estimated what would happen without the project by assumption or from the opinion of those taking part. The reviewers conclude that these ratios should not be used to compare one project with another [@banke2015].

**Marginal ROI.** The return on the *next* pound, and not the average of all those already spent. It is what matters for deciding to raise a budget, and it is hardly ever what is on the slide. "Line by line" shows the difference.

## Why a percentage convinces people who doubt everything else
ROI has a power that does not come from mathematics. Two people who do not know each other, from areas that do not understand each other, manage to compare a stock system with a vaccination campaign because both have become a number with a percent sign.

Wendy Espeland and Mitchell Stevens gave this operation a name: **commensuration**, that is, comparing different things by a common measure. They treat it as a social process with a history and as a form of power, and draw attention to what is at stake when someone claims that a thing does *not* let itself be measured that way [@espeland1998].

Bring the idea into the room. When customer service says "you cannot put this into ROI", the sentence may be an evasion. It may also be the only defence of something that would lose because it does not fit the ruler. The answer "everything can be measured" ends the conversation in favour of whoever chose the ruler. The more useful question is: "what is lost when we turn this into pounds?". This lesson's label has a field for the answer.

## An old idea that training took to the limit
The training field tried to turn ROI into the last step of a ladder. First you measure whether people liked it, then whether they learned, whether they used it, whether the business improved and, finally, the return in money. The model with this fifth level is by Jack Phillips; the first four are in [aula:kirkpatrick].

In Brazil, Paula Sgarbi went to see the ladder in use. She studied three companies in São Paulo and Rio de Janeiro, with interviews and documents, in a 2005 dissertation. She concluded that only one of them worked out the ROI in full [@sgarbi2005]. These are three cases, from twenty years ago, and not a portrait of the country. The difficulty they show remains: climbing to the last step means answering what would have happened without the course, and that answer does not come out of a satisfaction survey.

# imagine
The biscuit label is right to show that a true sentence can mislead. Both sides of the packet are honest. Only the person who reads both knows what they are buying.

It misleads on two points. For the biscuit, a right answer exists: someone can put the whole packet into a machine and measure. In ROI, one of the parts is what did *not* happen, and no machine measures that. ROI's label always carries an estimate among the measurements, and it should say which one it is.

The second point is who writes it. The law obliges the manufacturer to fill in the back, in the format the law sets. ROI has no law, and whoever chooses the portion is usually whoever sells the biscuit. The lesson proposes that your company play the part of the law: one label, the same for everyone, completed before the conversation.

The image also hides the fact that consumption changes the person. Whoever receives a label of 110% starts to defend the project. After that, reading the back costs more.

# preveja
## The same advert with an ROI of 4,173% and of −63%
If the clinic's sums seemed exaggerated to fit into a lesson, look at a real case, published in one of the most demanding journals in economics.

eBay was spending about 51 million dollars a year in the United States to appear in paid search results. Thomas Blake, Chris Nosko and Steven Tadelis worked there and calculated the return in five ways, with the same sales data [@blake2015, p. 21].

| How the gain was calculated | ROI |
|---|---|
| simple comparison between spending and sales | 4,173% |
| the same, with controls for region and date | 1,632% |
| experiment: adverts switched off in regions drawn by lot | −63% |

In the experiment, the 95% interval runs from −124% to −3%. The advert was losing money, in the short term and on average.

```svg alt="Three bars of the ROI of the same advert: 4,173% in the simple comparison, 1,632% with controls and minus 63% in the experiment" legenda="The way of comparing decides the result. Each bar is the ROI of eBay's search adverts, with the same data. Only in the last did a lottery decide who would see the advert, and the bar almost vanishes below the line."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M20 196H384" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="46" width="72" height="150" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="76" y="38" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">4,173%</text><rect x="164" y="137" width="72" height="59" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="129" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">1,632%</text><rect x="288" y="196" width="72" height="4" rx="1" fill="#40202a" stroke="#fb8b8b" stroke-width="2"/><text x="324" y="184" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">−63%</text><text x="76" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">simple</text><text x="76" y="241" font-size="15" fill="#a9b7c6" text-anchor="middle">comparison</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">with</text><text x="200" y="241" font-size="15" fill="#a9b7c6" text-anchor="middle">controls</text><text x="324" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">ads switched off</text><text x="324" y="241" font-size="15" fill="#a9b7c6" text-anchor="middle">by lottery</text></svg>
```

What happened? The person who clicks on an eBay advert is, in good part, someone who was going to buy on eBay already. They type the name of the shop, the advert appears first, and they click on it rather than on the free result below. The purchase goes into the advert's account. Without it, almost everyone would have arrived by the other route.

Three details keep the lesson from being overstated. The effect did exist for people who were new or bought little; the money was lost on frequent customers [@blake2015, p. 16]. The result is a short-term one. And a small brand, which nobody looks up by name, is in a different position, as the authors themselves note [@blake2015, p. 22]. The page numbers are from the version of April 2014.

Keep the mechanism, because it appears in other clothes in every digital project: **the people who use the new thing were already different before it.**

## Not even the people who did the work know how much time they saved
One way out seems natural: ask people. "How much time does the tool save?" is the basis of almost every software ROI. An experiment from 2025 shows the size of the risk.

Joel Becker and colleagues followed 16 experienced developers through 246 real tasks in open-source projects they had known for five years, on average. A lottery decided whether the task could use artificial intelligence. Beforehand, they predicted they would finish 24% faster. After everything, they estimated that they had been 20% faster. The clock showed that they took **19% longer** [@becker2025, p. 1].

The team itself asks readers not to generalise: these are few people, in large and very familiar codebases, with tools from early 2025. The study does not say that such tools slow everyone down [@becker2025, p. 12, 17]. What it does say, and it is enough for us, concerns the measuring instrument. The question "how much time did you save?" got the *direction* wrong, put to experts, about their own work, right after it ended.

This does not give permission to ignore what people say. They know whether the tool tires them less, whether it helps them to start, whether it gets in the way. For minutes, use a clock or a system log.

# rodar
## The time chosen also chooses the sign
The first pass kept the period fixed at three years and moved the other pieces. Now let us do the opposite: keep the clinic's complete numbers, with 120 of upfront spending, 20 a year to run and 70 a year of gain, and vary the horizon.

Redo the three-year row on paper. The gain is $70 \times 3 = 210$. The cost is $120 + 20 \times 3 = 180$. The ROI is $(210 - 180)/180 = 17\%$. The other rows change only the number of years:

| Years | Gain | Cost | ROI |
|---|---|---|---|
| 1 | 70 | 140 | −50% |
| 2 | 140 | 160 | −12.5% |
| 3 | 210 | 180 | 17% |
| 5 | 350 | 220 | 59% |
| 10 | 700 | 320 | 119% |

The project breaks even when each year's net gain pays off the upfront spending: $120/(70-20) = 2.4$ years. And there is a ceiling: $70/20 - 1 = 250\%$.

With one year, −50%. With five, 59%. With ten, 119%. Whoever defends the project asks for ten years, and whoever is against it asks about the first. Both are telling the truth.

That ceiling helps to unmask promises. However much time passes, the ROI does not exceed $g/o - 1$, where $g$ is the yearly gain and $o$ the yearly running cost. The upfront spending is diluted; the running cost is not. **A project that costs 20 a year to run and earns 70 will never have an ROI above 250%.** If the slide shows more than that, the running cost was left out.

How do you choose the horizon without choosing the result? Fix it before the sum, by the likely life of the system or of the contract, the same for all projects in the round. And show the year of break-even, here 2.4 years, which does not depend on $T$.

## Measuring too early misleads as well, in the other direction
Almost all of this lesson deals with inflated ROIs. The opposite error exists, and technology is where it appears most.

Erik Brynjolfsson, Daniel Rock and Chad Syverson propose that general purpose technologies, such as computers and artificial intelligence, require a great deal of investment that does not appear in the records: training people, redesigning processes, organising data. At first, the spending is there and what it builds is not counted, so productivity looks lower than it is. Later, the harvest comes with nobody remembering the sowing, and it looks higher. The shape recalls the letter J. Adjusting United States data for what computers and software required, the level of productivity in 2017 comes out 15.9% above the official one [@brynjolfsson2021].

It is a model applied to a whole country. Taken to a company, it is an analogy of ours, with two consequences. A negative ROI in the first year may be the bottom of the J, and not a failure. And an excellent ROI in the fourth year may be harvesting the training that another budget paid for.

The danger is plain: "we are at the bottom of the J" works as an excuse for any bad project. The defence is to write beforehand. On the day of approval, record which signs should appear during the descent: how many people use it, how many processes have changed, how long a task takes. If the signs do not come, it is not a J.

## The ROI of doing nothing
Imagine a chain of 200 shops with stock losses. The board chooses the 20 worst for a new project. A year later, losses in those shops have fallen a good deal. Now one detail: **the project did absolutely nothing**.

You can watch this happen with coins. Imagine 16 identical shops, where the normal loss is 100. Every year, each shop tosses a coin: heads, bad luck, the loss goes up to 120; tails, good luck, it falls to 80. Choose the ones that got heads, about eight, all at 120. Toss again for those only. Close to half get tails, and the group's average goes back to around 100. The fall was 20 without anyone touching a thing. If the project cost 10 per shop, the ROI is $(20-10)/10 = 100\%$.

A real chain is not made of identical shops. So we simulated the 200 shops with two draws: each shop's normal loss, around 100 with a deviation of 15, and each year's luck, with a deviation of 20. The numbers are invented. The result of one draw:

| Group | Loss in year 1 | Loss in year 2 | Fall |
|---|---|---|---|
| All 200 shops | 100 | 99 | 1 |
| The 20 worst in year 1 | 144.3 | 113.8 | 30.5 |

The ROI of the project that did nothing, at a cost of 10 per shop, is $(30.5 - 10)/10 = 205\%$.

The 20 worst went from 144 to 114. The chain as a whole hardly moved. With a cost of 10 per shop, the ROI of a useless project is **205%**. We repeated the simulation with 300 different draws: the ROI of doing nothing was positive in all of them, with an average of 181%.

The name for this is regression to the mean. A year's loss has a part that belongs to the shop and a part that is bad luck: one big theft, a fridge that broke down, a badly done stocktake. Whoever is among the worst has usually had both. The following year, the shop's part continues, and the luck is drawn again. The general phenomenon is in [aula:lermetrica].

Think how many projects are chosen this way: the site with the most complaints, the system with the most incidents, the team that is furthest behind. It is the natural way to decide where to act, and a good one. It is a terrible way to prove that the action worked. The repair costs little: choose the 40 worst and run the project in 20 of them, drawn by lot.

## Health at work and the three dollars that vanished
Few stories show the four statements as clearly as that of wellness programmes in United States companies: check-ups, exercise targets, prizes for taking part.

**In 2010**, Katherine Baicker, David Cutler and Zirui Song brought together the studies available. For each dollar spent, medical costs fell by about 3.27 dollars and the cost of absences by 2.73 [@baicker2010]. A return like that convinces any board.

**In 2019**, Damon Jones, David Molitor and Julian Reif published an experiment with almost 5 thousand people at a university. A lottery decided who would be invited. After more than two years, there was no meaningful effect on medical spending, absences, productivity or self-reported health [@jones2019, p. 1747]. Imprecise data do not explain the difference: even the most favourable limit of the 99% interval, 2.61 dollars in medical spending and 0.60 in absences, is below the numbers of 2010 [@jones2019, p. 1782].

The most instructive part comes now. The team pretended there had been no lottery and compared those who took part with those who did not, as the older studies did. Participants' medical spending appeared **104 dollars lower per month**. With the lottery, the estimated effect was 52 dollars *more*, not statistically different from zero [@jones2019, p. 1784-1785]. The same data, the same employer, the same programme.

```svg alt="Two bars of the effect on monthly medical spending, in dollars: minus 104 when comparing volunteers and plus 52 with a lottery" legenda="The same programme seems to save or to cost, depending on the comparison. The bars show the estimated effect on medical spending, in dollars per person per month. On the left, participants against non-participants. On the right, the effect measured with a lottery, which cannot be told apart from zero."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M120 116H384" stroke="#a9b7c6" stroke-width="2"/><text x="112" y="121" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="112" y="60" font-size="15" fill="#a9b7c6" text-anchor="end">spends more</text><text x="112" y="186" font-size="15" fill="#a9b7c6" text-anchor="end">spends less</text><rect x="150" y="116" width="80" height="78" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="190" y="214" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">−104</text><rect x="284" y="77" width="80" height="39" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="324" y="68" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">+52</text><text x="190" y="240" font-size="15" fill="#e6edf3" text-anchor="middle">those who</text><text x="190" y="259" font-size="15" fill="#e6edf3" text-anchor="middle">chose to join</text><text x="324" y="240" font-size="15" fill="#e6edf3" text-anchor="middle">lottery for</text><text x="324" y="259" font-size="15" fill="#e6edf3" text-anchor="middle">invitations</text></svg>
```

People who joined the programme already spent less and already looked after themselves more, before it existed. The usual statistics, with many controls, did not remove the difference [@jones2019, p. 1785].

The mechanism can be reproduced with invented numbers. The health programme costs 60 per person and really saves 20. The true ROI is $(20-60)/60 = -67\%$.

We simulated 8 thousand people. Each one spends around 500 a year, and those who look after themselves more spend less, with or without the programme. Then we compared the average spending of those who joined with that of those who stayed out, in two ways. In the first, the people who look after themselves most are the ones who join. In the second, a coin decides. The apparent gain is the difference between the two averages:

| Who joins | Average spending of those outside | Average spending of those who joined | Apparent gain | Apparent ROI |
|---|---|---|---|---|
| whoever wants to | 560.6 | 341.7 | 218.9 | 265% |
| whoever is drawn | 494.7 | 480.7 | 14.0 | −77% |

Check the first row: $560.6 - 341.7 = 218.9$, and $(218.9 - 60)/60 = 265\%$. Of the 218.9, the programme caused 20. The rest was already there: it was the difference between the people.

When whoever wants to joins, the apparent ROI is 265%. When a lottery decides, the sum comes close to the true −67%. The lottery is also a little off, here by ten points, because there is chance. The difference is that this error shrinks with more people. The other does not.

A different group reached the same place in a retail chain, drawing *sites* rather than people: 160 locations and almost 33 thousand employees. Some people began to report more exercise; spending and employment did not change in 18 months [@song2019]. The authors are Zirui Song and Katherine Baicker, the same as in the 2010 meta-analysis. **Two of the three people who published the famous number went to test it with a better method and published the opposite result.** That is how an ROI should be treated.

A later review assessed the quality of 25 studies of the return on such programmes. Only two had high rigour and a low risk of selection, and neither found a positive return in the short term [@baid2021].

Two limits. The experiments are of programmes aimed at changing habits, with up to two and a half years of follow-up. And finding no saving does not prove that the programme is worthless. A company may offer it because people like it. What it may not do is say that it pays for itself.

# linhas
## The baseline is an assumption with a name; choose which
In the challenge of the first pass, the site with reminders fell from 100 to 40 and the other from 100 to 80. The gain attributed was 40. This sum has a name, **difference in differences**, and an assumption that can be written down.

::: teorema What the double comparison measures
Let $\Delta_1$ be the improvement of those who received the project and $\Delta_0$ that of those who did not. Let $e$ be the true effect, and $\tau_1$ and $\tau_0$ how much each group would improve with no project at all. Then
$$ \Delta_1 - \Delta_0 = e + (\tau_1 - \tau_0) $$
:::

::: demonstracao
Those who received it improved by $\Delta_1 = e + \tau_1$. Those who did not, by $\Delta_0 = \tau_0$. Subtract.
:::

The bracket is the error. It is zero if both groups would change in the same way, and nobody can check that directly, because $\tau_1$ is precisely the world that did not happen. Each design deals with the bracket in its own way.

| Design | What it assumes | When it misleads |
|---|---|---|
| before and after | nothing else changed | season, prices, regression to the mean |
| with and without | the groups were equal | those who joined were already different |
| difference in differences | the groups would change in the same way | one of them was having an unusual year |
| long series, with the project date marked | the trend would continue | another change in the same month |
| entry in an order drawn by lot | the lottery was respected | small groups, contagion between them |

The table goes from the most fragile to the firmest, with one caveat: a badly run lottery can be worse than a long and well-kept series. The general reasoning about cause is in [aula:causa].

Two cheap tests raise confidence without requiring an experiment. **Look back.** If the groups were already moving together in the previous twelve months, the assumption becomes more believable. **Look for an effect where there should be none.** If the reminders also "improved" reception's use of paper, the comparison is picking up something else. The fictional clinic's flaw would be found this way in an afternoon.

## Moving an amount to the other side changes the ROI and does not change the project
The clinic's fourth possible sum did not appear in the first pass. Suppose the digital diary retires a messaging system that cost 60 over the three years. Is that an extra gain or a lower cost? Both descriptions are true. ROI disagrees about them.

To isolate the effect, go back to the complete sum, with a gain of 210 and a cost of 180, and suppose that 60 of the 210 is that saving. Take the 60 from the top and deduct it from the bottom.

| How much of the gain was treated as a lower cost | Gain | Cost | Difference | ROI |
|---|---|---|---|---|
| 0 | 210 | 180 | 30 | 17% |
| 30 | 180 | 150 | 30 | 20% |
| 60 | 150 | 120 | 30 | 25% |
| 90 | 120 | 90 | 30 | 33% |
| 120 | 90 | 60 | 30 | 50% |

The difference stands still at 30, and the ROI triples. No number was invented.

::: teorema Deducting from the cost raises the ROI of every profitable project
Let $B > C > 0$ and $0 < x < C$. Then
$$ \frac{B-x}{C-x} - 1 > \frac{B}{C} - 1 $$
The value $B - C$ does not change. If $B < C$, the inequality is reversed.
:::

::: demonstracao
Write $\frac{B-x}{C-x} - 1 = \frac{B-C}{C-x}$. The numerator is the same as in $\frac{B-C}{C}$, and the denominator is smaller. With $B-C>0$, the fraction grows. With $B-C<0$, it becomes more negative.
:::

As $x$ approaches $C$, the ROI goes to infinity. That is why projects that are "almost self-funding" have absurd percentages, and why the public health ROIs in the review quoted run from −21.3 to 221 to 1 [@masters2017]. A return of −21.3 would be impossible if only positive benefits went on top: the inference is ours, but someone must have put harm or cost in the numerator.

The British guide recognises the problem in so many words. It gives the example of carbon emissions, which can be counted as a benefit when they fall or as a cost when they rise, warns that the choice changes the ratio and does **not** change the difference, and requires the ambiguity to be explained [@greenbook2026]. The rule we draw from it has three parts: choose the convention before comparing, use the same one in every proposal, and always show the difference in money alongside.

## From the hour saved to money: four steps, and someone falls off at each
The clinic's freed hours are worth 120 thousand in the leaflet. The road to that amount is longer than it looks.

1. **Save.** The task became shorter, measured by a clock or a log.
2. **Gather.** The loose minutes became a block that can be used. Ten minutes from 48 people add up to a working day on the spreadsheet and to none in life.
3. **Assign.** Someone decided what will be done with the block and cleared the rest out of the way.
4. **Harvest.** The use brought in income, avoided a hire that had already been approved or reduced an expense.

Only the fourth step reaches the bank. The second and the third depend on management, and not on the software.

There is a large-scale measurement of the distance between the first and the last. Anders Humlum and Emilie Vestergaard asked 25 thousand people in 11 occupations in Denmark, at 7 thousand workplaces, about their use of artificial intelligence assistants, and linked the answers to official records of pay and hours. Users report saving 2.8% of working hours on average. About 80% say they use the time on other tasks, and fewer than 10% on breaks [@humlum2025, p. 15]. In pay and in recorded hours, the effect was **zero**, with enough precision to rule out more than 1%. Only 3% to 7% of the gain reported showed up in pay [@humlum2025, p. 3-4].

Take care with the reading. The study measures pay and hours, not companies' profit or the quality of the service. It runs to mid-2024. People are not lying about the time. What the study shows is that time saved and money are different things, linked by decisions that hardly anyone makes.

This gives an honest formula for the hours line:
$$ \text{value} = H \times f \times w $$
$H$ is the hours measured. $f$ is the fraction that has a use with a name. $w$ is the value of the hour **where it is used**, and not the pay of whoever saved it. If reception is going to handle more appointments, $w$ is the margin on those appointments. If there is no use, $f$ is zero, and the line goes on existing in hours. Those hours can be worth a great deal, in rest, in care for people who are waiting, in fewer mistakes. Saying so in hours is more respectful than pretending they are pounds.

A ceiling helps to catch exaggeration: the hours promised by all projects together cannot exceed the hours people work. It sounds self-evident. Add up last year's promises and check.

## One project has an ROI for each person who asks
There is one more choice that the four statements leave implicit: whose pounds are they? Health economics obliges you to say, under the name of **perspective**. In the review by Masters and colleagues, each study appears with its perspective alongside: that of the medical system, of the insurer, of society [@masters2017].

Look at the Ipê clinic's digital diary through three windows. The numbers are invented, for the three years.

| Who is looking | Gains | Pays | Difference |
|---|---|---|---|
| the clinic, in cash | 90 | 180 | −90 |
| patients | 240, in journeys and working hours not lost | 30, in internet and learning | 210 |
| the two together | 330 | 210 | 120 |

For the clinic, the project loses money. For the whole, it is excellent. None of the sums is wrong, and the three answers call for different conversations. If the clinic is public, the third row is the one that should guide the choice. If it is private and small, the first says that someone needs to help pay, or that the project needs to change.

The trap is changing windows in the middle of the sentence. "The project returns 120" (society) "and so it pays for itself" (cash). The São Paulo case, in the next part, shows how this happens even to good studies when they reach the headline.

The middle row brings another warning. The 30 for internet and learning is paid by the patients, and not all of them can pay it. The average hides those who have no mobile phone, those who cannot see the screen and those who depend on a neighbour to book. Always ask how the gain and the cost are shared out *inside* each row.

## Who keeps the gain when two projects share the credit
In the part "Break it on purpose", the reminders promise 90, the diary promises 70, and there is only 100 to be gained. The solution was to let one go first and leave the rest to the other, with the warning that the order is a choice. It can be done better.

Lloyd Shapley formalised in 1953 a way out of problems like this [@shapley1953]: work out what each one adds in *every* order of arrival and take the average.

| Order | Reminders add | Diary adds |
|---|---|---|
| reminders first | 90 | 10 |
| diary first | 30 | 70 |
| **average** | **60** | **40** |

::: teorema With two projects, the overlap is split in half
Let $a$ and $b$ be the gains of each project alone and $s$ the gain of the two together. The average of the orders gives the first $a - \frac{a+b-s}{2}$ and the second $b - \frac{a+b-s}{2}$. The parts add up to $s$.
:::

::: demonstracao
The first adds $a$ when it arrives before and $s-b$ when it arrives after. The average is $\frac{a + s - b}{2} = a - \frac{a+b-s}{2}$. The second is the same, with the letters swapped. The sum is $a + b - (a+b-s) = s$.
:::

The overlap here is $90+70-100 = 60$, and each one loses 30. The division is fair in a precise sense: nobody gains from having been listed first. It serves to **share the credit**, for example between two areas that funded the whole.

It does not serve to **decide**. If the reminders already exist, the question about the digital diary is how much it adds *now*: 10, and not 40 or 70. Using the average to approve the second project pays twice for the same appointments. A good part of the quarrels over "whose gain is it" dissolves when you ask which of the two things you want to do.

## The average ROI is still good and the next pound already loses money
Another confusion about the base appears when a project that went well asks for a larger budget. "The return was 75%, so let us double it." The numbers below are invented.

| Cumulative spending | Cumulative gain | Average ROI | ROI of the last 20 | Difference |
|---|---|---|---|---|
| 20 | 60 | 200% | 200% | 40 |
| 40 | 100 | 150% | 100% | 60 |
| 60 | 125 | 108% | 25% | **65** |
| 80 | 140 | 75% | −25% | 60 |
| 100 | 148 | 48% | −60% | 48 |

The best point is spending 60. Whoever spends 80 looks at an average ROI of 75%, celebrates, and has been throwing money away since the last step. Whoever spends 20 has the highest percentage in the table and leaves 25 of value on the table.

Randall Lewis and Justin Rao describe this zone in advertising: the average return is still positive and the marginal one is already negative [@lewis2015, p. 5]. In technology, it appears in licences. The first hundred people on a tool use it a lot, and the last five hundred came in because the contract was company-wide. The average ROI still looks lovely.

## Avoided cost: three questions before adding it
"Without this project, we would spend 500 on another system." Avoided cost is a legitimate gain and the least demanding one to invent, because the proof that it exists is a future that was cancelled.

1. **Was it in an approved budget?** If so, there is a line to reduce. If not, what was avoided was an intention.
2. **Would it be spent now, or one day?** Putting it off for two years is worth two years' return on the money, and not the whole amount.
3. **How many projects have already used it?** The same old system is often "avoided" by three different proposals. It is the gain counted twice, under another name.

An avoided cost that passes all three goes into cash. One that fails the first goes into a column of its own, with the phrase "if the replacement were made". The case of a programme in which this was the largest part of the benefit appears in "Break it on purpose".

## A percentage without a margin of error is a well-dressed guess
Suppose the baseline exists and the comparison is good. You still need to know how firm the number is. If the benefit per person is estimated with a standard error of $e$ and the cost per person is $c$, known, then the standard error of the ROI is $e/c$. Dividing by a small cost magnifies the doubt.

Lewis and Rao measured this in 25 experiments with large United States advertisers, which added up to 2.8 million dollars of advertising. Half of the campaigns reached more than a million people. The median confidence interval of the ROI was about **100 percentage points** wide [@lewis2015, p. 13]. A return announced as 40% could be −10% or 90%.

The reason is the size of the effect against the noise. In their typical figures, average sales per person are 7 dollars, with a standard deviation of 75, and the campaign needs to move 35 cents to return 25% [@lewis2015, p. 8]. We did the usual sample size sum: to see those 35 cents with an 80% chance, you need about **720 thousand people in each group**.

$$ n = 2\,(1{.}96 + 0{.}84)^2 \left(\frac{75}{0{.}35}\right)^2 \approx 720 \text{ thousand} $$

A company with 300 people is not going to measure the ROI of a two-hour course by looking at revenue. Not for lack of will: the information is not there. Three honest ways out. Measure something closer to the project and less noisy, such as the time a task takes or the error rate. State the range, and not the point. Or accept that the decision will be made by judgement, and record it.

The page numbers are from the version of December 2013, which has another title.

## How much it is worth finding out the ROI before deciding
Completing the label costs time. Measuring a baseline costs months. When is it worth it? Decision theory gives a ceiling for that sum.

::: exemplo The highest price of a test
A project costs 100. There is a 50% chance of it returning 160 and a 50% chance of 60. Deciding now, the expected gain is $0{.}5 \times 60 - 0{.}5 \times 40 = 10$, and it is approved.

Suppose there is a perfect test, which reveals which of the two is the case. With it, only the good project is done, and the expected gain becomes $0{.}5 \times 60 = 30$. **The test is worth at most 20.** If it costs more, decide without it.
:::

No test is perfect, so the real value is lower. Even so, the ceiling answers three meeting questions. If *no* result of the test would change the decision, it is worth zero, and it is theatre. If the project is small, the ceiling is small, and a good conversation is evidence enough. If the project is large and the doubt is in the middle, spending 5% of it on a serious measurement is cheap. The value of waiting for information continues in [aula:opcoes].

## A Brazilian law that wrote down the four statements
When public money depends on the gain, improvisation ends. Brazil's Law 14,133, of 2021, created the award by **greatest economic return**, used only in efficiency contracts, those in which the company is paid a percentage of the saving it generates. Read article 39 with the ROI label beside it [@lei14133, art. 39].

| What the law requires | Matching statement |
|---|---|
| the proposal gives the saving in a physical unit *and* in money | kind of gain |
| the saving is estimated for a stated period | period |
| the tender sets objective parameters for measuring the saving | baseline |
| the return is the saving minus the price proposed | cost base |
| if the saving does not come, the difference comes out of the payment | consequence |

The last row is the one missing from almost every business case. The law goes further: if the difference exceeds the contract's limit, other penalties may follow. Whoever promises takes the risk of the promise.

Notice the first. Requiring the physical unit protects against the conversion trick: "reduce 200 thousand kilowatt-hours" can be checked; "save 150 thousand reais" depends on next year's tariff. Take this inside the company: **promise in units, convert into money alongside.** How the law applies to a particular contract is a matter for the legal department.

# quebre
## The programme that lost three quarters of the benefit and not a penny of the cost
The United Kingdom built a digital identity platform, Verify, so that each person would prove once who they are and use every government service. The 2016 business case forecast a cost of 212 million pounds and benefits of 873 million, over four years. The national audit body went to check in 2019 [@nao2019, p. 4, 7].

The estimate of benefits had fallen to **217 million**, 75% less [@nao2019, p. 7]. We did the sum the report does not do: if the forecast cost had held, the ROI would go from 312% to 2%.

```svg alt="Two stacked bars of Verify's benefits in millions of pounds: 873 in the 2016 estimate and 217 in the 2019 one" legenda="Three quarters of the benefit vanished, and most of it was avoided cost. Amounts in millions of pounds, for the same four years. In blue, what departments would no longer spend on building their own systems. Data from the National Audit Office."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M20 240H190" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="132.82" width="60" height="107.18" rx="2" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="34" y="95.56" width="60" height="37.26" rx="2" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="34" y="69.57" width="60" height="25.99" rx="2" fill="#3a3216" stroke="#facc15" stroke-width="2"/><rect x="34" y="53.01" width="60" height="16.56" rx="2" fill="#33254a" stroke="#c084fc" stroke-width="2"/><rect x="34" y="39.44" width="60" height="13.57" rx="2" fill="#2a3644" stroke="#a9b7c6" stroke-width="2"/><text x="64" y="30.44" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">873</text><rect x="120" y="205.96" width="60" height="34.04" rx="2" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="120" y="199.75" width="60" height="6.21" rx="2" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="120" y="195.61" width="60" height="4.14" rx="2" fill="#3a3216" stroke="#facc15" stroke-width="2"/><rect x="120" y="190.32" width="60" height="5.29" rx="2" fill="#33254a" stroke="#c084fc" stroke-width="2"/><text x="150" y="181.32" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">217</text><text x="64" y="261" font-size="15" fill="#a9b7c6" text-anchor="middle">2016</text><text x="150" y="261" font-size="15" fill="#a9b7c6" text-anchor="middle">2019</text><rect x="204" y="52" width="14" height="12" rx="2" fill="#2a3644" stroke="#a9b7c6" stroke-width="2"/><text x="226" y="63" font-size="15" fill="#e6edf3" text-anchor="start">innovation effect</text><rect x="204" y="88" width="14" height="12" rx="2" fill="#33254a" stroke="#c084fc" stroke-width="2"/><text x="226" y="99" font-size="15" fill="#e6edf3" text-anchor="start">users' time</text><rect x="204" y="124" width="14" height="12" rx="2" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="226" y="135" font-size="15" fill="#e6edf3" text-anchor="start">fraud avoided</text><rect x="204" y="160" width="14" height="12" rx="2" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="226" y="171" font-size="15" fill="#e6edf3" text-anchor="start">staff and estate</text><rect x="204" y="196" width="14" height="12" rx="2" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="226" y="207" font-size="15" fill="#e6edf3" text-anchor="start">systems avoided</text></svg>
```

The report is a lesson on the four statements.

**The kind of gain.** The programme itself classified the benefits as gains that do not release cash [@nao2019, p. 7]. The 873 million would never be money handed back. It was spending that departments would no longer have and time that would be left over.

**The avoided cost.** The largest part, 466 million, was what departments would no longer spend on building identity systems of their own [@nao2019, p. 17]. For that gain to exist, they would have to have truly intended to build them. The programme counted 37 million a year for a single service, starting from a saving validated up to 2015 and repeated in the following years [@nao2019, p. 17].

**The take-up.** The benefits assumed 25 million people by 2020. In February 2019, there were 3.6 million [@nao2019, p. 6]. The business case counted on all salaried taxpayers; the tax authority estimated that 4% of its users came in through Verify [@nao2019, p. 16].

**The cost base.** The spending reported did not include what departments paid to adapt their own systems [@nao2019, p. 18].

**The check.** With the evidence it received, the audit body could neither redo nor validate the estimated benefits [@nao2019, p. 7]. This is the gravest sentence in the report, and the cheapest one to avoid.

There is a favourable side, and it matters. The technology worked as specified, according to another government review [@nao2019, p. 6]. The programme kept a public dashboard and revised its estimate downwards. Many companies never find out that they have lost 75% of the benefit, because nobody redid the sum.

## R\$27 per real invested: how to read a good number
Now a Brazilian case with the opposite sign. In 2022, the Inter-American Development Bank and the City of São Paulo publicised a study of digitised public services. The headline: each real invested generated 27 reais of savings a year [@pmsp2022].

The study has rare qualities. It was done after the change, and not before. It used data on the volume of requests. And it published separate results for those who use the service and those who provide it. Apply the label to find out what the number says.

**Whose gain is it?** The cost of each request fell 74% for citizens and businesses and 40% for the administration [@lafuente2023]. The citizens' saving comes from journeys, waiting, printing and posting [@pmsp2022]. It is a real benefit and, in good part, it does not pass through the city's treasury. Anyone who reads "27 to 1" as money available for other works will be disappointed.

**What is the base?** Fifteen services were analysed, accounting for 22% of the requests of 2021 [@lafuente2023]. The number describes those 15. Extending it to the others assumes that they are alike, and the services chosen first are usually the ones with the highest volume.

**What is the period?** The return is that of twelve months after the change. The yearly spending to keep the digital channels going in later years needs to be checked in the study.

**What is the baseline?** Before is compared with after. In that interval there was a pandemic, mentioned in the news item itself, which changed everyone's behaviour.

None of this makes the study bad. The number is good for saying that digitisation made life lighter for people who need the city's services. It is poor for predicting the return on the next service. We could not open the full study; this reading comes from the city's news item and from a presentation by the bank, and the document may answer some of the questions.

In the federal government, a review of January 2021 spoke of 2 billion reais a year saved through digital services. The same item already carried the split that almost always vanishes from the headline: 1.5 billion for the population and 500 million for the government [@jornalcontabil2021]. Three quarters of the gain are not in the budget. It is good news, and it needs to be told that way.

## The auditor has an ROI too
It would be comfortable to think that only enthusiastic sellers and managers fall into these traps. The Federal Court of Accounts, which audits federal spending in Brazil, reports that in 2025 it generated benefits of 61.88 billion reais, **R\$20.77 for each real** invested in running it [@tcu2026].

Apply the label. Is it a cash gain? Whose? Does a suspended tender avoid spending or put it off? If the public body corrects a tender document after an audit, how much of the saving belongs to the court and how much to the team that made the correction? The page that carries the number does not answer, and a longer report may.

The harshest criticism comes from inside. Vilmar Teixeira, an auditor at the court itself and head of the service that looks after these benefits, wrote that fewer than **2%** of the 12,292 records made between 2022 and 2024 had a quantified benefit. He points to teams with little involvement, inadequate tools and exaggerated attention to financial gain, which hides the result for people. He proposes another way of recording, with kinds of benefit beyond money [@teixeira2025].

Read the two sentences together. The headline number rests on a small part of the cases, those that someone managed to quantify. The other 98% are not worth zero. They do not appear. **An institution's ROI usually measures what could be counted, and the headline presents it as what was done.**

The example does not diminish the court's work, which has important cases elsewhere in this same track. It shows that the problem is not one of character. It belongs to the tool, and it reaches even those who audit other people's accounts. It also shows a good sign: the institution published the criticism of itself.

## The return study on return studies
Technology suppliers often commission consultancies to calculate the ROI of their own product. One of the most widespread formats is Forrester's. In 2022, it published a study commissioned by itself on the return from commissioning a study from it: **134%** in 18 months [@forrester2022, p. 6].

The document is transparent, and that is why it teaches. The sum is based on interviews with eight clients, brought together in a "composite organisation", which does not exist, with 500 million dollars in revenue [@forrester2022, p. 3, 11]. Part of the gain is the time of marketing and sales people who would no longer write material of their own [@forrester2022, p. 5, 12]. And the text says what the client wants the study for: convincing buyers who do not trust suppliers' material [@forrester2022, p. 3].

Nothing there suggests falsification. The care needed is with the sample. In this format, whoever commissions the study helps to choose and introduce the clients interviewed [@forrester2022, p. 6]. It is likely, and the inference is ours, that the ones who speak are those who stayed with the product and liked it. Those who gave up do not appear.

The effect of who pays has been measured in another field. Feng Xie and Ting Zhou analysed 8,192 cost-effectiveness studies of treatments. Those funded by industry had an odds ratio of **2.06** in favour of concluding that the treatment was worth it on the strictest criterion, with a 95% interval from 1.82 to 2.33. The cost per benefit reported was 33% lower [@xie2022]. It is an association: companies also fund more studies of the products they think promising. The size and the repetition call for caution.

None of these remarks says you should throw away the supplier's study. It is a free list of possible benefits and of costs to ask about. Use it like this: copy the rows, delete the numbers, fill in your own.

Five questions separate a useful study from a long leaflet:

1. Who paid, and who chose the people interviewed?
2. How many organisations really exist, and how many are "composite"?
3. Does the cost include the in-house team, the training and the exit?
4. What part of the gain is time, and at what value per hour?
5. Was anyone who abandoned the product heard?

If the answer to the last is yes, read carefully what that person said. It is usually the best page in the document.

## Twenty-five million dollars, and nobody knew what it was like before
A multinational consumer goods company in Brazil introduced an integrated management system in 2005. Claudio Cangi studied it ten years later, in a dissertation at the business school FECAP. About 40% of the activities planned for the system were being done another way, in spreadsheets and shortcuts [@cangi2015, p. 81]. Adding up the time spent on those shortcuts and multiplying by the average salary, the work arrived at an opportunity of 25 million dollars a year [@cangi2015, p. 81].

Two lessons, and the second is against the number itself.

**The question about the return went unanswered.** The company did not define indicators before the introduction, so there was no way to measure whether the benefits came. The executives interviewed thought they had not [@cangi2015, p. 80]. Millions spent, and the only evidence is an impression. The baseline would have cost a few weeks in 2004. In 2015, no money can buy it.

**The 25 million is on the first step.** It is hours times salary. For it to become money, the shortcuts would have to end, the hours would have to come together and someone would have to give them a use. The text also shows that many people created shortcuts because the global model got in the way [@cangi2015, p. 79]. Part of that time was not waste. It was the repair of a system that did not fit.

## Systematic error has a direction
If the mistakes were random, some upwards and others downwards, the average of the approvals would come out right. Bent Flyvbjerg and Dirk Bester examined 2,062 public projects in 104 countries, from bridges to bus lines. In none of the eight types of work were costs overestimated on average, or benefits underestimated [@flyvbjerg2021, p. 2, 6]. Both errors push to the same side. The benefit-cost ratio forecast before the work was exaggerated by about 50% to 200%, depending on the type [@flyvbjerg2021, p. 7].

Timo Välilä challenges part of the conclusion. The database measures use in the first year, and the welfare a project generates is spread over decades. In his simulations, the errors are indeed large, and even so it cannot be concluded that the projects destroyed value [@valila2024].

Both sides leave standing what matters here: **the forecast is biased, and the bias favours whoever wants approval.** Information technology is not among the eight types. The evidence on the cost of technology projects is in [aula:vpl].

The bias does not require bad faith. Whoever proposes knows the benefits closely and discovers the costs later. Whoever doubts was not invited to the meeting. A compulsory label helps because it replaces the question "are you exaggerating?" with "what was left out?", which can be answered without offence.

## When the right ROI leads to the wrong decision
There is a risk on the other side, and whoever learns to distrust numbers soon meets it. Once the sum has been cleaned, all that remains is what can be measured, in the period chosen, with an owner. What did not fit seems not to exist.

Think of the accessibility of a public website. The cost is clear. The gain in cash is close to zero. The gain for those who could not use it is enormous and appears, at best, in the "left out" column. A queue of projects ranked by ROI leaves that person for next year, always. In Brazil, the accessibility of the websites of government bodies and of companies based in the country is a legal duty [@lei13146, art. 63], and duties do not compete for returns.

The same goes for people who cost more to serve. A project that improves the service for ten thousand people in the capital will have a better return than another for three hundred in a rural area. ROI calculates this correctly and does not say whether it is fair. Economics calls that question distribution, and the British guide requires it to be answered separately [@greenbook2026].

And there is the effect on teams. If the declared ROI becomes a target, the quickest way to reach it is to choose projects whose gains are quick to count. Maintenance, documentation and prevention lose every round until the day of the incident. The general mechanism is in [aula:goodhart].

::: debate Does requiring an ROI for everything help or hinder?
**It helps**, because it obliges people to say what they expect, creates something to check and protects against the enthusiasm of those in charge. Without a number, the loudest voice wins.

**It hinders**, because it rewards what is quick to measure, consumes weeks on small projects and produces invented precision. Lewis and Rao show cases in which campaigns seen by more than a million people do not give a firm answer [@lewis2015, p. 13].

**Where each is right.** Requiring the four *statements* is cheap and suits every project, even when the answer is "I do not know". Requiring a *percentage* makes sense only when there is a gain in a countable unit, a possible baseline and an effect larger than the noise. Whoever asks for the percentage without asking for the statements gets the worst of both worlds.
:::

## Where ROI should not come in

| Situation | Why it fails | Use |
|---|---|---|
| choosing between projects of different sizes | it does not see the value in money | [aula:vpl] |
| gains spread over many years | it does not see the dates | [aula:payback] and NPV |
| legal obligation | the gain is to comply | cost of the ways of complying |
| research and trials | the gain is information | what will be learned, and how much it costs |
| platform used by many | the gain appears in other people's accounts | cost per use and take-up |
| assessing a person or a team | they do not control the baseline | conversation, with context |

# agora
## Exercises, from warm-up to qualifying examination

::: exercicio 1. What is missing from this slide?
"Virtual assistant: ROI of 300%." You ask and find out: the licence costs 40, the expected gain is 160 over two years, the set-up costs 30 and running it, 10 a year. The slide used only the licence. Redo the sum and list the statements that were missing.
:::

::: solucao
From the slide: $(160-40)/40 = 300\%$. With the full cost, $40+30+20 = 90$, and the ROI is $(160-90)/90 = 78\%$.

All four were missing. The cost base left out 50. The period did not appear. The kind of gain is still unanswered: 160 of what? And nobody said what the two years would be like without the assistant. The 78% still depends on those last two.
:::

::: exercicio 2. How far ROI can go
A system costs 200 to introduce and 30 a year to run, and earns 80 a year. A slide announces "ROI of 250% in the long run". Is that possible? In what year does the project break even, and what is the ROI in five years?
:::

::: solucao
It is not possible. The ceiling is $80/30 - 1 = 167\%$, even if the system lasts for ever. Someone forgot the running cost or added an extra gain.

Break-even comes at $200/(80-30) = 4$ years. In five, the gain is 400 and the cost 350: an ROI of 14%. Between "14% in five years" and "167% at the limit" there is one spreadsheet and two intentions.
:::

::: exercicio 3. The order that changes with the convention
Project X has a benefit of 500 and a cost of 400. Of the 500, 200 is an old licence that is no longer paid. Project Y has a benefit of 300 and a cost of 210, with nothing of that kind. Work out the ROIs under both conventions. Which is better?
:::

::: solucao
With the licence as a benefit, X has an ROI of 25% and Y, 43%. Y wins. With the licence deducted from the cost, X becomes $(300-200)/200 = 50\%$. X wins.

The differences do not change: 100 for X and 90 for Y. If only one can be done, X creates more value, whatever the convention. The answer "it depends on how you classify it" holds for ROI and does not hold for the money.
:::

::: exercicio 4. Hours with and without a use
A tool saves 15 minutes a day for 120 people, on 220 days a year, measured by a log. It costs 150 thousand a year. The supplier multiplies the hours by £60. The company has a use for only 1,320 hours, which replace temporary work at £70 an hour. Compare the two ROIs and write the sentence you would take to the board.
:::

::: solucao
That is $120 \times 0{.}25 \times 220 = 6{,}600$ hours. By the supplier's method, 396 thousand of gain and an ROI of 164%.

With a use, $1{,}320 \times 70 = 92{.}4$ thousand, and the ROI in cash is −38%.

One possible sentence: "The tool frees 6,600 hours a year. Today we have a use for a fifth of them, and at that rate it costs 58 thousand more than it saves. If we decide what to do with the rest by March, the sum may turn. If we do not decide, we will be buying slack, which is also legitimate." The last part matters: slack may be exactly what the team needs, and it deserves to be bought in the open.
:::

::: exercicio 5. Who keeps the gain?
Project M avoids 50 of losses, N avoids 40, and together they avoid 70. Share the credit by the average of the orders. M has already been done. N costs 25. Should it be approved?
:::

::: solucao
The overlap is $50+40-70 = 20$. The credit is 40 for M and 30 for N, and the sum is 70.

With M in place, N adds $70-50 = 20$ and costs 25. Turn it down. Whoever used the average credit, 30, would approve a project that loses 5. Both sums are right, and they answer different questions.
:::

::: exercicio 6. How much deadweight can the project bear?
A project announces an ROI of $R$. Suppose a fraction $d$ of the gain would come anyway. Find the new ROI and the fraction that brings it to zero. Apply it to 17% and to 110%.
:::

::: solucao
With benefit $B$ and cost $C$, $B = (1+R)C$. What remains is $(1-d)B$, and the ROI becomes $(1-d)(1+R) - 1$. It reaches zero at
$$ d^* = \frac{R}{1+R} $$

For 17%, $d^* = 15\%$: if a seventh of the gain came on its own, the project would break even. For 110%, $d^* = 52\%$. Use the formula in a meeting: "this project can bear half of the gain being deadweight. Does anyone here believe it was more?". It is a way of discussing the baseline even when nobody measured it.
:::

::: exercicio 7. Read the working
A 2023 dissertation from the University of Brasília describes a robot that prepares notices about a health allowance at an educational institution. The manual task takes 45 minutes, by one expert's estimate. There are 732 cases, which gives 549 hours. The text states that this is equivalent to a little over 686 working days of 8 hours and to 3.43 full-time people, counting 160 hours a month. The robot was tested on 20 cases and took 42 seconds on each [@silva2023, p. 73-75]. Check the sums and say what is missing for calculating an ROI.
:::

::: solucao
**The sum of the days.** $549/8 = 68{.}6$, and not 686. The footnote on the same page has the right division [@silva2023, p. 74]. A decimal point multiplied the gain by ten in the running text, which is the part people quote. Redoing the division took five seconds.

**The sum of the people.** The 3.43 are people *for one month*. The check is done once a year. Over a year, it is $549/1{,}920 = 0{.}29$ of a person. Both sentences are correct and leave opposite impressions.

**What is missing.** The cost of building and maintaining the robot does not enter the assessment. The manual time comes from one estimate, and the robot's from 20 cases. You need to check whether the two measurements cover the same task, including the exceptions a person would resolve. And nobody said what use the hours would have.

None of this invalidates the work, which is a proof of concept and presents itself as one. The case teaches you to read the working before the conclusion, in any document, with respect for whoever published it openly enough to be checked.
:::

::: exercicio 8. Design the baseline
A network of 60 health centres is going to introduce a reminder system, ten centres a month. The person in charge of health wants to know the ROI at the end of six months. Propose a design that does not deny the system to anyone and say what comparison it allows.
:::

::: solucao
Draw lots for the **order** of entry. Everyone receives the system, and those who have not yet received it serve as a comparison for those who have. In the third month, for example, 30 centres have the system and 30 do not yet, and the difference between the groups does not come from choice.

Record the no-shows at all 60 centres from *before* the first month. Compare the change in each group, and not only the level. In the sixth month, the comparison ends, so the long-term effect remains unanswered. State too that nearby centres may influence each other.

The lottery is often refused with the argument "let us start with the worst". One way out: draw lots within each band. That way the worst have someone to be compared with, and the network does not measure luck as if it were a result.
:::

::: exercicio 9. The shop chosen and the shop drawn by lot
A chain installed cameras in the ten shops with the most losses. Their average fell from 100 to 70. Another ten shops, drawn by lot from the thirty worst and left without cameras, fell from 90 to 78. The camera cost 10 per shop. Work out the ROI both ways. What flaw is left in the second?
:::

::: solucao
By before and after, the gain is 30 and the ROI 200%. By the double comparison, the gain is $30 - 12 = 18$, and the ROI 80%.

One flaw is left. The ten with cameras were the **worst of the worst**, and had more accumulated bad luck than those drawn from thirty. They would go back towards the mean more, even without cameras. In the language of the theorem, $\tau_1 > \tau_0$, and the 18 is still inflated.

The repair was to draw lots for who receives as well. The chain could have chosen the twenty worst and tossed a coin for each pair. The lottery costs nothing, and can only be paid for beforehand.
:::

## The same meeting, with and without the label
The dialogue is invented. Whoever is presenting is not lying in either version.

**Without.** "The return is 110% in three years." "That looks high." "It is conservative, we took out several gains." "Everyone says that." "The supplier showed cases." The decision depends on who speaks better.

**With.** "The return is 17% with every gain, in three years. In cash alone, it is negative." "Then why approve it?" "Because 120 of the 210 are reception hours, and we have a use for two thirds of them: opening the afternoon diary. If the afternoons have not filled up in three months, we stop." "And if no-shows fall on their own?" "One site goes without the system until March, drawn by lot. The project can bear 15% of deadweight." The decision depends on what will be found out.

The second conversation is longer and more uncomfortable for the first five minutes. It also protects whoever is presenting: a year from now, nobody will be able to say that the risk was hidden.

## A case with more than one defensible answer

::: exercicio 10. Rota Verde's contact centre
The haulage company is fictional, and the amounts, in thousands of pounds, were invented. A supplier proposes an artificial intelligence assistant for 90 agents, with an ROI of **320% in three years**. Its sum:

| Gain over three years | Amount | How it was calculated |
|---|---|---|
| time saved | 1,395 | 30 minutes a day, 230 days, £45 an hour |
| sales recovered | 1,200 | callers giving up in the queue fall from 18% to 12% |
| old system that will not be replaced | 1,185 | another supplier's proposal |
| **total** | **3,780** | cost used: 900 of licences |

What you found out:

- Set-up costs 400, training costs 90, and the in-house team will spend 120 a year. None of this is in the proposal.
- The trial was done with two volunteer teams. The 30 minutes come from a questionnaire. The system log shows 12.
- In the month of the trial, callers giving up fell from 18% to 12% in those teams. In the others, without the assistant, they fell from 18% to 15%.
- The replacement of the old system is not in any approved budget.
- Ten hires are approved for next year, at 70 per person per year.
- Two agents said that the assistant suggests wrong answers about dangerous goods. Nobody counted how many.

Make a one-page recommendation, with the label completed.
:::

::: solucao
**Cost base.** $900 + 400 + 90 + 360 = 1{,}750$, almost twice what the proposal uses.

**Time.** With the 12 minutes measured, it is 4,140 hours a year, which would be worth 559 over three years at the supplier's rate. That is a little more than two full-time people. If two of the ten hires are cancelled, the gain in cash is $2 \times 70 \times 3 = 420$. The rest stays in hours.

**Sales.** Half of the fall also happened without the assistant. The gain that can be attributed falls to 600, and is still uncertain: one month, volunteer teams.

**Avoided cost.** With no approved budget, there is no spending to avoid. It is worth zero until someone proves that the replacement would happen.

| Reading | Gain | ROI in three years |
|---|---|---|
| supplier's proposal | 3,780 | 320%, on 900 |
| only what reaches the bank | 1,020 | −42% |
| with all the hours measured | 1,159 | −34% |
| with hours and avoided cost | 2,344 | 34% |

The whole decision depends on the last part, the replacement of the old system, which nobody had noticed.

Defensible answers:

1. **Turn it down on these terms** and ask for a price for 30 seats, with a three-month trial by lottery among teams.
2. **Approve the wider trial** if the technology area confirms that the old system really will have to be replaced. In that case, the right comparison is between the assistant and the replacement, and not between the assistant and nothing.
3. **Contract with payment tied to the result**, in the spirit of the efficiency contract: a physical unit defined, a baseline measured beforehand, a deduction if it does not come. This needs checking with the legal department.

In any of them, **the answers about dangerous goods come before the ROI**. A mistake there is not a cost line. It is a risk to people, and it can veto the project on its own.

Not defensible: taking the average of 320% and −42%; approving because "everyone is using it"; turning it down by saying that the hours are worth nothing; treating what the two agents said as resistance.

**How to mark it.** Two points for each item: redoes the cost base; replaces the time declared with the time measured and gives it a use; takes off what the other teams also improved; questions the avoided cost and notices that it decides the case; proposes a comparison by lottery; puts safety before the sum. Two points are lost for delivering a percentage without saying which reading it belongs to.
:::

## For use on Monday: the completed label
One sheet per project, the same for everyone, delivered *before* the meeting. The example is fictional.

| Field | Example | Question it prevents |
|---|---|---|
| What changes, in a physical unit | 300 fewer no-shows a month | "160 thousand of what?" |
| Period, and why that one | 3 years, the length of the contract | "what if it were five?" |
| Full cost | 180: project 100, running 60, training 20 | "and running it?" |
| Convention | savings go in as gain, never deducted from cost | moving between sides |
| Gain that reaches the bank, with the budget line | 90, income from appointments | "where will I see this?" |
| Gain in hours, with a use | 2,400 hours; 1,600 go to the afternoon shift | hours turning into pounds by themselves |
| Baseline and how it was obtained | site without reminders, measured since March | "would it fall anyway?" |
| Who chose where to test, and how | lottery among the six sites | regression to the mean, volunteers |
| Deadweight the project can bear | 15% of the gain | discussion without a number |
| Who calculated and who gains from the result | project team; reviewed by finance | conflict of interest |
| What was left out, in its own unit | comfort in the waiting room; personal data | what does not fit vanishes |
| When it will be checked, and by whom | October, internal audit | nobody goes back to look |

If only three rows can be completed, choose the baseline, the cost base and the date of the check. The last is the cheapest, and the only one that improves the next labels.

A sentence for receiving someone else's ROI without embarrassment: "I like the number. Shall we complete the label together, so that I can defend it when people ask me?" The lesson teaches the reasoning and does not replace accounting, legal or financial advice on your case.

## A small study you can carry out
**Question.** Do an organisation's business cases carry the four statements? Do those that carry them promise less?

**Method.** Gather 30 to 50 cases, approved and turned down, from the last three years. Two people read each one separately and mark: full cost base, period stated and justified, cash and hours separated, baseline described. Agree beforehand on what counts as "yes".

**Analysis.** Show the proportion for each statement and the agreement between the two readings. Compare the ROI promised by those who made three or four statements with that of those who made none or one. If there was a later check, compare the promised with the obtained as well.

**Threats to validity.** Large projects have better documents and may have a lower ROI for other reasons; separate them by size. Those turned down may have vanished from the archive. A document that states the baseline does not guarantee that the baseline is good.

**Care.** Publish the result without names of areas or people. The object is the form. If it turns into a hunt for culprits, the next labels will all come completed, and none will be true.

# lembrar
## Where the discussion is open

::: aberto Where does the time saved go?
Humlum and Vestergaard see time saved with no effect on pay or hours, and recall that companies may be in the phase in which investment does not yet pay [@humlum2025, p. 16]. The experiment by Becker and colleagues puts the time itself in doubt [@becker2025, p. 1]. **How to investigate:** within an organisation, draw lots for teams that receive the tool *with* an agreed use for the hours and teams that receive it without one, and measure deliveries, overtime and departures. **Threat:** teams without a use may copy the others. **What would change the conclusion:** a similar gain in both groups, a sign that time finds its own use.
:::

::: aberto Does requiring the label improve decisions?
The lesson argues that it does, by reasoning and by analogy with fields that adopted similar rules. We did not find, in this search, a study comparing companies with and without this requirement. The British guide has required the statements for years, and Verify was born in the government that publishes it. **How to investigate:** introduce the label in half of the areas, by lottery, and compare the promised with the obtained a year later. **Threat:** whoever completes it learns to complete it well, which is not the same as forecasting well.
:::

::: aberto How much does sponsorship weigh in technology?
In health, the effect of funding has been measured in thousands of studies [@xie2022]. We did not find, in this search, an equivalent measurement for software return studies. **How to investigate:** build a register of public ROI studies, with who paid, sample size and method, and compare them with independent evaluations of the same kind of product. **Threat:** there are hardly any independent evaluations, and the absence is already a result.
:::

## What would make this lesson change its mind
**"Whoever chooses to use it was already different."** This holds when joining is free. If a system is compulsory for everyone on the same day, the selection vanishes, and the problem becomes separating its effect from whatever else changed that month.

**"Hours are not money."** In places where work is paid by the hour, with flexible shifts, an hour saved becomes a lower expense in the same week. The distance between the steps depends on the employment contract.

**"Distrust the supplier's study."** If a comparison appears between commissioned and independent studies, on the same product, with similar results, the distrust should fall by the same measure.

**"Wellness programmes do not pay for themselves."** Two large experiments, in one country, with up to thirty months. An effect that takes ten years to appear would not be seen.

## If you keep three sentences
1. Every ROI tells a story about what would have happened without the project. Ask to hear it.
2. An hour saved becomes money only when someone gives it a use.
3. If the percentage changes when you move an amount to the other side, look at the difference in money: it does not change.

The cost of doing has been the subject so far. The cost of not doing is still missing. In [aula:atrasocusto] you see what happens to value while the decision waits.
