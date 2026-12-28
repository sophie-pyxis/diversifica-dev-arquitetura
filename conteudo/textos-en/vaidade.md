# ideia
## Vanity lives in the relation between the number and the person looking
In the first pass, Selma asked the question that took Raul's dashboard apart: "what did you do differently the last time it went up?" Notice what she did **not** say. She did not say the total was wrong. It was right to the last unit.

The name "vanity metric" tends to land on the number, as if it were a manufacturing fault. That leads to ready-made lists: likes are vanity, revenue is not. The list fails at the first hard case. Total sign-ups do not tell Raul whether the campaign worked. For the person who rents the server that stores those sign-ups, the same total settles next month's order.

::: definicao Vanity metric, in this lesson
A number is vanity **for a person, over a period**, when two things happen together: no plausible value of it would change what that person does, and seeing it rise pleases them. Without the first condition, it is an instrument. Without the second, it is a number sitting still.
:::

The definition has two consequences. The question becomes "vanity for whom?", and that lets you take the number off one screen without wiping it from another. And the word stops being an insult. Whoever built the totals dashboard may have done good work for a question that has since ended.

## The name was born in young companies and changed meaning on social media
The expression was made popular by Eric Ries, who writes about start-ups. In a 2009 piece he chose his favourite example: hits, the count of files served by a website. The number counts a technical process, and not people. It is gross, and not per customer. Hardly anybody understands what goes into it. And it does not say what caused it [@ries2009].

The most interesting argument in the piece comes later, and is hardly ever repeated. When the number goes up, each department credits whatever it was doing that week. When it goes down, somebody else is to blame. In time each team lives in a reality of its own, and talking about what to do next becomes impossible [@ries2009]. This is an account of experience, with no measurement. It describes a harm the screen does not show: a number with no known cause serves as proof for **every** story at once.

Richard Rogers, who studies digital media in Amsterdam, took the word somewhere else in 2018. He acknowledges its origin in business and adds that the term also captures the pull of numbers that say how well each of us is doing online, and the vain act of showing them. That leads to a question Ries did not ask: does the number measure the behaviour or prompt it? An influence score invites a person to go on performing for the score [@rogers2018, p. 450, 453].

| | Ries (2009) | Rogers (2018) |
|---|---|---|
| Where the problem lies | The number points to neither cause nor action | The number feeds the display of oneself |
| Who is harmed | The team that has to choose | The public issue that disappears behind the score |
| What to put in its place | Numbers tied to an action that can be tested | Measures of concern, commitment and position around a cause |
| What the definition misses | Legitimate uses that are not decisions | The case where nobody is showing off, and the number is only old |

In this lesson the cutting rule comes from Ries: the decision. The warning comes from Rogers: if Raul opens every meeting with the total, the total is already teaching the company to love sign-ups.

## A total does not lose information; it hides the movement
There is a hasty explanation for what is wrong with running totals: "they throw information away". The arithmetic says otherwise.

Call $n_t$ the new sign-ups in month $t$ and $T_t$ the total. Then

$$ T_t = n_1 + n_2 + \dots + n_t \qquad\text{and}\qquad n_t = T_t - T_{t-1} $$

Anyone who has the whole series of totals can recover each month by subtraction. The two series carry the same information. What changes is what the **eye** receives.

::: teorema The total rises even when activity does not grow
Suppose $n$ people join every month, always the same number, and that each month a fraction $c$ of the active ones leaves, with $0 < c < 1$. Total sign-ups grow without limit. The number of active people never goes above $n/c$.
:::

::: demonstracao
The total after $t$ months is $T_t = nt$, which grows without limit. Let $A_t$ be the number of active people once the month's departures and arrivals are counted, with $A_0 = 0$ and $A_t = (1-c)A_{t-1} + n$. If $A_{t-1} \le n/c$, then $A_t \le (1-c)\,n/c + n = n/c$. Since $A_0 = 0 \le n/c$, the inequality holds for every $t$, by induction. In addition, the distance to the ceiling shrinks each month: $n/c - A_t = (1-c)(n/c - A_{t-1})$. So $A_t$ approaches $n/c$ and settles there.
:::

Put in some numbers, invented. Every month 500 people join, and 20% of the active ones vanish. The ceiling is $500/0.2 = 2{,}500$.

| Month | Total sign-ups | Active people |
|---|---|---|
| 1 | 500 | 500 |
| 6 | 3,000 | 1,845 |
| 12 | 6,000 | 2,328 |
| 24 | 12,000 | 2,488 |
| 36 | 18,000 | 2,499 |

```svg alt="Two lines over 36 months. Total sign-ups climb in a straight line to 18,000. Active people climb at first and level off near 2,500" legenda="Both lines come from the same arrivals: 500 a month. The solid one only adds. The dashed one also loses those who leave. Invented numbers, worked out for the lesson."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M44 34V206H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M53.0 201.6L368.0 46.0" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M53.0 201.6L62.0 198.0L71.0 195.2L80.0 192.9L89.0 191.1L98.0 189.6L107.0 188.4L116.0 187.5L125.0 186.8L134.0 186.2L143.0 185.7L152.0 185.3L161.0 185.0L170.0 184.8L179.0 184.6L188.0 184.4L197.0 184.3L206.0 184.2L215.0 184.1L224.0 184.0L233.0 184.0L242.0 183.9L251.0 183.9L260.0 183.9L269.0 183.9L278.0 183.8L287.0 183.8L296.0 183.8L305.0 183.8L314.0 183.8L323.0 183.8L332.0 183.8L341.0 183.8L350.0 183.8L359.0 183.8L368.0 183.8" stroke="#facc15" stroke-width="4" fill="none" stroke-dasharray="9 5"/><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="5s" repeatCount="indefinite" path="M53.0 201.6L368.0 46.0"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M53.0 201.6L62.0 198.0L71.0 195.2L80.0 192.9L89.0 191.1L98.0 189.6L107.0 188.4L116.0 187.5L125.0 186.8L134.0 186.2L143.0 185.7L152.0 185.3L161.0 185.0L170.0 184.8L179.0 184.6L188.0 184.4L197.0 184.3L206.0 184.2L215.0 184.1L224.0 184.0L233.0 184.0L242.0 183.9L251.0 183.9L260.0 183.9L269.0 183.9L278.0 183.8L287.0 183.8L296.0 183.8L305.0 183.8L314.0 183.8L323.0 183.8L332.0 183.8L341.0 183.8L350.0 183.8L359.0 183.8L368.0 183.8"/></circle><text x="196" y="84" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">total sign-ups</text><text x="372" y="36" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">18,000</text><text x="300" y="170" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">active people</text><text x="376" y="200" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">2,499</text><text x="53" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><text x="152" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="260" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">24</text><text x="368" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">36</text><text x="214" y="249" font-size="15" fill="#a9b7c6" text-anchor="middle">months</text></svg>
```

Between the second year and the third, the chain gained 11 active people and 6,000 sign-ups. The sentence "we grew 50% this year" is true. It describes the company's entire past, added up. Raul's question was about the quarter.

## Good numbers grow old too, and in four ways
So far the problem has looked like a birth defect. Often it is a matter of age. Sandra van Thiel and Frans Leeuw call a weak link between an indicator and the performance it was meant to show the performance paradox. The cause they point to is wear: over time, indicators lose the power to tell good from bad. They sort the wear into four processes, taken from a 1994 work by Marshall Meyer and Vipin Gupta that we did not open [@thiel2002, p. 271].

The article is theoretical, with examples from the public sector in several countries. The last column belongs to this lesson: each kind of wear asks for a different ending.

| Process | What happened | How it looks on the dashboard | Ending |
|---|---|---|---|
| Real learning | Everyone became good at it | A flat line near 100% | Retire it with a party and watch by sample |
| Crooked learning | People learned what the number looks at | Splendid number, same complaints | Change the measure; see [aula:goodhart] |
| Selection | Those doing badly left the group | The average improves and nobody has improved | Compare the same participants |
| Suppression | The difference exists, and nobody wants to talk about it | Everyone "within expectations" | Keep it, and change the meeting |

The first case is the finest and the least remembered. A number may deserve retirement **because it worked**. The fourth row warns of the opposite: some unused numbers are precisely the ones that make people uncomfortable. Retiring them because "nobody mentions them" finishes the job for those who did not want them mentioned.

## Public archives have been studying this for seventy years
The rule in the first pass says: if there is a decision, the dashboard stays. It is a good first question. It is narrow, and the people who show that best belong to a profession that lives by choosing what to keep.

In 1956 Theodore Schellenberg wrote, for the National Archives of the United States, a bulletin on appraising public records. He separated two values. The **primary** value is what the record has for whoever created it: administering, paying, obeying the law. The **secondary** value is what it will have for other people, long afterwards. The secondary value splits in two: the evidence of how the body worked, and the information about the people and things it dealt with [@schellenberg1956].

The same text refuses the short cut Plínio wanted. No technique turns the decision about value into a mechanical operation, and the only cheap disposal would be to destroy everything [@schellenberg1956].

Translated to the morning of the review, a dashboard may have four reasons to exist, and only the first is a current decision.

| Reason | Question that brings it out | Where it should live |
|---|---|---|
| **Decision** | What do you do differently when it changes? | On the screen of whoever decides |
| **Evidence** | Can anyone demand this of us? Under which law or contract? | Stored, with a term and someone responsible |
| **Memory** | Will anyone want to compare it with today in three years? | Frozen, one copy with a date |
| **Celebration** | Whom does it thank? | On the wall, with the right name |

The map of 2023 decides nothing. It may be memory: which shops existed and why they closed. Memory does not need refreshing every hour. A still copy will do, and the 72 machine hours a month disappear.

## Retiring is five gestures, from the lightest to the final one
The word "delete" bundles very different things together. Pulling them apart takes the fear out of the conversation.

1. **Move aside.** The dashboard exists, and leaves the front page.
2. **Freeze.** It stops refreshing and gets a banner with the date.
3. **Block.** Anyone who tries to open it finds a notice and a way to ask for it back.
4. **Archive.** It leaves the dashboard system. The definition and the last copy are stored.
5. **Delete.** It does not come back.

The first four can be undone, at a rising cost. The fifth cannot. Most of the relief (fewer options on the screen, a lower refresh bill, less doubt about which one is valid) arrives with the first three. So there is no hurry over the fifth, with one exception that the section "Line by line" explains: personal data kept without a purpose.

## What stays with the neighbouring lessons
Finding out whether a dashboard **changed** a recent choice, with a method, is [aula:cincodecisoes]. Choosing a good indicator is [aula:bomkpi]. What people do when the number becomes a target is [aula:goodhart]. The board's page is [aula:execpainel], and measuring the use of a data set is [aula:metricadado]. Here the question comes after all of those: **we already know that this number changes nothing; how does it leave, without taking something that mattered along with it?**

# imagine
## The odometer decides too, only on another day
**Where it is right.** Both dials are true, and only one changes the next few miles. The difference lies in the question of the person driving now.

**Where it misleads.** The scene turns the odometer into an ornament. It settles the oil change, the service and the price when you sell. Anyone who ripped it out as useless would learn this at the garage. It is no help only for the **next half hour**. Many numbers accused of vanity are odometers: they count on another date, for another person.

**What it hides.** The car's dashboard was designed by someone who could put the two side by side. In a twenty-minute meeting, each number on the screen takes time from another. And a car has nobody to clap when the odometer climbs. In a company there is a person who built that dashboard, one who presents it and one who likes what it says about their work. The number leaves faster than the meaning.

# preveja
## Hardly anyone thinks of taking away
Ask ten people to improve a dashboard. You will get ten things to add. Gabrielle Adams and colleagues showed, in eight experiments, that people fail to see the improvement that comes from **removing** something. It happens more when the task does not mention the possibility, when there is only one chance to think and when the mind is busy [@adams2021].

A result quoted this often deserves repeating. Adrien Fillon and colleagues repeated three of the experiments with 477 adults in France, with the plan registered beforehand. They collected 1,155 ideas for adding and 297 for taking away. Reminding people that they could "add or take away" multiplied by 2.5 the odds of at least one idea for removal [@fillon2025].

We read both studies in the abstract. The tasks are laboratory ones, and not the dashboards of a chain of shops. The suggestion that follows costs one sentence on the agenda: instead of "how do we improve the dashboard?", write **"what do we take off the dashboard?"**. Those are two different meetings.

## Silence weighs less than it seems
Plínio sends the notice. Thirty days go by, and nobody replies. What has he learned? It depends on how many of the people who use things tend to answer notices.

Call $p$ the chance, before the notice, that someone needs the dashboard. Call $q$ the chance that this person replies. After the silence, the chance that someone needs it is

$$ \Pr[\text{needed} \mid \text{silence}] = \frac{p(1-q)}{p(1-q) + (1-p)} $$

| Chance before | Replies 30% of the time | Replies 50% | Replies 90% |
|---|---|---|---|
| 5% | 3.6% | 2.6% | 0.5% |
| 20% | 14.9% | 11.1% | 2.4% |
| 50% | 41.2% | 33.3% | 9.1% |

Look at the first column. If only 30% of people read notices, the silence hardly changes what Plínio already thought. An email to a list of four hundred people usually lives in that column. Blocking the dashboard for a few days lives in the third: whoever tries to open it finds out at once. That is why the blocking step exists **between** the notice and the archive.

## Ninety days say a lot about the frequent and almost nothing about the yearly
The rule in the first pass looked at 90 days. What chance does it have of missing a use that exists? Suppose a yearly use on a fixed date, like Selma's accounts, and a review held on any day. The 90-day window catches the use with chance $90/365$. It misses it 75% of the time.

```svg alt="Bars with the chance of missing a yearly use on a fixed date: 92 per cent with 30 days, 75 with 90, 51 with 180 and zero with 365" legenda="The shorter the window, the more Selma's year-end close looks abandoned. Worked out for one use a year, on a fixed date, with the review on any day."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">chance of missing a yearly use</text><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="72.6" width="56" height="133.4" rx="3" fill="#fb8b8b"/><text x="62" y="62.6" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">92%</text><text x="62" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">30</text><rect x="126" y="97.2" width="56" height="108.8" rx="3" fill="#fb8b8b"/><text x="154" y="87.2" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">75%</text><text x="154" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">90</text><rect x="218" y="132.1" width="56" height="74.0" rx="3" fill="#facc15"/><text x="246" y="122.0" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">51%</text><text x="246" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">180</text><rect x="310" y="206.0" width="56" height="3.0" rx="3" fill="#34d399"/><text x="338" y="196.0" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">0%</text><text x="338" y="230" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">365</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">days of records looked at</text></svg>
```

For uses that fall at random, the sum changes little. A use that happens on average once a year stays invisible over 90 days with chance $e^{-90/365} \approx 78\%$. Four times a year, 37%. Twelve, 5%. The window works for finding what is used every month. For the yearly, only a whole year of records will do, or a question to whoever closes the accounts.

## "If nobody has picked it up so far, nobody will"
Libraries have been arguing about this forecast since the 1970s, with loan records instead of clicks. The best-known study followed the books bought in 1969 by the central library of the University of Pittsburgh. By the end of 1975, 40% had never been borrowed, and 14% had gone out only once. For a book that had stood still for six years, the chance of ever going out was worked out as one in fifty. We tell the study through the review published by Maurice Line, who praises it and points out flaws [@line1979, p. 557].

It sounds like Plínio's argument in hardback. Yet another library found something else. Jonathan Eldredge followed, in a health library in New Mexico, the books bought in 1993. Within four years, 84% had circulated. Adding use inside the library, 90.7% had been used at least once [@eldredge1998].

The two readings teach together. Time standing still is a good sign, and it improves with the length of the window. The number, though, belongs to the house where it was measured: "40% of everything is useless" does not travel. And what you count matters. Eldredge gained almost seven points by including those who read at the table and put the book back on the shelf, without passing the desk. Every dashboard has readers like that.

# rodar
## Any two totals rise together
Raul has a proof of what the campaigns do: total sign-ups have kept pace with total advertising spend for two years. The chart is beautiful. The program below shows what it is worth. It draws sign-ups per month and coffees drunk in the kitchen per month, with no connection at all between the two. Then it measures the likeness of the two series, from $-1$ to $1$, first month by month and then with the running totals. It repeats this for 300 invented years.

```python rodar
import random
from itertools import accumulate
from statistics import correlation, median

draws = random.Random(7)


def likeness(repeats):
    by_month, summed = [], []
    for _ in range(repeats):
        sign_ups = [draws.randint(400, 600) for _ in range(12)]
        coffees = [draws.randint(20, 60) for _ in range(12)]
        by_month.append(abs(correlation(sign_ups, coffees)))
        total_a = list(accumulate(sign_ups))
        total_b = list(accumulate(coffees))
        summed.append(correlation(total_a, total_b))
    return median(by_month), median(summed), min(summed)


month, total, worst = likeness(300)
print(f"month by month, typically: {month:.2f}")
print(f"totals, typically: {total:.2f}")
print(f"totals, worst of 300 years: {worst:.2f}")
```

Month by month, the typical likeness is 0.22, in absolute value. That is what twelve draws produce by themselves. With the totals it goes to 1.00, and in the worst of 300 years it is still 0.99. Coffee and sign-ups start to "move together" because both can only go up.

The working rule is direct. **Never compare two running totals.** Go back to the parts per month and compare those. If the link vanishes, it was in the adding up.

Swap `randint(20, 60)` for anything else that does not go negative: support calls, fines, days of rain. The result barely moves.

## The rate that took its place needs care as well
The first pass swapped the total for the percentage who buy again within 60 days. It is a good swap, and it creates three duties.

**Wait for the group to mature.** Someone who signed up yesterday has not had 60 days to come back. If the dashboard shows that group, it will look dreadful, always, in the latest month. The rule is to show only groups that have completed the term. The price is a delay of two months, and it needs to be written on the screen.

**Show the margin.** From 34% to 20% looks like a lot. With 500 and 560 people, the difference of 14 points has a margin of about 5 on either side, in the 95% interval: somewhere between 9 and 19 points. The fall is real even in the worst case. If the groups had 50 people, the same difference could be luck.

**Do not celebrate an improvement that comes from the sieve.** This is the most treacherous. Imagine 1,000 customers from the same month: 500 loyal, who stay 95% of the time each month, and 500 passing through, who stay 40%. Nobody changes their behaviour.

| Month | How many stay, among those who were left |
|---|---|
| 1 | 67.5% |
| 2 | 78.7% |
| 3 | 86.7% |
| 4 | 91.2% |
| 5 | 93.3% |

The rate rose almost 26 points, and every person stayed the same. Those passing through left first, and the loyal remained. Peter Fader and Bruce Hardie built a model of customers on this idea, and show that a group's retention grows over time even when each person's is constant [@fader2007]. We read the preliminary version, from 2006. Their data is about subscriptions, where a departure is recorded. A paint shop is harder: nobody announces that they are not coming back.

The repair is to compare **groups of the same age**: the first 60 days of March against the first 60 of June. That is what the first pass did. A dashboard that mixes ages swaps one vanity for another, with a scientific look.

## Keep, archive or delete: three prices settle it
Plínio wants a rule that does not depend on courage. Give him four numbers per dashboard, for a year:

- $M$, the cost of keeping: refreshing, mending, doubt;
- $K$, the cost of archiving properly: giving notice, copying, writing the definition;
- $L$, the cost of rebuilding from scratch something that was deleted;
- $r$, the cost of bringing back something archived;

and the chance $p$ that someone needs it during the year.

::: teorema When archiving beats deleting
Deleting costs, on average, $pL$. Archiving costs $K + pr$. If $L > r$, archiving is cheaper exactly when
$$ p > \frac{K}{L - r} $$
:::

::: demonstracao
Archiving wins when $K + pr < pL$, that is, $K < p(L-r)$. Since $L - r > 0$, dividing by it keeps the direction of the inequality.
:::

Suppose $L = 40$ hours, $r = 1$ and $K = 2$. The cut-off is $2/39$, or 5.1%. A dashboard with more than one chance in twenty of being missed deserves the archive. Put this together with the silence table: one that starts at 20% and receives silence from a list that seldom replies is still at 15%. **Silence, on its own, does not authorise deleting.** It authorises archiving.

The comparison with keeping is more surprising. Half an hour of care a month makes $M = 6$ hours a year. Even if someone **certainly** needs the dashboard once, archiving costs $2 + 1 = 3$. For yearly use, freezing and bringing back is cheaper than keeping alive, as long as the person who needs it can bear the wait. Selma, on the eve of the accounts, perhaps cannot. Then the answer is to put the return in the calendar, in February, and not to keep 365 refreshes going for the sake of one.

The values are invented. The sum leaves out the cost of deciding from an old dashboard that someone thought was valid. For many dashboards that cost is the largest, and it is the hardest to estimate.

## A ministry had Plínio's morning with 305 reports
In 2010 the British government promised to review every data collection that the Department of Health in England and its bodies asked of hospitals. The wording of the promise is this lesson's definition: data should serve those who decide about care, and not repeat what had been collected by habit. The response to the public consultation, published in 2013, tells how it went [@dh2013, p. 5, 20-21].

1. **The list.** Gathering everything was already hard work. Some items on the first list were not even collections: one was a duplicate, others were definitions of fields [@dh2013, p. 9].
2. **The proposal.** Of 305 collections, 76 were to end: one in four. The saving was estimated at about 9 million pounds a year, 21% of the known cost. For more than half the collections, 166, nobody could say what they cost [@dh2013, p. 21].
3. **Suspension before the answer.** 58 of those due to end were suspended while the consultation was still being prepared, on condition that they would return if someone showed a good reason [@dh2013, p. 7]. It is the blocking step, on a national scale.
4. **The public question.** Twelve weeks, 75 replies. On the list of what to keep, 39 agreed and 11 did not. On the list of what to cut, 24 agreed and **30 did not** [@dh2013, p. 5, 9-10].
5. **What changed.** In several cases, the old collection and its replacement would run side by side for a time, until the new one proved good [@dh2013, p. 10, 12].
6. **What remained.** A rule: from 2013, one body would review the collections every three years [@dh2013, p. 21].

Compare steps 2 and 4. The same person who thinks "cutting red tape" is splendid disagrees on seeing the name of the report. Those who reply to a consultation are also those with most to lose, so 30 against 24 is not an opinion poll. It serves as a warning: **the list of what goes will always have more defenders than total visits suggest**, and they only appear when the list has names on it.

The document comes from the government itself and tells of intentions. We found in it no later measure of the time hospitals gained.

## Three weeks later, in Raul's office
Back to the fictional chain. Plínio talked to Raul the day before, as the first pass suggested. Three weeks later, there is a new detail.

Raul opened the meeting with the rate: 20%. The purchasing director asked what had changed in the campaigns. Nobody knew. An analyst went to look and discovered that, since month 2, signing up had come with a free paintbrush. The total went up with the gift. The return rate went down with it.

And the total? Raul asked for it to stay on the wall by the entrance, with another sentence: "2,120 people have passed through here. Thank you to whoever served each one." Selma thought that fair. The number went back to being true, and stopped answering a question that was not its own.

# linhas
## Lines 1 and 4: what a visit counts, and whom it does not see
"900 people opened it" looks like a fact about interest. It is a fact about **clicks in one place**. Before using the count, run it past four questions.

**Does it count people or openings?** Someone who leaves the page open on a television can become hundreds of openings and not one look.

**Does it count robots?** A process that copies the dashboard every night shows up as the most faithful user in the building.

**Who receives it another way?** Melanie Tory and colleagues interviewed 20 people from 18 organisations, 13 of them dashboard users and 7 analysts who support them. People who use dashboards tend to pull the numbers into another tool, work on them and build other material to show colleagues [@tory2023, p. 2, 5]. Forty people may decide from a slide that someone put together from **one** visit. These are interviews, with a small sample: they show that the route exists, and not how much it weighs.

**Who uses it and leaves no trace?** Gabriela Silva asked 118 university libraries in Brazil and Portugal how they measured the use of printed journals, which are hardly ever lent. The commonest way is to count what was left on the tables. One library at Unicamp, in Brazil, found a lovely solution: each journal has a card, and whoever uses it drops the card in a box [@silva2021, p. 70-72]. With dashboards, the box is a sentence at the bottom: "did this number help with a choice today? Click here". Few people click. Each click is worth more than a hundred openings.

The map of 2023, with zero, looks like the clean case. Check one thing first: whether the counter was switched on.

## Lines 2 and 3: visits rank badly what matters
Plínio proposed ranking by use. When is that ranking right?

::: teorema Frequency ranks value only in a special case
Let $f_i$ be the number of uses of dashboard $i$ in the year and $v_i$ the average value of each use. The value of the dashboard is $f_i v_i$. If all the $v_i$ are equal, the ranking by frequency is the ranking by value. If the $v_i$ can vary freely, then for any positive frequencies $f_1 > f_2$ there are values that put dashboard 2 in front.
:::

::: demonstracao
With $v_i = v > 0$ for all, $f_i v$ has the same order as $f_i$. In the general case, take $v_1 = 1$ and $v_2 = 2f_1/f_2$. Then $f_2 v_2 = 2f_1 > f_1 = f_1 v_1$.
:::

The year-end close has a small $f$ and an enormous $v$. Total sign-ups have an enormous $f$ and, for deciding, a $v$ near zero. Nothing in the visit records tells you $v$. That is why the rule **needs** a conversation: the missing information is not in the computer.

The count is still useful for one thing. It says where to start asking: at the top, where the costly vanity is, and at zero, where neglect is. The middle can wait.

## Line 5: asking in a way that politeness cannot answer
"Which decision changes when this number changes?" is a good question and invites a well-mannered answer: "it supports management". Three smaller questions close that door.

1. **"When was the last time?"** It asks for a date, and not an opinion. "In May, I ordered more white paint" counts. "I always look at it" does not count yet.
2. **"If it came in at half its value tomorrow, what would you do by Friday?"** If the answer is "I would check whether the dashboard had broken", the number has no alarm function for this person.
3. **"If it vanished, what would you use?"** Sometimes the answer is another dashboard. You have found a duplicate.

The third is the best for someone defending what they made. It speaks of alternatives, and not of blame.

Alex Deng and Xiaolin Shi, who develop metrics for experiments in online services, ask two qualities of a number that will guide choices: it needs a clear **direction**, so that you know whether going up is good, and **sensitivity**, so that it moves when something has changed [@deng2016]. The study is about tests with many users, and we read it in the abstract. The translation to Raul's office is ours. Total sign-ups fail on both: they have only one possible direction and hardly feel a bad month. In month 4, new sign-ups could fall to zero and the total would still stand at its record.

## Line 6: the order of the steps is what makes the process safe
The largest public account of automatic removal we found comes from Meta. The in-house system looks for unused types of data by combining two pieces of evidence: no code points to them, and no read reaches them in production. Then it notifies the team responsible, waits, **blocks reading and writing** for a period, and only afterwards deletes. The block works as a rehearsal: if something breaks, it breaks while there is still a way back. According to the company, 12.8 million types of data went in one year, across 21 systems [@meta2023; @shackleton2023].

```svg alt="Five descending steps: move aside, freeze, block, archive and delete. The first four can be undone; the last cannot" legenda="Read on the right what each step still allows. The third is the rehearsal: it shows who uses the dashboard before anything is lost."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="12" y="14" width="172" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="24" y="38" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">1. move aside</text><text x="388" y="38" font-size="15" fill="#e6edf3" text-anchor="end">back in one click</text><path d="M40 50V61" stroke="#94a3b8" stroke-width="3"/><rect x="26" y="61" width="172" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="38" y="85" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">2. freeze</text><text x="388" y="85" font-size="15" fill="#e6edf3" text-anchor="end">back in minutes</text><path d="M54 97V108" stroke="#94a3b8" stroke-width="3"/><rect x="40" y="108" width="172" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="52" y="132" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">3. block</text><text x="388" y="132" font-size="15" fill="#e6edf3" text-anchor="end">users speak up</text><path d="M68 144V155" stroke="#94a3b8" stroke-width="3"/><rect x="54" y="155" width="172" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="66" y="179" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">4. archive</text><text x="388" y="179" font-size="15" fill="#e6edf3" text-anchor="end">back on request</text><path d="M82 191V202" stroke="#94a3b8" stroke-width="3"/><rect x="68" y="202" width="172" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="80" y="226" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">5. delete</text><text x="388" y="226" font-size="15" fill="#e6edf3" text-anchor="end">no way back</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">from top to bottom, with time between steps</text></svg>
```

Two details deserve attention.

**There, silence authorises.** The system does not wait for the team to acknowledge the notice; it prefers to remove [@meta2023]. That can be defended because the evidence is strong: the code has been searched, and not only the clicks. A dashboard lacks that second piece of evidence. Nobody knows who printed it.

**The chain can jam.** A forgotten program that still mentions the data stops the removal, even if nobody runs the program [@meta2023]. In the chain of shops, the equivalent is the dead dashboard that feeds another dead dashboard. Start at the tip: what nobody reads and nothing depends on.

It is the company's own account, with no outside audit, and it deals with product data. What carries over is the order, and not the speed.

## The notice that gets an answer
The notice in the first pass had two sentences. Here is the full version, with the reason for each line.

| Line of the notice | Why it is there |
|---|---|
| "The **shop map of 2023** goes offline on 30 April." | The name comes first: users recognise it |
| "Nobody has opened it since January, and four of the shops have closed." | The reason can be challenged with a fact |
| "From 20 to 30 April it will show a notice in place of the map." | The rehearsal has a date |
| "If you use it, reply saying **what for** and **how often**." | The reply already brings what is missing for a decision |
| "The last version is kept until 31 July; ask Plínio." | It says who gives it back, and by when |
| "Thank you to the expansion team, who made it to choose the sites of 2023." | The work was useful; the question has ended |

Send it to the people who opened the dashboard in the last year, one by one, and not only to the general list. The silence table showed how much difference that makes.

## A certificate for what has left
A dashboard archived with no explanation comes back within six months, rebuilt by someone who never knew about it. Keep a short record. The model comes from an unexpected place: the 2020 guidance of the United States securities commission on indicators that companies publish. It expects, alongside the number, a clear definition, the reason it is useful and how management uses it. If the calculation changes, the company should consider explaining **the difference, the reason, the effect** on what had been published and anything else that is relevant [@sec2020, p. 4-5].

The rule is for listed companies, with information that weighs on a decision to invest. For an internal dashboard, the record fits in five lines:

::: exemplo Record of a retired dashboard
**Shop map of 2023.** It answered: "where should we open in 2023?" It stopped on 30 April, because the question had ended. Replacement: none; for current shops, use "Active shops". Last copy: Archive folder, until 31 July. Decided by: Plínio, with the expansion department.
:::

## The archive has a term too, and here the law comes in
"Keep everything, to be safe" sounds prudent. When the dashboard holds data about people, it may be the opposite. The Brazilian data protection law, the Lei Geral de Proteção de Dados, says that processing ends when the purpose has been achieved or the data is no longer needed for it. After that the data must be deleted, with exceptions: meeting a legal or regulatory duty, study by a research body, transfer to a third party within the rules of the law, and use only by the party in control of the data, provided it has been anonymised [@lgpd2018, art. 15-16].

A dashboard with no stated purpose, holding customers' names and phone numbers, is in a poor position. "Someone may want it one day" is not on the list in article 16. For the 90 days of storage, do two things: take the people out of the copy, leaving totals per shop, and write down why it is kept and until when. If there is a duty to keep it, for tax or employment reasons, for example, that duty beats the clear-out. This lesson is not legal advice. Whoever answers for personal data in the company needs to see the rule before it takes effect.

## Why dashboards multiply without anyone wanting it
Nobody planned 240 dashboards. Each was born of a reasonable request. A small model shows how a sum of sensible decisions clogs the screen.

Suppose $N$ teams use the same tool. Each new dashboard brings a benefit $b$ to the team that asked for it. And it brings a cost $c$ shared by all: one more item in the search, one more version of the same number, more upkeep for the data team.

::: teorema The dashboard worth it for the one who asks and not for the house
If the cost is shared equally, the team gains from the request when $b > c/N$. The company gains when $b > c$. Every dashboard with $c/N < b < c$ gets made and leaves the company worse off.
:::

::: demonstracao
The team receives $b$ and pays its share, $c/N$: the balance is positive when $b > c/N$. Everyone together receives $b$ and pays $c$: the balance is positive when $b > c$. Between the two values, the first balance is positive and the second, negative. The band disappears only with $N = 1$, and grows with $N$.
:::

With 20 teams, a dashboard that costs the whole house 40 hours a year is requested by anyone who gains more than two. There is no bad faith anywhere. That is why the campaign "please ask for fewer dashboards" lasts a week. What changes the result is the price the requester can see: a limited place on the screen, an hour of their own for upkeep, a leaving date.

The stock obeys another plain sum. If $\lambda$ dashboards are born each month and each lives on average $W$ months, the number of living dashboards settles at $\lambda W$. It is the law explained in [aula:little]. With 8 a month and no departures, $W$ has no limit, and neither does the stock. With an average life of 18 months, the stock stops at 144. A single clear-out lowers the stock today and touches neither $\lambda$ nor $W$. In two years, everything is back.

## Born with a date to die
The decision in the first pass asks every new dashboard to come with a decision, someone responsible and a review date. The third item is the one that changes the game, because it reverses who has to act. Without a date, someone has to gather the courage to remove. With a date, someone has to have a reason to keep.

The text that goes with the date matters too. "Review in June" becomes "fine, reviewed". Write the condition: **"on 30 June it goes, unless someone points to a choice made with it since March"**.

The Brazilian federal government once wrote this reversal into a decree. In 2019 it told its agencies to go through their orders and resolutions. They were to repeal rules with no remaining effect and also those **in force whose need or meaning nobody could identify** [@decreto10139, art. 8º]. Doubt came to weigh towards leaving. The decree was repealed in 2024, and the federal audit court, on following how it was carried out, criticised the weak coordination. Across agencies, the work ranged from 0.4 to almost 40 rules for each person to examine per month [@tcu2022]. Writing the rule was the shorter half of the journey.

An automatic term has a cost that the next section shows on the scale of a government: if renewing takes less work than thinking, everyone renews. One defence is to cap the total. For one dashboard to come in, another goes out. The rule is crude. It forces the comparison nobody would make alone, and it suits only the main screen, never what the law requires.

## Five sentences that will come up, and an answer to each
Whoever leads the review always hears the same defences. They are hardly ever bad faith. Each says something true, and the answer starts there. The answers are this lesson's proposal.

**"But the board likes it."** Liking counts. Ask at which point of the meeting the number is used. If it is at the opening, to raise spirits, it can become a sentence at the top of the agenda, without taking up the screen where choices are made.

**"One day someone will ask for it."** Perhaps. How long would it take to rebuild? If the answer is an afternoon, the written definition is insurance enough. If it is a month, archive the copy. The question swaps a fear of no known size for a number of hours.

**"It was so much work to make."** The work has been spent, with the dashboard online or off. What is at stake is tomorrow's work. Say this with care, because the listener may understand that their effort was worthless. It was worth it, for the question of 2023.

**"Remove theirs, not mine."** Ask each department to bring one dashboard **of its own** to leave before pointing at other people's. Whoever leads begins with theirs.

**"If we remove it, people will think we are hiding something."** This is the best of the five, and sometimes it is true. The answer lies in the four signs in the section "Break it on purpose": publish the rule, the date and the reason, and leave the old series within reach.

## How to tell whether the clear-out was any good
Counting dashboards removed is the final trap. "We removed 90" always rises, pleases everyone and does not say what got better. It would be the vanity metric of the campaign against vanity.

Three measures say more. Choose them before you begin.

| What to measure | How, with little work | What would be bad news |
|---|---|---|
| Time to find the right number | Ask five people, before and after: "how many customers came back in April?" Note the minutes and the answer | The same or worse: the clean-up did not reach where they look |
| Requests to bring back | Count how many archived ones returned, and why | Many: the conversation was poor. None, in a whole year: the rule may be timid |
| Hours given back | Ask those who did the upkeep what they now do with the time | Nobody can say: the cost you cut was not the one that weighed |

The second row deserves attention. Zero requests looks like success and may be excess of caution, like a goalkeeper who never leaves the line. A few returns are the normal price of a rule that decides. What must not happen is a return that is impossible.

Five people and one question prove nothing about the whole company. They serve to catch a clean-up that changed nobody's day.

# quebre
## The number left, and took what it was holding up
This is the most serious failure of a clear-out, and the least discussed. A number may change no **decision** and still be holding up a **habit**.

The public health service in England paid general practices for dozens of indicators. In 2014 it withdrew payment for twelve of them and kept others. Mark Minchin and colleagues followed 2,819 practices, with more than 20 million people registered. In the first year, **all twelve fell** against what the trend had led people to expect. The fall was 5.8 points in recording who smokes and 62.3 points in recording lifestyle advice to people with high blood pressure. Six indicators that were still paid hardly moved [@minchin2018, p. 952-954].

```svg alt="Bars pointing down. Four indicators that lost their payment fell by 5.8, 12.1, 28.5 and 62.3 points. Two that kept it fell by 0.4 and 1.7" legenda="From left to right: smoking record, thyroid test, glucose test in people with serious mental illness, and lifestyle advice. On the right, cholesterol in diabetes and blood pressure after stroke. Minchin and others (2018), table 2."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M20 60H384" stroke="#94a3b8" stroke-width="2"/><rect x="26" y="60" width="38" height="12.2" rx="3" fill="#fb8b8b"/><text x="45" y="90.2" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−5.8</text><rect x="82" y="60" width="38" height="25.4" rx="3" fill="#fb8b8b"/><text x="101" y="103.4" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−12.1</text><rect x="138" y="60" width="38" height="59.9" rx="3" fill="#fb8b8b"/><text x="157" y="137.8" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−28.5</text><rect x="194" y="60" width="38" height="130.8" rx="3" fill="#fb8b8b"/><text x="213" y="208.8" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−62.3</text><rect x="268" y="60" width="38" height="3.0" rx="3" fill="#34d399"/><text x="287" y="81.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">−0.4</text><rect x="324" y="60" width="38" height="3.6" rx="3" fill="#34d399"/><text x="343" y="81.6" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">−1.7</text><path d="M254 40V226" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 5"/><text x="130" y="26" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">payment removed</text><text x="136" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">4 of the 12 indicators</text><text x="326" y="26" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">kept</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">percentage points in the first year</text></svg>
```

The authors ask for care in reading this. The largest drops are in what depended on ticking a box on the screen. Advice that stopped being **given** cannot be told apart from advice that stopped being **noted**. Laboratory tests, on the other hand, enter the record by themselves, and they fell too: for those, the authors believe in a real change [@minchin2018, p. 954-956].

One detail speaks directly to anyone who looks after dashboards. Along with the payment, the automatic reminders for those indicators vanished from the screen. The authors list this among the possible explanations [@minchin2018, p. 955]. A line on a dashboard may be, for someone, the only place that remembers a task.

## Another study saw almost nothing change, and both may be right
Four years earlier, in the same health service, Evangelos Kontopantelis and colleagues had studied eight indicators withdrawn in 2006 and 2011, in 644 practices. Performance stayed stable, with very small falls [@kontopantelis2014].

And in the United States, in 35 facilities of the Kaiser Permanente network, Helen Lester and colleagues saw something in between. The eye examination for people with diabetes rose from 84.9% to 88.1% while it was rewarded. In the next four years without a reward, it fell year after year, to 80.5% [@lester2010].

| Study | What left | What stayed | Result |
|---|---|---|---|
| England, 2006 and 2011 | The reward for **measuring** blood pressure | The reward for **controlling** blood pressure | Almost stable |
| Kaiser, California | The reward and, for one of the tests, the list of who was still to be examined | No linked reward | A slow fall, over years |
| England, 2014 | The reward and the reminder on the screen | Little | An immediate fall |

The middle column settles much of the quarrel. In the first case, to earn for control of blood pressure you still had to measure it. The authors themselves warn that this indirect incentive was still strong [@kontopantelis2014]. The rule we draw from it is this lesson's inference: **before removing a number, look for what else holds up the same activity.** If there is something else, remove it. If it is the only rope, put up another first.

All three studies withdraw **money** tied to an indicator, and not a chart. The strength of the effect on an ordinary dashboard is probably much smaller. The direction of the risk is the same.

## A counter vanished without notice, and people went back to resting
The earlier cases are of numbers that held up care. There is an opposite case: the number that held up a bad habit.

GitHub, where people store and publish programs, used to show two counters on each person's profile: how many days in a row they had contributed, and their longest streak. It is vanity in its pure state, in Rogers's sense: a number about oneself, on display, that invites you to go on. On 19 May 2016 the counters disappeared, with no announcement.

Lukas Moldon and colleagues used the shock as a natural experiment, with 433,138 people. Long streaks were abandoned and became rarer: among those that passed 14 days, the share reaching 100 fell from 4.4% to 2.0% from one year to the next. Weekend work went down a little. And days with only **one** contribution fell, from 36% to 32% of the days in long streaks, which suggests people doing the minimum so as not to reset the counter [@moldon2021, p. 1, 4-7].

The differences are small. The share of activity at weekends, among those with streaks of 30 days or more, went from 24.87% to 24.59%. The study does not measure the quality of what was no longer done; the idea that those were weak contributions is speculation, declared as such by the authors. And not everyone depended on the counter: among those chasing the public goal of a hundred days, many went on reaching it [@moldon2021, p. 2, 7-8].

Put this together with England and you get the most useful question in this section. Before removing a number, ask **what people do because of it, and whether that is good**. "It changes no decision" may be true for the board and false for those being counted. If what it prompts is good, put another support in its place. If it is bad, remove it, and say so: the lack of an announcement helped nobody take leave of a goal.

## The cutting of reports that cut nothing
In 2011 a United States law told government agencies to go through, every year, the reports they sent to Congress and to propose an end to the old or repeated ones. The audit office of Congress checked in 2017 [@gao2017].

The agencies made 523 new proposals in three rounds. Seven in ten asked for a report to be dropped. In 2014 Congress ended or changed 51 requirements. Only **34** had come from that process [@gao2017, p. 2, 8-11]. That is 6.5% of the proposals.

```svg alt="A grid of 523 marks, one per proposal. The first 34 are green; the other 489 are grey" legenda="Each mark is a proposal to drop or change a report, from 2012 to 2016. Green: those Congress had adopted by the time of the audit. Data from GAO (2017)."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">523 proposals</text><rect x="16.0" y="48" width="6" height="9" fill="#34d399"/><rect x="23.7" y="48" width="6" height="9" fill="#34d399"/><rect x="31.4" y="48" width="6" height="9" fill="#34d399"/><rect x="39.1" y="48" width="6" height="9" fill="#34d399"/><rect x="46.8" y="48" width="6" height="9" fill="#34d399"/><rect x="54.5" y="48" width="6" height="9" fill="#34d399"/><rect x="62.2" y="48" width="6" height="9" fill="#34d399"/><rect x="69.9" y="48" width="6" height="9" fill="#34d399"/><rect x="77.6" y="48" width="6" height="9" fill="#34d399"/><rect x="85.3" y="48" width="6" height="9" fill="#34d399"/><rect x="93.0" y="48" width="6" height="9" fill="#34d399"/><rect x="100.7" y="48" width="6" height="9" fill="#34d399"/><rect x="108.4" y="48" width="6" height="9" fill="#34d399"/><rect x="116.1" y="48" width="6" height="9" fill="#34d399"/><rect x="123.8" y="48" width="6" height="9" fill="#34d399"/><rect x="131.5" y="48" width="6" height="9" fill="#34d399"/><rect x="139.2" y="48" width="6" height="9" fill="#34d399"/><rect x="146.9" y="48" width="6" height="9" fill="#34d399"/><rect x="154.6" y="48" width="6" height="9" fill="#34d399"/><rect x="162.3" y="48" width="6" height="9" fill="#34d399"/><rect x="170.0" y="48" width="6" height="9" fill="#34d399"/><rect x="177.7" y="48" width="6" height="9" fill="#34d399"/><rect x="185.4" y="48" width="6" height="9" fill="#34d399"/><rect x="193.1" y="48" width="6" height="9" fill="#34d399"/><rect x="200.8" y="48" width="6" height="9" fill="#34d399"/><rect x="208.5" y="48" width="6" height="9" fill="#34d399"/><rect x="216.2" y="48" width="6" height="9" fill="#34d399"/><rect x="223.9" y="48" width="6" height="9" fill="#34d399"/><rect x="231.6" y="48" width="6" height="9" fill="#34d399"/><rect x="239.3" y="48" width="6" height="9" fill="#34d399"/><rect x="247.0" y="48" width="6" height="9" fill="#34d399"/><rect x="254.7" y="48" width="6" height="9" fill="#34d399"/><rect x="262.4" y="48" width="6" height="9" fill="#34d399"/><rect x="270.1" y="48" width="6" height="9" fill="#34d399"/><rect x="277.8" y="48" width="5" height="9" fill="#475569"/><rect x="285.5" y="48" width="5" height="9" fill="#475569"/><rect x="293.2" y="48" width="5" height="9" fill="#475569"/><rect x="300.9" y="48" width="5" height="9" fill="#475569"/><rect x="308.6" y="48" width="5" height="9" fill="#475569"/><rect x="316.3" y="48" width="5" height="9" fill="#475569"/><rect x="324.0" y="48" width="5" height="9" fill="#475569"/><rect x="331.7" y="48" width="5" height="9" fill="#475569"/><rect x="339.4" y="48" width="5" height="9" fill="#475569"/><rect x="347.1" y="48" width="5" height="9" fill="#475569"/><rect x="354.8" y="48" width="5" height="9" fill="#475569"/><rect x="362.5" y="48" width="5" height="9" fill="#475569"/><rect x="370.2" y="48" width="5" height="9" fill="#475569"/><rect x="377.9" y="48" width="5" height="9" fill="#475569"/><rect x="16.0" y="60" width="5" height="9" fill="#475569"/><rect x="23.7" y="60" width="5" height="9" fill="#475569"/><rect x="31.4" y="60" width="5" height="9" fill="#475569"/><rect x="39.1" y="60" width="5" height="9" fill="#475569"/><rect x="46.8" y="60" width="5" height="9" fill="#475569"/><rect x="54.5" y="60" width="5" height="9" fill="#475569"/><rect x="62.2" y="60" width="5" height="9" fill="#475569"/><rect x="69.9" y="60" width="5" height="9" fill="#475569"/><rect x="77.6" y="60" width="5" height="9" fill="#475569"/><rect x="85.3" y="60" width="5" height="9" fill="#475569"/><rect x="93.0" y="60" width="5" height="9" fill="#475569"/><rect x="100.7" y="60" width="5" height="9" fill="#475569"/><rect x="108.4" y="60" width="5" height="9" fill="#475569"/><rect x="116.1" y="60" width="5" height="9" fill="#475569"/><rect x="123.8" y="60" width="5" height="9" fill="#475569"/><rect x="131.5" y="60" width="5" height="9" fill="#475569"/><rect x="139.2" y="60" width="5" height="9" fill="#475569"/><rect x="146.9" y="60" width="5" height="9" fill="#475569"/><rect x="154.6" y="60" width="5" height="9" fill="#475569"/><rect x="162.3" y="60" width="5" height="9" fill="#475569"/><rect x="170.0" y="60" width="5" height="9" fill="#475569"/><rect x="177.7" y="60" width="5" height="9" fill="#475569"/><rect x="185.4" y="60" width="5" height="9" fill="#475569"/><rect x="193.1" y="60" width="5" height="9" fill="#475569"/><rect x="200.8" y="60" width="5" height="9" fill="#475569"/><rect x="208.5" y="60" width="5" height="9" fill="#475569"/><rect x="216.2" y="60" width="5" height="9" fill="#475569"/><rect x="223.9" y="60" width="5" height="9" fill="#475569"/><rect x="231.6" y="60" width="5" height="9" fill="#475569"/><rect x="239.3" y="60" width="5" height="9" fill="#475569"/><rect x="247.0" y="60" width="5" height="9" fill="#475569"/><rect x="254.7" y="60" width="5" height="9" fill="#475569"/><rect x="262.4" y="60" width="5" height="9" fill="#475569"/><rect x="270.1" y="60" width="5" height="9" fill="#475569"/><rect x="277.8" y="60" width="5" height="9" fill="#475569"/><rect x="285.5" y="60" width="5" height="9" fill="#475569"/><rect x="293.2" y="60" width="5" height="9" fill="#475569"/><rect x="300.9" y="60" width="5" height="9" fill="#475569"/><rect x="308.6" y="60" width="5" height="9" fill="#475569"/><rect x="316.3" y="60" width="5" height="9" fill="#475569"/><rect x="324.0" y="60" width="5" height="9" fill="#475569"/><rect x="331.7" y="60" width="5" height="9" fill="#475569"/><rect x="339.4" y="60" width="5" height="9" fill="#475569"/><rect x="347.1" y="60" width="5" height="9" fill="#475569"/><rect x="354.8" y="60" width="5" height="9" fill="#475569"/><rect x="362.5" y="60" width="5" height="9" fill="#475569"/><rect x="370.2" y="60" width="5" height="9" fill="#475569"/><rect x="377.9" y="60" width="5" height="9" fill="#475569"/><rect x="16.0" y="72" width="5" height="9" fill="#475569"/><rect x="23.7" y="72" width="5" height="9" fill="#475569"/><rect x="31.4" y="72" width="5" height="9" fill="#475569"/><rect x="39.1" y="72" width="5" height="9" fill="#475569"/><rect x="46.8" y="72" width="5" height="9" fill="#475569"/><rect x="54.5" y="72" width="5" height="9" fill="#475569"/><rect x="62.2" y="72" width="5" height="9" fill="#475569"/><rect x="69.9" y="72" width="5" height="9" fill="#475569"/><rect x="77.6" y="72" width="5" height="9" fill="#475569"/><rect x="85.3" y="72" width="5" height="9" fill="#475569"/><rect x="93.0" y="72" width="5" height="9" fill="#475569"/><rect x="100.7" y="72" width="5" height="9" fill="#475569"/><rect x="108.4" y="72" width="5" height="9" fill="#475569"/><rect x="116.1" y="72" width="5" height="9" fill="#475569"/><rect x="123.8" y="72" width="5" height="9" fill="#475569"/><rect x="131.5" y="72" width="5" height="9" fill="#475569"/><rect x="139.2" y="72" width="5" height="9" fill="#475569"/><rect x="146.9" y="72" width="5" height="9" fill="#475569"/><rect x="154.6" y="72" width="5" height="9" fill="#475569"/><rect x="162.3" y="72" width="5" height="9" fill="#475569"/><rect x="170.0" y="72" width="5" height="9" fill="#475569"/><rect x="177.7" y="72" width="5" height="9" fill="#475569"/><rect x="185.4" y="72" width="5" height="9" fill="#475569"/><rect x="193.1" y="72" width="5" height="9" fill="#475569"/><rect x="200.8" y="72" width="5" height="9" fill="#475569"/><rect x="208.5" y="72" width="5" height="9" fill="#475569"/><rect x="216.2" y="72" width="5" height="9" fill="#475569"/><rect x="223.9" y="72" width="5" height="9" fill="#475569"/><rect x="231.6" y="72" width="5" height="9" fill="#475569"/><rect x="239.3" y="72" width="5" height="9" fill="#475569"/><rect x="247.0" y="72" width="5" height="9" fill="#475569"/><rect x="254.7" y="72" width="5" height="9" fill="#475569"/><rect x="262.4" y="72" width="5" height="9" fill="#475569"/><rect x="270.1" y="72" width="5" height="9" fill="#475569"/><rect x="277.8" y="72" width="5" height="9" fill="#475569"/><rect x="285.5" y="72" width="5" height="9" fill="#475569"/><rect x="293.2" y="72" width="5" height="9" fill="#475569"/><rect x="300.9" y="72" width="5" height="9" fill="#475569"/><rect x="308.6" y="72" width="5" height="9" fill="#475569"/><rect x="316.3" y="72" width="5" height="9" fill="#475569"/><rect x="324.0" y="72" width="5" height="9" fill="#475569"/><rect x="331.7" y="72" width="5" height="9" fill="#475569"/><rect x="339.4" y="72" width="5" height="9" fill="#475569"/><rect x="347.1" y="72" width="5" height="9" fill="#475569"/><rect x="354.8" y="72" width="5" height="9" fill="#475569"/><rect x="362.5" y="72" width="5" height="9" fill="#475569"/><rect x="370.2" y="72" width="5" height="9" fill="#475569"/><rect x="377.9" y="72" width="5" height="9" fill="#475569"/><rect x="16.0" y="84" width="5" height="9" fill="#475569"/><rect x="23.7" y="84" width="5" height="9" fill="#475569"/><rect x="31.4" y="84" width="5" height="9" fill="#475569"/><rect x="39.1" y="84" width="5" height="9" fill="#475569"/><rect x="46.8" y="84" width="5" height="9" fill="#475569"/><rect x="54.5" y="84" width="5" height="9" fill="#475569"/><rect x="62.2" y="84" width="5" height="9" fill="#475569"/><rect x="69.9" y="84" width="5" height="9" fill="#475569"/><rect x="77.6" y="84" width="5" height="9" fill="#475569"/><rect x="85.3" y="84" width="5" height="9" fill="#475569"/><rect x="93.0" y="84" width="5" height="9" fill="#475569"/><rect x="100.7" y="84" width="5" height="9" fill="#475569"/><rect x="108.4" y="84" width="5" height="9" fill="#475569"/><rect x="116.1" y="84" width="5" height="9" fill="#475569"/><rect x="123.8" y="84" width="5" height="9" fill="#475569"/><rect x="131.5" y="84" width="5" height="9" fill="#475569"/><rect x="139.2" y="84" width="5" height="9" fill="#475569"/><rect x="146.9" y="84" width="5" height="9" fill="#475569"/><rect x="154.6" y="84" width="5" height="9" fill="#475569"/><rect x="162.3" y="84" width="5" height="9" fill="#475569"/><rect x="170.0" y="84" width="5" height="9" fill="#475569"/><rect x="177.7" y="84" width="5" height="9" fill="#475569"/><rect x="185.4" y="84" width="5" height="9" fill="#475569"/><rect x="193.1" y="84" width="5" height="9" fill="#475569"/><rect x="200.8" y="84" width="5" height="9" fill="#475569"/><rect x="208.5" y="84" width="5" height="9" fill="#475569"/><rect x="216.2" y="84" width="5" height="9" fill="#475569"/><rect x="223.9" y="84" width="5" height="9" fill="#475569"/><rect x="231.6" y="84" width="5" height="9" fill="#475569"/><rect x="239.3" y="84" width="5" height="9" fill="#475569"/><rect x="247.0" y="84" width="5" height="9" fill="#475569"/><rect x="254.7" y="84" width="5" height="9" fill="#475569"/><rect x="262.4" y="84" width="5" height="9" fill="#475569"/><rect x="270.1" y="84" width="5" height="9" fill="#475569"/><rect x="277.8" y="84" width="5" height="9" fill="#475569"/><rect x="285.5" y="84" width="5" height="9" fill="#475569"/><rect x="293.2" y="84" width="5" height="9" fill="#475569"/><rect x="300.9" y="84" width="5" height="9" fill="#475569"/><rect x="308.6" y="84" width="5" height="9" fill="#475569"/><rect x="316.3" y="84" width="5" height="9" fill="#475569"/><rect x="324.0" y="84" width="5" height="9" fill="#475569"/><rect x="331.7" y="84" width="5" height="9" fill="#475569"/><rect x="339.4" y="84" width="5" height="9" fill="#475569"/><rect x="347.1" y="84" width="5" height="9" fill="#475569"/><rect x="354.8" y="84" width="5" height="9" fill="#475569"/><rect x="362.5" y="84" width="5" height="9" fill="#475569"/><rect x="370.2" y="84" width="5" height="9" fill="#475569"/><rect x="377.9" y="84" width="5" height="9" fill="#475569"/><rect x="16.0" y="96" width="5" height="9" fill="#475569"/><rect x="23.7" y="96" width="5" height="9" fill="#475569"/><rect x="31.4" y="96" width="5" height="9" fill="#475569"/><rect x="39.1" y="96" width="5" height="9" fill="#475569"/><rect x="46.8" y="96" width="5" height="9" fill="#475569"/><rect x="54.5" y="96" width="5" height="9" fill="#475569"/><rect x="62.2" y="96" width="5" height="9" fill="#475569"/><rect x="69.9" y="96" width="5" height="9" fill="#475569"/><rect x="77.6" y="96" width="5" height="9" fill="#475569"/><rect x="85.3" y="96" width="5" height="9" fill="#475569"/><rect x="93.0" y="96" width="5" height="9" fill="#475569"/><rect x="100.7" y="96" width="5" height="9" fill="#475569"/><rect x="108.4" y="96" width="5" height="9" fill="#475569"/><rect x="116.1" y="96" width="5" height="9" fill="#475569"/><rect x="123.8" y="96" width="5" height="9" fill="#475569"/><rect x="131.5" y="96" width="5" height="9" fill="#475569"/><rect x="139.2" y="96" width="5" height="9" fill="#475569"/><rect x="146.9" y="96" width="5" height="9" fill="#475569"/><rect x="154.6" y="96" width="5" height="9" fill="#475569"/><rect x="162.3" y="96" width="5" height="9" fill="#475569"/><rect x="170.0" y="96" width="5" height="9" fill="#475569"/><rect x="177.7" y="96" width="5" height="9" fill="#475569"/><rect x="185.4" y="96" width="5" height="9" fill="#475569"/><rect x="193.1" y="96" width="5" height="9" fill="#475569"/><rect x="200.8" y="96" width="5" height="9" fill="#475569"/><rect x="208.5" y="96" width="5" height="9" fill="#475569"/><rect x="216.2" y="96" width="5" height="9" fill="#475569"/><rect x="223.9" y="96" width="5" height="9" fill="#475569"/><rect x="231.6" y="96" width="5" height="9" fill="#475569"/><rect x="239.3" y="96" width="5" height="9" fill="#475569"/><rect x="247.0" y="96" width="5" height="9" fill="#475569"/><rect x="254.7" y="96" width="5" height="9" fill="#475569"/><rect x="262.4" y="96" width="5" height="9" fill="#475569"/><rect x="270.1" y="96" width="5" height="9" fill="#475569"/><rect x="277.8" y="96" width="5" height="9" fill="#475569"/><rect x="285.5" y="96" width="5" height="9" fill="#475569"/><rect x="293.2" y="96" width="5" height="9" fill="#475569"/><rect x="300.9" y="96" width="5" height="9" fill="#475569"/><rect x="308.6" y="96" width="5" height="9" fill="#475569"/><rect x="316.3" y="96" width="5" height="9" fill="#475569"/><rect x="324.0" y="96" width="5" height="9" fill="#475569"/><rect x="331.7" y="96" width="5" height="9" fill="#475569"/><rect x="339.4" y="96" width="5" height="9" fill="#475569"/><rect x="347.1" y="96" width="5" height="9" fill="#475569"/><rect x="354.8" y="96" width="5" height="9" fill="#475569"/><rect x="362.5" y="96" width="5" height="9" fill="#475569"/><rect x="370.2" y="96" width="5" height="9" fill="#475569"/><rect x="377.9" y="96" width="5" height="9" fill="#475569"/><rect x="16.0" y="108" width="5" height="9" fill="#475569"/><rect x="23.7" y="108" width="5" height="9" fill="#475569"/><rect x="31.4" y="108" width="5" height="9" fill="#475569"/><rect x="39.1" y="108" width="5" height="9" fill="#475569"/><rect x="46.8" y="108" width="5" height="9" fill="#475569"/><rect x="54.5" y="108" width="5" height="9" fill="#475569"/><rect x="62.2" y="108" width="5" height="9" fill="#475569"/><rect x="69.9" y="108" width="5" height="9" fill="#475569"/><rect x="77.6" y="108" width="5" height="9" fill="#475569"/><rect x="85.3" y="108" width="5" height="9" fill="#475569"/><rect x="93.0" y="108" width="5" height="9" fill="#475569"/><rect x="100.7" y="108" width="5" height="9" fill="#475569"/><rect x="108.4" y="108" width="5" height="9" fill="#475569"/><rect x="116.1" y="108" width="5" height="9" fill="#475569"/><rect x="123.8" y="108" width="5" height="9" fill="#475569"/><rect x="131.5" y="108" width="5" height="9" fill="#475569"/><rect x="139.2" y="108" width="5" height="9" fill="#475569"/><rect x="146.9" y="108" width="5" height="9" fill="#475569"/><rect x="154.6" y="108" width="5" height="9" fill="#475569"/><rect x="162.3" y="108" width="5" height="9" fill="#475569"/><rect x="170.0" y="108" width="5" height="9" fill="#475569"/><rect x="177.7" y="108" width="5" height="9" fill="#475569"/><rect x="185.4" y="108" width="5" height="9" fill="#475569"/><rect x="193.1" y="108" width="5" height="9" fill="#475569"/><rect x="200.8" y="108" width="5" height="9" fill="#475569"/><rect x="208.5" y="108" width="5" height="9" fill="#475569"/><rect x="216.2" y="108" width="5" height="9" fill="#475569"/><rect x="223.9" y="108" width="5" height="9" fill="#475569"/><rect x="231.6" y="108" width="5" height="9" fill="#475569"/><rect x="239.3" y="108" width="5" height="9" fill="#475569"/><rect x="247.0" y="108" width="5" height="9" fill="#475569"/><rect x="254.7" y="108" width="5" height="9" fill="#475569"/><rect x="262.4" y="108" width="5" height="9" fill="#475569"/><rect x="270.1" y="108" width="5" height="9" fill="#475569"/><rect x="277.8" y="108" width="5" height="9" fill="#475569"/><rect x="285.5" y="108" width="5" height="9" fill="#475569"/><rect x="293.2" y="108" width="5" height="9" fill="#475569"/><rect x="300.9" y="108" width="5" height="9" fill="#475569"/><rect x="308.6" y="108" width="5" height="9" fill="#475569"/><rect x="316.3" y="108" width="5" height="9" fill="#475569"/><rect x="324.0" y="108" width="5" height="9" fill="#475569"/><rect x="331.7" y="108" width="5" height="9" fill="#475569"/><rect x="339.4" y="108" width="5" height="9" fill="#475569"/><rect x="347.1" y="108" width="5" height="9" fill="#475569"/><rect x="354.8" y="108" width="5" height="9" fill="#475569"/><rect x="362.5" y="108" width="5" height="9" fill="#475569"/><rect x="370.2" y="108" width="5" height="9" fill="#475569"/><rect x="377.9" y="108" width="5" height="9" fill="#475569"/><rect x="16.0" y="120" width="5" height="9" fill="#475569"/><rect x="23.7" y="120" width="5" height="9" fill="#475569"/><rect x="31.4" y="120" width="5" height="9" fill="#475569"/><rect x="39.1" y="120" width="5" height="9" fill="#475569"/><rect x="46.8" y="120" width="5" height="9" fill="#475569"/><rect x="54.5" y="120" width="5" height="9" fill="#475569"/><rect x="62.2" y="120" width="5" height="9" fill="#475569"/><rect x="69.9" y="120" width="5" height="9" fill="#475569"/><rect x="77.6" y="120" width="5" height="9" fill="#475569"/><rect x="85.3" y="120" width="5" height="9" fill="#475569"/><rect x="93.0" y="120" width="5" height="9" fill="#475569"/><rect x="100.7" y="120" width="5" height="9" fill="#475569"/><rect x="108.4" y="120" width="5" height="9" fill="#475569"/><rect x="116.1" y="120" width="5" height="9" fill="#475569"/><rect x="123.8" y="120" width="5" height="9" fill="#475569"/><rect x="131.5" y="120" width="5" height="9" fill="#475569"/><rect x="139.2" y="120" width="5" height="9" fill="#475569"/><rect x="146.9" y="120" width="5" height="9" fill="#475569"/><rect x="154.6" y="120" width="5" height="9" fill="#475569"/><rect x="162.3" y="120" width="5" height="9" fill="#475569"/><rect x="170.0" y="120" width="5" height="9" fill="#475569"/><rect x="177.7" y="120" width="5" height="9" fill="#475569"/><rect x="185.4" y="120" width="5" height="9" fill="#475569"/><rect x="193.1" y="120" width="5" height="9" fill="#475569"/><rect x="200.8" y="120" width="5" height="9" fill="#475569"/><rect x="208.5" y="120" width="5" height="9" fill="#475569"/><rect x="216.2" y="120" width="5" height="9" fill="#475569"/><rect x="223.9" y="120" width="5" height="9" fill="#475569"/><rect x="231.6" y="120" width="5" height="9" fill="#475569"/><rect x="239.3" y="120" width="5" height="9" fill="#475569"/><rect x="247.0" y="120" width="5" height="9" fill="#475569"/><rect x="254.7" y="120" width="5" height="9" fill="#475569"/><rect x="262.4" y="120" width="5" height="9" fill="#475569"/><rect x="270.1" y="120" width="5" height="9" fill="#475569"/><rect x="277.8" y="120" width="5" height="9" fill="#475569"/><rect x="285.5" y="120" width="5" height="9" fill="#475569"/><rect x="293.2" y="120" width="5" height="9" fill="#475569"/><rect x="300.9" y="120" width="5" height="9" fill="#475569"/><rect x="308.6" y="120" width="5" height="9" fill="#475569"/><rect x="316.3" y="120" width="5" height="9" fill="#475569"/><rect x="324.0" y="120" width="5" height="9" fill="#475569"/><rect x="331.7" y="120" width="5" height="9" fill="#475569"/><rect x="339.4" y="120" width="5" height="9" fill="#475569"/><rect x="347.1" y="120" width="5" height="9" fill="#475569"/><rect x="354.8" y="120" width="5" height="9" fill="#475569"/><rect x="362.5" y="120" width="5" height="9" fill="#475569"/><rect x="370.2" y="120" width="5" height="9" fill="#475569"/><rect x="377.9" y="120" width="5" height="9" fill="#475569"/><rect x="16.0" y="132" width="5" height="9" fill="#475569"/><rect x="23.7" y="132" width="5" height="9" fill="#475569"/><rect x="31.4" y="132" width="5" height="9" fill="#475569"/><rect x="39.1" y="132" width="5" height="9" fill="#475569"/><rect x="46.8" y="132" width="5" height="9" fill="#475569"/><rect x="54.5" y="132" width="5" height="9" fill="#475569"/><rect x="62.2" y="132" width="5" height="9" fill="#475569"/><rect x="69.9" y="132" width="5" height="9" fill="#475569"/><rect x="77.6" y="132" width="5" height="9" fill="#475569"/><rect x="85.3" y="132" width="5" height="9" fill="#475569"/><rect x="93.0" y="132" width="5" height="9" fill="#475569"/><rect x="100.7" y="132" width="5" height="9" fill="#475569"/><rect x="108.4" y="132" width="5" height="9" fill="#475569"/><rect x="116.1" y="132" width="5" height="9" fill="#475569"/><rect x="123.8" y="132" width="5" height="9" fill="#475569"/><rect x="131.5" y="132" width="5" height="9" fill="#475569"/><rect x="139.2" y="132" width="5" height="9" fill="#475569"/><rect x="146.9" y="132" width="5" height="9" fill="#475569"/><rect x="154.6" y="132" width="5" height="9" fill="#475569"/><rect x="162.3" y="132" width="5" height="9" fill="#475569"/><rect x="170.0" y="132" width="5" height="9" fill="#475569"/><rect x="177.7" y="132" width="5" height="9" fill="#475569"/><rect x="185.4" y="132" width="5" height="9" fill="#475569"/><rect x="193.1" y="132" width="5" height="9" fill="#475569"/><rect x="200.8" y="132" width="5" height="9" fill="#475569"/><rect x="208.5" y="132" width="5" height="9" fill="#475569"/><rect x="216.2" y="132" width="5" height="9" fill="#475569"/><rect x="223.9" y="132" width="5" height="9" fill="#475569"/><rect x="231.6" y="132" width="5" height="9" fill="#475569"/><rect x="239.3" y="132" width="5" height="9" fill="#475569"/><rect x="247.0" y="132" width="5" height="9" fill="#475569"/><rect x="254.7" y="132" width="5" height="9" fill="#475569"/><rect x="262.4" y="132" width="5" height="9" fill="#475569"/><rect x="270.1" y="132" width="5" height="9" fill="#475569"/><rect x="277.8" y="132" width="5" height="9" fill="#475569"/><rect x="285.5" y="132" width="5" height="9" fill="#475569"/><rect x="293.2" y="132" width="5" height="9" fill="#475569"/><rect x="300.9" y="132" width="5" height="9" fill="#475569"/><rect x="308.6" y="132" width="5" height="9" fill="#475569"/><rect x="316.3" y="132" width="5" height="9" fill="#475569"/><rect x="324.0" y="132" width="5" height="9" fill="#475569"/><rect x="331.7" y="132" width="5" height="9" fill="#475569"/><rect x="339.4" y="132" width="5" height="9" fill="#475569"/><rect x="347.1" y="132" width="5" height="9" fill="#475569"/><rect x="354.8" y="132" width="5" height="9" fill="#475569"/><rect x="362.5" y="132" width="5" height="9" fill="#475569"/><rect x="370.2" y="132" width="5" height="9" fill="#475569"/><rect x="377.9" y="132" width="5" height="9" fill="#475569"/><rect x="16.0" y="144" width="5" height="9" fill="#475569"/><rect x="23.7" y="144" width="5" height="9" fill="#475569"/><rect x="31.4" y="144" width="5" height="9" fill="#475569"/><rect x="39.1" y="144" width="5" height="9" fill="#475569"/><rect x="46.8" y="144" width="5" height="9" fill="#475569"/><rect x="54.5" y="144" width="5" height="9" fill="#475569"/><rect x="62.2" y="144" width="5" height="9" fill="#475569"/><rect x="69.9" y="144" width="5" height="9" fill="#475569"/><rect x="77.6" y="144" width="5" height="9" fill="#475569"/><rect x="85.3" y="144" width="5" height="9" fill="#475569"/><rect x="93.0" y="144" width="5" height="9" fill="#475569"/><rect x="100.7" y="144" width="5" height="9" fill="#475569"/><rect x="108.4" y="144" width="5" height="9" fill="#475569"/><rect x="116.1" y="144" width="5" height="9" fill="#475569"/><rect x="123.8" y="144" width="5" height="9" fill="#475569"/><rect x="131.5" y="144" width="5" height="9" fill="#475569"/><rect x="139.2" y="144" width="5" height="9" fill="#475569"/><rect x="146.9" y="144" width="5" height="9" fill="#475569"/><rect x="154.6" y="144" width="5" height="9" fill="#475569"/><rect x="162.3" y="144" width="5" height="9" fill="#475569"/><rect x="170.0" y="144" width="5" height="9" fill="#475569"/><rect x="177.7" y="144" width="5" height="9" fill="#475569"/><rect x="185.4" y="144" width="5" height="9" fill="#475569"/><rect x="193.1" y="144" width="5" height="9" fill="#475569"/><rect x="200.8" y="144" width="5" height="9" fill="#475569"/><rect x="208.5" y="144" width="5" height="9" fill="#475569"/><rect x="216.2" y="144" width="5" height="9" fill="#475569"/><rect x="223.9" y="144" width="5" height="9" fill="#475569"/><rect x="231.6" y="144" width="5" height="9" fill="#475569"/><rect x="239.3" y="144" width="5" height="9" fill="#475569"/><rect x="247.0" y="144" width="5" height="9" fill="#475569"/><rect x="254.7" y="144" width="5" height="9" fill="#475569"/><rect x="262.4" y="144" width="5" height="9" fill="#475569"/><rect x="270.1" y="144" width="5" height="9" fill="#475569"/><rect x="277.8" y="144" width="5" height="9" fill="#475569"/><rect x="285.5" y="144" width="5" height="9" fill="#475569"/><rect x="293.2" y="144" width="5" height="9" fill="#475569"/><rect x="300.9" y="144" width="5" height="9" fill="#475569"/><rect x="308.6" y="144" width="5" height="9" fill="#475569"/><rect x="316.3" y="144" width="5" height="9" fill="#475569"/><rect x="324.0" y="144" width="5" height="9" fill="#475569"/><rect x="331.7" y="144" width="5" height="9" fill="#475569"/><rect x="339.4" y="144" width="5" height="9" fill="#475569"/><rect x="347.1" y="144" width="5" height="9" fill="#475569"/><rect x="354.8" y="144" width="5" height="9" fill="#475569"/><rect x="362.5" y="144" width="5" height="9" fill="#475569"/><rect x="370.2" y="144" width="5" height="9" fill="#475569"/><rect x="377.9" y="144" width="5" height="9" fill="#475569"/><rect x="16.0" y="156" width="5" height="9" fill="#475569"/><rect x="23.7" y="156" width="5" height="9" fill="#475569"/><rect x="31.4" y="156" width="5" height="9" fill="#475569"/><rect x="39.1" y="156" width="5" height="9" fill="#475569"/><rect x="46.8" y="156" width="5" height="9" fill="#475569"/><rect x="54.5" y="156" width="5" height="9" fill="#475569"/><rect x="62.2" y="156" width="5" height="9" fill="#475569"/><rect x="69.9" y="156" width="5" height="9" fill="#475569"/><rect x="77.6" y="156" width="5" height="9" fill="#475569"/><rect x="85.3" y="156" width="5" height="9" fill="#475569"/><rect x="93.0" y="156" width="5" height="9" fill="#475569"/><rect x="100.7" y="156" width="5" height="9" fill="#475569"/><rect x="108.4" y="156" width="5" height="9" fill="#475569"/><rect x="116.1" y="156" width="5" height="9" fill="#475569"/><rect x="123.8" y="156" width="5" height="9" fill="#475569"/><rect x="131.5" y="156" width="5" height="9" fill="#475569"/><rect x="139.2" y="156" width="5" height="9" fill="#475569"/><rect x="146.9" y="156" width="5" height="9" fill="#475569"/><rect x="154.6" y="156" width="5" height="9" fill="#475569"/><rect x="162.3" y="156" width="5" height="9" fill="#475569"/><rect x="170.0" y="156" width="5" height="9" fill="#475569"/><rect x="177.7" y="156" width="5" height="9" fill="#475569"/><rect x="185.4" y="156" width="5" height="9" fill="#475569"/><rect x="193.1" y="156" width="5" height="9" fill="#475569"/><rect x="200.8" y="156" width="5" height="9" fill="#475569"/><rect x="208.5" y="156" width="5" height="9" fill="#475569"/><rect x="216.2" y="156" width="5" height="9" fill="#475569"/><rect x="223.9" y="156" width="5" height="9" fill="#475569"/><rect x="231.6" y="156" width="5" height="9" fill="#475569"/><rect x="239.3" y="156" width="5" height="9" fill="#475569"/><rect x="247.0" y="156" width="5" height="9" fill="#475569"/><rect x="254.7" y="156" width="5" height="9" fill="#475569"/><rect x="262.4" y="156" width="5" height="9" fill="#475569"/><rect x="270.1" y="156" width="5" height="9" fill="#475569"/><rect x="277.8" y="156" width="5" height="9" fill="#475569"/><rect x="285.5" y="156" width="5" height="9" fill="#475569"/><rect x="293.2" y="156" width="5" height="9" fill="#475569"/><rect x="300.9" y="156" width="5" height="9" fill="#475569"/><rect x="308.6" y="156" width="5" height="9" fill="#475569"/><rect x="316.3" y="156" width="5" height="9" fill="#475569"/><rect x="324.0" y="156" width="5" height="9" fill="#475569"/><rect x="331.7" y="156" width="5" height="9" fill="#475569"/><rect x="339.4" y="156" width="5" height="9" fill="#475569"/><rect x="347.1" y="156" width="5" height="9" fill="#475569"/><rect x="354.8" y="156" width="5" height="9" fill="#475569"/><rect x="362.5" y="156" width="5" height="9" fill="#475569"/><rect x="370.2" y="156" width="5" height="9" fill="#475569"/><rect x="377.9" y="156" width="5" height="9" fill="#475569"/><rect x="16.0" y="168" width="5" height="9" fill="#475569"/><rect x="23.7" y="168" width="5" height="9" fill="#475569"/><rect x="31.4" y="168" width="5" height="9" fill="#475569"/><rect x="39.1" y="168" width="5" height="9" fill="#475569"/><rect x="46.8" y="168" width="5" height="9" fill="#475569"/><rect x="54.5" y="168" width="5" height="9" fill="#475569"/><rect x="62.2" y="168" width="5" height="9" fill="#475569"/><rect x="69.9" y="168" width="5" height="9" fill="#475569"/><rect x="77.6" y="168" width="5" height="9" fill="#475569"/><rect x="85.3" y="168" width="5" height="9" fill="#475569"/><rect x="93.0" y="168" width="5" height="9" fill="#475569"/><rect x="100.7" y="168" width="5" height="9" fill="#475569"/><rect x="108.4" y="168" width="5" height="9" fill="#475569"/><rect x="116.1" y="168" width="5" height="9" fill="#475569"/><rect x="123.8" y="168" width="5" height="9" fill="#475569"/><rect x="131.5" y="168" width="5" height="9" fill="#475569"/><rect x="139.2" y="168" width="5" height="9" fill="#475569"/><rect x="146.9" y="168" width="5" height="9" fill="#475569"/><rect x="154.6" y="168" width="5" height="9" fill="#475569"/><rect x="162.3" y="168" width="5" height="9" fill="#475569"/><rect x="170.0" y="168" width="5" height="9" fill="#475569"/><rect x="177.7" y="168" width="5" height="9" fill="#475569"/><rect x="185.4" y="168" width="5" height="9" fill="#475569"/><rect x="193.1" y="168" width="5" height="9" fill="#475569"/><rect x="200.8" y="168" width="5" height="9" fill="#475569"/><rect x="208.5" y="168" width="5" height="9" fill="#475569"/><rect x="216.2" y="168" width="5" height="9" fill="#475569"/><rect x="223.9" y="168" width="5" height="9" fill="#475569"/><rect x="231.6" y="168" width="5" height="9" fill="#475569"/><rect x="239.3" y="168" width="5" height="9" fill="#475569"/><rect x="247.0" y="168" width="5" height="9" fill="#475569"/><rect x="254.7" y="168" width="5" height="9" fill="#475569"/><rect x="262.4" y="168" width="5" height="9" fill="#475569"/><rect x="270.1" y="168" width="5" height="9" fill="#475569"/><rect x="277.8" y="168" width="5" height="9" fill="#475569"/><rect x="285.5" y="168" width="5" height="9" fill="#475569"/><rect x="293.2" y="168" width="5" height="9" fill="#475569"/><rect x="300.9" y="168" width="5" height="9" fill="#475569"/><rect x="308.6" y="168" width="5" height="9" fill="#475569"/><rect x="316.3" y="168" width="5" height="9" fill="#475569"/><rect x="324.0" y="168" width="5" height="9" fill="#475569"/><rect x="331.7" y="168" width="5" height="9" fill="#475569"/><rect x="339.4" y="168" width="5" height="9" fill="#475569"/><text x="200" y="204" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">34 became law in 2014</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">the others stayed on the list</text></svg>
```

The reasons given are a pleasure to read. One report dealt with a peacekeeping mission that events had already overtaken. Another counted breaches of a law on dog and cat fur: in five years, there had been one. In another, nobody could say whether the condition that called for it had ever arisen [@gao2017, p. 12-13].

Why did so little leave? The audit points to the process, and three of its failures fit any company.

- **Those who could decide did not see the list.** It was meant to go with the budget. It was published on a website, on the frequently asked questions page. Congressional staff who were interviewed did not know it existed [@gao2017, p. 14-15].
- **The quota became zero.** In the first year each agency was asked to point to at least 10% of its reports. Eighteen out of 35 did not get there. Afterwards the quota was no longer enforced [@gao2017, p. 16-17].
- **They went through the old list, and not the whole.** In the third round, the instruction was to update the earlier proposals. At least one agency could not confirm that it had looked at its other reports [@gao2017, p. 18].

The fourth explanation is ours. Whoever writes the report pays the cost. Whoever receives it has the benefit of knowing it exists. When those who pay can only **propose**, and those who do not pay decide, the queue moves slowly. In the chain of shops, give the pen to those who do the upkeep, and the right of veto to those who use, with a duty to say what for.

## Changing the number at the moment it starts to fall
In February 2019 Twitter announced that it would stop publishing users **active in the month** after the following quarter. Instead it would show those active **per day** who could be shown adverts. The number about to leave had fallen from 330 to 321 million in a year. The one coming in had risen from 115 to 126 million [@cnbc2019].

Both readings are possible with these facts.

**In favour.** Counting people who come once a month is closer to vanity. Counting those who come every day and can see an advert is tied to revenue. The swap follows this lesson's advice.

**Against.** The number that left was the one bringing the bad news. And the one that came in could not be compared with competitors, because the definition belonged to that company alone.

The intention is not in the numbers, and we will not guess it. What can be judged is the **form**. An honest retirement has four signs: the rule was written before the fall; the two numbers run side by side for a time; the old series stays available; and someone outside the department that gains from the swap agreed to it. Did it fail on all four? Treat the swap as the news.

Inside a company this happens daily. When Raul asks to remove the return rate "because it is confusing", look at the month. Did it fall? Then the request goes on the agenda, with the other three signs beside it.

## When the series is broken
From 2014, Brazil changed the way it gathers data on formal employment. A single electronic filing called eSocial came to replace the separate systems of two old registers: the Caged, created in 1965, and the Rais, from 1975. The reason was good, with companies reporting once what they used to report several times. People who study work took the change as a threat, fearing the loss of continuity in the series. Felipe Pateo and Mariana Almeida, of the research institute Ipea and the Ministry of Labour, say that the transition was long and brought difficulties. Their verdict is that, once complete, it raised coverage and quality [@pateo2025, p. 207-208].

One of the authors works in the body that led the change. Read the verdict knowing that.

The lesson serves the humblest dashboard. When one number replaces another, the commonest loss is not the data: it is the **comparison**. A year later someone asks "is this more or less than before?", and there is no answer. The remedy is to run both for a period that covers one cycle of the business and to publish the bridge: "from January to June, the new one was on average 4% lower than the old, because it does not count returned goods".

## What measuring costs, in one hospital
Everyone agrees that measuring costs. Hardly anyone shows the bill. Anirudh Saraswathula and colleagues did so at the Johns Hopkins hospital, for the year 2018. The hospital reported **162** quality measures to outside bodies. Preparing and sending them took 108,478 hours of work and about 5 million dollars in staff, plus 600 thousand in suppliers [@saraswathula2023]. In working years of 2,080 hours, this lesson's sum gives some 52 people full time.

The surprise is in the type. Measures drawn from the claims sent to health insurers cost 37,554 dollars each per year. The electronic ones, 1,902 [@saraswathula2023]. "We already have the data" does not mean "it is free".

And were the measures worth it? A committee of doctors assessed 87 measures for general practice in the United States. It judged 37% valid. Not valid, 35%. For the others, there was no certainty [@maclean2018].

It is **one** hospital, a huge one, in a country with many payers. The study separates the cost of reporting from the cost of improving care, and does not measure the benefit. The sum also misleads anyone who divides and multiplies: cutting half the measures does not give back half the people, because several come out of the same work.

## An oil company in Rio went from fourteen to eight
We still owe you a small case, and a Brazilian one. Joana Rocha, in a dissertation at PUC-Rio, followed the redesign of the stock measures in an oil and gas company. She interviewed 11 professionals and found 14 indicators in four departments. **One** had a target. For the other 13, no action had been agreed in case of deviation [@rocha2019, p. 31-37].

With questions close to those of this lesson (can you act on this? is it relevant? does a similar one already exist?), eight remained. Two service-level measures, which only one department had used, came in for all of them. The company closed the year 2018 in the old format, so as not to lose the link with the past, and began 2019 with the new one, in a four-month trial run in a spreadsheet [@rocha2019, p. 37-41].

What happened when the results came out deserves a frame on the wall. The departments that looked **worse** on the new measure began to question the data and the criteria. The suggestions were assessed, and those that made sense went in [@rocha2019, p. 40]. Discussion about method appears when the result hurts. That does not make the criticism false. A criterion on the use of parts, for example, was improved during the trial [@rocha2019, p. 41].

It is a single case, told by someone who took part, and it ends at the pilot. We do not know whether the eight were still eight two years later.

## Fear keeps more than usefulness does
Why does so much useless material stay? Noemi Penha interviewed staff in two city halls in the interior of São Paulo state, Limeira and Rio Claro, who set how long documents must be kept. She found, again and again, storage driven by fear and worry about legal consequences. And she also found the antidote: the schedule of terms approved by the institution gave cover and reduced the insecurity of discarding [@penha2025, p. 179].

In public service the fear has grounds. The same thesis recalls that destroying a public document can be a crime in Brazil and that there is a process to follow [@penha2025, p. 179]. A city hall's dashboard may be a document. Ask the archive before deleting.

For the chain of shops, the consequence is practical. Asking Plínio for courage is poor management. **Write the rule, and whoever approves the rule takes the risk.** "I archived the map because it met the three criteria of the March rule" is a sentence you can say without sweating.

## The decision test makes mistakes too
This lesson has bet on "which decision changes?". Those who disagree have good arguments.

::: debate Does only the number that changes a decision deserve to exist?
**Yes, on the main screen.** Attention is short. Each number with no function steals time from one that has a function. And "it may be useful one day" justifies anything.

**No, because the question is put to those in charge.** A dashboard no director uses may be the only place where a customer, a trade union or a journalist checks a promise. For those people, accountability is the use. In the English consultation, someone defended the count of intensive care beds because it would serve in a **pandemic**. The government ended that collection, because the same beds already appeared in another report, a monthly one [@dh2013, p. 56].

**No, because some uses only appear later.** That is Schellenberg's secondary value. What nobody consults today may be tomorrow's baseline.

**Where the lesson stands.** The decision test rules the **first screen**. To exist somewhere, evidence and memory count as well. And those affected by a public number need to be heard before it vanishes, even if they never clicked.
:::

## Who loses from a good clear-out
- **Whoever made the dashboard.** For some people, that is the only visible thing they delivered in the year. The notice with thanks and the date of creation is the minimum. A record that the dashboard completed its mission helps in an appraisal.
- **Whoever uses it and does not show up.** The trainee who takes a screenshot every Monday is not on the list of directors. Ask the people who put the slides together.
- **Whoever was protected by it.** A public number for overtime may bother management and protect the team. If the request to remove it comes from those who look bad on it, the default answer is no.
- **Whoever worked to feed it gains.** They are often people nobody consulted when the dashboard was born. It is worth starting the clear-out with the measures that call for typing.

## When not to use this rule
- **The law or the contract requires it.** Keep it, for the right term, even without one reader.
- **The dashboard is about safety.** An alarm that has never rung may be proof that prevention works. Test it instead of retiring it.
- **People organise themselves around it.** A group that uses the number as an agreed goal deserves to be heard first, even if management finds it decorative.
- **The company is in a legal dispute or an audit.** Suspend the clear-out and call whoever looks after legal matters.
- **There are five dashboards.** A fifteen-minute conversation will do. The rule, the record and the block are for those who have dozens.
- **The number is bad because nobody acts.** If the decision exists and is being avoided, the problem lies in the meeting. See [aula:revisarmetrica] and [aula:medonumero].

# agora
## Exercises, from the noticeboard to the proof

::: exercicio 1. Vanity for whom?
"We have 40 thousand books in our collection." For each person, say whether the number is instrument, vanity, evidence, memory or none of these: (a) the director who opens a speech with it; (b) the person who arranges fire insurance; (c) the historian writing the library's first fifty years; (d) the person buying next term's books.
:::

::: solucao
(a) Vanity, if no value would change what she does. (b) Instrument: the insured value depends on it. (c) Memory. (d) None: this person needs shortages, waiting lists and use by subject. The number is the same in all four. The exercise is for noticing that taking the total off the buying dashboard does not require wiping it from the insurance policy.
:::

::: exercicio 2. The ceiling
A club gains 300 new people a month and loses 15% of the active ones each month. (i) What is the ceiling of active people? (ii) In two years, how many enrolments will the dashboard show? (iii) Management can double enrolments or cut the loss to 10%. What does each do to the ceiling?
:::

::: solucao
(i) $300/0.15 = 2{,}000$. (ii) $300 \times 24 = 7{,}200$ enrolments. (iii) Doubling enrolments takes the ceiling to 4,000. Cutting the loss takes it to $300/0.10 = 3{,}000$. Doubling looks better. What is missing is the cost of each route and a detail of the model: it supposes that new people stay as long as the old ones. That was the assumption that failed with Raul's free paintbrush.
:::

::: exercicio 3. What silence is worth
You think there is a 30% chance that someone uses a dashboard. You sent a notice and nobody replied. Users reply 40% of the time. Then you blocked the dashboard for two weeks, and users would complain 90% of the time. Nobody complained. What is the chance now? What did you assume in the sum?
:::

::: solucao
After the notice: $0.3 \times 0.6 = 0.18$, divided by $0.18 + 0.70 = 0.88$. That is 20.5%. After the block: $0.205 \times 0.1 = 0.0205$, divided by $0.0205 + 0.795 = 0.8155$. That is 2.5%.

Two assumptions. The first: replying to the notice and complaining about the block are independent, given that the person uses it. Someone on leave fails at both. The second: the person would have needed the dashboard **during** the two weeks. For yearly use the 90% is false, and the block tells you next to nothing. That is why "how often?" is in the notice.
:::

::: exercicio 4. Three prices
Keeping costs 10 hours a year. Archiving costs 3. Bringing back, 2. Rebuilding from scratch, 25. (i) At what chance of use in the year does archiving beat deleting? (ii) At a 60% chance, compare the three ways out. (iii) What cost is missing from the sum if the dashboard is the one for the temperature of the vaccine fridge?
:::

::: solucao
(i) $p > 3/(25-2) = 13\%$. (ii) Keep: 10. Archive: $3 + 0.6 \times 2 = 4.2$. Delete: $0.6 \times 25 = 15$. Archiving wins. (iii) The harm during the wait is missing. If the vaccine spoils within hours, "brought back in 2 hours" is not a cost of 2 hours. The dashboard stays alive, and the sum does not apply: it is for information that can wait.
:::

::: exercicio 5. The improvement nobody made
A course has 200 students who hardly ever drop out (2% a month) and 200 who often do (50% a month). (i) Work out the group's retention in the first and second months. (ii) The course leaders set up tutoring in the second month and credit it with the improvement. What do you ask to see?
:::

::: solucao
(i) First month: $196 + 100 = 296$ of 400 stay, or 74%. Second: $192.08 + 50 = 242.08$ of 296 stay, or 81.8%. (ii) The rise of almost eight points would appear with no tutoring at all. Ask for the second-month retention of the **previous** year group, which had no tutoring. Better still: offer the tutoring by lottery, if there is not room for everyone.
:::

::: exercicio 6. Proof
Show that, in the model of the section "The idea", if monthly arrivals $n$ rise to $n' > n$ in a certain month and the leaving fraction stays at $c$, the number of active people rises every month from then on, up to near the new ceiling. Suppose the active people were at $n/c$. Then explain why this makes it **dangerous** to judge a campaign by its first three months.
:::

::: solucao
Let $D_t = n'/c - A_t$. From the recurrence, $D_t = n'/c - (1-c)A_{t-1} - n' = (1-c)\,(n'/c - A_{t-1}) = (1-c)D_{t-1}$. At the start, $D_0 = (n'-n)/c > 0$. So $D_t = (1-c)^t D_0$ is positive and always shrinking, and $A_t$ rises every month without passing $n'/c$.

The danger: the first months show the largest **monthly** rises, because the gains shrink by the factor $1-c$. The first gain is $n'-n$; the second, $(1-c)(n'-n)$. Anyone who extends the straight line of the first three months promises a growth that the model itself denies, even if the campaign goes on unchanged.
:::

::: exercicio 7. The suspicious removal
The manager of a call centre asks to swap "calls solved first time" for "satisfaction of those who answered the survey". The first fell from 71% to 62% in the quarter. The second stands at 94%, with 6% answering. Write the reply in up to five sentences.
:::

::: solucao
One possibility: "We can discuss the swap, and the decision will not be made this quarter, because the current number is falling and we need to understand why. The 94% comes from 6 in every 100 people; we do not know what the other 94 think. I propose showing both until September. Meanwhile, your team brings the ten commonest reasons for a second call. If by September satisfaction explains something that first-time solving does not, it comes in, and the old series stays on file." The reply accuses nobody. It applies the four signs of an honest retirement.
:::

## A qualifying case: two hundred and forty dashboards and a deadline
::: exercicio 8. The case
Rede Ipê, fictional, runs 60 health centres in a town. It has 240 dashboards. The contract for the tool is due for renewal in 45 days, and the price falls 40% if it keeps 150 or fewer. The director of administration sent a one-line order: "delete everything that had fewer than five visits in 90 days". That is 118 dashboards.

You were given these facts:

- The visit counter was switched on **four months** ago. It does not record the televisions in the waiting rooms or what is sent by email.
- Of the 118, 31 show data with patients' names. Nobody knows who created them.
- One of the 118 shows overtime per health centre. The trade union quotes it in a negotiation under way. The staffing department asked separately, last week, for it to be removed.
- Another shows the temperature of the vaccine fridges. It had one visit. A nurse says that it sends a message when it goes over the limit, and that this is why nobody opens it.
- The most opened dashboard in the network, with 1,300 people, is "Total appointments since 2015". The mayor uses it in speeches.
- Twelve dashboards are delivered as a condition of an agreement with the state. Six are among the 118.
- Four people look after everything. Two go on holiday in three weeks.

Write, in up to two pages: (1) the reply to the director; (2) what to do with each group; (3) the 45-day plan; (4) what to say to the union, the staffing department and the mayor; (5) what you will not be able to find out in time; (6) the rule that remains.
:::

::: solucao A defensible answer, with comments
**(1) To the director.** We can get to 150 with next to nothing deleted. The order, as it stands, would delete the vaccine alarm and six compulsory deliveries, and would delete a document quoted in a negotiation. I propose **taking out of the tool** instead of deleting. It is the count inside the tool that changes the price. Before promising, I confirm with the supplier whether an archived dashboard counts.

**(2) The groups.** *Agreement (6) and vaccines (1):* they stay. *Overtime (1):* it stays, and the staffing department's request gets a written reply. *With patients' names (31):* top priority, for another reason: access closed today, a consultation with whoever answers for personal data and, for each one, a purpose or deletion under the law [@lgpd2018, art. 15-16]. Health data calls for greater care, and medical records have storage rules of their own; the qualified department decides. *The other 79:* notice, block, archive.

The sum: $118 - 6 - 1 - 1 = 110$. If the 110 leave the tool, 130 remain, below 150. There is room for 20 whose users complain with good reason.

**(3) The plan.** *Days 1 to 5:* close access to the 31; freeze requests for new dashboards; a full list with creator, last edit and what depends on each. *Days 6 to 15:* a personal notice to whoever opened or edited in the last year, with "what for" and "how often"; a talk with six health centres about televisions and emails. *Days 16 to 35:* the block. The team will be at half strength; that is why the block, which takes little work, falls in this period. *Days 36 to 42:* archive, with a record. *Day 43:* the final number to the director. Nothing is deleted for a year, except what the law says must go.

**(4) The conversations.** *Union:* the dashboard stays, and the definition does not change during the negotiation. *Staffing department:* if the number is wrong, we will correct it with the definition in plain sight; if it is uncomfortable, that is the reason for it to stay. *Mayor:* the total remains available for speeches; for deciding, we offer the wait for an appointment. The choice is the mayor's, and the conversation is in private, before any change.

**(5) What I will not know.** Yearly use: the counter is four months old. Use by television and email, except for what the health centres tell us. I write this in the report, and the year of storage exists to cover that ignorance.

**(6) The rule.** Every dashboard is born with a question, someone responsible and a leaving date. Those who do the upkeep may remove; those who use may veto, saying what for. Those with data about people go through approval before they are born.

**Marking criteria.** Excellent: separates taking out from deleting; sees that zero visits may be a healthy alarm; treats the 31 as a data protection problem, and not a cleaning one; refuses the staffing department's request without accusing; declares the limit of the counter; makes the sum add up. Good: puts together a plan with notice and a way back, and finds the six in the agreement. Insufficient: carries out the order; or refuses everything and loses the discount; or promises that "nothing will be lost". It is also defensible to ask the supplier for sixty more days and do it calmly, if the answer says what that costs.
:::

## The review sheet, ready to copy
| Dashboard | Question it answers | Last choice made with it | Other reason to exist | Ending | Date |
|---|---|---|---|---|---|
| Low stock | What do we buy this week? | 12 May, white paint | None | Stays | Review in November |
| Year-end close | Can the accounts be approved? | March | Evidence, required by law | Freezes in April, returns in February | 1 February |
| Total sign-ups | How many have passed through here? | None | Celebration | Wall by the entrance | 30 June |
| Map of 2023 | Where to open in 2023? | Question closed | Memory | One still copy | 31 July |

The third column is the one that takes work. If the meeting has time for only one, fill in that one. The case is fictional.

## A research project that fits into a term
**Question.** Does asking "what do we take off?" change the result of a dashboard review, compared with "how do we improve it?"

**Method.** Sixty people who use dashboards at work, drawn by lot into two groups. All receive the same dashboard of fourteen numbers, with a description of the company and of the week's decisions. Half read "how would you improve this dashboard?". The others read "how would you improve this dashboard? You may add or take away". Each hands in a list of changes. Afterwards, other people use the resulting dashboards to answer five questions about the week.

**Measure.** How many numbers leave; how many come in; correct answers and time for those who use the resulting dashboard.

**Threats.** A pretend dashboard has no owner, and attachment is half of the real problem. Thirty per group show only large differences. Whoever chooses the five questions decides, without meaning to, which numbers were useful: they need to be written beforehand and by someone else.

**What would be a surprise.** If the reminder increased removals and made the answers worse, taking away more is not improving. That would change the tone of this lesson.

# lembrar
## What is firm, what is reasonable and what is still to be measured
- **Firm, by proof:** a running total grows even with activity at a standstill; frequency of use does not rank value; a retention rate can rise with nobody changing.
- **Measured, in specific settings:** people forget to propose removals; withdrawing the reward from an indicator brought down recording in English practices when there was no other incentive; reporting measures costs a large hospital millions.
- **Reasonable, with accounts and logic:** the order notify, block, archive, delete; the leaving record; the review date.
- **This lesson's inference:** the four signs of an honest retirement; the four reasons for a dashboard to exist.
- **Not found in this search:** a study comparing companies that cleared out dashboards with others that did not, and measuring the quality of decisions. The percentages of "dashboards never used" that go round in suppliers' texts come with no method, and so they stayed out of here.

## The underlying debate: who has to prove it?
**Whoever wants to keep.** Attention and upkeep are paid for every day. If nobody can point to a use, doubt should weigh towards leaving. That is Meta's choice, with a great deal of automatic evidence first.

**Whoever wants to remove.** Those who use little often have little voice. The archivist of 1956 recalled that one researcher's rubbish may be precious to another [@schellenberg1956]. Demanding proof from people who are not in the room is deciding against them.

**A way through.** Share the proof out according to the way back. For moving aside, freezing and blocking, which can be undone in minutes, doubt weighs towards **removing**. For deleting, it weighs towards **keeping**, unless the law says it must go. The same doubt gets two answers, because the mistake costs differently.

## Three open questions
::: aberto How much of what vanishes with an indicator is work, and how much is recording?
Minchin and colleagues say that the data does not separate the two and ask for withdrawal by lottery, so as to learn more [@minchin2018, p. 956]. **Question:** when a number leaves the dashboard, does the work it followed go on? **Method:** withdraw by lottery, in half the teams, an indicator with no reward attached, and measure the work through another source that nobody mentions. **Ethical threat:** if the indicator protects someone, its withdrawal cannot be an experiment.
:::

::: aberto Is there a right window for declaring a dashboard unused?
Libraries reached opposite answers with loan records [@line1979; @eldredge1998]. We found no equivalent study with dashboards. **Question:** after how many months at a standstill does the chance of being used again fall below 2%? **Data:** visit records from several companies, over two years or more. **Threat:** the records do not see televisions, emails and screenshots, and the error grows where more people use without access of their own.
:::

::: aberto Does changing the number when it falls mislead anyone?
The United States guidance asks for the change to be explained [@sec2020]. **Question:** do people who read reports notice when a number vanishes? **Method:** show people in the field two reports in a row, one with the swap announced and another with a silent swap, and ask how the company is doing. **Threat:** those who take part in a study read with more attention than those who read on a Friday afternoon.
:::

## What would make this lesson change its advice
- Proof that dashboards with functionless numbers decide as well as lean ones. In that case the clear-out would be only a saving.
- Evidence that the trial block causes more harm than it prevents.
- A record of use that sees people who read without clicking. Then the count would deserve more weight.

## For Monday
1. Write on the agenda: "what do we take off the dashboard?". Only that, for fifteen minutes.
2. Take the most opened number and ask whoever presents it: "when was the last time you did something different because of it?".
3. Take the dashboard with zero visits. Check that the counter works and whether anyone receives it another way.
4. Freeze one. Write the banner: until when, why, whom to ask.
5. If there are customers' names on a dashboard nobody owns, close the access today and look for whoever takes care of personal data.
6. For the next new dashboard, ask for the leaving date before the colour.
7. Thank, by name, whoever made what is leaving.
