# ideia
## "Critical" is a time limit, and a time limit needs three pieces of information
In the first pass, each process got a curve and the board drew a line at 100 thousand. The point where the curve crosses the line became the limit. Before going further, it helps to say this precisely, because almost every quarrel about criticality comes from something nobody said aloud.

::: definicao The tolerable time of a process
Let $D_p(t, s)$ be the accumulated damage when process $p$ stays down for a time $t$ and the stoppage begins in situation $s$. The situation gathers the day, the hour and the volume. The damage never falls as the stoppage goes on. Let $\tau$ be the tolerance the leadership chose. The **tolerable time** in situation $s$ is the largest $t$ for which $D_p(t, s) \le \tau$. The limit that goes into the plan is the smallest of them among the plausible situations:

$$ T_p = \min_{s \in S} \; \max\{\, t : D_p(t, s) \le \tau \,\} $$
:::

That makes three pieces of information: the curve, the tolerance, and the set $S$ of situations someone agreed to consider. The curve is known by whoever lives the process. The tolerance is chosen by whoever answers for the organisation. The set $S$ usually has no owner, and that is where Jonas's average was hiding: he replaced the smallest value with a mean, and day 29 disappeared.

The formula also shows what is **not** there. No probability appears anywhere. An impact analysis assumes the stoppage happened and asks what it does. The British regulator writes this down as a rule for the tolerance: it is set on the assumption that the disruption occurs, without looking at the cause or the chance [@ss121, § 3.5]. Chance comes in later, when you compare the price of two solutions.

## A curve measured at four points promises less than it seems to
Ipê-Roxo's sheet ends with "payments come back before 4 hours; salaries, before 8". At the eighth hour, though, the loss on salaries is already 110 thousand. Marta told Jonas that the real limit lies between 4 and 8. Which number can anyone **guarantee** with the four measurements that exist?

::: teorema What the measurements guarantee
Suppose the damage never falls over time and was measured at times $t_1 < t_2 < \dots < t_n$. If $D(t_i) \le \tau$ and $D(t_{i+1}) > \tau$, the longest limit that respects the tolerance on **every** curve compatible with the measurements is $t_i$.
:::

::: demonstracao
Since the damage never falls, $D(t) \le D(t_i) \le \tau$ for every $t \le t_i$. So $t_i$ is safe. Now choose any $t$ between $t_i$ and $t_{i+1}$. The curve that is worth $D(t_i)$ up to $t_i$ and jumps to $D(t_{i+1})$ right after it agrees with all the measurements and has already passed the tolerance at $t$. So no limit longer than $t_i$ is guaranteed.
:::

| Process | Last measurement below 100 thousand | First one above | Guaranteed limit | If the line between the points were straight |
|---|---|---|---|---|
| Payments | 30 thousand at 1 hour | 120 thousand at 4 hours | 1 hour | about 3 h 20 min |
| Salaries | 0 at 4 hours | 110 thousand at 8 hours | 4 hours | about 7 h 40 min |
| Statement | 90 thousand at 24 hours | not measured | 24 hours | unknown |

The gap between the fourth and fifth columns is the size of the ignorance. For salaries, the straight line is a poor bet: Lia said there is a cut-off time, and a cut-off produces a step. The limit on the sheet is therefore a hypothesis with a date for checking it, and the section "Line by line" shows how to narrow it with a few questions.

```svg alt="Time bar from 0 to 24 hours for three processes. Green is the guaranteed stretch, yellow is the stretch nobody measured, red is the stretch beyond the tolerance" legenda="Read from left to right. The green is proved by the measurements. The yellow is where the curve crosses the line at an hour nobody knows. Promising anything inside the yellow is a bet, and the sheet should say so. The hours are not to scale."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M152 40V196" stroke="#334155" stroke-width="2"/><text x="152" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">1 h</text><path d="M222 40V196" stroke="#334155" stroke-width="2"/><text x="222" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">4 h</text><path d="M292 40V196" stroke="#334155" stroke-width="2"/><text x="292" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">8 h</text><path d="M384 40V196" stroke="#334155" stroke-width="2"/><text x="378" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">24 h</text><text x="102" y="74" font-size="16" fill="#e6edf3" text-anchor="end">payments</text><rect x="112" y="52" width="40" height="32" rx="4" fill="#34d399"/><rect x="152" y="52" width="70" height="32" fill="#facc15"/><text x="187.0" y="74" font-size="18" fill="#0b1220" text-anchor="middle" font-weight="700">?</text><rect x="222" y="52" width="162" height="32" rx="4" fill="#fb8b8b"/><text x="102" y="122" font-size="16" fill="#e6edf3" text-anchor="end">salaries</text><rect x="112" y="100" width="110" height="32" rx="4" fill="#34d399"/><rect x="222" y="100" width="70" height="32" fill="#facc15"/><text x="257.0" y="122" font-size="18" fill="#0b1220" text-anchor="middle" font-weight="700">?</text><rect x="292" y="100" width="92" height="32" rx="4" fill="#fb8b8b"/><text x="102" y="170" font-size="16" fill="#e6edf3" text-anchor="end">statement</text><rect x="112" y="148" width="272" height="32" rx="4" fill="#34d399"/><rect x="20" y="212" width="16" height="16" rx="3" fill="#34d399"/><text x="43" y="226" font-size="15" fill="#e6edf3" text-anchor="start">safe</text><rect x="136" y="212" width="16" height="16" rx="3" fill="#facc15"/><text x="159" y="226" font-size="15" fill="#e6edf3" text-anchor="start">nobody knows</text><rect x="280" y="212" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="303" y="226" font-size="15" fill="#e6edf3" text-anchor="start">too late</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M112 200H384"/></circle></svg>
```

## Four traditions give the name BIA to different things
BIA stands for business impact analysis. Two people can use the initials in the same meeting and picture different documents, because the idea has changed hands several times.

**The market tradition.** After 11 September 2001, three United States authorities gathered what the industry itself regarded as good practice. The text asks core clearing organisations to come back **within the same business day**, aiming for two hours after the event, and asks firms that weigh heavily in critical markets to strive for four [@sound2003, p. 5-6]. The reason is not each firm's own loss. If a large participant fails to settle, the others go without the money they expected. The damage that sets the limit lies **outside** the one that stopped.

**The systems tradition.** In 2010 NIST, the United States standards institute, set the analysis out in three steps: determine the processes and how critical their recovery is, identify the resources needed, and set the recovery order for those resources [@nist34, p. 15-16]. The focus is the information system. The maximum tolerable time belongs to the process; the recovery objective belongs to the technical part. That difference is covered in [aula:riscooper].

**The risk tradition.** In 2022, and again in the February 2025 version, the same NIST widened the question. Impact analysis now looks at confidentiality and integrity as well as availability, and it asks for scenarios of **partial** loss, in which the service carries on, but worse [@quinn2025, p. i and 11]. It becomes the input to the organisation's risk register.

**The service tradition.** The British regulator starts from the outside. An important service delivers an outcome to a person or firm that can be identified. Internal areas, such as the payroll for the firm's own staff, do not go on the list alone: they appear inside the chain of the service they support [@ss121, § 2.1 and 2.7].

| Question | Market, 2003 | System, 2010 | Risk, 2025 | Service, 2021 |
|---|---|---|---|---|
| What stops? | settlement | a system | any asset that supports the mission | a service someone outside receives |
| Who suffers? | the other participants | the firm's own process | the organisation | customers, the firm and the financial system |
| How is it measured? | hours, and the end of the business day | tolerable time | loss of confidentiality, integrity or availability | time, and also volume or value |
| Blind spot | whoever is small | damage with no system involved | the recovery order | the internal area nobody remembered |

The last row is this lesson's reading. Use it as an antidote: if your analysis follows one tradition, go looking for its blind spot on purpose.

## What the Brazilian rule asks, and the two words it leaves out
For banks and the other institutions it covers, the continuity policy must set up a process for business impact analysis. It includes **identifying, classifying and documenting** the critical processes and **assessing the potential effects** of an interruption [@cmn4557, art. 20, I]. It takes five lines. Notice two absences.

The first is the word **time**. Item I does not tell anyone to draw a curve. Times appear in item III, as "estimated", inside the plans. The curve in this lesson is a method that joins one item to the other: it explains where the estimate came from.

The second is the word **money**. The text speaks of effects. An analysis that only adds up reais has chosen a narrow reading and ought to say that it did.

Firms that act as intermediaries for securities have a minimum list. The Brazilian securities regulator, CVM, requires the plans to cover, where they apply, receiving and executing orders, settlement with the market operators, settlement with clients and the reconciliation of positions. It also sets a ceiling for review and testing: one year. The result goes to the management bodies together with the points to improve [@cvm35, art. 38]. Here the rule has already classified four processes for you. Internal analysis may add to them, and may not take any away.

::: limite What was read, and when
Resolução CMN 4.557 was read in the Central Bank's compiled text on 30 December 2026. The most recent amendments listed on that page deal with other articles. Resolução CVM 35 was read in the consolidated version on the CVM website on the same date, with the changes made by Resolução CVM 179 of 2023. Article 38 is unchanged from the original. Nothing here is legal advice.
:::

## Five neighbours that get mistaken for impact analysis
- **Risk analysis** asks how likely something is to stop, and why. Impact analysis assumes it has stopped. Mixing the two produces the sentence "this never goes down, so it is not critical", which answers a different question.
- **Recovery time** is a goal of the technical team and a number measured in an exercise. It answers "how long do we take to come back?". The analysis answers "how soon do we **need** to be back?". The two meet in [aula:riscooper].
- **The capability heat map** shows where to invest in order to improve. A process can work very well, be green on the [aula:mapacap] and still be first in the recovery queue.
- **The crisis criterion** says when the decision changes hands during the incident. It uses the limits set here, and it lives in [aula:crisecyber].
- **The value of the process.** Ipê-Roxo may earn more from lending than from salaries. That does not put lending at the front of the queue: the queue is ordered by what spoils first.

The last item is the hardest to say aloud. "Your process can wait" sounds like "your work is worth less". Those are different sentences, and whoever leads the analysis has to separate them before the first interview. The section "Break it on purpose" returns to this, with the theory and with a scene.

# imagine
## The fridge is right about urgency and misleads about what is connected to what
**Where the comparison works.** What spoils sooner comes first, and the price of the object stays out of the sum. It also shows that bearing zero hours and bearing a whole day are both honest answers. Nobody takes offence on behalf of the book.

**Where it misleads.** In a kitchen, each item spoils on its own. In a company, the ice cream is the password to the beans. The book on the shelf may be the notebook with the electrician's phone number. If you ask only "does this spoil?", the notebook is left till last, and it is what would have saved the evening. The section "Watch it unfold" works out that inherited limit.

**What it hides.** The power can go out on a July evening or on a January midday, and in Brazil, where January is high summer, the ice cream does not last equally long. Somebody may keep a medicine in there that needs the cold, and feel too shy to tell the visitor making the list. "What else is in this fridge, and whose is it?" is worth more than checking the top shelf twice.

**A test for your own comparison.** Finish this sentence: "if the power stayed off for longer than we imagine today, the order would change because…". If you have no answer, you have described one hour of the night, and not the whole night.

# preveja
## Five bets that impact analysis tends to lose
The prediction in the first pass set the noisy process against the silent one. The five below have evidence from outside banking. Write down your guess before you read each answer.

**"Whoever complains most suffers most."** Zhi Liu, Uma Bhandaram and Nikhil Garg studied the requests residents send to the city about fallen trees and potholes. Their problem is Marta's: did those who never called have no problem, or did they not call? They used **repeated** reports about the same case to tell the two apart. Across more than 100 thousand reports in New York and 900 thousand in Chicago, some neighbourhoods report three times as fast as others for similar cases. In New York, income, a degree and the share of white residents go along with reporting more [@liu2023, p. 1 and 8]. The statement's phone measures the damage **and** how readily people call. Someone paid through a company whose bank is down may not even know which bank to complain to.

**"Each hour of downtime costs about the same."** The Lawrence Berkeley laboratory brought together 34 datasets from surveys of electricity customers in the United States, run between 1989 and 2012, with more than 105 thousand responses [@sullivan2015, p. 16]. For a small business, an interruption of up to five minutes costs 412 dollars on average, and one of an hour costs 647 [@sullivan2015, p. xii]. Almost two thirds of the first hour's cost arrives in the first minutes: the equipment shuts down, the sale is lost, everything has to start again. The curve begins with a **jump**. A sheet that starts measuring at 1 hour cannot see it.

**"The person who knows the process can give you the lowest and the highest figure."** Jack Soll and Joshua Klayman asked people for intervals with a stated degree of certainty. The right answer fell outside them far more often than people expected. In some cases the interval had 40% of the width it needed. The size of the error changed with the way the question was asked [@soll2004]. Those were general knowledge questions, not banking operations. The direction is what matters: "between 80 and 120 thousand", said with confidence, calls for a second question, such as "what would have to happen for it to pass 300?".

**"Those who prepared recovered."** Christy Corey and Elizabeth Deitch surveyed managers of 183 organisations in the New Orleans area, six to eight months after Hurricane Katrina. Having an emergency plan, preparing for the storm and communicating well with staff had **no** real effect on performance. What weighed was the damage and, above all, the loss of customers and staff [@corey2011]. Read that slowly. Only surviving organisations answered, performance was rated by those in charge, and the preparation was for a storm, and not for months without residents. Even so, the study takes a comfortable promise out of circulation. The section "Break it on purpose" returns to it.

**"An hour without power is worth the same to everyone."** In Brazil, a study by the energy regulator estimated the cost of energy that goes undelivered, by type of consumer. For an unplanned interruption, the national figure is 19.70 reais per kilowatt-hour for an ordinary home and 4.40 for a low-income home, according to Maitê Nobre's dissertation at the Federal University of Itajubá [@nobre2017, p. 61]. Read it again. The poorer family appears with 22% of the other's damage. The method starts from consumption curves and from the value of lost leisure. It measures what money measures. If your curve contains nothing but reais, it carries the same choice.

## What the five have in common
In each one, somebody replaced the damage with a **sign** of the damage: the phone, the hourly average, the confidence in a voice, the existence of a plan, the price. Signs are useful and cheap. They always err on the same side, against those with less of a voice, less income or less practice at complaining.

# rodar
## Marta's queue gives the smallest worst damage, and that can be proved
In the first pass, the single team recovered three processes in two orders. The order of limit won. Was that luck with the numbers? An old result from operational research has the answer, and it uses exactly what Marta's sheet contains: one curve per process, which never falls.

In 1973 Eugene Lawler showed how to sequence jobs on a single machine so that the **largest** cost is as small as possible, for any cost function that never falls and with rules of the kind "this only after that" [@lawler1973]. The recipe walks backwards [@graham1979, p. 292]. Add up all the durations. Among the jobs that are allowed to come last, put at the end the one that costs **least** at that moment. Take it off the list and repeat.

::: teorema The rule of the last place
One team recovers $n$ processes, one after another, with no pauses. The damage of each depends only on the hour it comes back, and never falls. Let $P$ be the sum of the durations and $k$ the process with the least damage at hour $P$, among those that need not come before another. There is an optimal order, in the sense of the smallest maximum damage, in which $k$ is last.
:::

::: demonstracao
Take any optimal order, whose last process is $j \ne k$. Move $k$ to the end. The processes that came after $k$ now come back **earlier**, and their damage does not rise. Those before it do not change. And $k$ itself now comes back at hour $P$, with damage no greater than the damage $j$ had at that same hour, by the choice of $k$. So the maximum damage has not risen. The swap respects the dependencies, because nothing had to come after $k$. With $k$ removed, the problem is the same with one process fewer.
:::

When the damage is lateness against a limit, the rule becomes shortest limit first, known as Jackson's rule [@graham1979, p. 292]. That is what Marta used. The program applies the rule to the curves on the sheet and then checks it against every possible order. Between two measurements it assumes a straight line, and that assumption is ours.

```python rodar
from itertools import permutations

HOURS = [0, 1, 4, 8, 24]
CURVE = {
    "payments": [0, 30, 120, 300, 900],
    "salaries": [0, 0, 0, 110, 800],
    "statement": [0, 1, 5, 40, 90],
}
TAKES = {"payments": 2, "salaries": 3, "statement": 4}


def damage(p, t):
    y = CURVE[p]
    i = max(k for k in range(4) if HOURS[k] < t)
    step = (t - HOURS[i]) / (HOURS[i + 1] - HOURS[i])
    return y[i] + (y[i + 1] - y[i]) * step


def lawler_queue():
    left, order = set(TAKES), []
    while left:
        end = sum(TAKES[p] for p in left)
        last = min(sorted(left), key=lambda p: damage(p, end))
        order.insert(0, last)
        left.remove(last)
    return order


def assess(order):
    hour, losses = 0, []
    for p in order:
        hour += TAKES[p]
        losses.append(damage(p, hour))
    return round(max(losses)), round(sum(losses))


print("rule:", lawler_queue())
for order in sorted(permutations(TAKES), key=assess):
    print(*assess(order), " > ".join(order))
```

Each line gives the worst damage, the sum of the damage and the order. The rule returns payments, salaries, statement, with a worst damage of 60 thousand. The order of arrival, which began with the statement, leaves 210 thousand on payments. The worst of all passes 337 thousand.

Knowing the theorem brings a political gain as well as a technical one. Marta does not need to argue that salaries matter more than the statement. She shows that any other queue makes the worst case worse, using the curves **they** gave her. Whoever disagrees has a place to disagree: the curve itself.

## The limit says what is allowed; the total damage chooses among the allowed
The rule of the limit hides a subtlety. Take two invented processes. The first takes 1 hour to come back, can bear 10 and loses 40 thousand an hour. The second takes 4 hours, can bear 6 and loses 10 thousand an hour.

| Queue | When they come back | Within the limit? | Damage added up |
|---|---|---|---|
| Shortest limit first | the second at hour 4, the first at hour 5 | both | $40 + 200 = 240$ thousand |
| The other one first | the first at hour 1, the second at hour 5 | both | $40 + 50 = 90$ thousand |

Both queues meet everything. One costs almost three times the other. The order of limit guarantees that, if there is a way for nobody to be late, it will find it. It does not guarantee the cheapest way.

For the damage added up, when each process loses a fixed amount per hour, the best order follows the ratio of hourly loss to duration, from largest to smallest. That is Smith's rule, from 1956 [@graham1979, p. 292]. It first attends to what relieves a lot and finishes soon.

Now shorten the second process's limit to four and a half hours. The cheap queue overshoots it by half an hour. No rule settles this, because it has become a question about values: is half an hour of lateness on the second worth 150 thousand on the first? If the limit came from a law or from someone's life, the answer is no. If it came from a rounded guess, perhaps the answer is to revisit the limit. The sum does not decide, but it shows the price of the decision before the bad night.

With several teams, limits, dependencies and curves of any shape, no fast recipe for the perfect queue is known. Even with a single team, minimising the weighted sum of lateness is already among the hardest problems in the field [@graham1979, p. 293]. In practice, with ten processes, use the order of limit, check whether it fits, and improve it by hand.

## Does it fit the team? A test of sums answers before the disaster
Davi asked the board for a short limit on the statement, 8 hours. The second option in the first pass said the team would be stretched. We can say more than that.

::: teorema When a single team meets every limit
Sort the processes from the shortest limit to the longest. A queue with no lateness exists if and only if, for each process, the sum of the durations up to and including its own does not pass its limit.
:::

::: demonstracao
If the sums fit, the order of limit is itself a queue with no lateness. Now suppose one sum does not fit: the durations of processes $1$ to $m$ add up to more than the limit $T_m$. In any queue, the last of those $m$ to come back does so after the sum of them all. Its limit is at most $T_m$, because the list is sorted. So it is late, whatever the queue.
:::

| Process | Takes | Limit | Sum so far | Does it fit? |
|---|---|---|---|---|
| Payments | 2 h | 4 h | 2 h | yes |
| Salaries | 3 h | 8 h | 5 h | yes |
| Statement, with the limit Davi asked for | 4 h | 8 h | 9 h | **no** |

With one team and these durations, the promise to Davi is false in **every** queue. One hour is missing. The conversation moves. Instead of "is the statement critical?", it becomes "where does one hour come from?". There are four answers: shorten one of the recoveries, give somebody a longer limit, create a way of working without the system, or have more trained people.

Splitting the team of four into two pairs seems to solve it. One pair does payments and salaries, the other does the statement. If each pair were as fast as the whole group, everything would be back in 5 hours. If each pair takes twice as long, salaries come back at hour 10 and overshoot. The turning point is 60% more: $5 \times 1.6 = 8$. Before promising anything, somebody has to time a pair at work. That is an excellent subject for the next exercise.

```svg alt="Three blocks in a row: payments from 0 to 2 hours, salaries from 2 to 5, statement from 5 to 9. The 8-hour limit cuts through the statement block" legenda="The width of each block is its duration. The red line is the limit requested for the statement. The dark stretch, one hour long, does not fit in any order. The dot travels along the team's time."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="25" y="64" width="74" height="50" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="62.0" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700"></text><rect x="101" y="64" width="112" height="50" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="157.0" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">salaries</text><rect x="215" y="64" width="150" height="50" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="271.0" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">statement</text><text x="62" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2 h</text><text x="48" y="52" font-size="15" fill="#fb8b8b" text-anchor="start">payments</text><rect x="328" y="65" width="36" height="48" fill="#5b2229"/><path d="M328 44V136" stroke="#fb8b8b" stroke-width="4"/><text x="322" y="40" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">limit: hour 8</text><text x="24" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="100" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="214" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="328" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="366" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="200" y="186" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">2 + 3 + 4 = 9 hours of work</text><text x="200" y="210" font-size="16" fill="#fb8b8b" text-anchor="middle">one hour does not fit in any order</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 128H366"/></circle></svg>
```

## Limits are inherited along the arrow, usually by whoever nobody interviewed
Ipê-Roxo interviewed the owners of twelve processes. Nobody interviewed the password service. It loses no money when it stops: the others do. By its own curve, it could be left till last.

::: definicao Inherited limit
If process $c$ needs resource $r$ and still spends a time $w_c$ after $r$ is back, the resource must be back by $T_c - w_c$. The inherited limit of $r$ is the smallest of those values among all that depend on it, and its final limit is the smaller of the inherited one and its own.
:::

| Who uses the password service | Limit | Work after the password | Passwords must be back by |
|---|---|---|---|
| Payments | 4 h | 1 h | 3 h |
| Salaries | 8 h | 2 h | 6 h |
| Statement | 24 h | 1 h | 23 h |

The inherited limit is 3 hours, shorter than that of any process on the list. The sum repeats arrow by arrow: the network's name service, which the passwords depend on, inherits even less. This is why an analysis that lists only business processes produces an impossible queue. It puts payments at the top and forgets the key to the door.

If the graph has no loops, the sum comes to an end and a starting order exists. If there is a cycle, none does.

::: teorema No cycle means an order, a cycle means none
An order in which every resource comes back after the ones it needs exists if and only if the dependency graph has no cycle.
:::

::: demonstracao
If the order exists, follow the arrows of a cycle: each resource would come back after the next, and the first would come back after itself, which is impossible. If there is no cycle, some resource depends on nothing else that is still down; otherwise, following the arrows in a finite set would end up repeating a name, and that would be a cycle. Restart that resource, remove it and repeat.
:::

The commonest cycle is a quiet one. To enter the panel that restarts the password service, a person types a password. The plan needs a written way out: an emergency account kept outside the system, tested, with a record of who used it. In "Break it on purpose", two real cases show what happens when nobody has drawn the cycle.

```svg alt="Dependency network: network names link to the password service, which links to payments, salaries and statement. The limits are 2, 3, 4, 8 and 24 hours" legenda="The limits on the right came from the interviews. Those on the left were worked out, walking against the arrows. The dot shows the order of the return. The box with no owner is the one with the shortest limit."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="70" y="26" font-size="15" fill="#facc15" text-anchor="middle">worked out</text><text x="318" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">interviewed</text><rect x="12" y="96" width="104" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="64" y="120" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">names</text><text x="64" y="150" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">2 h</text><rect x="146" y="96" width="96" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="194" y="120" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">passwords</text><text x="194" y="150" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">3 h</text><path d="M116 130L143 130" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M143 130L135.1 125.7L135.1 134.3z" fill="#facc15"/><rect x="284" y="42" width="106" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="337" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">payments</text><text x="337" y="86" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">4 h</text><path d="M242 130L281 69" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M281 69L273.1 73.3L280.4 78.0z" fill="#fb8b8b"/><rect x="284" y="108" width="106" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="337" y="130" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">salaries</text><text x="337" y="152" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">8 h</text><path d="M242 130L281 135" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M281 135L273.7 129.7L272.6 138.3z" fill="#34d399"/><rect x="284" y="174" width="106" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="337" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">statement</text><text x="337" y="218" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">24 h</text><path d="M242 130L281 201" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M281 201L281.0 192.0L273.4 196.2z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M116 130H242L281 69"/></circle><text x="130" y="196" font-size="16" fill="#facc15" text-anchor="middle">no owner,</text><text x="130" y="216" font-size="16" fill="#facc15" text-anchor="middle">shortest limit</text></svg>
```

## The right reinforcement fits into two days, and the sum says when it pays
Jonas almost took salaries off the list because of an average. The fix added readiness on days 29 and 30. What is that worth? The numbers are invented. One night of reinforcement costs 6 thousand. With it, 80% of the loss from a day of downtime is avoided.

Reinforcing one day pays when the chance of a stoppage on that day, times the loss avoided, passes 6 thousand. On day 29 the loss avoided is $0.8 \times 800 = 640$ thousand, and the minimum chance is $6 / 640$, close to 0.9%. On day 30 it is $6 / 560$, close to 1.1%. On the other 28 days the loss is zero, and reinforcement never pays.

Reinforcing the whole month would cost 180 thousand. Reinforcing two days costs 12 thousand and protects the same amount. Jonas's average erred on the low side and took salaries off the list. Fear of being wrong would lead to the opposite extreme and spend fifteen times more. The calendar avoids both mistakes.

::: limite What the sum assumes
That the chance of stopping is the same every day. It may not be. At the end of the month there is more volume and more hurry, and changes left to the last minute go in together. If the chance rises precisely on day 29, reinforcement is worth more than the sum says. Look in the organisation's incident log for the days of the month on which stoppages fell, before assuming they are all alike.
:::

# linhas
## The note from the owner of salaries changes the nature of the limit
The fifth line of the sheet says there is a cut-off time at the end of the day. It does more than explain the jump. It shows that the damage on salaries follows a **clock on the wall**, and not a stopwatch.

Suppose the cut-off is at 5 pm. Lia was thinking of a stoppage in the morning. Change the hour at which it begins.

| The stoppage begins at | Time to the cut-off | What Lia's curve said for that length of time |
|---|---|---|
| 9 am | 8 hours | already past the tolerance |
| 1 pm | 4 hours | zero loss |
| 3 pm | 2 hours | zero loss |
| 4.30 pm | half an hour | zero loss |

The curve on the sheet was drawn for 9 in the morning, and nobody wrote that down. For a stoppage at 4.30 pm, it promises 4 quiet hours. There are 30 minutes.

::: teorema A wall-clock limit does not fit into a number of hours
Suppose the damage appears only if the process is down at the instant $H$. For a stoppage that begins at $s < H$, the tolerable time is $H - s$. The smallest of these, over all possible starts before $H$, comes as close to zero as you like.
:::

::: demonstracao
If the stoppage ends before $H$, there is no damage; if it runs across $H$, there is. So the longest time without damage is $H - s$. As $s$ approaches $H$, that difference approaches zero.
:::

The consequence is strong. No recovery goal in hours protects salaries from a stoppage at 4.30 pm. The remedy lies elsewhere: **move away from the clock**. Sending the batch at 11 am instead of 4 pm gives six hours of slack on any day, without buying any equipment. When the analysis finds a wall-clock limit, the first question is whether the work can finish earlier, and only the second is what it costs to come back quickly.

The British regulator accepts both forms. A tolerance can be a period, such as 24 hours, or a **point in time**, such as the end of the day [@ss121, § 3.12]. It also reminds firms that the tolerance applies at peak times as well as on normal days [@ss121, § 3.9].

```svg alt="A day's clock with the cut-off at 5 pm. Three stoppages, beginning at 9 am, 1 pm and 4.30 pm, have 8 hours, 4 hours and half an hour until the cut-off. A batch sent at 11 am escapes the last two" legenda="Each bar is the time left until the cut-off. The same team and the same system have eight hours or thirty minutes, depending on the hour of the failure. The green mark is the batch sent early: after it, the cut-off is no longer a threat."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M20 38V44" stroke="#475569" stroke-width="2"/><text x="56" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">9:00</text><path d="M56 38V44" stroke="#475569" stroke-width="2"/><path d="M92 38V44" stroke="#475569" stroke-width="2"/><text x="128" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">11:00</text><path d="M128 38V44" stroke="#475569" stroke-width="2"/><path d="M164 38V44" stroke="#475569" stroke-width="2"/><text x="200" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">13:00</text><path d="M200 38V44" stroke="#475569" stroke-width="2"/><path d="M236 38V44" stroke="#475569" stroke-width="2"/><path d="M272 38V44" stroke="#475569" stroke-width="2"/><path d="M308 38V44" stroke="#475569" stroke-width="2"/><text x="344" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">17:00</text><path d="M344 38V44" stroke="#475569" stroke-width="2"/><path d="M380 38V44" stroke="#475569" stroke-width="2"/><path d="M20 44H380" stroke="#475569" stroke-width="2"/><rect x="56" y="62" width="288" height="28" rx="4" fill="#34d399"/><text x="254.0" y="82" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">8 h</text><rect x="200" y="106" width="144" height="28" rx="4" fill="#facc15"/><text x="272.0" y="126" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">4 h</text><rect x="326.0" y="150" width="18.0" height="28" rx="4" fill="#fb8b8b"/><text x="318.0" y="170" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">30 min</text><path d="M344 36V204" stroke="#fb8b8b" stroke-width="4"/><text x="344" y="222" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">cut-off</text><path d="M128 50V204" stroke="#34d399" stroke-width="3" stroke-dasharray="6 4"/><text x="128" y="222" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">batch sent early</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 44H344"/></circle></svg>
```

## The interview is a search, and each question halves the interval
Marta measured 1, 4, 8 and 24 hours. For payments, that left a three-hour interval between what is known to be safe and what has already overshot. How many questions are missing?

::: teorema Questions needed for the precision you want
If the damage never falls and the limit lies in an interval of width $L$, always asking about the middle reduces the uncertainty to $L / 2^k$ after $k$ questions. To reach a precision $\epsilon$, $k = \lceil \log_2 (L / \epsilon) \rceil$ questions will do.
:::

::: demonstracao
Ask whether the damage at the midpoint passes the tolerance. If it does, the limit is in the first half; if not, in the second, because the curve never falls. The width halves with each answer. We want $L / 2^k \le \epsilon$, which is the same as $k \ge \log_2 (L / \epsilon)$.
:::

For payments, $L = 3$ hours. With three questions the uncertainty falls to a little over 20 minutes. With four, to 11. A spreadsheet with 24 columns asks the person for 24 numbers and gets fatigue. Asking about the middle asks for three comparisons.

The question changes shape as well. "How much is lost in two and a half hours?" asks for a calculation. "At two and a half hours, are we already past what the board accepts, or not yet?" asks for a comparison, which memory handles better. After it comes the most valuable one: **"what happens in this hour that was not happening in the one before?"**. If the answer is a fact, such as a cut-off, a fine, a change of shift or a stock that runs out, you have found a step. If it is "it gets steadily worse", you have a ramp, and precision matters less.

Here is a forty-minute script, with one person who does the work and one who answers for it:

1. **Tell me about the last day this stopped.** Date, hour, how long, who called first, what you did with paper and phone.
2. **Who is on the other side?** Which person goes without what. If the answer is the name of a system, ask again.
3. **What are the worst day and the worst hour to stop?** Only then draw the curve, for that hour.
4. **Halving**, down to the precision that would change a decision.
5. **What do you need in order to come back?** A password, a file, a person, a supplier. Each answer is an arrow.
6. **How do you live without the system in the meantime?** Is there a manual way? For how many hours, with how many people?
7. **What am I not asking?**

The sixth question changes the curve. If the branch can pay by hand for three hours, the system's limit grows by three hours, and the price becomes training people and reconciling afterwards. Many analyses record the limit without the manual way, and then buy technology to cover what a printed folder would have solved.

## Early notice shortens the curve too
The first option in the first pass was to keep the statement's 24 hours and prepare a notice. It looked like a consolation prize. The electricity industry has a number that makes you think.

In the Brazilian study on the cost of missing energy, a **planned** interruption is worth a fraction of an unplanned one. An ordinary home goes from 19.70 to 2.60 reais per kilowatt-hour. The dissertation explains that the regulator's technical note fixed that ratio at 13% [@nobre2017, p. 61 and 62]. It is a parameter that was adopted, and not a measurement made family by family. The idea behind it is familiar to anyone: if you know the power goes off at 2 pm, you do the washing in the morning.

Nobody gives a day's notice of a system failure. But a notice in the **first minute**, with a likely time of return, gives the shopkeeper a chance to close the till another way. The hourly damage depends on what people manage to do while they wait, and that depends on what they know. So the curve ought to be drawn twice: with honest notice and without it. The gap between the two is the value of the message, and it usually costs less than a server.

## Money, people and law do not add up; each has its own line
The rule speaks of effects. NIST suggests categories that belong to the organisation, with scales that describe severity [@nist34, p. 17]. The next temptation is to give each category a mark from 1 to 5, add them up and sort by the total. It seems fair. The result depends on how the scale was written.

| Process | Money | People | Total | Total if the 5 for people becomes 7 |
|---|---|---|---|---|
| Lending to companies | 5 | 2 | **7** | 7 |
| Benefit payments | 1 | 5 | 6 | **8** |

The word describing the top mark did not change. Only the number stuck to it did, and the queue turned round. Marks like these express order, not distance; [aula:matrizrisco] takes the problem apart at leisure.

This lesson's way out is not to add. Each effect gets its own tolerance, in words: up to 100 thousand reais; nobody without the month's money; no legal deadline missed. The limit of the process is the **smallest** of the limits set by each effect.

$$ T_p = \min\{\, T_p^{\text{money}},\; T_p^{\text{people}},\; T_p^{\text{law}} \,\} $$

::: teorema The smallest value does not mind the scale
If each effect is measured on its own scale and the tolerance is written on the same scale, replacing the scale with another that preserves the order changes none of the limits, nor the smallest of them.
:::

::: demonstracao
Let $g$ be a function that strictly preserves order. Then $D(t) \le \tau$ holds exactly when $g(D(t)) \le g(\tau)$. The set of acceptable times is the same, and so is the largest of them.
:::

The price of the smallest value is that it makes no trades. A process with one grave effect and four mild ones sits on the same line as another with five grave ones. For the limit, that is right: a single effect beyond its line already does the harm. To decide **where to spend** when you cannot protect both, the other lines matter again, and the choice belongs to whoever answers for it.

## The average curve hides who overshoots first
The same stoppage lasts equally long for everyone and hurts in different ways. Amir Esmalian and colleagues studied households in the Houston area after Hurricane Harvey in 2017. They use the idea of a **zone of tolerance**: how long the household can cope without the service. It depends on need, preparation, whether a substitute exists, the support network and earlier experience, and it varies between social groups [@esmalian2021].

Take that to Ipê-Roxo. The statement can wait 24 hours on average. Someone with three accounts in different banks may cope for a week. The owner of a corner shop who closes the till from the statement and pays her supplier in the evening can cope until 7 pm. The single curve added the two together and came to 90 thousand, ten below the line.

The fix fits into one more column on the sheet: **"who overshoots before everyone else, and when?"**. It does not force you to speed up the whole process. Often a way out for that group is enough, such as a balance by phone. The third option in the first pass, redoing the curve with effects beyond money, was the beginning of this. Notice what it demands: hearing people who were not in the meeting.

The energy figure in "Predict" is the warning. If the analysis measures nothing but loss in reais, a person who has little loses little. The method means no offence. It repeats, in the recovery queue, the inequality that was already there in income.

## The point where the curves cross is not the cheapest
The NIST guide has a chart that has become standard in presentations. One curve falls: the longer you accept being down, the cheaper the solution. The other rises: the longer the downtime, the greater the damage. The text points to where they cross as the balance point [@nist34, p. 18]. The drawing teaches the idea of the trade-off well. Its literal reading is wrong.

::: teorema The best point is where the slopes cancel out
If the total spend is $G(t) = C(t) + D(t)$, with $C$ and $D$ differentiable, then at an interior minimum $C'(t) = -D'(t)$. The crossing $C(t) = D(t)$ is a different condition.
:::

::: demonstracao
At the interior minimum, $G'(t) = C'(t) + D'(t) = 0$. Nothing in that equality forces the two values to be equal. One example separates them: with $C(t) = 64/t^2$ and $D(t) = t$, the crossing is at $t = 4$, with a total spend of 8. The derivative vanishes at $t^3 = 128$, close to $t = 5.04$, with a total spend close to 7.56.
:::

Why does the chart mislead so well? Because with $C(t) = a/t$ and $D(t) = bt$ the two points coincide: both sit at $\sqrt{a/b}$. That is the drawing almost everyone sketches. With a step, as in salaries, neither the crossing nor the derivative helps: the best point tends to be one pace before the step, and the question goes back to where the step is.

## The process sheet, filled in
Each process at Ipê-Roxo ends the analysis with a sheet. This is the one for salaries. The numbers are invented.

| Field | What is written |
|---|---|
| What it is, and for whom | crediting pay to the accounts of people who work for the client companies |
| Who answered | Lia, process owner, and Tomé, who runs the batch; 14 December |
| Worst plausible situation | day 29, with the batch not yet sent |
| Type of limit | wall clock: 5 pm |
| The effect that rules | people without their pay on the day; in reais, 110 thousand at the eighth hour of a stoppage that begins at 9 am |
| What is guaranteed and what is a guess | guaranteed up to 4 hours for a stoppage at 9 am; between 4 and 8, a guess |
| Manual way | none today |
| What does it need to come back? | passwords, network, the client company's file, a person who knows how to resend |
| Who overshoots before everyone else | people paid by the day whose rent is due on the 30th |
| Proposed change | batch sent at 11 am, from February |
| Evidence missing | resending a test batch, timed, in the March exercise |
| What forces a rewrite | a new cut-off time, a client with more than 20% of the volume, an exercise that contradicts the sheet |

The last two rows give the document life. The exercise comes in **before** the sheet is approved as truth, and it has the right to bring the sheet down. How to time the exercise, and what a single test does not prove, are in [aula:riscooper].

On frequency, the CMN rule says "adequate" and the CVM rule says no more than a year. A trigger tied to events usually catches more than the calendar does. If the process changes three times a year and the sheet is reviewed in January, it describes a process that has ceased to exist for much of the year. The review date is a floor.

# quebre
## In Texas they cut off the gas to save power, and the power came from gas
Jonas's average got a sum wrong. One mistake comes before any sum: the resource nobody put on the list. This case is real, and two United States energy authorities investigated it [@ferc2021].

In February 2021 a cold wave brought down power stations in Texas. There was not enough electricity, and the grid operator had to cut off whole neighbourhoods so that the system would not collapse. The plans for the cuts protected critical consumers: hospitals, police, fire stations, water. Many of the power stations burn gas. And the wells, the compressors and the plants that treat the gas use electricity.

Most of the gas facilities the investigators surveyed **had not been identified as critical load**, nor protected in any other way. The operator did not foresee that its own cuts would stop gas production and, with it, more power stations [@ferc2021, p. 155]. Loss of power, counting both the weather and the cuts, accounted for 23.5% of the fall in gas production during the event. The report warns that it cannot separate one cause from the other [@ferc2021, p. 175].

Where was the list? In a register that relied on the facility itself to notify its utility [@ferc2021, p. 43]. The head of one utility said it began the event with 35 gas facilities on its "do not turn off" list and had added another 168 by the end [@utexas2021, p. 32]. The analysis was done during the crisis, one phone call at a time.

One detail sounds like a joke and is an incentive. At least five sites that declared themselves critical gas infrastructure were taking part in a programme that **pays** participants to switch off when electricity is short. They declared themselves critical only after they had been switched off [@utexas2021, p. 56]. Whoever filled in one form was after some income; whoever should have filled in the other may not have known it existed.

And nobody could call it new. The same report recalls that after another cold wave, in 2011, there was already a recommendation to review which gas production and transport loads were critical [@ferc2021, p. 48]. Ten years separate the recommendation from the blackout.

| What the analysis lacked | The question that would have found it |
|---|---|
| The cycle: power needs gas, gas needs power | "What do you need in order to come back? And what does that need?" |
| An owner for the list | "Who **goes looking** for the critical ones that did not register?" |
| The contract that said the opposite | "In what other role does this same site appear?" |

```svg alt="Cycle between power station, grid, gas compressor and gas. The power cut hits the compressor, which reduces the gas for the power station. A label shows the compressor was not on the critical list" legenda="Follow the dot. Each turn of the cycle makes the next one worse. The cut was meant to relieve the grid and hit those who fed the power stations. The dashed box is what the list was missing."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="134" y="16" width="132" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">power station</text><text x="200" y="62" font-size="15" fill="#a9b7c6" text-anchor="middle">burns gas</text><rect x="262" y="106" width="126" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="325" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">grid</text><text x="325" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">short of power</text><rect x="126" y="196" width="148" height="58" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="200" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">gas compressor</text><text x="200" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle">not on the list</text><rect x="12" y="106" width="126" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="75" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">gas</text><text x="75" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">runs low</text><path d="M266 58L318 103" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M318 103L314.9 94.6L309.2 101.1z" fill="#6aaeff"/><path d="M318 164L276 206" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M276 206L284.6 203.5L278.5 197.4z" fill="#fb8b8b"/><path d="M126 214L82 167" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M82 167L84.2 175.7L90.5 169.8z" fill="#34d399"/><path d="M82 106L132 58" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M132 58L123.3 60.4L129.3 66.6z" fill="#34d399"/><text x="352" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">power cut</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M266 58L325 106V164L274 208H126L75 164V106L134 58Z"/></circle></svg>
```

## The status page depended on the service that had gone down
The second case is smaller and closer to people who work with systems. On 28 February 2017, someone on the Amazon Web Services team ran a command to remove a few servers from the S3 storage service in one region. A value typed wrongly removed more than intended, and two subsystems had to be restarted completely. In the larger regions that had not been done for many years, and it took longer than expected [@aws2017].

For almost two hours, the company could not update the state of its services on the public status page. The console behind the page depended on S3 itself. Notices went out through a social network and in a text at the top of the page [@aws2017].

Read it with this lesson's method. "Telling customers" is a process. It loses little money per hour and rarely appears on a list of critical ones. Yet its limit **shrinks** whenever any other process stops: the moment it matters most is when everything is down. The Brazilian rule puts communication inside the plan [@cmn4557, art. 20, III]. Treat the notice as a process with a sheet of its own, and ask it the question that was missing: what do you need in order to work **on the day we are not working**?

The account is the company's own. It tells what the company wished to tell, and it serves well for the dependency, which the company admits and says it has fixed.

## The critical list nobody could justify
Ilse van Beulen studied continuity from the inside at a large South African financial group. [aula:riscooper] tells the story of the exercises. What matters here is the list. The critical applications were on it, and people could explain **by word of mouth** why each was critical. For the older systems, there was no written analysis at all to support their place on it [@beulen2010, p. 65].

So the team created a form. It asked for the analysis for the replacement of the email system. A technology executive replied that it was red tape, a waste of time, and that he would not take part. The architect's answer was equally negative. The coordinator wrote down what she felt: if you cannot justify why an application is critical, you cannot justify why continuity exists. And if the executives think it wastes time, how do you convince the people below them? [@beulen2010, p. 72]

It would be convenient to blame ill will. Look at the request from the side of whoever received it. The form arrived in the middle of a project with a date. It asked for what he already knew, for another area to use. It did not say what would change for him. Further down, a theory of power helps explain why so many intelligent people answer like that.

This is a study of one company, done by an insider, with the quotations she chose. It is worth reading as the description of a mechanism, and not as a statistic.

## Some people want to tear impact analysis up
One school of practitioners, known as adaptive business continuity, proposes to **drop** impact analysis. The whole argument deserves a hearing, because it is right on points this lesson defends as well [@lindstedt2015].

The damage depends on too many factors, they say, and on the exact moment. Forcing a single number for the limit is almost always impossible and inaccurate; the honest answer to "how soon must this be back?" is "it depends". Leaders already know what is critical, from experience. The recovery sequence can only be decided on the day, because every disaster is different. Effort should go into training people and improving the ability to respond, and not into producing paper. The only time limits worth keeping are precise and known, such as a threat to life, the law and contracts.

::: debate Does impact analysis help or hinder?
**Against.** The numbers on the sheet are fragile. Research on intervals supports this school: people are too sure [@soll2004]. The Katrina study helps it too, because the written plan made no difference to performance [@corey2011]. And many real analyses end in a folder nobody opens.

**In favour.** "Leaders already know" is what happened in Texas, where those who ran the grid did not know what they did not know. Lia, who owns the process, got her own limit wrong until she saw the four measurements. The sequence on the day will be different, and even so the **dependency** between password and payment does not change with the type of disaster.

**Where the two meet.** The value lies less in the number and more in what the interview uncovers: the 5 pm cut-off, the missing arrow, who overshoots first. A number labelled "guess" is honest. The same number with no label is what the adaptive school is right to fight.
:::

The school itself measures little of what it promises. A paper by one of its authors calculates that the approach delivers value at least eleven times faster. The calculation uses a hypothetical organisation and hours he estimated, and the abstract warns that the margin of error may be wide [@lindstedt2020]. Both schools ask for trust with little proof. If you choose one, agree on the same day what would count as a sign that you were wrong.

## Is preparing useless? What Katrina lets us say
Corey and Deitch's result deserves a second reading, because someone will use it against your budget. The plan, the preparation and the communication had no real effect on performance, six to eight months later [@corey2011]. Three explanations fit the data that the abstract describes:

1. **The plan did not cover what happened.** It dealt with the storm. The damage came from an empty city, without customers and without staff.
2. **The cases where a plan was missing are not in the sample.** Only organisations that survived answered. If some closed for want of a plan, the study does not see them.
3. **The plan really is no use.** It is possible, and the data do not rule it out.

The first explanation is a lesson for the sheet. The damage of a long stoppage changes in kind. The electricity report gives the same warning: its estimates are for short interruptions, of up to 24 hours, and must not be used to plan for stoppages lasting days, because the indirect effects on the economy around them are left out [@sullivan2015, p. xiv]. At Ipê-Roxo nobody measured the statement after a day. Marta's sentence, "up to 24 hours, and no further", is the most important one in the meeting.

## Measuring how much your absence hurts is measuring how much power you have
Why does the conversation about criticality get so heated? A theory from 1971 has an answer that should alarm whoever leads the analysis.

David Hickson and colleagues proposed that a unit's power inside an organisation comes from three things: coping with other people's uncertainty, being hard to replace, and being central to the flow of work [@hickson1971]. In the second part of the study, with seven organisations of four units each, centrality was split in two: how many units depend on you, and **how quickly** your stopping reaches the final output [@hinings1974]. Read that last one again. It is the definition of the tolerable time.

Without saying so, impact analysis is an instrument that measures one of the sources of power and publishes the result in a table. Whoever is at the top gains an argument for the year's budget. Whoever is at the bottom reads that they can be done without. It is no surprise that people negotiate the curve.

Budgets have in fact been studied from this angle. Jeffrey Pfeffer and Gerald Salancik measured the power of the departments of one university in the United States. The more powerful ones received a larger share of the money, even after allowing for workload, national standing and size. The more powerful the department, the less its money followed its work [@pfeffer1974]. It is one university, with measures of association. It is good for a question Marta can ask in silence: if I sorted the twelve processes by the rank of whoever defends them, would the queue look like this one?

Michael Jensen describes the other side. When reward depends on a negotiated target, whoever negotiates it has a motive to lie, so does whoever receives it, and the organisation loses the information it needed to coordinate its areas. He admits that the evidence on what this costs is not extensive [@jensen2003]. Swap "target" for "criticality level" and the mechanism stays the same.

## The owner who asked not to be critical
Everyone is ready for the person who inflates their own process. The more dangerous case is the opposite.

Célia looks after the end-of-day closing at Ipê-Roxo. The closing runs overnight and produces the balances the bank opens with. Her sheet says: "Can wait 24 hours". Marta follows the arrows and finds something else. Without the closing by 6 am, payments do not open.

Marta stops at Célia's desk late in the afternoon.

"Did you know about the arrow?"

"I did. You asked about **my** process. Mine can wait." Célia closes the door. "Let me be frank. In 2023 my other area became critical. I got two exercises every six months, an audit and Sunday on-call. I did not get anyone. I have three people. One has already told me that, with on-call, they are leaving. If they go, your critical closing really will stop."

In the corridor, Jonas asks for something else. "Leave Célia alone. With one more short limit, my team's sum does not work, and the report will show it." And Davi still wants the statement at the top, for a reason nobody had told Marta: at this bank only critical processes qualify for the renewal budget, and his system is fourteen years old.

Stop and look at the three of them. The same word **pays** Davi and **charges** Célia. One inflates, the other hides, and neither lied about a number. Célia gave a literal answer to a badly made question, and the question was Marta's.

Marta sees three ways forward.

**Write 6 am on the sheet herself.** The figure is right today. Célia learns that a frank conversation turns into minutes, and the next person will answer even more literally.

**Accept the 24 hours with a footnote.** The relationship stays whole. Whoever reads the table at 3 am does not read footnotes. The document goes to the management bodies with a limit that two people know is wrong.

**Separate the limit from the bill.** The sheet goes out today with "6 am, limit inherited from payments", signed by Marta and read first by Célia. Beside it, a new column: "covered?". The answer is **no**. And Marta takes to the board, together with the sheet, the price of covering it: paid on-call in rotation, with one person from payments trained in the closing, and Célia's exercise held on the same day as the payments one, instead of two more. Without that, the column goes on saying no, with a date.

Marta chooses the third, and it is expensive. The table reaches the management bodies with a hole on display, under the name of the director who sponsors her work. Jonas is annoyed, because his team's sum shows up as well. Célia gets a promise, and not a person. If the board has not answered in thirty days, the column goes red in writing, and the one who brought the bad news was Marta.

One limit has nothing to do with relationships. If anyone asked for the arrow to be removed from the document that goes to the regulator, that would no longer be a negotiation over words. It would be false information. The route then is the compliance area, on the same day.

::: exercicio Answer Célia
Write what you would tell her the next morning, in no more than eight lines, **before** publishing the sheet. She must leave knowing what will be written, what you are asking for on her behalf, and what you cannot promise.
:::

::: solucao How to mark it, from 0 to 5
**One point for each item.** (1) You own the badly made question. (2) You state the limit that will be published, with the arrow, without asking permission for the fact. (3) You repeat her fear in her own words, without telling the board who threatened to leave. (4) You bring a concrete request on her behalf, with a date. (5) You say what you do not control.

**One possible answer.** "Célia, the question I asked yesterday was wrong, and your answer was right for it. The limit that goes on the sheet is 6 am, because payments wait for the closing. You will read it before anyone else, today at 11. The same page says that this is not covered, and what is missing: paid rotation, one person from payments trained with you, and a single exercise, shared with theirs. I will not say that someone may leave. I will say that three people cannot sustain on-call. The board answers by the 30th. I cannot promise it will be a yes. I can promise that, if it is a no, it will be written down who decided."

**Lose a point** for opening with praise and burying the limit at the end, for promising the new post, or for writing "we will all have to pull together".
:::

**One step up.** A principal notices that the fault lies in the label. A single word carries three things: the limit, the budget and the load of exercises. She proposes separating them, each with its own criterion: the budget follows the **distance** between the limit and the measured time, and not the title of critical. Inflating then stops paying, and hiding stops protecting. A director reads the scene as the result of her own rules. She was the one who created the budget "for critical processes only" and, a year later, the audit "for critical processes only", each for a good reason. The question for her is short: what price do we charge people who tell us the truth about a risk, and who is paying it?

## When the method does not fit
- **Danger to life.** If the stoppage can hurt somebody, do not draw a curve in reais to find the acceptable hour. The limit comes from medicine, engineering or the law.
- **A very small organisation.** Six people in a room can answer the seven interview questions in a morning. Keep the arrows and the worst day, and leave out the table.
- **A business that changes every week.** The curve ages before the meeting. Keep the dependencies and review the limits by trigger.
- **Damage that does not come from stopping.** Wrong balances, leaked data and fraud happen with the system up. NIST's newer version asks you to include them [@quinn2025, p. 11], and downtime is a poor ruler for them.
- **A decision already taken.** If the statement's budget has been signed, the analysis becomes a ceremony. Say so, and save the interviews.

# agora
## Exercises for paper
::: exercicio 1. Read the interval
A process loses 10 thousand in 1 hour, 60 thousand in 3 hours and 140 thousand in 6. The tolerance is 100 thousand. Which limit can you guarantee today? How many questions about the middle does it take to bring the uncertainty down to 45 minutes or less?
:::

::: solucao
Guaranteed: 3 hours, the last measurement below the line. The curve crosses somewhere between 3 and 6, an interval of 3 hours. One question leaves 1 h 30 min; two leave 45 minutes. By the formula, $\log_2(3 / 0.75) = 2$. Whoever answered "at around 4 h 30 min" drew a straight line between the points, and needs to say it is a guess.
:::

::: exercicio 2. Does it fit?
A single team. Process A: takes 2 hours, limit 3. B: takes 3, limit 6. C: takes 2, limit 6. D: takes 1, limit 10. Is there a queue with nobody late? If not, what is the smallest change that solves it?
:::

::: solucao
In order of limit, the sums are 2, 5, 7 and 8. The third passes 6, so **no** queue meets everything. One hour is missing. It is solved by taking one hour off the duration of A, B or C, or by giving B or C a limit of 7. Changing D does not help, because it was already after the squeeze. Notice that B and C have the same limit: one of them can give way, and the conversation is about which.
:::

::: exercicio 3. The clock on the wall
The cut-off is at 5 pm, and recovery takes 3 hours. If the stoppage is equally likely to begin at any minute between 8 am and 8 pm, in what share of the cases is there no time, even with a perfect team? What changes if the batch starts being sent at 11 am?
:::

::: solucao
There is time if the stoppage begins by 2 pm. Between 2 pm and 5 pm there is not: that is 3 of the 12 hours, 25%. After 5 pm the day's batch has already gone. With sending at 11 am, the dangerous stretch runs from 8 am to 11 am, because what begins then comes back only after the sending time. But now there is time to resend before 5 pm: a stoppage at 10.59 am ends at 1.59 pm. The share with no way out falls to zero, with the same team. The assumption that every minute is equally likely belongs to the exercise. Check yours in the incident log.
:::

::: exercicio 4. The inheritance and the cycle
Payments have a limit of 4 hours and half an hour of work after the password. Salaries have 8, and 2 hours. The statement has 24, and 1 hour. What is the limit of the password service? To restart it, the team enters a panel that asks for a password. What should the plan say?
:::

::: solucao
The bounds are 3.5, 6 and 23 hours. The limit is three and a half hours. The panel closes a cycle, and with a cycle there is no starting order. The plan needs an entrance that does not go through the service: an emergency account, kept outside it, with two authorised people, tested in the exercise and with a record of use. Whoever wrote only "restart passwords first" described the wish, and not the way.
:::

::: exercicio 5. Limit and damage
One team. X takes 2 hours, has a limit of 9 and loses 30 thousand an hour. Y takes 3, has a limit of 5 and loses 12 thousand. Z takes 1, has a limit of 9 and loses 5 thousand. Which queue has the least damage among those that make nobody late? What does it cost to respect Y's limit?
:::

::: solucao
By the ratio of loss to duration, X has 15, Z has 5 and Y has 4. The queue X, Z, Y adds up to $60 + 15 + 72 = 147$ thousand, and Y comes back at hour 6, past its limit. Among those that meet everything, the best is X, Y, Z: $60 + 60 + 30 = 150$ thousand. Pure order of limit, with Y in front and X next, adds up to $36 + 150 + 30 = 216$ thousand. Respecting Y's limit costs 3 thousand. Following the rule of the limit without thinking would cost 69 thousand.
:::

::: exercicio 6. A sentence that sounds right
Prove or refute: "if two processes have the same limit, the order between them does not matter".
:::

::: solucao
For **whether** everyone meets the limit, it is true: the sum up to the second is the same in both orders, and the first comes back before it. For the **damage**, it is false. In exercise 2, add some losses: with 10 thousand an hour for B and 40 thousand for C, and durations of 3 and 2 starting from hour 2, the order B, C gives $50 + 280 = 330$ thousand, and the order C, B gives $160 + 70 = 230$ thousand. The sentence mixes two questions.
:::

## Qualifying case: the milk will not wait for the spreadsheet
This is a fictional case, with every number invented. Allow ninety minutes. There is more than one good answer.

The Serra Clara cooperative collects milk from 400 farming families. An attack stopped its systems at 6 pm on the 14th. There is **one** team, of three people. Five processes are waiting:

| Process | Recovery time | What is known |
|---|---|---|
| Transport document | 3 h | without it, no lorry leaves |
| Collection route | 5 h | needs the document; after it, the lorry still takes 3 h to arrive |
| Analysis at the dock | 4 h | lorries can wait at the gate until 12 h after the failure |
| Payment to the families | 2 h | goes out on the 15th, at 10 am |
| Farmers' portal | 1 h | shows the collection time; declared limit of 72 h |

The tank on each farm holds the milk. On the 280 small farms, which deliver 20% of the volume, it lasts another 12 hours from the failure. On the 120 large ones, another 48 hours. The logistics manager wrote on the sheet: "Collection limit: 40 hours, on average". The commercial director asks for the portal first, because "the phone never stops". The last exercise for the route, held two years ago, took 6 hours.

**Tasks.** (a) Where did the 40 come from, and which number would you use? (b) Build the queue and say whether it fits. (c) Redo it with 6 hours for the route. (d) Propose three ways out that do not depend on hiring anyone today. (e) Write, in no more than ten lines, what the chair should hear at 7 pm, including what you do not know.

::: solucao A solution with comments
**(a)** It is the average weighted by volume: $0.2 \times 12 + 0.8 \times 48 = 40.8$. Counting families, it would be $0.7 \times 12 + 0.3 \times 48 = 22.8$. Neither works as a limit. At 40 hours, 280 families pour their milk away. The limit belongs to whoever overshoots first: 12 hours, less 3 on the road, gives **9 hours** for the route. The document inherits the route's limit: if the route takes 5, the document must be ready by hour 4.

**(b)** Payment runs on the wall clock: from 6 pm to 10 am is 16 hours. Queue: document (3), route (8), analysis (12), payment (14), portal (15). The limits are 4, 9, 12, 16 and 72. It fits, with **zero** slack on the analysis.

**(c)** With 6 hours, the route comes back at hour 9, right on the limit, and the document has to be out at hour 3, also on the limit. The analysis comes back at hour 13 and overshoots. By the test of sums, $3 + 6 + 4 = 13 > 12$: no queue solves it. The exercise is the number that counts, and it is already old.

**(d)** Collect from the small farms first, using last month's route on paper, which takes the route out of the critical path. Agree with the large ones on collection the next day, since they can bear 48 hours. Borrow analysis from another cooperative, or keep a sample and hold the load apart if health rules allow it, which needs the qualified professional in charge. Make the payment on the 15th by repeating last month's amount and settling later, if the contract allows.

**(e)** One possible answer: "We stopped at 6 pm. What spoils first is the milk of 280 small families, at 6 am. On paper, the queue fits with no slack at all. The last exercise says it does not fit, by one hour. I ask for two decisions by 7.30 pm: go out with the printed route, and tell the 120 large farms that collection moves to tomorrow. The phone is ringing because nobody knows the collection time. We will tell people by message at 8 pm, and the portal comes last. We do not yet know whether the data are intact, or whether the 10 am payment will go out. I will be back at 9 pm."
:::

::: solucao Marking criteria, from 0 to 10
**2 points**: refuses the average and arrives at 9 hours for the route. **2**: inherits the document's limit. **2**: applies the test of sums and concludes that with 6 hours no queue works. **2**: the ways out change the limit or the work, as well as the order; each says who must authorise it. **1**: treats the commercial director's request with respect and separates the pain of the phone from the priority of the portal. **1**: says what is not known.

**Take points off** anyone who has the small families' milk poured away "because it is 20% of the volume" without saying aloud that they are making that choice. It may even be defended. Hidden in an average, it may not.
:::

## For Monday: one morning, one process
Choose **one** process, preferably one that nobody regards as critical. One person asks, another writes.

1. Write the tolerance in words, with three effects: money, people, law. If nobody has the authority to state the number, note who would.
2. Ask about the last day it stopped.
3. Find the worst day and the worst hour. Decide whether the limit is a stopwatch or a wall clock.
4. Ask three questions about the middle.
5. Draw the arrows until you reach something that depends on nothing. Found a cycle? Stop and write the emergency entrance.
6. Add up the durations in order of limit and see where they stop fitting.
7. Mark each number: **measured**, **told by someone** or **guess**.
8. Read the sheet to the person who answered, before you show it to anyone else.

## A study that fits into one term
**Question.** Are process owners closer to the true tolerable time when they answer by comparison, about the middle, than when they fill in the loss for each hour?

**Method.** In an organisation with an incident log, choose twenty processes that have stopped before. Draw lots to give half of them each type of interview. Compare the declared limit with the hour at which the first recorded effects appeared: refund, fine, formal complaint, manual work.

**Measure.** The distance between the declared limit and the first effect, and the width of the interval the person gave.

**Threats to validity.** Twenty processes are few, and the result will be an indication. The person may remember the incident: ask whether they do, and analyse those apart. The log holds only the effects someone recorded, and the problem of the neighbourhoods that do not call comes back. The interviewer knows which method they are using: read from a script.

**What would change practice.** If the two forms err equally, keep the shorter one. If both err badly, the school that wants to drop the numbers gains a measured argument.

# lembrar
## What is firm and what is a bet
**Proved here, with the premises in view.** The guaranteed limit is the last measurement below the line. The rule of the last place gives the smallest maximum damage for a single team. Sums in order of limit say whether it fits. A wall-clock limit does not become a number of hours. Without a cycle there is a starting order. These are theorems about a model: known durations, one team, damage that never falls. The world breaks all three.

**Measured, with limits.** Those who report more are not those who suffer more, in two cities of the United States. The cost of a power interruption begins with a jump and changes with the hour and the season. The intervals people give are too narrow. Organisations that survived Katrina did not do better for having a plan.

**Observed in cases.** The critical load list in Texas, the AWS status page and the South African group's unjustified list show **how** things fail. They do not say how often.

**This lesson's reading.** That impact analysis measures a source of power, that a single label produces exaggeration and silence at the same time, and that the "covered?" column improves the conversation. These are proposals to test where you work.

**How far we read.** Of this lesson's 25 works, 9 were read only in the abstract: Lawler; Corey and Deitch; Hickson and colleagues; Hinings and colleagues; Pfeffer and Salancik; Jensen; Soll and Klayman; Esmalian and colleagues; and Lindstedt's 2020 paper. Lawler's rule was checked in an open survey from 1979. The ISO technical standards on continuity and impact analysis are paid for, were not read, and so this lesson does not say what they ask.

## What is in dispute
**Number or conversation?** One school wants written limits that can be audited. Another wants to drop them and train people [@lindstedt2015]. Regulators need the number in order to compare. The British regulator stayed in the middle: it requires the time metric, and complains that firms bring the tolerance with little explanation of **when** the damage stops being acceptable [@fca2024]. It is asking for the interview behind the number.

**An internal process or a service to the outside?** The Brazilian rule speaks of critical processes. The British one speaks of services that matter to somebody outside. The first sees Célia's closing. The second sees the person waiting for their pay. If you have both lists and no bridge between them, begin with the bridge.

**Add the effects or keep them apart?** Adding allows one damage to be traded for another, which management needs to do. Keeping them apart stops money from buying people. This lesson keeps them apart to set the limit, and only then compares them in order to spend. Some find that too rigid.

## Open questions, and how to begin on each
In this search we found no studies that answer these three. That does not prove there are none.

| Question | Possible method | Data | What can mislead |
|---|---|---|---|
| Do declared limits predict the damage observed? | compare sheets with incidents, across several organisations | incident logs and refunds | only what somebody complained about gets recorded |
| Does separating label, budget and exercises reduce exaggeration and silence? | a staged change, area by area | declared levels before and after | the areas talk to one another |
| Does a column on who overshoots first change any decision? | draw lots for sheets with and without the column, for the same board | decisions and their reasons | the board learns what is expected of it |

## What would make this lesson change its advice
If serious comparisons showed that organisations without impact analysis recover as well as those that do it, with the same spending on training, the sheet ought to shrink to the arrows and the worst day. If they showed that the "covered?" column leads areas to hide more, it ought to go. And if the rule comes to fix limits for banks, part of the choice described here stops belonging to the organisation.

## Eight questions to take with you
1. Is this limit a stopwatch or a wall clock?
2. For which day and hour was the curve drawn?
3. What is the last measurement below the line, and the first above?
4. What does this need in order to come back, and what does that need?
5. Adding up in order of limit, where does it stop fitting?
6. Who overshoots before the average?
7. On this paper, what was measured and what is a guess?
8. What happens to someone who says their process is critical, and to someone who says it is not?
