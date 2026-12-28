# ideia
## An RTO is a promise, and five clocks compete for the name
The first pass separated the target from the measurement. One question is left, and it decides audits: a measurement **of what, until when**? The same test can produce three honest numbers, and each department tends to bring the one that suits it.

The guide from NIST, the United States standards institute, separates two durations that everyday talk mixes up [@nist34, p. 17]. The **maximum tolerable downtime**, or MTD, belongs to the business process: how long salary payments can stop before the harm is unacceptable. The **RTO** belongs to the technical resource: how long the database can be out without breaking the MTD. The RTO has to be shorter, because after the machine returns there is still work to do. Transactions that piled up must be processed, and balances must be checked.

The British regulator created a third term, the **impact tolerance**: the maximum tolerable level of disruption to an important service, measured in time and, where it fits, in volume or value too. RTO and RPO become internal requirements, chosen so that the service stays within the tolerance [@ss121, § 3.1, 3.6 and 3.14].

::: definicao The five clocks, in this lesson
**Tolerance**: the point at which harm to people or to the system stops being acceptable. **MTD**: that point translated into one of the bank's own processes. **RTO**: the target for each technical part. **Measured time**: what the stopwatch showed, in one scenario on one date. **RPO**: how much recent data you accept losing, counted in time; it runs backwards from the failure. The first four run forwards.
:::

Their order is an inequality you can check in a meeting:

$$ \text{measured time} \le \text{RTO} < \text{RTO} + \text{work after the return} \le \text{MTD} \le \text{tolerance} $$

The first inequality is a fact to be proved. The others are choices to be justified. Banco Alameda's report, in the first pass, proved a choice and kept quiet about the fact. Where each choice comes from is the subject of [aula:bia]. This lesson looks after the leftmost "less than or equal to".

## The 340-minute test can also be 300, 210 or 150
The balance test had four stages: notice, 40 minutes; decide, 90; restore, 150; check, 60. When does the clock start?

| Rule for start and finish | Result of the same test | Who tends to prefer it |
|---|---|---|
| From the failure to the checked service | 340 minutes | people who lost the service |
| From the alert to the checked service | 300 minutes | those who operate it |
| From the decision to invoke to the checked service | 210 minutes | those who write the recovery contract |
| The restoration alone | 150 minutes | those who sell the tool |

The third row is no supplier's invention. In a University of Cape Town dissertation about a South African financial group, the glossary defines recovery time as the period **from the disaster declaration** to the return of the critical functions [@beulen2010, p. 10]. Someone who takes three hours to declare can meet a target of two.

```svg alt="A 340-minute bar split into notice 40, decide 90, restore 150 and check 60. Below, four spans: from failure 340, from alert 300, from decision 210, restoring only 150" legenda="The bar is a single test. Each line below is a different rule for start and finish. None of them meets the target of 120, and the distance to it changes with the rule."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14.0" y="40" width="41.8" height="36" fill="#2f5f9e"/><text x="34.88235294117647" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">40</text><rect x="57.8" y="40" width="96.5" height="36" fill="#54407a"/><text x="106.0" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">90</text><rect x="156.2" y="40" width="162.1" height="36" fill="#1f7a57"/><text x="237.29411764705884" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">150</text><rect x="320.4" y="40" width="63.6" height="36" fill="#7a5a12"/><text x="352.1764705882353" y="64" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">60</text><text x="42" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">notice</text><text x="107.00000000000001" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">decide</text><text x="238.29411764705884" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">restore</text><text x="353.1764705882353" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">check</text><path d="M14.0 112H386.0M14.0 106V118M386.0 106V118" stroke="#fb8b8b" stroke-width="3" fill="none"/><text x="200.00000000000003" y="134" font-size="16" text-anchor="middle" fill="#fb8b8b">from failure: 340</text><path d="M57.8 154H386.0M57.8 148V160M386.0 148V160" stroke="#facc15" stroke-width="3" fill="none"/><text x="221.8823529411765" y="176" font-size="16" text-anchor="middle" fill="#facc15">from alert: 300</text><path d="M156.2 196H386.0M156.2 190V202M386.0 190V202" stroke="#6aaeff" stroke-width="3" fill="none"/><text x="271.11764705882354" y="218" font-size="16" text-anchor="middle" fill="#6aaeff">from decision: 210</text><path d="M156.2 238H320.4M156.2 232V244M320.4 232V244" stroke="#34d399" stroke-width="3" fill="none"/><text x="238.29411764705884" y="260" font-size="16" text-anchor="middle" fill="#34d399">restoring only: 150</text></svg>
```

So the test sheet needs a line that almost never appears: the clock starts when **the person loses the service** and stops when **they get it back, checked**. If the supplier's contract uses another starting point, write both numbers and the difference. Here, 130 minutes of noticing and deciding belong to the bank, and no supplier will give them back.

## Risk asks "how much could it cost?"; resilience asks "and when it happens?"
The word "resilience" often takes the place of "operational risk" as if it were a new name for it. They are two traditions with different questions, and a bank needs both.

The **operational risk** tradition defines a family of losses. In Brazil, it is the possibility of loss from external events or from failure, weakness or inadequacy in internal processes, people or systems. The rule lists eight types of event, and two of them belong to this lesson: interruption of activities and technology failure [@cmn4557, art. 32]. The question comes from insurance and capital: how often, how large, how much to set aside.

The **operational resilience** tradition starts later. The British regulator tells firms to set the tolerance on the assumption that the disruption **will** occur, without considering its cause or probability [@ss121, § 3.5]. The Basel Committee published its own principles in March 2021, to strengthen banks' ability to withstand pandemics, attacks, technology failures and disasters, and presented them alongside its revised principles on operational risk [@bcbs2021].

| | Operational risk | Operational resilience |
|---|---|---|
| Question | how much can we lose in a year? | does the service return before the harm? |
| Unit | money | time, people, volume |
| Role of probability | central | set aside on purpose |
| Typical answer | capital, insurance, controls | redundancy, tests, a plan |
| Blind spot | harm that never becomes an expense | unlimited spending on the unlikely |

The word also has a dispute of its own. David Woods sorted the uses of "resilience" in engineering into four ideas: returning to what was there before the trauma; being robust; stretching without breaking when surprise goes past the expected limit; and keeping, over time, the ability to adapt [@woods2015]. The RTO measures the first. A bank can return quickly from everything it rehearsed and be brittle before what it never imagined. When someone says "we are resilient", ask in which of the four senses.

The two traditions correct each other. People who think only about risk discard the rare scenario because "the probability is low", and have no plan on the day it arrives. People who think only about resilience have no criterion for when to stop spending. This lesson's position: use the tolerance to decide **what must return and when**, and use expected loss to choose **between two ways of getting there**.

## Brazil has a written time for the system, and not for the bank
Resolution 4,557 requires banks' plans to contain **estimated** times for restarting and recovering, and does not say which [@cmn4557, art. 20]. For financial market infrastructures, the systems in which banks settle with one another, the rule has numbers. BCB Resolution 304 sets a minimum availability of 99.8%, a recovery point of zero and a recovery time of at most 30 minutes for real-time gross settlement systems, or two hours for the others [@bcb304, art. 94 to 96].

The international standard behind the rule asks for operations to resume within two hours, and adds a demand many people forget: completing settlement **by the end of the day**, even in extreme circumstances [@pfmi2012, principle 17]. Those are two clocks. One counts duration. The other is a time on the wall. A two-hour outage at ten in the morning and another at five in the afternoon last equally long and have different consequences.

Work out the two Brazilian numbers. An availability of 99.8% allows 17.5 hours of downtime a year. With outages of at most 30 minutes, 35 of them would fit. The two targets protect against different things: the RTO against disaster, availability against repetition. How availability is measured is the subject of [aula:metricapix].

The cyber security rule comes closer to the ordinary bank. It requires a **stipulated time** for restarting or normalising activities and any relevant cloud services that were interrupted, and allows the central bank to set maximum times [@cmn4893, art. 20 and 24]. In the rules we read, we did not find a maximum set for banks in general.

That absence of a number is a freedom with a price. The time is the bank's own choice, and the bank will have to explain it. "We chose two hours because that is what people use" explains little. "We chose two hours because, in the third, someone buying medicine by card has no balance and the call queue no longer clears on the same day" explains a great deal.

::: limite What was read, and when
The Brazilian rules were read on the central bank's website on 28 December 2026. BCB Resolution 304 already carried the changes made by BCB Resolution 613, of 3 December 2026. Resolution 4,557 was amended in November 2026 in other articles, which deal with indebtedness, and not in article 20. Nothing here is legal advice. Those who decide for a bank should open the text of the day and hear the responsible department.
:::

# imagine
## What the school drill gets right and what it hides
**Where it works.** The paper did not know about the locked door. The first job of a drill is to find doors, and only the second is to measure minutes. A drill that takes nine minutes and reveals the missing key is worth more than a three-minute one in which nobody looked at the back door.

**Where it misleads.** At school, getting out is the end. In a bank, getting out is half the journey. You have to **return** to the original building with the new data, and the return usually gets less rehearsal than the departure.

**What it hides.** The drill has a set date, teachers who were told and no smoke. If the second-floor class knows it is at ten, the nine minutes are a floor. And does the pupil who uses a wheelchair appear in the class's time, or are they taken out beforehand "so as not to get in the way"? An average time that does not count those left out describes a different school.

# preveja
## Five intuitions that fail when the subject is coming back
The first-pass prediction asked for a division. The ones below ask you to distrust your own guess. Try answering before you read.

**"The team knows the system, so its estimate is good."** Roger Buehler, Dale Griffin and Michael Ross studied how people predict completion times across varied tasks. People underestimated their own times and not those of others. They concentrated on the script of how the task would go, and treated past delays as special cases. The optimism disappeared when they were led to connect past experience to the prediction [@buehler1994]. These studies used everyday tasks, and not databases. The remedy, though, fits into one question: "how long did it take last time?".

**"We have had three scares and came out well. We are ready."** Robin Dillon and Catherine Tinsley showed participants, among them people from NASA, the story of a manager whose decisions ended in success, in a near-miss or in failure. The near-miss was rated much like the success. In further experiments, knowing about a near-miss led people to choose the riskier option [@dillon2008]. A scare without harm can be read as proof of strength or as a warning. The comfortable reading comes first.

**"The decision was right, since it worked out."** Judging a decision by its result is an old bias in the literature, and it survived a serious repeat. Sriraj Aiyer and colleagues redid the classic experiment with 692 people, with the method registered before collection. The same medical decision was rated much lower when it ended badly. The effect appeared even in people who said the result should not count [@aiyer2023, p. 1]. After an incident that ended well, the honest question is what would have happened with half an hour more.

**"Five years without stopping. The system is reliable."** The Bank of England's settlement system had 100% availability in the five years before October 2014 [@deloitte2015, p. 9]. In October 2014, it stopped for about nine hours. The next section follows that day.

**"We have a second environment. If the first one falls, we use the other."** The Bank of England had one too. It spent the whole day not using it.

## The question the five have in common
In every one, the person answers about the **past** when the question is about the **next time**, or answers about the **existence** of a resource when the question is whether it works. The antidote is to change the verb. Instead of "we have", write "we used it on this day, in this scenario, and it took this long".

# rodar
## Six in the morning, 20 October 2014: nine hours to come back
Banco Alameda's case is invented. This one happened, and it is documented in an independent report that the Bank of England itself commissioned from Deloitte [@deloitte2015]. The system is called RTGS, and it settles high-value sterling payments, from transactions between banks to the purchase of a house. That day, £289.3 billion would pass through it.

**06:00.** The system opens. Two minutes later, an alarm reports that settlement has stopped. Over the weekend, the team had removed one member and added another. The change looked routine, and was not: the last removal had been in 2008 [@deloitte2015, p. 8, 12 and 23].

**07:23.** A warning goes by email to three senior people. All three are abroad, in other time zones. Nobody reads it at once [@deloitte2015, p. 13].

**07:32.** The cause is identified. In ninety minutes, the hardest technical part seems to be solved.

**08:31.** The first member of the leadership hears about it and asks about the backup system. The answer is that it takes two to two and a half hours to take over, and that the main one should be back before that, at around 11:30 [@deloitte2015, p. 42].

**10:30.** The repair plan is ready. The forecast is to return at 12:30.

**12:43.** The reconciliation of the accounts ends. The estimate was 60 to 90 minutes, and it took 165. There were no ready-made queries, and they had to be written, reviewed and tested that day [@deloitte2015, p. 38].

**14:20.** A meeting of the leadership discusses invoking the backup. The repair is almost ready. They decide to wait until 15:15.

**15:15.** The system returns. By 18:00, 99% of the payments have settled. By 20:00, all of them [@deloitte2015, p. 6 and 12].

```svg alt="Timeline of 20 October 2014, from 6 to 20 hours: red until 15:15, green for the backlog until 20:00, with five marked points" legenda="Read the top band as the service: red is down, green is clearing the backlog. The coloured points on the hour line are the moments listed below. The house deadline passed before the return."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="24.0" y="24" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">down, 06:00 to 15:15</text><rect x="24.0" y="34" width="233.1" height="30" fill="#7f2f38"/><rect x="257.1" y="34" width="119.7" height="30" fill="#1f7a57"/><text x="316.95000000000005" y="55" font-size="16" text-anchor="middle" fill="#e6edf3">backlog</text><path d="M24.0 78H376.8" stroke="#64748b" stroke-width="2"/><path d="M24.0 74V82" stroke="#64748b" stroke-width="2"/><text x="24.0" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><path d="M74.4 74V82" stroke="#64748b" stroke-width="2"/><text x="74.4" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><path d="M124.8 74V82" stroke="#64748b" stroke-width="2"/><text x="124.8" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><path d="M175.2 74V82" stroke="#64748b" stroke-width="2"/><text x="175.2" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><path d="M225.6 74V82" stroke="#64748b" stroke-width="2"/><text x="225.6" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><path d="M276.0 74V82" stroke="#64748b" stroke-width="2"/><text x="276.0" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">16</text><path d="M326.4 74V82" stroke="#64748b" stroke-width="2"/><text x="326.4" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><path d="M376.8 74V82" stroke="#64748b" stroke-width="2"/><text x="376.8" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><circle cx="62.6" cy="78" r="6" fill="#6aaeff"/><circle cx="32" cy="125" r="6" fill="#6aaeff"/><text x="48" y="130" font-size="16" text-anchor="start" fill="#e6edf3">07:32 cause found</text><circle cx="137.4" cy="78" r="6" fill="#facc15"/><circle cx="32" cy="153" r="6" fill="#facc15"/><text x="48" y="158" font-size="16" text-anchor="start" fill="#e6edf3">10:30 plan: back at 12:30</text><circle cx="200.4" cy="78" r="6" fill="#fb8b8b"/><circle cx="32" cy="181" r="6" fill="#fb8b8b"/><text x="48" y="186" font-size="16" text-anchor="start" fill="#e6edf3">13:00 house deadline</text><circle cx="233.9" cy="78" r="6" fill="#c084fc"/><circle cx="32" cy="209" r="6" fill="#c084fc"/><text x="48" y="214" font-size="16" text-anchor="start" fill="#e6edf3">14:20 backup? they wait</text><circle cx="257.1" cy="78" r="6" fill="#34d399"/><circle cx="32" cy="237" r="6" fill="#34d399"/><text x="48" y="242" font-size="16" text-anchor="start" fill="#e6edf3">15:15 back</text></svg>
```

The report concluded that every payment submitted was settled within the day and that larger risks to stability were avoided [@deloitte2015, p. 8]. It also concluded that the inconvenience to people was considerable. In England, buying a house is completed with a payment through this system, normally by 13:00 [@deloitte2015, p. 42]. Based on a survey with 157 responses from law firms, with no claim to represent the country, the report estimates that some 700 sales may have been left until the next day or later [@deloitte2015, p. 6-7]. Those are families with their belongings in the removal van.

::: exemplo The 13:00 clock that nobody had hung on the wall
Had the backup been invoked at 08:31, it would have taken over at around 11:00. The last minute to invoke it and be back before 13:00 was 10:30, the time at which the repair plan was ready and promised 12:30. By the end-of-day clock, there was time to spare. By the house-buyers' clock, the choice ended there. The most senior person had asked for a list of the day's pinch points, and the one about houses did not reach the top [@deloitte2015, p. 14]. The arithmetic about the time is the lesson's. It assumes the backup would have worked with the data as they stood at that moment, which nobody knew.
:::

## The longer an outage lasts, the longer it has left
At 08:31, the return was expected at 11:30. At 10:30, at 12:30. Then at 14:15 [@deloitte2015, p. 38 and 42]. It came at 15:15. It is tempting to blame optimism, and optimism played its part. There is also a statistical reason, which holds for teams with no optimism at all.

Think of two kinds of waiting. At a bus stop with a fixed timetable, each minute you wait brings the bus closer. In an incident, each minute without a solution is also **news**: the quick repairs would have worked by now. The case that remains is one of the hard ones.

::: teorema In a heavy-tailed distribution, the remaining wait grows
Let $T$ be the duration of an outage, with $\Pr[T > t] = (t_0/t)^{a}$ for $t \ge t_0$ and $a > 1$ (a Pareto distribution). For someone who has already waited until $t \ge t_0$, the average time still to go is $t/(a-1)$. It grows in proportion to the time already gone.
:::

::: demonstracao
Given $T > t$, the chance of passing $s > t$ is $(t_0/s)^a / (t_0/t)^a = (t/s)^a$. The average remaining time is the sum of those chances beyond $t$:

$$ \int_t^{\infty} \left(\frac{t}{s}\right)^{a} ds = t^{a} \cdot \frac{t^{1-a}}{a-1} = \frac{t}{a-1} $$

The integral exists because $a > 1$. With $a = 2$, someone who has waited an hour waits, on average, one more. Someone who has waited four waits another four.
:::

Do real outages have that shape? Štěpán Davidovič, of Google, collected public incidents from three internet companies. In all of them, most are resolved quickly, some drag on and a handful are disastrous. The durations come close to a lognormal, with his caveat that he did not test the fit [@davidovic2021, p. 6]. A lognormal has a lighter tail than a Pareto, and even so the remaining wait grows after a certain point. The program below uses a lognormal with the mean of 146 minutes and the standard deviation of 316 minutes that he publishes for Company A [@davidovic2021, p. 9]. The choice of curve is ours.

```python rodar
import random


def draw(n):
    random.seed(7)
    return [random.lognormvariate(4.115, 1.318) for _ in range(n)]


def still_to_go(durations, elapsed):
    rest = [d - elapsed for d in durations if d > elapsed]
    return sum(rest) / len(rest)


outages = draw(60000)
for minute in (0, 60, 120, 240):
    print(minute, round(still_to_go(outages, minute), -1))
```

At minute zero, 150 minutes remain on average. After two hours without a solution, 260 remain. After four, 350.

```svg alt="Four growing bars: at the start 150 minutes remain, after 1 hour 200, after 2 hours 260, after 4 hours 350" legenda="Each bar is the average time still to go for someone who has already waited that long, in the lesson's model. If the repair were always nearing its end, the bars would fall."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">minutes still to go, on average</text><rect x="24" y="146.0" width="66" height="66.0" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="57" y="138.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">150</text><text x="57" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">start</text><rect x="116" y="124.0" width="66" height="88.0" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="149" y="116.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">200</text><text x="149" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">1 h</text><rect x="208" y="97.6" width="66" height="114.4" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="241" y="89.6" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">260</text><text x="241" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">2 h</text><rect x="300" y="58.0" width="66" height="154.0" fill="#54407a" stroke="#c084fc" stroke-width="2"/><text x="333" y="50.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">350</text><text x="333" y="234" font-size="16" text-anchor="middle" fill="#a9b7c6">4 h</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">downtime already gone</text></svg>
```

Brazil has data of its own, small and real. The central bank publishes every period of unavailability of the SPI, the system that settles Pix, with start and finish to the second. There are 40 events between February 2021 and August 2026, read on 28 December 2026 [@dadosspi]. The sums below are the lesson's.

| Outage that has already passed | How many of the 40 events | Average time still to go |
|---|---|---|
| 0 minutes | 40 | 11 minutes |
| 5 minutes | 14 | 21 minutes |
| 10 minutes | 9 | 27 minutes |
| 20 minutes | 6 | 28 minutes |

Half the events ended in under four minutes. Four went past half an hour and add up to more than half of all the downtime: 31, 48, 73 and 85 minutes. With nine or six cases in the last rows, the average is fragile. The direction, though, is that of the theorem: passing the ten-minute mark was bad news, and not a sign that little was left.

This changes a rule of conduct. "We have been at this for two hours, it can't be long now" is the natural sentence, and in this model it is false. The practical version belongs in the plan: **the trigger for switching environments is a time set in advance**, and not the feeling that the repair is nearly done. In the English case, the report records that there was no clear criterion for invoking the backup, and that the leadership felt limited in challenging the technical team's plan [@deloitte2015, p. 57].

::: limite Where the argument does not hold
When the stage that remains is known and timed, such as copying a volume of data at constant speed, the wait falls minute by minute. The argument holds for the part that is **diagnosis**. So it helps to give two separate forecasts: one for what you already know how to do, and another for what you have not yet understood.
:::

## The sum of typical times is optimistic
The first-pass challenge adds up four stages and reaches 200 minutes. Suppose each number is the typical time, the one half the tests do not exceed. Is the total of 200 also typical? The program draws tests in which each stage varies around its central value. The variation is the lesson's assumption: about two times in three, a stage falls between 0.6 and 1.6 times its typical value.

```python rodar
import random


def test(stages):
    return sum(m * random.lognormvariate(0, 0.5) for m in stages)


def repeat(stages, n):
    random.seed(3)
    return sorted(test(stages) for _ in range(n))


totals = repeat([40, 10, 90, 60], 40000)
within = sum(t <= 200 for t in totals) / len(totals)
print("in 200 minutes or less:", round(100 * within), "%")
print("half the days by:", round(totals[20000], -1))
print("19 days in 20 by:", round(totals[38000], -1))
```

The chance of fitting into 200 is 40%. The typical day takes 220. To promise something that would be kept 19 times in 20, you would have to write 360. The cause is asymmetry: a stage can run two hours late and cannot run two hours early. The delays do not cancel out.

The sentence Olívia takes to Hugo gains a second line: "The stages add up to 200. That is a good day, and not a commitment."

## After the return, there is still the queue
The English system returned at 15:15, and the queue cleared only at around 18:00. The service was up, and those who had sent a payment in the morning were still waiting. That stretch is what separates the RTO from the MTD, and it can be calculated.

::: teorema The queue an outage leaves behind
Requests arrive at a rate $\lambda$ and the system processes at most $\mu > \lambda$. After an outage of length $d$, if no request gives up, the queue takes $d\lambda/(\mu - \lambda)$ to clear.
:::

::: demonstracao
During the outage, $\lambda d$ requests pile up. After the return, the queue shrinks at $\mu - \lambda$ per unit of time, because new requests keep arriving. The time is the first divided by the second.
:::

If the system works at 50% of capacity, a two-hour outage leaves two hours of queue. At 80%, it leaves eight. At 90%, eighteen. The harm to the person is the sum of both stretches. A tight service can meet its RTO and break the tolerance on the same day.

Two consequences follow. The capacity of the backup environment decides the length of the queue, and a backup with half the strength may never clear it: if $\mu \le \lambda$, the queue grows. And the order of service matters. That afternoon, the Bank asked the institutions to put house payments first [@deloitte2015, p. 41]. It was a good decision, taken at 15:00. It could have been written down a year earlier.

## Four good tests prove less than they seem to
The balance service had three successful tests with one server down. How much does that guarantee? If each test has a chance $p$ of failing, and the tests are independent, the chance that $n$ pass is $(1-p)^n$.

::: teorema What you can claim after $n$ successes and no failures
With 95% confidence, the chance of failure is at most $1 - 0.05^{1/n}$.
:::

::: demonstracao
Suppose the real chance $p$ were greater than that value. Then $(1-p)^n < 0.05$. Seeing $n$ successes in a row would be an event of less than 5%. We reject those values of $p$ and keep the rest.
:::

| Tests in a row without failure | The chance of failure may still be as high as |
|---|---|
| 1 | 95% |
| 3 | 63% |
| 4 | 53% |
| 10 | 26% |
| 29 | 10% |
| 59 | 5% |

Read the second row. Three successes are compatible with a procedure that fails more than half the time. That does not mean it fails. It means the test, alone, does not rule it out.

No bank will run 59 tests of losing the building. The way out has two parts. The first is to **get more information from each test**: measure by stage, vary the scenario, change the people. A test that passes and shows the checking stage growing from 40 to 60 minutes teaches more than a "pass". The second is to use the emergency route in daily work, and let routine play the part of the test. The section "Line by line" shows who managed it.

# linhas
## Article 20 has four verbs, and each one calls for different evidence
The part of Resolution 4,557 that deals with continuity fits on one page [@cmn4557, art. 20]. Read it as someone who is going to be asked about it.

| What the rule orders | What is usually shown | What would prove it |
|---|---|---|
| **identify** the critical processes and assess the effects of interruption | a spreadsheet with scores from 1 to 5 | the sentence about harm per hour, signed by those who serve the public |
| have **strategies** to ensure continuity and limit losses | a diagram with two environments | the list of what the two environments share |
| have plans with **estimated** times for restarting and recovering, and communication actions | an RTO column | where each estimate came from, and when it was measured |
| carry out **tests and reviews** at suitable intervals | the minutes of a meeting | a stopwatch by stage, the scenario, the participants, the faults found and closed |

Two short paragraphs complete the article. The policy must consider services provided by third parties, where relevant. And the management reports must **include the results** of the tests and reviews. The second is what makes the sentence "all three services have a defined target" insufficient. The rule does not ask you to report that there was a test. It asks you to report what the test showed.

Article 33 adds two demands linked to this lesson: technology must be robust in normal circumstances **and in periods of stress**, and every relevant operational loss calls for a root cause analysis, done in good time [@cmn4557, art. 33]. The word "suitable", next to "intervals", has no number. This lesson's reading is that the right interval depends on how fast the system changes. A service altered every week and tested once a year spends most of the year without evidence.

## A ladder of evidence, from paper to an ordinary day
"We tested it" can mean five things. The NIST guide separates the tabletop exercise, which is a conversation and starts no equipment, from the functional exercise, in which people carry out their tasks in a simulated environment. For low-impact systems, it accepts the tabletop. For moderate-impact ones, it asks for the functional kind [@nist34, p. 29-30]. The ladder below extends that idea and is the lesson's.

```svg alt="A staircase of five steps from the bottom up: written plan, tabletop talk, restore the copy, switch and return, routine use" legenda="Climb from the bottom. Each step proves what the ones below cannot, and costs more. The first two are useful and measure no minutes at all."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="14" y="206" width="372" height="40" rx="4" fill="#3b4a5c"/><text x="26" y="232" font-size="16" text-anchor="start" fill="#e6edf3">1. written plan</text><rect x="58" y="162" width="328" height="40" rx="4" fill="#2f5f9e"/><text x="70" y="188" font-size="16" text-anchor="start" fill="#e6edf3">2. tabletop talk</text><rect x="102" y="118" width="284" height="40" rx="4" fill="#54407a"/><text x="114" y="144" font-size="16" text-anchor="start" fill="#e6edf3">3. restore the copy</text><rect x="146" y="74" width="240" height="40" rx="4" fill="#7a5a12"/><text x="158" y="100" font-size="16" text-anchor="start" fill="#e6edf3">4. switch and return</text><rect x="190" y="30" width="196" height="40" rx="4" fill="#1f7a57"/><text x="202" y="56" font-size="16" text-anchor="start" fill="#e6edf3">5. routine use</text><text x="14" y="26" font-size="15" text-anchor="start" fill="#facc15">only from step 3 up</text><text x="14" y="46" font-size="15" text-anchor="start" fill="#facc15">are minutes measured</text></svg>
```

| Step | What it proves | What it does not prove |
|---|---|---|
| 1. Written plan | somebody thought about it | everything else |
| 2. Tabletop exercise | who decides, who calls, what the plan lacks | no minutes at all |
| 3. Restoring in isolation | the copy opens, and how long it takes | that the service works with it |
| 4. Full switch, with the return | the stages, the load, the way out and the way back | that it works without warning |
| 5. Routine use | that it works this week | the scenario nobody imagined |

The British regulator pushes banks up that ladder. It says tests should evolve from judgement around a table to forms that produce empirical data, such as failover tests, simulations and lessons from real cases [@fca2024].

The fifth step exists. Kaushik Veeraraghavan and colleagues describe the system with which Facebook empties an entire data centre and sends its traffic to the others. The tests use real traffic, and the company repeats them as routine. All user traffic leaves any data centre in under 40 minutes, and the mechanism had already been used in more than a hundred incidents [@maelstrom2018, p. 373 and 375]. The reason they give matters to any bank: before the regular tests, mitigation was delayed because the tools had **atrophied**. The software, the configuration and the shared parts changed, and the plan did not [@maelstrom2018, p. 385].

::: limite What does not carry over
The writers are employees of the company, describing their own tool. And their service tolerates a photograph that takes a while to appear. A bank deals in balances, where a wrong answer is worse than none. What carries over is the principle: a procedure that runs only in a disaster ages without telling you.
:::

## Two environments count as one when they share the part that breaks
The architecture sheet shows two rectangles. The useful question is what lies **between** them. Haryadi Gunawi and colleagues gathered 597 outages in 32 internet services, from 2009 to 2015, using news and public reports. They wanted to know why services full of redundancy still stop. The answer is that redundancy works only if the whole chain works: detect the failure, switch without error, and have something sound on the other side. There were cases in which each of the three links broke [@gunawi2016, p. 5]. Sometimes the same defect took down the copies, because they all ran the same program [@gunawi2016, p. 6]. The source has a stated limit: 355 of the 597 causes are unknown, and only what made the news appears.

One sum shows the weight of what is shared. Suppose each environment is unavailable 5% of the times it is needed, and that a fraction $\beta$ of those failures has a common cause. The chance of both being missing together is roughly $\beta q + ((1-\beta)q)^2$, with $q = 0.05$.

| Share of failures with a common cause | Chance of both being missing |
|---|---|
| none | 0.25% |
| 5% | 0.48% |
| 10% | 0.70% |
| 30% | 1.6% |

With 10% of common causes, the chance of having neither almost triples compared with the promise. The formula assumes that each environment's own failures are independent, and that is the most optimistic assumption in the table.

The English case gives an uncomfortable example. The report points to three defects in the software. They came in with two changes of function, and **one of them was the change that linked the main system to the backup** [@deloitte2015, p. 8 and 10]. The protection increased the complexity of what it was meant to protect. That is not an argument against the second environment. It is an argument for testing the first one again after installing it.

To check independence, go through this list with those who run the systems. An answer of "the same one" does not condemn the design. It tells you which scenario the second environment does **not** cover.

1. **Power and network.** The same supplier, the same street, the same cable?
2. **Address and access.** Which password lets people into the second environment, and where is it kept? Does the password service fall too?
3. **Software.** The same version, updated on the same night? Then the new defect reaches both.
4. **Data.** Does the instant copy receive the instant mistake as well?
5. **Supplier.** Two contracts with the same company behind them?
6. **People.** Is the team that switches the same one that is repairing? Does only one person know how? That risk is in [aula:pessoachave].
7. **Decision.** Is the person who authorises it awake, in the same time zone, with the phone on?

Item 7 looks minor. In 2014, all three people who were sent the first warning were travelling.

## The way out was rehearsed; the way back decides whether anyone goes
Why did the Bank of England not invoke the backup? The report lists the barriers. There was a fear of being able to return to the main system only at the weekend. The backup had fewer functions and less protection of its own, and would stay that way for days. The team saw it as a last resort, designed for the total loss of the system, and not for doubt about the data. There was no written criterion for invoking it [@deloitte2015, p. 16 and 56-57].

The way back is where the document itself wavers. On one page, switching back in the middle of the week appears as documented and regularly tested [@deloitte2015, p. 24]. On another, as never tested, although in testing it takes about two hours [@deloitte2015, p. 56]. What both agree on is the fear of a manual mistake overnight. A careful public report cannot say with one voice whether the return had been proved. Whoever writes the next plan should start there.

The lesson takes the form of a rule: **a backup without a rehearsed return is a door nobody wants to walk through**. It will be open in the diagram and closed on the day. Those who ask for money for a second environment should ask, on the same sheet, for the rehearsal of the return, and measure it with the same clock.

The report concludes that repairing was the right decision that day, given the limitations, and that invoking the backup early could have reduced the harm to people [@deloitte2015, p. 17]. The two statements can live together. The decision was reasonable **with the options that existed**. The problem had been built earlier, when an option nobody would use was accepted.

## An instant copy protects you from the fire and copies the mistake
Banco Alameda's decision, in the first pass, was to keep the balance in a copy that is always up to date. The RPO goes to almost zero, and the rule for infrastructures demands exactly zero [@bcb304, art. 95]. It is worth knowing what that protects you from.

| What happened | Instant copy | Yesterday's copy, isolated |
|---|---|---|
| The building caught fire | loses almost nothing | loses up to a day |
| A program wrote wrong balances at 10:00 | both sides are wrong | goes back to yesterday's state |
| Someone broke in and encrypted the data | encrypts the copy too, if there is access | survives, if it is truly isolated |
| Nobody knows whether the data are right | does not help you find out | serves for comparison |

The fourth row is October 2014. The system had not lost data. People had lost **certainty** about the data, and the reconciliation took up most of the morning. The contingency manual covered the sudden loss of infrastructure and did not cover a loss of integrity. So nobody used it [@deloitte2015, p. 57].

The British regulator accepts that keeping a service running on doubtful data can sometimes do more harm than suspending it [@ss121, § 3.15]. That puts a limit on the RTO. A return in 20 minutes with a wrong balance did not meet the target: it swapped an absence for a falsehood. The "check" stage, which looks like waste in the 340 minutes, is what separates the two. The way to shorten it is to keep the queries ready and tested, which is what was missing in the English case.

## How much it is worth to shorten an outage depends on who has already shortened it
Hugo asked how much it costs to fix the balance service. The sister question is how much that is worth. A small model helps, as long as it is treated as a conversation and not as an answer. The numbers are invented.

The bank has two proposals. **A** is the one in the first-pass challenge: agree who decides and restore in parallel, from 340 to 200 minutes, for R\$ 0.3 million a year. **B** is the copy that is always up to date, from 340 to 120, for R\$ 3 million a year. How much harm does each hour do? Here are two assumptions. In the first, R\$ 4 million an hour, always. In the second, R\$ 1 million an hour up to the second hour and R\$ 8 million an hour after that, because the tolerance has been broken.

The table shows the yearly chance of losing the building above which each expense pays for itself: the annual cost divided by the harm avoided in one event.

| Comparison | Constant harm | Harm that explodes after 2 hours |
|---|---|---|
| A against doing nothing | 3.2% | 1.6% |
| B against doing nothing | 20.5% | 10.2% |
| B against A already done | 50.6% | 25.3% |

The third row is the one missing from almost every presentation. Compared with nothing, B looks reasonable. Compared with A, which is cheap, it needs a disaster every two to four years to pay for itself. That does not condemn B. It shows that **money alone does not justify it**. What justifies it is the tolerance: if 200 minutes without a balance are unacceptable to people, the choice stops being between costs and becomes one between ways of meeting a limit.

The model has three declared weaknesses. The chance of losing the building is a guess. So is the harm per hour, and its shape halves the result. And the sum assumes that B works when called, which only a test can tell. Whoever presents a single cell of this table chose the conclusion beforehand. Take the whole table.

## The outage that becomes capital, and the one that never shows in the sum
Larger banks hold capital against operational losses by a formula. It combines the size of the business with the yearly average of losses over the last ten years, multiplied by six. Only events of R\$ 500,000 or more count, net of what was recovered, by the date the expense was booked [@bcb356, art. 3, 4, 10 and 11]. The program works out the effect of an outage that cost R\$ 100 million in a fictional bank, with a business indicator of R\$ 20 billion and steady losses of R\$ 475 million a year. The values are in millions of reais.

```python rodar
import math


def capital(bi, losses):
    bic = 0.12 * 5000 + 0.15 * (bi - 5000)
    lc = 6 * sum(losses) / 10
    ilm = math.log(math.e - 1 + (lc / bic) ** 0.8)
    return bic * ilm


calm = [475] * 10
with_outage = [475] * 9 + [575]
before = capital(20000, calm)
after = capital(20000, with_outage)
print(round(before), round(after), round(after - before, 1))
```

The capital required rises by R\$ 17.6 million, and the mark stays in the average for ten years. Capital is not money lost: it is shareholders' money that is tied up. If it costs 15% a year, that is R\$ 2.6 million a year. The link between capital and results is in [aula:bancocapital].

Look at what did **not** go in. People who gave up on a purchase. Income that never came, which is not an expense. The hours of those who stood in the queue. The person who changed bank in silence. And every outage that cost less than R\$ 500,000 in expenses, even if it left a million people without a balance. The formula measures well what it was built to measure, the bank's accounting loss. Using it to justify the second environment for the balance service would give a small number and a wrong conclusion.

The rule has a catch worth knowing. The central bank can raise the multiplier when the capital does not fit the risks, and names as a possible sign a requirement smaller than the worst annual loss of the decade [@bcb356, art. 14]. It is the supervisor remembering that the average hides the worst year, the same lesson as the four tests in the first pass.

# quebre
## A South African group's tests found the same faults two years running
An average that hides the worst case is a reading mistake. There is a mistake that is more common and more expensive: reading correctly and changing nothing.

Ilse van Beulen analysed seven recovery tests at a large South African financial group, carried out in 2009 and 2010, and heard from 38 of the 59 people involved [@beulen2010, p. 63 and 66]. The company had a committee, a policy, two yearly tests at the remote centre and two more at head office. On paper, a model. What she found:

- The great majority of the problems recorded **came back** from one year to the next, and 2010 was worse than 2009 in several areas [@beulen2010, p. 63].
- A week before the test there was a window for trying things calmly. Of the 62 application areas, **2** used it [@beulen2010, p. 66].
- One of the repeated faults was the password file, which was not restored at the remote centre. Nobody could log in [@beulen2010, p. 65].
- Readiness looked high because it was measured by the availability of the machines, and not by how critical the applications were [@beulen2010, p. 46].
- In 2011, the idea of really switching off one of the head office data centres was judged unworkable: the other could not carry the full switch [@beulen2010, p. 12-13].

The author works from the premise that a new problem is a sign of learning and a repeated one a sign that nothing was done [@beulen2010, p. 64]. It is a cheap indicator, and it suits Banco Alameda. Next to the time of each test, write **how many faults had already appeared in the previous one**.

The study covers a single company, was done by an insider, and began with a question born of discomfort with the tests themselves. You cannot say that others are like it. You can ask whether yours is.

## RBS, 2012: the way back was tested, with another version
In June 2012, the British group RBS updated the software that organises the overnight processing of accounts at two of its banks. On the night of Monday the 18th, anomalies appeared. On the Tuesday, the team did what every manual recommends: it **undid the change**. Undoing it is what caused the disaster. The installed version contained a patch that made it incompatible with the previous one, and nobody knew. Many jobs did not appear in the queues, and one day's delay fell on the next [@fcarbs2014, p. 7-8].

At least 6.5 million customers were affected. At two of the banks, most systems returned to normal in about a week. At the third, in three. Salaries were not paid, interest was charged wrongly and people were left without money in another country [@fcarbs2014, p. 2]. The text comes from the regulator that imposed the fine, and the bank accepted a settlement.

The detail that matters to this lesson is on page 13. The team **had tested the way back**. It tested with version 2, and installed 2A. It also tested without a volume of data resembling the real one. The stamp "return tested" was true and did not apply to what was running.

There are two more. Internal audit had examined this process in 2010 and noted that the controls could not be fully tested, for lack of records of earlier returns. The remark did not reach the final report [@fcarbs2014, p. 15]. And the group's policy concentrated on recovering buildings and data centres after fire, flood and power failure, rare events, with little attention to software failures, more likely and equally destructive [@fcarbs2014, p. 18].

That last point is a criticism of this lesson's own first pass. It presents the loss of the building as the case "for which the plan exists". It is one of the cases. The ordinary day on which an update goes wrong happens far more often, and deserves a line of its own on the sheet, with its own target and its own measured time.

## More than half of federal organisations did not test the restore
Brazil's Federal Court of Accounts asked 422 public organisations how they looked after their backups, in a questionnaire opened at the end of October 2020. Answers came from 410 [@tcu2021]. The numbers make a staircase:

| Question | Answer |
|---|---|
| Of those that handle databases, how many make regular full copies? | 99.2% (373 of 376) |
| How many carry out **no** restore tests? | 52.7% (216 of 410) |
| Of those that say they test, how many do not document it? | 59.8% (116 of 194) |
| How many keep no copy beyond remote reach? | 60.2% (247 of 410) |

Almost all had the copy. Fewer than half could say whether it opened. The report has another detail for anyone who writes questionnaires: some of those that said they tested answered, in the next question, that they did not. There were 11 for the database and 11 for the system [@tcurelatorio2021, p. 16]. The word "yes" is cheap. The date of the last test, with the time next to it, costs more to invent.

These are the organisations' own answers, from some years ago, and the set is the public sector, and not banks. The portrait serves as a warning, and not as an average for banking.

At the University of Brasília, Cristiano Morais studied the electronic case-file system and heard from the technical team an answer many companies would give: there are restoration procedures, and there is no continuity plan tied to the service [@moraisunb2022, p. 54]. The technique exists. What is missing is someone to say in what order, in how long, and who tells people.

## What is known, and not known, about the effect of tests
It would be odd to demand evidence from systems and not from tests. Do they work?

The best-organised research comes from health care. Elena Skryabina and colleagues reviewed 86 studies on emergency exercises. They found improvements in knowledge, confidence and clarity of roles soon after the exercise, and the organisational benefit most often reported was finding gaps in the plans. Whether this lasts, and whether it improves the response to a real emergency, was not clear: long-term evidence is very limited [@skryabina2017]. Sara Waring and colleagues looked only at full-scale exercises, in 31 studies since 2000. They found similar gains and pointed to what favours them: realism, enough time to correct and repeat, preparation, and a closing conversation linked to the aims [@waring2024].

Political science is less generous. Allan McConnell and Lynn Drennan argue that preparing for crises runs into four difficulties. One of them is that expensive training often produces a **symbolic** readiness that does not reflect operational reality [@mcconnell2006].

The two literatures do not contradict each other. One measured what people learn. The other observed what institutions do with it. Together they suggest a reading that is the lesson's: a test is worth the **fault it finds and that someone repairs**. The feeling of being ready is a side effect, and may be the worst one, as with the near-misses.

::: debate Is it worth really switching off?
**In favour.** Only the real test shows the load, the forgotten dependencies and the time of the return. Those who have never switched off do not know.

**Against.** The test can cause the outage it meant to prevent. In a payment system, the harm falls on people who never agreed to take part in the experiment.

**What decides.** The size of the piece. Start with a small group of customers, at a quiet hour, with the return ready and a notice sent. If the organisation does not feel able to switch off 1% at a set time, it has already learned something about the 100% with no set time.
:::

## The year's average does not show that you improved
Suppose the team repaired the decision and the restoration, and next year's report says "average recovery time: down 12%". Is that progress?

Davidovič asked the question backwards. He took the real incidents of the three companies and simulated a product that shortens **every** incident by 10%. Even with the product always working, the average got worse by pure chance in 38% of the simulations for Company A, with 173 incidents in the year. Then he simulated a product that does nothing. In 19% of cases, the average improved by half an hour or more [@davidovic2021, p. 10]. The median does not solve it, and the 95th percentile is worse still [@davidovic2021, p. 14-15].

If 173 incidents a year are not enough to see 10%, four tests will see nothing. The practical consequence is good news: stop arguing about the average and look at the **stages**. The decision fell from 90 to 10 minutes because there is now a person on call with authority. That change can be explained, can be checked and does not depend on statistics. The author recommends something similar: measure the piece the improvement is meant to change, and not the total [@davidovic2021, p. 27].

## When one bank stops, the others react, and the reaction is part of the harm
Banco Alameda's sheet has three services and no neighbours. A bank that has stopped, though, receives payments and cannot send them. It becomes a liquidity sink.

Ouarda Merrouche and Jochen Schanz studied eight days in 2007 on which one of the five largest banks in the British system could not send payments. The healthy banks cut what they sent to the stricken bank by 40% on average. The cut was two to four times stronger when the outage began in the morning. And payments among the healthy banks barely changed: caution contained the spread [@merrouche2009, p. 4]. These are eight episodes, and the authors accept that they cannot separate every influence.

Antonis Kotidis and Stacey Schreft followed a real attack, lasting several days, on a technology supplier to banks in the United States. The banks affected had alternative routes for sending payments. They were slower, and in general the banks **did not switch to them quickly** [@kotidis2022, p. 1]. On the first day, they sent 36% fewer payments than expected, with a value 50.7% lower, already counting the hours extended by the central bank. Other banks, with no link to the supplier, received less and had to use reserves or borrow [@kotidis2022, p. 2-3]. The supplier's name and the dates are not revealed, which prevents any outsider from repeating the study.

Thomas Eisenbach, Anna Kovner and Michael Lee worked out the hypothetical case: if one of the five most active banks in the United States could not send payments for a day, the affected banks would add up, on average, to 38% of the network's assets, not counting the one attacked [@eisenbach2021, p. 3].

Three consequences for whoever writes the RTO. The tolerance of a payment service includes the harm to **others**. The time of day matters: in the morning there is more uncertainty. And a shared supplier is a common cause between banks, and not only within one. What to demand of it is in [aula:sla] and [aula:saida]; the liquidity side is in [aula:liquidez].

## Operational loss has good studies and a blind spot
Anna Chernobai, Philippe Jorion and Fan Yu used reported losses from institutions in the United States, from 1980 to 2005. Most could be traced to a breakdown of internal control. The institutions with more losses tended to be younger, more complex and with more credit risk [@chernobai2011]. Azamat Abdymomunov, Filippo Curti and Atanas Mihov, with data that large banks hand to the supervisor, found larger losses in a bad economy, driven by extreme events, with failures in obligations to clients and in product design standing out [@abdymomunov2019]. We read the abstracts of both.

Notice what the data count. Most of the loss booked in this field comes from lawsuits, fines and compensation. A system outage with modest redress hardly appears. Whoever uses these databases to decide about continuity risks concluding that technology matters little, because the database records what the bank paid, and not what people suffered. That statement is the lesson's inference.

The database also depends on who reports. In a thesis at PUC-Rio, Macelly Morais built operational risk scenarios with 24 departments of BNDES, Brazil's development bank. They produced 546 events, past or possible. Interruption of activities and technology failure added up to 93, or 17% [@moraispuc2016, p. 102]. One of the method's premises is that managers resist reporting events that threaten their legitimacy, and that omission can be a strategy [@moraispuc2016, p. 90]. The author also proposes that the chance of a data centre stopping be estimated by technology, and the impact by those who use the system [@moraispuc2016, p. 91]. It is the same division Olívia would need to make.

## "There is no scenario we could not recover from"
The British regulator read the banks' self-assessments a year after the rule's final deadline. It praised a good deal. Among the weak points, it recorded that some firms claim there is no scenario from which they could not recover, without showing that they had tested severe enough scenarios. It also found the opposite, and called it good practice: including events that **break** the tolerance, with a plan for dealing with them [@fca2026].

A report without a single red says little about the bank and a great deal about the tests. If every test passes, one of two things is true: the design is excellent or the scenarios are gentle. The same suspicion applies to your sheet.

Those who run other people's infrastructure go through this too. In 2020, the Eurosystem's settlement services had five major technology incidents, unrelated to any attack. The European Central Bank commissioned an external review and published the result. The weaknesses named include continuity management, **failover and recovery tests** and crisis communication [@ecb2021]. Publishing has a cost. It is what allows this lesson to exist.

## Who paid for the nine hours
The Bank of England offered redress. By March 2015, 36 people had contacted it directly. Nine claims were paid, adding up to £4,056.89 [@deloitte2015, p. 7]. Compare that with the estimate of 700 delayed house sales.

The report says the amounts claimed were very low. That is true, and it allows two readings. The harm may have been small. Or it may have fallen on people who did not know whom to ask, had no receipt for the night in a hotel, or decided it was not worth the fight. The number of claims measures harm plus information plus persistence. Using it as a measure of harm underestimates those with the least time.

Another group does not appear. Staff at banks and law firms worked late to reconcile and prepare for the next day [@deloitte2015, p. 40]. A short recovery time bought with the nights of the same four people is a debt. Put in the test report how many people were needed, for how many hours, and whether there would be a second shift.

# agora
## Four exercises for paper
The cases are fictional. Try them before opening the solution.

::: exercicio 1. The same test on three clocks
A test of the card service had these stages: notice, 25 minutes; decide, 35; switch environments, 40; check, 20. The contract with the supplier says "recovery within 60 minutes of invocation". The bank's target is 90 minutes from the failure. Who met what?
:::

::: solucao
From invocation to the checked service is $40 + 20 = 60$ minutes: the supplier complied, at the limit. From failure to the checked service is 120: the bank missed its own target by 30.

The missing 60 minutes are in noticing and deciding. If the bank sues the supplier, it loses. If it asks the supplier for a faster switch, it pays for 10 or 15 minutes and is still outside the target. The money does more in the alarm and in a person with authority to invoke.
:::

::: exercicio 2. What six successes let you say
A team made six switches in a row without failure. The director wants to write "the switch works". What sentence do the data support, with 95% confidence? What changes if five of the six were made by the same person, on quiet Sundays?
:::

::: solucao
$1 - 0.05^{1/6} = 39\%$. The supported sentence is: "in six attempts, none failed; that is still compatible with up to a 39% chance of failure under the same conditions".

The five repeats measure one condition only: that person, on a Sunday. For Monday at ten with someone else, the sample is one. The cheap solution is to vary on purpose: another person in the next test, then another time of day, then more load.
:::

::: exercicio 3. Two services and one queue
Balance and cards each have an RTO of 120 minutes. Both need the same team for checking, and checking takes 50 minutes per service. In separate tests, each returned in 100. The building has gone. Do both comply?
:::

::: solucao
Separately, each service takes 50 minutes to reach the check and 50 to be checked. Together, both reach the check at 50. The first finishes at 100. The second waits and finishes at 150, missing by 30.

Each service's RTO was tested as if the other did not exist. A real disaster takes them all down in the same minute. Every plan needs an **order** and a joint test, at least of the stages that compete for people. Who goes first should be decided beforehand, by a criterion of harm, and not by who shouts loudest.
:::

::: exercicio 4. Wednesday's copy
A company copies its data on Wednesdays and Sundays at 22:00, and takes the tape to another building the next day at 10:00. The declared RPO is four days. The main building is lost on Thursday at 09:00. How many days of data disappear? What did the RPO leave out?
:::

::: solucao
Wednesday's tape was still in the building that was lost. Sunday's, from 22:00, remains. From Sunday at 22:00 to Thursday at 09:00 is three days and 11 hours. It fits within four days, narrowly. If the loss came on Sunday at 23:00, before the new tape travelled, Wednesday's would remain, and the loss would be four days and one hour: over the limit.

The worst case is a copy lost shortly before it leaves: the longest interval, four days, **plus** the 12 hours in which the tape sleeps next to the original. The real RPO is four and a half days. The sum forgot that a copy protects only once it arrives.
:::

## Two exercises in analysis
::: exercicio 5. The trigger at a set time
A payment service must be running at 16:00 so that people receive their salaries that day. Switching to the backup takes 60 minutes and works 90% of the time. If it fails, there is nothing more to do that day. Repairing in place takes an uncertain time. The failure began at 12:00. At 14:00, the team says "40 minutes to go", as it had said at 13:00. Propose the rule, and say what would make it change.
:::

::: solucao
The latest time to invoke is 15:00, and it leaves no margin. With 15 minutes set aside for checking, 14:45.

At 14:00, compare two chances. Switching now delivers the service at 15:00 with 90%. Going on with the repair is only better if the chance of finishing **by 14:45** counts for something, because after that you can still switch. If $c$ is that chance, waiting delivers $c + (1-c) \times 0.9$, which is greater than 0.9 for any positive $c$. By this sum, it is worth waiting until 14:45, and not a minute more.

The sum assumes two things that have to be checked. A switch at 14:45 has the same 90% as at 14:00, with a more tired team. And the repair does not damage the backup in the meantime. If either is false, switch at 14:00. The sentence "40 minutes to go", repeated an hour later, is not data about the repair. It is data about the quality of the forecast.

The written rule reads: "at 14:45, whoever is on call invokes the backup, without a meeting, unless the service is already running and checked".
:::

::: exercicio 6. Prove that separate tests are not enough
Consider $k$ services that share a single team in the last stage. Service $i$ takes $a_i$ minutes to reach that stage and $b_i$ in it. Show that, if all fall together, the last to return takes at least $\max(\min_i a_i + \sum_i b_i,\ \max_i(a_i + b_i))$. Use the result to say when separate tests are sufficient.
:::

::: solucao
The team can start only when the first service reaches it, at $\min_i a_i$ or later. From then on it must do $\sum_i b_i$ minutes of work, one service at a time. So the end does not come before $\min_i a_i + \sum_i b_i$. Also, each service needs its own stages, so the end does not come before $a_i + b_i$ for any $i$. The last to return respects both limits, and therefore the larger of them.

Separate tests measure only $a_i + b_i$. They are enough when the team is never contested, that is, when the services reach the last stage well spaced out. If the $a_i$ are similar, the sum of the $b_i$ dominates, and it grows with each service added to the plan. Ten services with 50 minutes of checking are more than eight hours of queue.
:::

## Qualifying case: the sheet that goes to the board on Friday
Banco Alameda's board meets on Friday and wants to approve the sentence "the bank is prepared for the loss of the data centre". You review the material. The data are invented and disagree with one another.

- **May test**, simulated total loss, with the date set two months ahead: balance back in 210 minutes. The target is 120. The three most experienced people took part.
- **Supplier's report**: "recovery completed in 95 minutes". Its clock starts at invocation and ends when the database opens.
- **Real incident in August**, the failure of one machine, on a Saturday: the backup took over by itself in 6 minutes. Nobody complained.
- **Change in September**: the balance service moved to a new version. The backup received the same version on the same night.
- **Return to the main environment**: never rehearsed. The team reckons 3 hours.
- **Audit**: of the 14 open items from the previous year's test, 9 reappeared in May.
- **Commercial department**: "the branches know the plan". Two of the eight managers asked could say where it is.
- **Budget**: there is R\$ 2 million. The supplier proposes spending it on a faster switch, which would cut its 95 minutes to 50.

**Task.** Write the sentence the board can approve, with the numbers that support it. Say what to do with the R\$ 2 million and what the board should ask in six months.

::: solucao With comments, and more than one defensible route
**Reconcile the clocks.** The 210 and the 95 may belong to the same test. If they do, 115 minutes lie outside the supplier's clock: noticing, deciding and checking. The first task is to ask for the times by stage. Without them, any proposal is a bet.

**Weigh each piece of evidence.** The May test is the only one of the right scenario, and the version tested has not existed since September. It came with warning and with the best people: 210 is probably a floor. The August incident is true and belongs to another scenario, on a Saturday. It does not go on the same line. The same version in both environments creates a common cause: a new defect takes down both. The 9 items repeated out of 14 say more about the organisation than the measured time does.

**The sentence.** One defensible version: "In May, with warning and a full team, the balance service returned 210 minutes after the simulated loss of the data centre; the target is 120. The system has changed since and has not been tested again. The return to the main environment has never been rehearsed. The bank withstands the failure of one machine. It has not yet proved that it withstands the loss of the centre." Those who prefer a shorter sentence must keep the three ideas: the scenario, the date and what is not known.

**The money, route A.** Turn down the faster switch for now. It takes 45 minutes off the 210 and leaves 165, still above 120. Spend first on an on-call person with authority, ready-made checking queries, closing the 9 items and a test that includes the return. These are cheap measures that attack the 115 minutes outside the supplier's clock. Keep the rest until the time by stage is known.

**Route B.** Do both, because neither alone reaches 120: with 45 fewer in the switch, 45 remain to be found in the other stages, which is achievable. It is defensible if the contract allows the bank to withdraw after the next test.

**Route C.** Take to the board the question about the target. If 120 minutes were copied from the market, perhaps 180 with an approximate balance and a clear notice does less harm than 120 poorly checked. It is defensible if it comes with the analysis of harm, and indefensible if it is only a way of turning green.

**What cannot be defended.** Approving the original sentence. Using August's 6 minutes. Averaging 210 with 6.

**In six months, ask:** when was the last test with this version, who took part who had never taken part before, how long the return took and how many of the 9 items are left.
:::

**Marking criteria**, out of ten points:

| Criterion | Points |
|---|---|
| Separates the clocks and asks for the time by stage | 2 |
| Does not mix the May and August scenarios | 2 |
| Notes that May's evidence aged with the September change | 1 |
| Recognises the common cause in the shared version | 1 |
| Treats the return as part of the recovery | 1 |
| Ties the money to the stage it shortens, with the sum done | 1 |
| Uses the repeated items as evidence | 1 |
| Writes what is not known, in a sentence the board understands | 1 |

## The test sheet, filled in
This template fits on one page. The numbers are those of the balance test in the first pass, and the missing details are invented.

| Field | Filled in |
|---|---|
| Service, and who suffers without it | Balance. People about to pay for something who do not know if they can |
| Scenario | Loss of the whole building, Tuesday, 10:00 |
| Advance notice | Date known to the team; time, not known |
| Clock starts and stops | When the person loses the balance; when they see it again, checked |
| Target and result | 120 minutes; 340 |
| By stage | Notice 40, decide 90, restore 150, check 60 |
| Data lost | 4 minutes of transactions, redone afterwards |
| Return to the main environment | Not rehearsed. Date set: 15 March |
| What the two environments share | Password service, software version, team |
| People | Five, for six hours. One stage only Breno can do |
| Faults found; how many were already known | 11; 4 |
| How long this evidence is valid | Until the next change of version, or six months |

The last line is the most disputed and the most useful. Evidence without an expiry date becomes decoration.

## A research project that fits into one term
**Question.** Does testing on a surprise date reveal more faults than testing on a set date?

**Method.** An organisation with 20 or more services draws half at random for tests with notice and half for tests within a one-month window, with no day announced. The script and the observers are the same. The main outcome is the number of **new** faults per test, classified by someone who does not know the group. The secondary ones are the time of each stage and how many faults were closed within 90 days.

**Data.** Test sheets in the format above and the register of open items.

**Threats.** The secret leaks. The services drawn may be very different, and with 20 of them chance weighs heavily: divide them into similar pairs before the draw. A fault found is not the same as a better response. The study measures the first and does not prove the second.

**Ethics.** Nobody is appraised on the result, line managers know about the window, and services that handle emergencies stay out.

# lembrar
## What is in dispute
**A hard target or the bank's own time.** For market infrastructures, the Brazilian regulator writes 30 minutes and two hours [@bcb304, art. 96]. For banks, it asks for an estimated time and a test [@cmn4557, art. 20]. A fixed number allows comparison and enforcement. It also produces a column filled in with the number from the rule, whatever the reality. A time chosen in-house forces people to think and lets them choose a comfortable one. This lesson's position is that the kind of target matters less than the duty to show, next to it, the last measured time.

**Accepting the unlikely scenario or leaving it out.** Ordering firms to assume the disruption will happen [@ss121, § 3.5] stops probability being used as an excuse. Taken to the extreme, it justifies any spending. The brake is in the phrase the British regulators use for the scenario, severe **but plausible** [@fca2026], and that is a border without a ruler. Write down where your own organisation drew it and who signed.

**Inevitable accident or reliable organisation.** Two schools have argued for decades about whether complex systems are doomed to have accidents or whether certain organisations learn to avoid them. Nancy Leveson and colleagues see problems in both: ambiguous concepts, confusion between reliability and safety, and conclusions that are too pessimistic or too optimistic. They propose looking at the whole system, with its people, rules and machines [@leveson2009]. The English case serves both schools. Five perfect years show that the organisation knew how to operate. The defect born of the protection itself shows that complexity sends a bill. For your sheet, the consequence is the same: measured time includes the organisation, and not only the equipment.

**Repair or switch.** Part of the engineering world argues for moving traffic away from the bad place before understanding the cause. That is what the authors of the Facebook system do; for them, mitigation comes before diagnosis [@maelstrom2018, p. 373]. In the English case, the team preferred to repair, and the independent review agreed with it [@deloitte2015, p. 17]. Both positions depend on the same fact: how much the switch has been practised. Where switching is routine, switching first is prudence. Where the return has never been made, it is a second incident.

## Open problems, with a way into each
::: aberto Does an exercise improve the real response?
The reviews find immediate learning and little evidence of a lasting effect or of a better response in real emergencies [@skryabina2017]. **How to investigate:** follow organisations with many incidents for some years, and compare the time by stage between services that were tested and services that were not. **Data:** incident records with times by stage. **Threat:** the tested service is usually the one better cared for in every way. **What would change the conclusion:** services drawn at random for testing with the same times as the others.
:::

::: aberto Is there an honest summary for many incidents?
Davidovič shows that the mean, the median and the sum mislead in realistic samples, and says he found no measure that serves every case [@davidovic2021, p. 26]. **How to investigate:** compare measures by stage in a simulation with your own data. **Threat:** the definition of start and finish changes from team to team. **What would change the conclusion:** a measure that detects a 10% improvement with a few dozen incidents.
:::

::: aberto How much harm does a bank outage do to those who use it?
In the works we read, the bank's loss is measured, and people's loss appears in small surveys, such as the one of 157 law firms in the English case. **How to investigate:** match outage times with late payments, interest charged and cash withdrawals by region. **Threat:** the outage coincides with other events, and those who suffer most leave the fewest records. We did not find in this search a Brazilian study that does this sum.
:::

## What would change this lesson's conclusions
- A randomised study showing that tabletop exercises are enough to reduce real time. The ladder of evidence would lose two steps.
- A public database of Brazilian bank outages with times by stage. The sums done here with internet companies could be redone and might change.
- The publication of the same kind of independent report by institutions where the backup **was** invoked and worked. The English case shows one side only.

## Seven questions for Monday
1. When does our RTO clock start, and when does it stop?
2. What was the last measured time, in which scenario, with which version of the system?
3. Who can invoke the backup at three in the morning without phoning anyone?
4. At what time, written down in advance, do we stop repairing and switch?
5. Have we ever made the **return**?
6. What do the two environments have in common?
7. How many faults from the last test were already on the previous one's list?

If there is time for only one, ask the seventh. It needs no technology, can be answered in an afternoon and tells you whether the other six are any use.

## When not to use this ruler
Not every service deserves a full test. An internal report that can wait a week needs a copy that opens, and little more. A test with a real switch-off is not the place to start, either, if nobody knows where the plan is: do the tabletop first, which is cheap and finds the missing key. And measured time is no use for appraising people. On the day it is used that way, tests will start to go well, and the bank will stop knowing how long it takes to come back.
