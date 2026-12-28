# ideia
## A regulated indicator is a measurement contract with seven clauses
The first pass ended with a piece of advice: check what goes into the sum. What it did not say is how many things there are to check. There are seven, and each one changes the result without any system changing at all.

::: definicao Regulated indicator, in this lesson
A number that comes with seven written choices: **what** is counted, **who** measures it and by which clock, **over what window** of time, **what is left out**, **which statistic** sums up the values, **what the target is** and **what happens** when it is missed. Without one of the seven the number exists, but there is nothing you can compare it with.
:::

The definition is this lesson's own. It brings together pieces that the documents keep apart. Jeffrey Mogul and John Wilkes, of Google, show the size of the problem with a phrase that looks harmless, "monthly uptime percentage". To measure it you must decide whether the unit is the second or the minute, whether the month is a calendar month or a 30-day window that moves, and what "up" means [@mogul2019, p. 2]. They write about the cloud. Pix, the Brazilian instant payment system, and Open Finance, the country's data-sharing scheme, meet the same questions, except that there the answers are regulation.

Here are the clauses in three kinds of availability that a Brazilian bank follows at the same time. The first two come from the Pix Timing Manual [@bcbtempos, p. 18-20 and 27], the third from the Open Finance API manual [@in615, p. 13-14]. SPI is the central bank system that settles Pix.

| Clause | Pix, at the participant | SPI, at the central bank | Open Finance, per endpoint |
|---|---|---|---|
| What counts | hours of operation | time in usable condition | available minutes |
| Who measures | the participant itself | the central bank | the API consumer's report prevails |
| Window | calendar month | three months, rolling | one day, and a 90-day average |
| Left out | central bank faults and the person's device | errors below 80% or lasting up to 36 seconds | minutes with no valid request |
| Target | 95.0% to 99.5%, by category | 99.9% | 95% on the day, 99.5% on average |
| Consequence | feeds a quarterly general index | monthly publication | report, plan and notice to the central bank |

The fifth clause, the statistic, is missing from the table because in all three it is a ratio of good time to total time. In the speed indicators it becomes a percentile, and the section "Line by line" returns to that.

The table explains a situation that often starts an argument. All three numbers can be 99.6% in the same month and describe different experiences. Putting them side by side on a dashboard, without the clauses, invites the room to compare them.

## Good time over total time, or good requests over total requests
Every availability is a fraction: good service divided by service demanded. Tamás Hauer and colleagues, also at Google, sort the families of measure by what they put into that fraction [@hauer2020, p. 546]. One family counts **time**. Another counts **requests**.

The time family has one advantage: anyone understands an hour of downtime. It has two flaws. An hour at four in the morning weighs the same as an hour at noon. And someone has to declare when the system is "down", which calls for an arbitrary threshold. The authors give the example of a 5% error threshold: under it, a 5.1% failure counts as much as a 99% one [@hauer2020, p. 547].

The request family needs no threshold and creates a different bias. Heavy users weigh heavily. In one Google service, 1% of accounts produced 62% of the events, and the success rate described the life of that 1% [@hauer2020, p. 552]. People also change their behaviour during a failure. Some give up, and their requests vanish from the sum. Others try ten times, and the failure looks ten times bigger.

Their proposal, uptime **per person**, adds up the time each person spent with the service working and divides it by the time they were trying to use it [@hauer2020, p. 548]. It is the measure that comes closest to Rute's question in the first pass: for how many hours were people without Pix?

Pix uses the first family. Open Finance uses a mixture: it counts requests within each minute and then counts minutes. Neither uses the third. That is not a mistake by the regulator. A per-person measure needs detailed records of every use, and asking hundreds of institutions of very different sizes for those records would carry a cost and a privacy risk. The consequence still has to be stated: **the official index was not built to measure what people lived through**. The second line that Mauro began to ask for fills exactly that gap.

## One number cannot serve two purposes
Mogul and Wilkes defend an idea that tidies up many meetings. A service level agreement is a target plus a consequence, and consequences come in different kinds. So targets should too [@mogul2019, p. 2]. Adapted to the bank in this lesson, they look like this:

1. **Contractual.** It serves the regulator and the contract. The consequence is a fine, a plan or proceedings. It aims at the bad outcome, so it sits far from what customers expect.
2. **Satisfaction.** It serves the people who use the service. It is tighter, and usually stays in-house.
3. **Composition.** It serves whoever builds on top. "If the SPI promises 99.9%, how much can I still promise?"
4. **Control.** It serves the on-call team. It fires before the other three are threatened.

The authors are blunt: trying to meet two of these uses with a single target is usually a mistake, because the right window and threshold differ [@mogul2019, p. 2]. The interview answer in the first pass, "I prefer a tighter internal target", is a case of this principle. The alert at half the allowance is a control target. The 99.5% target is contractual. The line showing hours without Pix is about satisfaction. The general vocabulary of targets and agreements is in [aula:slxkpi].

## The manual changes, and the historical series breaks with it
The Timing Manual was born in August 2020 and is now at version 7.0, dated 23 November 2025, with passages that took effect on 2 February 2026 [@bcbtempos, p. 29-35]. Its history contains changes that alter any comparison between years:

- In July 2021, version 3.0 changed the criterion for the categories and **lowered the availability targets of every one of them**. It also moved several percentiles to 95%.
- In May 2023, version 5.0 changed the method of assigning categories again.
- In November 2025, the indicator that timed the opening of an infringement notice began to time the opening of the return mechanism.
- In February 2026 came the time limit for returns after an operational fault, and the one for sending the central bank the transactions settled in-house.

A five-year chart titled "Pix indicators" therefore mixes different rulers. The remedy is modest: each point in the series carries the version number that produced it, and each change of version gets a vertical line on the chart.

::: limite What was read, and when
The rules in this lesson were read on 28 December 2026, on the central bank's website. The Timing Manual file published that day was dated 5 February 2026. The central bank issued several versions of Pix manuals during 2026 [@forumpix2026, p. 14]. Before you use a time limit from here in a decision, open the document again. Nothing in this lesson is legal advice.
:::

## Whoever writes the rule also runs on the track
The central bank created Pix, writes the rulebook, runs the system that settles the payments and supervises the banks. Rúbia Carneiro Neves and Lucas Alves Freire examined this double role. They conclude that Brazilian law allows the same authority to regulate and manage Pix, and they draw some practical consequences from the principles of Law 12,865. One is a firm separation between those who regulate payment schemes and those who run Pix. Another is constant concern for the people who use it, even though the central bank deals directly only with the institutions [@neves2023, p. 464]. You should know that Freire was deputy general counsel of the central bank, and that the article says the opinion is his own [@neves2023, p. 447]. Freire's dissertation at UFMG addresses the same question and also argues that there are legal limits on the double role [@freire2023].

This matters for the indicator for a concrete reason. An SPI failure leaves the bank's sum and enters that of the central bank, which publishes it with another formula. The hour and a half on the 21st, in the Banco Alameda case, did not disappear. It changed owner and ruler. The section "Watch it unfold" redoes the sum from the other side.

# imagine
## What the race stopwatch shows and what it hides
**Where it is right.** Two honest timings of the same course give different results when the stopping rules differ. The disagreement lies in the rulebook, and not in the watch.

**Where it misleads.** In a race, a neutral official holds the stopwatch. In the Pix availability index, the runner writes down their own time. The central bank may ask for information and compare it with what it sees in its own infrastructure [@bcbtempos, p. 19-20], but the first record is the bank's.

**What it hides.** The crowd does not appear in the rulebook. If rain stops the watch for two hours, the athlete's official time is still excellent, and the people who came to watch spent two hours in the rain. The rule is fair to the runner. It was not written to describe the day of those in the stands.

# preveja
## Five predictions that look safe and fail
The question in the first pass separates those who add everything up from those who read the rule. There are other traps of the same kind. Try to answer before you read the explanation.

**"Missing the availability target in one month puts the bank in breach."** Under the manual, compliance is judged by a general index, worked out each quarter, that brings all the indicators together. For a category A bank, the reference value is 90% [@bcbtempos, p. 24-26]. In the sum that the next section runs, a bank that fails **only** on availability, every month, ends up near 94%. It passes. That does not make the failure acceptable, and the Penalties Manual provides for fines when service level agreements are breached [@res507, art. 18]. It shows that "missed the indicator's target" and "is in breach" are different sentences.

**"If 91 of every 100 disputes are refused, 91 people tried to cheat the bank."** Refusals have many causes: a late delivery, money sent to the wrong person, missing details, the account of an innocent third party. The guide to the return mechanism says that several of these situations are not fraud by the recipient and fall outside the mechanism [@guiamed, p. 13]. It also tells the bank of the person complaining to open the request **without** judging its merits first [@guiamed, p. 14]. Part of the refusal is therefore a product of the design.

**"A good average means a good month."** The Open Finance exercise has already shown a counterexample with two bad days. The problem is general. Mogul and Wilkes point out that the total of bad minutes in a month does not distinguish many short outages from a few long ones, and that people feel the difference [@mogul2019, p. 3].

**"More disputes, more fraud."** It may be more fraud, more people using Pix or a wider door for complaints. The section "Break it on purpose" shows a month in which the number almost tripled and the likeliest cause was the door.

**"99.5% is almost 100%."** In a 30-day month it is 3.6 hours. In a year it is more than 43. Turning percentages into time has its own lesson, [aula:noventanove].

## What these predictions have in common
In every one of them, the person answers a simpler question than the one that was asked. The question is "is the bank compliant?" and the answer is to "was the indicator low?". The question is "was there more fraud?" and the answer is to "were there more requests?". The number at hand takes the place of what we wanted to know. The antidote is one line long: before you read the value, write down the question it is supposed to answer. Then read the definition and see whether it does.

# rodar
## The sum from the other side: the central bank's index, redone from public events
In the Banco Alameda case, the SPI's hour and a half left the bank's sum. The central bank publishes its own part. The open data portal has the list of SPI unavailability events, with start and end to the second, and each month's index, next to the 99.9% minimum [@dadosspi]. The sum can be checked.

The rule differs from the banks' rule in three ways. The index is worked out every month, over the **last three months**. There is unavailability only when at least 80% of settlement requests receive an error caused by the SPI. And the situation has to last more than 36 seconds [@bcbtempos, p. 27].

The program below redoes February, March and April 2023. On 3 February of that year there was an interruption of 73 minutes, from 20:32 to 21:45. The seconds down in each month are the sum of the published events. The first column is the three-month window. The second is the month alone, a sum the rule does **not** ask for and that this lesson adds for comparison.

```python rodar
days = {"Dec": 31, "Jan": 31, "Feb": 28, "Mar": 31, "Apr": 30}
down = {"Dec": 0, "Jan": 250, "Feb": 5600, "Mar": 461, "Apr": 0}
months = list(days)


def index(window):
    total = sum(days[m] for m in window) * 86400
    lost = sum(down[m] for m in window)
    return 100 * (1 - lost / total)


for i in range(2, 5):
    three_months = index(months[i - 2 : i + 1])
    print(months[i], f"{three_months:.5f}", f"{index([months[i]]):.5f}")
```

The published values for the three months are 99.92477, 99.91884 and 99.92118 [@dadosspi]. The sum matches to the last digit. We repeated it for every month from February 2021 to November 2026, using the 40 events on the list, and all of them matched.

Look at the second column. February alone would give 99.77%, below 99.9%. With the three-month window, the index stayed above. In the 70 published months, the SPI never fell below the minimum under the rule that applies. On the single-month sum, it would have done so in three: March 2021, February 2023 and October 2024.

```svg alt="Bars for February, March and April 2023: in the three-month window the values are 99.92, 99.92 and 99.92; for the month alone, 99.77, 99.98 and 100. A line marks 99.9" legenda="Each pair of bars is a month. The dashed line is the 99.9% minimum. The drawing starts at 99.7%, and not at zero, so that the difference shows. The long window softens February's drop and carries it through to April; the month alone shows the whole drop and then forgets it."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="12" width="16" height="16" fill="#6aaeff"/><text x="36" y="26" font-size="15" text-anchor="start" fill="#e6edf3">three months</text><rect x="160" y="12" width="16" height="16" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="182" y="26" font-size="15" text-anchor="start" fill="#e6edf3">month alone</text><rect x="22" y="94.1" width="50" height="125.9" fill="#2f5f9e"/><rect x="78" y="181.6" width="50" height="38.4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="47" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">99.92</text><text x="103" y="212" font-size="15" text-anchor="middle" fill="#facc15">99.77</text><text x="75" y="242" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Feb</text><rect x="146" y="97.4" width="50" height="122.6" fill="#2f5f9e"/><rect x="202" y="61.6" width="50" height="158.4" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="171" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">99.92</text><text x="227" y="212" font-size="15" text-anchor="middle" fill="#facc15">99.98</text><text x="199" y="242" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Mar</text><rect x="270" y="96.1" width="50" height="123.9" fill="#2f5f9e"/><rect x="326" y="52.0" width="50" height="168.0" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="295" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">99.92</text><text x="351" y="212" font-size="15" text-anchor="middle" fill="#facc15">100.00</text><text x="323" y="242" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Apr</text><path d="M14 108.0H386" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="386" y="44" font-size="15" text-anchor="end" fill="#fb8b8b">minimum 99.9</text></svg>
```

This is not a failing by the central bank. The window is written in the rule, and it has a price in both directions. It softens the bad month and makes it weigh for longer: in April, with no downtime at all, the index was still at 99.92%. What you cannot do is compare the SPI's 99.92% with Banco Alameda's 99.65% as if they were the same measure.

::: teorema A long window is never worse than the worst month inside it
Let $A_i$ be the availability of month $i$ and $d_i$ its length. The availability of the window is the weighted average $A = \sum d_i A_i / \sum d_i$. Then $\min_i A_i \le A \le \max_i A_i$.
:::

::: demonstracao
Replace each $A_i$ with the smallest of them. The sum in the numerator does not grow, and the fraction becomes $\min_i A_i$. So $A \ge \min_i A_i$. The other inequality follows in the same way, replacing each $A_i$ with the largest.
:::

The consequence is useful to anyone drafting a contract. With the same target, a longer window is more tolerant of a single bad month. Someone who compares targets without looking at the window may think they signed something stricter and have signed the opposite. Hauer and colleagues take the idea to its limit: instead of choosing one window, they compute the **worst** window of each size, from one minute to a quarter, and draw the curve. In one of their examples, two services had the same availability over the month, and the curve revealed that one suffered constant small failures while the other had had a single four-hour episode [@hauer2020, p. 550-551 and 555].

## The same 2.5 hours weigh almost nine times more at eleven in the morning
The participant's index counts equal hours. People do not use Pix in equal hours. The central bank publishes the average profile of the day, in half-hour slots, with the number settled in the SPI [@dadosspi]. Read on 28 December 2026, it adds up to 262 million transactions a day. The fullest slot starts at 12:00, with 8.6 million. The emptiest starts at 04:30, with 0.8 million.

Place the 2.5-hour outage of the 8th at two points on that profile. This is a simulation: the profile belongs to the whole system, and a single bank's may be different.

| Start of the outage | Share of the day affected | Official index for the month | Index weighted by use |
|---|---|---|---|
| 3 in the morning | 1.8% of transactions | 99.65% | 99.94% |
| 11 in the morning | 15.9% of transactions | 99.65% | 99.47% |

The official column does not move. The one for use crosses the 99.5% target. The last column assumes 30 identical days and divides the transactions that fell in the outage slot by the month's total.

```svg alt="Profile of Pix through the day: low in the small hours, high from 10:00 to 20:00. Two bands of two and a half hours are marked, one at 03:00, low, and another at 11:00, high" legenda="Height is the number of Pix payments per half hour, in the average profile published by the central bank. The two coloured bands have the same width, 2.5 hours. To the official index they are worth the same."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><rect x="20.0" y="147.6" width="6.3" height="52.4" fill="#3b4a5c"/><rect x="27.5" y="153.5" width="6.3" height="46.5" fill="#3b4a5c"/><rect x="35.0" y="161.1" width="6.3" height="38.9" fill="#3b4a5c"/><rect x="42.5" y="168.7" width="6.3" height="31.3" fill="#3b4a5c"/><rect x="50.0" y="174.7" width="6.3" height="25.3" fill="#3b4a5c"/><rect x="57.5" y="179.2" width="6.3" height="20.8" fill="#3b4a5c"/><rect x="65.0" y="182.0" width="6.3" height="18.0" fill="#6aaeff"/><rect x="72.5" y="184.6" width="6.3" height="15.4" fill="#6aaeff"/><rect x="80.0" y="184.5" width="6.3" height="15.5" fill="#6aaeff"/><rect x="87.5" y="185.6" width="6.3" height="14.4" fill="#6aaeff"/><rect x="95.0" y="180.8" width="6.3" height="19.2" fill="#6aaeff"/><rect x="102.5" y="175.0" width="6.3" height="25.0" fill="#3b4a5c"/><rect x="110.0" y="161.3" width="6.3" height="38.7" fill="#3b4a5c"/><rect x="117.5" y="150.0" width="6.3" height="50.0" fill="#3b4a5c"/><rect x="125.0" y="134.6" width="6.3" height="65.4" fill="#3b4a5c"/><rect x="132.5" y="124.0" width="6.3" height="76.0" fill="#3b4a5c"/><rect x="140.0" y="110.9" width="6.3" height="89.1" fill="#3b4a5c"/><rect x="147.5" y="98.5" width="6.3" height="101.5" fill="#3b4a5c"/><rect x="155.0" y="87.0" width="6.3" height="113.0" fill="#3b4a5c"/><rect x="162.5" y="77.9" width="6.3" height="122.1" fill="#3b4a5c"/><rect x="170.0" y="70.9" width="6.3" height="129.1" fill="#3b4a5c"/><rect x="177.5" y="64.6" width="6.3" height="135.4" fill="#3b4a5c"/><rect x="185.0" y="58.1" width="6.3" height="141.9" fill="#facc15"/><rect x="192.5" y="52.7" width="6.3" height="147.3" fill="#facc15"/><rect x="200.0" y="50.0" width="6.3" height="150.0" fill="#facc15"/><rect x="207.5" y="53.1" width="6.3" height="146.9" fill="#facc15"/><rect x="215.0" y="60.2" width="6.3" height="139.8" fill="#facc15"/><rect x="222.5" y="65.7" width="6.3" height="134.3" fill="#3b4a5c"/><rect x="230.0" y="69.0" width="6.3" height="131.0" fill="#3b4a5c"/><rect x="237.5" y="69.8" width="6.3" height="130.2" fill="#3b4a5c"/><rect x="245.0" y="69.0" width="6.3" height="131.0" fill="#3b4a5c"/><rect x="252.5" y="67.4" width="6.3" height="132.6" fill="#3b4a5c"/><rect x="260.0" y="64.0" width="6.3" height="136.0" fill="#3b4a5c"/><rect x="267.5" y="61.1" width="6.3" height="138.9" fill="#3b4a5c"/><rect x="275.0" y="56.9" width="6.3" height="143.1" fill="#3b4a5c"/><rect x="282.5" y="54.7" width="6.3" height="145.3" fill="#3b4a5c"/><rect x="290.0" y="53.9" width="6.3" height="146.1" fill="#3b4a5c"/><rect x="297.5" y="53.9" width="6.3" height="146.1" fill="#3b4a5c"/><rect x="305.0" y="56.5" width="6.3" height="143.5" fill="#3b4a5c"/><rect x="312.5" y="59.8" width="6.3" height="140.2" fill="#3b4a5c"/><rect x="320.0" y="67.0" width="6.3" height="133.0" fill="#3b4a5c"/><rect x="327.5" y="73.5" width="6.3" height="126.5" fill="#3b4a5c"/><rect x="335.0" y="82.1" width="6.3" height="117.9" fill="#3b4a5c"/><rect x="342.5" y="92.1" width="6.3" height="107.9" fill="#3b4a5c"/><rect x="350.0" y="103.9" width="6.3" height="96.1" fill="#3b4a5c"/><rect x="357.5" y="115.9" width="6.3" height="84.1" fill="#3b4a5c"/><rect x="365.0" y="128.6" width="6.3" height="71.4" fill="#3b4a5c"/><rect x="372.5" y="141.6" width="6.3" height="58.4" fill="#3b4a5c"/><text x="20.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">00:00</text><text x="110.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">06:00</text><text x="200.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">12:00</text><text x="290.0" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">18:00</text><text x="20" y="96" font-size="15" text-anchor="start" fill="#6aaeff">1.8% of the day</text><path d="M70 104V176" stroke="#6aaeff" stroke-width="2"/><text x="222" y="34" font-size="15" text-anchor="middle" fill="#facc15">15.9% of the day</text></svg>
```

::: teorema An index by hours does not tell you how much demand was lost
Fix the total hours of downtime $h$ in a period with total demand $D$. The demand affected can take any value between $D_{\min}(h)$, the sum of the $h$ emptiest hours, and $D_{\max}(h)$, the sum of the $h$ fullest hours. The index by hours is the same in every case.
:::

::: demonstracao
The index depends only on $h$ and on the length of the period, so it is constant. Choosing the emptiest hours gives the smallest possible total, and choosing the fullest gives the largest. Moving the outage gradually from one set to the other passes through the values in between.
:::

The result looks almost self-evident once written down, and it has a management consequence. A bank that swaps a daytime outage for a night-time one improves people's lives without improving the index. If the team's bonus depends on the index alone, nobody is recognised for that swap. The line showing hours without Pix does not solve it either, because it still counts hours. What solves it is a third line: **how many attempts failed or never happened**, estimated from the bank's own profile on the same day of the week.

There is a caution. Weighting by use carries a moral bias. The small hours have few people in them, and among them are those who work nights, those who need medicine and those running from home. A measure that sees only volume learns to disregard them. The index by hours, for all its flaws, treats every hour as worthy.

## A Pix crosses two banks, and one bank's target does not describe the journey
Each participant's target looks only at that participant. A Pix between banks needs the payer's bank, the SPI and the recipient's bank, all working at the same instant. How much is left?

::: teorema Bounds on the availability of a chain
Let $A_1, \dots, A_k$ be the availabilities of the parts, and suppose the chain works only when all of them work. Then the availability of the chain lies between $1 - \sum (1 - A_i)$ and $\min_i A_i$.
:::

::: demonstracao
The chain works no better than its worst part, because it needs that part: hence the upper bound. The time when it fails is the union of the times when each part fails, and a union is never larger than the sum: hence the lower bound.
:::

Two category A banks, exactly on the 99.5% target, with the SPI at 99.9%, give a journey between 98.9% and 99.5%. If the failures are independent, the product gives 98.9%. Between a category A bank and a category D one, on its 95% target, the product falls to 94.4%. That is more than 40 hours a month in which that pair cannot pay each other, with everyone meeting the rule.

Two practical conclusions follow. First: when a customer complains that "this bank's Pix fails", it is worth separating the failures by the institution at the other end, because part of what they live through happens outside the house. Second: independence is an optimistic assumption on certain days. Small banks share technology providers. If ten of them use the same one and it goes down, the ten failures are a single failure, and they hit at the same moment those who would try to switch banks to escape.

## Fix it now or next month: what the index does not let you see
The decision in the first pass sets this month's index against the defect that stays in the app. A small model shows what each side buys. Suppose the defect can bring Pix down with probability $p$ on any day and that each failure lasts 2.5 hours, like the one on the 8th. The repair costs 1 hour of downtime, now or later. Waiting 10 days adds, on average, $10 \times p \times 2.5$ hours without Pix.

| Chance of failure per day | Extra hours, on average, from waiting 10 days | Chance of another failure in the 6 days left |
|---|---|---|
| 2% | 0.5 | 11% |
| 5% | 1.25 | 26% |
| 10% | 2.5 | 47% |

The hour for the repair will be spent either way. For the people who use the service, then, waiting never saves anything: it only adds risk. What is saved is the bank's position for the month. Even that is not guaranteed, because another failure before the 30th breaks the 1.1-hour allowance whether or not a repair is booked.

The model has three weak points, and they are what deserves discussion. The chance $p$ is a guess, and the technical team needs to say where theirs came from. A rushed repair can create another defect. And planned downtime can be placed at 03:00, while a failure picks its own hour. The third point strengthens the case for speed: by the table in the previous section, a planned hour in the small hours reaches far fewer people.

## The general index: how 29 indicators become one number
The manual brings everything together in the **general SLA index**, known in Portuguese as IGA. Level 1 indicators are worth two points, and level 2 indicators one. The month's index is the share of points met, minus a discount for repeat offenders: 1 percentage point per level 1 indicator, and half a point per level 2 indicator, that also failed in the previous month. The quarter's index is the plain average of its three months. The reference value is 90% in category A, 86% in B, 83% in C, 80% in D and 65% for indirect participants [@bcbtempos, p. 24-26].

On the manual's lists we counted 11 level 1 indicators and 18 level 2 indicators for a direct participant. The simulation assumes that all of them apply to the bank that month.

```python rodar
def iga(fails1, fails2, repeat1=0, repeat2=0):
    points = 2 * (11 - fails1) + (18 - fails2)
    return 100 * points / 40 - repeat1 - 0.5 * repeat2


cases = [
    ("availability, 1st month", iga(1, 0)),
    ("availability, every month", iga(1, 0, 1)),
    ("two at level 1, 1st month", iga(2, 0)),
    ("two at level 1, every month", iga(2, 0, 2)),
    ("three at level 2, every month", iga(0, 3, 0, 3)),
    ("four at level 2, every month", iga(0, 4, 0, 4)),
]
for name, value in cases:
    print(f"{name:<30} {value:5.1f}", "ok" if value >= 90 else "below")
```

Read the first two lines slowly. Failing on availability, alone and for ever, leaves the index at 94. The bank stays above the reference. Two level 1 indicators in permanent default bring it down to 88, and then it falls below. The gap between 90 and 88 comes entirely from the discount for repetition: it exists so that a chronic failure costs more than a stumble.

This design has a name in the contracts literature: a **basket** of targets. Mogul and Wilkes note that a basket reflects different needs better, and that an unscrupulous provider can game it [@mogul2019, p. 1]. The gaming possible here is compensation. A bank meets the cheap indicators with room to spare and lives with failure on the expensive one. If the board's dashboard shows only the IGA, that choice is invisible.

::: exemplo The sentence Sueli writes when the IGA is good and availability is not
"For the quarter, the general index was 94.3%, above the 90% reference. Availability was below target in all three months. The general index absorbs that failure. The people who used Pix do not." The numbers belong to the fictional case: 95 in the first month and 94 in the next two average 94.3.
:::

::: limite What the simulation does not tell you
It follows the text of the manual and assumes that all 29 indicators apply. A bank with no account-key transfers in the month, for example, may have fewer. The document itself contains a discrepancy: the list on page 25 places the sending of in-house transactions at level 1, while the history on page 35 speaks of including it in the level 2 section. We followed the list. The central bank may establish a breach by other routes. The legal reading belongs to the responsible department, and not to this lesson.
:::

# linhas
## The six instructions on availability, read one at a time
The rule that settled the Banco Alameda case takes up half a page of the manual, in six instructions [@bcbtempos, p. 18-19]. Each one resolves an argument that comes up at month end.

1. **Only the transactional service counts.** Transferring, paying, receiving. Of the key directory, known as DICT, only the look-up is included. If key registration went down and people went on paying, the index does not move.
2. **It counts inside and outside the SPI.** A Pix between two customers of the same bank does not pass through the SPI. It is included all the same. Anyone who measures only the channel to the central bank leaves part of the rule out.
3. **It counts the joint effect, partners included.** The technology provider and the settlement agent are in, whatever the origin of the failure.
4. **What belongs to the central bank stays out.** The SPI, the DICT, the financial system network and the rest of its infrastructure. The wording is unavailability **or instability**, and it opens a doubt that the final exercise explores.
5. **What belongs to the person stays out.** Their connection, their device and the apps installed on it.
6. **A shortage of money stays out.** A Pix refused because the bank had no balance in its settlement account is not a technical problem. It is a problem, and a serious one, of another nature, covered in [aula:liquidez].

The fifth instruction deserves a slow reading. The bank's own app is installed on the person's device. If a new version freezes on older phones, is that a failure of the device or of the bank? The third instruction answers: it is a part under the participant's responsibility. In the case of the 8th, the failure came from the new version, and it counted.

There is also a silence. The manual does not say what percentage of failures turns an hour into an hour down. For the SPI it does: 80% of requests, for more than 36 seconds. For the participant, it speaks of "effective operation". If 30% of payments failed for an hour, was the bank available? We did not find the answer in the text. Our suggestion is to write down the internal criterion, use the same one every month, keep it next to the index and confirm it with the regulator. A criterion that turns up after the incident looks like an excuse, even when it is a good one.

## A category chosen by last year
The 99.5% target does not apply to everyone. The manual places each participant in a category by its share of the previous year's transactions: above 2.0%, A; between 0.5% and 2.0%, B; between 0.1% and 0.5%, C; the rest, D. The placement runs from July to June [@bcbtempos, p. 19].

The rule has a clear logic: failure costs more when you carry more people. It also creates steps. A bank with 1.9% of transactions may be down for 7.2 hours in a 30-day month. With 2.1%, only 3.6. The target becomes twice as tight over a difference of two tenths. And there is a lag. A bank that grew a great deal in 2026 changes category only in July 2027. Meanwhile, it serves the public of a large bank with the duty of a medium one.

For planning, the consequence is direct: the business growth forecast is also a forecast of the target. A bank at 1.8% and growing should treat 99.5% as today's target. Getting there may take longer than the months left before the change.

## The Pix stopwatch has two owners at each instant
To measure speed, the manual draws the life of a Pix as a sequence of instants [@bcbtempos, p. 8-9]. The payer's bank receives the confirmation ($t_{0'}$) and builds the message ($t_1$); the SPI receives it ($t_{1'}$) and hands it to the recipient's bank ($t_2$). That bank answers ($t_{3'}$), the SPI swaps the balances ($t_4$), notifies the payer's bank ($t_{5a}$), and the person sees the result ($t_{6a}$).

The apostrophe in some of the names is the important detail. The same event can be seen from two places, and the manual forbids subtracting one institution's clock from another's. Small differences between clocks would distort the indicator [@bcbtempos, p. 8]. So each indicator starts and ends in the same house:

| Stretch | Who measures | Half within | Tail within |
|---|---|---|---|
| Payer's bank prepares ($t_1 - t_{0'}$) | SPI, from the message stamps | 0.9 s | 95% in 1.5 s |
| Recipient's bank answers ($t_{3'} - t_2$) | SPI | 1.4 s | 95% in 2.3 s |
| Time inside the SPI | central bank | 2.8 s | 99% in 4.6 s |
| Payer's experience ($t_{6a} - t_{0'}$) | payer's bank | 6.0 s | 99% in 10.0 s |

The values are on pages 10, 11 and 27 of the manual. The temptation is to add up the first three rows and compare them with the fourth. It does not work.

::: teorema The percentile of a sum is not the sum of the percentiles
There are independent times $X$ and $Y$ whose 99th percentile is 0 and whose sum has a 99th percentile of 100.
:::

::: demonstracao
Let $X$ be 100 with probability 0.01 and 0 otherwise. Let $Y$ be the same, independent of $X$. The 99th percentile is the smallest value that 99% of cases do not exceed. For $X$, 99% of cases are 0, so the percentile is 0. The same goes for $Y$. The sum is 0 only when both are 0, which happens with probability $0.99^2 = 0.9801$. That is less than 0.99. So the 99th percentile of the sum is 100.
:::

In practice, this means that every link can be within its target and the chain outside it. The one who answers for the chain is the payer's bank. How the tail grows with the number of stages is the subject of [aula:cauda], and the average that hides it, of [aula:percentil].

## Removing the worst cases improves any percentile
Two lines in the manual are liable to be skipped. The indicator for the recipient bank's answer does **not** count operations cut off by a timeout in the SPI. And the payer's experience also leaves out interruptions caused by the recipient's bank [@bcbtempos, p. 11]. There is a reason: the payer's bank does not control the other's delay. There is also an arithmetic effect.

::: teorema Removing the largest values never raises a percentile
Take a list of $n$ times from which the $r$ largest are removed. For any $p$, the $p$ percentile of the reduced list is less than or equal to that of the original list.
:::

::: demonstracao
Put the list in ascending order. The original $p$ percentile is the item at position $\lceil pn \rceil$. Without the $r$ largest, the remaining $n - r$ keep the same order, and the new percentile is the item at position $\lceil p(n-r) \rceil$. That position is less than or equal to the first. Because the list is ascending, so is the value.
:::

::: limite The condition matters
The result requires that the **largest** leave. If a value in the middle leaves, the percentile can rise. In the times 1, 5, 6 and 9, the median by the position rule is the second item, 5. Without the 5, what remains is 1, 6 and 9, and the second item is 6.
:::

Timeouts fall under the theorem, because the operations cut off are the ones that went past the limit. A bank that quickly rejects whatever is slow improves the percentile without speeding anything up. The defence is always the same: next to the percentile, show **how many operations were left out** of the sum, and why. A percentile of 9.8 seconds with 0.02% of exclusions and one of 9.8 seconds with 3% of exclusions are not the same news.

## The Open Finance percentile comes with its recipe, rounding included
The API manual spells out the calculation step by step. Gather a day's times. Multiply 0.95 by the number of requests and round to the nearest whole number. Put the times in ascending order and read the one at that position. In the official example, with 10,555 requests, the position is 10,027 [@in615, p. 11].

It looks like too much detail. Rob Hyndman and Yanan Fan wrote a whole article, in 1996, on how statistical programs work out sample quantiles [@hyndman1996]. Two systems with the same data can return different percentiles because they use different recipes. With thousands of requests the difference is small. With 40, it can cross the target. Before you argue with the regulator, confirm that both sides use the same recipe.

There is a second uncertainty that the recipe does not remove. The percentile observed on one day is an estimate. If the times were independent draws from one distribution, the position of the true percentile in the ordered list would follow a binomial. The sum gives these 95% intervals:

| Requests in the day | Position by the recipe | The true 95th percentile probably lies between positions |
|---|---|---|
| 100 | 95 | 90 and 100 |
| 1,000 | 950 | 936 and 964 |
| 10,555 | 10,027 | 9,983 and 10,072 |

With 100 requests, the interval runs from the 90th percentile to the day's maximum. A "bad" day on a little-used endpoint may be chance. In real life the times within an hour resemble each other, and the true interval is wider than the one in the table. Mogul and Wilkes propose exactly this: define targets less like lawyers and more like statisticians [@mogul2019, p. 1].

The rule already absorbs part of the chance. In the monthly assessment of performance, the endpoint complies if it met the limit on 90% of the days and if on the others the percentile did not exceed 120% of the limit [@in615, p. 13]. The full rule, with what to do when there is no room left, is in [aula:pixopen].

## Minute by minute: what the 95% threshold lets through
Open Finance availability is worked out on two floors [@in615, p. 13-14]. On the first, each minute gets a mark: valid requests that succeeded divided by all valid ones. Below 95%, the minute is unavailable. On the second, the minutes are counted. The official example has 1,390 minutes with traffic and 30 unavailable. The day comes to $1360/1390 = 97.84\%$.

The threshold creates a blind spot that can be measured. An endpoint that fails on 4.9% of requests, in every minute of the day, has every minute above 95%. Its daily availability is **100%**. If it receives a million requests, 49,000 failed. This is the flaw that Hauer and colleagues find in measures with thresholds: they are not proportional to severity [@hauer2020, p. 547].

There is a second blind spot, in the minute with no traffic. It is "undefined" and leaves the sum. That makes sense for an endpoint nobody called in the small hours. But a valid request is defined by its response code: success, server error, a timeout reported by the server or data refused by a business rule. A failure so complete that the connection is never made returns no code at all. If the consumer does not record it as an error, the most serious minutes may turn into undefined ones. This reading is the lesson's, and not the manual's. The question for your team is: how does a refused connection reach the platform that collects the metrics?

In the rule's favour, two choices are good. Planned maintenance counts as unavailability. And the code that prevails is the one reported by **whoever consumed** the service, and not by whoever offered it; the provider's data comes in only when the consumer's is missing [@in615, p. 14]. It is the opposite of Pix, where participants measure themselves.

The two targets also complete each other. The daily 95% allows 72 minutes of downtime in a day. The 99.5% over 90 days allows 648 minutes, or 10.8 hours, in the period. A single outage of 10.8 hours meets the long average and sinks the daily one. Sixty minutes down every day meets the daily target and sinks the long one. One catches the disaster, and the other catches the wear.

## A target that moves with your competitors
Open Finance monitoring does not look only at speed and availability. The manual in force since January 2026 also follows the registration and certification of interfaces, the time taken to answer tickets, the sending of information, data quality and customer experience [@in706, section 2]. One of these items uses a logic unlike all the previous ones.

The **conversion rate** is the share of people who, sent to their own bank to authorise the sharing, complete the authorisation. The minimum is not a fixed number. It is 80% of the weighted average of the **three highest rates** of the last three months, with a tolerance of three percentage points [@in706, section 2.6.2]. If the best three average 75%, the minimum is 60%. If they improve to 90%, it rises to 72%, without anyone rewriting the rule.

A relative target solves a problem the regulator has: it does not know in advance what rate is possible. The best ones show it. It brings two risks. A bank can slip in the ranking without slipping in service, and the report needs to separate the two. And the number can be improved by a bad route: a shorter authorisation screen converts more, and may do so because the person did not understand what they authorised. High conversion with high regret is a warning. The journey itself, with stages and satisfaction, belongs to [aula:canaldigital].

## A dispute is a chain of clocks, and almost none of them is the person's
The time limits listed in the first pass have different owners. Set beside the indicators that watch them, they look like this [@bcbtempos, p. 14-18; @guiamed, p. 14-16]:

| Stage | Who is running | Limit | How it is measured |
|---|---|---|---|
| From the complaint to opening the request | payer's bank | 30 minutes | 95% of cases |
| Holding whatever money is still there | recipient's bank | immediate | no percentile of its own in the manual |
| Analysing the notice | recipient's bank | 7 days | 95% of cases |
| Starting the return | payer's bank | 72 hours | limit in the guide |
| Returning | each bank holding blocked money | 6 hours | 99% of cases |

Add up the limits: half an hour, seven days, three days and six hours. That is ten days, six hours and thirty minutes between complaining and receiving, if everyone uses the full allowance. That sum does not appear as an indicator on the manual's lists. Each link is watched. The length of time the person lives through, from the scam to the answer, is not.

The stage that decides everything is the shortest. Money tends to leave the receiving account quickly, and the hold reaches only the balance that stayed. That is why the guide recommends opening the request within ten minutes of the end of the call, although the indicator accepts thirty [@guiamed, p. 14]. A serious report shows the distribution of that first time, and not only the sentence "95% within 30 minutes".

# quebre
## In October 2025, the acceptance rate fell from 24% to 11% in one month
The fault in the first pass was a criterion invented in-house. There is a subtler fault: the criterion is official, the sum is right, and what is being counted has changed.

The central bank publishes, month by month, the Pix payments disputed as fraud [@dadosmed]. We downloaded the 46 months from January 2023 to October 2026, on 28 December 2026. Four rows tell the story:

| Month | Pix payments disputed | Accepted | Acceptance rate | Accepted per 100,000 Pix |
|---|---|---|---|---|
| January 2023 | 208,924 | 140,713 | 67.4% | 6.4 |
| September 2025 | 1,243,163 | 298,706 | 24.0% | 4.9 |
| October 2025 | 3,455,707 | 367,824 | 10.6% | 5.7 |
| October 2026 | 4,072,500 | 350,094 | 8.6% | 4.8 |

From September to October 2025, requests were multiplied by 2.8. Acceptances rose by 23%. The rate fell by more than half.

```svg alt="Line of the acceptance rate from January 2023 to October 2026: it descends from 67 to 24 per cent by September 2025 and drops to 11 per cent in October 2025, where there is a vertical line with the text button in the app; afterwards it stays between 7 and 11 per cent" legenda="Each point is a month. The vertical line marks October 2025, when disputing through the app became mandatory. Before and after it, the rate measures different populations of requests."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M46 210.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="215.0" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><path d="M46 162.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="167.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><path d="M46 114.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="119.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><path d="M46 66.0H392" stroke="#26303d" stroke-width="1.5"/><text x="40" y="71.0" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><path d="M46.0 48.4L53.5 49.1L61.0 50.1L68.5 51.8L76.0 41.3L83.5 68.8L91.0 72.9L98.5 76.3L106.0 82.8L113.5 87.3L121.0 96.5L128.5 100.3L136.0 105.4L143.5 109.4L151.0 107.5L158.5 108.2L166.0 111.2L173.5 111.8L181.0 101.7L188.5 101.6L196.0 110.7L203.5 116.0L211.0 126.2L218.5 142.0L226.0 143.9L233.5 133.2L241.0 142.7L248.5 145.9L256.0 155.5L263.5 154.0L271.0 151.1L278.5 154.5L286.0 152.3L293.5 184.5L301.0 190.3L308.5 189.5L316.0 189.0L323.5 186.0L331.0 184.7L338.5 187.1L346.0 187.3L353.5 186.7L361.0 187.5L368.5 190.2L376.0 192.4L383.5 189.4" fill="none" stroke="#34d399" stroke-width="3"/><path d="M289.8 30V210" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="283.75" y="46" font-size="15" text-anchor="end" fill="#facc15">button in the app</text><text x="282.0" y="142.333032755962" font-size="15" text-anchor="end" fill="#e6edf3">24%</text><text x="301.5" y="174.4545009168891" font-size="15" text-anchor="start" fill="#e6edf3">11%</text><text x="46.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2023</text><text x="136.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2024</text><text x="226.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2025</text><text x="316.0" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">2026</text></svg>
```

What happened that month is documented. On 1 October 2025, apps gained a button for disputing a payment [@forumpix2026, p. 40; @gestaopix2025, p. 10]. Before that, the person had to speak to customer service, and customer service filtered. Afterwards, the request went straight out. A year later, the central bank itself presented the findings of a consultation with 20 institutions and the security group: the journey needed to separate fraud from non-fraud more clearly, explain more when the request is opened and create a pause in proportion to the risk, above all for small amounts and for requests made straight after the payment [@forumpix2026, p. 40]. The new version of the requirements applies from March 2027 [@forumpix2026, p. 5].

Our reading, which is the lesson's, joins the two. Such an uneven jump between requests and acceptances is what you would expect when the door gets wider. It is not proof. A study that wanted to prove it would compare institutions that already had the button with those that did not yet have it.

What the series allows you to say, and what it does not:

- It **does** allow you to say that the system receives many more requests and accepts roughly the same number.
- It does **not** allow you to say that banks became harsher. The number accepted per 100,000 transactions hardly changed.
- It does **not** allow you to say that people began to lie. A request outside the scope may be an honest one that had nowhere else to go.
- It does **not** allow you to compare 2024 with 2026 without mentioning the change.

::: limite Another change in the same period
The return mechanism gained a new version, which traces the money across several accounts. It could be used from 23 November 2025 and became mandatory on 2 February 2026, with penalties waived until 10 May [@voto7]. In the new version, a single request can generate notices to several banks [@guiamed, p. 15]. The data documentation says that the total counts transactions [@dicmed], and does not make clear whether the onward transfers of the money, reached by the new tracing, are part of it. It is one more reason not to read the series as a continuous line. The October jump came before this change.
:::

## Of every R\$ 100 in accepted disputes, where the money ended up
The acceptance rate is the bank's question. The person's question is another: did the money come back? The same dataset answers, and here the denominator becomes the **value of accepted disputes**. In October 2026 that was R\$ 775.4 million. The sum closes to the cent with the published parts [@dadosmed].

| Destination | R\$ million | Of every R\$ 100 |
|---|---|---|
| Returned in full | 50.9 | 6.57 |
| Returned in part | 37.3 | 4.81 |
| What was missing from partial returns | 230.4 | 29.71 |
| Not returned, account empty | 299.8 | 38.67 |
| Not returned, account closed | 15.1 | 1.94 |
| Not returned, other reasons | 141.9 | 18.30 |

R\$ 11.38 of every R\$ 100 came back. The largest share, adding the empty accounts to what was missing from partial returns, is money that had already gone when someone tried to hold it.

```svg alt="A bar of one hundred reais divided up: 11 returned, 30 missing from partial returns, 39 in empty accounts, 2 in closed accounts and 18 for other reasons" legenda="The whole bar is R$ 100 in disputes accepted in October 2026. Only the first part went back to those who lost it. The second and third are money that left before the hold."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="14.0" y="16" width="40.3" height="46" fill="#1f7a57"/><rect x="56.3" y="16" width="108.5" height="46" fill="#7a5a12"/><rect x="166.9" y="16" width="141.9" height="46" fill="#9f3a40"/><rect x="310.7" y="16" width="5.2" height="46" fill="#64748b"/><rect x="317.9" y="16" width="66.1" height="46" fill="#54407a"/><rect x="14" y="80" width="18" height="18" rx="3" fill="#1f7a57"/><text x="42" y="94" font-size="16" text-anchor="start" fill="#e6edf3">returned</text><text x="386" y="94" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 11.38</text><rect x="14" y="108" width="18" height="18" rx="3" fill="#7a5a12"/><text x="42" y="122" font-size="16" text-anchor="start" fill="#e6edf3">short on part returns</text><text x="386" y="122" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 29.71</text><rect x="14" y="136" width="18" height="18" rx="3" fill="#9f3a40"/><text x="42" y="150" font-size="16" text-anchor="start" fill="#e6edf3">account empty</text><text x="386" y="150" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 38.67</text><rect x="14" y="164" width="18" height="18" rx="3" fill="#64748b"/><text x="42" y="178" font-size="16" text-anchor="start" fill="#e6edf3">account closed</text><text x="386" y="178" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 1.94</text><rect x="14" y="192" width="18" height="18" rx="3" fill="#54407a"/><text x="42" y="206" font-size="16" text-anchor="start" fill="#e6edf3">other reasons</text><text x="386" y="206" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">R$ 18.30</text></svg>
```

Now look at the name of the field the central bank publishes: "percentage returned", 11.38%. It is a correct and incomplete number. It does not count those who never complained, nor the value of the refused requests, which the dataset does not report. A headline that says "of every R\$ 100 lost to scams, R\$ 11 comes back" swaps the denominator without warning. The right version is "of every R\$ 100 in **accepted** disputes".

Over twelve months, the reading improves a little. From October 2024 to September 2025, 8.8% of the accepted value came back. From October 2025 to September 2026, 12.0%. Both sums are ours, from the published data. The acceptance rate fell and the recovery rate rose over the same period. Whoever shows only one of the two tells half the story, and chooses which half.

## The United Kingdom returns 89%, and a direct comparison misleads
The British payments regulator publishes a similar dashboard. Between October 2024 and June 2026, 89% of the value lost to transfer scams **within the scope of the rule** was reimbursed. Of 528,400 claims, 362,300 were in scope. And 82% of cases were closed within five business days [@psr2026].

The temptation is to write "there, 89%; here, 11%". The two numbers measure different mechanisms:

| Question | Brazil, return mechanism | United Kingdom, mandatory reimbursement |
|---|---|---|
| Where does the money come from? | the account that received it, up to whatever balance is there | the payment firms |
| What does the number measure? | how much could be recovered | how much the rule ordered to be paid and was paid |
| Who bears the loss that is left? | the person, unless there is another route | in general, the firms |
| What does a bank gain by preventing? | fewer notices and fewer penalties | less money leaving its own till |

The British percentage is high because the rule moved the loss. The Brazilian one is low because the mechanism reaches only what stayed in the account. Jo Braithwaite analysed the British rule and finds it valuable, with the reservation that its coverage is problematic given the breadth of the threat and that a more joined-up response is missing [@braithwaite2024].

Which is better? It depends on what you want. Mandatory reimbursement protects the victim and gives the bank a financial reason to prevent. It also makes the service dearer for everyone and may attract false claims. In Brazil, the choice would belong to the regulator and the legislature, and an indicator does not make it. What the indicator can do is not hide that a choice exists.

A person who did not recover money through the mechanism has other routes, such as the bank's ombudsman, the consumer protection bodies and the courts. The guide deals with returns between institutions, and does not exhaust anyone's rights. For a real case, seek a public defender or a lawyer.

## The same policy is worth 92% or 65%, depending on the denominator
The British case shows the seven clauses at work outside the bank. The regulator hired the consultancy Frontier Economics to evaluate the policy, and the report came out in July 2026 [@frontier2026]. Compare three serious readings of the same subject:

| Source | What goes in the denominator | What it finds |
|---|---|---|
| Regulator's dashboard, second quarter of 2026 | value of claims **within** the rule | 92% reimbursed |
| Frontier's evaluation, first year | value of **all** scams of this kind on the system | from 54% to 65% |
| Frontier's evaluation, by institution | the same, firm by firm | from 21% to 94% |

None of them is wrong. The first answers whether firms follow the rule. The second answers how much of the loss goes back to people. The third shows that the average hides opposite experiences, and the authors warn that part of the variation comes from the way each firm records its cases [@frontier2026, p. 10].

The clause about time separates the sources too. Frontier counts by the date the scam happened, and the banks' trade association by the date the case was closed. The two trends came out opposite, as [aula:bancocanais] shows; that lesson also discusses what the rule caused.

## The data dictionary answers two questions and leaves one formula in doubt
And the Brazilian series: what does it count, and on which date? The dataset's page does not say. The technical documentation does [@dicmed]. The number of disputes counts **Pix transactions**, and not people or requests. The month is the one in which the **infringement notice was created**, and not the month of the scam. Someone caught in July who complained in September is in September.

The same reading brings two surprises. The value returned does **not** include the partial returns that the rule foresees for later, if the receiving account has money again. So the 11.38% is a floor. And the formula written for "accepted disputes per 100,000" tells you to divide the **disputed** ones. We redid the sum for October 2026 with the 7,367 million transactions settled in the SPI. With the accepted ones it gives 4.752, the published value. With the disputed ones it would give 55.3. The published value matches the name of the indicator, and the written formula does not. The most likely reading, which is this lesson's own, is a drafting slip in the document consulted on 28 December 2026. If your decision depends on that number, ask the Central Bank of Brazil.

The finding is small and teaches a habit. Read the definition and redo one line. A definition nobody recalculates can stay wrong for years without anyone noticing.

## A time indicator rewards a fast answer, right or wrong
The dispute indicators on pages 14 and 15 of the manual have something in common: they all measure **time**. None measures whether the analysis was right. A bank that refuses everything in two days meets the seven-day limit with room to spare.

That does not mean banks do so. It means the indicator would not notice. The central bank shows that it knows about the problem. It is working on minimum criteria to define "well-founded suspicion of fraud", and acknowledges that today they are left to each institution, which leads to different behaviour [@gestaopix2025, p. 25]. In November 2026, those criteria were still on the list of actions for 2027 [@forumpix2026, p. 28].

Until the rule arrives, a bank can measure accuracy on its own account. Draw 100 refusals at random every month. Give the cases to two people who took no part in the decision, without showing them the result. Count how many times they disagree with the bank. Twenty disagreements in a hundred would give a 95% interval of roughly 13% to 29%, wide, and enough to decide whether the subject deserves a room. The trade between stopping fraud and inconveniencing honest people is in [aula:bancocanais].

## A fine knows the size of the bank, and still weighs more on the small one
The indicator's seventh clause is the consequence. The 2025 Penalties Manual sets a base value of R\$ 50,000 to R\$ 100,000 for those who breach service level agreements, multiplied by a factor that grows with the institution's assets [@res507, art. 18 and annex II]. The table shows the largest possible base value in five of the seven bands, before increases and reductions, compared with the assets at the top of the band. The sums are ours.

| Total assets | Factor | Maximum base value | Weight at the top of the band |
|---|---|---|---|
| up to R\$ 10 million | 1 | R\$ 100,000 | 1% of assets |
| R\$ 100 million to R\$ 1 billion | 3 | R\$ 300,000 | 0.03% |
| R\$ 10 billion to R\$ 100 billion | 10 | R\$ 1 million | 0.001% |
| R\$ 100 billion to R\$ 1 trillion | 100 | R\$ 10 million | 0.001% |
| above R\$ 1 trillion | 500 | R\$ 50 million | less than 0.005% |

The factor exists so that the fine is not small change for the large. Even with it, the relative weight is far greater for the small. For an enormous bank, paying could cost less than keeping a second environment. So the fine alone does not explain why large banks look after availability. Customers who leave, the publication of the decision and the possibility of heavier penalties weigh too.

For anyone writing the investment case, one piece of advice follows: do not justify availability by the fine. The sum tends to come out wrong, and it teaches the board that non-compliance is an option with a price. The strong argument lies in the column about people and in the business's own cost per hour of downtime.

## A target with a threshold changes what people do, and not always for the worse
Gwyn Bevan and Christopher Hood examined the targets of the English public health service in the 2000s. For them, governing by targets assumes that the part measured stands for the whole, and that neither measurement problems nor gaming matter. They test that assumption against reported successes, measurement problems and cases of gaming [@bevan2006].

The story does not end there. Jonathan Gruber, Thomas Hoe and George Stoye studied the English target of treating people in emergency departments within four hours. It distorted decisions: there was more treatment and there were more admissions. It also cut 21 minutes from the time of the patients affected and, in their estimate, reduced mortality by 14%. They conclude that constraining doctors can save lives cost-effectively, despite the distortion [@gruber2023].

Both studies are about hospitals, and we read only the abstracts. What carries over to the bank is the shape of the question. "Did the target cause distortion?" is the wrong question, because almost every target does. The useful one is "does what improved for users outweigh what was distorted?". To answer it you must measure both. Ways of predicting the distortion are in [aula:goodhart].

## Those who write down their own time
Mogul and Wilkes draw an uncomfortable conclusion from the relationship between customer and provider: customers should not trust providers to say whether they are meeting their own targets, and should prefer measures they can check by themselves [@mogul2019, p. 3]. In Pix, the availability index is worked out by the participant. The central bank can ask for explanations and compare with what it sees [@bcbtempos, p. 19-20].

Europe chose another remedy for banks' open interfaces: publication. Every quarter, institutions must put on their own website the availability and performance statistics of the dedicated interface and, alongside, those of the interface their own customers use [@eba2023]. The side-by-side comparison is ingenious. If the bank's app works and the door for competitors fails, the difference shows.

In Brazil, there are signs that Open Finance monitoring was born of a real problem. In a dissertation at the Federal University of Ceará, Eduardo Melo interviewed 25 professionals from one of the country's five largest banks. He records that in 2022 the regulator itself justified changing the rule by saying that the provisional structure had not been effective in monitoring and curbing breaches [@melo2023, p. 52]. Among the technical advisers he heard, 17% said that some institutions were not making enough effort to transmit data in the standard format [@melo2023, p. 72]. These are one bank's perceptions of the others, and should be read as such. The rule in force in 2026 provides for a non-compliance report within five business days, an adjustment plan if the problem recurs within three periods and notice to the central bank if it returns after the plan [@in706].

We looked for the Pix availability index by institution on the central bank pages and open data we consulted. We did not find it in this search. The SPI's index, which is the central bank's own, is there, month by month and event by event.

## Who does not appear in any of these numbers
**Those who did not complain.** Ricardo Resende do Nascimento studied police records of the so-called Pix scam in the Federal District, from 2020 to 2023. There were 23,205 in 2023, or 43% of recorded frauds of that class [@nascimento2025, p. 27]. He warns that the number understates the problem, because it counts only those who went to the police [@nascimento2025, p. 33-34]. The study found more victims among people with more schooling. As people with more schooling may also be likelier to report, the association deserves caution.

**Those who received honest money and had their account held.** The hold reaches the good-faith seller until someone looks at the case. In October 2026, banks held 2.43 million suspicious Pix payments as a precaution. They released 1.35 million and returned 1.08 million [@dadosmed]. More than half of the held transactions, then, went on their way after a wait that can last 72 hours [@gestaopix2025, p. 11]. For someone who sells by day to eat at night, that wait is a measure missing from the dashboard.

**Those who gave up before trying.** A person who saw Pix fail last week and went back to carrying cash generates no error, no dispute and no request. To every index in this lesson, that person is well served.

# agora
## Four exercises in reading and arithmetic
All the cases are fictional. Work them out on paper before opening the solution.

::: exercicio 1. The allowance in a 31-day month
How many hours of downtime fit within the monthly availability target of each Pix category, in a 31-day month? What happens to the allowance in February?
:::

::: solucao
There are $31 \times 24 = 744$ hours. Category A allows 0.5%, or 3.72 hours. B, 1.0%, or 7.44. C, 1.5%, or 11.16. D, 5.0%, or 37.2.

A 28-day February has 672 hours, and category A's allowance falls to 3.36. The same 3.5-hour outage meets the target in March and misses it in February. An allowance written in hours on the dashboard has to change with the month.
:::

::: exercicio 2. The month that carries the past
A fictional country's SPI uses the three-month rule, with a 99.9% target and 30-day months. There were 100 minutes of downtime in January and none in February. How many minutes fit in March? And in April, if March closes at zero?
:::

::: solucao
Three months have $90 \times 1440 = 129{,}600$ minutes, and 0.1% of that is 129.6. January has already used 100. In March, the window still contains January: 29.6 minutes fit. In April, January has left. With February and March at zero, 129.6 fit.

The exercise shows the disciplining side of a long window. The month after a disaster has little allowance, and that is precisely when the team wants to make changes to fix the cause.
:::

::: exercicio 3. The general index of a category B bank
In the month, the bank failed on availability, which had also failed the month before. It also failed, for the first time, on the 99th percentile of the payer's experience. And it failed on two level 2 indicators, one of them a repeat. Work out the month's IGA and compare it with the 86% reference. Assume that all 29 indicators apply.
:::

::: solucao
At level 1, it met 9 of 11: 18 points. At level 2, 16 of 18: 16 points. That is 34 of 40, or 85%. The discount is 1 point for the repeated level 1 failure and 0.5 for the repeated level 2 one. The month's IGA is 83.5%, below 86%.

The formal comparison is made with the quarter's index, and not the month's. A month at 83.5% followed by two at 95% averages 91.2%, above the reference. The monthly number works as a warning, and the manual describes it as monitoring.
:::

::: exercicio 4. How many days at the limit fit in 90
An Open Finance endpoint had $x$ days with availability of exactly 95% and the rest at 100%. What is the largest $x$ that still meets the 99.5% average over 90 days? Then find a case that meets the daily target every day and misses the long one without a single day below 99%.
:::

::: solucao
The average is $100 - 5x/90$. For it to be at least 99.5, you need $5x/90 \le 0.5$, or $x \le 9$. With 9 days, the average is exactly 99.5%. With 10, it falls to 99.44%.

For the second part, take 90 days all at 99.4%. No day is alarming, all of them clear 95% with room to spare, and the long average is 99.4%. That is 8.6 minutes a day. The wear is invisible to the daily alarm, and that is why the long target exists.
:::

## Two exercises in analysis
::: exercicio 5. The rate that falls while a part rises
Before the button in the app, a bank received 1,000 disputes a month, all through customer service, and accepted 300. Afterwards, it receives 800 through customer service and accepts 260. Through the button come 3,200, and it accepts 160. The director asks: "Have we become worse at recognising victims?". Answer with numbers and say which data are missing.
:::

::: solucao
The overall rate fell from 30% to $420/4000 = 10.5\%$. Through customer service, it rose from 30% to 32.5%. The button has a rate of 5% and accounts for 80% of requests. The fall comes from the mix.

Separate the effects. Had the 800 from customer service kept the 30%, there would be 240 acceptances, and there were 260. The bank now recognises 420 cases, against 300. In number of people helped, it improved.

The answer is not complete yet. Perhaps the clearest cases stayed with customer service and the confused ones went to the button, in which case the rise from 30% to 32.5% is also the mix. And the button's 3,040 refusals may contain victims who could not explain the scam on one screen. What is missing is a sample of refusals reviewed by another team, in both channels. Without it, the honest sentence is: "we accept more people and do not know how many victims we refused". This family of problems is in [aula:taxabase].
:::

::: exercicio 6. Prove when excluding the SPI can hurt the bank
The participant's index is $hf/hp$. Suppose SPI failures can be excluded in two ways. In way 1, the SPI's hours count as operation. In way 2, they leave both numerator and denominator. Let $H$ be the month's total hours, $b$ the bank's hours down and $s$ the SPI's, with no overlap. Which of the two gives the higher index? Which did the first pass use?
:::

::: solucao
In way 1, the index is $(H - b)/H = 1 - b/H$. In way 2, it is $(H - s - b)/(H - s) = 1 - b/(H - s)$. As $H - s < H$ when $s > 0$, the fraction $b/(H-s)$ is greater than or equal to $b/H$. Way 1 gives a higher or equal index, with equality when $b = 0$ or $s = 0$.

The first pass used way 1: $717.5/720 = 99.65\%$. By way 2 it would be $716/718.5$, which also gives 99.65% to two places. The gap grows with $s$: with 100 hours of SPI downtime, 3.3 hours of the bank's give 99.54% one way and 99.47% the other. The manual says that SPI unavailability must not be considered in the calculation, and defines $hp$ as the hours in which the service should be open, every day, all day. We read that as way 1. It is the lesson's reading, and the choice has to be written into your criterion.
:::

## Qualifying case: 70 minutes that decide the quarter
The month has 30 days. Banco Alameda, fictional and in category A, reaches month end with 2.9 hours of confirmed downtime. One incident on the 27th, involving the technology provider, is still to be decided. The sources disagree:

- The bank's monitor, which tests the app from outside every minute, records failure from 14:00 to 15:10.
- The provider states, in a signed report, that the failure ran from 14:00 to 14:40.
- The central bank recorded instability in the SPI from 14:20 to 14:50.
- Customer service took 1,900 calls between 14:05 and 15:30. The average for that slot is 210.
- The provider's manager recalls that the contract grants a discount if the outage exceeds one hour.
- Availability already failed in the two previous months.

**Task.** Write the opinion for the board: how much time goes into the sum, on what grounds, what the index is, what is reported to the regulator and what changes in the process.

::: solucao Annotated, with three defensible answers
**The allowance.** It is 3.6 hours, and 2.9 have been used. That leaves 0.7 hours, or 42 minutes.

**Reading A, the person as the measure.** The service was down for users for 70 minutes. During the SPI's instability, the service was already down because of the provider, so the failure did not arise from the SPI. Seventy minutes go in. The total is 4.07 hours, and the index 99.44%. Target missed.

**Reading B, the literal exclusion.** The manual excludes unavailability that arises from instability in the SPI. From 14:20 to 14:50, a Pix would not have gone through even with a perfect bank. Thirty minutes come out and 40 go in. The total is 3.57 hours, and the index 99.50%. Target met, by 2 minutes.

**Reading C, cause by stretch.** From 14:00 to 14:20, only the provider failed: 20 minutes go in. From 14:20 to 14:40, both failed. From 14:40 to 14:50, the provider says it was back, and the remaining failure would be the SPI's: 10 come out. From 14:50 to 15:10, the monitor sees a failure and nobody explains it: 20 go in, because what has no proven cause stays in the sum. The stretch with both is the disputed point. Counted, it gives 60 minutes and 99.46%. Excluded, it gives 40 minutes and 99.50%.

**What a good answer does.** It chooses one reading and shows the others. It notes that reading B depends on instability and downtime being the same thing, which needs proof: what share of requests was the SPI refusing? It is wary of the coincidence between the provider's report and the contract's one-hour limit, without accusing anyone, and asks for the raw logs. It uses the calls as a sign that people felt the failure after 14:40. It reports the criterion to the regulator along with the number. And it sees that the gap between 99.44% and 99.50% is small for users and large for the bank, which is a reason for the decision not to be taken by those who gain from it.

**Our recommendation** is reading A, with an explanatory note about the SPI. Availability has been failing for two months. Rescuing the third with a 2-minute argument postpones the conversation the bank needs to have with its provider. Someone who chooses B with the SPI logs in hand is on defensible ground too.
:::

**Marking criteria**, out of ten points:

| Criterion | Points |
|---|---|
| Works out the remaining allowance and the indices without error | 2 |
| Separates overlap from cause, and deals with the unproven cause | 2 |
| Cites the instruction in the manual that supports each exclusion | 2 |
| Points out the conflict of interest in the provider's report and asks for the raw data | 1 |
| Says what people lived through, beyond the index | 1 |
| Proposes a process change: a single clock, evidence at the time, a written criterion | 1 |
| States the uncertainty and does not hide the opposing reading | 1 |

## The month-end sheet, filled in
This template brings the seven clauses together and fits on one page. The data are Banco Alameda's for the month in the first pass.

| Field | Filled in |
|---|---|
| Indicator and question | Pix availability. Did we meet the month's obligation? |
| Rule and version | Pix Timing Manual, version 7.0, section 4.3. Read on 28 December 2026 |
| Period and base | 30-day month, 720 hours, no deduction for maintenance |
| Included | Day 8, 2.5 hours, new version of the app. Evidence: monitor log |
| Left out, and under which instruction | Day 21, 1.5 hours, SPI failure, instruction "d". Evidence: central bank notice and the note at 14:10 |
| Criterion for "down" | More than 20% of payments failing for 1 minute. Internal criterion, approved in January |
| Result | 99.65%, target 99.5%, 1.1 hours to spare |
| What people lived through | 4 hours without Pix. Attempts lost, estimated from the profile of the same weekday |
| Effect on the general index | No level 1 failure on this indicator, no repeat |
| Who worked it out and who reviewed it | Rute worked it out. Sueli reviewed it. Neither receives a bonus for this number |

The 20% for one minute is invented for the example. The bank has to choose its own criterion and defend it.

## A research project that fits in one semester
**Question.** Did the creation of the dispute button change the number of victims who recover money, or only the number of requests?

**Data.** The central bank's public monthly series, from January 2023 onwards [@dadosmed], with requests, acceptances, values and returns.

**Method.** An interrupted time series, with the break in October 2025. The main outcome is the value returned per 100,000 transactions, and not the acceptance rate, which changes by construction. Estimate the level and the slope before and after, with an error term that allows neighbouring months to resemble each other. Repeat with the break in a false month, such as April 2025. If the effect appears there too, distrust the method.

**Threats.** There are 33 months before and fewer than 15 after. The new version of the mechanism came in soon afterwards and may account for part of the effect. The series covers the whole country, with no comparison group. The end of the year has more shopping and more scams.

**What would strengthen it.** Data by institution, obtained through a freedom of information request or an agreement, comparing those that already had the button before the obligation with those that did not.

# lembrar
## What is in dispute
**Measuring the hour or measuring the person.** The index by hours can be audited, is cheap and treats every hour alike. The per-person measure, defended by Hauer and colleagues, represents users better, and they report that it took about a year to deploy it in their own services [@hauer2020, p. 555]. The argument for the current index is strong when you have hundreds of institutions to oversee. The argument for the other measure is strong when you are deciding what to repair. This lesson's position is to use both, each in its own conversation.

**Publishing by institution or keeping it back.** Europe publishes interface statistics bank by bank [@eba2023]. Publishing helps people choose and creates pressure. It also creates an incentive to define "down" generously. The British evaluation cools expectations on both sides: the scam data published bank by bank served internal comparison more than it moved investment, and no clear sign appeared of customers switching banks because of it [@frontier2026, p. 31]. A middle way is to publish, together, each bank's criterion and the exclusions it made.

**Recovering or reimbursing.** Brazil's low return figure follows from a mechanism that reaches only the remaining balance. Better tracing, as in the new version, tries to recover more. Reimbursing changes who pays. They are different policies, and both can fail: the first by arriving late, the second by weakening care or making the service dearer. On the British dashboard, 3% of claims were rejected because the customer had not taken enough care, and the regulator sees no sign that people have become less cautious [@psr2026]. The commissioned evaluation found no evidence of less caution either, and adds that only 24% of people knew the policy existed [@frontier2026, p. 40]. Those who do not know about a protection cannot have grown careless because of it. The real test will come if awareness grows.

## Open problems, with a way into each
::: aberto What is a "well-founded suspicion of fraud"?
The central bank states that the criteria are left to each institution today and that this leads to different behaviour [@gestaopix2025, p. 25]. **How to investigate:** hand the same 200 cases to analysts at several institutions and measure agreement. **Data:** real cases with identities removed. **Threat:** those who agree to take part may be those who already analyse better. **What would change the conclusion:** high agreement would show that the problem is one of incentives, and not of definition.
:::

::: aberto How many refused requests are victims without evidence?
No public data we read allow you to separate the out-of-scope request from the victim who could not explain. **How to investigate:** review a sample of refusals blind, and follow those that came back through the courts. **Threat:** people who go to court differ from people who give up.
:::

::: aberto Does a Pix failure change what people carry in their wallets?
Recent models treat trust as part of adoption. João Pedro Malim Franco and Márcio Laurini propose a technology reliability premium and estimate it with Pix data; the premium falls as use spreads [@malim2026]. It is a discussion paper, and we read the abstract. **How to investigate:** compare cash withdrawals in cities more and less affected by a regional failure. **Threat:** the failure may coincide with other local problems, such as a power cut.
:::

## What would change this lesson's conclusions
- A new version of the manual that defined, for the participant, the percentage of errors that amounts to unavailability. The section "Line by line" would lose its silence.
- Publication of the index by institution, which would let us check for a suspicious cluster right above 99.5%.
- A note from the central bank saying whether the transfers reached by the new tracing are part of the total of disputes. The reading of the series in 2026 could change.

## Six questions for Monday
1. Which version of the manual produced the last number we presented?
2. What was left out of the sum this month, under which instruction, and where is the evidence?
3. Was our criterion for "down" written before or after the first incident of the year?
4. Which indicator has been failing for more than a month, hidden by a good general index?
5. How many people tried and could not, and at what time?
6. Of a hundred refused disputes drawn at random, how many would someone else have accepted?

## When this tool does not help
The regulated index is no use for comparing banks with different criteria, for assessing the on-call team or for deciding whether a particular case deserves a return. Nor can it tell you that a service is good. It answers whether an obligation was met, under one definition, in one period. It is a narrow question, and answering it properly is worth a great deal.
