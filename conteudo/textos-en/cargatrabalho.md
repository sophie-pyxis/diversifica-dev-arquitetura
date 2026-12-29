# ideia
## "Planned" says when a decision was made, not what arrived
In the first pass, the Clear Life laboratory split its week in two: what was on the list and what arrived unannounced. The split looks obvious until someone has to write it down. Is the machine that fails every month a surprise? Is the health inspectorate's request, known to be coming in March, a surprise when it comes in March? The answer depends on choosing the question well.

::: definicao Planned and unplanned load, in this lesson
**Load** is the work someone expects of the team in a period, measured in the unit the team uses to make promises (here, hours). It is **planned** when it was accepted before the period began, with a known size and a place on the list. It is **unplanned** when it was accepted afterwards, and so competes for room that already had an owner. What separates the two is the **date of acceptance**.
:::

The definition has a useful consequence. The machine that fails every month is a **predictable** event and an **unplanned** load, because nobody knows which Tuesday it will pick. Both can be true at once. The reserve exists for precisely this case: it plans the room without knowing who will occupy it.

Three neighbouring words are often used in place of "unplanned", and each measures something else.

| Word | The question it answers | An example at Clear Life where the two part ways |
|---|---|---|
| Unplanned | Was it accepted after the week began? | A supplier's visit, booked on Tuesday for Thursday: unplanned and in no hurry |
| Urgent | Is waiting expensive? | The board's dashboard on the eve of the meeting: urgent and planned |
| Important | Does the result change something of great value? | The alarm test: important and never urgent |
| Interruption | Did it cut into what someone was doing at that moment? | A two-minute question: it interrupts and barely weighs on the week |

```svg alt="Four boxes. Planned and costly to delay: dashboard on the eve of the meeting. Unplanned and costly to delay: a machine that has stopped. Planned and cheap to delay: alarm test. Unplanned and cheap to delay: a visit booked on Tuesday" legenda="The column says when the work was accepted; the row, what waiting costs. Only the right-hand column uses the reserve. The yellow box is the one most often served without need: it came late and it could wait."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="200" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">waiting is costly</text><text x="200" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">waiting costs little</text><rect x="14" y="34" width="182" height="104" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="105" y="92" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">dashboard on the</text><text x="105" y="113" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">eve of the meeting</text><text x="105" y="60" font-size="15" fill="#34d399" text-anchor="middle">planned</text><rect x="204" y="34" width="182" height="104" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="295" y="92" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">a machine that</text><text x="295" y="113" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">has stopped</text><text x="295" y="60" font-size="15" fill="#fb8b8b" text-anchor="middle">unplanned</text><rect x="14" y="146" width="182" height="104" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="105" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">alarm</text><text x="105" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">test</text><text x="105" y="172" font-size="15" fill="#6aaeff" text-anchor="middle">planned</text><rect x="204" y="146" width="182" height="104" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="295" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">a visit booked</text><text x="295" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">on Tuesday</text><text x="295" y="172" font-size="15" fill="#facc15" text-anchor="middle">unplanned</text></svg>
```

The last row of the table is the border with [aula:tempofoco] and [aula:multitarefa]. There, the damage comes from the **cut** in the middle of concentration. Here, it comes from the **sum**: even if every surprise arrived at the best possible moment, 36 hours would still take up 36 hours.

## Three communities counted the same work under different names
Anyone looking for figures on unplanned work finds three families of definition. Comparing percentages between them means comparing different things.

**Program maintenance** was the first to count. In 1978, Bennet Lientz, Burton Swanson and Edward Tompkins sent a questionnaire to 120 organisations, and 69 replied. The abstract already said two things that still surprise people: maintaining and extending programs took a large part of the resources, and the most important problem for management was requests for improvement from the people who used the system, not faults [@lientz1978]. This tradition asks **what kind** of work it is. A correction may be planned for two months from now. Forty years later, Hellen Thomazinho, at the Federal University of Technology of Paraná, studied Brazilian organisations and reports that each followed its own model of maintenance, with most of the demand for corrections and adaptations [@thomazinho2018]. The samples and the periods differ, and the two studies do not contradict each other.

**Service operations** look at another property. At Google, the word is *toil*: work tied to keeping a service running that tends to be manual, repetitive, automatable, reactive and without lasting value, and that grows along with the service [@rau2016]. Here the question is **whether the work leaves anything behind once it is done**. A manual task booked for every Friday is planned and is toil. A first-of-its-kind investigation that began with an alarm is unplanned and may not be toil at all.

**The DORA research**, on software delivery, puts two things in one category: unplanned work (repairs, emergency releases, urgent audit requests) and rework, which is fixing what was not right the first time [@dora2026]. The question there is **how much of the time was reactive**. It resembles this lesson's definition. It is a different one: a new and excellent request that arrived on Wednesday and was accepted displaces the list as much as a fault does, and nobody would call it rework.

Clear Life uses the date of acceptance because it wants to answer one question only: **how much can I promise on Monday?** If the question were "what should I automate?", Google's definition would serve better. If it were "is quality falling?", the rework one would. A measure that is good for one decision can be bad for another, and the commonest mistake is to choose the measure before saying what the decision is.

## For those who study work up close, the unexpected is the work
There is a tradition that would find the whole split odd. French-language ergonomics, very present in Brazil, distinguishes **prescribed work**, meaning what the organisation tells people to do and the conditions it offers, from **real work**, meaning what a person does to cope with what turns up. Júlia Abrahão, of the University of Brasília, explains that the distance between the two has two sources of variation: the person at work (who changes through the day and differs from colleagues) and the organisation itself (equipment, materials, procedures) [@abrahao2000, p. 49]. Ignoring that distance, she writes, harms productivity itself, because it denies the adjustments people make so that the result comes out [@abrahao2000, p. 53].

A study from the state of Espírito Santo shows this sharply. Susane Souza, Mônica Bianco and Leila Machado spent four months of 2005 following the operations centre of a power company: 23 people on shifts, watching substations and networks through screens and telephones. There, almost everything that matters arrives without an appointment. One operator summed up that no fault is the same as another and that, in this respect, there is no routine [@souza2007, p. 463 and 471]. Asking that team "what part of your week was unplanned?" would make no sense. The unexpected is the service they provide.

The second study dismantles a subtler illusion. Alex Carvalho, at the Federal University of São Carlos, observed maintenance mechanics and electricians in a São Paulo car factory, on two jobs: one corrective, with the machine broken, and one **preventive**, booked in advance. You would expect the second to follow the paperwork. The surprises ran all the way through that one too: poor lighting, parts that were hard to reach, conflict with production over when the machine could be released [@carvalho2011, p. 84]. The instructions had been written with the people who carry them out, and even so they were not enough for the real activity [@carvalho2011, p. 7].

From this comes the distinction missing from most spreadsheets.

::: definicao Two kinds of surprise, two places to keep them
A **surprise from outside** is new work that was in no item on the list. It is kept in the **team's reserve**. A **surprise from inside** is the extra size of an item that was already on the list: the migration estimated at 35 hours that asked for 43. It is kept in the **item's estimate**, as a range. Anyone who writes both in the same notebook counts the same slack twice, or not at all.
:::

Renata's notebook holds only those from outside. If she also entered the migration's overruns there, the reserve would grow, the list would shrink, and the following week the migration, estimated in the same way, would overrun again. The range of each item is the subject of [aula:faixa] and [aula:estimativa].

## Not every surprise deserves better service
The last distinction pays the most. John Seddon, a British consultant, separates **value demand**, the request the service exists for, from **failure demand**, caused by failing to do something, or to do it right, for the person who asked [@locality2014, p. 6]. Ringing to find out why the test result has not arrived is failure demand. The test is value demand.

The idea changes what one does with the notebook. Faced with value demand, the question is one of capacity: how much room to keep. Faced with failure demand, keeping room treats the symptom, and the question becomes what produces it. A team that gets faster and faster at answering "where is my result?" is getting good at work that ought not to exist.

A clinical case shows how large this can be. Tom Marshall and colleagues, in an analysis of general practice in the United Kingdom, bring together studies in which patients seen by someone who already knows them come back less: 18% fewer visits for those who see their usual doctor. They read the result as a reduction in failure demand, that is, in the need to return for the same reason [@marshall2025]. The consequence goes against intuition: practices that protect the relationship seem to lose speed on each request, and tend to offer better access. These are associations between practices, not an experiment.

## What stays with the neighbouring lessons
This lesson measures what arrives and uses the measure to swap commitments. How much time the team really has is the subject of [aula:capreal], which also shows what happens when the average is promised and what overtime costs. Queues and occupancy are in [aula:littleproc] and [aula:wip]. The order of the list belongs to [aula:impactoesforco] and the lessons on prioritising. The crisis that depends on one person alone is in [aula:heroi]. Asking for more time, one request at a time, is in [aula:renegociar]. Measuring the whole team without watching anyone is in [aula:metricaspessoas], and the effect of counting per person is in [aula:prodindividual].

# imagine
## The suitcase is right about room and misleading about who carries it
**Where it is right.** The free corner was decided earlier, at home, calmly. At the airport no room is created: things are only swapped. It is the same difference between reserving on Monday and improvising on Thursday. The suitcase also shows that the size of what stays out matters. Removing a pair of socks does not make room for a coat, as the alarm test does not make room for the inspectorate's request.

**Where it misleads.** A suitcase does not learn. A team that notices where things come from may, in a few months, need a smaller corner. And a suitcase does not complain when someone sits on it. The lid that closes under strain gives the impression that everything fitted. In a team, the strain disappears from view and comes back later, in somebody's evening or in a test result checked in a hurry.

**What it hides.** In the story, one person owns the suitcase, the coat and the present. In life, whoever asks, whoever carries and whoever loses their place are three people. The aunt who brought the present does not see what was left in the bedroom. That is why the central gesture of this lesson is to **show the swap to the person asking**, not to press harder on the lid.

# preveja
## "One in six" describes the past; the future needs another sum
With a reserve of 36 hours, one of the six weeks in the notebook would have burst. Almost everyone concludes that the chance of bursting next week is one in six, or 17%. That is less than the notebook allows anyone to say. The right chance, under assumptions the next part spells out, is **two in seven**, close to 29%. The gap comes from something forgotten: the reserve was chosen by **looking at** those six weeks. It fits them better than it will fit any new week.

And there is a second surprise. Over the next **four** weeks together, the chance of at least one burst is two in three. A team that explains this to the board at the start of the month comes across as careful. The same team, with the same figures, comes across as disorganised if it leaves the explanation for the week of the burst.

## People who write things down remember more than those who do not, and still lose half
Téo remembered only the 41-hour week. Memory keeps the peak. It is tempting to conclude that a notebook ends the problem. It does not.

Kathleen Stevens and Robert Ferrer gave 160 nursing staff in two Texas hospitals a pocket card on which to mark, there and then, every small obstacle: supplies that were missing, information that did not come, broken equipment. Over 429 shifts there were 2,391 marks, an average of 5.6 every 12 hours [@stevens2016]. An earlier study, with an observer alongside, had found 8.4 every 8 hours. The card caught about half. Among the possible reasons, the paper lists the burden of writing in the middle of the work, habit (the usual obstacle stops looking like one) and the fear that the record might reflect badly on the unit.

Predict, then, that your first notebook will **underestimate** what arrives. The number usually rises in the second month, and the hasty reading will be "it is getting worse". It may be the note-taking that is getting better.

## We speed up under load, and call that fitting in
The third prediction that fails: "if more comes, we will manage". For a while, that is true. In the hospital studied by Diwas KC and Christian Terwiesch, in one of the two services in the first pass's source, a 10% rise in load came with stays about 20% shorter in cardiac surgery, and patient transport sped up a little too. After a long spell above normal the gain came undone, and an accumulated excess 10% larger came with about 2% more risk of death [@kc2009, p. 3].

Jillian Berry Jaeker and Anita Tucker saw something similar in 203 California hospitals. As occupancy rises, stays first lengthen, then shorten, because staff discharge people sooner to relieve the pressure, and lengthen again above 93% [@berryjaeker2017]. Anyone who measures only the middle stretch learns that squeezing works.

The opposite guess is also wrong. Tom Tan and Serguei Netessine analysed a restaurant chain and concluded that the staff there were **underloaded**: with more tables per person, up to a point, sales went up [@tan2014]. The relation between load and result has both sides, and the place of the peak changes from one kind of work to another. A six-week notebook does not reveal it. It reveals something else, far more modest and already sufficient: how much room the unexpected usually takes.

# rodar
## Renata's rule comes with a guarantee, and it is smaller than it looks
Renata proposed keeping the second-worst week in the notebook. [aula:capreal] proves that the next period has a chance of $1/(n+1)$ of being worse than all $n$ before it. Clear Life's rule needs the general version: the chance that next week goes above the **$k$-th** worst.

::: teorema The chance of bursting the reserve
Let $U_1, \dots, U_n$ be the unplanned hours in the $n$ recorded weeks, and $U_{n+1}$ those of the next one. Suppose the $n+1$ weeks are exchangeable and there are no ties. If the reserve is the $k$-th largest of the $n$ recorded, then
$$ \Pr[\,U_{n+1} > \text{reserve}\,] = \frac{k}{n+1} $$
:::

::: demonstracao
Put the $n+1$ weeks in order, from worst to best, and let $R$ be the position of next week in that order. As the weeks are exchangeable, no position is privileged, and $R$ equals $1, 2, \dots, n+1$ with the same probability $1/(n+1)$.

Next week goes above the reserve exactly when fewer than $k$ recorded weeks are worse than it. Indeed, if $U_{n+1}$ is larger than the $k$-th largest recorded week, at most $k-1$ recorded weeks lie above it. And if at most $k-1$ lie above it, the $k$-th largest lies below. Having at most $k-1$ recorded weeks above is the same as $R \le k$. That is $k$ positions out of $n+1$ equally likely ones.
:::

With six weeks and $k = 2$, this gives $2/7$. The result assumes no shape of curve at all, which is why it is so useful with a small notebook. It is a known case of distribution-free prediction intervals, which Qinglong Tian, Daniel Nordman and William Meeker review alongside the alternatives [@tian2021, p. 27]. **Exchangeable** is the word that carries the risk: it fails when the laboratory opens a branch, when the flu season comes, when half the team goes on holiday.

```svg alt="Seven equal gaps separated by the six weeks in the notebook. Two gaps lie above the 36-hour reserve and five lie below" legenda="Six recorded weeks create seven gaps, and next week falls into each with the same chance. The yellow line is the reserve. Two gaps are on the bursting side, not one."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">where next week may fall, among the six</text><rect x="14" y="42" width="46" height="60" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="37" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><path d="M64 36V122" stroke="#a9b7c6" stroke-width="2"/><text x="64" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">41</text><rect x="68" y="42" width="46" height="60" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="91" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><path d="M118 36V122" stroke="#facc15" stroke-width="4"/><text x="118" y="142" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">36</text><rect x="122" y="42" width="46" height="60" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="145" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><path d="M172 36V122" stroke="#a9b7c6" stroke-width="2"/><text x="172" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">35</text><rect x="176" y="42" width="46" height="60" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="199" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><path d="M226 36V122" stroke="#a9b7c6" stroke-width="2"/><text x="226" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">30</text><rect x="230" y="42" width="46" height="60" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="253" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><path d="M280 36V122" stroke="#a9b7c6" stroke-width="2"/><text x="280" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">28</text><rect x="284" y="42" width="46" height="60" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="307" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><path d="M334 36V122" stroke="#a9b7c6" stroke-width="2"/><text x="334" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">22</text><rect x="338" y="42" width="46" height="60" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="361" y="78" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1/7</text><text x="14" y="170" font-size="15" fill="#a9b7c6" text-anchor="start">hours in the six weeks, worst to best</text><text x="14" y="204" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2 in 7: above 36, and the team renegotiates</text><text x="14" y="232" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5 in 7: fits within the reserve</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M37 92H361"/></circle></svg>
```

The table becomes a conversation with the board. The rows are how many weeks the notebook holds. The columns give the chance of bursting next week.

| Weeks in the notebook | Keep the worst | Keep the 2nd worst | Keep the 3rd worst |
|---|---|---|---|
| 6 | 14% | 29% | 43% |
| 12 | 8% | 15% | 23% |
| 26 | 4% | 7% | 11% |

Look down the middle column. The same sentence, "we keep the second-worst week", means one burst every three or four weeks with six records and one every thirteen or fourteen with twenty-six. To hold the same risk while the notebook grows, $k$ has to grow with it. Write the rule as a risk ("we accept one burst in seven weeks") and let the position follow from it.

## A whole month without a burst is rare
The board does not live one week at a time. It asks: "will this month work out?".

::: teorema The chance of getting through $m$ weeks without a burst
Under the same conditions, with $m$ future weeks, the probability that none goes above the $k$-th largest of the $n$ recorded is
$$ \frac{\binom{n}{k}}{\binom{n+m}{k}} $$
:::

::: demonstracao
None of the $m$ future weeks goes above the reserve if, and only if, the $k$ largest among all $n+m$ weeks are all recorded ones. If some future week were among the $k$ largest of the whole set, fewer than $k$ recorded weeks would lie above it, and it would exceed the $k$-th largest recorded week. The converse works the same way. By exchangeability, the group of the $k$ largest is any of the $\binom{n+m}{k}$ possible groups, with equal chance, and $\binom{n}{k}$ of them hold recorded weeks in every position.
:::

For $n = 6$, $k = 2$ and $m = 4$: $15/45 = 1/3$. The chance of a clean month is one in three. The program checks both results in the bluntest way there is, going through every ordering of seven weeks and then through every way of choosing which four of ten weeks are the future ones. What changes if you replace `k` with 1?

```python rodar
from itertools import combinations, permutations
from fractions import Fraction


def next_week(n, k):
    total = bursts = 0
    for order in permutations(range(n + 1)):
        recorded = sorted(order[:n], reverse=True)
        bursts += order[n] > recorded[k - 1]
        total += 1
    return Fraction(bursts, total)


def clean_month(n, k, m):
    total = clean = 0
    for future in combinations(range(n + m), m):
        past = set(range(n + m)) - set(future)
        reserve = sorted(past, reverse=True)[k - 1]
        clean += all(f < reserve for f in future)
        total += 1
    return Fraction(clean, total)


print("bursting next week:", next_week(6, 2))
print("four clean weeks:", clean_month(6, 2, 4))
```

This changes what is promised. "We will deliver the list every week" is a promise that the rule itself denies. "In about two weeks out of seven we will swap an item, and you will know the same day" is a promise that can always be kept. The guarantee the team offers is now about **how it gives notice**, and that is something it controls.

## How often it bursts is half the question; by how much is the other half
The rule based on position controls the frequency and says nothing about the size. Go back to the notebook and add up, for each reserve, what went above it and what was left over.

| Reserve | Weeks that burst | Hours above, in total | Reserved hours left over |
|---|---|---|---|
| 32 | 3 | 3 + 9 + 4 = 16 | 10 + 4 + 2 = 16 |
| 36 | 1 | 5 | 14 + 1 + 8 + 6 = 29 |
| 41 | 0 | 0 | 54 |

Going from 32 to 36 removes 11 burst hours over six weeks and adds 13 hours left over. Going from 36 to 41 removes 5 and adds 25. The second step buys far less safety per hour kept. It is this kind of sum, not the temperament of whoever decides, that supports Renata's choice. And what is left over is not wasted time, as long as the next item on the list has already been chosen.

In the row for 32 the two totals are both 16, and that is no accident. The average is the point at which what is missing and what is left over cancel out. It is a good summary of the past and a poor limit, because it treats an hour that is missing as if it were an hour left over.

## Giving notice early can be worth more than reserving a lot
That table is missing a column: when the news arrives. Wagner moved his client meeting because he knew on Monday. Had he known on Friday, the meeting would already have taken place, without the study.

Put invented figures on the harm to whoever loses their place: 4 hours of rework if the notice comes on the day of the burst, 12 if it comes on Friday. Compare two teams. The first keeps 36 and gives notice at once. The second keeps 41, the worst week, and leaves the news until Friday.

$$ \frac{2}{7} \times 4 \approx 1.1 \qquad \text{against} \qquad \frac{1}{7} \times 12 \approx 1.7 $$

The team that bursts **twice** as often causes less expected harm, and also frees 5 hours a week for the list. The reversal happens whenever late notice costs more than double the immediate kind. This gives a priority to anyone with little energy for changing things: before arguing about the size of the reserve, agree **how soon** the person put off gets to know. That second agreement does not cost a single hour.

## A reserve for each type of request looks tidy and is expensive
At the next meeting, someone suggests splitting it: some room for faults and some for requests from other departments. That way, one type does not steal from the other. Open the same six weeks into two rows. The totals are those in the notebook; the split is invented.

| Week | 1 | 2 | 3 | 4 | 5 | 6 | 2nd worst |
|---|---|---|---|---|---|---|---|
| Faults | 4 | 21 | 10 | 15 | 20 | 9 | 20 |
| Requests | 18 | 14 | 18 | 26 | 10 | 27 | 26 |
| Together | 22 | 35 | 28 | 41 | 30 | 36 | 36 |

Apart, the two reserves add up to 46 hours. Together, 36. The ten-hour difference is more than the whole alarm test. The reason is that the bad weeks of one type seldom coincide with those of the other: in the second week faults were high and requests were low.

::: lema Keeping room for the worst week, separately, is never cheaper
Let $a_t$ and $b_t$ be the hours of the two types in week $t$. Then $\max_t (a_t + b_t) \le \max_t a_t + \max_t b_t$.
:::

::: demonstracao
In every week $t$ we have $a_t \le \max a$ and $b_t \le \max b$. Adding, $a_t + b_t \le \max a + \max b$. As this holds for every week, it holds for the one in which the sum is largest.
:::

Equality occurs only when the worst week of both types is the same. For the second-worst week the inequality usually holds and can fail in cases built on purpose, which is why the lemma is stated for the worst.

```svg alt="Six stacked columns of faults and requests. The single reserve sits at 36 hours; the sum of two separate reserves sits at 46" legenda="Each column is a week. When the blue grows, the purple tends to be low, and the total varies less than its parts. The solid line is the second-worst week of the total; the dashed one adds the second worst of each colour. The split is invented for the lesson."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">hours per week</text><rect x="22" y="198.4" width="28" height="15.6" fill="#6aaeff"/><rect x="22" y="128.2" width="28" height="70.2" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="36" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="62" y="132.1" width="28" height="81.9" fill="#6aaeff"/><rect x="62" y="77.5" width="28" height="54.6" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="76" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="102" y="175.0" width="28" height="39.0" fill="#6aaeff"/><rect x="102" y="104.8" width="28" height="70.2" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="116" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="142" y="155.5" width="28" height="58.5" fill="#6aaeff"/><rect x="142" y="54.1" width="28" height="101.4" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="156" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="182" y="136.0" width="28" height="78.0" fill="#6aaeff"/><rect x="182" y="97.0" width="28" height="39.0" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="196" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="222" y="178.9" width="28" height="35.1" fill="#6aaeff"/><rect x="222" y="73.6" width="28" height="105.3" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="236" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><path d="M14 73.6H266" stroke="#facc15" stroke-width="3"/><path d="M14 34.6H266" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="274" y="78.6" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">together: 36 h</text><text x="274" y="39.599999999999994" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">separate: 46</text><path d="M14 214H266" stroke="#a9b7c6" stroke-width="2"/><rect x="22" y="250" width="16" height="16" fill="#6aaeff"/><text x="46" y="263" font-size="15" fill="#e6edf3" text-anchor="start">faults</text><rect x="136" y="250" width="16" height="16" fill="#c084fc"/><text x="160" y="263" font-size="15" fill="#e6edf3" text-anchor="start">requests</text></svg>
```

The argument does not close the conversation. Pooling the reserve assumes that the same people can handle both types. If only one person knows how to deal with the machine, the others' free hour does not help. And a noisy queue can eat all the room. The practical decision: **pool the room and record the types separately**. One reserve, with the type marked on each line of the notebook. The hospital that tried both arrangements is in [aula:capreal].

## What happens when nobody swaps anything
The worst plan in the first pass was to accept everything in silence. It has a sum of its own. Suppose the team reserves 32, promises the other 88 and, when it bursts, takes nothing out: the excess moves into the following week and takes the place of promised work.

| Week | Unplanned | Above 32 | Accumulated delay, if what is left over is not used to pay it off |
|---|---|---|---|
| 1 | 22 | 0 | 0 |
| 2 | 35 | 3 | 3 |
| 3 | 28 | 0 | 3 |
| 4 | 41 | 9 | 12 |
| 5 | 30 | 0 | 12 |
| 6 | 36 | 4 | 16 |

Over six weeks, 16 promised hours did not happen, and nobody decided **which** ones. In practice chance decides: the item left behind is the one whose owner complains least. The alarm test is an excellent candidate, because alarms do not telephone. The explicit swap does not create a single hour. It turns a delay with no author into a choice with a name and a date.

# linhas
## Line 2: a notebook that anyone can bear to keep
The record Renata opened has a rare virtue: it existed for six weeks. Detailed records die in the second. The nursing card in Texas suggests why some survive. It fitted in a pocket, had six printed categories, asked for a word and a tick, went into a locked box at the end of the shift and **carried nothing that identified the person** [@stevens2016]. The research team did the adding up. Whoever was with the patient made a mark and carried on.

A team's notebook needs four questions, and each exists because of a decision.

| What to note | Example | The decision it feeds |
|---|---|---|
| Date of acceptance | Tuesday | Does it count towards the reserve? |
| Size, rounded | 14 h (in steps of 2 hours, or half a day) | How much to reserve |
| Where it came from | machine, sales department, regulation | Whom to talk to |
| Could it have been avoided? | yes: the alarm did not sound | What to repair at the source |

Notice what is not there: **who dealt with it**. That column would put the notebook to another use, comparing people, and then the answers would change. The study of the card raises this suspicion even about itself: some staff may have stayed out because they thought that shift, unit and date would reveal who had written [@stevens2016]. In a team of five, leaving out the name protects nobody completely. Say so out loud, and agree that the notebook stays with the team.

It is tempting to skip the notebook and extract everything from the system. The times at which code is recorded, for example, would show work out of hours. Maëlick Claes and colleagues studied 86 open-source projects and saw that two thirds of people follow office hours, with wide variation between projects and between individuals. Their conclusion is a warning: to see overload by that route, you would need to know what is normal **for each person** [@claes2018]. It is a more intrusive and less informative measure than asking.

::: limite What the notebook does not see
It counts what was accepted. The request turned down, what someone sorted out at night without saying, and what nobody asked for because they knew it was pointless all stay outside. If the notebook is calm and the team looks exhausted, believe the team.
:::

## Lines 3 to 6: what goes in on Monday, and until when it can change
The ordered list serves one purpose that only appears on Wednesday: it says **beforehand** what goes out first. If the order is agreed on Monday, calmly, Wednesday's swap starts from the end of the list, not from whoever sits furthest from the room.

It remains to decide when the list becomes firm. Industry has studied this under the name of freezing the production plan. V. Sridharan, William Berry and V. Udayabhanu simulated factories that froze part of the planning horizon, that is, allowed no changes within it. Freezing up to half the horizon had a small effect on cost, under a wide range of conditions [@sridharan1987]. The result comes from simulating a factory with stock, and your team holds no stock of ready-made answers. What carries over is the shape of the lesson: stability and response to change are not all or nothing. You can firm up the beginning and leave the end open.

The Scrum Guide chose a similar path and is usually half read. Many people repeat that "nothing changes in the middle of the cycle". The text says that no changes are made **that would endanger the goal** of the cycle, and that scope may be clarified and renegotiated with whoever answers for the product as more is learned [@schwaber2020]. What stays firm is the purpose. The list of items is negotiable.

For Clear Life, this fits into three bands:

- **The next two days** do not change, unless there is a risk to a patient or a legal deadline.
- **The rest of the week** changes by swapping: one goes in, one of similar size goes out.
- **From next week onwards**, the list is a queue, and changing the order costs nothing.

## Line 7: the rule avoids the same argument every Monday
"The reserve is the second-worst week in the notebook" has a quality that does not depend on the number. It was written when nobody was in a hurry. Without a rule, the reserve is decided every Monday by whoever speaks loudest, and the tendency goes one way: down.

A good rule has four parts. This is the text Clear Life could pin on the wall.

::: exemplo The reserve agreement, filled in
**How much.** We accept a burst in about two weeks out of seven. Today that means 36 hours of the 120.

**What for.** Work accepted after 10 am on Monday. Overruns on an item that was already on the list do **not** come out of here.

**If there is some left.** On Thursday at 2 pm, if there is room, we start the next in the queue. Today, the price study.

**If there is not enough.** Whoever coordinates offers Sílvia two swaps the same day. If she has not answered by the agreed time, the last item on the list goes out, and we tell whoever asked for it.

**Review.** First Monday of each month, with the new weeks. If the reserve goes above 48 hours, 40% of the week, we stop discussing its size and go after the source.
:::

The fourth part, what happens **if nobody answers**, is the one most often missing from such agreements. Without it, the silence of those who decide becomes the overtime of those who do the work. The 40% line repeats the limit in the architecture part of the first pass and is this lesson's choice. Google publishes a limit of its own, 50% of the time for operational work, measured as an average over a few quarters, and says that the average it observed was about 33%, with some people at 0% and others at 80% [@rau2016]. These are figures from one company reporting on itself. What is worth copying is having a written limit **and** looking beyond the average: 33% for the team may be 80% for someone.

## The swap conversation has four ways out, and "we will manage somehow" is not among them
The first pass showed the message to Sílvia, with two options. There are two more ways out, which people forget under pressure.

| Way out | What you say | When it works | The risk |
|---|---|---|---|
| **Swap** | "It goes in, and A or B goes out. Which?" | The request is worth more than something on the list | Always removing the same item |
| **Shrink** | "By Friday I can do the part that answers the inspector. The annex goes the week after." | The deadline applies to a part, not the whole | The second part never comes back |
| **Delay** | "It is first in Monday's queue." | Waiting costs little | Saying this about everything |
| **Decline** | "This is not ours. Department X does it." | It is outside what the team promises | The person is left with nobody |

**Shrinking** pays the most and is used the least. In the inspectorate's case, Renata can ask the inspector what has to arrive by the deadline. Suppose 9 of the 24 hours are enough for the legal date. With the hour of slack and the 8 from the alarm test, they fit, and the dashboard and the migration stay in place. The question "which part has a deadline?" turns a 24-hour request into one of 9 and another of 15.

The **order of the conversation** matters as much as the ways out. Five steps, in this sequence:

1. **Receive.** "I see. What is it for, and what happens if it arrives the week after?" Before that, no "yes" and no "no".
2. **Size it roughly.** "It looks like two to three days." A range already tells you whether it fits the reserve.
3. **Look at the reserve.** Does it fit? Accept it and write it down. The conversation ends here in most weeks, and that is what the reserve is for.
4. **Show the list.** It does not fit? Show what is under way, with the name of whoever is waiting for each item.
5. **Ask for the choice from someone who answers for both departments**, with a time to reply. Record it and tell whoever lost their place.

Step 5 holds a trap. If Wagner is asking and the item that goes out is Sílvia's, Wagner will always find the swap excellent. The choice has to come from someone who feels both losses. When there is no such person, take the decision to whoever is above the two, with the options ready: that is what [aula:escalar2] teaches.

```svg alt="Flow: a request arrives; if it fits the reserve, accept and note it; if not, show the list and offer to swap, shrink, delay or decline" legenda="Read from top to bottom. In most weeks the path ends on the right, in the green box. The other path has four ways out, and none of them is squeezing it in silently."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="100" y="12" width="200" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="37.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">a request arrives</text><path d="M200 52V78" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><rect x="100" y="80" width="200" height="40" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="105.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">does it fit the reserve?</text><path d="M300 100H346V146" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><rect x="296" y="148" width="96" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="344.0" y="174.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">accept,</text><text x="344.0" y="194.0" font-size="15" fill="#e6edf3" text-anchor="middle">note it</text><text x="338" y="90" font-size="15" fill="#34d399" text-anchor="middle">yes</text><path d="M150 120V146" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="168" y="140" font-size="15" fill="#fb8b8b" text-anchor="middle">no</text><rect x="12" y="148" width="270" height="62" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="147.0" y="174.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">show the list</text><text x="147.0" y="194.0" font-size="15" fill="#e6edf3" text-anchor="middle">and who waits for each item</text><path d="M147 210V236" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><rect x="12" y="238" width="90" height="38" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="57.0" y="262.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">swap</text><rect x="107" y="238" width="90" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="152.0" y="262.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">shrink</text><rect x="202" y="238" width="90" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="247.0" y="262.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">delay</text><rect x="297" y="238" width="90" height="38" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="342.0" y="262.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">decline</text><text x="200" y="304" font-size="15" fill="#a9b7c6" text-anchor="middle">whoever feels both losses picks, by a set time</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M200 52V80L150 120V148L147 210V238"/></circle></svg>
```

## Why explaining where a request came from changes its weight
Two people receive the same four-hour task. One hears: "I need you to type this in again". The other hears: "the old system went down, today's tests depend on this spreadsheet, and it is back next week". The work is the same, and the load is not.

Norbert Semmer and colleagues, in Switzerland, study what they call **illegitimate tasks**: those a person feels they should not have to do, because they are unnecessary or because they do not belong to their role. The example in the paper would suit any data team: re-entering information because somebody bought two systems that do not talk to each other. In three studies, such tasks were associated with more resentment and more strain, even after allowing for other problems in the workplace. In the third, they predicted resentment and irritation two months later, and the reverse path did not appear [@semmer2015].

A task is not illegitimate by nature. It depends on the context, and the context can be told. This gives whoever coordinates two duties. The first is to **explain** why the surprise exists, in one sentence. The second is harder: if no decent explanation is to be had, the task is a strong candidate for the "decline" way out. The study has limits that its authors state. All three samples are Swiss, and the third test did not control for other sources of stress.

## One way in, with one person at a time
If a request can arrive through anybody, the notebook never adds up. An automotive navigation team in Budapest went through this, and the account is rare because it gives figures from before and after.

The team kept a chat channel to help other teams in the company. In about six months there were 3,498 messages. Everyone watched the channel all day, and in the busy hours of the worst days a message arrived about every three minutes. The analysis showed no trend and no predictable day, and found that nobody had the role of answering. The change: one person a week at the door, in rotation, a page of frequent answers and a guide for the others on muting the channel [@kelemen2015].

Nine weeks later, the messages had **increased**: from 16 to 23 a day, on average. And the people in the team reported that they could work without interruption. Those at the door estimated spending between half an hour and eight hours in their week. Only 49% of the team's messages came from the person at the door, and this varied a great deal: in one week it was 16%, because that person knew the field less well and had to call on colleagues.

The case teaches three things at once. The total that arrives can grow while the harm shrinks. The rotation needs support, because not everyone knows everything. And "it does not show on our board" is not the same as "it does not happen". At Google, Dave O'Connor reaches similar advice and takes it further: the week at the door should be written off **as far as projects are concerned**, and if the project cannot wait a week, that person should not be at the door [@oconnor2016]. Put into the spreadsheet: in a team of five with one person at the door, the minimum reserve is already a fifth of the capacity, before any statistics.

## The channel signals urgency too, until somebody spoils the code
A door need not have only one bell. Manuel Wiesche interviewed 19 people from four development teams and noticed that they read urgency from the **medium** used: someone who walks into the room needs help now, a message in the chat tool asks for a quick reply, and what comes by e-mail or through the ticket system waits for the afternoon block. One person described the effect as turning the request into a planned interruption [@wiesche2021, p. 8].

The same study shows how this agreement breaks. In the team looking after an insurer's programs, the arrangement was to use the telephone only in very urgent cases. Some customers began to treat everything as urgent, rang at once and, if nobody answered, came down to the room [@wiesche2021, p. 6]. The urgent channel was free, and the next part shows why the outcome was predictable.

One of the teams also offers a modest yardstick, stated by the person who coordinated it: a cycle was good when more than 80% of the time went on what had been agreed at planning [@wiesche2021, p. 6]. It is one person's opinion, not a standard. It is of interest for what it does **not** ask: 100%.

## The monthly review asks where it comes from, not how much it came to
Once a month, add up the notebook by source and ask three questions, in this order.

1. **What here is failure demand?** Pick one source, only one, and put the repair on the **planned** list, with hours and an owner. If the repair waits for "when there is time", it competes for the reserve with the fires it was meant to prevent, and loses.
2. **What comes back on a date?** The report that "surprises" everyone at the end of each quarter can go on Monday's list from now on. It leaves the notebook and makes the reserve smaller and truer.
3. **What did we say yes to without needing to?** Requests accepted that nobody used.

Do not expect two or three causes to explain almost everything. On the Texas wards, the ten most common problems added up to between 32% and 43% of the total in each unit. The rest was a long tail of different things, and the paper warns of the fatigue of trying to repair them all [@stevens2016]. It is a good vaccine against the promise that "once the main one is solved, the surprises will stop". Some of them carry on, and the reserve carries on with them.

## What Brazilian regulation adds
Load is also a matter of safety at work. Brazil's Regulatory Standard 1, in the wording in force since 26 May 2026, tells organisations to include **work-related psychosocial risk factors** in their risk management, to consider working conditions under the ergonomics standard, and to consult workers about the risks they perceive [@nr1, items 1.5.3.1.4, 1.5.3.2.1 and 1.5.3.3]. The team's notebook is not the risk inventory the standard asks for, and does not replace it. Six months of a burst reserve are, however, a sign that the people in charge of safety at work need to know about. Brazil's limits on working hours also changed in October 2026, including who falls outside the control of hours: check [aula:sustentavel] before writing down how many hours the team has. How it applies to each company is for them and for the legal department, and [aula:burnout] deals with what to do when the strain has already arrived.

# quebre
## The field's most repeated figure says less than people claim
Almost every talk about unplanned work carries the same sentence: high-performing teams spend less time on it. The source is the DORA research, and the page is worth opening [@dora2026].

In 2016, high-performing teams said they spent 49% of their time on new work and 21% on unplanned work and rework. Low performers said 38% and 27%. From there come the phrases "29% more time on new work" and "22% less on unplanned work". Both are right as ratios ($49/38 = 1.29$ and $21/27 = 0.78$). In points, the differences are 11 and 6. Someone who reads "22% less" may picture a chasm where there are six points.

In 2018 the question was different, with more rows, and the result changed its appearance.

| Share of working time, 2018 | Elite | High | Medium | Low |
|---|---|---|---|---|
| New work | 50% | 50% | 40% | 30% |
| Unplanned and rework | 19.5% | 20% | 20% | 20% |
| Security issues | 5% | 5% | 5% | 10% |
| Defects reported by users | 10% | 10% | 10% | 20% |
| Customer support | 5% | 10% | 10% | 15% |

The row that carries the name "unplanned" is practically **the same** in all four groups. The difference lies in the three rows below it, which any team would call reactive work. Splitting the category made the famous finding leave one row and appear in others. It is the best example we know of why the definition is written before the counting starts.

There are three more cautions, all of them this lesson's. People **estimated** their own time, and the prediction part showed what happens to estimates from memory. The research is a snapshot: better teams may have fewer surprises, or fewer surprises may free time to improve, or a third thing, such as money, may cause both. And the page gives no margin of error, nor does it explain why the columns do not add up to 100%.

::: limite What can be used
The research supports the claim that teams which deliver well report more time on new work. It does not support a target. "We must get to 20% because the elite are at 20%" compares your notebook, which follows your definition, with other people's recollection under another definition.
:::

## "Eighty per cent of demand is failure"
The second famous figure comes from the other side, public services. A British report from 2014, by a network of community organisations with John Seddon's consultancy, states that failure demand reaches 80% of what comes to the door of health and social care [@locality2014, p. 16]. The same document gives 86% in a local study [@locality2014, p. 41] and, in agencies that advise the public, 40% to 60% [@locality2014, p. 17].

The attribution deserves attention: the 80% is presented as the consultancy's own analysis, and the consultancy teaches and sells the method for reducing failure demand. The report is rich in stories. One of them adds up, for 21 people with health problems, 79 demands on hospitals and 75 on general practice. What it does not offer is a rule of classification applied by two independent people, which would let somebody redo the sum.

The idea itself, on the other hand, survived examination by outsiders. Paul Walley, Pauline Found and Sharon Williams applied it to British primary care and concluded that it has value: the system generates failure demand through its own appointment practices, and part of it spills over to the emergency department. The abstract also records that the British government once required public managers to report this number and later gave up, and it lists barriers to its use, beginning with the poor understanding of demand [@walley2019].

The lesson for Renata's notebook is direct. The column "could it have been avoided?" is a **judgement**. Two honest people disagree about it. Use it to choose what to investigate, and do not turn it into a target or a percentage in a report. A team held to account for failure demand learns, within a month, to call everything value demand. The mechanism is in [aula:goodhart].

## A whiteboard showed that almost nothing was urgent
In 2016, a storage team at Google lost two thirds of its people in a short time, the manager included, for unrelated reasons. The load stayed. Requests piled up for months, and the account by Maria-Hendrike Peetz, Luis Quesada Torres and Marilia Melo describes two barriers the team met when it tried to cut. Dropping something already begun felt like wasting the effort made. And everything on the list seemed important [@peetz2018].

What they did would fit into an afternoon in your own office. They gathered everyone, wrote **all** the load on a board, including what nobody called a project, and decided item by item: reduce, hand over or eliminate. When in doubt, they dropped it and marked it for a second round of triage. In two days, the smaller team cleared months of backlog. Many of the requests were obsolete, repeated or less urgent than they claimed. And the finding that matters most here: when they went back to the "in doubt" list, **almost nothing** deserved to be resumed.

The second case in the same chapter is more uncomfortable. In Zurich, another team said it was overloaded. Management disagreed, and the account itself admits that the number of alerts had hardly changed from earlier years. Months later there were people falling ill, stalled promotions and distrust. What had changed was not in that count: two people fewer, new services nobody knew well and a three-day deadline for every request, which stole the rest after a shift. The text concludes that perceived load **is** load [@peetz2018]. One of the first remedies was to change the measure: not how many alerts, but how long a person still spent on them after the shift ended.

These are one company's accounts of itself, written by people who lived through the problem and solved it. Teams that tried the same and failed did not write a chapter. Even so, the second case corrects an excess in this lesson. The notebook is an argument, not the judge. If it says "normal" and people say "we cannot cope", the likeliest explanation is that it is measuring the wrong thing.

## The hidden buffer is quality
When the reserve is zero and nobody swaps anything, the list sometimes comes out whole all the same. Where did the room come from?

Wallace Hopp, Seyed Iravani and Gigi Yuen give an uncomfortable answer. Operations management knows three buffers against variation: spare capacity, stock and waiting time. In work where the person decides **when it is good enough**, there is a fourth: quality [@hopp2007]. The person cuts a check, replies more briefly, leaves out the reason why. Nobody gives notice, because nobody notices at the time.

The same model yields a result that cools down ready-made solutions. In this kind of work, adding capacity can even **increase** the queue, because with more slack people take more care [@hopp2007]. That is not a defect. It may be the best use of the slack. It is not what the spreadsheet predicted, that is all.

In practice, add to the monthly review a question no number answers: **"what did we stop doing properly in order to fit?"**. If the answer is slow in coming, that is because there is one.

## Slack has a bad side too, and pretending otherwise costs credibility
Anyone who defends the reserve needs to know the best argument against it. Sameer Hasija, Edieal Pinker and Robert Shumsky studied a centre that answered e-mails. Its production record was misleading, because when there was little work people went more slowly: there was an internal incentive not to let idleness show. To find the true capacity, the authors had to correct the data [@hasija2010].

Bring this to Clear Life. If the team keeps 36 hours and the week brings 22, the other 14 can vanish without anybody lying: the migration "took the chance to do it better", the spreadsheet was revised once more. The remedy is not surveillance. It is the "if there is some left" line in the agreement, with the next item already chosen and a set time to decide. And it is the honesty of recording the calm week too. A notebook that holds only bad weeks is a cry for help disguised as a measure, and the board ends up noticing.

## When saying "urgent" is free, everything becomes urgent
This is the commonest way for the rule to die, and it has an explanation that does not depend on bad faith.

::: teorema Free urgency is always declared; urgency with a swap is declared when it is worth it
Each department has a new request, whose waiting costs it $c > 0$, and already has on the list an item whose waiting costs it $s \ge 0$. Under the **no swap** regime, a request marked urgent goes in, and the one who loses a place is another department. Under the **swap** regime, it goes in and the department's own item goes out. Each department decides by its own cost. Then, with no swap, every department marks its request urgent. With a swap, it does so if, and only if, $c > s$ (in a tie, either will do).
:::

::: demonstracao
No swap: marking avoids the cost $c$ and adds no cost to the department, because the harm of the displacement falls on another. Marking is better whenever $c > 0$, whether $c$ is large or small.

Swap: marking avoids $c$ and causes $s$. Marking is better when $c - s > 0$, that is, $c > s$, and worse when $c < s$.
:::

The result can be read in two ways. The first is about atmosphere: when everything arrives as urgent, the cause is the price, not the character of those asking. The second is about limits: the swap only works like this if the item that goes out belongs to whoever asked, or if whoever chooses feels both losses. A department with no item on the list has nothing to swap. It is left out of the game precisely because it was not served before, and that is unfair. For such cases, keep a separate path with its own criterion (risk to people, legal deadline), decided by someone who is not a party.

## Who pays the bill that nobody wrote down
**Those who cannot say no.** The explicit swap protects those who have a voice. Someone on probation, an agency worker or a person who has already been punished for complaining will accept and do it at night. That is why a single way in and a written rule are worth more than a course on "learning to say no": they take the refusal off each person's shoulders.

**Those who are always put off.** Each quarter, add up how often each department lost its place. If it is always the same one, the rule is choosing by power, and the spreadsheet is lending that an air of neutrality.

**Those who become the data.** In the operations centre in Espírito Santo, the system recorded every command and every telephone call, and the record served to find who had missed the time target [@souza2007, p. 467]. One manager described the ideal profile as someone who decides quickly without mistakes, and acknowledged the contradiction in the same sentence. The researchers report tension and discomfort as an effect. The company already had the fullest possible record of unplanned work. It was serving the question "who took too long?", and not "how much room do you need?".

## When not to use this rule
- **The service is the unexpected.** An emergency department, a power company's duty desk, a public counter. There is no list to protect. What you size is the team on standby, with the queueing sums of [aula:little] and [aula:cauda].
- **The notebook holds fewer than four or five weeks.** Begin with a declared guess, a third of the week for example, write "guess" beside it and replace it with data as soon as there are any.
- **What arrives is growing month by month.** The sum assumes exchangeable weeks. With a trend, it guarantees less than it says. Use the recent weeks and treat the growth as the main subject.
- **There is a real crisis.** During a flood or an attack, nobody should be working out the second-worst week. Stop the whole list, give notice, and return to the rule afterwards.

# agora
## Exercises, from the notebook to the proof

::: exercicio 1. What goes in the notebook?
A neighbourhood library plans its week on Monday at 9 am. Say whether each case is planned or unplanned load, and whether it should come out of the reserve: (a) the monthly report, due this Friday, which everyone forgot until Wednesday; (b) the storytelling session, which took 5 hours and not 3; (c) the school that rang on Tuesday asking for a visit on Thursday; (d) a burst pipe; (e) a reader asking where the toilet is.
:::

::: solucao
(a) Unplanned by date of acceptance, because it went in on Wednesday, and it comes out of the reserve **this time**. As it has a fixed date, the monthly review should move it to the list for every last Monday. (b) Planned. The overrun is inside the item and belongs to the estimate, not the reserve. (c) Unplanned, without being urgent or a fault. It can be delayed, shrunk or swapped. (d) Unplanned and urgent. (e) It is an interruption. It lasts seconds and is not worth recording. If there are two hundred a day, it becomes a source: a sign is missing.
:::

::: exercicio 2. A workshop's reserve
A bicycle workshop recorded nine weeks of repairs with no appointment: 10, 14, 9, 22, 12, 17, 11, 15 and 13 hours. The team has 60 hours. (a) What is the reserve if the agreement is the second-worst week? (b) What is the chance of bursting next week? (c) And of getting through three weeks without a burst? (d) How many hours would be left for work with an appointment?
:::

::: solucao
(a) In descending order: 22, 17, 15, ... The second worst is 17. (b) $k/(n+1) = 2/10 = 20\%$. (c) $\binom{9}{2}/\binom{12}{2} = 36/66 \approx 55\%$. (d) $60 - 17 = 43$ hours.

All this assumes that the weeks are exchangeable. If the 22-hour week was the return to school and another return to school is coming, the assumption does not hold, and the reserve should look at the calendar.
:::

::: exercicio 3. Two reserves or one?
A data team has four weeks on record. Corrections: 8, 2, 6, 3. Questions from departments: 3, 9, 4, 8. Work out the worst week for each type, the sum of the two and the worst week of the total. What would it cost to split? In what situation would you split all the same?
:::

::: solucao
Worst: 8 and 9, sum 17. Weekly totals: 11, 11, 10, 11, and the worst is 11. Splitting would cost 6 hours a week.

Splitting is worth it if people cannot stand in for one another, for example if only one knows how to correct the night load. It is also worth it if one type has a noisy owner and the other protects people who do not complain. In that case the 6 hours are the price of the protection, and should be presented as such.
:::

::: exercicio 4. The smallest swap
A team has 2 hours of slack and these items not yet begun: A (12 h, asked for by Finance), B (7 h, Sales), C (5 h, Sales), D (4 h, Security). Sales asks for a new piece of work of 11 hours. (a) List the sets of items that open enough room and in which no item is dispensable. (b) Which would you offer first, and why?
:::

::: solucao
(a) $11 - 2 = 9$ hours have to be freed. Alone, only A does it (12). In pairs without A: B + C = 12, B + D = 11, C + D = 9. All of them do it, and in none of them would one item alone be enough. The trio B + C + D contains pairs that already do it. That makes four options: {A}, {B, C}, {B, D}, {C, D}.

(b) {B, C}. All of it belongs to Sales: whoever asks feels what they lose, and the urgency theorem says that the request then goes in only if it is worth it. {C, D} is the tightest in hours, exactly 9, and removes an item from Security, who asked for nothing and may not even find out. {A} moves the whole cost to Finance. If Sales turns down {B, C}, you have learned that the new work is worth less than the two that were already there.
:::

::: exercicio 5. The rule that corrects itself
The team replaces the sentence "we keep the second-worst week" with "we accept a burst in at most one week in five". Write $k$ as a function of $n$. What is $k$ with 6, 9, 14 and 24 weeks in the notebook? What happens with fewer than 4?
:::

::: solucao
We want the largest $k$ with $k/(n+1) \le 1/5$, that is, $k = \lfloor (n+1)/5 \rfloor$. With $n=6$, $k=1$. With $9$, $k=2$. With $14$, $k=3$. With $24$, $k=5$.

With $n < 4$, $k = 0$: none of the recorded weeks works as a guarantee at that level. Even keeping the worst of three weeks, the chance of a burst is $1/4$. The honest answer is to declare a guess larger than the worst week, or to accept a higher risk until the notebook grows.
:::

::: exercicio 6. Ties and the direction of the inequality
Rounded hours produce ties, and the theorem excludes them. Show that, when ties are possible, the chance of next week **going above** the $k$-th largest recorded week is **at most** $k/(n+1)$.
:::

::: solucao
Break ties by lot: give each week a random number, independent and continuous, and sort by hours and, in a tie, by that number. The $n+1$ weeks remain exchangeable, now without ties. By the theorem, the chance that next week lies, in the new order, above the $k$-th recorded one is exactly $k/(n+1)$.

Let $r$ be the $k$-th largest number of hours on record. If next week has **strictly** more hours than $r$, it also lies above the $k$-th recorded week in the new order, because the number drawn only decides between equals. The event "really going above" is contained in the event "lying above in the new order". So its probability does not exceed $k/(n+1)$.

In practice: rounding the hours never makes the guarantee false. It makes it conservative.
:::

## A qualifying case: the teaching hospital and the two truths
::: exercicio 7. Who is right?
The data department of Ipê Amarelo teaching hospital, which is fictional, has 8 people and 240 useful hours a week. Its coordinator, Dalva, took the board a notebook of eight weeks: 88, 95, 102, 97, 110, 108, 119 and 121 unplanned hours. She asks to cut the project list in half. The director, Heitor, hired a consultancy, whose report makes four statements:

1. "The average is 105 hours, or 44% of the time. The world benchmark for elite teams is about 20%. The team is well below standard."
2. "80% of this demand is failure and can be eliminated."
3. "We recommend recording hours per person, in order to identify the bottlenecks."
4. "With a target of 48 hours a week, the team recovers 57 hours for projects."

Further facts. Four weeks ago, two health centres began sending requests to the department. One analyst, Íris, handles alone everything that comes from intensive care. Three people told Dalva that they work on Sundays, and the notebook does not show it. A mandatory report for the state health department is due in five weeks and needs 120 hours.

Write the reply to the board in no more than two pages. Deal with: (a) what the notebook allows you to predict; (b) the four statements; (c) what to do over the next five weeks; (d) what you do not know.
:::

::: solucao One defensible answer, with comments
**(a) What the notebook says.** The sum is 840 and the average, 105. The consultancy did the sum right and read it wrong. The sequence **rises**: the first four weeks average 95.5 and the last four, 114.5. With a trend, the weeks are not exchangeable, and the second-worst rule (119, with a nominal chance of $2/9$) promises more safety than it has. The arrival of the two health centres coincides with the step. A prudent reserve starts from the latest weeks: 121 is the minimum, and something like 130 is a declared guess. About 110 hours a week remain.

**(b) The statements.** *First:* it compares the notebook, which counts everything accepted after Monday, with a survey in which people estimated their own time in another category. In that same survey, in 2018, all four groups reported about 20% in that row, including the worst performers. It does not separate the elite from anybody. *Second:* the figure comes from another service and from those who sell the method. Ask for 40 of the hospital's own requests to be classified by two people separately. *Third:* a column per person would change what gets written down, and the bottleneck is already known without it: Íris. *Fourth:* it confuses a target with capacity. Writing 48 does not make the health centres ring less. The quickest way to meet the target is to stop recording.

**(c) Five weeks.** The state report goes first, at 24 hours a week. One person a week stays at the door, in rotation, and that was already inside the 130 hours. A second person works alongside Íris on the intensive care requests from the first week. Sunday work stops, and what it covered goes back into the notebook: expect the number to **rise**, and tell the board beforehand. The remaining 86 hours go to the projects, in the order the board signs. Dalva's request points the right way and overstates a little: projects used to have 135 hours on average and now have 86, a cut of 36%. Present this as an ordered list, not as a percentage. The two new health centres are the main subject: someone decided to widen the service without deciding where the time would come from. That decision has to be taken now, with a name to it.

**(d) What is not known.** How many Sunday hours there are. Whether the rise continues or was a single step. How much of what arrives could be avoided.

**Another answer also holds up:** send the two health centres' requests back for five weeks, with a date to resume. It protects the report and the people. It costs the trust of those who have only now arrived and may delay patient care, which calls for someone from the clinical side to look at each request.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Use of the notebook | Applies the rule and gives 119 | Notices the rise | Links the rise to the health centres and says why the guarantee fails |
| Outside benchmark | Accepts or rejects it wholesale | Says the definitions differ | Shows that the source itself does not separate the groups in that row |
| People | Do not appear | Mentions Íris and the Sundays | Treats the Sundays as missing data and protects those who spoke |
| Decision | "We need more people" | An ordered list with hours | Gives a price and an alternative, and hands the board the decision that is theirs |

## A research project that fits in one term
**Question.** Does showing the swap to the person asking change how many requests arrive as urgent, or only who gets served?

**Method.** Interrupted time series in 10 to 14 teams from different fields, with staggered entry: all keep the notebook for eight weeks, and the swap rule begins on dates drawn by lot. Register the protocol beforehand.

**Data.** Requests per week, share marked urgent, time to a reply and three short questions to the team every fortnight, one of them "did you work out of hours?". Nothing per person.

**Analysis.** Compare each team with itself, before and after, and with those that have not yet begun. The urgency theorem predicts a larger fall in the urgent share among departments that have items on the list than among those that have none. If the fall is the same in both, the price explanation is wrong.

**Threats to validity.** Requests may change channel and not disappear: count what comes in by other routes as well. The notebook changes the behaviour of those who keep it, which is why the first eight weeks serve as a baseline. Teams that agree to take part may be the ones that already talk well.

**Ethics.** Consent from each person, including those who ask. The report goes back to the team first.

# lembrar
## What is firm and what is a bet
**This is proved**, under the stated assumption: the chance that next week goes above the $k$-th worst of $n$ is $k/(n+1)$, and with ties it is at most that. The average is a poor limit. Pooling the reserve never asks for more than splitting it, when you keep room for the worst week.

**This is measured, in other places:** people speed up under load and pay for it later [@kc2009]. Noting things on the spot catches part of what happens [@stevens2016]. Tasks that seem senseless wear people down more [@semmer2015]. None of these studies was done with teams like yours.

**This is a bet of this lesson:** that the explicit swap reduces false urgency, and that a notebook without names survives for months. The argument is good. The field test is still missing.

## The underlying debate: protect the plan or throw the plan away?
On one side are those who freeze. A firm list lets others organise themselves, and change has a cost that the person asking does not see. On the other are those who say that a weekly list is born old: the right thing would be to pull one item at a time, in the order of the day, and never promise a week at all. That is the path of [aula:kanban], and in it the question "is it planned?" almost disappears.

Ergonomics adds a third voice. For it, both sides argue over the prescription and forget the activity: what keeps the service standing is the adjustments people make all the time, and what should be protected is the **margin** to make them [@abrahao2000, p. 53].

Where each voice is right depends on who is waiting. If another team organises its own week around your list, the promise is worth its cost. If nobody does, pulling one item at a time gives the same result with less ceremony. And in both cases, a week with no margin is a week in which quality pays the difference.

## Three open questions and how to investigate each
::: aberto How much of a data team's work is, in fact, unplanned?
**Why it is open:** in this search we found questionnaire estimates, with definitions that vary from one year to another [@dora2026], and no independent measurement with a published rule of classification.
**Method:** a pocket notebook in volunteer teams, with a sample of days accompanied by an observer, as the nursing study suggests in order to know how much the record misses.
**Data:** hours by date of acceptance and by source, with agreement between two people who classify.
**Threat:** the observer's presence changes what people do and what they ask for.
**What would change the conclusion:** if the notebook caught almost everything, the upward correction this lesson recommends would be unnecessary.
:::

::: aberto Does the rotation at the door reduce the load or concentrate it?
**Why it is open:** the Budapest case reports an improvement with nine weeks of data, one team and simultaneous changes in the company. The text itself asks for more cases before generalising [@kelemen2015].
**Method:** teams that adopt the rotation on dates drawn by lot.
**Data:** time spent by whoever is at the door and by those who are not, with sleep and energy reported in that week and the next.
**Threat:** the week at the door may be worse than the sum of the interruptions it prevents, and that only shows if someone asks the person who is there.
**What would change the conclusion:** tiredness that drags into the following week would call for shorter turns.
:::

::: aberto Is failure demand a reliable category?
**Why it is open:** the authors who defend it in health care say that more research is needed to know how to use it well [@walley2019].
**Method:** two trained people classify the same 200 requests without talking, and agreement is calculated with the index explained in [aula:capacidade].
**Data:** real requests, with identities removed.
**Threat:** real requests are seldom one thing only.
**What would change the conclusion:** low agreement would demote the "avoidable?" column from a measure to a topic of conversation.
:::

## What would make this lesson change its advice
- A study showing that teams with an explicit reserve deliver less **and** work out of hours as much as the others.
- Evidence that people respond to the swap by hiding requests, not by reconsidering them.
- A notebook, yours, in which the second-worst week bursts far more often than the theorem predicts. That would say that the weeks are not exchangeable there, and that another sum is needed.

## For Monday
1. Open a sheet with four columns: date of acceptance, size, source, avoidable. No names.
2. Write down a guess for the reserve and mark it as a guess.
3. Agree **one** sentence with whoever decides: "if it does not fit, I will offer two swaps the same day". Agree also what happens if nobody replies.
4. Choose who stays at the door this week.
5. Put the first review in the diary, a month from now, with a question written down: what did we stop doing properly in order to fit?

The sentence that sums it all up fits on one line: **you do not choose what arrives unannounced, and you do choose what goes out because of it.**
