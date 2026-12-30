# ideia
## Four numbers share a currency and answer different questions
The first pass separated forecast, budget and anomaly. A fourth number is missing, one that disguises itself as the other three: the **target**. All four appear on the same spreadsheet, in the same currency, and that is why they get mixed up.

::: definicao Forecast, budget, target and anomaly, in this lesson
A **forecast** is the distribution of future spending, given what is known today. It changes with every fact.
A **budget** is permission to spend up to an amount, over a period, for a purpose. It changes by decision of someone with the authority.
A **target** is the amount somebody commits to pursue. It changes by agreement.
An **anomaly** is an observation that is unlikely under the forecast that held **before** it was seen.
:::

The definition of anomaly has a consequence the word hides. There is no anomaly without a forecast. Anyone who says "this day looks strange" already has an expected value in mind, even if it was never written down. The 95 on Saturday only became visible when Caíque wrote 41 next to it. Improving the alert and improving the forecast are therefore the same job.

The FinOps Foundation's public repository describes forecasting as the practice of estimating future spending from history and plans, and admits that no single method fits every situation [@fofprevisao]. It separates two routes. A **trend-based** forecast looks at past spending. A **driver-based** forecast looks at what causes the spending: orders, users, files. The text warns that the first cannot see what has not happened yet, such as a launch. The second can, and it swaps doubt about spending for doubt about orders.

## One budget does three jobs, and they fight
Why do conversations about budgets turn sour? Because we ask one number to do three things.

| Job | What it asks of the number | What happens if it rules alone |
|---|---|---|
| planning | the best estimate, with no polish | the number moves every month, and nobody can commit to anything |
| authorising | a stable limit | spending that makes sense in August waits for January |
| assessing people | a target that is hard and possible | whoever estimates starts to negotiate instead |

The first two rows live together with some friction. The third poisons the others. If your bonus depends on staying below the number, you have a reason to ask for a high one. Michael Jensen took this idea to its limit in 2003. For him, paying people by their distance from the budget teaches them to lie twice: when setting the target and when meeting it [@jensen2003, p. 379-380]. His remedy is surprising. He does not tell us to abolish the budget. He tells us to take it out of the pay formula, so that it can go back to planning [@jensen2003, p. 386].

Another tradition went further. The movement called *Beyond Budgeting*, led by Jeremy Hope and Robin Fraser, argues for giving up the annual budget as an instrument of control. The Brazilian scholar Fábio Frezatti set that proposal against the classic authors and suggested that it is a new cycle, one that recovers old qualitative aspects of budgeting. If those were respected, they would not need a new label [@frezatti2005].

And what do companies do? Theresa Libby and Murray Lindsay asked 558 finance professionals in Canada and the United States. In 79% of the companies, the budget was used for control. Among those, 94% did not intend to abandon it [@libby2010, p. 60]. It is less rigid than the critics assume: close to half revise it during the year [@libby2010, p. 62]. Read this with a serious caveat. Replies came from 13.6% of those invited in Canada and 1.5% in the United States [@libby2010, p. 58]. People who look after budgets have more reason to answer a survey about budgets, and more reason to defend them.

For the cloud, the fight has a cheap way out: **three rows on the spreadsheet, with three owners**. The forecast belongs to whoever knows the system. The budget belongs to whoever answers for the money. The target, if there is one, is agreed between the two and never replaces the first.

```svg alt="Three horizontal lines over seven months: the forecast rises and falls, the budget is a straight line with one step, and the target goes down in stages" legenda="The blue line corrects itself with the facts. The yellow one only moves at the step, when somebody decides. The green one is an agreement. The common mistake is to erase the blue when it passes the yellow."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M30.0 92.0L258.0 92.0L258.0 50.0L372.0 50.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M30.0 150.0L144.0 150.0L144.0 166.0L258.0 166.0L258.0 180.0L372.0 180.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="3 5"/><path d="M30.0 112.0L87.0 104.0L144.0 118.0L201.0 84.0L258.0 60.0L315.0 52.0L372.0 56.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="4s" repeatCount="indefinite" path="M30 112L87 104L144 118L201 84L258 60L315 52L372 56"/></circle><text x="252" y="34" font-size="15" text-anchor="end" fill="#facc15">someone decided</text><path d="M256 38L258 48" stroke="#facc15" stroke-width="2"/><text x="30" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">Jan</text><text x="87" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">Feb</text><text x="144" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">Mar</text><text x="201" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">Apr</text><text x="258" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">May</text><text x="315" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><text x="372" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">Jul</text><path d="M30.0 227.0L70.0 227.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="80" y="232" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">forecast</text><text x="180" y="232" font-size="15" text-anchor="start" fill="#e6edf3">changes with the facts</text><path d="M30.0 251.0L70.0 251.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><text x="80" y="256" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">budget</text><text x="180" y="256" font-size="15" text-anchor="start" fill="#e6edf3">changes with a decision</text><path d="M30.0 275.0L70.0 275.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="3 5"/><text x="80" y="280" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">target</text><text x="180" y="280" font-size="15" text-anchor="start" fill="#e6edf3">changes with an agreement</text></svg>
```

## What the cloud changed in the old problem
Company budgets were born for spending that someone approves beforehand: a building, a machine, a new post. Permission came first, and spending followed. In the cloud, spending happens when a program switches a resource on, and permission is checked when the bill arrives. The order was reversed.

Three properties come from that reversal.

**Spending follows use.** A fixed budget for a variable cost is wrong by construction. If sales go up by 30%, the cost of serving those sales goes up too, and the "overrun" is part of the success. Management accounting answers with the **flexible budget**: instead of an amount, a rule is approved, like the one in the first-pass challenge, 800 fixed plus 0.02 per order.

**The data arrives late.** AWS documentation says that budget information is updated up to three times a day, usually 8 to 12 hours after the previous update [@awsbudgets]. The Azure page speaks of data available 8 to 24 hours later, with budgets evaluated every 24 [@azurebudgets]. I read both on 28 December 2026. Nobody sees the bill in real time. Almost always, you are seeing yesterday.

**The limit does not limit.** The word "budget" suggests a door that closes. In Azure, when the threshold is passed, a notification goes out, resources are not affected and consumption continues [@azurebudgets]. In Google Cloud, the page warns that an alerts-only budget cuts neither use nor charges; for some services there is a separate type, with a cap [@gcpbudgets]. It is worth checking this with your supplier today, before you need it.

## Neighbours that answer other questions
| If the question is | The place is |
|---|---|
| whose spending is this? | [aula:alocar] |
| did the bill rise because we sold more or because we wasted more? | [aula:unitario] and the split in [aula:finops] |
| when will this work finish? | [aula:previsao] |
| how do I state a range with a chance? | [aula:faixa] |
| does the investment pay off in five years? | [aula:caso] and [aula:premissas] |
| who checks the alerts every week? | [aula:operarcusto] |
| how much did I save? | [aula:antifinops] |

This lesson keeps the middle: saying how much something should cost, noticing early when it did not, and deciding whether to change the system, the forecast or the budget.

# imagine
## What the pasty stall knows without a spreadsheet
**Where it gets things right.** Whoever makes the dough does not ask "how many do I sell a day?". They ask "what day is it tomorrow?". The right comparison comes before the sum. It is the same gesture as Caíque's rule, and almost every bad alert is born from skipping that question.

**Where it misleads.** The stall sees the queue. By ten on a strange Tuesday morning, everyone knows it is strange. In the cloud, spending makes no noise and takes up no pavement. Saturday's queue was there with nobody to look at it, and the news arrived on Monday.

**What it hides.** Leftover dough goes in the bin the same day, and the error ends there. A forgotten server costs money today, tomorrow and after that. The stall's loss is the size of the error. The cloud's loss is the size **times the time until somebody notices**. That is why, in this lesson, a small, long gap gets as much attention as a spike.

# preveja
## The average of 83 is the right answer to a question nobody asked
It is worth asking what the overall average is for. It answers how much the shop spends in fourteen days: 83 times 14 gives the total, with some rounding. For the month's cash, that is useful. For telling whether a Saturday is normal, it is useless, because no Saturday takes part in it alone.

The same mistake attacks the monthly projection. The most used sum is the run rate: add what has been spent, divide by the days gone by and multiply by the days in the month. See what it says for Cashew, in a 30-day month, with weekdays at 100 and weekend days at 40, with no problem going on at all.

| Sum done after | Month starting on Monday, projection | True total | Month starting on Saturday, projection | True total |
|---|---|---|---|---|
| 2 days | 3,000 | 2,520 | 1,200 | 2,400 |
| 5 days | 3,000 | 2,520 | 2,280 | 2,400 |
| 10 days | 2,640 | 2,520 | 2,280 | 2,400 |
| 14 days | 2,486 | 2,520 | 2,486 | 2,400 |

On day 2 of a month that starts on a Saturday, the projection shows half of what is coming. In one that starts on a Monday, it alarms you with 19% too much. Nothing changed at the shop. The repair fits in a sentence: **project weekdays from weekdays and weekends from weekends**. With 100 and 40 estimated separately, the total comes out right from the first week.

```svg alt="Two projection lines over the days of the month: one starts at 3,000 and falls, the other starts at 1,200 and rises; both come close to the true total only after two weeks" legenda="The falling line is the month that starts on a Monday. The rising one starts on a Saturday. The dotted lines are the true totals. In the first weeks, the projection measures the calendar, not the spending."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M44.0 102.5L380.0 102.5" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="2 6"/><path d="M44.0 111.8L380.0 111.8" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="2 6"/><path d="M44.0 65.5L55.6 65.5L67.2 65.5L78.8 65.5L90.3 65.5L101.9 88.6L113.5 105.2L125.1 100.2L136.7 96.4L148.3 93.3L159.9 90.7L171.4 88.6L183.0 97.6L194.6 105.2L206.2 102.5L217.8 100.2L229.4 98.2L241.0 96.4L252.6 94.7L264.1 100.2L275.7 105.2L287.3 103.4L298.9 101.7L310.5 100.2L322.1 98.8L333.7 97.6L345.2 101.5L356.8 105.2L368.4 103.8L380.0 102.5" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M44.0 204.5L55.6 204.5L67.2 158.2L78.8 135.0L90.3 121.1L101.9 111.8L113.5 105.2L125.1 117.6L136.7 127.3L148.3 121.1L159.9 116.0L171.4 111.8L183.0 108.3L194.6 105.2L206.2 111.8L217.8 117.6L229.4 114.5L241.0 111.8L252.6 109.4L264.1 107.2L275.7 105.2L287.3 109.7L298.9 113.8L310.5 111.8L322.1 110.0L333.7 108.3L345.2 106.7L356.8 105.2L368.4 108.6L380.0 111.8" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="8 4"/><text x="50" y="54" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">3,000</text><text x="66" y="222" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1,200</text><text x="196" y="58" font-size="15" text-anchor="start" fill="#fb8b8b">starts on a Monday</text><text x="110" y="176" font-size="15" text-anchor="start" fill="#6aaeff">starts on a Saturday</text><text x="44.0" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="113.51724137931035" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="194.6206896551724" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="275.7241379310345" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="380.0" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="212" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">days of the month gone by</text></svg>
```

## The hand that corrects the forecast helps less than it thinks
Anyone handed a ready-made forecast feels the urge to touch it. Robert Fildes, Paul Goodwin and colleagues studied that gesture in four companies, with more than 60,000 demand forecasts [@fildes2009]. In a short version for practitioners, of which I read excerpts, Fildes and Goodwin sum up four findings:

- **large** adjustments tended to improve the forecast, because they demand a strong reason;
- **small** adjustments hardly helped, and sometimes made it worse;
- **downward** adjustments helped more than upward ones, which carried optimism;
- outside retail, more than a third of upward adjustments went in the wrong direction.

These are forecasts of product sales, not of cloud cost. The optimism of people who sell pushes the number up. With cost, wishing may push it down: "this month will be better". The direction of the bias may be reversed. That part is this lesson's hypothesis, and you can test it with your own records.

One rule follows without depending on the direction. **Only adjust when there is a new fact with a name, a date and a size.** "Load test on Friday, about 30" is an adjustment. "Looked high, took 3 off" is noise with a signature.

## We tell stories about what is only variation
Cashew has weekdays from 97 to 103. Look at the sequence for a minute and a story appears: Tuesday fell because the promotion ended, Monday rose because the report ran. Perhaps. Perhaps the shop also has a variation of two or three a day that needs no reason.

The first pass showed the price of that confusion with the limit of 2, which produced two alerts for differences of 2.5. The next section works out how many alerts of that kind a rule produces each week **when nothing is wrong**. It is the sum almost no team does before choosing the number.

# rodar
## How many alerts appear when nothing is wrong
Caíque chose 20. You can find out whether that is a lot or a little without waiting a month. The numbers are on the sheet.

1. **Measure the variation of an ordinary day.** Compare each day of the first week with the same day of the second. The differences are 3, −3, 3, −1, −2, 2 and 2. Square them, take the mean and the root: 2.39.
2. **Divide by the square root of two.** Each difference mixes the variation of two days. That leaves 1.69 a day, the standard deviation of the noise.
3. **Add the doubt about what is expected.** The expected value is the average of two days, and it trembles too. The gap between a new day and that average is $1.69 \times \sqrt{1 + 1/2} = 2.07$.

The third step is often forgotten. Two weeks of history make the ruler tremble 22% more than a perfect one would. With eight weeks, the excess falls to 6%.

Now the question. If the variation follows the bell curve, how often does a normal day pass each limit?

| Limit | False alerts | In one sentence |
|---|---|---|
| 2 | 2.3 a week | someone explains noise every few days |
| 4 | 1 every 19 days | tolerable for a single series |
| 5 | 1 every 64 days | five or six a year |
| 6 | 1 every 267 days | almost every alert has a story |
| 20 | none expected | speaks only when something large happens |

The choice of 20 is very far from the noise. It was not made to separate normal from abnormal. It was made to separate what deserves a person's time from what does not. Those are two different criteria, and we return to the second in "Line by line".

The table has a limit of its own. The 1.69 came from seven differences, and with so few of them the deviation itself has a typical error of about 27%. And real spending has spikes more often than the bell curve predicts. Treat the false alerts in the table as the minimum.

## One alert per series becomes a siren when there are many
Cashew watches one series. A medium-sized company watches hundreds: each service, in each account. At 1 false alert every 64 days per series, 200 series produce three a day. The limit did not change. What changed is how many times the question is asked.

We still need to know how many alerts are true. Suppose a real problem happens on 1 day in 50 per series, and that the rule catches 95% of them. Both numbers are made up. Out of every 100 alerts, how many are real?

$$ P(\text{real} \mid \text{alert}) = \frac{0.02 \times 0.95}{0.02 \times 0.95 + 0.98 \times f} $$

Here $f$ is the chance that a normal day sets off the alert. With a limit of 2, the answer is 5 in 100. With 4, it is 27. With 5, 55. With 6, 84.

Notice what did **not** move in the sum: the quality of the detector. It catches 95% in all four cases. What separates a useful alert from a useless one is the rarity of the problem combined with the noise. Stefan Axelsson showed this for the detection of computer intrusions in 1999. In a system with a million records a day and one or two intrusions, the false alarm rate, and not the hit rate, is what limits how useful the detector can be [@axelsson1999]. People who sell detection tend to advertise the other rate.

```svg alt="Four rows of twenty dots. At limit 2, one is filled. At limit 4, five. At limit 5, eleven. At limit 6, seventeen" legenda="Each row is 20 alerts. Filled: there was a problem. Empty: an ordinary day. The detector catches 95% of the problems in all four rows. What changes is the limit."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">20 alerts in each row</text><text x="14" y="65" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limit 2</text><circle cx="98.0" cy="60" r="5" fill="#34d399"/><circle cx="110.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="123.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="135.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="148.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="161.0" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="173.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="186.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="198.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="211.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="224.0" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="236.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="249.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="261.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="274.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="287.0" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="299.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="312.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="65" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">1</text><text x="14" y="113" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limit 4</text><circle cx="98.0" cy="108" r="5" fill="#34d399"/><circle cx="110.6" cy="108" r="5" fill="#34d399"/><circle cx="123.2" cy="108" r="5" fill="#34d399"/><circle cx="135.8" cy="108" r="5" fill="#34d399"/><circle cx="148.4" cy="108" r="5" fill="#34d399"/><circle cx="161.0" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="173.6" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="186.2" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="198.8" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="211.4" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="224.0" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="236.6" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="249.2" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="261.8" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="274.4" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="287.0" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="299.6" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="312.2" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="113" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">5</text><text x="14" y="161" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limit 5</text><circle cx="98.0" cy="156" r="5" fill="#34d399"/><circle cx="110.6" cy="156" r="5" fill="#34d399"/><circle cx="123.2" cy="156" r="5" fill="#34d399"/><circle cx="135.8" cy="156" r="5" fill="#34d399"/><circle cx="148.4" cy="156" r="5" fill="#34d399"/><circle cx="161.0" cy="156" r="5" fill="#34d399"/><circle cx="173.6" cy="156" r="5" fill="#34d399"/><circle cx="186.2" cy="156" r="5" fill="#34d399"/><circle cx="198.8" cy="156" r="5" fill="#34d399"/><circle cx="211.4" cy="156" r="5" fill="#34d399"/><circle cx="224.0" cy="156" r="5" fill="#34d399"/><circle cx="236.6" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="249.2" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="261.8" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="274.4" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="287.0" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="299.6" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="312.2" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="161" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">11</text><text x="14" y="209" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limit 6</text><circle cx="98.0" cy="204" r="5" fill="#34d399"/><circle cx="110.6" cy="204" r="5" fill="#34d399"/><circle cx="123.2" cy="204" r="5" fill="#34d399"/><circle cx="135.8" cy="204" r="5" fill="#34d399"/><circle cx="148.4" cy="204" r="5" fill="#34d399"/><circle cx="161.0" cy="204" r="5" fill="#34d399"/><circle cx="173.6" cy="204" r="5" fill="#34d399"/><circle cx="186.2" cy="204" r="5" fill="#34d399"/><circle cx="198.8" cy="204" r="5" fill="#34d399"/><circle cx="211.4" cy="204" r="5" fill="#34d399"/><circle cx="224.0" cy="204" r="5" fill="#34d399"/><circle cx="236.6" cy="204" r="5" fill="#34d399"/><circle cx="249.2" cy="204" r="5" fill="#34d399"/><circle cx="261.8" cy="204" r="5" fill="#34d399"/><circle cx="274.4" cy="204" r="5" fill="#34d399"/><circle cx="287.0" cy="204" r="5" fill="#34d399"/><circle cx="299.6" cy="204" r="5" fill="#34d399"/><circle cx="312.2" cy="204" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="204" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="204" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="209" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">17</text><circle cx="24" cy="245" r="6" fill="#34d399"/><text x="38" y="250" font-size="15" text-anchor="start" fill="#e6edf3">a real problem</text><circle cx="222" cy="245" r="6" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="236" y="250" font-size="15" text-anchor="start" fill="#e6edf3">an ordinary day</text></svg>
```

## The slow rise passes under the rule, and it can be proved
The decision table in the first pass warned that a rise of 1 a day never reaches 20. Why never? The ruler climbs along with the spending.

::: teorema The ruler that keeps up
If spending grows by $g$ a day, steadily, and the expected value is the average of the same day in the previous $k$ weeks, the gap between the day and what is expected settles at $\dfrac{7g(k+1)}{2}$.
:::

::: demonstracao
Once the adaptation period is over, spending on the same day $j$ weeks earlier is lower by $7gj$. The mean of those differences, for $j$ from 1 to $k$, is $\frac{7g}{k}(1 + 2 + \dots + k) = \frac{7g}{k}\cdot\frac{k(k+1)}{2} = \frac{7g(k+1)}{2}$. The value does not depend on the day. It stops growing.
:::

With two weeks of history, the gap settles at $10.5\,g$. The rule of 20 only sees rises above 1.9 a day. A rise of 1 a day adds 365 to **daily** spending in a year, more than three times what the shop spends on a Monday, without a single alert.

The repair comes from industrial process control. Instead of looking at one day at a time, **accumulate the excesses**. Each day, add what went over the expected value, take away a small allowance and do not let the sum go negative. When it passes a limit, send the alert. The NIST statistics handbook calls this a cumulative sum chart, or CUSUM, and describes it as more efficient than the ordinary chart at finding small shifts of the mean [@nistcusum].

The program compares the two rules. The reference for the sum is **fixed**: the agreed pattern, and not the last few weeks.

```python rodar
WEEK = [100, 100, 100, 100, 100, 40, 40]


def spend(day, rise):
    """Normal until day 13; then rises a little each day."""
    return WEEK[day % 7] + rise * max(0, day - 13)


def by_week(rise, limit=20):
    for day in range(14, 104):
        before = spend(day - 7, rise) + spend(day - 14, rise)
        if spend(day, rise) - before / 2 > limit:
            return day - 13
    return "never"


def by_sum(rise, slack=2, limit=20):
    total = 0
    for day in range(14, 104):
        excess = spend(day, rise) - WEEK[day % 7]
        total = max(0, total + excess - slack)
        if total > limit:
            return day - 13
    return "never"


for rise in (0.2, 0.5, 1, 2, 4):
    a, b = by_week(rise), by_sum(rise)
    print(f"up {rise} a day: week {a}, sum {b}")
```

Each line says how many days the rule took to send an alert. The weekly comparison only wakes up when the rise is 2 or more a day. The running sum catches 1 a day in eight days, and 0.2 a day in a little over three weeks. Change `slack` and `limit` to feel the trade: a smaller allowance catches things earlier and complains more.

```svg alt="Two curves after spending starts to rise by 1 a day. The dashed one climbs to 10.5 and goes flat, below the limit of 20. The solid one crosses the limit on day 8 and shoots up" legenda="Spending rising by 1 a day. The dashed line compares with previous weeks and settles. The solid one accumulates the excess over a fixed pattern and crosses the limit on day 8."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M50.0 158.0L368.0 158.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="9 5"/><text x="366" y="150.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">limit: 20</text><path d="M50 216.0H368" stroke="#64748b" stroke-width="2"/><path d="M50.0 216.0L60.6 213.1L71.2 210.2L81.8 207.3L92.4 204.4L103.0 201.5L113.6 198.6L124.2 195.7L134.8 194.2L145.4 192.8L156.0 191.3L166.6 189.9L177.2 188.4L187.8 187.0L198.4 185.6L209.0 185.6L219.6 185.6L230.2 185.6L240.8 185.6L251.4 185.6L262.0 185.6L272.6 185.6L283.2 185.6L293.8 185.6L304.4 185.6L315.0 185.6L325.6 185.6L336.2 185.6L346.8 185.6L357.4 185.6L368.0 185.6" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="7 5"/><path d="M50.0 216.0L60.6 216.0L71.2 216.0L81.8 213.1L92.4 207.3L103.0 198.6L113.6 187.0L124.2 172.5L134.8 155.1L145.4 134.8L156.0 111.6L166.6 85.5L177.2 59.4" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="134.8" cy="155.1" r="7" fill="#34d399" stroke="#e6edf3" stroke-width="2"/><text x="206" y="56" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">running sum:</text><text x="206" y="76" font-size="15" text-anchor="start" fill="#34d399">alerts on day 8</text><text x="268" y="207" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">weekly comparison: never</text><text x="50.0" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="124.2" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="198.4" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="272.6" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="346.8" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">28</text><text x="208" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">days since the rise began</text></svg>
```

The fixed reference has a price. When the shop grows on purpose, somebody has to update the pattern, or the sum shouts for ever. This is an advantage dressed as a nuisance: **updating what is expected becomes an act with a date and an author**, instead of happening by itself inside the average.

Use both. The weekly comparison catches the shock. The sum catches the habit.

## Some month goes over the limit, and the year fits comfortably
Suppose the monthly forecast is 1,800 and the typical error has a deviation of 8%, or 144. The budget is 1,900. What is the chance that a month goes over?

The room is 100, or 0.69 of a deviation. The chance is 24%. That looks acceptable. Now look at the year, with independent months:

| Question | Chance |
|---|---|
| does this month pass 1,900? | 24% |
| does **any** of the twelve months pass 1,900? | 97% |
| does the **year** pass 22,800, which is 12 × 1,900? | 0.8% |

A monthly budget that does not communicate between months produces an almost certain "overrun" inside a year that almost certainly fits. The crisis meeting in March and the celebration in December are about the same money. The cause is arithmetic: over twelve months the budget grows twelve times, and the deviation grows by $\sqrt{12}$, close to three and a half.

Independence is the assumption that helps most, and it deserves suspicion. If the error comes from a new customer who stayed, it repeats in every month. At the extreme where the errors move as one, the year also goes over with a 24% chance. So the useful question after an overrun is: **does this come back next month?** If it does not, the year absorbs it. If it does, multiply by the months that are left and take it to a decision now.

## Adding forecasts cancels luck and does not cancel a shared mistake
Twenty-five teams forecast their own spending, all of the same size, each with a typical error of 20%. What is the error of the total?

If the errors are unrelated, they partly cancel, and the total is off by 4%. If there is a common cause, correlation enters the sum: with $n$ teams and correlation $\rho$, the error of the total is $20\%\times\sqrt{(1+(n-1)\rho)/n}$.

| Correlation between the errors | Error of the total with 25 teams | With infinitely many teams |
|---|---|---|
| 0 | 4.0% | 0% |
| 0.3 | 11.5% | 11.0% |
| 1 | 20.0% | 20.0% |

Read the last column. With a correlation of 0.3, joining a thousand teams does not bring the error below 11%. There is a floor, and it is made of what everybody misses together: the exchange rate, a price rise, the campaign nobody mentioned to engineering.

This has two consequences for the routine. The board sees a well-behaved total and concludes that the teams forecast well, when each is off by 20%. And effort spent improving the forecast of the total pays more in the common causes, which are few and have owners, than in each team's detail.

# linhas
## Line 1: the right limit depends on when someone will look
"Alert when it is more than 20 away" treats every day the same. Is that worth it? Interrupting a person costs something. Waiting costs something too: the gap carries on until the next time anyone looks at the bill. Compare the two.

::: teorema When it is worth interrupting
Interrupting costs $c$. Today's gap is $x$ a day. Without an alert, someone would notice it in $T$ days. The chance that the gap is a problem that can be stopped is $p$. Interrupting costs less, on average, when
$$ x > \frac{c}{p\,T} $$
:::

::: demonstracao
With the alert, you spend $c$. Without it, you lose on average $p \times x \times T$: the problem exists with chance $p$, costs $x$ a day and lasts $T$ days. The alert pays when $c < p\,x\,T$. Divide by $pT$.
:::

The limit falls as $T$ grows. Put in made-up numbers: an interruption costs 40, and half of the gaps are real problems. From Monday to Thursday, someone opens the dashboard the next day, and $T = 1$. The limit is 80. On Saturday, the next person arrives on Monday, $T = 2$, and the limit is 40. Over a four-day holiday, it is 20.

Compare that with what many teams do: they silence weekend alerts, because "nobody is working". That was Renata's plan. The sum says the opposite. **An alert is worth more when nobody is looking.** Saturday's 54 passes the limit of 40. Friday's 32, on a day with people at the dashboard, would not pass 80.

There is a human condition hidden in $c$. Waking someone at three in the morning costs more than a message at ten, and it costs that person, not the spreadsheet. If the gap is 54, the message can wait for breakfast. The phone is for what cannot wait. And if nobody with the power to switch the resource off is available at that hour, $p$ is zero, and the alert produces nothing but distress.

## Before looking for the gap, choose which cost to look at
The sheet says "daily cost". It sounds like one thing. The AWS documentation lists several: with or without discounts, with or without credits, and one that changes everything for whoever watches day by day, the **amortised** cost [@awscustos].

Suppose the shop pays 3,650 up front for a year of discount. In the cash view, there is a spike of 3,650 on one day and zero on the others. In the amortised view, it is 10 a day all year. A detector that looks at the first shouts on the day of purchase and then spends a year finding the servers cheap. One that looks at the second sees nothing strange, and it is right: the service used is the same.

| Question | View that answers |
|---|---|
| did the system change its behaviour? | amortised |
| how much leaves the bank account this month? | cash |
| will the annual budget hold? | the one it was written in |

The third row is where most mistakes happen. A budget approved in cash and followed in amortised terms produces gaps that do not exist, and someone spends an afternoon explaining the difference between two definitions. There is also a small, real trap: in the daily amortised view, the **unused** part of reservations appears in full on the first day of the month [@awscustos]. Anyone comparing the first of the month with ordinary days finds one anomaly a month, always the same one. Write at the top of the dashboard which cost it shows.

## Lines 2 and 3: how many weeks make a "normal"
Cashew uses two. More weeks tremble less, as the sum in the previous part showed. More weeks also mix in a shop that no longer exists. The balance depends on the speed of change, and there are three practical signs.

- **The calendar has more than one clock.** There is the rhythm of the week, that of the month (closing, payroll, reports on the 1st) and that of the year. An average by day of the week knows nothing about the 1st. If your company runs a heavy process at month end, compare month end with month end.
- **A holiday is a day from another week.** A bank holiday Tuesday behaves like a Sunday, or like nothing you have seen. Mark it and take it out of the history. Otherwise it produces one false alert now and another, upside down, in the weeks when it serves as a comparison.
- **The beginning is blind.** AWS detection asks for ten days of history before it can assess a newly subscribed service [@awsanomalia]. That is precisely when nobody knows how to configure it. For the new service, the protection is different: an agreed cap and a person who looks every day for two weeks.

When the supplier's tool makes the forecast, read what kind of promise it makes. The one in Cost Explorer comes with an 80% interval, and it does not appear when there is too little data for that [@awsprevisao]. An 80% interval is wrong one month in five **when it is right**. Anyone who treats the upper edge as the most that can happen will be surprised two or three times a year.

## Line 4: mean, median and percentage choose different forecasts
The line said that 83 describes no day at all. The problem has a deeper layer. Asking for "the best forecast in one number" has no answer until someone says **best by which score**. The program shows this with five months of spending, one of them with a campaign. For each score, it looks for the single number that loses the fewest points.

```python rodar
months = [70, 90, 100, 110, 230]


def absolute(forecast, actual):
    return abs(actual - forecast)


def squared(forecast, actual):
    return (actual - forecast) ** 2


def percentage(forecast, actual):
    return abs(actual - forecast) / actual


def best(score):
    def total(forecast):
        return sum(score(forecast, actual) for actual in months)

    return min(range(50, 251), key=total)


print("true total:", sum(months))
for score in (percentage, absolute, squared):
    number = best(score)
    print(f"{score.__name__}: forecast {number}, total {5 * number}")
```

All three answers are correct, each for its own score. Someone judged by percentage error learns to forecast 90. Someone judged by the size of the error forecasts 100. Someone judged by the square forecasts 120. Look at the last column: **only the third adds up to 600**, which is the money that left.

::: teorema Means add up; medians do not
The number that minimises mean squared error is the mean of the distribution, and the mean of a sum is the sum of the means. The number that minimises mean absolute error is the median, and the median of a sum can differ from the sum of the medians.
:::

::: demonstracao
Differentiate $E[(X-f)^2]$ with respect to $f$ and set it to zero: $-2(E[X]-f) = 0$, so $f = E[X]$. Expectation is linear, and the first part is done.
For absolute error, the derivative of $E|X-f|$ in $f$ is $P(X<f) - P(X>f)$, which vanishes when half of the chance lies on each side: the median. The program gives the counterexample for the sum: five medians of 100 add up to 500, and the five months added up to 600.
:::

The downward lean of the percentage has a cause you can see with two months. Suppose spending will be 50 or 150, with equal chance. Forecasting 100 is off by 50 in both cases. As a percentage of the actual value, that is 100% in the cheap month and 33% in the dear one: a mean of 67%. Forecasting 50 is off by 0% and 67%: a mean of 33%. The score improves by half, and the budget falls short by half. Rob Hyndman and Anne Koehler record that percentages weigh errors on one side more than on the other, and point to a more serious failing: near zero, they explode [@hyndman2006]. They propose dividing the error by the error of the naive forecast, the one that repeats the last value. Going above 1 means losing to someone who did no sums at all.

For the routine, this becomes a table of four rows.

| Use of the number | What to ask for | Score that matches |
|---|---|---|
| adding teams and months in the budget | the mean | squared error, and the bias |
| comparing quality between teams of different sizes | the mean | error over that of the naive forecast |
| warning that something is strange | the day's expected value and its deviation | useful alerts per alert sent |
| setting a cap | a high point of the distribution | how many times it was passed |

## Line 5: today's gap poisons tomorrow's expectation
"It stays out of the history, so as not to hide its own gap." And the following week? If Friday's 130 enters the history, what is expected of next Friday will be $(97 + 130)/2 = 113.5$. Two kinds of damage arrive together. Another Friday of 130 would be 16.5 above the expected value and would **not** set off an alert. A normal Friday, of 98, would be 15.5 below, and with a tighter limit it would look like a saving.

There are two repairs. The first is Caíque's: mark the day as planned and take it out. The second serves when nobody marked it: replace the mean with the **median** of three or more weeks. With 97, 99 and 130, the mean is 109 and the median is 99. One strange day does not move it.

Removing days calls for a record. The list of removed days, with reason and name, is what stops somebody from cleaning out the bad months until the forecast looks good. The same temptation appears in a team's history, and [aula:previsao] measures what it costs.

## The challenge, one step further: 50 unexplained may be 160 hidden
The challenge split 350 into 300 from volume and 50 unexplained. The answer is reassuring: 50 is little. Open up the 0.02 per order and see what it hides. Suppose the forecast used 4 machine hours per thousand orders, at 5 an hour. In the month, it was 4.5 hours per thousand, and a supplier's promotion lowered the hour to about 4.62. The numbers are made up.

| Effect | Sum | Value |
|---|---|---|
| more use per order, at the forecast price | 65 × 0.5 × 5 | +162.50 |
| lower price, on the use that happened | 65 × 4.5 × (4.615 − 5) | −112.50 |
| **what showed** | | **+50.00** |

The system became 12.5% hungrier, and a temporary discount covered two thirds of it. When the promotion ends, the whole hole appears. **A small residue does not prove that nothing happened.** It proves that the effects cancelled out, and that can be coincidence.

The order of the sum matters. Measuring use at the forecast price and price at the actual use is an old convention of cost accounting. Swapping the order changes both parts and does not change the total. Choose one, write down which and do not switch halfway through the year. The split that does not depend on order is in [aula:finops], and the choice of unit is in [aula:unitario].

## Building the rule of 800 plus 0.02 in five steps
The rule in the challenge came ready-made. Where does it come from in real life?

1. **Choose the driver by cause, not by correlation.** Orders make machines work. The number of employees also rises along with spending, and does not cause it. Ask: if the driver doubled tomorrow, would spending double?
2. **Gather pairs of months.** Twelve pairs of orders and spending, with amortised spending. Mark the months with a change of price or of architecture.
3. **Draw before you calculate.** If the points form a straight line, carry on. If they form a staircase, cost grows in steps, and the rule has to say where the next one is. If they form a knee, something is saturated.
4. **Separate the fixed part with a question, and check it with the line.** "What would we pay in a month with no orders?" If the line says 800 and the team says 300, there is spending nobody has linked to anything.
5. **Keep two months out.** Forecast them with the rule. The error in those two is the only one you show the board.

Two limits. The line only holds in the region where there is data: with a history of 30,000 to 60,000 orders, a forecast for 200,000 is an opinion. And the driver has to be forecast too. If orders are off by 20% and variable spending is 60% of the total, the spending forecast inherits an error of 12% before making any of its own. Often the missing conversation is not with engineering. It is with whoever forecasts sales.

## How much to authorise: the budget is a chosen point of the forecast
With a forecast of 1,800 and a deviation of 144, what amount should be approved? Both errors have a price. Authorising too little costs extra requests, an emergency meeting, perhaps a degraded system. Authorising too much ties up money another area would use.

If falling short costs $a$ per unit of money and having too much costs $b$, the amount that costs least on average is the one the forecast stays within with chance $a/(a+b)$. It is the same rule as for a promised deadline, and the proof is in [aula:previsao].

| Falling short hurts, compared with excess | Chance to cover | Budget |
|---|---|---|
| the same | 50% | 1,800 |
| 3 times more | 75% | 1,897 |
| 9 times more | 90% | 1,985 |

Cashew's 1,900 amounts to saying that falling short hurts three times more than having some left. Did anyone decide that? Probably not. Translating the budget this way turns "cut 5%" into a question that can be answered: what gets worse if we cover 60 instead of 75 out of every 100 months?

One alternative separates the two roles. **Authorise the forecast to the team and keep the slack in one place.** Twenty-five scattered reserves add up to far more than one central reserve with the same safety, because errors partly cancel. The team asks for the reserve with a fact, and the request becomes information. The risk is political: whoever controls the reserve gains power over everyone. Publish the access rule before the first request.

## A formula that rewards the truth, and why it is rare
Jensen proposes taking the budget out of the reward. Another tradition asks whether the opposite can be done: designing a reward under which telling the truth is the best deal. In 1976 Martin Weitzman analysed a Soviet reform with that ambition. Under the ordinary system, a factory manager convinces superiors that output will be low, so as to receive a low target. Under the reform, the bonus depended **on the chosen target** and also on how far it was met [@weitzman1976]. I read the abstract. The version below, for cloud cost, is this lesson's own.

The team declares a forecast $F$. Later the spending $y$ is seen. The team loses points in three ways: $\beta$ per unit requested, $\alpha$ per unit over the request, and it gets back $\gamma$ per unit requested and not used, with $\gamma < \beta < \alpha$.

::: teorema The honest declaration
If the team wants to lose few points on average, and its belief about $y$ has a continuous distribution, it declares the $F$ that covers $y$ with chance $\dfrac{\alpha - \beta}{\alpha - \gamma}$.
:::

::: demonstracao
The mean loss is $\beta F + \alpha E[(y-F)^+] - \gamma E[(F-y)^+]$. Differentiate in $F$: $\beta - \alpha P(y>F) - \gamma P(y<F)$. Write $q = P(y<F)$ and set it to zero: $\beta - \alpha(1-q) - \gamma q = 0$, so $q = (\alpha-\beta)/(\alpha-\gamma)$. The second derivative is $(\alpha - \gamma)$ times the density, which is not negative. It is a minimum.
:::

With $\alpha = 2$, $\beta = 0.8$ and $\gamma = 0.4$, the honest answer is the 75% point. A team that asks for too much money pays for it, and one that asks for too little pays more. Lying in either direction costs something.

So why does almost nobody use it? Three reasons. Next year spoils everything: if this year's honest forecast becomes next year's ceiling, truth is expensive again, and the team protects itself from the start. The formula assumes the team does not control $y$; one that does can spend the surplus to hit the mark. And it swaps a conversation for a sum, which people notice. The reasonable use is as a mirror: apply the formula on paper, without paying anyone, and see which **current** rule in your company punishes people who tell the truth.

## What it costs to find out late
Cashew's Saturday lasted a day and a bit. Write the general sum: the loss is the gap per day multiplied by the total of four waits.

| Wait | What sets it | Example |
|---|---|---|
| for the data to arrive | the supplier | up to 24 hours in AWS detection [@awsanomalia] |
| for the rule to fire | the limit and the type of rule | 8 days for 1 a day, with the running sum |
| for someone to read | the channel and the rota | 2 days, if the alert lands in an inbox on a Friday |
| for someone to be able to act | owner, access, courage to switch off | minutes to weeks |

The four add up, and the effort usually goes entirely into the second. A detector that warns two hours earlier does not help people who take three days to find out whose resource it is. Measure all four in the last case you had. The largest one is your next piece of work, and it often lives in [aula:alocar].

For a resource that can cost a great deal in a few hours, no alert is fast enough, because the data arrives the next day. There, protection comes first: quota, permission, a rule in code. That is the subject of [aula:custocodigo].

## When the budget is law: the Brazilian public sector
In a company, going over budget earns a conversation. In government, Brazil's Constitution forbids spending or taking on obligations beyond the budgetary or additional credits (article 167, II) [@cf1988]. Law 4,320 of 1964 forbids spending without a prior *empenho*, the act of reserving the credit for that purpose (article 60) [@lei4320].

How do you reserve a sum nobody can know? The 1964 law already had an answer, in the spirit of water and electricity bills: when the amount cannot be determined, the *empenho* is made **by estimate** (article 60, paragraph 2) [@lei4320]. The reference to utility bills is a common reading and an example in this lesson; the law names no service. The cloud fits the rule, with a difference of temperament. The electricity bill of a public office varies little. A cloud bill can double in a week because somebody published a program.

Two practical consequences, which are not legal advice:

- the forecast stops being an internal exercise and becomes the basis of a formal act. Erring low can paralyse the service until a top-up arrives. Erring high ties up credit the year does not give back;
- follow-up has to be more frequent than for a fixed-value contract. The federal ordinance that guides cloud contracting asks for quotas and alerts per workload, and a reading of it is in [aula:finops].

Brazil's Federal Court of Accounts found the weakness in exactly that place. Following a joint purchase, it pointed to the missing record of how quantities had been calculated; in the review, one of the bodies cut its budget from R\$164 million to R\$84 million [@tcu2024]. The problem was in the forecast, not in the purchase.

## The record of a gap, filled in
An alert without a record repeats itself. This form fits in a message and takes five minutes. The example is Cashew's Saturday.

| Field | Filled in |
|---|---|
| What was expected, and by which rule | 41, average of the previous two Saturdays |
| What came | 95, or 54 more |
| When it happened, the data arrived, someone read it | Saturday; Sunday; Monday at 9:00 |
| Cause | machines from Friday's test, left on without use |
| Destination | fixed: switched off on Monday at 10:00 |
| Does the history change? | yes: Saturday leaves the comparison |
| Does the month's forecast change? | yes: add 54 once, not repeated |
| Does the budget change? | no |
| What prevents it next time | every test is born with a time to switch off; Paula, the 15th |

The three questions in the middle are the heart of the form. The FinOps Foundation text foresees three ways out for an anomaly: adjust the environment, adjust the expectation or acknowledge it and move on [@fofanomalia]. The form forces a choice, and makes you say what happens to each number. A gap that changes the forecast while nobody rewrites the forecast will set off the alert again next month.

# quebre
## "Zero error, on average" misleads even when it is true
The first pass separated bias, which is the mean with its sign, from the size of the error. A third deception is missing: measuring the error **over the same period on which the forecast was built**. A Brazilian case shows the damage with published numbers.

## A model with 4% error in the past and 26% in the future
Zandra Queiroz, at the Federal University of Uberlândia, tested time-series models on the technology budget of a car dealership in the state of Minas Gerais, with 72 months of data, from 2008 to 2013 [@queiroz2014]. For monthly costs, the best model explained 96% of the variation, and the mean percentage error was 4% once the strange months had been removed [@queiroz2014, p. 81]. Any committee would approve it.

Then came 2014. The dissertation publishes forecast and actual values from January to July [@queiroz2014, p. 82]. We worked out the error, which it does not calculate:

| Month of 2014 | Forecast (R\$) | Actual (R\$) | Error over the actual |
|---|---|---|---|
| January | 26,322 | 26,024 | 1% |
| February | 26,244 | 21,401 | 23% |
| March | 26,864 | 21,324 | 26% |
| April | 27,520 | 21,914 | 26% |
| May | 28,227 | 22,694 | 24% |
| June | 28,687 | 20,731 | 38% |
| July | 29,301 | 20,463 | 43% |

The mean error was 26%, six times that of the past. The forecast rose every month while spending fell. In six of the seven months, the actual value was below the **lower** limit of the interval. Anyone who had repeated January's value until July would have been off by some 22% from February on, against 30% for the model, although that comparison uses a figure the model did not have.

What happened? The author points to a change of level in 2013, with back-dated charges, and to months removed as atypical [@queiroz2014, p. 82]. The model learned from what was left. This lesson's reading is that the cleaning and the change of level got mixed up: part of what looked strange was the new normal arriving.

The merit of the work is that it showed the future. Its conclusion is honest: the models suited that case poorly, and people's judgement did better for investments [@queiroz2014, p. 96]. It is a single company. The lesson travels: **always ask for the error in months the model did not see**. A high R² describes the past.

```svg alt="Seven pairs of points from January to July 2014. The forecast line rises from 26 to 29 thousand; the actual one falls from 26 to 20 thousand" legenda="The two start together in January. The solid line is the forecast, which rises. The dashed one is what was spent, which falls. The model had 4% error over the period it was fitted to."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M46 226H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="231.0" font-size="15" text-anchor="end" fill="#a9b7c6">18</text><path d="M46 166H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="171.0" font-size="15" text-anchor="end" fill="#a9b7c6">22</text><path d="M46 106H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="111.0" font-size="15" text-anchor="end" fill="#a9b7c6">26</text><path d="M46 46H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="51.0" font-size="15" text-anchor="end" fill="#a9b7c6">30</text><path d="M60 101.2V105.6" stroke="#64748b" stroke-width="2"/><path d="M110 102.3V175.0" stroke="#64748b" stroke-width="2"/><path d="M160 93.0V176.1" stroke="#64748b" stroke-width="2"/><path d="M210 83.2V167.3" stroke="#64748b" stroke-width="2"/><path d="M260 72.6V155.6" stroke="#64748b" stroke-width="2"/><path d="M310 65.7V185.0" stroke="#64748b" stroke-width="2"/><path d="M360 56.5V189.1" stroke="#64748b" stroke-width="2"/><path d="M60.0 101.2L110.0 102.3L160.0 93.0L210.0 83.2L260.0 72.6L310.0 65.7L360.0 56.5" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M60.0 105.6L110.0 175.0L160.0 176.1L210.0 167.3L260.0 155.6L310.0 185.0L360.0 189.1" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="7 5"/><circle cx="60" cy="101.2" r="5" fill="#6aaeff"/><circle cx="60" cy="105.6" r="5" fill="#fb8b8b"/><circle cx="110" cy="102.3" r="5" fill="#6aaeff"/><circle cx="110" cy="175.0" r="5" fill="#fb8b8b"/><circle cx="160" cy="93.0" r="5" fill="#6aaeff"/><circle cx="160" cy="176.1" r="5" fill="#fb8b8b"/><circle cx="210" cy="83.2" r="5" fill="#6aaeff"/><circle cx="210" cy="167.3" r="5" fill="#fb8b8b"/><circle cx="260" cy="72.6" r="5" fill="#6aaeff"/><circle cx="260" cy="155.6" r="5" fill="#fb8b8b"/><circle cx="310" cy="65.7" r="5" fill="#6aaeff"/><circle cx="310" cy="185.0" r="5" fill="#fb8b8b"/><circle cx="360" cy="56.5" r="5" fill="#6aaeff"/><circle cx="360" cy="189.1" r="5" fill="#fb8b8b"/><text x="190" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">forecast</text><text x="130" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">actual</text><text x="60" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">Jan</text><text x="110" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">Feb</text><text x="160" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">Mar</text><text x="210" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">Apr</text><text x="260" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">May</text><text x="310" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><text x="360" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">Jul</text><text x="210" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">thousand reais a month, 2014</text></svg>
```

## The sophisticated method sometimes wins, and often loses to a simple sum
The M5 competition asked for forecasts of more than 42,000 sales series from a large retailer, with cash prizes and 5,507 teams in the accuracy category. The opponent to beat was an old method, exponential smoothing, which takes an average giving more weight to the recent past. **Only 7.5% of the teams beat it.** Little more than a third beat the rule "repeat the same day of the previous week" [@makridakis2022].

The result has two sides, and both matter. The five best teams were more than 20% better than the opponent. There is a gain for those who know how to extract it. And the majority, with modern tools, did worse than a sum that fits in a spreadsheet. The gain was also concentrated in the totals; in the most detailed series, it fell to about 3% [@makridakis2022].

The translation for the cloud: **Caíque's rule is the opponent to beat**. If the tool you bought does not outdo "the same day last week" on your data, in months it did not see, you are paying for a chart.

## The contract's horizon has to fit inside the forecast's horizon
A good forecast for next month may be worth nothing for three years from now. That becomes serious when somebody wants to sign a contract on top of it.

Caju's cloud provider offers a 25% discount. In return, the shop commits to paying for 1,800 of usage a month, used or not, for three years. Today's bill is 2,100. Renata, from finance, asks Caíque for "the three-year projection". The shop has 14 months of history. The numbers are invented.

Before projecting, Caíque tests the methods on the past. He pretends to be in each old month, forecasts with what was known then, and compares it with what came.

| Distance of the forecast | Typical error, repeating the last month | Typical error, statistical model |
|---|---|---|
| 1 month | 8% | 7% |
| 6 months | 19% | 18% |
| 12 months | 31% | 34% |
| 36 months | cannot be measured | cannot be measured |

The author's practice draws three rules from this table. **The simple method has to lose before it leaves**, and one point of difference does not pay for the lost clarity. The horizon goes only as far as the error has been measured. And the number travels with its range and with the words "order of magnitude" attached, because the screen goes places without the person who explained it.

Research supports the first rule strongly. Kesten Green and Scott Armstrong gathered 97 comparisons from 32 papers. None offered a balance of evidence in favour of complexity, and in the 25 with comparisons in numbers it raised the error by 27% on average [@green2015]. We read the abstract. Both authors have defended simplicity for decades, and the M5 competition, told above, shows the other side: the best teams won by more than 20% [@makridakis2022]. The two fit together. The complex method can win, and whoever proposes it owes the proof.

### "If I say I don't know, they will buy from someone who says they do"
Caíque dreads the meeting. The salesperson showed a smooth 36-month curve. Renata is not naive: she has a spending cut to deliver by June, and 450 a month in savings covers half of it. The salesperson is doing a job too, with a target for long contracts. Green and Armstrong's own paper suggests that methods that are hard to understand may reassure whoever buys the forecast [@green2015].

Caíque changes the question. Instead of "how much will we spend in three years?", he works out "below what usage does the contract lose money?". With a 25% discount, the shop pays $0.75 \times 1{,}800 = 1{,}350$ a month. If usage, at full price, falls below 1,350, it pays more than it would without a contract. The lowest month on record was 1,400. That is close.

| Path | Gains | Loses |
|---|---|---|
| Three years, 1,800 a month | 450 a month | If usage falls, the shop pays for idle machines to the end |
| Nothing, until there is a better forecast | Freedom to change | The whole discount |
| One year, 1,200 a month, at 15% | 180 a month; the loss point drops to 1,020 | 270 a month compared with the first |

They chose the third, and the loss was put on paper: 270 a month is the price of not knowing. Renata takes a smaller saving and a date to the board. In twelve months there will be 26 months of history, and the 12-month error will be measured on more than two cases. The criterion for a longer contract is ready: the lowest month has to sit 30% above the loss point. Renata decides. The other half of this story, about taking down a chart that reached too far, is in [aula:naoescopo].

::: exercicio A two-year commitment
A dance school can rent a second room for two years, with a 20% discount, or month by month. The full price is 1,000. The school is ten months old. Work out the loss point as a fraction of the time in use, say what cannot be forecast, and propose a path.
:::
::: solucao
With the discount, it pays 800 a month for 24 months, or 19,200. Month by month, it would pay 1,000 only in the months it used the room. The contract loses if the school uses the room for fewer than $19{,}200/1{,}000 = 19.2$ months, that is, 80% of the period. Ten months of life do not show even one full round of holidays. One path: six months without a contract, counting the classes that did not fit in the first room, and the contract comes in if places run short in five of the six.

**Marking, from 0 to 5.** Finds the 80% (2). Says that the history does not cover the horizon (1). The path has a number and a date (1). Admits what is lost in discount (1).
:::

**One step up.** A principal separates the question that has an answer, the loss point, from the one that has none, the three years. A director looks at who carries the error: the salesperson gains on signing, Renata gains in June, and the bill for idle machines falls in the following year, perhaps in somebody else's lap. She asks for the name of whoever signed to stay beside the line until the contract ends.

## Research on detection has a measurement problem
Anyone looking for the best detector finds papers with high scores. Renjie Wu and Eamonn Keogh examined the most used test datasets and charged them with four flaws: trivial problems, an unrealistic density of anomalies, wrong labels and anomalies crowded at the end of the series. In one of the most cited collections, 316 of 367 series could be solved with **one line of code** [@wu2021]. The authors conclude that much of the advertised progress may be illusory.

Siwon Kim and colleagues found another hole, in the counting. Many papers give full marks to a detector that flags a single point inside a long episode. Under that rule, a detector that draws scores **at random** overtakes published methods [@kim2022].

What should you do with this when buying? Make three requests to the vendor: the list of alerts the tool would have sent over your last six months; the same list made with the simple rule; and a person from your team marking which ones would have led to action. It is an afternoon's test. No brochure number replaces it.

There is specific work on cloud resources. Piotr Nawrocki and Mateusz Sus propose cleaning out anomalies before forecasting use, evaluate it on data from more than 1,700 virtual machines and speak of a cost reduction of about 50% [@nawrocki2022]. I could only read the abstract. It does not say what situation the half was measured against, and without that the number is no promise.

## The hospital has already lived through alert fatigue
"Too many alerts is also silence" sounds like a catchphrase. In intensive care, it has been counted. In a 31-day study, 461 patients generated more than 2.5 million alarms. Of the 12,671 arrhythmia alarms that nurse scientists examined, 88.8% were false [@drew2014].

A systematic review gathered 32 studies. The share of alarms that called for some action ranged from less than 1% to 36%. Two studies found the relationship people feared: the more alarms without action a nurse heard, the longer she or he took to respond to the next [@paine2016]. The authors are careful: the evidence of fatigue was still emerging, and many studies had a high risk of bias. They also list what looked promising without being proven, and two of those ideas serve the cloud: widening the limits and **delaying the alarm**, so that whatever sorts itself out makes no sound.

In the cloud, one study examined more than 4 million alerts over two years of operation at a large provider and interviewed 18 people on call. It named six defects: vague description, misleading severity, outdated rule, alert that toggles on and off, repetition and cascade [@yang2022]. These are alerts about how systems run, not about cost. The six names, however, fit any list of spending alerts. The third is the most common in FinOps, by this lesson's inference: the rule was written for a system that has since changed size.

## When the budget is wiped at the end of the year
The first pass said that spending less than the budget is also a gap to look into. In the United States government, that became a natural experiment. Money not used by the end of the fiscal year is lost. Jeffrey Liebman and Neale Mahoney followed 14.6 million federal purchases. In the last week of the year, 8.7% of the spending went out, almost five times the average of the other weeks. In technology, 12.3% [@liebman2017, p. 2-3].

Volume alone does not prove waste. Quality does give a strong hint: among 686 large technology projects, those contracted in the last week had 2.2 to 5.6 times higher odds of a lower score [@liebman2017, p. 3]. The pages are from the 2013 working paper. One department that could keep its surplus for the following year did not show the drop in quality, with the authors' warning that this is a single department and few contracts.

The mechanism needs no bad faith. During the year, managers hold money back as a precaution, because they do not know what is coming. At the end, the precaution loses its purpose and the money loses its validity in the same week. It is our sum about months that go over, seen from the other side.

In Brazil, Marco Antonio Alves and João Henrique Pederiva measured the same concentration in the federal executive, from 2005 to 2012. December took on average 25.7% of the year's discretionary current spending commitments, when November, the second largest month, had 8.5%. In capital spending, December held **75.2%** [@alves2015, p. 270-271].

The managers' explanation was delay in passing the budget law. The authors tested it: in years when the law was in force for longer, December was no smaller. The correlation was +0.48 for current spending and −0.09 for capital [@alves2015, p. 275]. That is eight years, a tiny sample for any correlation. It takes away the certainty of the excuse, and does not prove another cause. The authors found more support for delay in additional credits and for the habit of basing each budget on the previous one.

In the cloud, the corporate version of this has a shape of its own. In November there is budget left, and someone buys a three-year commitment to "make use of it". The year's spending closes nicely and ties up the next two. The right order for that purchase is in [aula:otimizar].

## People judged by the budget play with the budget
In Libby and Lindsay's survey, putting off necessary spending happened "occasionally" or "frequently" in 80% of Canadian companies and 91% of American ones. Negotiating loose targets, in 77% and 86% [@libby2010, p. 65]. These are reports about one's own unit, and the subject invites people to admit to less than they do.

Scholars call the loose target **budgetary slack**, and not all of it is cheating. Vanessa Silva, in a doctorate at the Federal University of Uberlândia, interviewed 11 people from two family businesses and treated slack as something people build together with the rules of the house [@silva2023]. Those are two cases. The question it opens serves any team: is the slack written down, with a size and a reason, or does each person hide it in their own row?

The cloud offers new games. Here is how they look in practice:

- **Moving the cost to another drawer.** The test goes to another team's account, or to a company card.
- **Switching off on the 28th.** The environment returns on the 1st, and the monthly chart shows discipline.
- **Forecasting high.** The team is always wrong "on the good side" and is praised for saving what it was never going to spend.
- **Changing the unit.** The overrun in the total becomes "cost per order", and the following month the reverse.

None of these is solved with more control. The first remedy is Jensen's: separate the forecast from the reward. The second is to publish the bias of each forecast, with its sign. Whoever forecasts high every month shows up within three months, with no accusation.

## The space agency that budgeted the cloud without knowing what people would download
NASA keeps satellite data about the Earth and offers it free of charge. In 2020, its internal auditors examined the plan to take that archive to the cloud. In the agency's own centres, one more download cost nothing beyond the structure already paid for. In the cloud, the agency would start to pay **every time** someone downloaded [@nasa2020].

Accumulated spending up to March 2019 was 3.2 million dollars. The projection for 2025 was 29.1 million a year, on top of 93 million to keep the old centres. The auditors pointed out that nobody yet knew which data would go to the cloud, and that there was no cost model based on experience of use and egress. For that reason, the projections could be low [@nasa2020, p. 13-14]. A single mission could generate about 6 million a year in egress alone [@nasa2020, p. 16].

The case teaches three things about forecasting.

**The new driver is the dangerous one.** The team knew the cost of storing well. The cost of delivering was zero in the old structure, and a number that has always been zero does not appear on the spreadsheet. Before a migration, list what is free today.

**Those who cause the spending are outside.** No internal adjustment controls how many researchers download the archive. A driver-based forecast has to forecast people.

**The cheap cut hurts the mission.** The report warns that limiting downloads to contain cost would make the data less available to science [@nasa2020, p. 13-14]. That is the bill turning up somewhere else, as in [aula:cortar].

One side of the story weighs against the auditors: they judged projections, not an overrun that had happened. The agency was already commissioning egress models. We do not know, from this document, what the bill was in the end. The price of egress itself is the subject of [aula:egresscusto].

## Who pays for the gap
**The person who switched the resource on.** Saturday could have become "Paula cost us 54". The useful fact is that the test had no time to switch off. If the form has a field for the name of whoever made the mistake, before long nobody will own up to one. Put in the name of whoever will fix it.

**The team that grows.** Under a fixed budget, the team whose product did well goes over, and the team whose product never took off "saves". Without a flexible budget, the table rewards the second.

**Whoever is on call.** Each new alert is a slice of somebody's night. Whoever creates the rule should answer it for a month.

**Whoever uses the service.** An automatic cut at a limit takes down the page of people who paid. AWS allows automatic actions when a budget passes an amount, among them restricting permissions and acting on specific machines [@awsacoes]. In a test environment, that is a good idea. In a health service, the budget cannot hold that power without someone answering for the consequence.

## When not to use this lesson
- **Small, stable spending.** If the whole bill costs less than two meetings, a monthly limit and a glance will do for now.
- **A service in its first month.** With no history, any statistical rule is decoration. Use a cap and a person who looks.
- **A decision already made.** If the budget will not change and nothing can be switched off, forecasting the overrun only serves to choose a culprit.
- **The cost of training a large model or of a one-off campaign.** That is budgeted as a project, with a range, and not as a series; see [aula:faixa].

# agora
## A ninety-minute plan for the first Monday
1. **Choose one series** (5 min). The largest spending with a known owner.
2. **Take eight weeks** (15 min). Mark holidays, campaigns and tests. Write the reason for each day removed.
3. **Work out what is expected for each day of the week** (10 min). Use the median.
4. **Measure the variation** (10 min). The difference between neighbouring weeks, as in the section "How many alerts appear when nothing is wrong".
5. **Choose the limit by both sums** (15 min). Above the noise, and above the cost of interrupting divided by $pT$. The larger one holds.
6. **Run the rule over the past** (15 min). Count the alerts from eight weeks. Ask the owner which ones deserved action.
7. **Add the running sum** (10 min), with the expected values frozen today and a date to review them.
8. **Write who receives it, where, and what they can switch off** (10 min).

If only one step fits, do the sixth. Running the rule over the past teaches more than arguing about the number.

## The monthly conversation, in four questions
| Question | What it prevents |
|---|---|
| What was the bias, and what was the size of the error? | celebrating errors that cancelled out |
| What came from volume, from use per unit and from price? | cutting growth |
| What comes back next month? | treating luck as a trend |
| What decision do we ask for, from whom and by when? | leaving the meeting with a chart |

## The same overrun, told to three people
Cashew spent 2,150, with a forecast of 1,800 and a budget of 1,900. The facts are the same. The first sentence changes.

**To the board.** "We went 250 over the budget because we sold 15,000 extra orders. If sales carry on like this, I need 200 more a month until December. Please decide by Friday: authorise it, or choose what goes."

**To the technical team.** "Three hundred of the gap is orders. Another 50 has no explanation, and it may be two effects cancelling out. Caíque checks the use per thousand orders by Wednesday."

**To finance.** "Next month's forecast goes up to 2,100. The budget stays at 1,900 until the board decides. Please do not merge the two on the spreadsheet."

Notice the 200 in the first message: it is the difference between the new forecast, 2,100, and what is authorised. The board does not need to hear about the 50. It needs to know what comes back next month. If someone asks, the number is ready. How to write for each reader is the subject of [aula:audiencia].

## Exercises, from the ruler to the panel
::: exercicio 1. What kind of gap is this?
Say whether it changes the forecast, the budget, the system or nothing. (a) A large customer joined and use rose by 15%, with revenue. (b) A backup disk was created and forgotten. (c) A holiday pulled Thursday's spending down. (d) The supplier raised its price by 6%.
:::
::: solucao
(a) It changes the forecast for every following month. The budget needs a decision, with the revenue next to it. The system is fine.
(b) It changes the system. The forecast goes back to what it was.
(c) Nothing changes. The day leaves the history.
(d) It changes the forecast. The budget needs a decision, and here there is no revenue to show. The answer may be to use less.
:::

::: exercicio 2. Choosing the limit
A series has a daily deviation of 6, and the expected value is the average of four weeks. Interrupting costs 90, half of the gaps are problems, and the dashboard is read every working day. (a) What is the variation of the gap? (b) What limit gives about one false alert a year? (c) What limits does the cost sum ask for on a Tuesday and on a Friday night? (d) What do you configure?
:::
::: solucao
(a) $6\sqrt{1 + 1/4} = 6.7$.
(b) One false alert in 365 days is a chance of 0.27% a day, close to 3 deviations: $3 \times 6.7 \approx 20$.
(c) Tuesday, with $T = 1$: $90/0.5 = 180$. Friday night, with $T$ close to 2.5: $90/(0.5 \times 2.5) = 72$.
(d) The larger of the two criteria on each day: 180 on working days and 72 at the weekend, for interrupting. Between 20 and those values, the gap goes on a list read in the morning, without interrupting anyone. That is two channels, not a better limit.
:::

::: exercicio 3. The ruler that keeps up, with another window
The expected value is the average of the same day in the previous eight weeks, and the limit is 30. (a) What steady daily rise does the rule see? (b) Did widening the window help or hinder? (c) Why not use 52 weeks?
:::
::: solucao
(a) The gap settles at $7g \times 9/2 = 31.5\,g$. It passes 30 when $g > 0.95$.
(b) It helped: with two weeks and the same limit, $g > 2.9$ would be needed. The slower ruler lags further behind, and the distance shows.
(c) It would be sensitive to the rise, and also to any legitimate change. It would spend months sending alerts after agreed growth. It would also mix seasons of the year. The running sum with a fixed reference does the same job in a way that can be reset.
:::

::: exercicio 4. The score that makes the budget worse
The company decides to reward teams for the lowest mean percentage error. One team's spending is 60 in nine months and 180 in three, with no warning of which. (a) What constant number minimises the percentage error? (b) What annual budget comes out of it? (c) What is the annual spending? (d) Propose another measure.
:::
::: solucao
(a) Between 60 and 180, raising the forecast by 1 worsens the nine cheap months by 1/60 each and improves the three dear ones by 1/180 each. The change is $9/60 - 3/180 > 0$: it always gets worse. The best is 60.
(b) $12 \times 60 = 720$.
(c) $9 \times 60 + 3 \times 180 = 1{,}080$. The budget is a third too low.
(d) Bias and squared error for the budget number, and the error divided by that of the naive forecast to compare teams. Better still: no reward. Publish both measures and use them to ask what changes in the three dear months.
:::

::: exercicio 5. A proof that pooling helps up to a point
Show that the deviation of the mean of $n$ errors with the same deviation $\sigma$ and correlation $\rho \geq 0$ is $\sigma\sqrt{(1+(n-1)\rho)/n}$ and that it tends to $\sigma\sqrt{\rho}$. What does this say about hiring more analysts to forecast each team?
:::
::: solucao
The variance of the sum is $n\sigma^2 + n(n-1)\rho\sigma^2$. Divide by $n^2$: $\sigma^2\,\frac{1 + (n-1)\rho}{n} = \sigma^2\left(\frac{1-\rho}{n} + \rho\right)$. The root gives the formula. With large $n$, the first part vanishes and $\sigma\sqrt{\rho}$ remains.
More analysts reduce $\sigma$, which helps, and do not touch $\rho$. One person looking after the common causes, such as price, exchange rate and the campaign calendar, attacks the floor.
:::

## A qualifying question: the Jacaranda publishing house
::: exercicio 6. One overrun, four stories
The fictional publisher Jacaranda sells digital books. The data is made up and contradicts itself on purpose.

- Cloud budget for the year: 1.2 million, 100,000 a month. By June, it had spent 660,000.
- The team's forecast, made in January, was 95,000 a month. The reported mean error, with its sign, is "15%".
- The new tool forecasts 1.46 million for the year. The vendor shows an R² of 0.97 and shows no out-of-sample error.
- Downloads grew by 12% since January. June's spending was 128,000; January's, 97,000.
- Over the six months there were 214 anomaly alerts. Nine became tasks. The others were closed without comment.
- The platform manager receives a bonus if the year closes below 1.2 million. She proposes switching off the staging environment from October to December.
- The finance director proposes buying a three-year commitment in December "with whatever is left".

Write one page for the board: how much the year should cost, what is known and unknown, and which decisions to ask for. Say what would make you change your mind.
:::
::: solucao
**What the numbers support.** Up to June, spending was 10% over the budget: 660 against 600. Against the forecast of 95, the gap is 90,000, or 16% of the 570 forecast; the "15%" is close and, having a sign, does not say whether months were off in different directions. June is 32% above January, with 12% more downloads. Cost per download rose by close to 18%. Growth explains the smaller part.

**How much the year should cost.** It depends on what repeats. If the second half stays at June's level: $660 + 6 \times 128 = 1{,}428$ thousand. If it keeps rising at the pace of the first half, about 6,000 a month, it passes 1.55 million. If half of June's rise is fixed, around 1.33 million. The tool says 1.46 million, inside the range, and that does not validate it. An honest answer gives the range and what moves it.

**What is not known.** Why use per download rose. Whether it is a launch, a defect or a forgotten resource. And nobody can answer from the alert list: 214 alerts with nine actions is a yield of 4%, and the queue trained the team to close without reading.

**Defensible decisions.** Answer A: ask now for a top-up for the part linked to downloads, investigate the rest in 30 days and bring the second request with a cause. Answer B: keep 1.2 million and ask the board to choose what goes, with the effect of each cut in writing. The choice depends on whether there is room in the cash position, which the board knows and the text should ask about.

**What to refuse.** Switching off staging for three months to save a bonus: the risk goes to the readers and to people who publish without testing. Name the conflict respectfully: the bonus rule pushes anyone towards that idea. Buying in December with the surplus: there is no surplus, and a commitment on unexplained use locks the problem in for three years.

| Criterion | Marks |
|---|---|
| separates volume from use per unit and shows the sum | 2 |
| gives the year as a range, with the assumption behind each end | 2 |
| treats the R² without out-of-sample error as insufficient | 1 |
| reads the 214 alerts as a failure of the rule, not of the team | 1 |
| identifies the conflict in the bonus without accusing the person | 1 |
| refuses both bad ways out with a reason | 1 |
| separates forecast from budget in the request to the board | 1 |
| says what would change the recommendation | 1 |

Marks are lost for giving a single number, for proposing an across-the-board cut and for changing tools as the answer.
:::

## A research project that fits in a semester
**Question.** Does a detection tool find more actionable problems than the same-day-of-the-week rule?

**Method.** Gather 12 months of daily spending for 20 to 40 series, from a company that gives permission. Run both rules over the past, tuned to give the **same number of alerts**. Mix the alerts from both in a random order and remove their origin. Two people who know the systems mark each alert as "would call for action" or "would not".

**Measure.** Actionable alerts per alert sent, for each rule, and agreement between the two people. With the same number of alerts, nobody wins by shouting more.

**Threats to validity.** The memory of the assessors: a famous case will be recognised. What neither rule caught stays invisible, and the comparison is relative. One company does not represent others. Fix the rules before looking at the results and publish the limits chosen.

**Ethics.** The series should not carry people's names. Agree in writing that the findings do not enter performance reviews.

# lembrar
## The debate: mend the budget or drop it?
::: debate In favour of dropping it
The annual budget was made for a world in which spending was decided once. In the cloud, it arrives old, invites games and uses up time: in Libby and Lindsay's survey, preparing it took about six weeks in Canada and ten in the United States, at the median [@libby2010, p. 61]. A forecast renewed every month and a rule per unit would do the job without the theatre.
:::

::: debate In favour of mending it
Frezatti argues that the absence of a budget creates problems that would not exist otherwise [@frezatti2005]. Somebody has to say how much money there is and choose between areas. In the public sector, dropping it is not even an option. And the companies surveyed do mend it: they revise halfway through the year and adjust the target for what nobody controls.
:::

Between the two poles stands the **rolling forecast**, redone each month or quarter for the following twelve months. Tiina Henttu-Aho studied three industrial companies and found two uses: in one, it brought more realistic information to planning; in the other, it served to reinforce the supremacy of the annual budget [@henttuaho2018]. The same technique, two results. What decides is what management does with the first bad forecast. If it brings help, the next one will be honest.

This lesson's position: **the attack has the wrong target**. What sickens the budget is using it to pay people and pretending it is a forecast. Separate the three jobs, give the variable cost a rule instead of an amount, and the annual budget goes back to what it does well: a choice about priorities, with a signature.

## Simple rule or model that learns?
| | Same-day rule | Supplier's model |
|---|---|---|
| explains why it sent an alert | yes, in one sentence | sometimes |
| learns two rhythms at once | no | yes |
| needs upkeep | yes, for holidays and for the pattern | less |
| fails in a predictable way | yes | no |
| independent evidence that it is better for cloud cost | we found none | we found none |

The last row matters most. In this search, we found no independent comparison of detectors on real billing data. The two critiques of test datasets explain part of the gap [@wu2021; @kim2022]. While it lasts, the proof is your own: the same past, the two lists, someone who knows the system.

## What is firm and what is a bet
| Claim | Standing |
|---|---|
| An average that ignores the week hides gaps and invents them | shown with the lesson's numbers |
| Comparing with recent weeks does not see a slow rise | proved here |
| The medians of months do not add up to the median of the year | proved here |
| Alarms without action delay the response | two studies in hospitals; for cost, an analogy |
| Money that expires at year end is spent worse | strong evidence for technology in the US government |
| A complex method forecasts better | it depends: few teams beat the simple sum |
| Good forecasting reduces spending | nobody should promise that; forecasting is not saving |

## What is still open
::: aberto What does a false cost alert cost?
**Why it is open.** The hospital review regards the evidence of fatigue as still emerging [@paine2016]. For spending alerts, we found no measurement in this search.
**How to investigate.** Record, for six months, the time between alert and reading, and relate it to the share of useless alerts in the previous 30 days, within the same team.
**Threat.** Bad weeks bring more alerts and more work. The delay may come from the work, not from fatigue.
**What would change the conclusion.** If the delay does not grow with useless alerts, lower limits become defensible.
:::

::: aberto How do you measure a detector without an answer key?
**Why it is open.** The papers that criticise current datasets propose others and other protocols, and the problem of labels remains: somebody has to say what the anomaly was [@wu2021; @kim2022].
**How to investigate.** Inject known gaps, of varied size and duration, into real series, and measure how much money escapes before the alert.
**Threat.** The invented gap may be easier to spot than the real one. Mix it with documented historical cases.
:::

::: aberto Does letting the surplus pass to the next year improve cloud spending?
**Why it is open.** Liebman and Mahoney's evidence on keeping the surplus comes from one department and few contracts, as they themselves warn [@liebman2017, p. 3].
**How to investigate.** In a company with many areas, draw lots for which can carry the surplus into the next quarter and compare spending in the last week.
**Threat.** Areas talk to each other, and management may cut the budget of whoever kept some back. If that happens once, nobody will keep any again.
:::

## What would change this lesson's conclusion
The preference for simple rules would fall if blind comparisons, on billing data, showed a clear gain for the models. The advice to lower the limit at the weekend would fall where a safe automatic cut exists, because there $T$ is almost zero. And the insistence on separating forecast from reward would weaken if studies in the cloud showed teams rewarded for accuracy forecasting better, without playing games. We found none.

## Take this into Monday
- **When they show you an overrun:** "does this come back next month?".
- **When they show you a mean error:** "with or without its sign? In months the forecast had already seen?".
- **When they ask for a new alert:** "who will read it, what can that person switch off, and how many alerts would it have sent last quarter?".
- **When the weekend is silenced:** "who looks before Monday?".
- **When there is budget left:** "what did the wrong number stop us from doing?".

Cashew's Saturday was not found by a better tool. It was found because someone had written down, beforehand, how much a Saturday should cost.
