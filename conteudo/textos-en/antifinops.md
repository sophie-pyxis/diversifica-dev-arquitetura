# ideia
## An anti-pattern is a good idea in the wrong place
The word came from software. Andrew Koenig coined it in 1995, and Martin Fowler keeps the part of it that matters: an anti-pattern **looks like** a solution. Sensible people take that road, and only find out it was wrong after putting a great deal of effort into it. Fowler adds that the same practice may be good in one context and bad in another [@fowler2015].

That changes the tone of the lesson. Someone who cuts 10% from every area is not naive. They are solving a real problem, which is deciding quickly without a fight. Someone who announces 300 instead of 100 is reading the bill, which is a true document. Laughing at these people helps nobody. What helps is knowing **which condition** turns the practice into a trap.

::: definicao FinOps anti-pattern, for this lesson
A repeated way of acting on cost that produces the **signal** of a saving without producing the saving, or that produces it by pushing the loss outside the number on show.
:::

The wording is the lesson's own. It leaves aside another family, the mistakes about *resources*. Koen Bolhuis, in a dissertation at the University of Groningen, studied code changes made for cost reasons in open projects and catalogued seven anti-patterns of that kind, such as a machine larger than needed, an old generation of equipment and a disk that costs too much [@bolhuis2024, p. 24-27]. A program finds many of them by reading the configuration, which is the subject of [aula:custocodigo]. The ones in this lesson live in the decision, and no program sees them.

| Anti-pattern | When it is a good idea | What turns it into a trap |
|---|---|---|
| the same percentage for everyone | a small, urgent cut, with similar slack everywhere | very different slack |
| comparing with the month before | nothing else has changed | volume, price or season changed |
| adding up the tool's recommendations | each acts on a different resource | two act on the same spending |
| starting with the month's biggest spenders | the high spending is permanent | the month was unusual |
| rewarding whoever saves most | the baseline does not depend on the person rewarded | the person rewarded sets the starting point |
| taking what was saved out of the budget | the saving came from luck | the saving came from effort you want to see again |
| demanding a result without giving it an owner | never | always |

The last row is the exception that shows why care is needed. All the others have a place.

## A saving is the distance to a month that nobody saw
In the first pass, July cost 700 and would have cost 800. The sum deserves to be written out, because almost every anti-pattern hides in it.

Call $C_0(V)$ the cost of the old system when it serves a volume $V$, and $C_1(V)$ the cost of the changed system. June had volume $V_a$, and July $V_b$. The bills show $C_0(V_a)$ and $C_1(V_b)$. The fall splits in two:

$$ C_0(V_a) - C_1(V_b) = \underbrace{C_0(V_a) - C_0(V_b)}_{\text{the volume changed}} + \underbrace{C_0(V_b) - C_1(V_b)}_{\text{the system changed}} $$

The middle term, $C_0(V_b)$, appears on both sides with opposite signs. It is the July without the work. **No bill carries that number, and none ever will.** The technical name is counterfactual. Every claim of a saving contains one, stated or hidden. Whoever compares with the month before also uses a counterfactual: they assume July would have been the same as June.

The consequence is uncomfortable. A saving is not *measured* in the sense in which a bill is measured. It is **estimated**, and the honest question about an estimate is how wrong it may be. The "Watch it unfold" part answers with numbers.

## Six questions that a national treasury learned to ask
The British government tried to add up savings on a large scale. The programme from 2008 to 2011 had a target of £35 billion a year, and the one before it had already been criticised by the audit office. For the new one, the Treasury wrote down what a saving has to be [@nao2010, p. 14]. The six criteria fit the cloud without a single change. The right-hand column is this lesson's.

| Criterion | What it prevents | Question for Cactus |
|---|---|---|
| compared with a robust baseline | setting a full month against an empty one | what would July have cost without the work? |
| net of costs | forgetting the two weeks of work | what did finding and stopping them cost? |
| realised | announcing what is still to come | has the machine left the bill? |
| in cash | counting saved hours as money in the bank | did any row of the bill go down? |
| neutral to the service | calling a decline a saving | does enrolment still work? |
| sustainable | celebrating a postponement | is it still true in August? |

Keep the result of the test for "Break it on purpose". The auditors applied the ruler to savings already announced, and little more than a third passed.

## Three different kinds of money share one name
The British Treasury now separates what releases cash from what does not, and puts in the second drawer **cost avoidance**, protection against price rises and better managed demand [@nao2023, p. 14]. The audit office of the United States Congress draws a similar line: lowering the ceiling of a contract, or not using an option, is only *potential* cost avoidance, because neither returns money at the time, and the saving vanishes if another contract is signed for the same work [@gao2026].

In the cloud, three things are called savings:

**Cash.** The bill is smaller than it would have been. The servers Lia stopped are this.

**Capacity.** The same spending now serves more people. The bill does not fall. If the school grows next year, the gain turns into cash. If it does not, it turns into slack.

**Avoided cost.** Spending that was going to happen did not. It is the most slippery, because the point of comparison is a plan, and plans are cheap to inflate.

None of the three is false. The anti-pattern is **adding the three together**. A report with 100 of cash, 200 of capacity and 300 of avoided cost does not describe 600 of anything. Use three columns, and never write the total row.

## The guide's own stories, measured with this ruler
The FinOps Foundation's guide to pitfalls, cited in the first pass, contains true stories told by practitioners [@fofarmadilhas]. They are good, and they make excellent training. Read three of them with the questions in hand. The comments are this lesson's.

**The grouped message.** A games company planned to send 50,000 messages a second. The forecast was 49,419 dollars a month. After grouping the messages, the forecast fell to 174. That is a reduction of 284 times, consistent with 300 messages per call. What money is this? Avoided cost. The expensive design was never switched on, and the first figure came out of a calculator. The decision was excellent. Writing "we saved 49 thousand a month" would count as cash a cost that only ever existed in a document.

**The group of one hundred machines.** Another company kept one hundred machines in reserve, with average usage of 18%. It came down in steps to sixty, and usage went to 33%. Do the sum that the text leaves out. If the load had stayed the same, usage on sixty machines would be $18 \times 100/60 = 30\%$. It was 33%. The load grew by about 10% along the way, and with the old machines the bill might well have risen. Here the plain before and after **hides** part of the credit.

**The month the school filled up.** A third company showed its management that usage rose 3% and cost fell 1.5%. What is the work worth? If cost followed usage completely, the counterfactual would be 103, the bill was 98.5, and the gain is 4.5. If half of the cost were fixed, the counterfactual would be 101.5, and the gain 3. The text does not say which it is. The missing sentence is a short one: "this much of our cost follows usage, and this much does not".

Together, the three teach something the word anti-pattern tends to hide. The measurement error **has no fixed side**. It inflates the credit when volume falls and shrinks it when volume rises. Teams in growing companies are robbed by the same month before that flatters the others.

## What stays with the neighbours
How to present a return without inflating it, with period and base declared, is in [aula:roiarmadilha]. What happens when the saving becomes someone's target is the law discussed in [aula:goodhart]. The list of what should never be cut is in [aula:cortar], and the order of the levers in [aula:alavancas]. The phases that the anti-patterns skip were explained in [aula:finops]. Here we keep the question in the middle: **the saving they say happened, did it?**

# imagine
## The school has been studied, and there were many of them
The tap analogy has a real version. Five researchers joined the energy use, hour by hour, of state schools in California from 2008 to 2014 with the record of the efficiency work done in each one. The problem was Rui's: what would have happened without the work? They trained a model on the data from *before*, school by school, and used that model to predict the *after* that nobody saw [@burlig2019, p. 3].

The work did save energy. On average, it delivered **53% of what the projects had promised** [@burlig2019, p. 4]. It is worth holding both facts together. The tap works. The letter of thanks exaggerated by a factor of two.

## What the tap hides
**The school knows it is July.** Everybody sees the empty classroom. In the cloud, the volume lives in another system, and the person looking at the bill may not know it changed. That is why Rui's question sounds brilliant in a meeting and silly in a school.

**One tap only.** The school replaced one part. In a quarter of cloud work twenty things change: a shutdown, a discount, a new version, a large customer. Separating the effect of each is much harder than separating repairs from holidays.

**Water does not react.** A tap does not use more so that it can prove a saving later. People can do that, and there is an industrial case in which they did. It is in "Break it on purpose".

**Nobody went thirsty.** The story does not say whether any tap stopped serving. The water bill would also fall if the school closed the main valve.

# preveja
## Forecasts of savings tend to be wrong, and nearly always upwards
Whoever answered 300 confused a fall with a saving. There is a second mistake, earlier than that, and specialists make it too: believing the number promised *before* the change.

The field that has checked such promises most often is energy. The comparison is a fair one, because the shape is the same: a technical project, an engineering estimate and a bill that comes later.

| Where | Promised and measured | Design |
|---|---|---|
| low-income homes in the United States, about 30,000 | the promise was more than three times what was measured [@fowlie2018] | experiment and comparison |
| state schools in California | 53% of the promise was measured [@burlig2019, p. 4] | a model per school, with comparison |
| refrigerator replacement in Mexico, a programme with 1.9 million homes | a quarter of the promise was measured [@davis2014] | electricity bills for the whole country |
| air conditioner replacement, same programme | consumption **rose** [@davis2014] | the same |

The last row teaches the most. The new machine used less per hour. Consumption rose all the same. The abstract of the article records the fact, and the explanation that follows is the most common reading in economics: when using something becomes cheaper, people use more of it. Anyone who works with the cloud knows the scene. The query became ten times cheaper, and the team started running it every minute.

None of this proves that cloud savings also deliver half. In this search we did not find a study comparing, across many companies, the saving recommended by a tool with the saving obtained. What carries over is the **question**. AWS itself warns, next to the number, that the estimate is a quick approximation and that the result depends on future usage [@awseconomia].

## Choosing the best promises guarantees disappointment
Here is a result that surprises even people who have studied statistics. Suppose every estimate is **honest**: it errs upwards as much as downwards. You make a list of initiatives, sort it by promised saving and approve the first ones. Even so, the approved set will deliver less than it promised.

James Smith and Robert Winkler named the effect the optimiser's curse [@smith2006]. The cause is selection. An initiative reaches the top because it is good or because its error was lucky, and the top gathers both.

::: teorema The chosen one disappoints, on average [@smith2006]
Let $\theta_1, \dots, \theta_k$ be the true values and $X_i = \theta_i + \varepsilon_i$ the estimates, with $\mathbb{E}[\varepsilon_i \mid \theta] = 0$. If $m$ is the initiative with the largest estimate, then $\mathbb{E}[\theta_m - X_m] \le 0$.
:::

::: demonstracao
Let $j$ be the initiative with the largest true value. Since $m$ has the largest estimate, $X_m \ge X_j$ always. Fix the values $\theta$ and take the average: $\mathbb{E}[X_m] \ge \mathbb{E}[X_j] = \theta_j$. And $\theta_j \ge \theta_m$ always, because $j$ is the best. So $\mathbb{E}[X_m] \ge \theta_j \ge \mathbb{E}[\theta_m]$. The inequality holds for each fixed $\theta$, and therefore also on average over them.
:::

How large is the disappointment? Imagine initiatives that are all worth 100, with a bell-shaped estimation error and a spread of 30. The numbers are made up.

| Initiatives compared | Winner's average promise | Delivered | Disappointment |
|---|---|---|---|
| 1 | 100 | 100 | 0 |
| 3 | 125 | 100 | 25 |
| 5 | 135 | 100 | 35 |
| 10 | 146 | 100 | 46 |
| 50 | 167 | 100 | 67 |

Read the middle column. **The longer the list of ideas, the worse the champion's promise.** A tool that generates a thousand recommendations and shows the ten largest produces this disappointment at scale, without any single recommendation being dishonest.

The repair the authors defend is to shrink the estimates towards the average before announcing [@smith2006]. If the true variation between initiatives has spread $\tau$ and the estimation error has spread $\sigma$, the fraction that deserves credit is $\tau^2/(\tau^2+\sigma^2)$, the classic formula for the bell-shaped case. With 40 initiatives around 100, and both spreads at 30, the five largest promise 168 on average and deliver 134. The formula says to announce $100 + 0.5 \times 68 = 134$. Whoever shrinks is right on average.

You do not know how large the error of your estimates is? Hardly anyone does. History answers: gather twenty past actions, put promised and obtained side by side, and divide. If your organisation delivers 60% of what it promises, announce 60%.

## The pilot goes well because it was chosen to go well
A team tests the automation in two volunteer teams, saves 20% and projects 20% for the other thirty. The forecast looks prudent, because there is a test behind it.

Hunt Allcott examined that logic in the best possible case. The same programme of consumption reports was evaluated in 111 randomised experiments, in 8.6 million homes. He used the first ten to predict the following 101. They **overestimated**, by 0.41 to 0.66 percentage points [@allcott2015, p. 1, 3]. In the 46 sites that joined after January 2012 the average effect was 1.05%, so an error of that size matters [@allcott2015, p. 24]. The first partners were the keenest, with customers who responded more. And, within each company, the programme started with people who used a lot.

The ten experiments were right about their ten places. The problem was assuming that the others were like them. In the cloud, the volunteer teams are those that already wanted to tidy up. To predict the rest, include in the pilot at least one team that did not ask to take part, and present its result separately.

## This month's biggest spenders will spend less next month
The fourth mistake is the quietest. The team picks the services that spent most in July, works on them and, in August, their bill has fallen. Part of the fall would have come anyway.

High spending in one month mixes two things: the service is expensive, and that month was a bad one. The following month the service is still expensive, and the bad luck does not repeat. The name is regression to the mean. Adrian Barnett and colleagues describe it as the tendency of very high or very low measurements to be followed by others closer to the centre, and warn that it makes natural variation look like real change [@barnett2004].

An example with made-up numbers. Many services cost 100 on average. The permanent difference between them has a spread of 15, and the swing from one month to the next has a spread of 20. Take the 10% that spent most in July. They cost 144 on average. In August, with nobody doing anything, they will cost 116 on average. **It is a fall of 20% with no author.**

```svg alt="Two vertical axes, July and August. The dearest ten per cent fall from 144 to 116 with no action. The average of all services stays at 100 in both months" legenda="Follow the yellow line. The group was chosen for having had a high month, and the next month gives back the part that was bad luck. The blue line, for all services, does not move. Numbers from a model made up for the lesson."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="2"><path d="M110 50V262M290 50V262"/></g><text x="110" y="34" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">July</text><text x="290" y="34" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">August</text><path d="M110 66L290 162" stroke="#facc15" stroke-width="4"/><path d="M110 216H290" stroke="#6aaeff" stroke-width="4" stroke-dasharray="8 5"/><circle cx="110" cy="66" r="7" fill="#facc15"/><circle cx="290" cy="162" r="7" fill="#facc15"/><circle cx="110" cy="216" r="7" fill="#6aaeff"/><circle cx="290" cy="216" r="7" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M110 66L290 162"/></circle><text x="96" y="72.4" font-size="18" text-anchor="end" fill="#facc15" font-weight="700">144</text><text x="304" y="167.60000000000002" font-size="18" text-anchor="start" fill="#facc15" font-weight="700">116</text><text x="96" y="222.0" font-size="18" text-anchor="end" fill="#6aaeff" font-weight="700">100</text><text x="304" y="222.0" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">100</text><text x="132" y="58" font-size="15" text-anchor="start" fill="#facc15">the dearest 10%</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#6aaeff">all services</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#a9b7c6">nobody did anything in between</text></svg>
```

The history of the article itself carries an extra lesson. Eleven years later, the authors published a correction: the formula for the expected effect was wrong, and the example that gave 9.6 now gave 17.3 milligrams per decilitre [@barnett2015]. Even the people who write the guide on the subject underestimated the size of the problem, and corrected it in public. That is the behaviour to expect from a savings report.

Two defences work. Choose services by their six-month average, in which bad luck is diluted. Or keep a few expensive services aside on purpose, untouched for a month, and compare the falls.

# rodar
## Getting June right is necessary and proves almost nothing
Rui checked the model against June's bill: 600 fixed plus 0.08 per student gives 1,000. It matched. The check is right, and much weaker than it looks. **There are infinitely many splits that get June right.**

Let $v$ be the part of the cost that follows each student. To get June right, the fixed part has to be $1000 - 5000v$. The predicted July is $1000 - 2500v$, and the saving is $300 - 2500v$. Change $v$ and see what happens to Lia's credit:

| Per student, $v$ | Fixed | June by the model | July without the work | Saving |
|---|---|---|---|---|
| 0.00 | 1,000 | 1,000 | 1,000 | 300 |
| 0.04 | 800 | 1,000 | 900 | 200 |
| 0.08 | 600 | 1,000 | 800 | **100** |
| 0.12 | 400 | 1,000 | 700 | 0 |
| 0.16 | 200 | 1,000 | 600 | −100 |

Every row passes the June test. The first says the team did everything. The fourth says it did nothing. The last says the bill should have fallen further, and that something got worse. One month supplies one equation, and the model has two unknowns.

```svg alt="Graph of the bill against the number of students. Three straight lines pass through the same June point, with 5,000 students and a bill of 1,000. At 2,500 students they read 1,000, 800 and 600. July's actual bill, 700, lies between the last two" legenda="Start at the blue point on the right: all three lines pass through it. Move left to July and see how they open out. The yellow point is the bill that was paid. Its distance to the line you choose is the saving that gets announced."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#64748b" stroke-width="2"><path d="M60 30V236H372" fill="none"/></g><g stroke="#2b3a4a" stroke-width="1.5" stroke-dasharray="4 5"><path d="M200 36V236M340 36V236"/></g><path d="M60 46L340 46" stroke="#f472b6" stroke-width="3.5" fill="none" stroke-dasharray="3 4"/><path d="M60 122L340 46" stroke="#34d399" stroke-width="3.5" fill="none"/><path d="M60 198L340 46" stroke="#c084fc" stroke-width="3.5" fill="none" stroke-dasharray="9 5"/><circle cx="340" cy="46" r="8" fill="#6aaeff"/><circle cx="200" cy="103" r="8" fill="#facc15"/><text x="192" y="38" font-size="16" text-anchor="end" fill="#f472b6" font-weight="700">1,000</text><text x="190" y="79.0" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">800</text><text x="212" y="142.0" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">600</text><text x="186" y="111.0" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">700</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">July</text><text x="340" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">June</text><text x="200" y="277" font-size="15" text-anchor="middle" fill="#a9b7c6">2,500</text><text x="340" y="277" font-size="15" text-anchor="middle" fill="#a9b7c6">5,000</text><text x="80" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">students</text><text x="52" y="241" font-size="15" text-anchor="end" fill="#a9b7c6">0</text></svg>
```

The first pass said, rightly, that a model that gets June wrong is worth nothing. The complement is this: a model that gets **one** month right is still not worth much. What gives it value is months with *different* volumes.

## Twelve bills say how wrong the saving may be
Cactus has a year of history. The program below fits the line to the twelve months before the work, by least squares, and predicts July with a margin. The data are made up. Change a number and run it again.

```python rodar
from math import sqrt

students = [2600, 4300, 4700, 4900, 4800, 3100, 2400, 4200, 4900, 5100, 4900, 5000]
bill = [812, 948, 969, 1004, 976, 853, 781, 942, 985, 1015, 984, 1000]

n = len(students)
mx, my = sum(students) / n, sum(bill) / n
sxx = sum((x - mx) ** 2 for x in students)
sxy = sum((x - mx) * (y - my) for x, y in zip(students, bill))
per_student = sxy / sxx
fixed = my - per_student * mx
left = sum((y - fixed - per_student * x) ** 2 for x, y in zip(students, bill))
spread = sqrt(left / (n - 2))

july = 2500
expected = fixed + per_student * july
error = spread * sqrt(1 + 1 / n + (july - mx) ** 2 / sxx)
margin = 2.228 * error
print(f"fixed {fixed:.0f}, per student {per_student:.4f}")
print(f"July without the change: {expected:.0f}")
print(f"saving: {expected - 700:.0f}")
print(f"from {expected - 700 - margin:.0f}", f"to {expected - 700 + margin:.0f}")
```

The line it finds is almost Rui's. What we gained is the last row. With these twelve months, July's saving lies between 78 and 120, at 95% confidence. **Now there is an answer to "how wrong could this be?".** The number 2.228 comes from the table of the t distribution, for twelve months and two estimated values.

The program assumes four things, and each may fail. Cost grows in a straight line with students. One month's deviations do not pull the next month's. Prices did not change during the year. And the future without the work would follow the same rule as the past. The last is the only one that no data can check, because it concerns the month that did not happen.

Notice the holiday months: the previous July, first in the list, and January, with 2,600 and 2,400 students. They are what fixed the slope. If the school had only kept term months, the forecast for a holiday month would be a guess that looked like a calculation. **The most useful month in the history is the one most like the month you want to judge.**

## What is the smallest saving your sum can see
The bill swings for no apparent reason. In the example, the swing the model does not explain has a spread of almost 8. A saving smaller than that sway gets lost in it. The program's sum, repeated for an average of several months at holiday volume, gives the limit:

| Months measured after the work | Smallest monthly saving that shows |
|---|---|
| 1 | 21 |
| 3 | 15 |
| 6 | 13 |
| 12 | 12 |

Waiting helps little after three months, because what then sets the limit is the history from *before*, which no longer grows.

Use the table to decide what is worth measuring on the bill. An action of 100 shows in one month. One of 10 will never show in that total, however good it is. That is no reason to give up on it. It is a reason to measure it from closer: instead of the whole bill, look at the row of the service that changed, where the swing is smaller too.

Energy engineering reached the same division. The international measurement protocol lets you isolate the refurbished equipment or measure the whole building. The researcher Raquel Serafin, in Santa Catarina, used both routes in the same building and needed both: the bill showed the total, and the meters by system showed that air conditioning and lighting had fallen while other equipment almost tripled its demand [@serafin2012, p. 127-128].

## When nobody knows what drives the bill
Sometimes there is no "number of students". The cost depends on ten things, and none was kept. What remains is to look for **someone similar who did not change**. A sister school, a twin service, a region the change has not reached. If the twin fell 12% without the work and yours fell 20% with it, the work is worth about 8 points. The proof and the traps of that comparison are in [aula:roiarmadilha].

And if no twin will do? You can build one. Kay Brodersen and colleagues, at Google, proposed predicting the series that changed from several series that did not, and returning the saving with a band of uncertainty that grows with time [@brodersen2015]. The requirement is strict: the series used as reference must not have been affected by the change. In the cloud that often fails. Stopping service A pushes traffic to service B, and B is no longer a reference.

One cheap test works for any method. **Pretend the work happened three months earlier** and redo the sum. The saving found should be zero. If 80 appears, the method sees savings where nothing happened, and your 100 has lost its value.

## A book with four columns keeps the conversation steady
The end of the meeting swapped one sentence for another. The next step is stopping the old sentence from coming back in December. For that, each initiative passes through four states, and the number moves from column to column without ever appearing in two.

| Initiative, owner | Estimated | Done | Measured | Kept |
|---|---|---|---|---|
| idle servers, Lia | 180 in May | yes, 1 July | 100, from 78 to 120 | check in October |
| video format, no owner | 300 | unknown | none | none |
| supplier discount, Caio | 120 | yes, 1 August | 130 | until the contract ends |

Only the third column goes into the sum of what was achieved. The first is for choosing what to do, with the shrinking from the previous part. The fourth is the one that disappears from reports, and the sum showing why it leaks is in [aula:finops].

Notice that Lia's initiative promised 180 and delivered 100. That yields a piece of information that serves all the next ones: **the organisation's realisation rate**, here 56%. After ten rows, that rate says more about next year than any tool.

# linhas
## Line 3: "600 fixed" is a claim about the future
"How the cost behaves: 600 fixed a month, plus 0.08 per student." Where does such a sentence come from? From three places, and the best course is to use two of them and compare.

**From history.** It is the line in the previous part. It works when volume has varied a good deal.

**From the design.** Someone in engineering reads the list of services and marks what grows with use. Main database: fixed. Video delivery: per student. It works when the history is short.

**From a test.** You lower the load in a controlled environment and watch the bill. It is expensive, and it is the only one that assumes nothing about the past.

The word "fixed" deserves suspicion. It nearly always means *fixed within a range*. The database that serves from 2,000 to 6,000 students costs 300. At 7,000, somebody buys twice as much. The cost goes up in **steps**, and a straight line drawn over a step is wrong on both sides of it. If the volume of the month you are judging lies outside the range of the history, write that beside the result.

And what do you do when the school itself changes? Energy engineering separates two adjustments to the baseline. **Routine** ones follow what always varies, such as temperature and occupancy. **Non-routine** ones answer an event nobody foresaw, such as a new wing in the building [@schmidt2020, p. 33-34]. In the cloud, students and orders are routine. The arrival of a new system is an event. The first adjustment goes into the formula. The second goes in as a dated and signed row: "from 10 September, add 40, for the school reports module".

## Four distances from which to look at the same saving
Once the baseline is settled, you still have to choose where to measure from. The international protocol used by the Brazilian efficiency programme offers four options [@schmidt2020, p. 35]. Evandro Dâmaso was already comparing them in 2004, at the University of Brasília, because they decided how much a contracted company would be paid for the saving it produced [@damaso2004]. The translation to the cloud is this lesson's.

| Option | What is measured | In the cloud | Where it misleads |
|---|---|---|---|
| A | only the main parameter; the rest is estimated | number of hours stopped, times the list price | the contract discount is left out |
| B | everything, on the isolated equipment | that service's row on the bill, before and after | spending that moved to the service next door |
| C | the whole installation | the entire bill, with volume | small savings vanish in the sway |
| D | a calibrated simulation | a cost model, when there is no history | the model belongs to whoever wrote it |

None is the right one. Option A is cheap and convinces few. C convinces the board and only sees what is large. A careful report uses B for each action and C once a quarter, and **explains the difference between the two sums**. If the actions say 300 and the bill says 180, the 120 is the agenda for the meeting. That is where the overlap, the spending that moved and the promise that did not happen live.

## The same line hides a price
The 0.08 is a product: how much each student uses, times what a unit costs. When the price changes, the baseline changes with it. Suppose an August with 5,000 students, the supplier lowering everything by 5% and a bill of 855.

| Step | Sum | Amount |
|---|---|---|
| August with the old system and the old price | 600 + 0.08 × 5,000 | 1,000 |
| the same, with the new price | 1,000 × 0.95 | 950 |
| bill | | 855 |
| fall because of the price | 1,000 − 950 | 50 |
| fall because of the work | 950 − 855 | 95 |

The work used to save 100 and now saves 95. Nobody did worse: the same number of stopped machines is worth less money. That is why the record needs **two units**, the physical and the monetary. "Twelve servers fewer" stays true when the price list changes. Caio, from purchasing, has a claim to the 50 if he negotiated the discount. If the supplier lowered the price for everybody, the 50 belongs to nobody.

## Line 4: several pieces of work on the same spending do not add up
"In July, the team stopped unused servers." It was one action. In August there will be three on the same set of machines costing 1,000 a month: reducing the size, which removes 30%; stopping at night, which removes 40%; and a discount of 25%. Each owner presents their own: 300, 400 and 250. Total: 950. Would the bill fall to 50?

::: teorema The sum of the promises is a ceiling
Let $a_1, \dots, a_k$ between 0 and 1 be the fractions that each action removes, alone, from the same spending $G$, and suppose the effects multiply. The joint saving is $G\left[1 - \prod_i (1-a_i)\right]$, and it never exceeds $G\sum_i a_i$. The two are equal only if at most one of the fractions is different from zero.
:::

::: demonstracao
Start with two actions. $1 - (1-a)(1-b) = a + b - ab \le a + b$, with equality only when $ab = 0$. Suppose the result holds for $k-1$ actions, with joint saving $S \le \sum_{i<k} a_i$. Add the last one: the saving becomes $S + a_k - S a_k \le S + a_k \le \sum_i a_i$. The first sign turns into equality only if $S = 0$ or $a_k = 0$, and $S = 0$ only happens when all the earlier ones are zero.
:::

In the example, $1 - 0.7 \times 0.6 \times 0.75 = 0.685$. The saving is 685, not 950. The remaining 265 was counted more than once: the machine that sleeps at night does not spend, and the discount has nothing to apply to.

```svg alt="Two bars. The first stacks 300, 400 and 250 and reaches 950. The second stacks 300, 280 and 105 and reaches 685. A dashed band marks the difference of 265" legenda="Both bars talk about the same three actions. On the left, each was worked out alone. On the right, each acts on what the one before left. The dashed space was promised by more than one person."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M30 246H376" stroke="#64748b" stroke-width="2"/><rect x="56" y="186" width="96" height="58" fill="#6aaeff"/><text x="104" y="221.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">300</text><rect x="56" y="106" width="96" height="78" fill="#34d399"/><text x="104" y="151.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">400</text><rect x="56" y="56" width="96" height="48" fill="#facc15"/><text x="104" y="86.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">250</text><text x="104" y="48.0" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">950</text><rect x="232" y="186" width="96" height="58" fill="#6aaeff"/><text x="280" y="221.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">300</text><rect x="232" y="130" width="96" height="54" fill="#34d399"/><text x="280" y="163.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">280</text><rect x="232" y="109" width="96" height="19" fill="#facc15"/><text x="280" y="124.5" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">105</text><text x="280" y="104.0" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">685</text><rect x="232" y="56" width="96" height="26" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="280" y="74" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">265</text><text x="104" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">promised</text><text x="280" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">delivered</text><rect x="40" y="284" width="14" height="14" fill="#6aaeff"/><text x="60" y="297" font-size="15" text-anchor="start" fill="#a9b7c6">size</text><rect x="165" y="284" width="14" height="14" fill="#34d399"/><text x="185" y="297" font-size="15" text-anchor="start" fill="#a9b7c6">nights</text><rect x="265" y="284" width="14" height="14" fill="#facc15"/><text x="285" y="297" font-size="15" text-anchor="start" fill="#a9b7c6">discount</text></svg>
```

The order does not change the total, and it changes who looks good:

| Order | Size | Nights | Discount | Total |
|---|---|---|---|---|
| size, nights, discount | 300 | 280 | 105 | 685 |
| discount, nights, size | 135 | 300 | 250 | 685 |

Whoever measures first gets the largest piece, which explains why teams rush to register. Sharing the credit fairly has a known solution, in [aula:roiarmadilha]. For the board, one sentence will do: "together the three save 685". Discuss the split in another room.

The tools know this, and are not always read to the end. The documentation of the AWS recommendations dashboard says it reduces the total saving according to the overlap: if a machine can be deleted or made smaller, only the larger of the two counts [@awsoportunidades]. Read on 28 December 2026. Anyone who exports the rows to a spreadsheet and adds up the column undoes that care without noticing.

The multiplication model has a limit. A minimum spending commitment is a fixed amount per hour, and lowering use below it saves nothing. Then the joint figure is worse than 685. That is the order discussed in [aula:otimizar].

## The same line carries a name, and the name needs three verbs
"The team stopped." Which team, if tomorrow the machine comes back? The cut with no owner appears on every list of anti-patterns, and the fix tends to be a field filled in. A name in a cell owns nothing. An owner is someone who can say yes to three questions:

- **Can they change it?** They have access and permission to stop, shrink or restart it.
- **Can they explain it?** They know the reason for the spending and who complains if it goes.
- **Will they be here?** They are still accountable when the check comes, in October.

Someone who can only change it cuts in the dark. Someone who can only explain it writes requests that nobody answers. The British auditors reached a similar rule by another road: a body should not declare savings in activities it does not control, nor be asked to declare them [@nao2010, p. 8]. The second half is the one most often forgotten. **Demanding savings from someone who cannot change anything manufactures numbers**, because numbers are the only thing that person can deliver.

When nobody passes all three questions, the provisional owner is whoever signs the bill, and their task is to find the permanent one. A deadline of thirty days helps. What to do with a resource that nobody recognises is in [aula:custoautorizado].

## Line 5: the word "saved" has an error with a known sign
"We saved 300." By the split in the first part, the error of whoever compares with the month before is $C_0(V_a) - C_0(V_b)$. In Rui's model, that is $0.08 \times (V_a - V_b)$. The fixed part drops out. So you can tell which way the error goes **without knowing its size**:

| What happened to volume | The comparison with the month before |
|---|---|
| it fell | increases the credit |
| it stayed the same | gets it right |
| it rose | hides the credit, and may make good work look like a loss |

It is a quick defence for the meeting. Before discussing any amount, ask whether volume went up or down.

The sentence has another flaw, in time. "A hundred a month" becomes "twelve hundred a year" on a slide, by a multiplication nobody challenges. It assumes the servers would have stayed on for twelve months. If the school had already booked the migration for December, they would have left the bill by themselves. The saving runs from July to November: five months, 500. **Every recurring saving has a date on which its cause expires**, and whoever writes it beside the amount avoids promising 700 that does not exist.

## The flat cut sheet, proved
The "Break it on purpose" part of the first pass showed that an equal 10% hurt enrolment. Is that bad luck in one example, or a law? It is a law, with an exact condition.

::: teorema When the equal percentage is the best choice
Areas with spending $g_i$ must give up, together, a total $B$. The loss of area $i$ when it gives up $c_i$ is $L_i(c_i)$, increasing, convex and differentiable. The flat cut is $c_i = p\,g_i$, with $p = B/\sum_i g_i$. It has the smallest possible total loss if, and only if, the last unit cut hurts the same in every area: $L_i'(p\,g_i)$ is equal for all $i$.
:::

::: demonstracao
**If.** Call $\mu$ the common value of the derivatives. A convex function lies above its tangent. For any other split $c$ with the same sum, $L_i(c_i) \ge L_i(p\,g_i) + \mu\,(c_i - p\,g_i)$. Add over $i$. The terms with $\mu$ add up to $\mu(B - B) = 0$. No split has a smaller loss.

**Only if.** Suppose $L_i'(p\,g_i) < L_j'(p\,g_j)$. Take a little less from $j$ and the same amount more from $i$. The change in the loss, per unit, is $L_i' - L_j' < 0$. The new split is better, and the flat cut was not the best.
:::

The condition asks for equal pain at the margin. The flat cut guarantees an equal *percentage*. The two coincide if every area has the same proportional slack and suffers in the same way. That is the situation of a company that has never looked at its spending and has grown evenly, and it becomes rarer with each round of cuts.

## The sum that defenders of the flat cut do, and which has merit
The theorem measures the loss and forgets a cost: finding out the functions $L_i$. Christopher Hood and Maurice Wright argued in the 1980s that equal misery may have a good deal of reason in it. A review from Tallinn University of Technology gathers the arguments: it decides quickly, avoids naming victims and looks fair [@raudla2013, p. 7].

Put that in numbers. Measuring the need of the three areas costs two weeks, say 400. The flat cut leaves enrolment with 30 less than it needs. If each missing unit costs $\ell$ a month in lost enrolments, the damage is $30\ell$ a month.

| Cost of each missing unit, $\ell$ | Damage per month | Months until measuring pays for itself |
|---|---|---|
| 1 | 30 | 13.3 |
| 5 | 150 | 2.7 |
| 20 | 600 | 0.7 |

With $\ell = 1$, the flat cut wins for more than a year. **Measuring only pays if being wrong is expensive**, and in a school that lives on enrolments it is. The review also records a rule of thumb: for Charles Levine, in 1984, such cuts are suitable when the crisis is passing and the cut is shallow, up to about 7% in one year or 15% over three [@raudla2013, p. 8]. That is a specialist's opinion about governments, with no study fixing the 7. And Robert Behn noted what comes after that point: once the slack is gone, a cut of so many per cent brings output down by more than that [@raudla2013, p. 8].

The summary fits in three questions. Is the cut smaller than the smallest slack? Is it for a few months? Does measuring cost more than being wrong? Three yeses, and the equal percentage is a good choice. A single no already calls for the conversation.

## Why taking away what was saved teaches people not to save
One anti-pattern is missing, which the first pass did not show. Lia saves 100. At the budget review, the board reduces her budget by 100. It seems natural: if she spent less, she needed less. What does Lia learn?

Martin Weitzman wrote down the problem in 1979, while studying targets in planned economies, under a name already in use among specialists, the **ratchet** principle: today's result becomes the starting point of tomorrow's target, and the wheel does not turn back [@weitzman1979, p. 2].

::: teorema How much of the incentive is left [@weitzman1979, p. 7-8]
A team receives $b$ per unit above target. The next target goes up by a fraction $\lambda$ of the difference between the result and the target. The future is discounted at rate $r$ per period. Then one more unit of saving is worth to the team

$$ p = \frac{b}{1 + \lambda/r} $$
:::

::: demonstracao Checked by another route
Save one more unit now, and only now. The gain is $b$. The next target rises by $\lambda$. In the periods after that, what is left of the rise shrinks by $(1-\lambda)$ each time, because the target chases the result, which has gone back to normal. The loss, in today's value, is
$$ \sum_{k \ge 1} \frac{b\,\lambda\,(1-\lambda)^{k-1}}{(1+r)^k} = \frac{b\lambda}{(1+r) - (1-\lambda)} = \frac{b\lambda}{r+\lambda} $$
Subtract: $b - \dfrac{b\lambda}{r+\lambda} = \dfrac{b\,r}{r+\lambda} = \dfrac{b}{1+\lambda/r}$.
:::

With a discount rate of 10% a year:

| How much of the saving is taken from the next budget | Incentive left |
|---|---|
| none | 100% |
| a quarter | 29% |
| half | 17% |
| all | 9% |

Whoever takes everything destroys nine tenths of the reason to save. Even taking only a quarter brings the incentive below a third, and that is the surprise in the formula.

The model assumes a team that calculates and cares only about its own budget. Lia is not like that, and many people save because they enjoy work done well. The model shows the direction of the push. The fix is to agree **beforehand** how much the team keeps, and for how long. "Half of what you save stays with the team for two years, to spend on improvement" changes the sum in a way that no speech does.

# quebre
## A government added up ten billion, and the auditor opened the account
The British programme that wrote the six criteria in the first part met the fate that any savings programme should meet: someone from outside checked it. Halfway through, the departments had announced about £10 billion a year. The National Audit Office examined £2.8 billion, from five large departments [@nao2010, p. 5].

| Result | Share of the amount examined |
|---|---|
| fairly represents a saving that lasts | 38% |
| may be a saving, with some uncertainty | 44% |
| is not a saving, or is greatly inflated | 18% |

Read the middle row slowly. Almost half was not false. **Nobody had any way of knowing.** Cost and performance data were missing to support the sentence. It is the fate of the "new video format" in the challenge, on the scale of a ministry.

The reasons on record have relatives in any company. The right-hand column is this lesson's.

| What the auditor found [@nao2010, p. 19] | Its relative in the cloud |
|---|---|
| the baseline was an *estimate* of earlier spending, and actual spending had been lower: £307 million fell away | using the approved budget as the baseline |
| a saving that already existed before the period | including a shutdown from last year |
| a saving counted twice | adding the tool to the team's spreadsheet |
| nobody deducted the cost of the contract that replaced the old one | forgetting the new service that took its place |
| the initial investment was not deducted | forgetting the weeks of work |

The report itself suggests a margin for whoever is planning: in the auditors' experience, about 20% of planned savings do not happen [@nao2010, p. 8]. And it defends the method this lesson adopts. The idea of comparing with what would have happened was not thrown out because many got it wrong. The text asks for published rules, training and internal checks *before* the announcement [@nao2010, p. 7].

Four years later, with another government and another programme, the auditors looked again. The structure had improved: each saving went through internal audit and received a level of confidence. One warning was still there. The savings used different methods and baselines, and care was needed not to add them up inappropriately [@nao2014, p. 8].

## A public page of savings, checked item by item
The most recent case came out in August 2026. The audit office of the United States Congress checked a page on which the Department of Government Efficiency listed contracts, grants and leases that had been ended. On 7 July of that year, it announced savings of 110 billion dollars [@gao2026].

The subject is politically disputed, and the lesson does not judge the politics. What matters is the type of error, because all four are the ones in this lesson.

**The ceiling became spending.** The stated method subtracted from the *total value* of the contract whatever had already been committed. The total value is a limit. An Air Force computing contract had its ceiling lowered from 12.5 to 8.75 billion. No commitment already made was undone, and an official warned that the work might require another contract [@gao2026].

**The saving was already on its way.** Of the 264 leases listed, 108 were already being ended when the department was created [@gao2026].

**The action did not happen.** A computing contract for military hospitals appeared with savings of 1.7 billion. It was neither ended nor reduced [@gao2026].

**The total did not add up.** The leases came to 53.5 million, item by item. The total on display was 113 million [@gao2026].

Two brakes for reading this report fairly. The auditors did not say that nothing was saved: in selected contracts, they found potential savings. And the department did not answer the questions, so the reasons are missing. The final recommendation was modest and suits any dashboard: **show beside the number what you know to be wrong with it**.

The cloud has an exact version of the first error. "The project's budget was 500, we spent 380, we saved 120." The budget is a ceiling. Whoever set it high saves every year without leaving their chair.

## When the saving is paid for, the baseline puts on weight
So far the errors were about measurement. Now interest comes in. The carbon credit market is an enormous laboratory for this, because what it sells is precisely the distance to a counterfactual: so much pollution that *would have* happened.

In Brazil, four researchers examined twelve voluntary forest protection projects in the Amazon. Each project had declared, before starting, how much forest would be lost without it. The researchers later built a comparison with similar areas. The declared baselines consistently assumed **more deforestation than was observed in the comparison areas** [@west2020]. The abstract gives a partial explanation that requires no bad faith: deforestation fell across the whole Amazon in those years. It is the school in July. The world changed, and whoever is paid for the difference had no reason to redo the baseline.

The second case is harsher. Factories in Russia could earn credits for destroying two very harmful gases that they themselves generated. Lambert Schneider and Anja Kollmuss analysed the emissions and showed that the projects **increased the generation of the gases**, which suggests that the operators produced more waste to be paid more for destroying it [@schneider2015].

Translate with care. Nobody in this lesson is accusing cloud teams of switching machines on so they can switch them off later. The mechanism, though, needs no villains. If the reward depends on $C_0 - C_1$, there are two ways to raise it, and the first is the shorter: asking for generous slack in January's budget. Hence a rule worth more than any audit: **whoever gains from the saving does not write the baseline alone.**

## Brazilian research on people who really do measure
In Brazil, electricity distributors fund efficiency work through a programme of ANEEL, the electricity regulator, and measuring the result is part of the obligation. Nágila Schmidt, at the Federal University of Itajubá, read the reports of 172 of those projects to see *how* the measurement was done [@schmidt2020].

The projects gave good results, according to her. It is the measurement that worries. In water and sanitation, 74% made no adjustment at all to the baseline, and 71% built no model linking energy to the volume of water pumped [@schmidt2020, p. 104]. In air conditioning, 76% did not adjust for the weather [@schmidt2020, p. 93-94]. The author's conclusion: measurement tends to be simplified whenever possible, even where it is compulsory [@schmidt2020, p. 107].

The finding takes apart a common hope. "We will require measurement" does not guarantee a measurement. It produces a filled-in field. What changes the result is someone reading the field and returning the one that came in empty.

## The contract that pays out of the saving has already fought over all of this
A consultancy offers: "we charge nothing; we keep 30% of whatever you save". The invitation is appearing in the cloud, and energy engineering has known it for decades. Evandro Dâmaso's dissertation explains the two dominant models, and the difference between them is a difference in risk [@damaso2004, p. 49-52].

| Model | Who pays for the investment | Who loses if the saving does not come |
|---|---|---|
| **guaranteed** savings | the client | the contracted company, which makes up what was missing |
| **shared** savings | the contracted company, as a rule | both, in the agreed proportion |

In the first, the contracted company protects itself with a cushion: it guarantees less than it projects. In the second, its share depends on how much it invested. The example in the text is 90% of the gains when it funds everything, and a small fraction when it only brings services [@damaso2004, p. 51]. Keep that proportion in mind for the next proposal that asks for 30% without putting in any money.

In both models the delicate point is the same: the starting condition. Occupancy, production and new equipment change consumption, and without agreeing how to correct for that nobody knows how much to pay [@damaso2004, p. 52]. The author gives an example that is our school: production falls, consumption falls with it, and that cannot be considered a saving [@damaso2004, p. 53].

Before signing such a contract in the cloud, take four clauses to the legal department, which decides the wording:

1. the baseline and the rule for adjusting by volume, with the formula, attached;
2. what does not count: price cuts by the provider, systems already due to leave, avoided cost;
3. for how many months each action is paid, and what happens if the resource comes back;
4. who measures, and who has access to the data.

The second clause is the most often forgotten. Without it, the client pays 30% of a discount that the provider gave to everybody.

## One building, four right answers
Go back to the building in Santa Catarina. Raquel Serafin compared the bills from before and after the refurbishment. The question "how much did it fall?" has four answers on the same page, all correctly worked out [@serafin2012, p. 85]:

```svg alt="Four bars with the fall in consumption of the same building. From 2003 to 2009, 11%. From 2004 to 2007, 13.7%. From 2005 to 2009, 21%. From 2005 to 2007, 23%" legenda="The building is the same, and so are the bills. What changes is the year chosen as the starting point. The two lower bars start from 2005, the year of highest consumption. Data from Serafin, 2012."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="16" y="66" font-size="15" text-anchor="start" fill="#e6edf3">2003 → 2009</text><rect x="124" y="44" width="95" height="32" rx="4" fill="#6aaeff"/><text x="226.6" y="66" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">11%</text><text x="16" y="114" font-size="15" text-anchor="start" fill="#e6edf3">2004 → 2007</text><rect x="124" y="92" width="118" height="32" rx="4" fill="#6aaeff"/><text x="249.82" y="114" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">13.7%</text><text x="16" y="162" font-size="15" text-anchor="start" fill="#e6edf3">2005 → 2009</text><rect x="124" y="140" width="181" height="32" rx="4" fill="#fb8b8b"/><text x="312.6" y="162" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">21%</text><text x="16" y="210" font-size="15" text-anchor="start" fill="#e6edf3">2005 → 2007</text><rect x="124" y="188" width="198" height="32" rx="4" fill="#fb8b8b"/><text x="329.79999999999995" y="210" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">23%</text><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">fall in yearly consumption</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#fb8b8b">red: starts from the peak year</text></svg>
```

The two largest start from 2005, the year in which the building consumed most. The target was 28%, and the dissertation considers it met, because it accepts an error of 10% either way in the projection [@serafin2012, p. 127]. With 2003 as the start, the answer would be different. The author showed all four numbers, and that is what allows this lesson to disagree with her. She also records the difficulty that explains the rest: researching backwards is very hard for lack of documentation of the baseline [@serafin2012, p. 128].

Take to the cloud a question that fits on one line: **why this starting month?** If the answer is "it was the peak", redo it.

## The equal cut, when what is being cut is people
The most common flat cut is not of servers. In 2024 Piers Steel and Alyson House brought together 905 measures of the effect of mass redundancies on financial results [@steel2024]. The sentence the practice sets out to justify is "short-term pain, long-term gain". The authors found many negative results, a good deal of variation and **little long-term gain**. On the day of the announcement the companies' market value fell, with an association of −0.10 and an interval from −0.16 to −0.03 [@steel2024].

These are associations. Companies that make people redundant are often already doing badly, and that may explain part of the result. The meta-analysis does not separate flat cuts from chosen ones. It serves one purpose: taking away from the sentence its air of natural law. And it reminds us that, on a spreadsheet, "reduce by 10%" looks the same when it speaks of disks and when it speaks of families. What cannot be cut is the subject of [aula:cortar].

## A budget that expires teaches people to spend
The ratchet has a sibling. The rule "whatever is left in December goes back to the centre" looks prudent. Jeffrey Liebman and Neale Mahoney looked at purchases by the federal government of the United States from 2004 to 2009. In the last week of the year, spending was **4.9 times** the weekly average for the rest of the year. Technology projects contracted in that week were 2.2 to 5.6 times more likely to be rated below the middle of the scale [@liebman2010, p. 1].

The study has a useful contrast. One agency could keep for the following year whatever it had not spent on technology. There, the year-end peak was small. It is a single body, and the reading calls for caution. Even so, the direction agrees with the ratchet theorem: letting the team keep part of what it saved changes what it does in December.

## Six weeks of automation to generate tickets that nobody can act on
The pitfalls guide tells a story against its own authors [@fofarmadilhas]. A new FinOps team wanted to take the provider's recommendations straight to those who could act. In six weeks it built a flow that read each recommendation and opened a ticket, ready to approve. It worked perfectly. When the pilot began, engineering answered that most of them could not be carried out. The flow had created work: somebody had to close the tickets.

The cause is stated in the text. The team did not talk to the people who would use the tool. This lesson's reading goes one step further. The recommendation carried the *slack* and did not carry the *reason*. The same guide shows such a case. One team was at the top of the list of oversized machines. The conversation revealed that it needed memory, and was buying huge machines to get it. The way out was another type of machine, at half the price [@fofarmadilhas]. Reducing the size, as the list ordered, would have brought the service down.

There is a design lesson here. Before automating the sending, do the first twenty recommendations by hand, with the person beside you, and note how many survive the conversation. If 15 survive, automate. If 4 survive, what is missing is information, and a faster program only spreads the lack of it.

## When measuring is the waste
This lesson has asked for a baseline, twelve months, a margin, a book and a check. Applied to everything, it becomes the vice it fights.

A measurement is worth what it changes in the decision. Deleting a loose disk that costs 9 a month, and that nobody has used for a year, does not call for a counterfactual. It calls for a stored copy and a click. Measuring that saving with care would cost more than the saving itself over ten years.

| Situation | What to do |
|---|---|
| cheap, reversible and clear action | do it, note what was done, announce no amount |
| medium action, repeated many times | measure a sample and use the rate |
| large action, or one that decides budget and reward | baseline written beforehand, margin, outside check |
| action nobody intends to revisit, whatever happens | do not measure; ask why nobody intends to revisit it |

There is a deeper objection. A team that only does what it can prove abandons what is hard to measure. The British auditors saw this: the programme gave little incentive to deep changes, costly at first and slow to pay back [@nao2010, p. 6]. A good portfolio keeps room for bets without proof, provided they enter the report under that name.

## Who loses with each anti-pattern
**Whoever was already efficient.** In the flat cut, the area with no slack pays the same rate as the relaxed one. Charles Levine recorded the effect in 1979: efficient units are forced into much tougher choices [@raudla2013, p. 8]. They learn to store fat for next time.

**Whoever did the invisible work.** Someone who prevented spending before it existed appears in no before and after. A well-designed system has nothing to cut, and whoever designed it has nothing to tell.

**Whoever hears the number and plans with it.** Zélia hires teachers with the 300. If only 100 was real, the person who loses the post in September was not at the meeting in July.

**Whoever receives the cost that left the bill.** Reducing logs lowers the bill and lengthens the night of whoever is on call. The British auditors listed this among the false savings: cost pushed to another part of the public sector [@nao2010, p. 15].

## What the evidence supports
| Claim | What exists | Confidence |
|---|---|---|
| promised savings exceed those obtained | an experiment and large studies, in energy | high in energy; by analogy, in the cloud |
| declared savings fail when audited | government audits in the United Kingdom and the United States | high, for governments |
| choosing the best estimates leads to disappointment | a theorem | certain, within the assumptions |
| the flat cut is worse than the chosen one | a theorem with zero cost of information; specialists' opinion | depends on the cost of measuring |
| paying for savings inflates the baseline | two carbon markets | medium, by analogy |
| measuring cloud savings improves the result | we found no study with a comparison in this search | none |

The last row has to be said in a lesson that asks for measurement. We believe it by argument, and not by proof.

# agora
## A sheet to fill in before you switch anything off
Six rows, ten minutes, one per action that will appear in a report. The example is Lia's.

| Field | Filled in on 25 June | Why it is here |
|---|---|---|
| what will be done, by whom | stop 12 test servers, Lia | with no owner there is nobody to ask |
| what kind of money | cash | the three kinds do not add up |
| expected cost without the action | 600 + 0.08 per student, from twelve bills | it is the month nobody will see |
| what else changes in the period | holidays; discount in August | volume and price take the blame and the credit |
| who checks, and when | Rui, 5 August; again in October | whoever gains does not check alone |
| how long it holds | December, when the tests migrate | a saving with no date becomes a yearly promise |

The date at the top matters as much as the rest. A baseline written after the result is an explanation, and explanations adjust to whatever one wants to explain.

**When not to use it.** For small, clear actions. In a cash emergency, when you cut first and write afterwards, with the signature of whoever accepted the risk. And for choices you would make even if they saved nothing.

## A monthly report that fits in five lines
The book of savings is for the team. The board receives this, once a month. The example is for August, with the lesson's numbers.

1. **The bill was 855.** With the old system and the old price, it would have been 1,000.
2. **50 came from price**, through the discount Caio negotiated. **95 came from the stopped servers**, Lia's action, with a margin of about 20 either way.
3. **It holds until** December, when the tests move elsewhere.
4. **Still without proof:** the new video format. It lacks an owner until the 15th.
5. **It got worse:** the time to publish the tests went from 6 to 9 minutes. We are looking into it.

Three things were left out on purpose. The running total for the year, which adds up savings that have already expired. The chart of promises, which always goes up. And the name of whoever saved most, because that list rewards whoever had most slack to find.

The fifth line is the one that takes work, and the one that does most for trust. A report that never brings bad news teaches its reader to discount the good.

## Twenty per cent in thirty days, said out loud
The first pass answered that question in three sentences. Here is the whole conversation. It is invented, and each line uses a piece of the lesson.

**Zélia:** "I need 20% in thirty days. Ten from each area, and we will see about the rest."
**You:** "Is that 20% for this quarter's cash, or for next year's size?"
**Zélia:** "Cash. We have a payment in September."
**You:** "Then the deadline is real and the percentage is negotiable. How much money is missing?"
**Zélia:** "A hundred and fifty."
**You:** "Tests have slack of 160. Owner: Lia. We take 90 this week, with a way back within a day if anyone complains. Videos have 150, and I do not know how much of it is safe. I need ten days to find out."
**Zélia:** "What if I cut 10% from everyone today?"
**You:** "That saves 90 today as well. Enrolment ends up 30 below what it needs, in the week it opens. If you like, I will write it down that way and you choose."
**Zélia:** "I prefer the tests. And what is still missing?"
**You:** "I will bring it on Friday, with a range. And one request: do not take next year's budget away from the tests. Lia opened up the slack because she trusted it would not become a punishment."

Notice the three turns. The first question separates cash from size. The second swaps a percentage for money. The last protects the next round, because the ratchet theorem says that slack opened today is out of sight tomorrow.

## Exercises, from recognition to qualification
::: exercicio 1. What money is this?
Say whether it is cash, capacity or avoided cost, and which question is missing. (a) "We renegotiated: the planned rise was 12% and it ended at 4%." (b) "Same bill, 30% more orders." (c) "We deleted old copies, and the storage row fell by 40 a month."
:::
::: solucao
(a) Avoided cost. We need to know whether the 12% was in a contract or was the seller's opening offer.
(b) Capacity. We need to know whether part of the cost is fixed. If it is, growing 30% on the same bill may happen with no work at all.
(c) Cash. We need to check the retention rule for those copies, and whether anyone has tested restoring the ones that remain.
:::

::: exercicio 2. The bill went up, and did the team do well?
A shop has a cost of 900 fixed plus 0.05 per order. In November, 20,000 orders and a bill of 1,900. In December, 30,000 orders and a bill of 2,150. On 1 December a change went in. What is it worth? What would a report that compares with November say?
:::
::: solucao
The model gets November right: $900 + 0.05 \times 20,000 = 1,900$. December without the change: $900 + 1,500 = 2,400$. The saving is $2,400 - 2,150 = 250$. The naive report would show a *loss* of 250. Volume went up, and the plain comparison hid the entire credit. One warning remains: one right month does not confirm the model.
:::

::: exercicio 3. Three promises about 2,000
Three actions act on the same spending of 2,000 a month: 20%, 50% and 10%. How much do they promise added up? How much do they deliver together? How much was promised twice?
:::
::: solucao
Added up: $400 + 1,000 + 200 = 1,600$. Together: $1 - 0.8 \times 0.5 \times 0.9 = 0.64$, or 1,280. The difference is 320. If the 10% one is a commitment with a fixed amount, the sum changes: the discount only applies to the use that is left, and buying before reducing may leave a commitment with no use.
:::

::: exercicio 4. The house rate
Ten actions last year promised 800 and delivered 520. The new list promises 400. (a) What amount do you announce? (b) The three largest on the new list promise 250. Does the same rate suit them? (c) What would make you throw the rate away?
:::
::: solucao
(a) $520/800 = 65\%$, and 65% of 400 is 260. Announce it with a range, because ten actions say little.
(b) It is probably optimistic. The largest were chosen for being the largest, and selection brings upward error. If there are data, work out the rate only for those that were at the top.
(c) If the new actions are of another kind. A rate obtained by stopping servers says nothing about rewriting a system.
:::

::: exercicio 5. Show it: cut more from whoever feels it less
The loss of area $i$ when it gives up $c_i$ is $a_i c_i^2$. The areas must give up $B$ in total. (a) Show that the best cut is proportional to $1/a_i$. (b) With $a = (4;\ 1;\ 0.5)$ and $B = 90$, compare with cuts of 40, 30 and 20.
:::
::: solucao
(a) The loss is convex, and the minimum has equal derivatives: $2a_i c_i = \mu$. So $c_i = \mu/(2a_i)$, proportional to $1/a_i$. The sum equal to $B$ fixes $\mu$. No $c_i$ is negative, so the solution holds.
(b) The inverses are 0.25, 1 and 2, adding up to 3.25. The cuts: $90 \times 0.25/3.25 = 6.9$; then 27.7 and 55.4. The loss is $4 \times 6.9^2 + 27.7^2 + 0.5 \times 55.4^2 \approx 2,492$. The flat cut gives $6,400 + 900 + 200 = 7,500$, three times as much.
The most sensitive area also gives something up, and gives little. "Protecting" one area completely is rarely the best choice when the loss grows gradually.
:::

::: exercicio 6. Qualifying exam: the Jatobá transport cooperative
A fictional case, with data that disagree. From March to September, the cloud bill fell from 800 to 680 thousand a month. The FinOps team declares savings of 190 thousand a month: shutdowns, 70; rightsizing, 60; new discount, 40; "new architecture we did not need to buy", 20. In the period, trips fell by 10%. The discount, 5% on everything, came in during July. Engineering says 70% of the cost is fixed; finance says it is 40%. The app went down twice in August. The board wants to pay the team a bonus of 10% of the yearly saving and, in the same act, reduce the team's budget by the amount saved. Write the opinion, on one page.
:::
::: solucao
**The declared number does not fit in the bill.** The whole fall is 120, with volume helping. For 190 to be real, something else would have to have risen by 70 or more, and nobody pointed out what.

**How much does fit.** Separate volume, price and work under the two hypotheses:

| | 70% fixed | 40% fixed |
|---|---|---|
| March, with 10% fewer trips | 776.0 | 752.0 |
| the same, with a 5% discount | 737.2 | 714.4 |
| September's bill | 680.0 | 680.0 |
| effect of volume | 24.0 | 48.0 |
| effect of price | 38.8 | 37.6 |
| **effect of the technical work** | **57.2** | **34.4** |

The declared discount, 40, is right within a small margin. Shutdowns and rightsizing add up to 130 on paper and between 34 and 57 on the bill. Part of the distance is overlap, part is a promise that did not come true. The 20 is avoided cost and leaves the sum.

**About the outages in August.** They may be related to the rightsizing. Until that is known, the technical saving does not pass the criterion of being neutral to the service.

**Defensible answer A: reward, on another basis.** A bonus on whatever is confirmed in March, with twelve months of history and a baseline written by finance. Nothing on avoided cost. Half of the budget saved stays with the team for two years.
**Defensible answer B: no reward in money.** The bonus creates an interest in inflating the baseline, and the present measurement cannot bear that weight. Recognise the work in public, with the smaller number, and return part of the budget for improvements. It wins if the cooperative has nobody to do the checking.

**What no answer can keep** is the combination proposed: paying once and taking the budget away for ever. Within a year the team understands that saving is bad business.

| Criterion | Marks |
|---|---|
| notes that 190 does not fit in a fall of 120 | 2 |
| separates volume, price and work, under both hypotheses | 3 |
| takes avoided cost out of the sum | 1 |
| links the outages to the rightsizing without claiming the cause | 1 |
| sees the conflict between the bonus and the budget cut | 2 |
| says which data would settle the dispute between 70% and 40% | 1 |

The last point has a concrete answer: the bills for months with very different volumes. Marks are lost by anyone who picks one hypothesis out of sympathy for the department.
:::

## A research project that fits in one semester
**Question.** What fraction of the saving recommended by a cloud tool appears on the bill three months later?

**Method.** Keep the list of recommendations from one fixed day. Draw lots so that half are applied now and half wait three months. Compare the cost of each resource with what was predicted for it. The group that waits shows how much would have fallen by itself.

**Size.** If the ratio between obtained and promised varies from one action to another with a spread of 0.5, an assumed value, about 96 actions are needed to estimate the average with a margin of 0.1. Several actions from the same team resemble one another, and that calls for more.

**Threats.** Resources vanish for other reasons. Whoever applies them may choose the better actions first, which is why drawing lots matters. The price list may change halfway.

**Ethics.** Postponing a saving costs somebody money. Agree the maximum amount beforehand, and leave out any recommendation linked to security.

# lembrar
## The debate: demand proof, or let people get on with it?
::: debate In favour of demanding proof
Without a baseline, 62% of the amount examined by the British auditors could not be confirmed [@nao2010, p. 5]. Numbers without proof enter budgets, and budgets enter people's lives. Whoever does not measure repeats what did not work.
:::

::: debate In favour of measuring little
The counterfactual is an assumption too, now with decimal places. It can be hand-picked, like the starting year of a building. The demand for proof delays clear actions, rewards those who can write reports and drives away the changes that matter most, which are slow and hard to isolate.
:::

This lesson's position: the demand should grow with **what the number will decide**, and not with the size of the saving. An amount that only cheers the team up can be rough. The same amount, if it sets a bonus, a post or a contract, needs a baseline written beforehand and a check by someone who does not gain from it.

## What is still not known
::: aberto How much of the promised saving in the cloud comes true?
**Why it is open.** In energy, the question produced studies with a comparison group [@burlig2019]. About the cloud, we did not find a published equivalent in this search.
**How to investigate.** The research project in the previous part, repeated in several companies.
**Threat.** Companies that agree to take part are those that already measure well. It is the bias of the first partners [@allcott2015].
**What would change the conclusion.** A rate close to 100% would make the shrinking recommended here excessive.
:::

::: aberto Can we predict which savings will fail?
**Why it is open.** In the Californian schools, the authors tried and found no characteristics that predicted well which work would deliver what was promised [@burlig2019, p. 24-27].
**How to investigate.** Record, for each action, the type, the size, the age of the system and who made the estimate, and test on new actions the prediction made with the old ones.
**Threat.** With few actions, any pattern appears by chance.
**What would change the conclusion.** If the type of action predicted well, it would be worth having one rate per type.
:::

::: aberto Does letting the team keep part of the saving increase the saving?
**Why it is open.** Theory says yes [@weitzman1979]. The case of the agency that could keep its budget points the same way, with a single body [@liebman2010].
**How to investigate.** Different retention rules for areas chosen by lot, for two years, with the baseline written by another area.
**Threat.** Areas talk to one another, and whoever got the worse rule loses heart because of it.
**What would change the conclusion.** If savings grow together with higher budget requests, the gain is only apparent.
:::

## What would make this lesson change its mind
If someone shows that companies with a book of savings and a baseline decide no better than the others, half of this text becomes well-meant bureaucracy. If the realisation rate in the cloud is high and stable, the comparisons with energy will have misled. And if the flat cut, in a study with a comparison, does as well as the chosen one, the likely explanation is that measuring slack costs more than we supposed.

## Five questions to take to the next meeting
1. Did volume go up or down between the two months? The answer says which side the error is on.
2. Who wrote the baseline, on what day, and what does that person gain from the result?
3. Is it cash, capacity or avoided cost?
4. Which other action on the list touches the same spending?
5. If we save this, what happens to the budget of whoever saved it?

The fifth is the one asked least. The other four protect the number. It protects the people on whom the next number depends.
