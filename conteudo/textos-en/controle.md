# ideia
## The chart was born to stop too much fixing
Around 1920, Western Electric made telephone equipment and learned an awkward lesson: adjusting the machine every time the result strayed from the average could increase the variation. What was missing was a rule to say when to act and when to leave things alone. The problem was handed to the physicist Walter Shewhart, who answered in 1924 with the control chart [@eisenhart2008].

Notice the order of the story. The chart is usually presented as an alarm, something that tells you to act. It was also born as a brake, something that tells you to stop. The manager at Banco Alameda, who asked for an explanation of every rise, was doing with reports what the factory did with screws.

Churchill Eisenhart, who wrote Shewhart's scientific biography, points to another break with the statistics of the day. The custom was to pile the measurements together and work out average and spread, with no regard for the order in which they appeared. The chart puts the points in time [@eisenhart2008]. Order is information, and the part on the inner workings shows how much is lost without it.

## A special cause is one worth looking for
The first pass called whatever falls outside the limits a signal. We still have to say what is on the other side of the signal. Shewhart gave the word a definition that almost nobody repeats.

::: definicao Assignable cause, according to Shewhart [@shewhart1939, p. 30]
A cause of variation that can be found by experiment without costing more than it is worth to find it. Today people also say **special cause**.
:::

The definition does not mention physics or probability. It talks about money and effort. The author draws the consequence himself: an assignable cause today may stop being one tomorrow, if the cost of looking for it or the value of finding it changes [@shewhart1939, p. 30]. At Banco Alameda, a three-minute delay from a slow network is common variation for as long as nobody can measure the network. On the day the network starts being measured for nothing, the same delay gets a name.

This leads to a reading that helps anyone who leads: **the border between common and special is chosen by whoever investigates, with the budget they have**. The process does not come with a label.

Mohammed and colleagues, at the University of Birmingham, get close to this by another route. For them, the classification matters because it points to the action. Common variation asks for a change in the whole process. Special variation asks you to find and treat that cause [@mohammed2001, p. 463-464]. Their example is a person's signature: five of your signatures never come out the same, and complaining about the third does not improve your handwriting.

::: debate Do common and special belong to the world or to the observer?
**To the world.** In many textbooks, the process has a stable system of small causes, and the special cause comes from outside it. The task is to discover which is which.

**To the observer.** Stefan Steiner and Jock MacKay, at the University of Waterloo, ask how a common cause today becomes a special one tomorrow, and whether a stable process, a predictable process and a process in control are the same thing. They note that the most widely used books do not agree even on the definitions. And they give the counterexample: the manager who looks at weekly scrap sees a very stable process; the person who measures five parts an hour sees chaos [@steiner2000, p. 371-372].

**What remains.** The two positions can live together in practice, as long as the chart says where you are looking from: which measure, how often, grouped how. "Stable" without that complement is an unfinished sentence.
:::

## Two errors, and no chart escapes both
Anyone who reads a number that varies can go wrong in two ways. They can treat chance as a cause, which is the case of Mauro's Tuesday. Or they can treat a cause as chance, which would be shrugging at Wednesday. Shewhart sets these errors beside the ones Jerzy Neyman and Egon Pearson described for statistical tests, and warns that they look alike in form and differ in content [@shewhart1939, p. 39-40].

| What happened | The team investigates | The team lets it pass |
|---|---|---|
| Nothing different | **Error 1**: hours spent and a made-up cause | Right |
| A cause worth finding | Right | **Error 2**: the cause goes on acting |

The two errors pull in opposite directions. Narrow limits increase the first; wide limits increase the second. Somebody who promises to remove both is selling something. What you choose is the proportion between them, and the choice depends on what each one costs. The part with the calculation shows how to do it.

## The word control has three meanings in the same sentence
Shewhart warns that "statistical control" names three things: a **state** of the process, an **operation** that people carry out and a **judgement** that people make [@shewhart1939, p. 8]. Mixing them produces empty sentences, such as "the process is under control because we have a chart".

- The **state** is what you want: a process that is predictable within a band.
- The **operation** is the work: measure, group, draw, look for the cause when the criterion goes off, remove it and start again. Shewhart describes it as continuing and self-correcting [@shewhart1939, p. 37-38].
- The **judgement** is the final sentence, "we can count on this". It demands far more data than the operation.

Having a chart on the wall is having the material for the operation. If nobody looks for causes when it goes off, there is no operation. And if there are few points, no judgement is possible. Shewhart says he never found a case in which control had been declared on the strength of a small sample and the declaration did not later prove false [@shewhart1939, p. 36].

The name is off-putting for another reason. "Control" brings to mind the surveillance of people. Here, what is under control is the process. A team that hears "we are going to put you on a control chart" is right to worry, and the part on what goes wrong comes back to this.

## The same drawing lives in dengue surveillance
The tool left the factory long ago. In Brazil, a relative of it decides when a city goes on alert. The **control diagram** for dengue compares each week's cases with a band built from previous years, called the endemic channel. In December 2026, the Ministry of Health used that diagram to report that dengue incidence had passed the upper limit of the channel in every region of the country [@ms2026].

The likeness helps you to understand, and so does the difference. The reconciliation at Banco Alameda ought to be the same every morning. Dengue has a season: January and July cannot share a limit. That is why the diagram has a band for each week of the year. The general rule that follows holds for sales, support calls and file volumes: **compare each point with its peers**. Monday with Monday, December with December.

The diagram also shows that choosing the baseline is a political and a technical decision at once. Which years count as normal? A city in the state of São Paulo answered one way, watched the instrument lose its use and changed the answer. The case is in the part on what goes wrong.

## Why three, and not two or four
The number three has two defences, and they are not the same.

The **economic defence** is Shewhart's. He found, in many industrial processes, that three deviations roughly balanced the cost of looking for nothing and the cost of failing to notice. And the rule does not require you to know the shape of the data [@eisenhart2008].

The **probability defence** starts from the chance of a false alarm. In 1935, the British standard adopted the chart with a different ruler: outer limits worked out so that chance would cross each of them once in a thousand, and inner limits as a warning [@eisenhart2008]. Those who follow this line choose the risk first and then work out the distance.

When the data is bell-shaped and each point is an average of several values, the two rulers nearly coincide. When the data is skewed, they part, and the three-deviation one starts shouting more often [@eisenhart2008]. That is what happened in the challenge in the first pass, where the skewed times gave 18.1 false alarms in a thousand days.

Shewhart took care to separate his criterion from a significance test. The test is a deduction: once the premises are accepted, the probability comes out as precisely as you like. The control limit is a bet about the world, which only experience confirms: when it goes off, is a cause really found? [@shewhart1939, p. 30-31]. Decades later, William Woodall still listed the relationship between charts and hypothesis tests among the most intense disputes in the field [@woodall2000]. Steiner and MacKay replied, in the same issue of the journal, that the quarrel has no effect on practice [@steiner2000, p. 372].

This lesson takes a middle position, and it is our own. Probability is there to compare rules and to forecast how many false alarms arrive each year. Economics is there to choose the rule. And experience, kept in a log of alarms, is there to tell you whether the choice was any good.

## Limit, target and contract are three lines
The most expensive confusion is to draw on the same chart lines that come from different places and treat them as one. The NIST handbook separates the control limit from the specification limit [@nistpmc32]; life in a company adds a third line.

| Line | Where it comes from | What crossing it means | Who answers |
|---|---|---|---|
| Control limit | From the data of the process itself | Something changed | Those who know the daily work |
| Target | From what somebody wants | We are not there yet | Those who can change the process |
| Deadline in a contract or rule | From an agreement with another party | There is a consequence, even with no new cause | Whoever signed |

The three can disagree on the same day. A reconciliation of 48 minutes is inside the limits (37.4 to 49.8), far from a target of 30 and over a contract of 45. The answer to each line is different: do not look for the culprit of the day, redesign the process and tell the party affected. Using the target as a control limit produces Mauro's situation: every day becomes an exception.

Comparing what the process does with what somebody needs has a name of its own, **process capability**, and NIST asks for about 50 independent values before its indices mean anything [@nistpmc16]. First you check whether the process is stable; only then do you ask whether it is good enough. An index worked out on a process that changes level halfway through describes a process that never existed.

## Neighbours the chart is confused with
- **Line chart.** It shows the order and has no limits. With the median drawn in, it already lets you test runs, and it is a good start.
- **A/B test.** It compares two groups in an experiment. The chart follows a single process, with no comparison group.
- **Error budget.** It says how much failure was agreed with the users. It is a target with a consequence, the subject of [aula:slo].
- **Anomaly detector.** A family of programs that learn what is normal from plenty of data. The chart is its oldest and most readable member.
- **Definition of the measure.** If two people time the same morning and write down different figures, the chart shows the variation between the people. That is settled beforehand, in [aula:operacional].

# imagine
## How far the bus takes you
**Where it works.** You learned the limits from ordinary journeys and not from the timetable at the stop. That is how the chart works: the band comes from what happens, and not from what was promised.

**Where it misleads.** Your journeys are not independent. Roadworks on the avenue stretch Monday, Tuesday and Wednesday in one go. In that case, three slow days in a row tell a single story, and treating them as three separate pieces of evidence overstates the certainty. The part on days that drag each other along does that sum.

**What it hides.** You remember the 75-minute journey and forget the ones of 41. The mind records what gave it a fright, and so the limits it invents tend to be worse than the ones on the sheet. The story also hides whose time it is: 45 minutes may be "the usual" for the bus company and an hour less sleep for someone who takes two buses. Saying that a process is stable does not say that it is fair.

# preveja
## Intuition sees a pattern where there is chance
The question in the first pass had some bait in it: Tuesday was the slowest day so far. A record draws attention, and the mind asks for a story. Amos Tversky and Daniel Kahneman described the mechanism in 1974. To judge whether something came from a process, we compare how the result looks with the idea we have of the process, and that shortcut leads to predictable errors [@tversky1974].

The effect in meetings has a familiar form: people expect chance to look shuffled, with no runs. Chance produces runs. In a series of 24 points with no change at all, it is normal to see seven or even eight in a row on the same side of the median. Jacob Anhøj and Tore Wentzel-Larsen only treat a run as suspicious above eight, for a series of that size [@anhoj2018].

::: exemplo Four predictions that fail
**"It went up three times in a row, so it is a trend."** The trend rule is taught on many courses. Anhøj and Anne Vingaard Olesen tested it by simulation and concluded that it is virtually useless for detecting slow climbs, the very job it was created for [@anhoj2014].

**"It broke the record, so something happened."** If the days are independent and nothing changes, day 25 has a one in 25 chance of being the slowest of all. In a company with a hundred indicators, four break their record today for no reason whatever.

**"It got worse after the change, so it was the change."** Perhaps. Ask where the number would be without it. The honest answer is usually a band.

**"The more charts, the sooner we find out."** Each chart brings its own false alarms, and they add up.
:::

## Twelve charts, eight alarms a year with no cause
Do the sum for the last prediction. With bell-shaped data and known limits, the chance of a point falling outside three deviations is 0.0027. A team that looks at 12 charts a day, 250 days a year, looks at 3,000 points. You expect $3000 \times 0.0027 \approx 8$ false alarms a year.

The number changes the conversation. Eight pointless visits are bearable. If the same team uses two deviations "to catch things early", the chance rises to 0.0455 and the year brings 137 alarms with no cause, more than one every two working days. After a month of that, nobody gets up from their chair. Rob Ewaschuk, in a chapter on practice at Google, recommends that every alert that wakes somebody should call for an action and require thought, because a person can only react with urgency a few times a day [@ewaschuk2016]. The subject continues in [aula:custoalerta].

## The small ones win and lose every prize
Ask somebody to explain why the schools with the best marks are small. They will talk about attention and close relationships. Then ask why the schools with the worst marks are small too. Both things can be true at once without size helping or hindering.

The reason is a sum. The average of $n$ independent cases has a deviation of $\sigma/\sqrt{n}$. Those with few cases swing more, up and down. In a ranked list, the extremes go to the small ones.

| Requests per month | True rate | Band where chance alone puts it |
|---|---|---|
| 50 | 10% | from zero to 22.7% |
| 400 | 10% | from 5.5% to 14.5% |
| 5,000 | 10% | from 8.7% to 11.3% |

A unit with 50 requests can come first one month and last the next without changing a thing. For this, Spiegelhalter proposed a funnel-shaped drawing: the size of the unit along the bottom, the result up the side, and limits that narrow as the size grows. He presents it as a close relative of Shewhart's chart and as a remedy for the league table, which ranks what has no rank [@spiegelhalter2004].

The wrong prediction here is a silent one. Nobody says "small units vary more". They say "that unit is erratic", and being erratic becomes a character trait of the people who work there.

::: experimento Twenty coins and a meeting
Gather four to six people. Each one tosses a coin ten times and writes down the number of heads. Do five rounds, one per "month". Draw each person's line on a board, with their name.

Now hold the results meeting. Whoever had the fewest heads this month explains what happened. Whoever had the most shares the secret. Ask for an action plan. Within minutes the room is laughing, and then somebody usually remembers a real meeting.

Close with the sum. With ten tosses, the centre is 5 and the deviation is 1.6. The three-deviation band runs from 0.3 to 9.7: nearly everything fits inside it. Ask which company indicator resembles the coin.
:::

## Chance hardly ever appears in the reports
Perhaps boards and directors already know all this and draw the band. Kelly Ann Schmidtke and colleagues went to check. They drew 30 hospital organisations at random from the English public service and opened the papers taken to the board. There were 1,488 charts on quality and safety. Only 88, or 6%, showed the role of chance in any way. Of the 72 with control lines, 6 said how far out the lines had been drawn [@schmidtke2016].

The sample is from one country, one sector and one period. The exercise, though, is one you can repeat in an afternoon: open your directors' latest presentation and count how many charts let you tell news from noise.

# rodar
## What the process does when nobody touches it
Aline and Mauro's week fits in a small model. The time of the reconciliation on day $t$ is a level $\mu$ plus some noise:

$$ X_t = \mu + \varepsilon_t, \qquad E[\varepsilon_t] = 0, \qquad \text{Var}(\varepsilon_t) = \sigma^2 $$

If the noise on different days is unrelated, the process is stable in the strongest sense. A special cause is anything that changes $\mu$ or $\sigma$: a duplicated file on Wednesday, a new system from day 11.

The model already answers Regina's question, "why did it go up yesterday?". When nothing changes, the answer is $\varepsilon_t$: a heap of small things that nobody will find at the price they are willing to pay.

## Fixing things every day doubles the variation
Now put into the model somebody who reacts. Imagine a process with an adjustment knob. Every day the person looks at how far the result was from the aim and turns the knob by the same amount, the other way. It looks like diligence.

::: teorema Daily readjustment doubles the variance
Let $X_t = a_t + \varepsilon_t$, with $\varepsilon_t$ independent, mean zero and variance $\sigma^2$, and $a_t$ the adjustment in force, with an aim of zero. If $a_{t+1} = a_t - X_t$, then, from the second day on, $\text{Var}(X_t) = 2\sigma^2$.
:::

::: demonstracao
Replace $X_t$ by its definition: $a_{t+1} = a_t - (a_t + \varepsilon_t) = -\varepsilon_t$. The new adjustment is yesterday's noise with its sign changed. So $X_{t+1} = -\varepsilon_t + \varepsilon_{t+1}$. The two terms are independent, and their variances add: $\text{Var}(X_{t+1}) = \sigma^2 + \sigma^2 = 2\sigma^2$.
:::

The standard deviation grows by a factor of $\sqrt{2}$, about 41%. Whoever tried to get it right every day made the result nearly half as bad again, and each separate adjustment looked sensible. William Edwards Deming made this demonstration popular with a funnel and a small ball, and Mustafa Shraim took it into the classroom with a toy catapult: teams of students who adjusted after every launch were compared with the same device left alone [@shraim2018].

The theorem has a limit worth stating. It assumes that the untouched process is well centred and that the days are independent. If the level wanders on its own, slowly, adjusting helps. A thermostat adjusts all the time and does good. The difference is knowing whether there is something that persists until tomorrow. Yesterday's noise does not persist; a step does.

Not every reaction has a knob. Mauro did not turn anything: he wrote a report. The theorem does not apply to the letter. What applies is the administrative version: each report creates a rule, an extra check, a new notice. After thirty Tuesdays, the process is full of patches for problems that never existed, and the patches vary too. This reading belongs to the lesson.

## After the scare, the number improves by itself
The day after the 57-minute Wednesday was a Thursday of 44. Suppose that, on Wednesday evening, Regina had given everyone a telling-off. On Thursday she would have had proof that telling-offs work.

The phenomenon is called **regression to the mean**. If the days are independent, the best guess for tomorrow is $\mu$, whatever today's result was. After a very bad day, the next tends to be better. After a very good day, it tends to be worse. Anyone who punishes the bad ones and praises the good ones learns, from true data, a false lesson: punishing improves things and praising spoils them.

Nelson Repenning and John Sterman, at MIT, describe a relative of this trap in companies. The manager puts the poor result down to lack of effort, increases the pressure, sees a short-term improvement and confirms the mistaken attribution. They call it the self-confirming attribution error [@repenning2001, p. 77]. In their case, the improvement is real and comes from cutting maintenance and learning. In regression to the mean, it does not even need to exist. The two traps push the same way, towards blaming people.

```svg alt="Twelve days around 44 minutes with a peak of 57; right after the peak a line is marked as a meeting, and the following days return to the centre" legenda="The peak, the meeting and the improvement, in that order. Cover the pink line with a finger: the next points stay where they were. To show an effect, the meeting would have to change the level, and not the next day."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="106" width="372" height="94" fill="#13241f"/><path d="M14 106H386" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><path d="M14 155H386" stroke="#94a3b8" stroke-width="1.5"/><path d="M28 160L58 144L88 168L118 152L148 136L178 160L208 48L238 152L268 160L298 144L328 168L358 152" fill="none" stroke="#6aaeff" stroke-width="2.5"/><circle cx="28" cy="160" r="4" fill="#6aaeff"/><circle cx="58" cy="144" r="4" fill="#6aaeff"/><circle cx="88" cy="168" r="4" fill="#6aaeff"/><circle cx="118" cy="152" r="4" fill="#6aaeff"/><circle cx="148" cy="136" r="4" fill="#6aaeff"/><circle cx="178" cy="160" r="4" fill="#6aaeff"/><circle cx="208" cy="48" r="7" fill="#fb8b8b"/><circle cx="238" cy="152" r="4" fill="#6aaeff"/><circle cx="268" cy="160" r="4" fill="#6aaeff"/><circle cx="298" cy="144" r="4" fill="#6aaeff"/><circle cx="328" cy="168" r="4" fill="#6aaeff"/><circle cx="358" cy="152" r="4" fill="#6aaeff"/><path d="M223 30V206" stroke="#f472b6" stroke-width="2" stroke-dasharray="3 5"/><text x="230" y="40" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">meeting</text><text x="198" y="44" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">57</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M208 48L238 152L268 160"/></circle><text x="230" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">manager objects</text><text x="382" y="97.60000000000002" font-size="15" fill="#facc15" text-anchor="end">limit</text><text x="200" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">The return to 44 was to be expected.</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">Meeting or not, tomorrow tends to the centre.</text></svg>
```

The chart does not remove the regression. It makes it visible, because it shows that the return to 44 was already expected. And it gives you a better test than "it improved after the meeting": did the level change and **stay** changed?

## How many days until the alarm
An alarm rule has two numbers that matter. How long it stays quiet when nothing changes, and how long it takes to go off when something does. Both come from the same sum.

::: teorema The average time to the alarm is the inverse of the daily chance
If each day has, independently, a chance $p$ of falling outside the limits, the number of days until the first alarm has mean $1/p$.
:::

::: demonstracao
Call the mean we want $m$. The first day is always spent. With chance $p$, it is over. With chance $1-p$, the process starts again in the same way and there are, on average, $m$ days still to go. So $m = 1 + (1-p)m$, and hence $pm = 1$.
:::

With three-deviation limits and bell-shaped data, $p = 0.0027$ and the mean is 370 days. The mean misleads a little, because the distribution is very stretched: half of the first false alarms arrive before day 257.

And when the level really rises? The table gives the average time to the warning for a jump that persists. The right-hand column uses another rule, the **cumulative sum**, which keeps gathering small deviations instead of looking at one day at a time. We set the two so that they have almost the same number of false alarms. The figures are the lesson's own; the one for the ordinary chart is exact, and the one for the sum comes from 20 thousand simulations.

| Jump in level | Three-deviation chart | Cumulative sum |
|---|---|---|
| None | 370 days | 368 days |
| Half a deviation | 155 days | 35 days |
| One deviation | 44 days | 10 days |
| Two deviations | 6 days | 4 days |
| Three deviations | 2 days | 2.5 days |

Bring this to the bank. One deviation, there, is 2.1 minutes. If the reconciliation starts taking 46 minutes instead of 44, and stays that way, the chart on the wall takes 44 working days to say so, two months of work. The decision in the lesson accepts that price in writing. Now you know how much it is.

```svg alt="Bars with the days until the warning: half a deviation, 155 against 35; one deviation, 44 against 10; two deviations, 6 against 4" legenda="Solid bar, the ordinary chart; dashed bar, the cumulative sum. The gap between them is wide for small changes and almost vanishes for large ones. Both rules raise the same number of false alarms."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">days until the warning, on average</text><text x="14" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">a rise of half a deviation</text><rect x="14" y="66" width="310" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="332" y="80" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">155</text><rect x="14" y="86" width="70" height="16" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="92" y="100" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">35</text><text x="14" y="128" font-size="15" fill="#a9b7c6" text-anchor="start">a rise of one deviation</text><rect x="14" y="136" width="88" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="110" y="150" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">44</text><rect x="14" y="156" width="20" height="16" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="42" y="170" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10</text><text x="14" y="198" font-size="15" fill="#a9b7c6" text-anchor="start">a rise of two deviations</text><rect x="14" y="206" width="12" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="220" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">6</text><rect x="14" y="226" width="8" height="16" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="30" y="240" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">4</text><rect x="14" y="264" width="20" height="14" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="42" y="277" font-size="15" fill="#e6edf3" text-anchor="start">three deviations</text><rect x="206" y="264" width="20" height="14" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="234" y="277" font-size="15" fill="#e6edf3" text-anchor="start">cumulative sum</text></svg>
```

The cumulative sum has a property that is rare in management methods: an optimality theorem. George Moustakides proved in 1986 that, in a well-defined sense, no other stopping rule detects the change better than Ewan Page's [@moustakides1986]. "Well-defined" carries weight: the proof needs to know what the process is before and after. NIST recommends it for jumps of two deviations or less and admits that it is less intuitive [@nistpmc323]. For a team that has never used any chart, starting with the ruler everybody understands is still a good trade.

## The cumulative sum done by hand
The name is more frightening than the sum. Choose the centre, 44, and a tolerance of half a deviation, which here is 1 minute. Every day, add to the total whatever the time was over 45. If the total goes below zero, return it to zero. When it passes 10 minutes, close to five deviations, raise the alarm.

Suppose the reconciliation has become two minutes slower and nobody knows.

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Minutes | 46 | 45 | 47 | 48 | 46 | 47 | 45 | 48 |
| Over 45 by | 1 | 0 | 2 | 3 | 1 | 2 | 0 | 3 |
| Total | 1 | 1 | 3 | 6 | 7 | 9 | 9 | 12 |

On the eighth day the total passes 10. None of the eight values came near 49.8, and the ordinary chart would have stayed silent. The sum remembers what the chart forgets: it keeps the small deviations that all point the same way.

Notice what is lost. The total is not in minutes of reconciliation, and anyone who looks at the paper does not see "a day of 57". That is why many people use both: the ordinary chart on the wall, for the scare, and the sum in the spreadsheet, for the slow change. If you use both, add up the false alarms of both.

## How much an alarm is worth: the sum Shewhart asked for
The economic definition of a cause can become a decision. A point fell outside. Is it worth investigating? Three numbers are needed: the chance that there really is a cause, what you gain by finding it and what it costs to look.

The first comes from Bayes' rule. Suppose that a cause that shifts the time by two deviations turns up on 1 day in every 100. On a day with the cause, the chance of the point falling outside the limits is 0.159. On a day without, 0.0027. The ratio between the two is 59: the alarm multiplies by 59 the odds that there is a cause.

$$ \frac{0.01}{0.99} \times 59 \approx 0.59 \quad\Rightarrow\quad P(\text{cause} \mid \text{alarm}) = \frac{0.59}{1.59} \approx 37\% $$

Even with a good rule, almost two in every three alarms from this process would be false. That surprises people who read "99.7% confidence" and think the alarm is right 99.7% of the time. They are different questions: one starts from the untouched process, the other from the alarm.

| Size of the shift | Cause on 1 day in 100 | Cause on 5 days in 100 |
|---|---|---|
| One deviation | 8% | 31% |
| Two deviations | 37% | 76% |
| Three deviations | 65% | 91% |

The decision rule is short: investigate when the chance of a cause, times the gain from finding it, exceeds the cost of looking. If looking costs 1 hour and finding saves 8, an alarm at 37% is worth $0.37 \times 8 \approx 3$ hours, and it pays. If finding saves only 2 hours, it is worth 0.74 and does not pay.

Anhøj and Wentzel-Larsen use the same idea to compare rules. In series of 10 points with a two-deviation jump that persists, the three-deviation rule multiplied the odds by 28 when it went off and divided them by 5 when it stayed quiet. Adding more rules strengthens the silence and weakens the alarm [@anhoj2018]. With many rules, "it did not go off" comes to mean more, and "it went off" comes to mean less.

## Change the costs and watch the limit move
The program below puts it all together. It looks for the distance that minimises the cost per day, adding the hours spent on false alarms to the hours lost while a change of 1.5 deviations goes unnoticed. We assume one change every 100 days. The costs are invented.

```python rodar
from statistics import NormalDist

F = NormalDist().cdf


def chance(k, jump=0.0):
    return F(-k - jump) + 1 - F(k - jump)


def cost(k, alarm, delay):
    false_ones = chance(k) * alarm
    waiting = 0.01 * delay / chance(k, 1.5)
    return false_ones + waiting


cases = [
    ("costly alarm, cheap delay", 8, 0.5),
    ("both about the same", 4, 1),
    ("cheap alarm, costly delay", 1, 4),
]
limits = [x / 10 for x in range(10, 46)]

for name, alarm, delay in cases:
    k = min(limits, key=lambda x: cost(x, alarm, delay))
    print(f"{name}: {k} deviations")
    print(f"  with 3 deviations: {cost(3, alarm, delay):.3f} h/day")
    print(f"  at the best:       {cost(k, alarm, delay):.3f} h/day")
```

Read the last line of each case. When the alarm is expensive and the delay is cheap, the best limit is close to the traditional three deviations, and using 3 makes almost no difference. When the delay is very expensive, the best limit drops to about two, and insisting on 3 costs more than three times as much. Three is a good guess for people who do not know the costs. Those who do should do the sum.

Swap in your own numbers. If the result changes little, stop arguing about the rule. If it changes a lot, the missing argument is about cost, and not about statistics.

## What to do when the point falls outside
The chart ends at the alarm, and the work begins there. This script fits in the hour the Banco Alameda team set aside. It is the lesson's own proposal, put together from the failures the studies describe.

1. **Check the measurement before the process (5 min).** Was the clock right? Did somebody type 57 instead of 47? Mohammed and colleagues also say to start with the data collection when a unit falls outside [@mohammed2001, p. 466].
2. **Freeze what will vanish (10 min).** System log, list of files, who was there. By tomorrow memory will have made up a coherent story.
3. **Ask what was different, and not whose fault it was (15 min).** "Different" is compared with other days. "Fault" is compared with nothing.
4. **Look for the same difference on an ordinary day (15 min).** This is the step almost everyone skips. If the file also arrived twice on three days that took 43 minutes, it does not explain the 57.
5. **Write one of three sentences (5 min).** "Found, and the cause was removed." "Found, and not worth removing." "Not found."
6. **Decide about the baseline (5 min).** A day with a known and removed cause leaves the calculation of the limits. A day with no known cause stays.

Step 6 carries a temptation. Removing every ugly day from the baseline makes the limits narrow and pretty, and the next month full of alarms. The rule that protects you is the one written there: only a day with a cause **and** a remedy leaves the baseline.

# linhas
## Where the 1.128 comes from
The margin in the first pass divides the average jump by 1.128. The constant looks magical and fits in a short proof.

::: teorema The average jump measures the standard deviation
If $X_1$ and $X_2$ are independent, normal, with the same mean and standard deviation $\sigma$, then $E\lvert X_1 - X_2 \rvert = \dfrac{2}{\sqrt{\pi}}\,\sigma \approx 1.128\,\sigma$.
:::

::: demonstracao
The difference $D = X_1 - X_2$ is normal, with mean zero and variance $\sigma^2 + \sigma^2 = 2\sigma^2$. For a normal variable with mean zero and deviation $s$, the absolute value has mean $s\sqrt{2/\pi}$, as the integral shows:

$$ E\lvert D \rvert = 2\int_0^\infty \frac{x}{s\sqrt{2\pi}}\, e^{-x^2/(2s^2)}\,dx = \frac{2s}{\sqrt{2\pi}} = s\sqrt{\frac{2}{\pi}} . $$

With $s = \sigma\sqrt{2}$, the result is $2\sigma/\sqrt{\pi}$.
:::

The proof uses three assumptions: independent days, a bell shape and a constant level **between one day and the next**. The third is the most interesting. The level can change in the middle of the series and the damage is small, because only one of the jumps crosses the change. That is why the sum uses jumps, and not the spread of all the days.

## The same series, measured with two rulers
Go back to the 20 days in the part where the limits came out too wide. The first pass repaired the error by separating the first ten. There is a second repair, and it teaches more: keep the 20 days and change the ruler.

Add up the jumps over the 20 days. Inside the first half, 13. Between day 10 and day 11, 9. Inside the second, 13. That is 35 minutes in 19 jumps, an average of 1.84. The margin is $3 \times 1.84 \div 1.128 = 4.9$, and the band around the average of 48 runs from 43.1 to 52.9. Eight of the 20 days fall outside it.

```svg alt="Two charts with the same 20 days. In the top one the limits run from 34.5 to 61.5 and no point is outside. In the bottom one they run from 43.1 to 52.9 and eight points are outside" legenda="At the top, the step widened the limits until it fitted inside them. At the bottom, the limits come from the jumps between neighbouring days, and the large yellow points are left outside."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="32" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">ruler: spread of all 20 days</text><rect x="14" y="43.1" width="318" height="91.8" fill="#17202c"/><path d="M14 43.1H332M14 134.9H332" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><path d="M24 102.6L40 106.0L56 99.2L72 102.6L88 109.4L104 102.6L120 99.2L136 106.0L152 102.6L168 106.0L184 75.4L200 72.0L216 78.8L232 75.4L248 68.6L264 75.4L280 78.8L296 72.0L312 75.4L328 72.0" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="24" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="40" cy="106.0" r="3.5" fill="#6aaeff"/><circle cx="56" cy="99.2" r="3.5" fill="#6aaeff"/><circle cx="72" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="88" cy="109.4" r="3.5" fill="#6aaeff"/><circle cx="104" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="120" cy="99.2" r="3.5" fill="#6aaeff"/><circle cx="136" cy="106.0" r="3.5" fill="#6aaeff"/><circle cx="152" cy="102.6" r="3.5" fill="#6aaeff"/><circle cx="168" cy="106.0" r="3.5" fill="#6aaeff"/><circle cx="184" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="200" cy="72.0" r="3.5" fill="#6aaeff"/><circle cx="216" cy="78.8" r="3.5" fill="#6aaeff"/><circle cx="232" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="248" cy="68.6" r="3.5" fill="#6aaeff"/><circle cx="264" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="280" cy="78.8" r="3.5" fill="#6aaeff"/><circle cx="296" cy="72.0" r="3.5" fill="#6aaeff"/><circle cx="312" cy="75.4" r="3.5" fill="#6aaeff"/><circle cx="328" cy="72.0" r="3.5" fill="#6aaeff"/><text x="338" y="48.10000000000001" font-size="15" fill="#fb8b8b" text-anchor="start">61.5</text><text x="338" y="139.9" font-size="15" fill="#fb8b8b" text-anchor="start">34.5</text><text x="14" y="182" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">ruler: jump from one day to the next</text><rect x="14" y="222.3" width="318" height="33.3" fill="#17202c"/><path d="M14 222.3H332M14 255.7H332" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><path d="M24 252.6L40 256.0L56 249.2L72 252.6L88 259.4L104 252.6L120 249.2L136 256.0L152 252.6L168 256.0L184 225.4L200 222.0L216 228.8L232 225.4L248 218.6L264 225.4L280 228.8L296 222.0L312 225.4L328 222.0" fill="none" stroke="#6aaeff" stroke-width="2"/><circle cx="24" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="40" cy="256.0" r="5.5" fill="#facc15"/><circle cx="56" cy="249.2" r="3.5" fill="#6aaeff"/><circle cx="72" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="88" cy="259.4" r="5.5" fill="#facc15"/><circle cx="104" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="120" cy="249.2" r="3.5" fill="#6aaeff"/><circle cx="136" cy="256.0" r="5.5" fill="#facc15"/><circle cx="152" cy="252.6" r="3.5" fill="#6aaeff"/><circle cx="168" cy="256.0" r="5.5" fill="#facc15"/><circle cx="184" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="200" cy="222.0" r="5.5" fill="#facc15"/><circle cx="216" cy="228.8" r="3.5" fill="#6aaeff"/><circle cx="232" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="248" cy="218.6" r="5.5" fill="#facc15"/><circle cx="264" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="280" cy="228.8" r="3.5" fill="#6aaeff"/><circle cx="296" cy="222.0" r="5.5" fill="#facc15"/><circle cx="312" cy="225.4" r="3.5" fill="#6aaeff"/><circle cx="328" cy="222.0" r="5.5" fill="#facc15"/><text x="338" y="227.34" font-size="15" fill="#34d399" text-anchor="start">52.9</text><text x="338" y="260.65999999999997" font-size="15" fill="#34d399" text-anchor="start">43.1</text><text x="200" y="316" font-size="15" fill="#e6edf3" text-anchor="middle">The same 20 days. Only the ruler changed.</text></svg>
```

The wrong ruler used the overall spread, 4.5 minutes per deviation, which already contains the step. The right ruler used the variation from one day to the next, 1.6. The gap between the two is itself a signal: in a stable process, both would give almost the same value. Here is a check that fits in one line of a spreadsheet. Work out the two deviations. If the overall one is much larger than the one from the jumps, the level has moved.

## A ruler that needs no arithmetic
There is a third way to read the same 20 days, and it only asks for paper. Draw the middle line, at 48. Count the longest run of days on the same side: ten below and ten above. Count how many times the line crosses the middle: once.

Anhøj and Wentzel-Larsen give the limits for chance. The longest run should not exceed $\log_2(n) + 3$, rounded, which for 20 points gives 7. The crossings behave like a coin tossed $n-1$ times [@anhoj2018], and with 20 points fewer than 6 already suggests a change [@anhoj2014]. Ten is more than seven, one is less than six: both counts expose the step.

This test uses no mean, no deviation and no bell shape. In return, it is blind to a single strange day. A good order of work, close to the one the pair suggest, is: first the runs, to find out whether there is one level only; then the limits, to watch over that level.

## Order is half the information
Shewhart gave this demonstration with real data. He had 204 measurements of the resistance of an insulating material, in the order in which the pieces were made. Grouped in fours, they pointed to special causes, which further research found and removed. Then he wrote the same 204 numbers on chips, mixed them in a bowl and drew them out. The chart of the shuffled numbers showed nothing [@shewhart1939, p. 31].

Same mean, same spread, same values. The whole signal was in the order. Keep that story for the next time somebody sends "the average and the deviation for the month" without the series. What is missing is not a detail.

It also explains why a histogram does not replace the chart, and why the record needs a date and a time. Whoever keeps only the monthly total has mixed the chips in the bowl.

## Who the peers are: rational grouping
The band answers the question "different compared with what?". The team chooses the "what" when it decides what to compare with what. Shewhart treats that choice as a human judgement, made from knowledge of the conditions and before looking at the values. He adds that the judgement is both indispensable and insufficient: you cannot work without it, or with it alone [@shewhart1939, p. 28-29].

At Banco Alameda, Monday's reconciliation carries the weekend's transactions. Three designs are possible:

1. **Everything in one series.** The Mondays run high, the band widens, and a problem on Thursday goes unnoticed.
2. **A series for Mondays only.** The band is tight. In return, 25 Mondays take half a year to gather.
3. **Time per thousand entries.** You divide the time by the volume, and the Mondays become comparable. It works if the time grows in proportion to the volume, which has to be checked.

There is no right answer without the question. To find a volume problem, the third design hides it. To find a slow system, it reveals it.

## When one day drags the next
The assumption of independence deserves a section, because it is the one that fails most often in services and systems. Yesterday's queue is left over for today. A team that is tired on Tuesday is still tired on Wednesday. The most widely used model for this says that today's deviation carries a fraction $\phi$ of yesterday's:

$$ X_t - \mu = \phi\,(X_{t-1} - \mu) + e_t, \qquad 0 \le \phi < 1 $$

::: teorema Drag shrinks the limits
In this model, with normal, independent noise $e_t$, the average jump divided by 1.128 estimates $\sigma\sqrt{1-\phi}$, and not $\sigma$. The chance of a false alarm with three deviations goes from $2\Phi(-3)$ to $2\Phi(-3\sqrt{1-\phi})$.
:::

::: demonstracao
The correlation between neighbouring days is $\phi$. So $\text{Var}(X_t - X_{t-1}) = \sigma^2 + \sigma^2 - 2\phi\sigma^2 = 2\sigma^2(1-\phi)$. The difference is normal with mean zero, and the sum in the previous section gives $E\lvert X_t - X_{t-1} \rvert = 1.128\,\sigma\sqrt{1-\phi}$. The limits sit $3\sigma\sqrt{1-\phi}$ from the mean, while the points still have deviation $\sigma$. The chance of a point falling beyond that is $2\Phi(-3\sqrt{1-\phi})$, where $\Phi$ is the cumulative probability of the standard normal.
:::

The program checks the formula against 100 thousand simulated days for each value of the drag. It shows false alarms per thousand days.

```python rodar
import random
from math import sqrt
from statistics import NormalDist

F = NormalDist().cdf


def simulate(drag, days=100_000):
    random.seed(17)
    x, total, before = 0.0, 0.0, 0.0
    series = []
    for _ in range(days):
        x = drag * x + random.gauss(0, 1)
        series.append(x)
        total += abs(x - before)
        before = x
    margin = 3 * (total / days) / 1.128
    outside = sum(abs(v) > margin for v in series)
    return 1000 * outside / days


for a in (0.0, 0.2, 0.4, 0.6, 0.8):
    theory = 2000 * F(-3 * sqrt(1 - a))
    print(f"{a}: formula {theory:5.1f} | simulated {simulate(a):5.1f}")
```

A drag of 0.4, which almost nobody would notice by eye, multiplies the false alarms by seven. With 0.8, one day in every six goes off with nothing changed. Brazilian research reached the problem through industry. Fernando Claro, Antonio Costa and Marcela Machado, at Unesp in Guaratinguetá, show that positive correlation within groups affects how the charts perform, and that a moving average that gives more weight to recent values notices small shifts much faster than the ordinary chart [@claro2007, p. 536]. Adriano Pylro, in the thesis he defended at PUC-Rio, starts from the same excess of false alarms and proposes a model that updates itself with each observation [@pylro2008].

**How to grow suspicious without a sum.** Plot each day against the day before, one dot per pair. A round cloud suggests independence. A cloud stretched along the diagonal suggests drag.

**What to do.** There are three ways out. Space the measurements, and lose speed. Widen the limits by the formula, and accept that small changes take longer. Or treat the drag itself as the problem: if yesterday's queue is always left over, perhaps the cause to remove is the leftover.

## When the data is skewed
The false alarm rate of 2.7 per thousand assumes a bell shape. Waiting times rarely have one. In the case most often used for times with no memory, the exponential distribution, the sum is direct. The mean and the deviation are equal, say 1. The upper limit is at 4, and the chance of passing it is $e^{-4} = 0.0183$, or 18.3 per thousand. That is the figure in the first pass's simulation. The lower limit is at $-2$, where no time can go.

That second half is the more dangerous one. The chart has a lower line that will never go off. The empty file, reconciled in a minute, passes for an excellent day. The rule Regina added by hand, "too short counts as well", covers the hole the formula left.

What can be guaranteed without knowing the shape? A little, and it is useful. By Chebyshev's inequality, in any distribution with deviation $\sigma$ at most one ninth of the days fall three deviations or more from the mean.

::: demonstracao One ninth, whatever the shape
Let $A$ be the set of results for which $\lvert X-\mu \rvert \ge 3\sigma$. The variance is the mean of $(X-\mu)^2$. The part that comes from $A$ alone already contributes at least $9\sigma^2 \cdot P(A)$. As the other parts are not negative, $\sigma^2 \ge 9\sigma^2 P(A)$, and $P(A) \le 1/9$.
:::

Between the guarantee of 11% and the bell's 0.27% there is an enormous space. Anhøj and Wentzel-Larsen point out that the chart does not depend on a bell shape to work, and quote the book by Donald Wheeler and David Chambers, for whom three deviations cover nearly everything even in very skewed data [@anhoj2018]. That is true for the question "does the alarm usually mean something?". For the question "how many hours a year am I going to spend?", the shape changes the answer by a factor of seven, as the first pass showed.

## Big counts, falsely thin limits
When the measure is a proportion, such as declined transactions, there is a ready-made formula: the deviation comes from the quantity itself, $\sqrt{p(1-p)/n}$. It serves well with a hundred or a thousand cases a day. With many, it lies.

Picture 100 thousand payments a day and 2% declined. The formula gives limits of 1.87% to 2.13%. But the true proportion varies a little from one day to the next, by holiday, by shop, by issuing bank. Suppose that natural variation is 0.2 of a point. Then half the days fall outside the limits, 517 in every thousand, with nothing special having happened.

| Payments per day | Limits by the formula | False alarms in a thousand days |
|---|---|---|
| 1,000 | 0.7% to 3.3% | 6 |
| 10,000 | 1.6% to 2.4% | 85 |
| 100,000 | 1.87% to 2.13% | 517 |

The formula only knows about the draw, as if each payment were a coin like all the others. It ignores the rest of the variation, and at high volume the rest dominates. The technical name is **overdispersion**. David Spiegelhalter deals with the same problem when comparing hospitals and puts it down to risk factors nobody measured [@spiegelhalter2004]. The plainest way out for an operations dashboard is to treat each day's rate as an individual value and use the jumps between days, the same sum as for the reconciliation. It measures the variation that exists, and not the variation the theory expected.

## Twenty-five days is not many
The first pass quoted Shewhart's rule: not less than 25 samples **of four**, that is, a hundred measurements. The original text treats it as the minimum for claiming that there is control [@shewhart1939, p. 37]. With one value a day, 25 days are 25 measurements. How much does that hurt?

We simulated 20 thousand teams, all with the same perfect bell-shaped process. Each one works out its limits from a baseline of its own. Then we worked out how many false alarms each will have, from then on, in a thousand days. The theory promises 2.7.

| Days in the baseline | Lucky team (best 10%) | Middle team | Unlucky team (worst 10%) |
|---|---|---|---|
| 10 | less than 0.1 | 5.0 | 68 |
| 25 | 0.3 | 3.6 | 23 |
| 50 | 0.5 | 3.1 | 13 |
| 100 | 0.9 | 2.9 | 8 |
| 300 | 1.4 | 2.7 | 5 |

The middle column looks calm. The ends tell another story: with 25 days, one team in ten will have 23 false alarms or more in a thousand days and will decide that the method is no good. And the "lucky" team has almost no false alarms because its limits came out wide, and it takes longer to see what changes. Willis Jensen and colleagues reviewed this literature and record that many studies assume known parameters and leave the effect out [@jensen2006].

**Practical use.** Start with 25, write "provisional" beside it and redo it with 50 and with 100. Do not redo it every day: limits that travel with the data swallow the change slowly.

## A record card for the chart
A chart without a card lasts until the first change of team. This is the one for Banco Alameda, filled in, with the decisions the drawing does not show.

| Field | Completed example |
|---|---|
| Measure | Minutes between opening the first file and closing the reconciliation |
| Who measures and how | The system records both times; public holidays do not count |
| What it is for | Deciding whether a day is worth investigating |
| One point is | One working day |
| Baseline | 25 days, from 3 August to 4 September; provisional until there are 50 |
| Centre and limits | 43.6; from 37.4 to 49.8, from the average jump |
| Rules in use | One point outside, above or below |
| What it does not see | A rise of one deviation (2 minutes) takes 44 days on average |
| Checks | Day against previous day: no diagonal. Bars: slight tail to the right |
| When it goes off | One person, one hour, the same day; writes the cause or "not found" |
| When to redo it | Change of system, volume or team; with date and reason |
| Contract deadline | 60 minutes, on a separate line, with another person in charge |
| Log | 2 alarms in the quarter; 1 with a cause found |

The last field teaches the most. "Not found" is a valid answer, and forbidding it rebuilds the excuse factory. After twenty alarms, the fraction with a cause found tells you whether the limits are in the right place, which is exactly the proof Shewhart asked for.

# quebre
## Does it work? Two strong studies and an honest doubt
Anyone who champions a practice should be able to say on what evidence. For the control chart there is a better answer than for most management tools, and it has two halves.

**The favourable half.** Antoine Duclos and colleagues did in France what almost nobody does with a management method: a trial with random allocation. Forty departments of digestive surgery took part. Twenty received control charts of their own results every quarter, with team meetings, posters in the operating theatre, a logbook of changes and a pair of people in charge at each hospital. Twenty carried on as before. In all, 155,362 patients were analysed, comparing before and after in both groups [@duclos2020].

The risk of a serious event fell by 0.9 of a percentage point more in the hospitals with charts, with a 95% interval from 0.4 to 1.4. Put another way, one event avoided for every 114 patients. Deaths fell too, with a wider interval. Severe complications, measured separately, showed no difference. The hospitals that followed the programme more closely had better results [@duclos2020].

**What cannot be concluded.** Read again what the twenty hospitals received. The chart came in a package, with trained people, meeting time and an improvement plan. The authors admit that the attention given to quality, and not the chart itself, may explain part of the effect. The participants were the first 40 to reply, out of 134 that were eligible, and the teams knew which group they were in [@duclos2020]. There is one more detail that tends to go unnoticed: over eight quarters, the median was three signals per hospital. With so few alarms, it is hard to credit the gain to the investigations. The larger effect may come from the meeting the chart justifies. That last reading is the lesson's own.

**The sceptical half.** Steiner and MacKay asked the question bluntly twenty years earlier: do control charts work? Their answer, from experience in industry, was "not very well and not very often", when the aim is to reduce variation bit by bit [@steiner2000, p. 370]. The main reason lies outside the chart. When it goes off, who does what? The cause may be far away, in time and in space, from where the point was measured, and the lean team has nobody to look for it [@steiner2000, p. 371].

The two halves fit together. The French trial bought exactly what was missing in the Canadian experience: named people, a fixed hour and the power to change things. The review by Johan Thor and colleagues, with 57 healthcare studies, points the same way and lists 23 factors that help the application [@thor2007].

## The chart that was a photocopy
Steiner and MacKay tell a story from the car industry. A supplier of pulleys sent, with each shipment, the control chart for the diameter. The chart showed a stable process, and both customer and supplier were satisfied. The chart was identical in every shipment, because it was a photocopy of an old study [@steiner2000, p. 371].

Nobody lied about a number. Everyone followed the procedure. What had vanished was somebody who looked. This gives a test for any dashboard: **if it were swapped for last month's, how long would it take for anyone to notice?** Make the swap, and own up afterwards. The answer is worth more than a satisfaction survey.

## Alerts that improve everything, or perhaps nothing
Between 2011 and 2013, a system at Imperial College London watched mortality in English public hospitals with cumulative sum charts and sent letters to those that passed the limit. Elizabeth Cecil and colleagues analysed 172 alerts. In the twelve months before the alert, the risk was rising by 5% a month. In the nine months that followed, it fell by 61% [@cecil2018].

It looks like a triumph. The researchers themselves take the celebration apart, and the way they do it is a lesson:

1. **The fall came too soon.** The alert is generated in the month in which the limit is crossed, and the letter arrives about three months later. Even with no lag counted at all, the fall is already there.
2. **Regression to the mean.** A hospital enters the list because it had some very bad months. Choosing by the worst months guarantees that the next ones will look better.
3. **False alarms at scale.** There were 135 organisations, 122 groups of diagnoses and procedures, and a yearly false alarm chance of 1 in a thousand for each pair. That makes some 16 or 17 alerts a year with no cause. Over the period, 49 of 255 may have come from chance, 19% [@cecil2018].
4. **No comparison group.** Nobody knows what would have happened without the letter.

The study ends by saying that it is hard to claim a cause. Compare it with an ordinary company report: "after the alert, the indicator fell by 61%". The sentence is true and proves nothing. To find out whether an alarm improves the process, you have to compare with those that **almost** set it off, or draw lots for who receives the warning.

## The baseline that held only good years
Ribeirão Preto, in the interior of the state of São Paulo, used a control diagram for dengue. The baseline was made of the ten most recent years regarded as non-epidemic. The upper limit was the five-week moving average plus 1.96 deviations. The choice looks like the one in this lesson: take out the strange days and calculate with the ordinary ones.

After 2022 came epidemics in successive years. Cases stayed above the limit for the whole season, and the chart stopped telling one phase from another. A team from the University of São Paulo and the city's health department described the problem in a text dated December 2026: the baseline portrayed a normality that no longer existed. The new version uses nearly all of the last ten years, epidemic or not. It replaces the mean with the median, uses the first and third quartiles as the band and adds a separate line for the epidemic threshold [@carmo2026].

It is a preprint, not yet peer reviewed, written by the people who built the tool. The problem it shows, though, does not depend on the solution. **"Ordinary period" is a choice, and it ages.** Taking everything bad out of the baseline produces a limit that fails the present every day. Leaving everything in produces a limit that accepts the bad as normal. Their way out was to separate the questions: a band for "different from usual", another line for "serious". They are the lines in the table at the start of the lesson, this time saving people.

## Not every number suits a chart
Monalessa Barcellos, in her thesis at UFRJ, examined the measurement stores of two Brazilian software organisations that were getting ready to use statistical control. One of them had data from more than 40 projects, collected since 2003, and 61 measures were examined. Most needed adjusting before they could serve. There were different definitions of the same process over the years, monthly collection too coarse to show variation and no context with which to investigate a cause [@barcellos2009, p. 128-130].

One of her sentences sums up the trap: some data could be drawn on a chart and still be of no use, because it said nothing about how the process performed and gave no way to look for the cause [@barcellos2009, p. 128]. Every number fits on a chart. Few deserve one.

Patrícia Fonseca met the next obstacle in her master's dissertation at UFMG. In a software factory, she tested three characteristics in four stages of the work, twelve combinations. Half had weak autocorrelation, and of the remaining six only one looked normal. By the conditions she adopted, the individuals chart, the one in this lesson, suited **one** case in twelve [@fonseca2010, p. 114]. She chose another chart, with a moving average, for the rest. Somebody less strict about the bell shape, like Anhøj, would accept more cases. The figure is uncomfortable for both sides: the textbook conditions fail most of the time, and almost nobody checks.

## Those who support are not those who apply: 43 Brazilian factories
Fabiano Soriano, Pedro Oprime and Fabiane Lizarelli, at the Federal University of São Carlos, asked makers of car parts in Brazil what makes statistical control bring a benefit. They built a model with four pieces: management support, training, correct application and perceived benefit.

Management support was linked to training, with a weight of 0.57. Training was linked to application, 0.52. Application was linked to benefit, 0.47. The arrow everyone expected, from management **directly** to application, came out at 0.19, and the hypothesis did not hold [@soriano2017]. Read it aloud: a speech from the directors does not make a chart work. Training hours do.

The limits are large, and the authors state them. Of 170 companies contacted, 43 replied. The answers are the opinion of people who work with the tool, collected once, and not a measure of defects. The words "cause" and "effect" in the article should be read as association. Even so, the shape of the result agrees with the French trial, in which the hospitals that did more of the programme gained more, and with Steiner and MacKay's complaint about nobody being there to investigate. Three methods, each weak in a different place, point to the same spot.

## The hospital that was too good
A lower line exists for a reason. Mohammed and colleagues applied charts to the mortality of children under one year old after open heart surgery in centres across the United Kingdom, over three periods. In the first, one hospital was above the limit. In the second and third, the same hospital appeared **below** it, with mortality well under that of the others. In the third period, the one above was the hospital in Bristol, whose results later became the subject of a public inquiry [@mohammed2001, p. 464-465].

The text argues that monitoring with charts could have given grounds for acting in Bristol years earlier. And it admits that it would be optimistic to promise that a chart prevents tragedies like that one [@mohammed2001, p. 466]. The analysis looks backwards, by people who champion the tool, and looking backwards is always right. The more transferable point is the other one: the hospital that improved is also a signal and also calls for an investigation. What did they do? Can others do it? Or did the kind of patient change?

Hardly any company dashboard asks why something went well. It is money left on the table, and it is also a way to remember that "signal" is not another word for blame.

## When the chart starts watching people
There is a use this lesson refuses: one chart per person, with their name in the title. The argument for it is tempting, "it is only to separate chance from signal". There are three reasons against.

**The measure does not belong to the person.** Mauro's time depends on the file that arrives, on the system and on the volume. Putting his name on the chart credits him with the variation of everything around him. It is the attribution error Repenning and Sterman describe: seeing a flaw of character where there is a flaw in the process [@repenning2001, p. 76].

**Whoever is measured learns the measure.** If leaving the band brings trouble, the clock starts later, the hard case goes to another queue, and the chart looks lovely. The part of the company that most needed the signal is the one that wipes it out.

**The statistical consolation does not console.** Telling somebody that they are "within common variation" assumes that they agreed to be compared. Data about a person's work is personal data, with rules of its own, in [aula:lgpd]. To follow a team's load without watching people, see [aula:metricaspessoas].

The defensible use has the process in the title, the team that runs it as its first reader and express permission to write "I did not find the cause".

::: debate Whose fault is common variation?
**The classic answer.** What is common belongs to the system, and only management changes the system. Holding the team to account for common variation is unfair and useless. Mohammed and colleagues apply this to health services: inside the limits, there are no grounds for acting on one unit in particular [@mohammed2001, p. 465].

**The objection.** "It is within what we expect" can become an anaesthetic. A process that fails 10% of people every week is stable. If the directors learn that stable needs no explanation, the tool that protected the team starts to protect the directors.

**Where each is right.** The classic answer decides **who should not be held to account**. It does not say that nobody should. Inside the limits, the question moves up a level: who can change the process, and when will they decide? A stable, bad chart with nobody in charge of changing it is a request that has been filed away.
:::

## The half past seven meeting provided more than explanations
Twenty-two working days, 14 people, 40 minutes: 205 hours of people's time in the month. Every day, at half past seven, the management of a fictional urban rail company goes over the previous day's punctuality, and each line explains its number. Rute, the analyst, put the 22 days on a chart. Twenty fitted in the band. Two were signals.

The conclusion looks ready-made: scrap the meeting. Rute took the chart to Amadeu, the head of operations, expecting an ally. He closed the door. "If you take away half past seven, I will never talk to the president again."

### What each person goes there to get
**Leonor**, the president, created the meeting two years ago, after a door opened on a moving train. She found out from the television, with a microphone in her face. Since then, the daily question, "what happened yesterday?", has meant something else: "is there anything I am going to hear about from others?".

**Amadeu** gets there, in thirty seconds, what takes three weeks in writing. The money for the brakes came out of one of those mornings. **The line managers** get up at five to put together the excuse of the day. One of them told Rute that she keeps a file of ready-made sentences. **Leonor believes in the meeting**, and has a reason that her eyes confirm: after almost every telling-off, the next day improves. Anyone who read the part about the scare, further up, knows that it would have improved anyway.

A chart that says "twenty of these meetings had no subject" is true, and sounds like "you have wasted two years".

### What Rute proposed
She did not propose the end. She proposed separating the four things that were mixed together in 40 minutes.

- **Not being caught by surprise.** Every morning, a three-line message: inside or outside the band, whether passengers were at risk or not, what the press may ask. Risk to passengers goes at once, by telephone, chart or no chart.
- **Understanding a signal.** A meeting only on the day of a signal, with the five people who may know, for an hour.
- **Changing the usual.** Once a month, 90 minutes with all 14, on a single theme: why the band is so wide, and what it would cost to narrow it.
- **Talking to the president.** Fifteen minutes a week with each manager, in the diary, for whatever subject the person brings.

In a month like that one, the two middle items add up to 31 hours of people's time, in place of 205. Leonor answered: "and if something happens on the very day I do not ask?". Rute did not promise that it would not. They agreed to try it for two months, with the return of half past seven already booked in case a piece of news reached the president from outside.

**The price.** Amadeu lost his daily window and gained fifteen minutes a week; in the first month, a purchase was delayed because of it. Leonor now knows fewer details and depends on whoever writes the three lines. And Rute answered for the message on the day when a delay inside the band annoyed a member of parliament. "It was inside the band" is not an answer to give him.

### Explaining everything is a way of looking in charge
Gerald Salancik and James Meindl read 18 years of explanations by company presidents to their shareholders. They compared firms with stable results and firms with unstable ones. The managements of the unstable firms claimed more of the responsibility for everything, good and bad, and were reluctant to put the bad down to something outside their control. The authors read this as a strategy for displaying control where it was lacking [@salancik1984]. We read the abstract.

The same abstract brings something that complicates the story. The firms that did this did better afterwards. There is more than one reading: looking in control may help in earnest, with credit and with the team, or the improvement would have come in any case. Take both seriously. The half past seven meeting did not explain trains. Perhaps it calmed a company that had been frightened, and Rute's proposal needed to put something in that place.

::: exercicio Take away the meeting and keep what it gave
Your director gathers 10 people for 30 minutes, every day, to comment on the previous day's sales. In 20 days, 19 were inside the band. Work out the hours. Then write three questions you would ask her before proposing any change, and the proposal, in up to six sentences.
:::
::: solucao
It comes to $10 \times 0.5 \times 20 = 100$ hours of people's time.

Questions: "when did this meeting start, and what had happened?"; "what would you not find out if it did not exist?"; "who can only talk to you there?".

Proposal: "I would like to try something for a month. Every morning, you receive two lines: inside or outside the band, and what may become a problem today. On a day outside the band, we call those who know, for an hour. Once a month, we discuss why the band is what it is. Anyone who used the morning to talk to you gets a slot of their own. If something catches you by surprise, we go back to the old format the next day."

**Marking, from 0 to 5.** The sum is right (1). Looks for the origin of the meeting and what it protects (1). Separates signal, process and access to the director (1). Looks after whoever loses the window (1). Gives a way of going back (1).
:::

**One step up.** A principal asks what scare each ritual is an answer to, before measuring how much it costs. A director asks the harder question: why is the only path to her a meeting in which everyone defends themselves? The file of ready-made sentences was written to please her. And the news about the door did not arrive, two years ago, because somebody worked out what it would cost to take it to her.

## When stable is unacceptable
There are processes in which the question "is it chance or a signal?" is wrong from the start. An operating theatre with one swab left behind each quarter is stable. A system that exposes the data of two people a month is stable. No chart should excuse anybody from investigating those cases.

The difference lies in the cost of error 2, letting it pass. When it is enormous, the sum in the earlier part pushes the limit down until every case is investigated. The chart loses its job as gatekeeper and gains another: showing whether the **number** of cases is changing, while each case follows its own path of inquiry. Treating serious harm as "common variation" uses the vocabulary of statistics to close a conversation about responsibility.

## Eight failures and what each one lets you see
| Failure | How it shows | Remedy |
|---|---|---|
| Target used as a limit | An alarm almost every day | Separate lines, with different owners |
| Limit worked out with the change inside | There is never an alarm | Use the jumps; separate the periods |
| Baseline chosen to look pretty | A permanent alarm | Write the criterion down before looking |
| Days that drag each other | Alarms in clusters | Day against previous day; space or widen |
| Huge volume in a proportion | Half the days outside | Treat the daily rate as an individual value |
| Too many rules | The team ignores the alarm | One rule; another only with a written reason |
| Nobody with time to investigate | Alarms with no notes | Person and time agreed, or switch it off |
| Limits redone every day | A slow change gets through | Freeze and redo with a date and a reason |

# agora
## Exercises, from the sum to the proof

::: exercicio 1. The school vegetable garden
A school weighs the garden's weekly harvest, in kilos: 12, 14, 11, 13, 15, 12, 14, 13, 11, 15. The following week, it picked 20. Work out the band and decide whether it is worth asking.
:::

::: solucao
The sum is 130 and the average, 13. The jumps are 2, 3, 2, 2, 3, 2, 1, 2, 4: they add up to 21, over 9 jumps, an average of 2.33. The margin is $3 \times 2.33 \div 1.128 = 6.2$. The band runs from 6.8 to 19.2, and 20 is outside.

It is worth asking, and the question is a good one: what went right? Write "provisional" beside it, because ten weeks is a short baseline. And remember that gardens have seasons. If week 11 fell in spring, the fair comparison would be with other springs.
:::

::: exercicio 2. The worst team of the month
Forty branches have exactly the same service process. The average monthly time at each one varies by chance, with a deviation of 3 minutes around 30. The directors call in the worst branch of the month for a talk. On average, what time does the worst of 40 have? What happens to it the following month?
:::

::: solucao
The largest of 40 independent normal values sits, on average, 2.16 deviations above the centre (obtained by simulation). So the worst branch scores about $30 + 2.16 \times 3 = 36.5$ minutes. The following month, the best guess for it is 30, as for any other. The directors will see an improvement of 6.5 minutes and will believe in the talk.

Notice that 36.5 is inside the three-deviation limits, which run from 21 to 39. The chart would have saved the meeting. If the directors want to know whether the talk works, they can draw lots, among the five worst, for which ones are called in.
:::

::: exercicio 3. Eight in a row
On independent, symmetric days, what is the chance that the next eight days all fall on the same side of the centre? Why can you not add that chance to the one from the three-deviation rule to get the chance of an alarm per day?
:::

::: solucao
All above: $(1/2)^8 = 1/256$. All below: the same. In total, $2/256 = 0.0078$.

You cannot add them for two reasons. The two events can happen together, and the sum would count that twice. And runs of neighbouring days overlap: days 1 to 8 and days 2 to 9 have seven days in common. The chances of each window are not independent, and the average time to the alarm is no longer the inverse of the chance. That is why NIST's figures for combined rules come from a calculation of their own, and not from a sum.
:::

::: exercicio 4. Half an adjustment
In the daily readjustment model, the person now corrects only a fraction $c$ of the deviation: $a_{t+1} = a_t - cX_t$, with $0 < c < 2$. Work out the variance of $X_t$ after many days and check the case $c = 1$.
:::

::: solucao
Substituting $X_t = a_t + \varepsilon_t$ gives $a_{t+1} = (1-c)a_t - c\varepsilon_t$. The two terms are independent, because $a_t$ depends only on earlier noise. In the steady state, the variance $V$ of the adjustment satisfies $V = (1-c)^2 V + c^2\sigma^2$. As $1-(1-c)^2 = c(2-c)$, we have $V = \dfrac{c}{2-c}\sigma^2$. So

$$ \text{Var}(X_t) = V + \sigma^2 = \frac{2}{2-c}\,\sigma^2 . $$

With $c = 1$, it gives $2\sigma^2$, as in the theorem. With $c = 0.2$, it gives $1.11\sigma^2$: small adjustments do little damage. With $c$ close to zero, nothing is lost. The practical lesson is one of degree: if you cannot tell whether the level wanders, a gentle adjustment protects you against the wandering and costs little when there is none.
:::

::: exercicio 5. To investigate or not
A data pipeline has a silent failure in 1 of every 200 loads. In those loads, the number of rows falls by three deviations. The rule is the three-deviation one, and investigating costs half an hour. Letting it pass costs 6 hours of rework. Is every alarm worth investigating? With one load a day, how many alarms a year will be false?
:::

::: solucao
In a load with the failure, the chance of falling outside the limits is 0.5. In a normal load, 0.0027. The odds before the alarm are $0.005/0.995 = 0.005025$. Afterwards, $0.005025 \times 0.5/0.0027 = 0.93$. The probability of a failure is $0.93/1.93 = 48\%$.

The expected value of investigating is $0.48 \times 6 = 2.9$ hours, against a cost of 0.5. It is worth it. Over 365 loads, the false alarms come to $363 \times 0.0027 \approx 1$ a year. The problem is somewhere else: half the failures do not cross the limit. That is $365 \times 0.005 \times 0.5 \approx 0.9$ of a failure a year that nobody sees. Here it pays to spend on a second check, closer to the source, and that is the subject of [aula:poka].
:::

## A qualifying case: three branches and a prize
::: exercicio 6. The punctuality prize
The fictional credit union Ipê measures the monthly percentage of requests answered **late** in three branches. Centro and Vale receive 400 requests a month. Serra receives 50. The numbers are invented.

| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Centro | 9 | 11 | 10 | 12 | 8 | 10 | 11 | 9 | 10 | 12 | 9 | 10 |
| Vale | 9 | 10 | 11 | 9 | 10 | 10 | 15 | 16 | 15 | 14 | 16 | 15 |
| Serra | 6 | 14 | 10 | 18 | 4 | 12 | 8 | 16 | 10 | 6 | 20 | 12 |

Further facts:

- In month 5, Serra received the punctuality prize. In month 11, the manager of Serra was called in by the directors. In month 12, the number improved, and the directors want to repeat the method at the others.
- Vale changed systems at the start of month 7. The annual report shows only the average: Vale 12.5%, Serra 11.3%, Centro 10.1%.
- Since month 8, Centro has not counted requests with a missing document. They are about 60 a month. The branch gave notice by email, and nobody replied.
- The directors want to publish a monthly ranking and pay a bonus to the branch in first place.

In no more than two pages, tell the directors: (1) what each series shows; (2) what can be concluded from Serra's improvement; (3) whether Centro really is the best; (4) what to do about the bonus, with a price and a condition for review.
:::

::: solucao A defensible answer, with comments
**(1) The series.** Use 10% as the reference. With 400 requests, the deviation of the proportion is $\sqrt{0.1 \times 0.9/400} = 1.5$ points, and the limits run from 5.5% to 14.5%. With 50, the deviation is 4.2 points, and the limits run from zero to 22.7%.

Centro stays inside all the time. Vale changes level in month 7, with five of the six following months above 14.5%. The change coincides with the new system and remains. Serra, with its ups and downs, is entirely inside the limits: the branch is small, and a percentage of few cases swings a lot. Its worst month, 20%, is 10 requests out of 50.

The directors looked at the noisiest series and did not see the one that changed. The annual average helped to hide Vale, because it mixed six good months with six bad ones.

**(2) Serra's improvement.** From 20 to 12, after a talk. Twelve is close to the branch's own average, 11.3. It is what you would expect with no talk at all. By the same logic, the prize in month 5 rewarded chance, and month 6 "got worse" at 12. Neither episode lets you say that the talk or the prize works. Nor do they prove that it does not.

**(3) Centro.** Since month 8, its number has answered a different question. Of the 400 requests, 340 are counted. Ten per cent of 340 is 34 late ones. If none of the 60 left out was late, the rate under the old rule would be $34/400 = 8.5\%$. If all of them were, $94/400 = 23.5\%$. The interval is too wide for a ranking. Do not call it fraud: the branch gave notice, and the failure was that nobody was there to reply. The rule may even be fair, because a missing document does not depend on the branch. It has to apply to all three, with the old series broken at that date.

**(4) Decision.** Suspend the ranking and the monthly bonus. Open a single investigation, at Vale, with one person and two weeks, starting with the new system. Define the measure with all three branches in the room. Follow Serra by quarter, with 150 requests, or by the absolute number of late ones. **Price:** the teams that were counting on the bonus are disappointed, and the directors go six months without a champion to announce. **Review:** in six months, or sooner, if the cause at Vale is found.

**Another answer also stands:** keep a bonus, equal for the three branches, tied to the joint result. It avoids rewarding one branch's luck and keeps the incentive. It costs more and weakens the link between effort and reward.

**What the answer has to admit.** The limits from the proportion formula assume independent requests. If a bad month comes from a public holiday that hits everybody, the real variation is larger. And the date of the new system coincides with the change at Vale, which is a good lead and not a proof. Ask what else changed at Vale that month.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Vale | Does not notice | Sees the step in month 7 | Links it to the annual average that hid it and asks for another possible explanation |
| Serra | "Needs to improve" | Says that few cases swing a lot | Applies regression to the mean to the prize as well |
| Centro | "It is the best" or "it cheated" | Notices the change of rule | Works out the interval and treats the failure as one of the decision process |
| Bonus | Keeps or cuts it with no reason | Suspends it with an argument | Gives a price, a review date and an alternative |

## A research project that fits in one term
**Question.** Does showing the limits change the decision of the person who reads an indicator, or only the chart?

**Method.** An experiment with random allocation. People who attend results meetings receive ten short series, half of them with a real change and half with chance alone. One group sees the plain line. Another sees the line with limits. A third sees the limits and a sentence explaining how to use them. Each person says whether they would investigate and writes down a likely cause.

**Data.** Right answers of both kinds, kept separate. Number of causes made up for series with no cause. Response time. The series are generated by computer, so the right answer is known.

**Analysis.** Compare the rates of the two errors between the groups, with an interval. Register the plan before collecting. With 60 people per group and ten series each, answers from the same person resemble each other: use a model that takes this into account.

**Threats to validity.** Deciding in a questionnaire costs nothing, and in a company it does. People who agree to take part may like numbers. The explanatory sentence may teach the expected answer.

**Ethics.** Voluntary participation, with managers never told who got it right.

# lembrar
## What is in dispute today
**Is the credit due to the chart or to the conversation?** The French trial showed an effect for a package, and the authors themselves cannot separate the parts [@duclos2020]. If the effect belongs to the quarterly meeting with people in charge, many drawings would do. If it belongs to the limits, the drawing matters. The difference decides where to spend: on monitoring software or on people's hours.

**Few rules or many.** The Western Electric tradition adds tests to gain sensitivity. NIST gives the price, one false alarm every 92 points instead of 371 [@nistpmc32]. Anhøj and Wentzel-Larsen propose starting with no limits at all, with the median and two run rules, and only then adding the three deviations [@anhoj2018]. The proposal has an advantage for beginners: it fits on paper with a pencil. And it has a limit they declare themselves: runs do not see a one-day scare, which was the case on Wednesday.

**A chart or a model that learns.** Today's systems watch thousands of series with programs that tune themselves. The gain with seasons and trends is real. The loss is that the limit stops being a line Mauro can argue with. A rule nobody understands cannot be challenged by the person who knows the process. Windows and thresholds for models are the subject of [aula:janeladrift].

**The automatic excuse.** There are already dashboards that use a language model to write a paragraph of explanation for every rise and every fall. It is Mauro at scale: somebody demands a cause, and a cause is delivered, with good grammar. No work in this lesson measured that use, and what follows is our own inference. Text generated for a point inside the band is noise that looks like analysis. The same tool can be useful if the order changes: first the rule decides whether there is a signal, then the model helps to gather that day's records, and a person checks. Ask the supplier for a demonstration in which the right answer is "nothing happened".

## Three open questions and how to investigate each one
::: aberto What, in the package, produces the effect?
**Why it is open:** Duclos and colleagues say that attention to quality, rather than the charts, may have improved the results, and that the effect in another setting is unknown [@duclos2020].
**Method:** random allocation to three groups: quarterly meeting with a chart, meeting with a plain table, usual routine.
**Data:** events per unit, number of changes made to the process and hours spent.
**Threat:** teams talk to each other, and whoever received the table can draw the chart on their own.
**What would change the conclusion:** if table and chart tie, what works is the fixed hour.
:::

::: aberto When should the baseline start again?
**Why it is open:** Anhøj and Wentzel-Larsen ask for studies of what happens when centre and limits are worked out again while the data grows [@anhoj2018]. The case of Ribeirão Preto shows the cost of waiting too long [@carmo2026].
**Method:** simulate series with slow and sudden changes and compare four policies: fixed baseline, moving window, restart after a confirmed signal, restart by people's decision.
**Data:** false alarms, delay in detection and time during which the band describes a past that is over.
**Threat:** simulated series are cleaner than real ones.
**What would change the conclusion:** if the moving window misses few slow changes, the fixed baseline loses its main argument.
:::

::: aberto Does the alert improve the process or only pick the worst moment?
**Why it is open:** Cecil and colleagues found a large fall after the alert and could not separate it from regression to the mean [@cecil2018].
**Method:** compare cases slightly above the limit with cases slightly below it, which are almost equal and differ only in the warning. It is the same logic as studies that exploit an arbitrary cut-off.
**Data:** level of the indicator over the following twelve months, on both sides of the cut-off.
**Threat:** few cases near the limit; and those that missed it by a whisker may have been warned some other way.
**What would change the conclusion:** if both sides fall equally, the alert measures the moment and changes nothing.
:::

## Take this into Monday morning
Choose one indicator that generates meetings today. Only one. Then:

1. Gather the last 25 to 50 values, in order, with dates.
2. Work out the average, the average jump and the band. Ten minutes in a spreadsheet.
3. Count how many meetings last quarter dealt with points inside the band.
4. Compare the overall deviation with the one from the jumps. Very different? The level has moved, and the question is when.
5. Agree, in writing, who investigates, for how long, and that "I did not find it" is an accepted answer.
6. If what bothers you is inside the band, take the subject out of the results meeting and to whoever can change the process. The route is in [aula:pdca] and in [aula:dmaic].

**When not to use it.** When a single case is already unacceptable, such as a data leak or an accident: there you always investigate, inside or outside any limit. When there are fewer than a dozen points: draw the line and talk. When nobody will have time to investigate: the chart becomes an ornament, and the pulley supplier's photocopy does the same job. And when the number belongs to a single person: swap the chart for a conversation.
