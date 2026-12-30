# ideia
## An event gets resolved; an explanation has to hold up
In the first pass, incident and problem appeared as two jobs. It is worth going one step further down: they are two kinds of thing. An incident is an **event**. It has a start and an end, and it is over when the service returns. A problem is a **supposition about what connects events**. It has no fixed hour, and it is over only when someone shows that the connection has been broken.

The difference explains why so many teams get muddled. "Solved" means one thing for the event and another for the supposition. When Ivo wrote "solved", he meant the first. Keila read the second.

::: definicao Four records, in this lesson
**Incident:** an interruption or worsening of the service, with a start, an end and someone affected.

**Problem:** the cause, still unknown or only suspected, of one or more incidents, with an owner and an open question.

**Workaround:** a known way of getting the service back without removing the cause.

**Known error:** a problem whose cause is understood and has not yet been removed. It has a workaround, an owner and a written decision on whether to fix it or live with it.
:::

The definition of a problem comes from the ITIL tradition. Fabiano de Carvalho, in a master's dissertation at the Federal University of Pernambuco, quotes the 2007 service operation book, for which a problem is the unknown cause of one or more incidents. He adds the practical rule that follows: the record stays open even after the workaround, until the cause has been determined [@carvalho2011, p. 2]. PeopleCert's current public pages, cited in the lesson, do not give the definition in full. The complete text of the practices is paid for, and we have not read it.

The fourth record is the one teams most often lack. Without it, a fault that is understood and not fixed has no home. It is no longer a mystery, so it leaves the problem list. It is not happening now, so it is not an incident. It vanishes, and returns on a Friday night. The part on what goes wrong tells of a known error list that existed, was good, and was treated as irrelevant before a court.

```svg alt="Three incident boxes joined by lines to a single problem band, which leads to a known cause and from there to two quiet cycles or a known error" legenda="At the top, three short events. Below, one question that lasts longer. Once the cause is known there are two honest ways out: check the fix, or own up to living with it."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">incidents: end when it is back</text><rect x="20" y="42" width="72" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="56" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">50 min</text><path d="M56 78V122" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><rect x="110" y="42" width="72" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="146" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">45 min</text><path d="M146 78V122" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><rect x="200" y="42" width="72" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="236" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">40 min</text><path d="M236 78V122" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 4"/><rect x="20" y="124" width="364" height="44" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="120" y="151" font-size="15" fill="#e6edf3" text-anchor="middle">same cause?</text><text x="300" y="151" font-size="15" fill="#e6edf3" text-anchor="middle">cause known</text><path d="M190 146H232" stroke="#facc15" stroke-width="3"/><path d="M244 146l-12 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M194 146H236"/></circle><path d="M300 168V194" stroke="#34d399" stroke-width="3"/><path d="M300 206l-6 -12h12z" fill="#34d399"/><rect x="206" y="208" width="178" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="295" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">two quiet cycles</text><path d="M250 168V188H110V194" fill="none" stroke="#c084fc" stroke-width="3"/><path d="M110 206l-6 -12h12z" fill="#c084fc"/><rect x="20" y="208" width="170" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="105" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">known error</text><text x="16" y="274" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">problem: ends when it is checked</text></svg>
```

## Medicine calls something else a problem, and the difference teaches
Anita Tucker and Amy Edmondson observed 26 nurses in nine hospitals over 239 hours. They separate **error** from **problem** by a criterion that ITIL does not mention: what the person working is aware of. An error happens without the person noticing at the time. A problem is the lack that they do notice, because it interrupts the task: the linen that never came, the broken equipment, the missing information. Of the failures observed, 86% were problems rather than errors [@tucker2003, p. 57].

In that language, a "problem" is what Ivo lives through at the station, and ITIL would call it an incident. What matters comes next. The authors divide the response into two orders. The **first order** gets the task going again. The **second order** also does something about the cause, however small, such as telling the person who can change what failed. They compare the pair to an older idea from Chris Argyris and Donald Schön, single-loop and double-loop learning [@tucker2003, note 15].

| Question | ITIL | Tucker and Edmondson |
|---|---|---|
| What is a "problem"? | A cause behind incidents | A lack that interrupts the work |
| Who sees it? | Whoever puts the records together | Whoever is doing the task |
| What separates the two jobs? | The object: service or cause | The response: restore, or change something too |
| Where does it tend to stall? | At the investigation nobody starts | At the warning nobody gives |

The two views complete each other. ITIL assumes that the records exist and asks what to do with them. The researchers show that most of what recurs never becomes a record. A team that reads only the first builds an elegant process on data that never arrived.

## Restarting works for a reason, and the reason has been measured
There is a theory behind what Ivo does. In 1985 Jim Gray, at Tandem, analysed the failures reported by customers from more than 2,000 systems over seven months, and wondered why so many disappeared on a second attempt. His answer separated two creatures. A **solid** fault fails whenever the same conditions are repeated. An **elusive** fault depends on a rare combination of timing, load and state, and disappears when you start again from scratch. Gray called the first kind Bohrbugs and the second Heisenbugs, with a physicist's humour [@gray1985, p. 11-12].

In a small test, he examined the error log of a printing program on a few dozen systems. Of 132 failures, only one happened again on the second attempt [@gray1985, p. 12]. The number comes from one program at one company, and the author himself says he would like to measure it better. The idea has outlived the number.

The family grew. Michael Grottke, Allen Nikora and Kishor Trivedi sorted the faults in the on-board software of 18 Nasa space missions into three types. Solid ones are isolated in testing. Elusive ones may need nothing more than another attempt. And there is a subgroup that **ages**: the chance of failing grows with time switched on, and there it pays to act beforehand [@grottke2010]. We read the abstract of this study, not the proportions.

This changes how the first pass reads. Restarting resolves the incident **because** it wipes the state that was causing the failure. The same action wipes the evidence. The workaround that works best is the one that hides the cause most.

## Knowing the words does not separate the jobs
Marko Jäntti and Aileen Cater-Steel worked with three technology service providers in an action research study published by the University of São Paulo's information systems journal. Telling incident, request and problem apart was among the greatest difficulties in all three [@jantti2017, p. 212]. The study does not measure an effect, and the authors warn that three cases do not speak for every company [@jantti2017, p. 214].

Their most useful recommendation is about people rather than vocabulary. If the same person answers the phone and looks after problems, firefighting is quite likely to win every time [@jantti2017, p. 213]. There is a queueing reason behind it. The phone has someone waiting on the line, and the investigation does not. Any work with nobody at the other end loses to work that has somebody.

This has a consequence for your team: the border between the two jobs needs to show in the **diary** before it shows in the system. Two hours a week when Ivo does not answer calls are worth more than a new field called "problem". How to protect those hours is the subject of [aula:tempofoco].

## Six neighbours, six questions
| Subject | The question it answers | Lesson |
|---|---|---|
| Incident response | Who does what while it is down? | [aula:incidente] |
| The write-up after an incident | What happened **this time**, without blame? | [aula:aposincidente] |
| Problem | What connects **several** times? | this one |
| A3 | How do we go from problem to cause to test on one sheet? | [aula:a3] |
| Pareto | In what order should we attack, given a criterion? | [aula:pareto] |
| Risk | What has not happened yet and could? | [aula:registrorisco] |

The most useful border is the one in the middle. The write-up looks at one event in depth. The problem looks at several with patience. Ten excellent write-ups can live in ten folders without anyone noticing that they tell the same story. This lesson looks after what appears only when they are set side by side.

# imagine
## The breaker is the defence, not the defect
**Where it is right.** Resetting was the correct answer each night, and the question on the fifth night could be asked only because someone remembered the other four. Without memory, every trip would be the first.

**Where it misleads.** The story suggests that the oven with the iron "is" the cause. Half the sum is missing: on how many nights were both on and nothing tripped? If there were twenty, the pair no longer explains it alone. There may be an overheated wire, a tired breaker or a fridge that starts at the same hour. The question about the other four nights looks only at the trips, and the part about Ivo's check shows why that is not enough.

**What it hides.** The breaker tripped to protect the house. Anyone who treats the trip as the defect has a cheap fix to hand: fit a stronger breaker. The lights stop going out, the incident count falls to zero, and the wire starts to heat up without warning. A problem record needs to say whether the change removed the cause or silenced the alarm. Both produce the same handsome chart.

Nor does the story say who gets up to reset it. If it is always the same person, they have known for days what the others found out on the fifth night.

# preveja
## Three measures, three champions, and electricity has been here before
On Keila's sheet, times, longest outage and total pointed to different failures. It looks like a quirk of the example. Brazil's electricity regulation met the same deadlock and decided not to choose.

The National Electric Energy Agency tracks three indicators for each consumer. DIC adds up the time without power. FIC counts how many times it went off. DMIC looks at the longest interruption. Eduardo Hassin, in a master's dissertation at the Federal University of Itajubá, explains the role of the third: it stops anyone being left in the dark for a whole stretch, even if the month's total looks fine [@hassin2003, p. 54]. The dissertation dates from 2003 and analyses the rule of that time. The limits have changed since; what interests us here is the design.

| What is measured | In electricity | On Keila's sheet | Who would choose it |
|---|---|---|---|
| How many times | FIC | Display, 5 | Whoever staffs the desk |
| The longest | DMIC | Website, 90 minutes | The directors |
| The total | DIC | Top-up, 135 minutes | Whoever is stuck at the station |

The lesson for the meeting is to stop asking which measure is the right one. Each protects somebody. The error of prediction is to think that a list ordered by the measure you follow shows what the others feel.

## People in the middle of the work patch it and carry on
Ask a team whether it usually goes after the cause, and most will say yes. Observation tells another story. The nurses followed by Tucker and Edmondson applied the same rule to 93% of problems: do what is needed to continue the care, and nothing more [@tucker2003, p. 61]. The criterion for a second-order response was generous. A plain warning counted. Even so, only 7% of responses passed [@tucker2003, p. 62].

Nobody there was careless. Time was short, and the person being cared for was in front of them. The study is qualitative, carried out in the United States with 26 people; the exact proportion does not transfer to a bus company. The mechanism does: whoever fixes things fast is thanked on the spot, and whoever gives a warning gets, with luck, a meeting.

## The sheet counts who rang, and many people do not ring
Another prediction that fails: "if it were serious, someone would have complained". Gray already doubted this in 1985. He estimated that the reports covered about half the outages, and that the missing ones were chiefly those caused by customers themselves, because whoever brings the system down is less inclined to say so [@gray1985, p. 5-6].

Twenty-four years later, Intel's technology department stopped waiting for calls and began collecting crash records from the computers. It discovered that the antivirus software had caused around 70,000 additional crashes while the service desk was still hearing few complaints [@intel2009, p. 5].

The silence of people who use a service has many translations. "All is well." "I gave up telling them." "I thought it was my fault." At the bus station, the person who cannot top up and walks instead never reaches Keila's sheet. Before you order the piles, ask what never became a slip of paper.

## A month's sheet says less than it seems
One more mistaken prediction is to treat the month's count as a portrait of the system. The website went down once. How many times a month does it go down, on average?

If the failures arrive at random, at a constant rate, a single one in a month fits very different averages. The 95% interval worked out by the exact method for counts gives:

| Failure | Times in the month | Compatible monthly averages |
|---|---|---|
| Website | 1 | from 0.03 to 5.6 |
| Top-up | 3 | from 0.6 to 8.8 |
| Display | 5 | from 1.6 to 11.7 |

The three intervals overlap. With one month alone, you cannot even claim that the display fails more often than the website. The order on the sheet is a good reason to start with the top-up and a poor reason for a row. Keep the sheet: three months will narrow the table more than three meetings.

## Silence convinces too quickly
The last prediction is the one made that quarter in the other city: quiet days have passed, so it is over. Clare Patterson, Jason Nurse and Virginia Franqueira interviewed 34 security practitioners from organisations operating in the United Kingdom. They asked how people knew that they had learnt from an incident. Nobody reported that their organisation assessed it on purpose. Many cited the fact that the incident had not happened again [@patterson2024, p. 5].

Silence is evidence. Its worth depends on a question that almost never appears in the record: during that period, did the failure **have a chance** to happen? The part on how it works inside turns that question into a number.

# rodar
## Grouping is classifying, and the wrong class splits the pile
Keila stacked slips of paper. In a company with a thousand records a month, the pile is made by a word in a field, chosen in a hurry by whoever answers. That is where problems get lost.

Michael Hsu interviewed 23 support professionals in New Zealand and Australia about what gets in the way of problem management. Eighteen of them rated each difficulty from 1 to 10. First place went neither to money nor to tools. It went to the quantity and quality of the information gathered, with an average of 8.5. Money came 21st out of 23, with 6.72, and tools right behind it [@hsu2011, p. 63]. It is the opinion of a small group from few companies. The same dissertation cites a Dutch study in which 30% of incidents were coded wrongly, which stopped the process from working [@hsu2011, p. 37].

Do the sum with that 30%, assuming the errors are independent. The top-up failed three times. The chance of all three slips landing in the right pile is $0.7^3 = 0.343$. In two months out of three, Keila's pile would hold two slips at most, and the top-up would lose to the website. The sum would be right, and the name would be wrong.

Carvalho attacked the same point at a Brazilian technology services provider. He built a tool that cross-checks the records and looks for suspicious categories. He reports that the average number of problems concluded rose from 1.25 to 1.50 a month, an increase of 20% [@carvalho2011, p. 82]. Read that slowly: it is one extra case every four months, at one company, with no comparison group. The proposal is useful, and the number does not prove it.

Three habits hold the whole pile together, with no new tool:

1. **Write the symptom, not the diagnosis.** "Top-up does not confirm, error 504" brings slips together. "Unstable network" drives them apart, because it is a guess.
2. **Keep the category provisional on opening and check it on closing.** Whoever closes it knows more than whoever opened it.
3. **Reread the "other" pile once a month.** The new problem lives there, because it does not have a name yet.

::: exemplo What to compare on two slips
Do not look for identical wording. Look for four matches: the same symptom as seen by the person using it, the same part of the system, the same moment in the cycle (time, day of the month, after a release) and the same workaround that worked. Two are enough to deserve a staple. The last item is the most forgotten: if the same action brings the service back, perhaps it wipes the same state.
:::

## A wrong merge costs something different from a wrong split
Any pile can fail in two ways. Merging things that differ sends Ivo after a cause that does not exist. Splitting things that match leaves three slips in three drawers. The wish to be right always hides a choice: which of the two errors would you rather make?

Let $p$ be your confidence that two records share a cause. A wrong merge costs $J$, and the chance of that error is $1-p$. A wrong split costs $S$, with chance $p$. Merging is the cheaper choice when $(1-p)\,J < p\,S$, that is, when

$$ p > \frac{J}{J+S} $$

A wrong staple comes out in ten minutes. A problem nobody sees may cost three more mornings of queues. If $S$ is nine times $J$, merge from 10% confidence upwards. That is why this lesson's advice is to staple early and unstaple without embarrassment.

The sum turns inside out in one place: the **conclusion**. Closing three records because "it is the same fault we already fixed" is also a merge, and there the error is expensive. The same pair of slips asks for low confidence to open the investigation and high confidence to close it.

## When to stop restarting and start investigating
After two failures, investigating looks excessive. After ten, it looks late. There is a reasonable point in between, even without knowing how many more times the failure would return. Computer science studies this situation as the ski rental problem: each day you either rent for a little or buy once and for all, without knowing how many snowy days are left.

Swap the skis. Each return of the failure costs $b$: the queue, the restart, the phone calls. Investigating and fixing costs $B$, once only. The service has to come back at each failure, so $b$ is paid in any case. The choice is at which of them to start the investigation.

::: teorema Investigate when the workarounds add up to the cost of investigating
Let $k$ be the smallest whole number with $k\,b \ge B$. Whoever investigates right after failure number $k$ never spends more than double what they would have spent knowing the future, provided the investigation works.
:::

::: demonstracao
Let $N$ be the number of failures that would happen with no fix. Someone who knows the future has two good choices: never investigate, for $N b$, or investigate right after the first failure, for $b + B$. The best spend is $O = \min(Nb,\ b + B)$.

**If $N < k$**, the rule never investigates and spends $Nb$. Since $Nb < B$, that is also the best spend. The ratio is 1.

**If $N \ge k$**, the rule spends $kb + B$. By the choice of $k$, $(k-1)b < B$, that is, $kb < b + B$. And $Nb \ge kb$. So $O \ge kb$. The ratio is at most $(kb + B)/(kb) = 1 + B/(kb)$. Since $kb \ge B$, it does not exceed 2.
:::

The factor of 2 is the smallest a fixed rule can guarantee when each return is cheap next to the investigation. Anna Karlin and colleagues showed that drawing the moment at random, from a certain distribution, brings the guarantee down to about $e/(e-1) \approx 1.58$ [@karlin1994]. The paper is about computer memory, and the translation to support work is this lesson's. Nobody is going to draw lots for investigations in the meeting. The value of the idea lies elsewhere: **the rule asks for no forecast at all**, only two costs.

::: exemplo The top-up, with invented costs
Each top-up outage takes 5 hours of work, adding up Ivo, the desk and the refunds. Investigating and fixing would cost 14 hours. The rule gives $k = 3$, because $3 \times 5 = 15 \ge 14$. The third outage is the time to start, and that is what Keila did.

If the investigation cost 40 hours, the rule would say wait for the eighth. Before you accept that, check $b$. Did it count the people in the queue? Anyone who measures only support time finds every workaround cheap.
:::

```svg alt="Bars of hours spent for 1 to 6 failures: following the rule, 5, 10, 29, 29, 29 and 29; knowing the future, 5, 10, 15, 19, 19 and 19" legenda="A 5-hour workaround, a 14-hour investigation. The worst case is the failure that stops by itself right after the third: 29 against 15, less than double."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M44 226H388" stroke="#263241" stroke-width="1"/><text x="38" y="231.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M44 170H388" stroke="#263241" stroke-width="1"/><text x="38" y="175.0" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M44 114H388" stroke="#263241" stroke-width="1"/><text x="38" y="119.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M44 58H388" stroke="#263241" stroke-width="1"/><text x="38" y="63.0" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><rect x="62" y="198" width="20" height="28" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="84" y="198" width="20" height="28" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="83" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="117" y="170" width="20" height="56" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="139" y="170" width="20" height="56" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="138" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="172" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="194" y="142" width="20" height="84" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="193" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="227" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="249" y="120" width="20" height="106" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="248" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><rect x="282" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="304" y="120" width="20" height="106" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="303" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><rect x="337" y="64" width="20" height="162" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><rect x="359" y="120" width="20" height="106" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="358" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><text x="216" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">failures that would happen</text><rect x="24" y="286" width="14" height="14" rx="2" fill="#facc15" stroke="none" stroke-width="2"/><text x="44" y="298" font-size="15" fill="#e6edf3" text-anchor="start">following the rule</text><rect x="214" y="286" width="14" height="14" rx="2" fill="#34d399" stroke="none" stroke-width="2"/><text x="234" y="298" font-size="15" fill="#e6edf3" text-anchor="start">knowing the future</text><text x="44" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">hours spent</text><text x="193" y="48" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">investigate at the 3rd</text></svg>
```

::: limite Three things the rule does not see
**The investigation may fail.** If each attempt finds the cause with chance $p$, learning nothing from the one before, the expected cost becomes $B/p$, and the starting point moves later.

**The next one may be worse.** The rule assumes that every return costs the same. When the failure could injure someone, leak data or hold up wages, investigate at the first.

**Opening the record costs minutes.** The rule decides when to **investigate**. The record is born at the second occurrence, or there will be no total to compare.
:::

## How much of the pain does the decision-maker feel?
The rule of totals has an uncomfortable corollary. Suppose the person deciding sees only a fraction $\alpha$ of the cost of each return. A manager sees the support hours and does not see the queue. The rule is the same, with $\alpha b$ in place of $b$. They start at failure number $B/(\alpha b)$, rounded up. **Whoever feels a fifth of the pain waits for five times as many failures.**

They are neither wicked nor careless. They are applying a good rule well to an incomplete number. With the top-up, support spends 40 minutes per outage and the desk, with the refunds, spends more than four hours. If Ivo's sum holds only the 40 minutes, against 14 hours of investigation, he would start at the 21st outage.

Debating the company's culture settles little here. Putting the desk's number on the sheet settles a good deal. It is the same move as in the exercise about the school office, further on.

## Investigate in steps, with a price on each
Saying "let's investigate" tends to frighten people because it sounds like a month's work. You can nearly always buy information in instalments.

| Step | What you do | Typical cost | When to stop here |
|---|---|---|---|
| 1. Staple | Link the records, give a name and an owner | 10 minutes | Only twice, and not serious |
| 2. Table | Compare moments with and without the failure | 2 hours | No factor separates the two |
| 3. Trap | Save the state before the next restart | Half a day | The trap has caught nothing yet |
| 4. Provocation | Repeat the suspected condition in testing | Days | The failure appeared, and so did the cause |
| 5. Fix | Change, check and observe | Varies | The cycle passed in silence |

The costs are this lesson's orders of magnitude. The third step is the most neglected and the one that yields most against elusive faults. If the restart wipes the evidence, agree it with the shift: before restarting, one command saves memory, open connections and the latest messages. That is thirty more seconds of outage, bought with authorisation given **beforehand**, on a quiet day. In the middle of a queue, nobody will agree.

## The total hides the hour and the person
The note in the first pass was already suspicious: a minute at six in the morning is not worth the same as one at eleven at night. A multiplication can correct that. Instead of adding up minutes, add up **person-minutes**: the minutes down times how many people needed the service at that moment.

Suppose the top-up stops when 30 people are at the station and that the website, on the Monday, was serving 60. Then the top-up cost $135 \times 30 = 4{,}050$ person-minutes and the website $90 \times 60 = 5{,}400$. The order has flipped. With 40 people at the station, the top-up draws level at 5,400. The **tipping point** is the number the meeting needs to discuss: "the top-up deserves to come first if there are more than 40 people waiting". Dora knows the answer. The spreadsheet does not.

Not everyone loses the same. A person with no credit at six in the morning does not get to work. A person who could not open the website tries again in the evening. No weighting settles that fairly on its own. What the sum does is show where the judgement came in.

::: experimento One hour with your own records
Take the last hundred incidents. (1) Ask two people to group them into piles, without talking. (2) Compare the piles each one made and note where they disagree. (3) For the five largest, work out times, longest outage, total and, if you can, person-minutes. (4) Count how many of the five have an owner today. Take to the meeting only the answer to item 4 and the list of disagreements from item 2. The disagreements show which names need to change. Do not use the result to compare people.
:::

# linhas
## Ivo's table, read as a reviewer would read a study
In the lesson's challenge, the top-up failed on 3 of the 4 days with a network drop and on 1 of the 8 days without one. That is 75% against 12.5%. How much of that would chance produce alone?

Picture twelve cards, one per day, four of them marked "failure". If the network had nothing to do with it, the four days with a drop would be four cards drawn without looking. There are 495 ways of drawing 4 out of 12. Those that bring three failures or more number $\binom{4}{3}\binom{8}{1} + \binom{4}{4} = 32 + 1 = 33$. The chance is $33/495 = 1/15$, about 6.7%.

So the suspicion has grown stronger, and a pack with no secret would produce this once in fifteen. Add a doubt the number does not carry: how many suspicions did Ivo look at before stopping at the network? If he tested five, finding one that looks like this stops being surprising. Whoever reports "the suspicion" should also report the ones thrown out.

## Looking only at the bad days has already cost dearly
The table has four cells. The temptation is to fill in only the failure column, because that is the one with records. A quiet day generates no paper.

There is a case in which this absence was engraved in an official report. On the eve of the Challenger launch, in January 1986, people debated whether cold harmed the rings that sealed the rockets. The decision, and the path the information took, are in [aula:quemdecide]. What interests us here is the chart. The presidential commission showed that, looking only at the flights in which the rings had suffered, temperature seemed not to matter. There was damage in cold and in warm conditions. When the flights **without** damage were added, the picture changed. With the rings at 66 degrees Fahrenheit or above (about 19 °C), there was damage on 3 of 20 flights. At 63 degrees or below (about 17 °C), on 4 of 4 [@rogers1986, p. 145-148].

```svg alt="Two panels. In the first, only flights with damage: four cold and three warm. In the second, all of them: four of four cold and three of twenty warm" legenda="Each mark is a flight. In the top panel, cold and warm look alike. The empty circles, which had no damage report, are what change the reading."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">only flights with damage</text><rect x="12" y="38" width="150" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="174" y="38" width="214" height="58" rx="8" fill="#17202c" stroke="#fb923c" stroke-width="2"/><path d="M29 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M59 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M89 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M119 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M191 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M221 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M251 61l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="16" y="132" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">all flights</text><rect x="12" y="144" width="150" height="82" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="174" y="144" width="214" height="82" rx="8" fill="#17202c" stroke="#fb923c" stroke-width="2"/><path d="M29 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M59 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M89 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M119 179l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M183 165l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M203 165l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M223 165l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><circle cx="250" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="270" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="290" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="310" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="330" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="350" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="370" cy="172" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="190" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="210" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="230" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="270" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="290" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="310" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="330" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="350" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="370" cy="200" r="7" fill="none" stroke="#34d399" stroke-width="3"/><text x="87" y="248" font-size="15" fill="#6aaeff" text-anchor="middle">up to 17 °C</text><text x="281" y="248" font-size="15" fill="#fb923c" text-anchor="middle">19 °C or more</text><text x="87" y="270" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4 of 4</text><text x="281" y="270" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3 of 20</text><path d="M93 287l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="114" y="299" font-size="15" fill="#e6edf3" text-anchor="start">damage</text><circle cx="226" cy="294" r="7" fill="none" stroke="#34d399" stroke-width="3"/><text x="240" y="299" font-size="15" fill="#e6edf3" text-anchor="start">no damage</text></svg>
```

Redo the card sum: there are 24 flights and 7 with damage. The chance of all four cold flights falling among those seven is $\binom{20}{3}/\binom{24}{7} \approx 0.0033$, one in three hundred. The data was already in the building. What was missing was the column of days when nothing happened.

::: limite What this sum does not prove
It was done here, decades later, on a temperature split chosen by people who already knew the outcome. That exaggerates the strength of the association. And the coldest flight until then had been at 53 degrees Fahrenheit, about 12 °C [@rogers1986, p. 148]: for a morning colder than that, the table had no row at all. The sum shows there was a signal to ask about. It does not show that anyone would have read it the night before.
:::

## Each failure can be compared with itself
Building the quiet column is laborious: there are thousands of hours without failure. Epidemiology has an elegant short cut for passing causes. Instead of comparing people who had a heart attack with people who did not, you compare each person **with themselves** at another moment. Did they exert themselves in the hour before the attack? And at the same time the day before? The design is called case-crossover, and Dan Lewer, Irene Petersen and Malcolm Maclure sum it up this way: it is for the triggers of sudden events, and each case is its own control [@lewer2022].

It suits the top-up very well. For each failure, look at the window of the hour before and, as a control, the same hour in another week. What was different: a release, a network drop, a message queue, a large file?

The advantage is that everything that does not change is wiped out. The computer is the same, the shift is the same, the old fault is the same. The authors also list the dangers, and all of them translate directly [@lewer2022].

- **The wrong window.** Too short, and it misses the trigger. Too long, and it dilutes it.
- **A control from a different season.** Comparing payday with an ordinary Tuesday compares two worlds.
- **Causes that travel together.** If every network drop comes with a high load, the design cannot separate the two.
- **A slow effect.** A three-week memory leak does not show in the hour before.

That last point is where the method stops and the type of fault matters again.

## The type of fault tells you which evidence to look for
| | Solid | Elusive | Ageing |
|---|---|---|---|
| Does it return with the same steps? | Yes | Sometimes | Only after a while switched on |
| What a restart does | Nothing, it fails again | Tends to resolve it | Resolves it and resets the clock |
| Where the evidence is | In the input that triggers it | In the state at that moment | In the curve up to the failure |
| First question | "With which data?" | "What else was going on?" | "How long had it been running?" |
| Is living with it reasonable? | Rarely | Sometimes, with an automatic retry | Sometimes, with a scheduled restart |

The last row bothers people who learnt that a workaround is always a debt. For an elusive and rare fault, trying again may be the engineering solution, as long as repeating does no harm. Repeating a charge does. That precaution is in [aula:idem].

For an ageing fault, restarting at three in the morning, with notice, may work out better than waiting for it to fall over at six in the evening. It is still a known error. The difference between living with it by decision and living with it by forgetting is one written line, with a date for review.

## Is it getting worse, or does it only look that way?
Before choosing what to investigate, it is worth asking whether the failures are drawing closer together. The eye sees a trend in any list. There is a short test, called the Laplace test, described in the statistics handbook of the United States standards institute for systems that are repaired and go back into service [@nisttrend].

The idea fits in one sentence: if there is no trend, the days of the failures are scattered over the period like points thrown at random, and their average lies near the middle. If the average is well towards the end, the failures are bunching up now.

In a period of $T$ days, a random point has mean $T/2$ and variance $T^2/12$. The mean of $n$ points has variance $T^2/(12n)$. So compare the distance between the observed mean $\bar d$ and the middle with what chance tends to produce:

$$ z = \frac{\bar d - T/2}{T/\sqrt{12\,n}} $$

::: exemplo Six failures in ninety days
The days were 12, 45, 61, 73, 80 and 86. The gaps shrink: 33, 16, 12, 7, 6. It looks obvious that things are getting worse. The mean is $357/6 = 59.5$. The middle is 45. The typical deviation is $90/\sqrt{72} \approx 10.6$. So $z \approx 1.37$, and chance produces something like this or stronger about 9% of the time.

It is a signal, and not yet proof. The eye said "obvious". The sum said "perhaps".
:::

Use the result to decide on **urgency**, not cause. A high $z$ says that waiting costs more each week. A $z$ near zero says that the failure has a rhythm of its own, and that the piles can be compared calmly. If use of the system has grown too, divide time by use before testing: more people topping up brings more failures without anything having got worse. When the measure is a long series, the right instrument is the chart in [aula:controle].

## What a month of silence is worth
It is time to measure the silence. Suppose a failure that can appear only on payday, once per cycle. Call $q$ the chance of it appearing in a cycle **if the fault is still there**. Between one payday and the next, it has no way of appearing.

::: teorema A day without opportunity is not evidence
If the failure is impossible during a period, with or without the fault, going through that period in silence changes nothing in the chance that the fault exists.
:::

::: demonstracao
By Bayes' rule, the chance that the fault exists after observing silence $S$ depends on the ratio $\Pr[S \mid \text{fault}] / \Pr[S \mid \text{fixed}]$. In a period without opportunity, silence is certain in both cases: the ratio is $1/1 = 1$. Multiplying by 1 leaves belief where it was.
:::

That is what happened in the other city. Between day 64 and day 76 there was no payday. Those twelve days were not weak evidence. They were no evidence.

And the cycles that do have an opportunity? If $q$ were known, $n$ quiet cycles with the fault alive would have chance $(1-q)^n$. It is not known, but there is a clue: after the first failure, the fault had two opportunities and appeared at both. Starting with no preference among the values of $q$, a clean result holds.

::: teorema The chance of a misleading silence
If the failure appeared at all $s$ opportunities after the first, and the initial belief about $q$ is uniform between 0 and 1, the chance that the next $n$ cycles pass quietly with the fault still there is
$$ \frac{1}{\binom{n+s+1}{n}} $$
:::

::: demonstracao
After $s$ appearances at $s$ opportunities, the density of $q$ is $(s+1)\,q^{s}$. The chance we want is the mean of $(1-q)^n$ under it:
$$ (s+1)\int_0^1 q^{s}(1-q)^n\,dq = (s+1)\,\frac{s!\,n!}{(s+n+1)!} = \frac{(s+1)!\,n!}{(s+n+1)!} $$
The last term is the inverse of $\binom{n+s+1}{n}$.
:::

With $s = 2$, the numbers are these:

| Quiet paydays | Chance of the fault being there and silent |
|---|---|
| 0 | 100% |
| 1 | 25% |
| 2 | 10% |
| 3 | 5% |
| 4 | 2.9% |

The lesson's "two cycles" rule now has a size: it accepts being fooled one time in ten. That may be good enough for the top-up. For a medical device it would not be. The number of cycles is a decision about risk, and now you can take it with your eyes open.

The table gives the chance of silence **assuming the fault is alive**. To know the chance that it is alive after the silence, you still have to say how much you believed in the fix. If it was fifty-fifty, two quiet cycles lead to $0.10/(0.10 + 1) \approx 9\%$. If you only restarted and changed nothing, there was no fix to believe in, and the silence measures nothing but luck.

```python rodar
from math import comb, exp


def misleading_silence(quiet, returns):
    return 1 / comb(quiet + returns + 1, quiet)


def still_alive(quiet, returns, belief):
    s = misleading_silence(quiet, returns) * belief
    return s / (s + 1 - belief)


for n in range(5):
    s = misleading_silence(n, 2)
    v = still_alive(n, 2, 0.5)
    print(f"{n} quiet paydays: {s:6.1%} silent, {v:5.1%} alive")

chance = exp(-12 / 29.5)
print(f"12 quiet days, failure with no calendar: {chance:.0%}")
```

The last line compares with a failure that has no calendar and strikes at random every 29.5 days on average. Twelve quiet days would happen 67% of the time with the fault intact. Getting down to 5% would take about 88 days, three times the average gap. It is the same sum as the rule of three, proved in [aula:rastrearmudanca].

## Provoking is worth more than waiting
The formula also says how to shorten the wait. What counts is **opportunities**, not days. If the team can create payday's load in testing, it goes through a year's opportunities in an afternoon.

There is one condition. The provocation must have worked **before** the fix. If the test load never brought down the old version, passing with the new one proves nothing: it is another period without opportunity, manufactured in a laboratory. The right order is to bring it down on purpose with the fault in place, fix it, and repeat in the same way.

## The record that separates what is known from what is believed
A poor problem record is a long incident. A good one changes shape as people learn. Here is the one for the top-up, filled in.

::: exemplo Problem 14: top-up stops mid-morning
**Symptom, in the words of the person using it:** "the credit doesn't go in, and the money has already gone".

**Linked incidents:** three, of 50, 45 and 40 minutes. People in the queue: to be counted with Dora.

**Workaround:** restart the top-up service. Anyone on the shift may do it. Beforehand, save the state with the command on the sheet. Afterwards, check for top-ups paid for and not credited.

**What is known:** all three were between 9 and 11 in the morning, and a restart resolved every one.

**What is suspected, and on what grounds:** short network drops (3 of 4 days with a drop, 1 of 8 without).

**What does not fit:** on day 7 it failed with the network up. On day 6 the network dropped and nothing happened.

**Next test:** cut the network in the test environment, on Tuesday. Owner: Ivo.

**To close:** failure provoked in testing before the fix, absent after it, and two quiet paydays.

**If we decide to live with it:** who decided, why, what it costs a month and when to review it.
:::

The "what does not fit" field protects the most. Without it, suspicion turns into cause for want of anyone who remembers day 7. And "to close" is written **before** the fix, when nobody is yet rooting for a result. The reason is in [aula:retro], in the rule written beforehand.

# quebre
## Six years on the same list: the list existed, and the cause stayed
Between 2000 and 2006, Horizon, the accounting system used in British post office branches, had a fault that made transfers disappear from one counter and reappear later. Whoever ran the branch answered for the difference. The wider story is in [aula:stake], and the story of tickets closed with the wrong code is in [aula:ticket]. The fault in this section matters for another reason: it went through **every** record this lesson recommends. In 2019, the High Court of England reconstructed its path [@fraser2019].

**The symptom and the visit.** In September 2005, a branch in the Falkirk area balanced £6,414 short. The visit log reports that support acknowledged a problem, said it had already been corrected and closed the call [@fraser2019, par. 404].

**The workaround, in writing.** In November, the technical record said that the presumed cause was the software. The workaround in force depended on the victim: do not repeat the operation when the screen fails to show it. And there was a sentence about priority: no target time existed for fixes, which could stay open until the companies decided that one was worthwhile, or that the workaround was enough [@fraser2019, pars. 407-408].

**The repetition.** In January 2006, the same branch rang again. Some £43,000 had appeared and vanished. Support answered that it could find no problem [@fraser2019, pars. 409-411].

**What engineering knew.** In February, a specialist wrote that this had existed for years and hit several branches most weeks [@fraser2019, par. 412]. The court recorded that the fault probably dated from 2000, that at least 19 branches had their accounts affected and that an internal spreadsheet listed 13 different effects [@fraser2019, par. 425].

```svg alt="A long band for the fault since 2000 and four markers: account short in September 2005, cause put down to the software in November, an answer of nothing wrong in January 2006 and a new release in March" legenda="The band is the fault. The dots are what each record said. The third contradicts the second two months later."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="20" y="40" width="318" height="30" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="179" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">many branches, most weeks</text><text x="20" y="26" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">fault present</text><text x="20" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">probably since 2000</text><path d="M338 40V100" stroke="#34d399" stroke-width="3" stroke-dasharray="5 4"/><circle cx="34" cy="128" r="8" fill="#facc15"/><text x="56" y="133" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Sep 2005</text><text x="166" y="133" font-size="15" fill="#e6edf3" text-anchor="start">account is short</text><path d="M34 136V160" stroke="#94a3b8" stroke-width="2"/><circle cx="34" cy="168" r="8" fill="#6aaeff"/><text x="56" y="173" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Nov 2005</text><text x="166" y="173" font-size="15" fill="#e6edf3" text-anchor="start">cause: the software</text><path d="M34 176V200" stroke="#94a3b8" stroke-width="2"/><circle cx="34" cy="208" r="8" fill="#fb8b8b"/><text x="56" y="213" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Jan 2006</text><text x="166" y="213" font-size="15" fill="#e6edf3" text-anchor="start">"nothing wrong"</text><path d="M34 216V240" stroke="#94a3b8" stroke-width="2"/><circle cx="34" cy="248" r="8" fill="#34d399"/><text x="56" y="253" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Mar 2006</text><text x="166" y="253" font-size="15" fill="#e6edf3" text-anchor="start">new release</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M34 128V248"/></circle></svg>
```

Read those 13 effects again. The rule we gave, group by symptom, would have made up to 13 piles. One fault, seen from 13 places. That is why the staple is provisional, and why somebody needs to read the piles together, looking for the same workaround and the same moment.

The same specialist did something that deserves copying. The supplier of one part of the system announced that it had been fixed. She left the call **open on purpose**, as a reminder to check every branch once the new release arrived, because she did not accept a third party's word as evidence [@fraser2019, par. 412]. It is our lesson's "under observation, with an owner and a date", written by someone who knew what she was doing. And it was not enough.

## The list nobody outside could read
The supplier kept a known error log. When the people in dispute with the Post Office asked to see it, the first answer was that it was not relevant, "if it existed". Then, that it was relevant only to something else. Then, that it was outside the Post Office's control, and dealt with small matters that could not affect accounts [@fraser2019, pars. 576-582]. The two experts, one on each side, read the log and found it highly relevant. The judge concluded that the description given to the court was not remotely accurate [@fraser2019, par. 592].

The tool was right. Four things were missing around it, and none of them is technical:

1. **Whoever suffers the failure knows that it is known.** The help desk said "we find no problem" while engineering had an open record. The two sentences need to come from the same place.
2. **A workaround cannot depend on the victim without telling them.** "Do not repeat the operation" protects only those who received the instruction.
3. **Living with it has a cost with a name on it.** "The workaround is adequate" was said by people who were not paying the difference.
4. **The record withstands the interests of whoever keeps it.** A list of known errors is also a confession. Whoever fears a lawsuit tends to hide it, and that makes it useless.

The fourth point is not rare. In the interviews by Patterson and colleagues, fear of litigation and of regulators appeared as a brake on writing down the cause frankly [@patterson2024, p. 6]. There is no clean solution. What you can do is decide beforehand, with the legal team, what is recorded and how long it is kept.

::: limite What the judgment lets us say
It ruled on whether the system was reliable, on the basis of documents and testimony, and not on whether problem management was good. The list of four gaps is this lesson's reading. Nor do we know how many faults the same log helped to fix in silence: cases that end well do not reach a court.
:::

## The problem closed five days before
Nasa had a problem tracking system in 1985. It did more than ours: a critical problem left open **blocked the flight** until it was resolved, or until someone justified the exception. The wear on the sealing rings entered that system in July 1985. From then on, the constraint was waived at every flight [@rogers1986, p. 137].

In December, the rocket manufacturer asked for the record to be closed. The improvement plan was under way, and the cause was still there. An engineer explained to the commission that the matter demanded justification at each flight and that they would go on working on it. The chairman of the commission translated: you closed it because you did not want to be bothered at every flight [@rogers1986, p. 142-144]. On 23 January 1986, an entry marked the problem as closed. The two managers responsible later said it was a mistake. At the flight review the alert did not appear, because the system said nothing was open [@rogers1986, p. 144]. Challenger took off on 28 January.

It would be an exaggeration to say that the entry caused the accident. Those deciding knew about the wear by other routes. What the case shows is a mechanism any team will recognise: **when keeping it open is hard work, people close it to get some rest**. If the weekly meeting chases every old record, the old records vanish. The fault does not.

A cheap defence is to have three ways out instead of two. "Fixed", with the evidence. "Accepted", with the name of whoever accepted it, the cost and the review date. "Under observation", with what still has to happen. Closing out of tiredness then requires a written lie, and hardly anyone wants to sign one.

## The fix exists and never arrived
There is a more ordinary failure. Gray records that an internal Tandem study found a high share of outages caused by faults **already known**, with a fix available, which the customer had not yet installed. He sets beside it the opposite conclusion, equally well measured: change brings systems down too. New products accounted for a third of outages, and maintenance for a third of the rest. The two pieces of advice are "never touch it" and "touch it now", and he admits the contradiction. The study's recommendation was to install a software fix only if the fault is causing outages there [@gray1985, p. 8-9].

Forty years on, the advice holds with one amendment. A security flaw does not wait for the outage to happen. For the rest, Gray's question is still a good one: has this fault hit us yet, or are we swapping a known risk for another?

## Almost everything is resolved without a fix, and that is right and dangerous
Supriyo Ghosh and colleagues examined 152 severe incidents in Microsoft Teams over one year. Code or configuration faults caused 40%. And nearly 80% ended with no code or configuration fix: people went back to the previous version, switched to another route, restarted [@ghosh2022, p. 131]. As incident response, that is right. The same table, read by whoever looks after problems, is a list of debts.

Yinfang Chen and colleagues looked at what comes next, in another service at the same company, email transport, with 653 incidents in one year. Among those that recurred, 93.8% did so within 20 days. One type of cause appeared 11 times in 15 days. And about a quarter of the incidents brought a cause never seen before [@chen2024, p. 5-6].

::: limite What these two studies allow
The teams belong to a single company, with authors linked to it. The 152 cases are the severe ones, a slice of about 2% [@ghosh2022, p. 128]. The "20 days" describes **only those that returned within the year**: a failure that takes 14 months to reappear has no way into the count. Anyone who uses that number to close a problem on day 21 will repeat the mistake from the lesson's quarter.
:::

Its use is different. If the return tends to be quick, the week after the incident is the best time to set the trap. A month later, both the evidence and the interest have gone cold.

## Praising whoever puts out the fire keeps the fire going
Tucker and Edmondson looked for the reason hospitals learn so little and did not find laziness. They found three virtues. **Individual vigilance**: a good professional copes alone. **Unit efficiency**: nobody has slack to investigate. And **team autonomy**: managers step back so as not to get in the way, and take with them the only person with the power to talk to the other department [@tucker2003, p. 63-64]. Of those interviewed, 70% said they believed their manager expected them to cope without asking for help [@tucker2003, p. 65].

The loop closes through the body. Time lost to workarounds came to 33 minutes per eight-hour shift [@tucker2003, p. 60]. Working around things is satisfying on the day and exhausting over the year. Exhausted people investigate less, and failures grow [@tucker2003, p. 65-66]. Technology companies have a flattering name for this: the person who saves the shift. Count how many times, in the past year, they were praised for restarting something and how many for a problem that ceased to exist. The second kind of praise is harder because there is no scene to describe. The general trap, in which there is no time because there is no improvement, is in [aula:a3].

There is a consequence for fairness. The workaround falls on the people at the sharp end: the night shift, the desk, the outsourced call centre. The decision to live with it is taken by people who never restart anything. One plain rule corrects part of that: whoever agrees to live with a known error receives, in writing, the monthly bill in hours of those who work around it.

## The director's visit that made the tickets disappear
A fictional chain of petrol stations suffers with the card terminal at the pump, which freezes. Cecília, the operations director, decides to see for herself. In two days she visits four stations, has coffee with the people who serve and fills a notebook with 31 complaints. At each station she says the same sentence: "I'll sort it out".

Six weeks later, 5 of the 31 have been sorted out. Tickets about the terminal have fallen from 40 to 22 a month. On the dashboard, the visit worked: 45% fewer.

Jurema, a forecourt supervisor, explains it to Nestor, from support, in a two-minute call: "We've stopped opening them. The director herself knows already. If she didn't fix it, what will a ticket do?".

**The fall was silence.** The terminal freezes as before. Jurema has learnt to pull out the cable and put it back, and teaches this to newcomers.

### A good intention that worsens the result
The story sounds exaggerated, and there is an experiment much like it. Anita Tucker and Sara Singer drew lots among hospitals for an 18-month programme, with 56 work areas, in which senior managers visited the front line, listened to ideas and committed to improvements. On average, the programme **worsened** performance [@tucker2015].

What separated the areas that improved is awkward for this lesson. Giving priority to the problems that were quickest to solve went along with improvement, because it led to more action, in the authors' reading. Giving priority to the most valuable ones didn't succeed there. And it helped to have a senior manager responsible for seeing each problem solved [@tucker2015]. I read the abstract. The programme was assigned by lot; the choice of priorities was observed, and not assigned.

This lesson tells you to choose the problem by its impact. The study suggests that, right after you ask people to speak, the first thing they measure is whether speaking is any use. The two ideas fit together, provided you say what each choice is for.

### What Nestor takes to Cecília
He could celebrate the 22 and keep what Jurema said to himself. He could correct the dashboard without explaining, and let the director find out in the meeting. He chooses to ring her the day before.

"The fall in the chart isn't an improvement. People have stopped telling us, because 26 complaints got no answer. It can be mended, and it starts with three small things."

Rubens, who looks after the terminal contract, disagrees: "three little things won't solve it. The problem is the equipment, and replacing it takes nine months". He is right about the cause. If only the small ones move, the chain will spend a year mending paper rolls.

They settle on two lists, each with its own owner.

- **This week, to show that speaking is worth it.** The right paper roll at each station, the password that expired on Sundays, the screen message that told people to ring an old number. Owner: Cecília, who answers station by station, and in writing.
- **The underlying problem.** The freezing, with its cause under investigation and a replacement provided for in the contract. Owner: Rubens. The stations receive the whole sentence: "the replacement depends on a contract and won't come before October. Until then, keep opening tickets: the count is what supports the purchase".

The other 22 complaints got an answer too, and many were "we won't do it, and here is why".

**The price of the choice.** Tickets rose to 47 the following month, and the board asked why operations had got worse. Cecília had to explain a chart that was rising because people had begun to trust again. Rubens still thinks a week was lost on paper rolls.

::: exercicio Improvement or silence?
Records of a problem halved after a campaign. Write three signs that would help you tell improvement from silence, the question you would ask the people at the front, and the honest answer to a complaint that won't be acted on.
:::
::: solucao
Signs: downtime measured by the machine, and not by whoever rings; purchases of parts or use of the workaround; whether the fall was the same in places with and without a visit. Question: "the last time it froze, what did you do?". Answer: "We read your request to replace the canopy. We won't do it this year, because the money went to pump 3. We'll look again in March. If it becomes a risk to anyone, ring this number the same day".

**Marking, from 0 to 5.** Uses a sign that doesn't depend on anyone reporting (1). Compares places or periods (1). Asks about the last concrete case (1). The "no" comes with a reason and a date (1). Leaves the door open for anything that puts someone in danger (1).
:::

**One step up.** A principal distrusts any incident curve that falls with no repair beside it. A director works out, before visiting, how many complaints she can answer, and listens to that measure. Cecília wasn't wrong to go. She left four stations with 31 debts in her name, and the interest was paid by Jurema, with the cable in her hand.

## A case told as a victory, read twice
The most detailed account of success we found comes from the company telling it. In late 2008, Intel's 100,000 or so computers were crashing with a blue screen 5,500 times a week. The team collected the crash records, grouped them by cause and dealt with one at a time. A single component accounted for 10% of cases. The fix was installed only for those who had suffered the failure, and a week later they measured again. By the third quarter of 2009, the fall was 55% [@intel2009, p. 2 and 5].

**The first reading** is favourable, and deserves to be. It did almost everything this lesson asks: it counted what nobody reported, grouped by the fault's fingerprint rather than by what callers said, chose by impact and checked afterwards.

**The second reading** looks at the starting point. The text says the number had **surged** to 5,500 [@intel2009, p. 5]. Whoever starts measuring at the worst moment sees improvement even by doing nothing, as [aula:retro] shows. There is no comparison group, nor a series for earlier years. And the company uses the account to recommend, in the summary, one of its own products. The authors work there.

The two readings live side by side. The fall for one specific component, measured a week after the fix, is good evidence. The overall fall of 55% mixes the fix with a return to normal. When you tell your own case, choose the first form: one fault, before and after, with whatever else changed in the period.

## The meeting exists because other companies have one
Clare Patterson's doctoral thesis, at the University of Kent, asks a question the manuals skip: why do all the organisations studied review incidents in such similar ways? Her answer uses the sociology of institutions. Practices spread through pressure from regulators, from auditors and from imitation. Every organisation held the review, and none had consciously designed it for learning [@patterson2025, abstract].

The test for your team is short. Take the last review and look for the decision that changed because of it. If there is none, the meeting served another purpose: showing that it was held. That may have value in front of an auditor. Call it by its name and give it the time a formality deserves.

## Brazilian aviation separated cause from blame by law
The Horizon case left a question unanswered: how do you keep a record honest when it may become evidence against the person writing it? Brazilian aviation has an answer in law. Since 2014, the Brazilian Aeronautical Code has said that the investigation of accidents and incidents has a **single aim**, the prevention of others. Its analyses and conclusions may not be used as evidence in court or administrative proceedings. And the information given is voluntary, with a legal guarantee of use for prevention only [@lei12970, arts. 86-A and 88-I].

The separation does not forgive crime. If an intentional unlawful act appears, the authority reports it to the police and may even stop the investigation. Responsibility is examined elsewhere, with its own evidence.

A company cannot write a law for itself. It can copy the design: whoever investigates the cause is not whoever assesses performance, and one's report is not attached to the other's file. And it needs to be honest about the limit. Without a law behind it, the promise "this will never be used against you" is not in the hands of whoever runs the meeting. Promise what you control.

## In Brazil, the cause is an obligation for those the Central Bank supervises
For banks and other authorised institutions, studying the cause is more than good practice. CMN Resolution No. 4,893 of 2021, from the National Monetary Council, requires the cyber security policy to include the recording, the **analysis of cause and impact** and the control of the effects of relevant incidents. Paragraph 4 of the same article extends this to information received from service providers. And article 22 calls for initiatives to share information about those incidents with other institutions [@cmn4893, arts. 3 and 22]. We read the updated text, with changes from December 2025, on 28 December 2026. Payment institutions follow a separate Central Bank rule.

Two cautions. The rule deals with **relevant** incidents in the cyber environment, and the institution defines the criteria. The top-up in our story, down for 40 minutes, may fall below the line three times running. Nothing in the rule we read requires anyone to add them up. The adding up is still Keila's work. And this is a lesson's reading, not an opinion: the legal and compliance teams answer for how it applies.

Your contract with the supplier deserves one more line. If the cause lives in another company's house, you depend on what they tell you. Ask in the contract for the known error log of the service you use. The British case shows what it costs to ask later.

## When not to open a problem
- **The failure does not return and cannot hurt anyone.** A short write-up is enough.
- **The system is being switched off in two months.** Accept it, write down the date and hold people to it.
- **The cause is known and the fix is in the queue.** That is a known error. Investigating again is postponing.
- **The cause is a decision nobody wants to name.** If the top-up fails because the contract covers half the load, the problem's owner is on the board, and is not Ivo. Bring the bill, not an investigation.
- **There are more open problems than people.** Close the front door first. Ten investigations with one person are no investigation at all; the reason is in [aula:wip].

# agora
## Exercises, from the pile to the examining board
::: exercicio 1. Which record is this?
Classify each sentence as incident, problem, workaround or known error. (a) "The lift was out from 8:00 to 8:20." (b) "If it jams, unplug it and wait a minute." (c) "The door sticks when it rains because the wood swells; the replacement is budgeted for March." (d) "Why does the lift always stop on Mondays?"
:::
::: solucao
(a) Incident: it has a start and an end. (b) Workaround: it restores use without touching the cause. (c) Known error: the cause is stated, and there is a decision with a date. (d) Problem: it is a question about what connects several outages.

The test that settles the doubtful cases: ask **when it ends**. The incident ends when it works again. The problem, when the question has a checked answer. The known error, when the March replacement is done or when someone gives it up in writing.
:::

::: exercicio 2. At the third or the sixth?
A school loses its electronic register now and then. Each outage costs the office 4 hours of work. Investigating and fixing would cost 22 hours. (a) At which outage does the rule say to investigate? (b) If the school follows the rule and the failure would have happened exactly that many times, how much more did it spend than on the best path? (c) The secretary points out that on those days she also phones 30 families, which takes 7 more hours. What changes?
:::
::: solucao
(a) $k$ is the smallest whole number with $4k \ge 22$: $k = 6$. (b) It spent $6 \times 4 + 22 = 46$ hours. Knowing there would be six, the best would be $\min(24,\ 26) = 24$. The ratio is $46/24 \approx 1.92$, inside the limit of 2. (c) The cost per outage is 11. Now $k = 2$. A difference of four outages, because of work that nobody had noted down.

Part (c) is the point of the exercise. The rule is good, and the error lives in $b$.
:::

::: exercicio 3. The baker and the quiet days
A bakery loses its batch when the power fails in the small hours. This happened on 4 weekends in a row with a street party, and on no other day. The baker replaced the breaker. Eighteen days passed with no party and no failure. Then came a party, and nothing failed. (a) What are the 18 days worth? (b) What is the quiet party worth? Treat the first of the four weekends as the one that opened the record. (c) The baker was 60% sure that the replacement would solve it. How sure should they be now?
:::
::: solucao
(a) Nothing, if the failure can happen only at a party: there was no opportunity. (b) Here $s = 3$ and $n = 1$. The chance of a misleading silence is $1/\binom{5}{1} = 0.20$. (c) The chance of the fault being alive was 0.40. After the quiet party, $0.40 \times 0.20 = 0.08$, against $0.60 \times 1 = 0.60$ for it being fixed. Belief in the fix rises to $0.60/0.68 \approx 88\%$.

The model assumes that parties resemble one another. If the quiet party was smaller, with fewer stalls plugged in, the opportunity was smaller, and 88% is too much.
:::

::: exercicio 4. Is the network guilty, or was it nearby?
Over 24 days, the network dropped on 8, and on 3 of those the top-up failed. On the other 16 days it failed once. Ivo celebrates: 37.5% against 6.25%. Dora splits the days. Eight of them were paydays: the network dropped on 6, with 3 failures, and stayed up on 2, with 1 failure. On the 16 ordinary days, the network dropped on 2 and stayed up on 14, with no failure at all. (a) Redo the comparison within each group. (b) What explains Ivo's number? (c) Which test would separate the two hypotheses?
:::
::: solucao
(a) On paydays: $3/6 = 50\%$ with a drop and $1/2 = 50\%$ without. On ordinary days: $0/2$ and $0/14$, zero in both. Within each group, the network makes no difference. (b) Payday raises the load, and the load brings down the network **and** the top-up. The two appear together because they share an origin. (c) Cut the network in testing, with a low load: if the top-up holds, the network alone is not enough. Then apply payday's load with a healthy network: if the top-up fails, the suspect is the load.

A caution against Dora's enthusiasm: 2 paydays without a drop are next to nothing. The table weakens the suspicion about the network. It does not acquit it.
:::

::: exercicio 5. Prove that silence yields less and less
Let $P(n) = 1/\binom{n+s+1}{n}$ be the chance of $n$ quiet cycles with the fault alive. (a) Show that $P(n+1)/P(n) = (n+1)/(n+s+2)$. (b) Conclude that each quiet cycle convinces less than the one before, in proportion. (c) Compare with the case where $q$ is known and explain the difference in words.
:::
::: solucao
(a) Since $P(n) = \frac{(s+1)!\,n!}{(n+s+1)!}$, the ratio is $\frac{(n+1)!}{n!} \cdot \frac{(n+s+1)!}{(n+s+2)!} = \frac{n+1}{n+s+2}$. (b) The ratio is $1 - \frac{s+1}{n+s+2}$, which grows with $n$ and approaches 1. The first cycle multiplies the doubt by $1/(s+2)$; the tenth cuts it far less. (c) With $q$ known, each cycle multiplies by $1-q$, always the same. With $q$ unknown, silence brings two pieces of news at once: perhaps it is fixed, or perhaps the fault is rarer than it seemed. The second gets in the way of the first, and does so more with each cycle.

Marking criterion: part (c) is worth as much as the algebra. Anyone who writes "that is the formula" has not understood.
:::

::: exercicio 6. Did it really get worse?
A badge printer failed on days 8, 20, 29, 52, 70 and 81 of a 90-day period. The manager says "it's getting worse and worse" and wants to replace it. (a) Work out $z$. (b) What do you say to the manager? (c) On day 40, reception started serving two buildings. Does that change your answer?
:::
::: solucao
(a) The mean is $260/6 \approx 43.3$. With the middle at 45 and a typical deviation of 10.6, $z \approx -0.16$. (b) There is no sign of worsening: the failures are spread out. The memory of the last two weighs more because they are recent. Replacing it may still be worthwhile, for another reason: six failures in three months may already cost more than a new printer. Do the sum of totals, not the sum of trends. (c) It does, and in the machine's favour. With two buildings, it prints more. Failing at the same pace with more use means failing **less** per badge.
:::

## A request to the supplier that gets an answer
Half of all problems end at another company's door. "Please check urgently" comes back as "no fault found". This request was written for the top-up and can be adapted.

::: exemplo Message to the operator of the credit service
**Subject:** three outages with the same symptom; we need three answers by Thursday.

The top-up service stopped on the 3rd, 11th and 24th, always between 9:00 and 11:00. The symptom is a confirmation that never arrives, with error 504. Restarting our side brings the service back. We attach the exact times and the state saved on the third occasion.

We ask: (1) does your log have a known fault with this symptom? If so, what is the workaround and the expected date of the fix? (2) What changed on your side on those three days? (3) May we repeat the 10:00 load in your test environment? We suggest Wednesday.

If the answer to the first question is "no", please say where you looked and over what period.

**Owner on our side:** Ivo. He has the records and can join a call today.
:::

The last question in the request matters most. "We found nothing" may mean that they looked and it is not there, or that nobody looked. At Horizon, the second was said in the words of the first.

## A qualifying case: the laboratory that does not want to stop
::: exercicio 7. Three proposals and one week
A fictional public laboratory releases test results through a system. In six months, sending jammed seven times, always resolved with a restart in about 25 minutes. The facts:

- Five of the seven jams were on Mondays. Monday's volume is double.
- The system is restarted every Sunday night. The two jams away from a Monday came in holiday weeks, without the Sunday restart.
- In one of them, an urgent result was delayed by 25 minutes. Nobody was harmed.
- The supplier says the new version "improves stability" and asks for a four-hour outage.
- The team has 30 hours this month. The director wants an answer on Friday.

There are three proposals: install the new version; restart every night; investigate for two weeks. Write a one-page recommendation. Say which hypothesis each proposal assumes, which data is missing and when you would close the problem.
:::
::: solucao One defensible answer, with comments
**The hypotheses.** Doubled volume suggests a fault provoked by load. The two jams in weeks without a restart suggest an ageing fault. They quarrel: if it were ageing alone, Monday, right after the restart, would be the safest day. So either there are two faults with the same symptom, or there is one in which load and time add up.

**What each proposal assumes.** Restarting every night assumes ageing, and does not help on Monday, which already starts freshly restarted. The new version assumes that the supplier knows the fault, and its sentence does not say so. Investigating assumes that two weeks are enough to see a failure that came seven times in 26 weeks, about once in four.

**Recommendation.** (1) Today: write the workaround with the step of saving the state before the restart, and a rule for urgent tests, by telephone, during the outage. The delayed result changes the sum: the next one may be worse. (2) This week: ask the supplier which fault the version fixes, with which symptom, and request the known error log. (3) In testing: apply the load of two Mondays, with the system freshly started and with it running for ten days. Those are four trials that separate the hypotheses without waiting for the calendar. (4) The new version comes later, in the test environment, and must pass the trial that brought down the old one.

**When to close.** When the trial that used to bring it down stops doing so and enough Mondays go by. If the chance of jamming on a Monday was about $5/26 \approx 19\%$, ten quiet Mondays would still happen $0.81^{10} \approx 12\%$ of the time with the fault alive. The calendar, alone, asks for about four months. Hence the trial.

**Another defensible answer** installs the new version now, if the supplier shows that the symptom is the same and if a way back is ready. It is better when the team has no test environment.

**Marking criteria.** Credit for noticing that the Mondays contradict pure ageing (3 points); for protecting the urgent test before investigating (2); for asking the supplier for evidence (2); for defining closure by opportunity rather than by days (2); for saying what would change their mind (1). Marks are lost by anyone who picks a cause without saying what does not fit it.
:::

## For Monday: forty minutes with the latest records
1. **Ten minutes.** Print or list the incidents of the past 90 days. Title, date and minutes only.
2. **Ten minutes.** Stack them by symptom. Then reread, looking for the same workaround.
3. **Five minutes.** For the three largest piles, write times, longest outage and total. Ask who was on the other side.
4. **Ten minutes.** Choose **one**. Give it a name, an owner and the next question. The others get a written workaround.
5. **Five minutes.** Write how you will know it is over: what the failure's opportunity is, and how many need to go by.

Three sentences help in the meeting. "The service is back; what do we still not know?" "When could this failure have happened and did not?" "Who is restarting this, and how many hours a month?"

## A research project that fits in one semester
**Question:** does saving the state before a restart increase the share of problems that reach a checked cause?

**Method:** choose two similar services in the same organisation, with repeated failures. One starts saving the state; the other starts two months later. Starting on different dates helps to separate the change from a general improvement. Define beforehand what a "checked cause" is: the failure was provoked in testing and stopped happening after the change.

**Data:** six months of records, extra outage time per restart and number of problems concluded.

**Threats to validity:** few events, so chance rules. People who know they are being observed investigate more. The chosen service may have a solid fault, for which the trap does not help. Classify the type of fault without knowing which group it is in.

**Ethics:** the saved state may contain personal data. Agree what is deleted and in how many days, and do not publish anyone's performance.

# lembrar
## What is firm and what is a bet
| Claim | Status |
|---|---|
| A period without opportunity does not prove a fix | Proved in this lesson |
| Investigating when workarounds add up to the cost of investigating spends double at most | Proved, if the investigation works and every return costs the same |
| People at the sharp end patch and carry on, without a warning | Observed in 26 nurses; applied to other sectors by analogy |
| Many software failures vanish on a second attempt | Measured in particular cases, since 1985 |
| Most severe incidents end without a code fix | Measured in one service at one company |
| A failure that returns tends to return within weeks | Measured in one service, only among those that returned within the year |
| Having problem management reduces failures | A reasonable bet; in this search we found no comparison with and without |

The last row deserves to be said aloud in a lesson on the subject. The most direct things we read were carefully gathered opinions [@hsu2011], a Brazilian case with no comparison group [@carvalho2011] and interviews in which nobody assessed their own learning [@patterson2024, p. 5]. The logic is good. Proof of the effect is still to be produced.

## What is in dispute today
::: debate Fix the cause or learn to live with it?
**On one side**, the ITIL tradition, which Carvalho's dissertation sums up as eradicating recurrence [@carvalho2011, p. 2]. A workaround is a postponement, and the natural end is the fix.

**On the other**, the engineering of fault-tolerant systems. Gray saw tolerance as the main road, because nobody would remove every fault from millions of lines [@gray1985, p. 10-11]. The program detects, starts again, and the person never notices.

Both are right on different ground. Living with a fault by design requires three things: the failure is noticed at once, repeating does no harm, and someone counts how often it happens. Horizon failed on all three. Living with it out of tiredness is not tolerance. It is the same neglect under a better name.
:::

::: debate Can a machine find the cause?
Language models read a thousand records in minutes, and grouping similar ones is what they do well. Finding a cause is another matter. In OpenRCA 2.0, with 500 failures provoked on purpose, 11 models got the exact set of causes in 20.7% of cases, on average. They pointed to at least one right cause in 76.0%. Only in 61.5% did they link it to the symptom by a true path [@fang2026]. It is a 2026 paper, still a preprint.

The gap between the last two numbers is the interesting part: right answers for the wrong reason. Another group examined 1,675 runs with five models and sorted the failures into 12 types. The most common, interpreting data that does not exist and exploring too little, appeared in every model, and changing the wording of the request did not solve them [@kim2026].

The sensible use today: the machine suggests the pile and the list of suspects, with the passage of the record that supports it. The person builds the column of quiet days and runs the test. If the suggestion goes into the "cause" field without passing through that, the company has automated the default answer that Horizon gave by hand.
:::

## Open problems, and how to investigate each
::: aberto Which learning pays off most?
The systematic review by Patterson, Nurse and Franqueira concludes that research is lacking on which learning practices, and how much of them, are worth investing in [@patterson2023]. **How to investigate:** in an organisation with many teams, draw at random the order in which they adopt a joint review of similar incidents and compare person-minutes lost. **Data:** a year of records. **Threat:** teams that start reviewing also start recording more, and the count rises before it falls. Measure minutes noticed by users, not the number of records.
:::

::: aberto Are the lessons really implemented, and do they work?
Patterson's thesis found a difference between sectors: in the more regulated ones, such as energy and finance, actions were followed by formal bodies; in the others, they stayed with whoever received them [@patterson2025, p. 145]. She calls for studies that measure the effect of the recommendations [@patterson2025, p. 161]. **How to investigate:** draw a hundred actions from reports two years old and check in the system whether they exist today and whether they were tested. **Threat:** an action that is quick to verify tends to be a weak action. Classify strength first, with the ladder from [aula:retro].
:::

::: aberto How do we assess an explanation, and not only a hit?
The OpenRCA 2.0 authors show that measuring only the final answer hides ungrounded diagnoses [@fang2026]. The same goes for people. **How to investigate:** give the same folder of incidents to several teams and compare the paths, not only the cause. **Threat:** in real cases, nobody knows the true answer. Use provoked failures, and say that they are cleaner than life.
:::

## What would make this lesson change its advice
If a randomised study showed that teams with a problem record lose as many minutes as the others, the advice would shrink to "save the state and write down the workaround". If recurrence were concentrated in causes beyond the company's reach, the effort should go into changing supplier or tolerating its outages. And if opening problems became a target, with a reward for quantity, it would be better to have no record: it would fill with cases chosen because they are quick to close.

## Take this to Monday
- **When someone writes "solved":** "the service or the cause?".
- **When they show only the failures:** "and the days when the same thing happened and nothing fell over?".
- **When they want to close it:** "how many opportunities to fail has it had?".
- **When they decide to live with it:** "who restarts it, how many hours a month, and who signs?".

The fourth question changes the conversation most. A workaround with no name and no cost is free for whoever decides. With a name and a cost, it goes back to competing with the fix.
