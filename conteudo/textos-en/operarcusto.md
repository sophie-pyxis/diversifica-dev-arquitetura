# ideia
## Three clocks that almost nobody separates
Someone who asks "how often should we look at cost?" usually has one clock in mind. There are three, and they run at different speeds.

The first is the **clock of the thing**: how fast spending drifts. A forgotten machine is born in a minute. A contract at the wrong price takes a year. The second is the **clock of the data**: how long spending takes to appear somewhere a person can see it. The third is the **clock of the response**: how much time passes between seeing and acting.

The loss from a drift adds up all three. A team that starts checking every hour changes the interval between checks. If the data arrives once a day and the response takes five days, the team has changed the part that weighed least.

::: definicao A cost routine, in this lesson
An arrangement with six written parts: a **signal** that is measured, a **rhythm** of reading, a **limit** that separates normal from odd, an **owner** who answers, an **action** agreed beforehand and a **way out** for the case the rule did not foresee. Without one of the parts there is a dashboard, an alert or a meeting, and not a routine.
:::

The definition belongs to this lesson. It is there for diagnosis. Take any cost control in your company and look for the six parts. The missing one almost always explains why it does not work: a dashboard with no owner, an alert with no action, a meeting with no limit, a rule with no way out.

This lesson deals with what happens **after** the resource exists. The rule that acts before it is born is in [aula:custocodigo]. The place of routine within the whole practice, and the sum of how much gain is lost without it, are in [aula:finops]. Choosing which practice to build first is in [aula:crawl]. Here the question is narrower: once the routine is built, at what rhythm does it run, what does the machine decide alone and what stays with people?

## Two traditions, two ways of looking at the same number
The first tradition comes from management accounting. In the 1990s, Robert Simons separated two ways of using a measurement system. In **diagnostic use**, management compares the number with a standard and pays attention only when it deviates. In **interactive use**, management gets involved often and in person, discusses the number face to face and uses it to deal with what nobody knows yet. The summary comes from a review of 59 papers that take up these ideas [@bisbe2019, p. 13-14].

Notice the point the review stresses. Diagnostic and interactive are not types of dashboard. Any measurement system can be used one way or the other, depending on the attention it receives [@bisbe2019, p. 14]. The same chart of cost per service can stay silent until it crosses a limit, or it can be the first screen of a weekly conversation.

The short part of this lesson applied that division without naming it. Wheatfield's daily program is diagnostic use. The twenty minutes on Tuesday are interactive use. The theory adds a warning: **people's attention is the scarce resource**, and diagnostic use exists to spare it.

The second tradition comes from maintenance engineering. A part can fail in silence, and only an inspection reveals the failure. Inspecting costs money. So does finding out late. What is the best interval? Barlow, Hunter and Proschan took up that question in 1963, in a paper on optimum checking procedures [@barlow1963]. We have read its record, and not its text, which is why the sum in this lesson is derived here from scratch.

The question is still alive, and it still produces work in Brazil. A master's dissertation at a federal university in Paraná studied the generators of a power company that stopped every three or four months to measure the wear of one part, following a plan based on the team's experience. The work proposed calculating the interval by simulating wear and risk [@salles2020].

The two traditions disagree about what a good rhythm is:

| | Management accounting | Maintenance engineering |
|---|---|---|
| what is controlled | people who decide | parts that fail |
| what looking is for | learning and aligning | finding out in time |
| a good rhythm is one that | keeps the right conversation going | makes the sum of the costs smallest |
| what it does not see | the price of each check | that the person observed reacts |

The last row decides when to use each. A valve does not change its behaviour because it knows it will be inspected on Tuesday. A team does. For a forgotten resource, the valve model works well. For budgets, targets and contracts it misleads, and "Break it on purpose" shows with data by how much.

## A third reading: every routine holds a truce
The sociology of organisations adds something the two traditions leave out. A routine is also an agreement between people who want different things. Finance wants predictability, engineering wants room, product wants speed. The routine does not settle the disagreement. It suspends it, for as long as everyone follows what was agreed. The word research uses is **truce**: an implicit and temporary agreement [@broman2020, p. 19].

A doctoral thesis at PUC-Rio, in Rio de Janeiro, investigated how those truces are remade when the budgeting routine changes. There were 22 interviews with professionals from varied companies and sectors, and most of the accounts were about conflict over cuts in resources [@broman2020, p. 5]. The author found three ways of remaking the agreement: submitting to authority, adapting with prudence or taking part in building it [@broman2020, p. 7]. She proposes, as a hypothesis to be tested, that the third way teaches each side the limits of the other, and that this makes later negotiations faster [@broman2020, p. 165-166].

The practical gain is a new diagnosis. When someone resists a small change, such as moving the day of the meeting or lowering a limit, the reaction looks out of proportion. Ask which truce that part was holding. Perhaps the limit of 10,000 was the number at which two directors stopped fighting. Changing the number reopens the conversation, and that needs time in the diary.

## A whole country with a cost routine written into law
If you are looking for a complete example of the six parts, there is one that is 25 years old: Brazil's Fiscal Responsibility Law. Complementary Law 101, of 2000, applies to the federal government, the states and the municipalities. We read the updated text on the website of the Chamber of Deputies on 28 December 2026 [@lrf2000].

**The rhythm.** Spending on staff is checked at the end of each four-month period, under article 22. Revenue is checked at the end of each two-month period, under article 9. There are two rhythms because the two things change at different speeds.

**The limits, in steps.** At 90% of the staff cap, the Court of Accounts issues a warning (article 59). At 95%, the law forbids raising pay, creating posts and hiring, with written exceptions (article 22). Above 100%, the excess has to go within two four-month periods, with at least a third in the first (article 23).

**The action agreed beforehand.** If two-monthly revenue suggests that the year's target may be missed, the branches of government have thirty days to limit new spending commitments (article 9).

**The way out.** Constitutional and legal obligations are left out of that cut. In a public calamity recognised by the legislature, deadlines are suspended (article 65).

```svg alt="Four stacked bands, from the shortest at the bottom to the widest at the top: below 90% of the cap carry on, at 90% a warning, at 95% nothing new with written exceptions, at 100% a plan with dates" legenda="Read from the bottom up. The response grows with the spending, and the first response only warns. The lesson's summary of articles 22, 23 and 59 of the law."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="232" width="182" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="26" y="255" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">below 90%: carry on</text><text x="26" y="275" font-size="15" text-anchor="start" fill="#e6edf3">no action</text><rect x="14" y="168" width="236" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="26" y="191" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">90%: warning</text><text x="26" y="211" font-size="15" text-anchor="start" fill="#e6edf3">buys time</text><rect x="14" y="104" width="300" height="54" rx="9" fill="#17202c" stroke="#f59e6b" stroke-width="3"/><text x="26" y="127" font-size="16" text-anchor="start" fill="#f59e6b" font-weight="700">95%: nothing new</text><text x="26" y="147" font-size="15" text-anchor="start" fill="#e6edf3">written exceptions</text><rect x="14" y="40" width="360" height="54" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="26" y="63" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">100%: plan with dates</text><text x="26" y="83" font-size="15" text-anchor="start" fill="#e6edf3">staged return</text><path d="M388 280V124" stroke="#a9b7c6" stroke-width="2.5"/><path d="M382 130L388 116L394 130z" fill="#a9b7c6"/></svg>
```

Three design choices are worth copying. The response grows in steps, instead of going from silence to a block. The first step forbids nothing: it buys time. And the exception was written before the emergency, by people who were not under pressure.

Translate that to the cloud. At 90% of the month's budget, the owner gets a warning. At 95%, nobody creates a new resource without a conversation, and replacing what already exists carries on. Above 100%, there is a plan with dates, and the return to the limit is staged. Payroll has been outside the cut since the first day.

What happened to this routine in real life is less attractive. The alarm was recalibrated by those it was meant to wake. I come back to that in "Break it on purpose".

## Checking more often than the data changes is theatre
There is a floor for the rhythm that does not depend on opinion. Between two updates of the data, a new reading brings the same number. It costs attention and brings no information.

The three largest suppliers publish that floor. The pages were read on 28 December 2026, and the rule may change.

| Supplier | What the documentation says about time | What happens at the limit |
|---|---|---|
| AWS | the billing data that feeds budgets is updated at least once a day [@awsboas] | it warns; automatic action exists and has to be configured [@awsacoes] |
| Azure | cost usually appears 8 to 24 hours later, and the budget is evaluated every 24 hours [@azureorc] | it warns; resources are not affected and consumption does not stop [@azureorc] |
| Google Cloud | there is a delay between spending and receiving the budget alert [@gcpfat] | it warns; disabling a project's billing is a separate procedure, and takes everything down [@gcpfat] |

Two consequences follow. A cost dashboard that updates "in real time" shows an estimate, and not the bill. And a budget alert is slow for accidents: a program stuck in a loop can spend for a whole day before the number moves. For accidents the signal has to be another one, faster and less exact, such as the **number** of machines running or of calls per minute. Usage shows up in minutes. Money shows up the next day.

## Neighbours that routine gets confused with
**Forecasting and anomalies.** Saying what is odd, given the past and the season, belongs to [aula:preverc]. Here the limit already exists, and the question is what to do with it.

**Meetings.** A routine may have no meeting at all. When it has one, what counts is in [aula:reuniao]: question, preparation and output.

**Audit.** An audit checks whether the rule was followed, and is done by someone from outside. A routine is what the team does for itself. The two meet in checking by sample, which appears later on.

**Decision limits.** Who may accept going over the limit, and for how long, is the subject of [aula:alcada]. The routine needs to know the answer, and not to invent it on the spot.

# imagine
## What the bakery gets right
The bakery gets the essential part right: three things, three rhythms, and the rhythm follows the speed and the price of finding out late. It also gets something less visible right. The till is cashed up by whoever worked on it, at the end of the shift, with the day still fresh in mind. A difference of 50 found at eight in the evening has an explanation. The same difference, found at the end of the month, becomes a mystery. **Finding out early also makes the investigation cheaper**, and that is missing from the sum in the short part, which assumed the same cost of review at any rhythm.

## What it hides
**The till does not react.** The money in the drawer does not behave better on the eve of a count. People do. If stock is checked every Monday, the shelf is spotless on Monday. Whoever shops on Thursday sees another shop.

**The owner is there.** She sees the flour running out without needing a report. In the cloud, nobody trips over a forgotten machine. Every perception depends on someone having built a signal.

**Counting does not spoil the bread.** At the bakery, the worst result of a wrong check is another count. In the cloud, the check may be tied to an action, and switching off the wrong oven costs the whole batch.

**The rent has a date.** It falls due, and someone rings to collect. Many cloud costs renew in silence. The absence of a demand looks like the absence of a decision.

## A second picture: the night watch
A guard who passes each door at set times protects against a door left open by accident. Against someone who watches the round, the protection is small: that person waits for the guard to pass. If the guard draws part of the route by lot, accidents are still found, and waiting stops working.

Keep both pictures. The bakery teaches the rhythm for things. The night watch teaches the rhythm for people.

# preveja
## The right answer had a wide neighbourhood
Every week won, at 381. How much would Wheatfield lose if it had chosen five days, or ten? Do the sum with the same sheet: the work is $40 \times 30/T$ and the loss is $2 \times 30 \times T/2$, where $T$ is the interval in days.

| Interval in days | Work | Loss | Total per month |
|---|---|---|---|
| 1 | 1,200 | 30 | 1,230 |
| 4 | 300 | 120 | 420 |
| 7 | 171 | 210 | 381 |
| 10 | 120 | 300 | 420 |
| 15 | 80 | 450 | 530 |
| 30 | 40 | 900 | 940 |

Between four and ten days the total hardly changes: 420, 381, 420. The bottom of the curve is flat. Outside that range it climbs fast. The practical lesson is good news: **do not argue about Tuesday against Thursday, or seven days against eight.** Argue about the order of magnitude, and then choose the day when the right people can come. The proof of why the bottom is flat is in "Line by line".

```svg alt="Curve of total cost against the interval between checks. It falls from 1,230 at one day, stays near 400 between four and ten days and climbs to 940 at thirty" legenda="Follow the solid line. The green band marks four to ten days, where the total hardly changes. Long dashes are the work; dots are the loss."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M52 236H384M52 158.5H384M52 81H384"/></g><text x="46" y="241.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="46" y="163.5" font-size="15" text-anchor="end" fill="#a9b7c6">500</text><text x="46" y="86.0" font-size="15" text-anchor="end" fill="#a9b7c6">1,000</text><text x="62.6" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="126.2" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="211.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="370.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><rect x="94" y="40" width="64" height="196" fill="#34d399" opacity="0.16"/><path d="M62.6 50.0L65.2 87.2L67.9 112.0L70.5 129.7L73.2 143.0L75.8 153.3L78.5 161.6L81.2 168.4L83.8 174.0L86.4 178.8L89.1 182.9L91.8 186.4L94.4 189.5L97.0 192.2L99.7 194.7L102.3 196.8L105.0 198.8L107.7 200.6L110.3 202.2L112.9 203.7L115.6 205.0L118.2 206.2L120.9 207.4L123.5 208.4L126.2 209.4L128.8 210.3L131.5 211.2L134.1 212.0L136.8 212.8L139.4 213.5L142.1 214.1L144.8 214.7L147.4 215.3L150.1 215.9L152.7 216.4L155.3 216.9L158.0 217.4L160.6 217.9L163.3 218.3L165.9 218.7L168.6 219.1L171.2 219.5L173.9 219.8L176.6 220.2L179.2 220.5L181.8 220.8L184.5 221.1L187.2 221.4L189.8 221.7L192.4 222.0L195.1 222.2L197.8 222.5L200.4 222.7L203.0 222.9L205.7 223.2L208.3 223.4L211.0 223.6L213.7 223.8L216.3 224.0L218.9 224.2L221.6 224.4L224.2 224.6L226.9 224.7L229.5 224.9L232.2 225.1L234.8 225.2L237.5 225.4L240.2 225.5L242.8 225.7L245.4 225.8L248.1 225.9L250.8 226.1L253.4 226.2L256.0 226.3L258.7 226.5L261.4 226.6L264.0 226.7L266.6 226.8L269.3 226.9L271.9 227.0L274.6 227.1L277.2 227.2L279.9 227.3L282.5 227.4L285.2 227.5L287.9 227.6L290.5 227.7L293.1 227.8L295.8 227.9L298.4 228.0L301.1 228.1L303.8 228.2L306.4 228.2L309.1 228.3L311.7 228.4L314.3 228.5L317.0 228.6L319.6 228.6L322.3 228.7L324.9 228.8L327.6 228.8L330.2 228.9L332.9 229.0L335.6 229.0L338.2 229.1L340.8 229.2L343.5 229.2L346.1 229.3L348.8 229.4L351.4 229.4L354.1 229.5L356.8 229.5L359.4 229.6L362.1 229.6L364.7 229.7L367.3 229.7L370.0 229.8" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M62.6 231.3L65.2 230.2L67.9 229.0L70.5 227.9L73.2 226.7L75.8 225.5L78.5 224.4L81.2 223.2L83.8 222.1L86.4 220.9L89.1 219.7L91.8 218.6L94.4 217.4L97.0 216.2L99.7 215.1L102.3 213.9L105.0 212.8L107.7 211.6L110.3 210.4L112.9 209.3L115.6 208.1L118.2 206.9L120.9 205.8L123.5 204.6L126.2 203.4L128.8 202.3L131.5 201.1L134.1 200.0L136.8 198.8L139.4 197.6L142.1 196.5L144.8 195.3L147.4 194.2L150.1 193.0L152.7 191.8L155.3 190.7L158.0 189.5L160.6 188.3L163.3 187.2L165.9 186.0L168.6 184.8L171.2 183.7L173.9 182.5L176.6 181.4L179.2 180.2L181.8 179.0L184.5 177.9L187.2 176.7L189.8 175.6L192.4 174.4L195.1 173.2L197.8 172.1L200.4 170.9L203.0 169.7L205.7 168.6L208.3 167.4L211.0 166.2L213.7 165.1L216.3 163.9L218.9 162.8L221.6 161.6L224.2 160.4L226.9 159.3L229.5 158.1L232.2 156.9L234.8 155.8L237.5 154.6L240.2 153.5L242.8 152.3L245.4 151.1L248.1 150.0L250.8 148.8L253.4 147.7L256.0 146.5L258.7 145.3L261.4 144.2L264.0 143.0L266.6 141.8L269.3 140.7L271.9 139.5L274.6 138.3L277.2 137.2L279.9 136.0L282.5 134.9L285.2 133.7L287.9 132.5L290.5 131.4L293.1 130.2L295.8 129.1L298.4 127.9L301.1 126.7L303.8 125.6L306.4 124.4L309.1 123.2L311.7 122.1L314.3 120.9L317.0 119.8L319.6 118.6L322.3 117.4L324.9 116.3L327.6 115.1L330.2 113.9L332.9 112.8L335.6 111.6L338.2 110.5L340.8 109.3L343.5 108.1L346.1 107.0L348.8 105.8L351.4 104.6L354.1 103.5L356.8 102.3L359.4 101.2L362.1 100.0L364.7 98.8L367.3 97.7L370.0 96.5" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="2 5"/><path d="M62.6 45.3L65.2 81.4L67.9 105.0L70.5 121.6L73.2 133.7L75.8 142.9L78.5 150.0L81.2 155.6L83.8 160.1L86.4 163.7L89.1 166.6L91.8 169.0L94.4 170.9L97.0 172.5L99.7 173.7L102.3 174.8L105.0 175.6L107.7 176.2L110.3 176.6L112.9 176.9L115.6 177.1L118.2 177.2L120.9 177.2L123.5 177.1L126.2 176.9L128.8 176.6L131.5 176.3L134.1 176.0L136.8 175.6L139.4 175.1L142.1 174.6L144.8 174.1L147.4 173.5L150.1 172.9L152.7 172.2L155.3 171.6L158.0 170.9L160.6 170.2L163.3 169.5L165.9 168.7L168.6 167.9L171.2 167.2L173.9 166.4L176.6 165.5L179.2 164.7L181.8 163.9L184.5 163.0L187.2 162.1L189.8 161.2L192.4 160.3L195.1 159.4L197.8 158.5L200.4 157.6L203.0 156.7L205.7 155.7L208.3 154.8L211.0 153.8L213.7 152.9L216.3 151.9L218.9 151.0L221.6 150.0L224.2 149.0L226.9 148.0L229.5 147.0L232.2 146.0L234.8 145.0L237.5 144.0L240.2 143.0L242.8 142.0L245.4 140.9L248.1 139.9L250.8 138.9L253.4 137.9L256.0 136.8L258.7 135.8L261.4 134.7L264.0 133.7L266.6 132.7L269.3 131.6L271.9 130.5L274.6 129.5L277.2 128.4L279.9 127.4L282.5 126.3L285.2 125.2L287.9 124.2L290.5 123.1L293.1 122.0L295.8 121.0L298.4 119.9L301.1 118.8L303.8 117.7L306.4 116.7L309.1 115.6L311.7 114.5L314.3 113.4L317.0 112.3L319.6 111.2L322.3 110.1L324.9 109.0L327.6 107.9L330.2 106.9L332.9 105.8L335.6 104.7L338.2 103.6L340.8 102.5L343.5 101.4L346.1 100.3L348.8 99.2L351.4 98.1L354.1 96.9L356.8 95.8L359.4 94.7L362.1 93.6L364.7 92.5L367.3 91.4L370.0 90.3" fill="none" stroke="#facc15" stroke-width="4"/><text x="126.2" y="32" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">much the same</text><text x="264.0" y="119.69999999999999" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">total</text><text x="317.0" y="145.75" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">loss</text><text x="317.0" y="219.56" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">work</text><text x="218" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">days between checks</text></svg>
```

## Five prediction mistakes that keep coming back
**Taking the shock for the rhythm.** Nilo asked for a daily review after a bad bill. Fear of the last event sets the frequency, and the frequency stays after the fear has gone. That is why the rhythm needs a review date.

**Counting the loss and forgetting the work.** The bill shows the machine. Nobody bills the twenty minutes of twelve people.

**Counting the rhythm and forgetting the response.** Suppose each alert takes five days to turn into action, as in the test with the group of twelve. That adds $2 \times 30 \times 5 = 300$ a month, whatever the interval. With the program that costs 1 per check, the daily bill goes from 60 to 360. Five sixths of the cost become waiting for people. Changing the frequency does not touch that part.

**Thinking that a good alert is one that misses nothing.** It is the most expensive mistake, and it deserves a section.

**Thinking that a rule left alone stays right.** The limit was chosen for that month's usage. Six months later the shop has doubled, and the same limit sounds every day or never.

## Why a 95% detector is wrong most of the time
Imagine that Wheatfield has 400 resources, and that 4 of them really are forgotten. A program catches 95% of the forgotten ones and wrongly flags 5% of the others. It sounds like a good program. Out of every ten alerts, how many are true?

Most people answer nine. Count. Of the 4 forgotten, it finds 3.8. Of the 396 in use, it flags 19.8. That makes 23.6 alerts, with 3.8 true: **16%**. Out of every six alerts, five are mistakes.

```svg alt="Grid of 24 circles. Four are solid with a tick and twenty are hollow with a cross" legenda="Each circle is an alert. Count the solid ones: they are the only ones worth an action. Numbers rounded from the sum in the text."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="44" cy="70" r="16" fill="#34d399"/><path d="M37 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="88" cy="70" r="16" fill="#34d399"/><path d="M81 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="132" cy="70" r="16" fill="#34d399"/><path d="M125 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="176" cy="70" r="16" fill="#34d399"/><path d="M169 70l5 6 9-11" fill="none" stroke="#0f1419" stroke-width="3.5"/><circle cx="220" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M214 64l12 12M226 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="264" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M258 64l12 12M270 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="308" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M302 64l12 12M314 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="352" cy="70" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M346 64l12 12M358 64l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="44" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M38 114l12 12M50 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="88" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M82 114l12 12M94 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="132" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M126 114l12 12M138 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="176" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M170 114l12 12M182 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="220" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M214 114l12 12M226 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="264" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M258 114l12 12M270 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="308" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M302 114l12 12M314 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="352" cy="120" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M346 114l12 12M358 114l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="44" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M38 164l12 12M50 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="88" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M82 164l12 12M94 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="132" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M126 164l12 12M138 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="176" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M170 164l12 12M182 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="220" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M214 164l12 12M226 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="264" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M258 164l12 12M270 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="308" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M302 164l12 12M314 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="352" cy="170" r="15" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M346 164l12 12M358 164l-12 12" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="32" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">24 alerts from the 95% detector</text><circle cx="60" cy="219" r="8" fill="#34d399"/><text x="78" y="224" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">4 truly forgotten</text><circle cx="60" cy="245" r="7" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="78" y="250" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">20 in use, flagged by mistake</text></svg>
```

The cause is called the base-rate fallacy: whoever reads "catches 95%" forgets how many good cases there are to be confused. Stefan Axelsson took the reasoning to computer security in 2000. In his example, with two intrusions a day hidden in a million records, a detector that never misses an intrusion has to be wrong on fewer than one in a hundred thousand normal records for two thirds of the alarms to be true. With a hundred false alarms a day, the chance that an alarm is real falls to about 2% [@axelsson2000, p. 193-194].

What limits a detector of something rare is the false alarm, and not the ability to find. See what happens at Wheatfield when only that improves:

| False alarm | False alerts | True alerts | Of every 100 alerts, true |
|---|---|---|---|
| 5% | 19.8 | 3.8 | 16 |
| 1% | 4.0 | 3.8 | 49 |
| 0.2% | 0.8 | 3.8 | 83 |

How do you lower the false alarm without buying anything? Require the signal to last. Low usage in one reading is common. Low usage for seven days running, including a month end, is rare in a living resource. The price is waiting longer before warning, and you already know how to work that out: 30 a day, per resource.

The other way out is to change the base rate. Look where forgetting is common, such as test environments with no owner, and leave production to another rule. The same program, in the right place, is right more often.

## When people mispredict themselves
There is one last mistake, about whoever receives the alert. When asked, people say they would act on seeing a forgotten resource. The data we have on requests by message tells another story. Four hundred students received the same request for help by email, with an indication that 0, 1, 14 or 49 other people had received it too. Of those who saw themselves alone or in a pair, 36% replied. Of those who saw a long list, 14% did [@blair2005, p. 175].

The curious detail is in the middle. One extra person changed almost nothing, and fifty were no worse than fifteen [@blair2005, p. 175]. An owner and a stand-in on the same alert, then, is a safe design. The whole team in the address field is another matter. The study has clear limits: students, a request from a stranger, one university. The direction, though, agrees with a meta-analysis of 105 effects and more than 7,700 participants on helping when others are present, which found less help when there are more people, with an average effect of −0.35 standard deviations [@fischer2011].

# rodar
## The same meeting with four changes
At the meeting, Bento added two columns. His sum assumes that the review always finds the forgotten resource and that someone switches it off at once. Neither is usually true. The program below puts both into the sum. It runs on your machine, and you can swap the numbers for your own team's.

```python rodar
from math import sqrt


def total(days, review, cases, per_day, hit=1.0, wait=0):
    find = days * (1 / hit - 0.5) + wait
    work = review * 30 / days
    return work + cases * per_day * find


def best(review, cases, per_day, hit=1.0):
    leak = cases * per_day / 30
    return sqrt(review / (leak * (1 / hit - 0.5)))


print("case                best   day    week  month")
cases = [
    ("person, 40", 40, 1.0, 0),
    ("program, 1", 1, 1.0, 0),
    ("sees only half", 40, 0.5, 0),
    ("5-day response", 1, 1.0, 5),
]
for name, price, hit, wait in cases:
    m = best(price, 2, 30, hit)
    v = [total(d, price, 2, 30, hit, wait) for d in (1, 7, 30)]
    print(f"{name:16} {m:5.1f} d {v[0]:5.0f} {v[1]:6.0f} {v[2]:6.0f}")
```

Read it row by row.

**The person at 40.** The best interval is 6.3 days. Weekly, at 381, is two above the best possible, which would be 379.

**The program at 1.** The best interval falls to one day. The price of a check fell forty times, and the ideal rhythm rose a little over six times. Keep the proportion: **the rhythm moves with the square root of the price.** Making checks much cheaper calls for more checking, and far less of it than intuition suggests.

**The review that sees half.** If each review has a 50% chance of noticing the forgotten resource, weekly goes from 381 to 801, and the best interval drops to 3.7 days. A checklist that helps the person see better pays more than one extra meeting.

**The five-day response.** The best interval is still one day, and the daily total jumps from 60 to 360. The delay in acting does not change the ideal rhythm. It is added from outside, whole.

That last row sets the priorities of anyone building a routine. First, shorten the time between alert and action. Then make the check see better. Only after that, argue about the frequency.

## What a shorter response is worth
The order above sounds abstract. Put a price on it. With two oversights a month at 30 a day, each day of delay costs 60 a month. Moving from the group of twelve to the owner, from five days to one, is worth 240 a month. Moving from a daily check to one every six hours would save, at most, half a day of delay, or 30 a month, if the data arrived at that pace. And it does not.

What shortens the response? Three things that fit in the alert itself: the name of whoever answers, the action ready to be confirmed and what happens if nobody replies. "Low usage on resource i-0a3" asks for an investigation. "Bento, the environment `easter-test` has not been used for seven days and costs 30 a day. I will stop it on Friday at 6 pm. Reply *keep* to put it off for a week" asks for one word.

Notice that the second message reverses the meaning of silence. In the first, silence keeps the spending going. In the second, silence ends the spending, with a warning, a deadline and a possible return. It is the strongest design decision in this lesson, and the most dangerous one. It is acceptable only where stopping is cheap and reversible. The next section shows how to tell.

## When the machine may decide alone
Stopping something wrongly has a price, $L$. Stopping it rightly saves a value, $G$. If the chance that the resource really is forgotten is $p$, acting alone pays when the expected gain covers the expected loss:

$$ p\,G \ge (1-p)\,L \quad\Longleftrightarrow\quad p \ge \frac{L}{L+G} $$

The numbers are made up. Stopping rightly saves 90, which is three days of a resource at 30.

| Environment | Loss if wrong | Certainty required | Who decides |
|---|---|---|---|
| test, back within minutes | 60 | 40% | the machine, with an alert |
| staging, stops a team for half a day | 300 | 77% | the machine, after confirmation |
| production, stops payroll | 50,000 | 99.8% | a person |

The detector in the previous part was right 16% of the time. It is not good enough even for the test environment. With false alarms at 1%, it reaches 49% and becomes good enough for test. None of its three versions comes near what production requires.

The sentence from the short part, "the machine acts alone only where a mistake is cheap and reversible", now has a ruler. **Reversible** means a small $L$. So does **cheap**. Making an action reversible, for example by stopping instead of deleting, lowers $L$ and widens what can be automated. That investment often pays more than improving the detector, because the detector improves little by little and $L$ can fall all at once.

The table has a trap. It assumes that $L$ is known and has a ceiling. For payroll, 50,000 is a guess, and the real harm includes people without wages. When you cannot write down the worst case, the answer is "a person", and the sum must not be used to get round that.

## How long to wait before stopping what is idle
The program saw an environment idle for two hours. Should it stop now? If someone comes back in ten minutes, that person loses time starting it again. If nobody comes back until Monday, every hour of waiting is money thrown away. You do not know which of the two futures will happen.

There is a rule that works without predicting anything: **wait until the idle spending equals the cost of restarting, and then stop.** An environment that costs 12 an hour, and whose restart costs 60 in people's time, waits five hours. With that rule you never pay more than twice what someone who knew the future would pay. The proof is in the next part.

See it in three pauses on one day: two hours, three hours and forty hours.

| Policy | 2-hour pause | 3-hour pause | 40-hour pause | Total |
|---|---|---|---|---|
| stop at once | 60 | 60 | 60 | 180 |
| never stop | 24 | 36 | 480 | 540 |
| wait five hours | 24 | 36 | 60 + 60 | 180 |
| someone who knows the future | 24 | 36 | 60 | 120 |

The rule paid 1.5 times the ideal. Stopping at once tied on this day, and would lose badly on a day with many short pauses.

Microsoft's serverless database service uses a version of the idea, the logical pause: the database stays idle and still reserved for a while, before it gives the resources back. The team published measurements. Half of the idle periods ended within a few hours [@poppe2022, p. 1279]. As the wait went from one to eleven hours, between 26% and 70% of pauses were avoided [@poppe2022, p. 1285]. The paper comes from the supplier itself, and there the saving from an avoided pause is the supplier's.

## The budget that sounds too late
Nilo still wants a limit that holds the bill. Suppose a ceiling of 30,000 a month, normal spending of 1,000 a day and a delay of two days between spending and the system acting, adding up the arrival of the data, the evaluation and the execution.

If the trigger sits at 30,000, the month closes at 32,000. To hold it, the trigger has to come earlier, at $30{,}000 - 2 \times 1{,}000 = 28{,}000$. Google's documentation makes the same recommendation in words: set the budget below the money available, because of the delays [@gcpfat].

Now the accident. A program stuck in a loop takes spending to 6,000 a day. The trigger at 28,000 fires, and the month closes at 40,000. To guarantee 30,000 against that accident, the trigger would have to sit at 18,000, and it would sound every month for no reason.

**A money limit does not protect against acceleration.** Against acceleration there are quotas: a maximum number of machines or calls, which the service applies on the spot, without waiting for the bill. The money limit is for slow drift, which is the more common case. They are two routines, with two signals.

Automatic action also has documented blind spots. On AWS, the alert for actual spending is sent once per period, when the amount first crosses the limit. And stopping a machine that belongs to an automatic scaling group does not work, because the group starts another in its place [@awsboas]. Whoever configured the action and never saw it fire has a hope, and not a control. Test it with a toy limit, in a toy environment.

## What Google learned by taking the task away from people
The best documented example of an automated cost routine is internal to Google. Every program that runs there has to declare a limit for memory and processor. People declare too much, for fear of running short. The slack between what is declared and what is used is idle money.

A system began to adjust those limits by itself. Among services under automatic control, the slack was 23%. Among the manual ones, 46% [@rzadca2020, p. 1]. Services severely affected by running out of memory fell tenfold [@rzadca2020, p. 1]. Saving and safety improved together, which goes against the idea that one always pays for the other.

Why did people do worse? The paper has a number that answers. In a sample of 10,000 services with manual limits, there were 334 changes in a month [@rzadca2020, p. 11]. Almost nobody touches them. The authors work out that, at thirty minutes per adjustment, even that small number added up to about a month of one person's work [@rzadca2020, p. 13]. The manual routine existed on paper. In practice, the first choice stayed for good.

The study is observational, and the authors say so: services were not drawn at random for one group or the other. A set of 500 services that migrated, compared with themselves before and after, showed the same direction [@rzadca2020, p. 8-11].

The part that is most useful to anyone who is not Google is in the section on trust. The path had five steps [@rzadca2020, p. 12]:

1. simulate with old data, looking at the worst cases, and not only at the average;
2. run in production without acting, recording what it *would have* done;
3. act on a small fraction, where a complete failure would be absorbed;
4. show the recommendation on the dashboard of those who have not joined yet;
5. switch it on by default for small services, with advance notice and the right to leave.

Replace "memory limit" with "stop at night" and you have a rollout plan. The second step is the one almost everybody skips. Two weeks of "I would have stopped these eleven" show payroll on the list before anyone goes without wages.

# linhas
## Lines 1 to 4: the whole sum, with proof
The first four lines of the sheet are a model. It is worth writing out in full, because each assumption becomes a question to ask your team.

::: teorema The best interval between checks
Drifts arise at random, on average $\lambda$ per day, and each one costs $r$ per day until it is dealt with. A check costs $c$ and happens every $T$ days. It notices each drift with chance $q$, independently. Once noticed, the drift takes $a$ days to be dealt with. The average cost per day is
$$ C(T) = \frac{c}{T} + \lambda r\left[T\left(\frac{1}{q}-\frac{1}{2}\right) + a\right] $$
and the lowest cost is at
$$ T^* = \sqrt{\frac{c}{\lambda r\left(\frac{1}{q}-\frac{1}{2}\right)}} $$
:::

::: demonstracao
**The time until it is noticed.** If drifts arise at random in time, each one falls at a uniform point of the interval. The wait until the next check is $T/2$ on average. That check notices with chance $q$. The average number of checks that fail before the first that succeeds is $(1-q)/q$, and each failure costs another $T$ days. The average wait is $T/2 + T(1-q)/q = T(1/q - 1/2)$.

**The cost.** There are $1/T$ checks per day, at $c$ each. There are $\lambda$ drifts per day, each lasting $T(1/q-1/2)+a$ on average and costing $r$ per day. Adding up gives $C(T)$.

**The minimum.** Write $k = \lambda r(1/q-1/2)$. The part that depends on $T$ is $c/T + kT$. For any positive values, $\left(\sqrt{c/T} - \sqrt{kT}\right)^2 \ge 0$, and so $c/T + kT \ge 2\sqrt{ck}$. Equality holds when $c/T = kT$, that is, at $T^* = \sqrt{c/k}$.
:::

Check it with Wheatfield: $\lambda = 2/30$, $r = 30$, $c = 40$ and $q = 1$. So $\lambda r = 2$, $k = 1$ and $T^* = \sqrt{40} = 6.3$ days.

The formula is a relative of one of the oldest in management, the economic order quantity, which chooses how much to buy each time so as to balance the price of ordering and the price of stock. The shape is the same, one cost that falls with $T$ and another that rises. A paper of 1988 starts from a fact that was already known there: the cost is not very sensitive to a wrong choice of quantity [@dobson1988]. In our case, that takes one line to prove.

::: teorema The bottom is flat
If the interval used is $x$ times the best one, the part of the cost that depends on the interval is multiplied by $\frac{1}{2}\left(x + \frac{1}{x}\right)$.
:::

::: demonstracao
With $T = xT^*$, the variable part is $\frac{c}{xT^*} + kxT^*$. At the best point, the two terms both equal $\sqrt{ck}$. The sum becomes $\sqrt{ck}\left(\frac{1}{x} + x\right)$. Dividing by the minimum, $2\sqrt{ck}$, gives the result.
:::

| Error in the interval | Extra cost |
|---|---|
| 1.5 times longer or shorter | 8% |
| 2 times | 25% |
| 3 times | 67% |
| 4 times | 112% |

The square root helps a second time. To get the interval wrong by a factor of two, one of the numbers on the sheet has to be wrong by a factor of four. **You can estimate badly and still choose well.** That is why it makes sense to begin with a week of observation, instead of a measurement project.

What the proof teaches beyond the number:

- **The response $a$ does not appear in $T^*$.** Delay in acting is a separate cost, and no frequency reduces it.
- **The chance $q$ appears inside the root and outside it.** Seeing badly raises the cost and calls for more checks at the same time.
- **Ten times more drifts call for 3.2 times more checks.** If oversights go from two to ten a month, as Nilo asked, the interval falls from 6.3 to 2.8 days.

## Where the sum breaks
Three assumptions deserve suspicion.

**At random in time.** If every oversight is born on Friday afternoon, the best check is on Friday evening, once a week, and it costs almost nothing in loss. The interval matters less than the moment. Before you choose the frequency, look at which day the drifts are born.

**Independence between checks.** The model assumes that whoever did not see it today may see it next time. When the resource does not appear in the report, because it sits in an account nobody included, the chance of seeing it is zero for ever. Repeating does not help. The defence is different: compare, now and then, the total the program can see with the total on the bill. The difference is the size of the blind spot.

**Cost proportional to time.** A forgotten resource costs by the day. Data deleted by mistake or a leaked key does not. If the damage comes all at once, the periodic check always arrives late, and the right control is the one that acts before.

## Line 5: the proof of the waiting rule
"Watch it unfold" claimed that waiting until idle spending equals the cost of restarting never costs more than twice the ideal. The problem is known as ski rental: rent by the day or buy, without knowing how many days of snow there will be.

::: teorema Stopping without knowing the future
Staying idle costs $h$ per hour. Restarting costs $B$. The rule "stop after $B/h$ idle hours" pays, in any pause, at most 2 times what someone who knew its length would pay. No rule with a fixed wait guarantees less than 2.
:::

::: demonstracao
**At most 2.** Let $D$ be the length of the pause. Whoever knows the future pays $\min(hD, B)$. If $D \le B/h$, the rule pays $hD$, equal to the ideal. If $D > B/h$, it pays $B$ for waiting and $B$ for restarting, $2B$, and the ideal is $B$.

**No guarantee can be lower.** Take a rule that waits $w$ hours. Imagine a pause that ends right after $w$. The rule pays $hw + B$. The ideal is $\min(hw, B)$. If $hw \le B$, the ratio is $1 + B/(hw) \ge 2$. If $hw > B$, it is $1 + hw/B > 2$. With $w = 0$ the ratio grows without limit, because a one-second pause would cost $B$.
:::

The number 2 is the best possible for fixed rules, and the proof shows the culprit: the unlucky pause, which ends right after you stop. If the wait is drawn at random in the right way, bad luck no longer has a target, and the guarantee improves to about 1.58. Karlin and colleagues showed that in 1990, for problems of memory shared between processors [@karlin1990, p. 301-302]. The same paper shows that a rule that learns from the pauses already seen reaches the same mark, when the pattern is stable.

For a team, the fixed rule is worth more than the random one, because it can be explained in one sentence. And it brings a question that almost nobody asks: how much does it cost, in people's time, to start this again? Whoever cuts the cost of restarting shortens the wait in the same proportion.

## The Tuesday meeting seen from inside
The sixth step of the meeting settled it: Tuesday, twenty minutes, Bento presents, cancelled when there is nothing to decide. Each piece answers a known problem.

**The fixed day** takes the question "when shall we meet?" off the table. **The twenty minutes** force a choice. **One person presenting** prevents twelve from reading the same chart in silence. **The cancellation** is the rarest part, and it keeps the routine from becoming a rite.

What should you take to it? The criterion comes from Simons' division. Whatever has a clear limit and an agreed action stays with the machine and does not take up the table. What goes to the table is what no rule settled:

| Item on the agenda | Question | Output |
|---|---|---|
| exception expiring this week | does the reason still exist? | renew with a date, or end it |
| alert with no answer | who is the real owner? | a new owner, or stop with a deadline |
| drift that came back three times | is the rule wrong, or the design? | change the limit or open a piece of work |
| new spending that fits no rule | what do we want from it? | its own target, or nothing for now |

The third row is the most valuable. A drift that comes back three times is no longer a drift. Treating each return as news is the most tiring way of not learning.

There is Brazilian evidence that the way control is used matters. A master's dissertation at a federal university in Rio Grande surveyed 110 people at a large retailer. Interactive use of controls went with more reported productivity, with a coefficient of 0.49. Diagnostic use on its own showed no effect. Together, the two reinforced each other [@ehlert2024, p. 42, 47]. These are people's own answers, in one company, and the author notes the limits of the questionnaire [@ehlert2024, p. 53]. The modest reading: a dashboard that only chases people does not help those who work, and a conversation with no number limps too.

## Five rhythms and what fits in each
The interview answer named four cadences. Add the one by the minute, and each gains a justification.

| Rhythm | What changes at that speed | Who | What comes out |
|---|---|---|---|
| by the minute | number of machines, calls | machine | quota applied on the spot |
| daily | idle resource, empty tag, jump in cost | machine, with an alert to the owner | stop, confirm or postpone |
| weekly | exceptions and alerts with no answer | owners, twenty minutes | decision with a name and a date |
| monthly | unit cost, forecast against actual | owners, finance and product | change of course or of target |
| quarterly | contract, split rule, the limits themselves | leadership | revised rule |

The month comes from the accounting calendar, and not from the speed of anything. Unit cost is in [aula:unitario], and splitting shared cost is in [aula:showback].

The last row holds the item that keeps the routine alive: the limits themselves. A limit is a hypothesis about what is normal. The company changes, and the hypothesis ages in silence.

## An exception with no date is a stock that only grows
In the short part, payroll got an exception with a reason, a date and an owner. The date looks like a bureaucratic detail. A sum shows that it is not.

If three exceptions arise each month and each is valid for three months, how many will be open once things settle? Nine. It is Little's law, proved in [aula:littleproc]: what is inside equals what comes in each month times how long it stays. If none expires, the time it stays is infinite. After one year there are 36, after three years 108. The rule is still written down, and it no longer applies.

The same sum gives the limit of the routine. If Tuesday has room to review three exceptions a week, that is 13 a month. With three months' validity, the team can sustain 39 open ones. Above that, the validity has to be longer or the rule has to change. Wheatfield set ten exceptions as a sign that the rule is wrong, and that is a cautious number.

**Renewing should cost a little more than letting it lapse.** Whoever renews writes a new sentence. If the sentence is the same three times running, the exception is permanent, and the honest thing is to change the rule so that it fits.

## People react to the night watch
For resources, a fixed interval is excellent. For people, there is an earlier question: what do they do between one check and the next?

Suppose that a team's care in each week depends on the chance of being checked that week, and that the first points of chance weigh more than the last. From 0% to 10%, care rises a lot. From 90% to 100%, hardly at all. Mathematicians call that shape concave.

::: teorema Spreading the chance yields more care
If care is a concave function $e(h)$ of the chance $h$ of a check in the week, then, for the same average number of checks, average care is highest when the chance is equal in every week.
:::

::: demonstracao
Let $h_1, \dots, h_n$ be the chances in $n$ weeks, with mean $\bar h$. By Jensen's inequality, which holds for every concave function, $\frac{1}{n}\sum e(h_i) \le e(\bar h)$. The right-hand side is the average care when every week has chance $\bar h$.
:::

This has been measured in a place where care decides lives. Nursing homes in the United States are inspected without notice, about once a year. Without notice does not mean unpredictable: right after a visit, the chance of another is almost zero, and it climbs fast from about 35 weeks on [@gandhi2026, p. 1]. The homes relax at the start of the cycle and tighten care as the next visit approaches. Patients' survival follows that swing [@gandhi2026, p. 3].

```svg alt="Two charts. At the top, with visits on predictable dates, care falls after each visit and rises before the next. At the bottom, with random dates, care stays almost constant" legenda="Compare the two solid lines. The number of visits is similar; what changes is whether they can be guessed. A sketch of the idea, not the study's data."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="16" y="28" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Predictable date</text><text x="16" y="168" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Random date</text><g stroke="#2b3a4a" stroke-width="2"><path d="M20 126H384M20 266H384"/></g><path d="M20 60C34 112 80 116 110 112S180 90 200 60C214 112 260 116 290 112S360 90 380 60" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M20 50V126" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M200 50V126" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M380 50V126" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M20 206C80 198 120 212 180 204S300 210 380 203" fill="none" stroke="#34d399" stroke-width="4"/><path d="M66 190V266" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M236 190V266" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M300 190V266" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><text x="210" y="58" font-size="15" text-anchor="start" fill="#facc15">visit</text><text x="246" y="192" font-size="15" text-anchor="start" fill="#facc15">visit</text><text x="110" y="92" font-size="15" text-anchor="middle" fill="#e6edf3">care</text><text x="150" y="238" font-size="15" text-anchor="middle" fill="#e6edf3">care</text><text x="384" y="286" font-size="15" text-anchor="end" fill="#a9b7c6">time →</text></svg>
```

The authors' model estimates that making the dates unpredictable, with the same number of visits, would save as many lives as increasing visits by 10% [@gandhi2026, p. 3-4]. The price is a loss of 2.7% in the regulator's information, because some places go longer without a visit [@gandhi2026, p. 4]. The same pattern of predictable rhythm appears in restaurants, mines and factories inspected by other agencies [@gandhi2026, p. 2].

The text is a working paper of May 2026, with no peer review on record yet, and the lives saved come from a simulation. What is measured, and not simulated, is the cycle of effort.

**For cloud cost, the translation is direct.** The automatic daily check stays fixed, because a machine does not relax. A check by people on people's work, such as "are the tags right?", yields more when part of it is random. Draw five resources a week, from any team. If 5% are wrong, five draws find some error in 23% of weeks, and twenty find one in 64%. Tell everyone that the draw exists, and never use the result against a person.

# quebre
## A blank field, one year, and a deletion with no warning
Wheatfield's 5% rule almost stopped payroll. In May 2024, a real case went further. Google Cloud published its account of the incident with a customer in Australia [@gcve2024].

In early 2023, the supplier's operators used an internal tool to create the customer's environment. One parameter was left blank. The system filled the gap with a value nobody knew about: a fixed term of one year, with automatic deletion at the end. A year later, the environment was deleted. The customer received no warning, because the warning existed for deletions requested by the customer, and this was not one.

Read the case with the six parts of the routine. There was an automatic action and there was a rhythm. What was missing was the owner, who did not know about the term, and the way out, which would have been the warning. Recovery took days of round-the-clock work by both teams. The backups kept in another service survived and were decisive [@gcve2024].

Three lessons for anyone who stops resources by rule:

- **An expiry is a request for confirmation, and not an order to delete.** When the date comes, stop the resource. Delete it after a waiting period, with another warning.
- **The warning has to cover every path.** There it covered only one, and the accident came by the other.
- **An empty field has to be an error.** A default value that nobody knows is a decision taken by nobody.

The account was written by the company that made the mistake. It says the case was isolated, and we have no way to check. What it admits against its own interest, the blank field and the lack of warning, deserves more credit than the praise it gives itself.

## When those who measure adjust their own alarm
The routine of Brazil's Fiscal Responsibility Law has a sensor, spending on staff, and a guard, the Court of Accounts. A paper of 2020 examined how the courts themselves measured **their own** spending. Each interpreted what counts. Under the National Treasury's manual, five state courts would have gone over the maximum in 2018, and four would have reached the 95% limit. By their own reckoning, that did not show [@teixeira2020, p. 1747, 1755]. The author notes that there is an incentive to keep the divergence, because it widens the margin of whoever measures [@teixeira2020, p. 1754].

No trigger failed. The number that reaches the trigger had been negotiated beforehand. In the cloud this happens with no bad faith: "that cost belongs to the platform", "this month had a big test, take it out", "migration does not count". Each exclusion has an argument. Together, they switch off the alarm.

The defence fits on one line of the report. Always show two numbers: the one the rule uses and the total on the bill. The difference between them is an indicator too, and when it grows, that is what the conversation is about.

Another effect of the same law appeared from below. Most municipalities spent less on staff than the cap. Studies cited in a paper of 2025 record that, after the law, this spending tended to grow precisely in those that were below it, and the adjustment fell on investment [@pacheco2025, p. 2]. **A high ceiling can be read as permission.** If a team's budget is 10,000 and it spends 6,000, a green dashboard says "4,000 left". Show the trend next to the limit.

## The alert that rings so often it disappears
"Predict" showed the sum. Real life has a portrait of it.

Researchers studied more than 4 million alerts over two years in Huawei's cloud, from 2,010 rules, and surveyed 18 people who were on call. In one stormy morning, from 7:00 to 11:59, there were 2,751 alerts. A single alert, at the lowest level of severity, accounted for about 30% of each hour's total [@yang2022, p. 4-5]. Among the people surveyed, 72% saw a high impact from improper or outdated rules. And 78% found the written procedures of limited help, including everyone with more than three years' experience [@yang2022, p. 5-6].

The study is about failures, and not cost. The mechanism is the same. A rule is created after a shock, nobody retires it, and the whole set turns into noise. The authors also observe that prevention guidelines existed and were not strictly followed [@yang2022, p. 7].

In medicine the phenomenon has a name: alarm fatigue. In a coronary care unit of a Brazilian public hospital, researchers counted 426 alarms in 40 hours of observation, 10.6 an hour. The most disturbing finding is another one. The arrhythmia alarm, which matters a great deal to the people in those beds, was switched on for 20% of patients by day and 46% by night [@bridi2014]. The team lived with a lot of sound and little signal. Silencing was the defence available, and it took the important warning with it. This is a single unit, with five beds observed.

That is why every alert rule needs a **birth certificate and a death certificate**: who created it, for which decision, and under what condition it goes. One measure helps with the clear-out: of every ten times it fires, how many turned into action? Below three, the rule is a candidate to be dropped, to have its limit changed or to become a line in the weekly report. The cut-off of three is this lesson's suggestion.

## Reacting to every swing doubles the swing
There is a failure opposite to the ignored alert: taking every alert too seriously. One day's spending came 8% above normal, and someone cuts 8% of capacity. The next day it is 6% below, and the person gives 6% back. It looks like diligence.

W. Edwards Deming demonstrated the mistake with a funnel and a marble, dropped over a target. Whoever moves the funnel after each drop, to make up for the last error, scatters the marble more than someone who leaves the funnel still. He called it tampering: acting on chance as if it were a cause [@reshef2005]. How much is lost can be proved.

::: teorema Correcting chance
Spending swings at random around the target, with no trend: on day $t$, the deviation is $\varepsilon_t$, independent, with variance $\sigma^2$. If every day someone makes up in full for the deviation they have seen, the variance of the result becomes $2\sigma^2$.
:::

::: demonstracao
Let $a_t$ be the accumulated adjustment and $x_t = a_t + \varepsilon_t$ the result. The person sets $a_{t+1} = a_t - x_t = -\varepsilon_t$. So $x_{t+1} = \varepsilon_{t+1} - \varepsilon_t$, and the variance of the difference of two independent terms is $\sigma^2 + \sigma^2$.
:::

Twice the variance is 41% more typical swing, created by someone who wanted to reduce it. The result holds for pure chance. If there is a trend or a cause, correcting is right. So the first job is to tell one from the other, with the method in [aula:controle].

In the weekly routine the practical rule is cheap: **nobody changes a limit or a capacity because of one point.** Two or three in the same direction open a conversation.

## The person who is left after automation
Automating the check frees people. Frees them for what? Lisanne Bainbridge asked the question in 1983, about power stations and cockpits, and found an irony. Whoever designs the automation takes from people what the designer knows how to automate, and leaves them what could not be automated: a handful of unrelated tasks, almost always the hardest [@bainbridge1983, p. 775].

Two effects she describes show up in cost. Skill is lost without use: someone who has not looked for a forgotten machine in a long time will not know how to look on the day the program stops. And watching something that almost never fails is a task people are bad at, even when motivated. Bainbridge cites vigilance studies in which attention did not hold for more than about half an hour [@bainbridge1983, p. 776].

Who notices that the checking program has stopped? It failed on Tuesday, and the absence of alerts looks like good news. **The program has to report that it ran, and not only what it found.** "I checked 400 resources, nothing to report" is one line a day. Silence then becomes the alarm. And once a quarter, someone does the check by hand. It is the sample that keeps the skill alive and measures what the program lets through.

## December exists in every yearly routine
A routine also creates behaviour on the eve of its deadline. The budget that expires at the end of the year is the most studied example.

In the United States, an analysis of 14.6 million federal purchases showed that the last week of the fiscal year receives almost five times the spending of an ordinary week [@liebman2013, p. 2]. In technology, 12.3% of the year's spending fell in it. Among 686 large technology projects, those born in that week had 2.2 to 5.6 times higher odds of a lower quality score [@liebman2013, p. 3]. The only department allowed to carry its technology surplus into the next year showed neither the spike nor the fall, although the authors warn that it is a single case, with few contracts [@liebman2013, p. 3].

Brazil has its version. A study published in 2026 followed 321 units of the federal government from 2014 to 2024. It found an association between commitments made at the end of the year and reserved payments cancelled later: money set aside in a hurry that turned into nothing [@limafilho2026]. An association, and not proof of cause.

The logic fits any company. If the surplus disappears, spending becomes the rational choice, and if next year's budget depends on this year's spending, saving is punished. Whoever runs cloud cost meets this in November, in the request to "make use of the budget". Two ways out come from the study: let part of the surplus carry over, and do not take it off the following year. The authors' model estimates that a grace period of three months would already yield almost three quarters of the full gain [@liebman2013, p. 4]. It is a simulation, on another kind of spending. The question is good anywhere: what happens here to someone who spends less?

## Checking works when something happens afterwards
Does more checking reduce wrongdoing? A Brazilian experiment answered with a random draw, which is rare. In 2009, the federal audit office drew 120 municipalities and told the mayors by letter: 30 of them would be audited a year later. The chance of an audit rose from about 5% to 25% [@zamboni2018, p. 2-3].

In public purchasing, the share of audited money involved in corruption fell by about 10 percentage points, and the share of processes with evidence of it by about 15. In the quality of health care and in the criteria of the cash transfer programme, the authors found no effect [@zamboni2018, p. 1]. The same letter, the same municipalities, the same chance of a visit. The explanation the authors propose is the consequence: in purchasing, the sanction was heavier and more likely [@zamboni2018, p. 1-2].

For cost, take out the word sanction and keep the structure. **A check with no predictable consequence changes nothing.** The consequence can be gentle, and it has to be certain: the resource stops on Friday, the exception expires, the meeting decides. The report that everyone receives and nobody answers is an audit in those municipalities, on the subject where nothing happened.

The case also warns against stretching it. Corruption is a chosen act, with a gain for whoever does it. A forgotten machine almost never is. Treating forgetting as an offence leads people to hide resources, and the program begins to see less.

## Blocking everything when the money runs out
The scientific source of the short part describes a service that puts the automatic limit into practice. It follows the spending of each account, warns at 50%, 75%, 90% and 100% of the budget and, once over, can stop services in the account [@deochake2025]. The text, not yet peer reviewed, presents the design and the formulas, and brings no measurement of savings or of wrongful stops.

The author himself points out the weakness among future work: the response is fixed, and it would be better to distinguish a critical service, for which it would be right to warn or to cut back what is not essential [@deochake2025]. It is the table of required certainty in "Watch it unfold". Going over budget is a fact about money. It says nothing about which resource may stop.

## The cost dashboard has a bill too
Bento's sum included the work of reviewing. One line is missing: what the tool that keeps watch costs. In the author's practice, that line sits **on the dashboard**, beside what it has helped to save.

Bento adds it up, with invented numbers. The dashboard rereads all the spending every day: 120 a month. A summary goes out by message to twelve people every morning: 60. He spends four hours a month tidying charts: 160. That is 340. Over the quarter, what the team switched off because of the dashboard was worth 420 a month. That leaves 80.

The idea of limiting a control by what it protects is an old one. In Brazil, a decree-law of 1967 tells the federal administration to remove controls that are purely formal or whose cost is evidently greater than the risk [@dl200, art. 14]. Notice "evidently". The rule does not ask for a fine calculation, and it leaves open who estimates the risk.

Nilo does not like what he sees. The dashboard was born of his shock at the bill, and cutting feels like lowering the guard. Bento hesitates too, because he built the charts and is proud of them. Carmem asks one question of each part: **which decision changed because of this in the last three months?**

| Part | Decision that changed | What happens to it |
|---|---|---|
| Automatic daily check, 30 a month, outside this sum | Seven resources stopped | Stays as it is |
| Daily refresh of the charts | None; the conversation is on Tuesday | Becomes weekly: from 120 to 20 |
| Message every morning | None; three people open it | Becomes weekly: from 60 to 8 |
| Twelve charts | Four were used | Four stay; from 160 to 120 |

The dashboard now costs 148. The rule is not "less control": what acts fast stayed daily, and what only informs took on the rhythm of the conversation. Something was lost. If anything odd appears on a Wednesday, the charts show it only on the following Tuesday, and Nilo asked for that to be written down.

::: limite When the saving does not show
A control that prevents a rare disaster looks useless in every month when nothing happens. Carmem's question suits screens and reports. For an emergency quota, a backup or a legal duty, ask something else: what would the day it was missing cost?
:::

### The list of what may stay on
Two short rules find a good part of the waste: what stayed on for nearly the whole week, and what **nobody recognises**. They have a flaw. Every day, and with the same force, they accuse whatever is on for a good reason.

The sensor in Trigal's cold room runs 168 hours a week, and it should: if the dough thaws, the bakery loses the day. Aline looks after it. She received the warning for eleven weeks and, by the sixth, stopped opening the message. In the eleventh week, the same message carried a second item in her name, a test environment that really had been forgotten.

"You keep warning me about something I have already answered," says Aline. "I need the list to be complete," replies Nilo. The way out is a second list, a short one: **the accepted**. Each row has a reason, somebody who answers for it, a spending ceiling and a date. The sensor goes in with a ceiling of 45 a day. While it respects the ceiling, it disappears from the warnings and stays in the total. If it goes over 45, it comes back, because an old reason does not explain new spending.

The resource that nobody recognises takes another path. Bento asks in the common channel, waits a week, stops it without deleting it, and waits two more. He writes "no known owner", and not "abandoned": sometimes the owner is on leave. A list of the accepted has a price too. If it grows without anybody rereading it, it becomes the hiding place of waste. The ceiling and the date are the defence.

::: exercicio Cut a control without switching off the watch
A library checks everybody's bag, item by item, on the way out. That takes two people per shift. Last year, the lost books added up to the equivalent of three days of that work. Say what you would cut, what you would keep, and what you would tell the person who created the rule after a theft.
:::
::: solucao
The control costs far more than the lost books, and it treats everybody as a suspect. Keep some protection for the rare collection, which cannot be bought again, and count the losses each month. Replace the search with a counter at the door or with the record at the desk. To the person who created the rule: "it answered a real theft. I will write down the number that would make us go back to it. What number would you put?".

**Marking, from 0 to 5.** Compares the two costs (1). Separates the small loss from the one that cannot be undone (2). Sets the signal that would bring the control back (1). Recognises the reason of whoever created it (1).
:::

**One step up.** A principal puts a cost and an exit date on every control she proposes, starting with her own. A director knows that controls are born of shocks and that nobody gets credit for removing them. She takes the removal on in her own name, so that Bento does not answer alone if the shock comes back.

## Who loses with the routine
**Those who work outside standard hours.** "Stop at 8 pm" assumes that nobody studies, looks after children in the afternoon or lives in another time zone. The person who works best at night finds the environment switched off and has to ask. Let each owner choose the window, and stop for lack of use, and not by the clock.

**Those who inherited.** The alert goes to the last person who touched it. They did not create it, do not know what it is and now answer for it. An owner is someone who agreed to be the owner.

**Those who get the hard decision at 6 pm on Friday.** Automating the alert is cheap, and the anxiety goes with it. Cost alerts should wake nobody: almost none of them gets worse overnight. Keep the on-call rota for the acceleration accident.

**Those who appear on every list.** Data and test teams produce more alerts because they create and destroy more. A count per team, without dividing by what each creates, paints as careless those who experiment most.

**Those who are observed.** A record of who switched what on, and when, is also a record of working hours. It was born to find resources and can become control of people. Write down the purpose, keep it for a short time and read [aula:dadospessoastime] before crossing it with any appraisal.

## What the evidence supports
| Claim | What exists | Confidence |
|---|---|---|
| the bottom of the cost curve is flat | proof, within the assumptions | high in the model |
| automating limits reduces slack | observation at scale, in one company | medium, told by those who did it |
| an alert to many people gets fewer answers | one experiment with 400 people and a meta-analysis of the general effect | medium |
| too many alerts lead to ignored alerts | studies in cloud and hospitals, descriptive | medium |
| unpredictable checks yield more effort | cycle measured; gain simulated | medium, in another sector |
| checking changes what has a consequence | experiment with a random draw, in Brazil | high there, by analogy here |
| a weekly FinOps routine reduces cost | we found no study with a comparison in this search | none |

The last row should go on the wall. The routine this lesson recommends rests on sums and on analogy. Measure your own.

# agora
## One sheet per routine, filled in
Copy the sheet and fill one in for each control that already exists. The example is Wheatfield's.

| Field | Filled in | Where the field comes from |
|---|---|---|
| decision it serves | stop a forgotten test resource | with no decision, drop the routine |
| signal | no use for seven days running | a signal that lasts lowers false alarms |
| rhythm | every day, at 9 am | the data changes once a day |
| limit | any spending above 5 a day | below that, the check costs more |
| owner | whoever is on the tag; Aline as stand-in | one name gets more answers than twelve |
| action | stop on Friday at 6 pm, if there is no answer | stopping is reversible, deleting is not |
| way out | reply *keep*, with a reason; valid for 90 days | an exception with no date is a stock |
| sign of life | "I checked 400 resources" every day | silence must not look like success |
| measure of the routine | alerts that became action, days until action | below 3 in 10, review |
| end | two months without a single oversight | a routine retires too |

If a field stays empty, you have found the repair. The one most often missing is the last.

## A four-week plan
**Week 1: observe.** List what was forgotten in the last month, for how many days and at what cost. Note which day of the week it was born. No action.

**Week 2: simulate.** The program runs and writes "I would have stopped these". Read the list with the owners. Each mistake becomes an adjustment to the signal or to the environment.

**Week 3: warn.** The alert goes to an owner and a stand-in, with an action ready and a deadline. Measure the days until the answer.

**Week 4: act on what is cheap.** Only in test, only stopping, with a one-click return. Production goes on receiving alerts.

After that, put the first twenty-minute Tuesday in the diary. The agenda comes from the table in "The Tuesday meeting seen from inside".

**When not to build a routine.** If the whole bill costs less than the time to build one, a look once a month with a calendar reminder is enough. If the oversights all come from the same template with no tag, repair the template. If nobody has the authority to stop anything, settle the authority first.

## Four messages, and what changes between them
| Message | What happens |
|---|---|
| "The cloud bill is high. Please pay attention, team." | nothing, and the next one will be read with less care |
| "There are 11 idle resources. List on the dashboard." | someone opens it, perhaps |
| "Bento, `easter-test` has been idle for 7 days, 30 a day. Is it yours?" | Bento replies, and the resource stays on |
| "Bento, `easter-test` has been idle for 7 days, 30 a day. I stop it on Friday, 6 pm. Reply *keep* for another 90 days." | the resource stops, or gains a reason with a date |

The fourth has seven pieces of information in three sentences: who, which, for how long, how much it costs, what will happen, when and how to prevent it.

## Exercises, from the basics to the qualifying exam
::: exercicio 1. Which part is missing?
Name the part missing from each control. (a) A dashboard of cost per team, updated every day, that everyone can open. (b) An alert at 100% of the budget, sent to the list `everyone@`. (c) A rule that deletes test environments more than 30 days old.
:::
::: solucao
(a) Limit, owner and action. There is a signal and there is a data rhythm, and nobody has anything to do with them.
(b) Owner and action. And the limit comes late: with the delay in the data, at 100% the money has already gone.
(c) Way out and owner. There is no warning beforehand and no way to keep it. Replacing "deletes" with "stops, and deletes two weeks later" lowers the price of a mistake.
:::

::: exercicio 2. Which rhythm?
Another chain has three oversights a month, each at 20 a day. A review costs 90. (a) What is the best interval? (b) How much is lost by choosing weekly or fortnightly? (c) The reviewer sees half of what there is. What changes?
:::
::: solucao
(a) The leak is $3/30 \times 20 = 2$ per day, each day. With $q=1$, $T^* = \sqrt{90/(2 \times 0.5)} = 9.5$ days, at a cost of 569 a month.
(b) Weekly: $30 \times (90/7 + 7) = 596$. Every 15 days: $30 \times (90/15 + 15) = 630$. That is 5% and 11% more. Both are defensible, and the diary decides.
(c) $T^* = \sqrt{90/(2 \times 1.5)} = 5.5$ days. Before doubling the reviews, ask why she does not see. If it is for want of a list, the list is cheaper.
:::

::: exercicio 3. Is it worth changing the detector?
There are 1,000 resources, 5 forgotten. Detector A finds 90% of them and flags 2% of the good ones. Detector B requires three days of signal in a row: it finds 80% and flags 0.1%. Which do you choose, and what do you need to know to decide?
:::
::: solucao
A: 4.5 true and 19.9 false, 18% right. B: 4 true and 1 false, 80%.
B loses half an oversight per round and waits three more days. At 30 a day, the three days cost 90 per resource, or 360 in the batch of four. A spends the attention of whoever investigates 20 mistakes. If each mistake costs more than about 20 in time, B wins in the first round. And, with A, people learn to ignore, which is not in the sum.
What is left to know: how much it costs to investigate an alert, and whether the five forgotten ones are always the same.
:::

::: exercicio 4. The waiting rule under attack
Restarting costs $B$, staying idle costs $h$ per hour. A colleague proposes waiting twice as long, $2B/h$, "to be safe". What does that rule guarantee? In which pattern of use is it better than the $B/h$ rule?
:::
::: solucao
In the worst case the pause ends right after $2B/h$. The rule pays $2B + B = 3B$, and the ideal is $B$. The guarantee worsens from 2 to 3.
It wins when many pauses last between $B/h$ and $2B/h$. In those, the short rule pays $2B$, and the long one pays between $B$ and $2B$. If measurements show that pattern, use it. The worst-case guarantee is for those who have not measured yet.
:::

::: exercicio 5. Qualifying exam: the Lume cinema chain
A fictional case, with data that conflict. Lume spends 900 thousand a month on cloud. A daily program points out idle resources: 130 alerts a week, sent to a channel with 60 people. On average, 12 a week lead someone to stop something, six days after the alert, and each resource costs 45 a day. The finance director wants hourly checks and automatic stopping of everything with usage below 5%. Operations remembers that, in March, a similar rule stopped the month-end close in two machine rooms, and asks for the end of automation. There are 48 open exceptions, 31 with no date. The year's budget has a surplus of 1.1 million, and in November the data team asks to use it before it disappears. The supplier says that the cost data is updated once a day. Write, on one page, the routine you would propose.
:::
::: solucao
**What the numbers say.** Only 9% of the alerts become action. The waiting costs $12 \times 6 \times 45 = 3{,}240$ a week. Checking every hour would save, at most, half a day per resource, $12 \times 0.5 \times 45 = 270$, and not even that, because the data changes once a day. Taking the response from six days to one is worth 2,700 a week. The director wants to change the wrong clock.

**Both extremes fail.** Stopping everything below 5% acts with 9% accuracy, and the March case shows the price. Ending automation gives the task back to people who have no time.

**Defensible answer A: repair the alert first.** One owner and one stand-in per alert, with an action ready. A seven-day signal, including the month-end close. Automatic stopping only in test, only stopping, after two weeks of simulation. The 31 exceptions with no date get 90 days and expire in batches of eight a week, to fit in the meeting.

**Defensible answer B: repair the origin.** If most of the 118 alerts with no action come from resources with no owner, the personal alert has nobody to go to. Then the first month goes into giving them owners, and the creation rule begins to require one. It wins if the list of alerts, opened and counted, shows an empty tag in most of them.

**The surplus.** Refuse the hurried purchase and ask the director for two guarantees: part of the surplus carries over to the next year, and the budget of whoever saved does not shrink because of it. Without the second, the first does not change behaviour.

| Criterion | Marks |
|---|---|
| shows with a sum that waiting weighs more than frequency | 2 |
| uses the daily data to refuse hourly checks | 1 |
| treats the 9% as a rate of accuracy, and draws the consequence for automation | 2 |
| separates environment and reversibility before automating | 2 |
| gives the exceptions dates at a pace the team can bear | 1 |
| answers the surplus with an incentive, and not a sermon | 1 |
| says which data would lead from A to B | 1 |

Marks are lost by whoever picks a side between finance and operations without using the numbers. A third answer can earn full marks, if it brings the sum.
:::

## A research project that fits in a semester
**Question.** Does an alert with a name, a deadline and a default action shorten the time until something is stopped, compared with an alert to the group?

**Method.** For each idle test resource, draw one of three formats: group; owner, with no action; owner, with a stop on Friday. Measure the days until the decision. Compare with survival analysis, because some cases do not finish within the period.

**The sum beforehand.** Suppose 40% answer within three days in the group format and you want to be able to see a rise to 60%. With an 80% chance of detecting it and a 5% error, that takes about 97 alerts per format. A company with 25 alerts a week gathers that in three months.

**Secondary data, and the most important.** How many stops were mistakes, and how much each return cost.

**Threats to validity.** The same person receives different formats and learns. Draw by person, and not by alert, if there are enough people. The holiday season changes usage. The alert program may change halfway through.

**Ethics.** Whoever receives the alerts knows about the study, and no individual response time leaves the research group.

# lembrar
## The debate: a machine that acts or a machine that warns?
::: debate In favour of acting
Google's case shows what happens when it depends on people: 334 adjustments a month across 10,000 services. The intention was there, and the time was not. With simulation, exceptions and a way back, the machine makes fewer mistakes than absence does.
:::

::: debate In favour of warning
The case of the deleted environment shows what happens when nobody knows the rule exists. A warning costs attention and preserves understanding. A team that never decides forgets how to decide.
:::

This lesson's position: the question is badly divided. The machine acts where you can write down the worst case and it is small. It warns where the worst case is large. And, everywhere, it reports that it ran. The team's work is to enlarge the first area, making more actions reversible, instead of demanding certainty from the detector.

## What is not yet known
::: aberto Which cost checks can be unpredictable?
**Why it is open.** The nursing home study is, according to its authors, the first to measure the predictability of inspections [@gandhi2026, p. 4]. In technology cost, we found nothing similar in this search.
**How to investigate.** Draw weeks at random for checking tags in some teams and keep a fixed date in others. Measure the quality of the tags every day, by program.
**Threat.** Teams talk. The novelty of the draw may change behaviour for a few weeks, and no more.
**What would change the conclusion.** If quality does not swing even with a fixed date, there is no relaxing to correct, and the draw is complication with no gain.
:::

::: aberto How can you measure the quality of an alert without asking whoever receives it?
**Why it is open.** The Huawei study proposes as future work to evaluate alerts automatically, on three qualities: how much they indicate, how precise they are and whether they can be acted on [@yang2022, p. 1, 7].
**How to investigate.** Link each cost alert to what happened to the resource in the following 14 days, without depending on someone marking it "resolved".
**Threat.** A resource may be stopped for another reason. Compare with similar resources that produced no alert.
:::

::: aberto How much of the saving comes from the routine and how much from novelty?
**Why it is open.** The data we have on persistence come from energy and from factories, dealt with in [aula:finops] and [aula:crawl]. Google's case follows a few months before and after the change.
**How to investigate.** Withdraw the routine from some teams for a quarter, with their agreement, and see how long the oversights take to return.
**Threat.** Automation leaves traces, such as corrected templates, that go on working after the routine has gone. That is a result, and not an error.
:::

## Questions for Monday
1. Of all last month's cost alerts, how many turned into action?
2. How many days pass between the alert and the decision?
3. Who would notice, and when, if the checking program stopped today?
4. How many exceptions are open with no date?
5. What was the last rule we retired?

If you can ask only one, ask the second. It is the one most often worth money.

## Four ideas to take away
**The delay has three parts.** The data, the check and the response. Measure all three before changing the middle one.

**The bottom is flat.** Get the order of magnitude of the rhythm right and use the rest of the discussion to choose who will be in the room.

**Reversible before precise.** Making mistakes cheap frees more automation than making the detector better.

**Routines age too.** Rules, alerts, exceptions and meetings need a date on which someone asks whether they still serve.
