# ideia
## The cutover is a decision with an appointment, and the way back has more than one expiry date
The first pass separated the route from the data. There is a second separation to make, between three words that plans tend to use as if they were one.

::: definicao Cutover, way back and point of no return, in this lesson
The **cutover** is the interval in which responsibility for a service passes from the old system to the new one. It begins with the first action the customer could notice and ends when somebody with a name declares that the new system is in command.

The **way back** is a rehearsed procedure that, started by a certain instant, returns the service to the old system with the losses that were agreed beforehand.

The **point of no return** is the last instant at which the way back still delivers what was agreed. After it, going back may remain possible, and stops being what was promised.
:::

The definition of the way back uses the word *agreed*. Almost no way back is free. What gets decided beforehand is how much you accept losing, how long it may take and who accepts that on behalf of the people who use the service.

The point of no return, put like that, in the singular, misleads. A cutover usually has **three**.

| Which | What runs out | When it arrives | Who watches it |
|---|---|---|---|
| Of the clock | The time in the night: going back does not finish before opening | Hours after starting | Whoever conducts the cutover |
| Of the data | The old system no longer has everything the new one wrote | Days or weeks later | Whoever looks after the mirror |
| Of the world | Contracts ended, people in other jobs, equipment switched off | Months later | Whoever signs |

The first falls in the night of the cutover and is almost never written in the plan. The second is the subject of the first pass, and [aula:reversivel] proves when it arrives: at the first record the old system cannot represent. The third tends to be treated as tidying up. Dismissing the last person who knew how to operate the old system closes the way back more firmly than deleting a database.

```svg alt="Timeline with three markers. The clock's arrives in the night of the cutover, the data's after days, the world's after months. A green bar, the way back, narrows at each marker" legenda="The green bar is what can still be undone. It shrinks in steps. In a good plan, each step has a date, a criterion and the name of whoever authorises it."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">what can still be undone</text><path d="M14 44H110V62H222V82H330V102H386V122H14Z" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M110 40V150" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="110" y="170" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">clock</text><text x="110" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">hours</text><path d="M222 40V150" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="222" y="170" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">data</text><text x="222" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">days</text><path d="M330 40V150" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="330" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">world</text><text x="330" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">months</text><text x="22" y="112" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">way back</text><path d="M14 142H386" stroke="#64748b" stroke-width="2"/><text x="14" y="170" font-size="15" text-anchor="start" fill="#e6edf3">cutover</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M14 142H386"/></circle><text x="200" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">three ends, three dates, three names</text></svg>
```

## The expression came from people flying over the sea
Anyone flying to an island needs to know how far they can go and still return on the fuel they have. The point is worked out from three numbers: $E$, the total flying time the fuel allows, $v_i$, the outbound speed, and $v_v$, the speed on the return. Out and back cover the same distance. If a person flies for a time $t$ and returns, they spend $t + t\,v_i/v_v$. Setting that equal to $E$:

$$ t^{*} = \frac{E \cdot v_v}{v_i + v_v} $$

James Albright, a pilot and author of a technical aviation site, prefers another name for the same calculation: **point of safe return** [@albright2014]. Changing the name changes the question. "Point of no return" sounds like a wall approaching. "Safe return" reminds you that somebody promised a return with a reserve for holding and landing, and that the promise has a limit.

A system cutover has the same calculation, with time in place of fuel.

::: teorema The last instant to decide
Let $W$ be the length of the window, $d$ the time to notice and decide, $r_0$ the fixed part of going back and $\rho \ge 0$ the minutes of return that each minute of progress adds. If going back after $t$ minutes of progress takes $r_0 + \rho t$, it finishes within the window if and only if

$$ t \le t^{*} = \frac{W - d - r_0}{1 + \rho}. $$
:::

::: demonstracao
The total time is $t + d + r_0 + \rho t$. It fits in $W$ when $(1+\rho)\,t \le W - d - r_0$. Since $1 + \rho$ is positive, dividing preserves the direction of the inequality.
:::

With $d = r_0 = 0$ and $\rho = v_i/v_v$, the expression becomes the aircraft's: $W/(1 + v_i/v_v) = W v_v/(v_i + v_v)$. The person conducting the cutover and the one flying over the sea are watching the same number.

The theorem assumes that the return grows in a straight line. Some steps make a jump: deleting a table, changing the address a partner uses. For those the calculation is done step by step, as in the "Watch it run" part.

## Where "go or no-go" comes from
The question asked aloud, to each person responsible, before an action with no return, became known through space launches. NASA's systems engineering handbook treats verification, rehearsed operation and training as work that serves to give decision makers information for the go or no-go decision [@nasa2016, p. 33]. The same handbook suggests that the record of a decision have a field of its own for **dissent**: who disagreed, why, and what was done about it [@nasa2016, p. 201].

The two details together say what that meeting is. It does not test the system; that has already been done. It gathers what is known, asks what is not known and obliges somebody to answer in their own name. What happens when the question is turned round, and the person with a doubt has to **prove** that you should not go, is the story of the eve of the Challenger launch, told in [aula:quemdecide].

## Neighbours that get confused with the cutover
| Name | What it is | The difference that matters |
|---|---|---|
| Deployment | Putting a version live | The owner of the data is the same before and after |
| Gradual release | More people use the new version each day | It reduces who suffers; it does not create a way back for the data |
| Flipping the switch | Changing the route | It is one step of the cutover, and the fastest |
| Handover | Changing who writes | It is the technical heart of the cutover; the proof is in [aula:fonteverdade] |
| Decommissioning | Taking the old system away | It comes later, and closes the third point of no return |
| Disaster recovery | Working again after a loss | It does not choose the hour; the cutover does |

Choosing whether to cut by domain, by group or by percentage is the subject of [aula:coorte]. This lesson applies to each of the cutovers that choice produces. A programme with twelve waves has twelve cutovers, and the way back of the twelfth is not that of the first.

::: limite What this lesson read
The cases here come from official reports by governments and regulators, from a flight safety foundation and from the trade press, when the number was only there. They describe large organisations and public services. The calculations are ours, with invented numbers where we say so.
:::

# imagine
## What the boat shows and what it hides
**Where it is right.** The rope is the mirror, and the way back depends on it, not on the engine. Anyone who looks only at the boat thinks it can return because it is still close to the quay.

**Where it misleads.** In the story, the rope is either tied or released. A system's rope **stretches**. On the first day, going back takes ten minutes. On the fifteenth, there are two hundred thousand appointments in the queue, a new field with no place in the old system and a receptionist who has already forgotten the old screen. The rope is still tied and no longer pulls.

**What it hides.** The boat carries people, and the people do not hold the rope. Whoever decides to release it stays on the bank. At Rede Aroeira, the one who discovers that the appointment has vanished is a person who took two buses to get there. That is why the agreement on what may be lost has to be read by somebody who works at the counter, and not only by whoever writes the plan.

# preveja
## Almost everybody lands, even when the criterion says to climb
The most common prediction before a cutover is: "if the criteria are not met, we stop". Aviation has the largest natural experiment on that sentence. Company policy tells crews to abandon the landing and climb again when the approach is outside the limits. The Flight Safety Foundation, in a 2017 report, estimates that this happens in about **3%** of the approaches that should be abandoned [@fsf2017, p. 3]. The other 97% go on to the ground.

These are trained people, with a written criterion, instruments in view and their own lives on board. The report heard 2,340 pilots from several continents and compared those who climbed with those who carried on [@fsf2017, p. 8 and 9]. Three findings travel well to a cutover room.

- **The criterion looks unrealistic.** Those who continued tended to find the company's limits unrealistic [@fsf2017, p. 4 and 16]. A criterion that nobody respects in training will not be respected at 4 am.
- **Somebody has to say it out loud.** Among those who climbed, 56% remembered somebody suggesting the manoeuvre. Among those who carried on, 13% [@fsf2017, p. 16].
- **Management was not looking.** The companies' management was, in general, distant from the non-compliance and little aware of its effect [@fsf2017, p. 4].

The same report prevents a naive reading. Climbing again carries risk too: crews report that one in ten of these manoeuvres had a potentially hazardous outcome [@fsf2017, p. 4]. **Giving up is an operation, and not the absence of one.** Those who have never practised it will do it for the first time on the worst day.

::: limite What the comparison does not prove
The answers are recollections, given by those who agreed to take part. A pilot has seconds, and a cutover team has minutes or hours. The 3% is an industry estimate, gathered by the foundation itself. We did not find, in this search, an equivalent rate for system cutovers.
:::

## The rehearsal that almost went wrong teaches the wrong thing
Second prediction: "it worked in the rehearsal, so we are ready". It remains to ask *how* it worked. Robin Dillon and Catherine Tinsley asked students and people from NASA and its contractors to assess whoever was managing a fictional project. The mission ended in success, in failure, or in success by luck. The marks for success by luck were similar to those for success. In other studies in the same paper, knowing about a near miss led people to choose the **riskier** option afterwards, because they felt less risk [@dillon2008].

In a cutover rehearsal, luck looks like this: "the load finished at 5.40, and the window closed at 6". The report will say "completed within the window". The honest sentence is "there were 20 minutes to spare, and the only cause was an empty network". After each rehearsal, ask one more question: **what would have had to be only slightly different for this to fail?**

## And the opposite intuition is wrong too
Some people predict that every single-day cutover does harm. Where this was measured with care, in 17 hospitals in the United States that switched on the electronic record on a single date, the team expected things to get worse and did not find it on average [@barnett2016]. [aula:bigbang] reads that study in full, with its interval and its limits. For this lesson, what matters is a warning from the authors themselves: comparing any two of the seventeen hospitals could lead to opposite conclusions. The average did not move, and the cases varied.

A single-day cutover can go well. What changes from one to another is in the preparation, and that is what the rest of this lesson examines.

::: exemplo Three predictions to write down before the next cutover
1. At what time will we notice the first serious defect, and who will notice?
2. How many minutes will pass between somebody saying "something is wrong" and somebody saying "go back"?
3. Which step will take longer than planned?

Keep them in a sealed envelope and open it the following week. If you are far out on the second, the problem is not in the system.
:::

# rodar
## The clock of the way back runs faster than the cutover's
The challenge in the first pass added up four times: noticing, deciding, copying, switching. What is missing is to put that sum inside a window. Rede Aroeira, with invented numbers, has ten hours, from 8 pm on Saturday to 6 am on Sunday. Deciding takes 20 minutes. Going back takes a fixed 60 minutes, plus half a minute per minute already advanced, because what was done has to be undone.

```python rodar
window = 600
deciding = 20
fixed = 60
per_minute = 0.5

print("done  return  total  fits?")
for done in range(0, 541, 90):
    going_back = fixed + per_minute * done
    total = done + deciding + going_back
    fits = "yes" if total <= window else "no"
    print(f"{done:4} {going_back:7.0f} {total:6.0f}  {fits}")

last = (window - deciding - fixed) / (1 + per_minute)
print("Last minute to start deciding:", round(last))
```

The window has 600 minutes, and the last instant to start deciding is minute **347**, at 1.47 am. The cutover may be going well and only a little past halfway. From there on, the night continues, and the promised way back no longer fits in it.

That number changes the conversation. Without it, at 3 am somebody asks "can we still go back?", and the room argues. With it, the question was answered the week before. At 1.30, the woman conducting the cutover asks each person responsible: "until 1.47 we can go back. Do you want to carry on?".

```svg alt="Chart with progress time on the horizontal axis. The line of total time including the return rises and crosses the horizontal line of the window, 600 minutes, at minute 347" legenda="Up to the yellow dot, going back finishes before 6 am. After it, the line passes the ceiling. The cutover is still in the middle when the way back ends. Invented numbers, the same as in the program."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M50 220H386M50 220V34" stroke="#64748b" stroke-width="2"/><path d="M50 100.0H386" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 6"/><text x="56" y="92.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">window: 600 min</text><path d="M50.0 204.0L262.1 100.0" stroke="#34d399" stroke-width="4"/><path d="M262.1 100.0L380.0 42.0" stroke="#94a3b8" stroke-width="4"/><path d="M262.1 100.0V220" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><circle cx="262.1" cy="100.0" r="8" fill="#facc15"/><text x="262.05555555555554" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">347</text><text x="50" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="386" y="240" font-size="15" text-anchor="end" fill="#a9b7c6">540</text><text x="218" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes of progress</text><text x="56" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">total, if going back (min)</text><text x="145.66666666666669" y="194.0" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">return fits</text><text x="386" y="84.0" font-size="15" text-anchor="end" fill="#94a3b8" font-weight="700">too late</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 204.0L262.1 100.0"/></circle></svg>
```

Three ways to push minute 347 forward, from the cheapest to the most expensive:

1. **Shorten the decision.** From 20 to 5 minutes, the limit moves to 1.56 am. It costs agreeing beforehand who decides.
2. **Reduce what grows.** If the steps that are hard to undo are left to the end, $\rho$ is small at the start. The proof of the best order is in [aula:reversivel].
3. **Take work out of the night.** Copy the history in the days before, with the old system running. The window is left for what can only be done while stopped.

### When there is no night
Not every service sleeps. Stefan Strobl describes the central flight system of a European airport. There was a gap of two to three hours a night. Being stopped for more than **one hour** would already close one of the two runways, and four hours would close the airport [@strobl2019, p. 55]. The window that counts there is not that of the gap. It is that of the first harm, one hour.

Redo the calculation with $W = 60$. If noticing and deciding take 10 minutes, and going back takes a fixed 15 plus half a minute per minute of progress, $t^{*} = (60 - 10 - 15)/1.5$, a little over **23 minutes**. The return times are invented; the hour comes from the case. A cutover that fits in 23 minutes cannot copy anything large or check row by row. All of that has to happen earlier, with both systems running. That is what the airport's team did, moving functions little by little, and the story is in [aula:dualrun].

The calculation therefore serves a decision that comes months before the night: **what size of cutover can this operation bear?** If the last minute comes out negative, the cutover does not fit, and no skill in the team changes that. A smaller cutover, or a faster way back.

## Three rehearsals do not say what they seem to say
"We rehearsed three times, and the worst time was 4 h 10. The window is 5 hours. We are safe." How much is that sentence worth?

::: teorema The next one may be the worst
If the times of $n$ rehearsals and that of the real cutover come from the same process, with no privileged order and no ties, the chance that the real cutover takes **longer than the worst rehearsal** is $\dfrac{1}{n+1}$.
:::

::: demonstracao
There are $n+1$ times. Since no order is privileged, each of them has the same chance of being the largest. The real cutover is one of the $n+1$. So the chance that it is the largest is $1/(n+1)$.
:::

The proof assumes no particular curve for the times. It asks only that cutover day be "one more day like the rehearsals". That hypothesis is generous. On the real day there are more people watching, more tiredness and the true volume. The number in the theorem is therefore an optimistic floor.

```python rodar
import random
from itertools import permutations


def beats_the_worst(rehearsals):
    orders = list(permutations(range(rehearsals + 1)))
    worse = sum(o[-1] == max(o) for o in orders)
    return worse, len(orders)


def with_margin(rehearsals, margin, times=6000):
    random.seed(7)
    outside = 0
    for _ in range(times):
        t = [random.lognormvariate(0, 0.2) for _ in range(rehearsals + 1)]
        outside += t[-1] > max(t[:-1]) * margin
    return outside / times


for n in (1, 2, 3, 5):
    worse, total = beats_the_worst(n)
    print(
        f"{n} rehearsals: exceeds the worst in {worse}/{total}"
        f" = {worse / total:.0%};"
        f" with a 25% margin, {with_margin(n, 1.25):.0%}"
    )
print("no failure in n rehearsals, the real chance may be up to:")
for n in (1, 3, 5, 10, 30):
    print(f"  {n:2} rehearsals: {1 - 0.05 ** (1 / n):.0%}")
```

With three rehearsals, there is **one chance in four** of exceeding the worst time seen. Adding a 25% margin to the worst helps a great deal: in the program's model, which assumes a variation of some 20% from one day to another, the chance falls to 6%. The model is invented, and your variation may be different. The lesson stands: margin buys more than a fourth rehearsal.

The second block answers another common sentence: "we rehearsed the way back three times and it never failed". Zero failures in three attempts is compatible, with 95% confidence, with a real chance of failure of up to **63%**. In ten, up to 26%. In thirty, up to 10%. James Hanley dealt with this question for medicine, in a 1983 article whose title asks whether everything is all right if nothing goes wrong [@hanley1983]. The text did not open for this lesson; the calculation above is direct. If the chance of failure is $p$, that of seeing zero in $n$ is $(1-p)^n$, and the limit is the $p$ that leaves that chance at 5%.

Nobody is going to rehearse a cutover thirty times. The right conclusion is not "rehearse thirty". It is not to use the count of rehearsals as proof of safety. They serve to **find defects** and measure times. Safety comes from being able to go back, and the way back has to be rehearsed too.

## The mirror's queue does not always empty
The first pass divided 3,600 writes by 8 per second and found 7.5 minutes. The calculation assumes that nobody writes while the queue empties. If the service is still running, new writes arrive.

With a queue $B$, copying at $\mu$ per second and arrivals at $\lambda$ per second, the queue reaches zero in $B/(\mu - \lambda)$, if $\mu > \lambda$. If 6 per second arrive and 8 leave, the 7.5 minutes become $3{,}600/2 = 1{,}800$ seconds, **half an hour**. If 8 arrive, the queue never reaches zero, and a way back without stopping the writes does not exist.

From this comes a measure for the mirror's dashboard. The size of the queue misleads. The useful number is the **time to empty** at peak hour, because that is what enters the calculation of the way back. Set an alarm for when it passes half of what the way back allows. The fuller queue model is in [aula:littleproc].

## A runbook that can be read at four in the morning
The cutover runbook is a document for tired people. The example is fictional and shows an extract.

| Time | Step | Who | Done when | Going back from here costs |
|---|---|---|---|---|
| Sat 7.30 pm | Roll call: everyone on the line, contacts tested | Iara | List complete | Nothing |
| 8.00 pm | Close booking in the old system | Caio | Screen shows "back at 6 am"; zero writes for 5 min | 10 min |
| 8.15 pm | Drain the queue and check totals per clinic | Bia | 40 equal totals | 15 min |
| 9.00 pm | **Gate 1**: open the new system to the team | Iara | Three answers of "go" | 20 min |
| 9.15 pm | 30 test appointments, end to end | Lúcia, reception | 30 on the screen and on the printer | 30 min |
| 11.00 pm | Switch on the mirror back and check it | Bia | An appointment from the new appears in the old | 45 min |
| 1.30 am | **Gate 2**: last chance within the window | Iara, with Rosa | Criteria on the sheet; written decision | 1.47 is the limit |
| 5.00 am | Open to one clinic | Caio | 20 real appointments with no complaint | Return with the mirror |
| 6.00 am | Open to all | Caio | Rosa declares | Return with the mirror |

Five precautions make this table useful.

- **"Done when" describes something you can see.** "Migration completed" will not do. "40 equal totals" will.
- **Each row has a person, and not a team.** And a deputy, with a telephone number, in another column.
- **The last column is the one missing from almost every plan.** Filling it in forces you to think about the way back step by step.
- **Reception is in the runbook.** Lúcia tests what no automatic test sees: whether the label comes out legible.
- **The mirror is switched on before gate 2.** That way, the return after 6 am is already standing when somebody decides that it exists.

# linhas
## Criteria are written with a cool head, and the cutover happens with a hot one
The figure of the states shows when an arrow back exists. It remains to say what makes somebody take one arrow or another. A good criteria sheet has four kinds of row, and confusion between them is the cause of many a long meeting.

| Kind | Example from Rede Aroeira | Who answers | If it fails |
|---|---|---|---|
| Barrier | Totals of the 40 clinics equal | A number | No-go, without discussion |
| Measure with a range | Way back rehearsed in up to 45 min; acceptable up to 60 | A number and a limit | Go with a written reservation |
| Judgement | Reception feels ready | A named person | The person explains; the conductor decides |
| Context | No public holiday, no vaccination campaign, rested team | Whoever conducts | Postpone |

The first row allows no conversation, and for that reason has to be short. The third bothers people who like numbers. It is there because reception knows things that no indicator measures, and because turning that knowledge into a mark from 1 to 5 destroys it.

## A hundred criteria protect less than ten
The temptation, after a fright, is to lengthen the list. There is a price that can be worked out. Suppose each item has a small chance of reporting a problem where there is none: an unstable test, a number measured at the wrong time.

```python rodar
def stops_for_nothing(items, error):
    return 1 - (1 - error) ** items


for items in (5, 10, 20, 40):
    print(
        f"{items} items, 2% false alarm in each:"
        f" the list stops for nothing on"
        f" {stops_for_nothing(items, 0.02):.0%} of days"
    )
```

With a 2% false alarm in each item, a list of forty independent barriers stops the cutover for nothing on **55%** of nights. Nobody puts up with that for long. What teams do is predictable: they create the category "red, but you may go". From that day on, the whole list loses its force, and the item that was serious goes through along with the others. Real alarms are not independent, and the exact calculation changes. The direction does not.

This lesson's rule: **few barriers, each tied to a harm that somebody can describe**. If nobody can complete the sentence "if this fails, then this person...", the item is information, and not a barrier.

The opposite is also a known error. The inspectorate of the US Department of Transportation criticised a programme that used as its milestone a stage at which the system was ready only for very limited use. The milestone was met, and management gained a false sense of maturity [@oig2012, p. 12]. The full story comes in "Break it on purpose".

Medicine has lived this debate with another list. In Ontario, Canada, a policy led hospitals to adopt the surgical safety checklist. David Urbach and colleagues compared three months before with three after, in 101 hospitals and more than 200,000 procedures. The adjusted risk of death went from 0.71% to 0.65%, a difference that chance would explain, and complications hardly changed [@urbach2014]. The finding does not say that lists are useless; other studies found a gain. It says that **adopting** the list and **using** the list are different things. A cutover sheet filled in the day before, by one person, on everybody's behalf, is adoption.

## When it is worth postponing: a calculation in one line
Let $p$ be the chance of a serious defect, $q$ the chance that the way back works, $V$ the cost of going back, $L$ the cost of failing with no way back and $A$ the cost of postponing. If postponing removes the defect, going now pays when

$$ p\,\bigl(q\,V + (1-q)\,L\bigr) < A. $$

With invented numbers, in thousands of reais: postponing costs 30, going back costs 40, and failing with no way back costs 900.

| The way back works | Expected cost of a defect | Going pays if the chance of a defect is below |
|---|---|---|
| 90% of the time | $0.9 \times 40 + 0.1 \times 900 = 126$ | 24% |
| 50% of the time | $0.5 \times 40 + 0.5 \times 900 = 470$ | 6% |

The same team, with the same system, can accept a risk almost **four times greater** when the way back has been rehearsed. Rehearsing the return is not a precaution for the end of the list. It buys freedom to move forward.

The calculation has three limits. Postponing seldom removes the defect: compare today's risk with that of a month from now, and not with zero. $L$ does not fit into money when it includes somebody's health; in that case, treat it as a barrier, and not as a term. And nobody knows $p$. Use the formula the other way round: "to go with a 50% way back, we have to believe that the chance of a defect is below 6%. Will anybody here sign that?".

## The right question is "do you want to go?", and not "is anyone against?"
Silence decides many meetings. The form of the question changes who carries the weight.

- **"Does anyone see a problem?"** Whoever has a doubt has to interrupt, prove it and delay the others. The default is to go.
- **"Are you ready? Say what you saw."** Each person has to affirm. The default is not to go.

The second form has a cost: it takes longer and creates a chance of blocking. In exchange, it tells "I agree" from "nobody asked me". A script for the gates, with four rules:

1. The conductor calls each person by name, in a fixed order, and **the person with least power speaks first**.
2. The answer is "go", "no-go" or "go with a reservation", followed by a sentence with what the person **saw**.
3. A "no-go" from whoever answers for a barrier stops the cutover. You do not ask them to prove it. You ask them to say what would change their mind.
4. The decision, the time and the reservations are read aloud and written down.

Who decides in the end? The Bank of England offers a recent example. In replacing the system that settles the country's large payments, an executive board approved the launches against defined readiness criteria, independently assured. The final decision was delegated to the person responsible for the programme and the technical director, so that it stayed with those who knew the real state of things [@nao2025, p. 26]. There are two layers: the board approves the **rules** weeks ahead, and those close to the facts **apply** them. A board woken at 3 am to interpret a chart does both badly.

## The name on the decision, as the law sees it
"Who decides?" is also a legal question, and fear of the answer makes good people fall silent at gate 2. Knowing the rule helps. In Brazil, for public officials, the Law of Introduction to the Norms of Brazilian Law says that a person answers personally for decisions and technical opinions in the case of **intent or gross error** [@lindb, art. 28]. And it requires the real obstacles and difficulties of the manager to be considered when their management is judged [@lindb, art. 22]. In companies, the Corporations Act allows a judge to exclude the liability of a manager who acted in good faith and in the company's interest [@lei6404, art. 159, § 6].

Neither forgives carelessness. Both give value to what was known **at the time**. Hence the practical importance of the gate's record: which numbers were on the table, who said what, which reservation was accepted and until what time the way back existed. Written at 1.40 am, it shows a decision. Written on Monday, it shows a defence.

The record also serves whoever disagreed. A person who said "no-go", with a reason, and was overruled, needs to have that in writing, and not for revenge: next time, the team will want to know who saw it first. The form of the record is in [aula:adr]. This lesson is not legal advice; if there is risk to people or contracts, call a lawyer before the cutover, and not after.

## The rehearsal comes in four sizes
New Zealand's tax authority replaced its systems in stages, and published how it prepared each cutover. There were three formal rehearsals: a reading of the runbook on paper, a full walkthrough in working hours, which could take up to two weeks, and an entire technical run in real time [@ird2026]. In the stage with the most complex data, they ran six more, smaller rehearsals, until the data check came out right.

| Rehearsal | What it finds | What it does not find |
|---|---|---|
| Reading aloud | Step with no owner, impossible order, wrong telephone number | Time |
| Slow walkthrough | Command that fails, permission that is missing | Tiredness, volume |
| Real time, with true volume | Duration, bottleneck | Reaction of the users |
| **The way back**, from the furthest point | Whether the promise is true | The defect that only use reveals |

The fourth row is this lesson's addition, and the first to be cut when time is short. Rehearse the return from the **worst** point, that of minute 347, and not from the start. And rehearse with the version that will be installed. A British bank had tested its return with a version slightly different from the one it put live, and it was the return that brought the service down for days; the case is in [aula:riscooper].

Two numbers in the New Zealand account help to calibrate expectations. The length of the outage was known for certain only **after the third rehearsal**. And the windows ranged from 2 to 7 days, fitted into public holidays, with at most 3 working days of closed doors [@ird2026]. The team had to choose between announcing the date early, with the risk of changing it, and hiding the doubt. It announced, and had to correct itself once. The text is by the institution itself, which had an interest in showing success. It is good as a description of the method.

## Rehearsing with people finds what paper does not show
The field that has most measured opening rehearsals is not systems. It is new hospitals. Before receiving the first patient, teams simulate care in the empty building and write down everything that could hurt somebody.

In a 349-bed hospital in Riyadh, Saudi Arabia, Tarek Hazwani and colleagues did this in three phases, over 14 months, with the third devoted to testing again what had been fixed. They counted **136 threats**, 97 of them high risk, and report that more than 76% were mitigated by the work [@hazwani2024]. These were things such as a faulty lift, a silent communication device, missing equipment and a team that did not know the procedure. In an intensive care unit for newborns in the United States, 111 professionals took part in simulations, and the conversations after them yielded **305 threats**. A year after the move, 29 were still unresolved [@dadiz2020].

Three things carry over to a system cutover.

- **The finding comes from the conversation afterwards.** Both studies draw the threats from the meeting in which people tell what they lived through. A rehearsal that ends in "it worked, off to bed" throws away half the value.
- **The second pass is part of the method.** Fixing without testing again is supposing. The third phase in Riyadh found fewer threats, and did not find zero.
- **Not everything gets resolved.** The 9% left a year later need an owner. A cutover that waits for the list to reach zero does not happen. One that hides the remainder repeats "red, but you may go".

Read the numbers with care. Neither has a comparison group: nobody knows what would have happened without rehearsing. The first was written by those who ran the programme, and the figures per phase given in its text do not add up to the total. Of the second, we read the abstract. They prove that rehearsing with people **finds** a great deal. They do not measure how much harm it prevented.

## Five chairs, and nobody sits in two
The New Zealand plan had a control centre, to which any task that left the plan and might affect the go-live was escalated [@ird2026]. Rede Aroeira is small and has no centre. It has five chairs.

| Chair | What it does | What it does not do |
|---|---|---|
| Conducting | Calls the gates, decides what is its own, takes the rest to those who decide | Does not type commands |
| Hands | Carries out the step and says "done" with the proof | Does not decide to change the order |
| Clock | Announces the deadlines, counts the 30 minutes for the cause | Does not repair |
| Record | Writes time, fact and decision | Does not summarise from memory at the end |
| Voice | Speaks to clinics, management and the public | Does not promise a time the clock did not give |

The separation that yields most is between **hands** and **clock**. Whoever is close to the repair believes that it is nearly there, and has honest reasons to believe it. Somebody has to have as their only job not believing.

The one most often forgotten is the **voice**. If it does not exist, management rings the person with their hands on the keyboard. Each call costs ten minutes, and the last minute does not wait.

With three people, join record and clock, and leave the voice with somebody outside the room. With two, the cutover has to be smaller. If there is only one person able to do everything, the risk is not in the night: it is in [aula:pessoachave].

## Giving up halfway can be designed too
There is a design in which cancelling a move is cheap by construction. Nguyen Tran, Marcos Aguilera and Mahesh Balakrishnan, of Microsoft, proposed moving data between data centres in **layers**, like stacked transparent sheets. To move an item, you put a new sheet on top; writes fall on it, and the copy of what lies underneath runs in parallel. To give up, you remove the sheet and bring down to the one below only what people wrote, and not what the migration itself copied [@tran2011, section 4].

The idea to take to any cutover is in the last sentence: **mark what was born after the cutover**. A column saying "written by the new system, from such a time" turns going back into copying a small and known set. Without the mark, going back begins with an investigation.

```svg alt="Two stacked sheets. The lower one is the old system, with grey records. The upper one is the new system, with two yellow records written by people. An arrow brings down only the yellow ones" legenda="Giving up means removing the top sheet and bringing down only what is yellow. Whoever did not mark the origin of each write has to compare everything with everything. Drawing by the lesson, from the idea of Tran and colleagues."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M60 36H340L380 102H20Z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="30" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">new sheet, on top</text><path d="M60 170H340L380 236H20Z" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="30" y="162" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">old sheet, underneath</text><rect x="72" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="118" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="164" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="210" y="54" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="262" y="54" width="34" height="24" rx="3" fill="#facc15"/><rect x="306" y="54" width="34" height="24" rx="3" fill="#facc15"/><rect x="72" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="118" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="164" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="210" y="190" width="34" height="24" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><path d="M301 84V178M293 168L301 180L309 168" fill="none" stroke="#facc15" stroke-width="3"/><text x="290" y="134" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">only the yellow comes down</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M301 84V178"/></circle><rect x="24" y="254" width="18" height="16" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/><text x="48" y="267" font-size="15" text-anchor="start" fill="#a9b7c6">copied</text><rect x="136" y="254" width="18" height="16" rx="3" fill="#facc15"/><text x="160" y="267" font-size="15" text-anchor="start" fill="#a9b7c6">written by people</text></svg>
```

## How much silence is enough to release the rope
Rede Aroeira chose thirty days of mirror. Where does a number like that come from? Two calculations help.

**The one about silence.** If serious defects appear at a constant rate $\theta$ per day, the chance of going $T$ days without seeing any is $e^{-\theta T}$. With $T$ days of silence, the highest compatible rate, with 95% confidence, is the one for which $e^{-\theta T} = 0.05$, that is, $\theta = 3.0/T$. Thirty quiet days are still compatible with a serious defect every **ten days**. The number is alarming and honest: a short silence proves little. It is one more reason to look for defects, by comparing totals, instead of waiting for them to introduce themselves.

**The one about the calendar.** The previous calculation assumes that every day is the same. Many defects live on marked days: month end, the first public holiday, the turn of the year, the day the clinic renews its agreement. No number of Tuesdays reveals a month-end defect. The window of the way back has to contain **at least one occurrence** of each event that matters, or the team has to simulate it.

Put the two together in a short list, with three columns: the event, the next date on which it happens and whether it will be lived through or simulated before the rope is released. If the turn of the year is eight months away, nobody is going to keep the mirror until then. Simulate it, and write that it was simulated. Brazilian research helps little with this calculation, and a dissertation from the Catholic University of Brasília explains part of the reason. João Batista de Freitas studied the stabilisation of a management system at Caixa Econômica Federal, a state-owned bank, **after** implementation, and the abstract notes that studies almost always look at the implementation phase, far more than at what follows [@freitas2019]. The period in which the rope is released is precisely the least studied.

The value in money of each extra day, and the length that costs least, are in [aula:reversivel] and [aula:dualrun].

## Going back or carrying on
After the clock's point of no return, the other path remains: fixing it in the new system. The choice also appears before it, because not every defect deserves a return. Four questions, in order:

1. **Is data being spoiled now?** If so, stop the writes first. Deciding comes afterwards.
2. **Does anybody understand the defect and the repair?** If the cause is unknown, fixing forward is guessing.
3. **Which of the two paths was rehearsed?** Prefer the rehearsed one, even if it looks longer.
4. **Who is hurt during each one?** Twenty minutes of closed doors may be better than four hours of a wrong screen.

Microsoft's documentation for migrations to the cloud asks that critical failures after the cutover trigger the **approved** recovery procedures, and that the source environment stay available during the agreed fallback period [@azurecaf]. The important word is *approved*. What gets decided at 4 am is which of the plans to use, and not which plan to invent.

A deadline helps against hope. Agree beforehand: "if in 30 minutes there is no known cause and tested repair, we go back". The deadline belongs to the team, and the clock to somebody who is **not** repairing. Whoever has their hands on the problem always thinks it needs another five minutes.

# quebre
## The system that went back, and went back, and so arrived: air traffic control in the United States
The error in the first pass was to promise a way back that did not exist. The case that follows shows a way back that existed, was used more than once and cost a great deal.

The US aviation agency, the FAA, needed to replace the system that shows controllers the aircraft at high altitude. The old one, called HOST, had four-decade-old hardware [@oig2012, p. 3]. The new one, ERAM, was due to be in use at centres across the country by December 2010.

The cutover of each centre was a ladder. The new system came in for 4 to 8 hours, in the small hours, on weekdays. Then for 48 hours at weekends. Then for longer periods. The last rung had a name, **continuous operations**, and a definition that serves as a model: with no intent to fall back to the old system [@oig2012, p. 8]. It is a declared point of no return, per centre, with a criterion.

The way back was used. Between October and December 2010, the two pioneering centres had critical failures, and Seattle went back to the old system while it waited for an emergency fix. On 21 November 2011, Salt Lake City suffered another failure and fell back to the old system for several hours [@oig2012, p. 7]. Nobody had to invent a path with aircraft in the air.

The same table shows the other side. An independent team concluded that the system was not ready for the country and listed 17 hazards to resolve. The agency declared, despite the warning, that it was ready to move on, and then had to postpone again [@oig2012, p. 7]. The report describes managers who did not take bad news to the top, and people in the centres under pressure to keep to the schedule [@oig2012, p. 13].

| What the way back bought | What it cost |
|---|---|
| Critical failures without being left with no system | The old one for at least four more years: from 2010 to 2014 or later |
| Discovering defects with real traffic, at night | About 1.4 million dollars a month to maintain the old one |
| Halting the expansion when the pioneers failed | A shortage of technicians and instructors who still knew the old one |

The figures in the second column are on page 10 of the report [@oig2012, p. 10]. The last row is the third point of no return arriving on its own: the people who knew how to operate the way back were retiring.

::: limite What this case allows us to say
The document comes from an inspectorate, which criticises the programme, and carries as an annex the agency's response, which disagrees with part of the tone and points to progress. The report is from 2012 and does not tell the end of the story. The sentence "the way back prevented a disaster" is this lesson's interpretation. The report records the failures and the returns; it does not say what would have happened without them.
:::

## Rio Verde: the criterion was 93%, and the cutover was made at 85%
Brazil made a cutover that reached almost everybody's living room: switching off analogue television. Once the signal is off, the band goes to another use. In 2014, a ministerial order wrote down the go or no-go criterion. The switch-off of a municipality could happen only when at least **93%** of the households that receive free-to-air television were able to receive the digital signal, measured by a specialised body [@portaria481, art. 1 and 2].

It is an exemplary criterion. It has a number, a defined population and an outsider doing the measuring. The city of Rio Verde, in the state of Goiás, was the pilot, with a date of 30 November 2015. The figures below come from the trade press, which followed the meetings.

| When | Ready | What happened |
|---|---|---|
| End of November 2015 | 62% | Three days before the date, the criterion was not met [@teletime2015] |
| At the same meeting | 69% | Households with a flat-screen set began to count as ready [@teletime2015] |
| January 2016 | | A new order keeps the 93% and lets the steering group recommend otherwise [@teletime2016] |
| 29 February | 85% | The group recommends switching off, unanimously [@teletime2016a] |
| 1 March | | Signal switched off; formal approval published on 1 April [@portaria1329] |
| Early April | 94% | A month later, above the target [@teletime2016b] |

The hasty reading is that the criterion was trampled. The opposite one is hasty too: it worked, so the criterion was excessive. Both skip what matters.

**The ruler changed on the very day it failed the test.** Counting the flat-screen set may be a fair correction, because many already received the digital signal. The defect is the timing. A measure corrected after the result loses its force as a measure, even when the correction is right. The same problem, in an Australian health service, appears in [aula:dod].

**The exception had a rule.** The group did not ignore the criterion on the quiet. A regulation gave it the power to recommend otherwise, the decision was unanimous among parties with opposing interests, and the reason was stated: take-up had stopped growing [@teletime2016a]. That is very different from "red, but you may go". If your criterion can be waived, write down **beforehand** who waives it, with what majority and with what public justification.

**The delay itself got in the way.** Asked later why they had waited, 19% of residents pointed to uncertainty over whether the switch-off would really happen, almost as many as the 21% who spoke of lack of money [@teletime2016b]. A date that has already moved is less convincing. Here, the certainty of the cutover was part of what made it possible: 93% might never have arrived without the date.

**Who was left in the 15%.** The average hides people. The 2014 order required converters to be distributed to families on the Bolsa Família benefit [@portaria481, art. 2], and the distribution went on after the cutover. Among residents who rated the change badly, 30% mentioned losing the signal [@teletime2016b]. For them there was no transition, there was a blackout. The criterion of 93% already accepted 7% of homes in the dark. It is worth asking, in your cutover, **who is in the part that the criterion leaves out**, and whether they are always the same people.

```svg alt="Bars with the percentage of households ready: 62 and 69 in November, 85 in February, 94 in April. A dashed line at 93. The switch-off falls between 85 and 94" legenda="The dashed line is the 2014 criterion. The first two bars are from the same month, with different rulers. The cutover happened between the third and the fourth. Data from TELETIME."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M30 216H390" stroke="#64748b" stroke-width="2"/><rect x="40" y="110.60000000000001" width="56" height="105.39999999999999" rx="3" fill="#1b3350" stroke="#6aaeff" stroke-width="2"/><text x="68" y="134.60000000000002" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">62%</text><text x="68" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">Nov</text><rect x="130" y="98.7" width="56" height="117.3" rx="3" fill="#1b3350" stroke="#6aaeff" stroke-width="2"/><text x="158" y="122.7" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">69%</text><text x="158" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">Nov</text><rect x="220" y="71.5" width="56" height="144.5" rx="3" fill="#1b3350" stroke="#6aaeff" stroke-width="2"/><text x="248" y="95.5" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">85%</text><text x="248" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">29 Feb</text><rect x="310" y="56.20000000000002" width="56" height="159.79999999999998" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="338" y="80.20000000000002" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">94%</text><text x="338" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">April</text><path d="M30 57.9H390" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 6"/><text x="34" y="49.900000000000006" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">criterion: 93%</text><path d="M293 74V216" stroke="#facc15" stroke-width="3"/><text x="293" y="40" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">signal off, 1 March</text><text x="68" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">ruler 1</text><text x="158" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">ruler 2</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M30 216H390"/></circle></svg>
```

## The "no-go" that was expensive and was said all the same
Postponing tends to be told as failure. The Bank of England postponed the replacement of its settlement system four times, and the country's auditor examined what each postponement bought. The last one teaches the most. In October 2024, with the main system well advanced, tests showed that the **recovery solution** could not deal with all scenarios and that monitoring responded poorly. The launch went from October 2024 to April 2025, and the approved budget rose from 434.4 to 440.4 million pounds [@nao2025, p. 30].

Read that again: what held up the launch was the way back, and not the way forward. The criteria sheet applied to the emergency path as much as to the normal one. Among the criteria was also confirmation that there was a plan to decommission the old system, and the old system's contracts were kept beyond the launch, in case they were needed [@nao2025, p. 43]. The new system went live in April 2025. The whole programme, seen as an example of replacing everything at once, is in [aula:bigbang].

The postponement had its losers. Users told the auditor that notice of the last change of date should have come earlier, and that communication was aimed more at the big banks [@nao2025, p. 42].

## Other people's cutovers run over yours
One of the four postponements was not born in London. On 20 October 2022, a month before the date, the European Central Bank postponed its own large-payments system, from 21 November 2022 to 20 March 2023. Most users would have been ready; others would not have finished testing, partly because the test environment had been unavailable and the software had defects at the start [@bce2022]. The new European date clashed with the one the British had chosen for changing the message format, and they postponed too, because the same banks would have had too many changes at once [@nao2025, p. 30].

Two practical lessons. Your calendar depends on cutovers that are not yours: ask your partners, in writing, what changes they have in the eight weeks around your date. And a responsible "no-go" costs third parties. Say it as early as possible, with the reason, because somebody on the other side is going to redo a plan because of it.

Pix, Brazil's instant payment system, used the opposite device, starting small on a public date. The central bank set by regulation a **restricted** phase, from 3 November 2020, with its own rules on hours, functions and availability, and full operation on 16 November. The directory of keys had started on 5 October [@voto217, item 8]. Three dates, three sizes, all announced in August. It was a new service, with no old one to go back to, and so reducing the size of the start was the protection that remained.

## The point of no return that nobody announced
Stefan Strobl followed the replacement of a European university's system. The start of the academic year was the only possible date, and a delay would have brought a high risk of cancellation [@strobl2019, p. 74]. The launch went well. He observes that, **politically**, that day was the point of no return: ending the project quietly was no longer an option [@strobl2019, p. 77]. Afterwards management's attention went elsewhere, and decommissioning the old system dragged on.

Strobl also points to what was missing. A mechanism for stepping back in the event of a serious problem would have reduced one of the greatest risks of replacing everything at once, that of reaching the point of no return. And he adds the risk of that protection: the temporary becoming permanent [@strobl2019, p. 78].

The case adds an item to the list in the first part. Besides the clock, the data and the world, there is the point of no return of **embarrassment**. Once the director has cut the ribbon, going back means contradicting the party. The mirror may be perfect, and nobody uses it. Schedule the celebration for after the end of the return window. It is a cheap measure, and it changes what people manage to say at 3 am.

## The runbook changed at two in the morning
One common design defect appears in no report, because the team is proud of it. At 2 am a step fails. Somebody very capable suggests a shortcut that was not in the runbook. It works. From then on, the rehearsed way back starts from a state in which the system **no longer is**.

The way back was tested for the written path. Each deviation that touches data or configuration creates a new state, and the return from it is a supposition. It is the "third state" that brought down an American brokerage in 45 minutes, in the case told in [aula:reversivel].

The point is not to forbid people's intelligence at 2 am. It is to demand one question of it: **"after this shortcut, which step of the way back stops being valid?"**. If nobody knows, the deviation has the price of ending the way back, and the person who authorises it is the one who would authorise the point of no return, and not the one who had the idea. Write the deviation in the record in the same form as the other rows: time, step, who, what changed, how it is undone.

The quiet version of the same error happens days earlier. With the cutover booked, somebody takes the chance to include a small improvement. The rehearsal was done without it. Freeze the content of the cutover on the day of the last full rehearsal. Anything that enters later asks for a new rehearsal, however small it is.

## Who is left outside the door
The cutover has a part that does not appear in the technical runbook: people waiting. New Zealand's tax authority closed the telephone lines, the counter and the portal during each outage. It had to change benefit payment dates and warn businesses that they would not be able to file returns on those days [@ird2026]. People on benefits live by a fixed date. One day's difference is a late bill.

Three questions to ask before approving the window, all ours:

- **Who cannot wait until 6 am?** At Rede Aroeira, a person who feels ill at 4 am and wants to know whether the clinic opens. They need a telephone number answered by people, with a printed list of Sunday's appointments.
- **Who will not receive the notice?** A notice in the app reaches those who use the app. Posters, local radio and the community health worker reach the others.
- **What does the screen say during the outage?** "System unavailable" reports on the machine. "We are back at 6 am on Sunday. Your appointment is safe. If urgent, ring..." informs the person.

And one agreement for afterwards: if the cutover harms somebody, the network puts it right without demanding that the person prove it. Their confirmation slip is worth more than the screen. How to speak to the public when things go wrong is the subject of [aula:incpolitico].

## When preparing a way back is the wrong choice
Three situations ask for something else.

- **The way back costs more than the defect.** Replacing the room-booking system does not deserve thirty days of mirror. Export a list and move on.
- **Going back is forbidden or dangerous.** If the old system has a security flaw being exploited, going back returns the danger. The plan is to stop safely and fix forward.
- **The way back becomes an excuse.** "We can go back" sometimes authorises cutting too early. ERAM had a way back, and the independent team warned that it was not ready. The net under the trapeze does not teach anybody to fly.

## The three-in-the-morning decision is made by people awake since seven
The runbook tends to roster the best people for the whole night. Ann Williamson and Anne-Marie Feyer measured what that does. Thirty-nine people, most of them from the transport sector, took tests of speed and accuracy during 28 hours without sleep and, on another occasion, after measured doses of alcohol. Between 17 and 19 hours awake, performance on some tests was equal to or worse than that of people with **0.05%** alcohol in the blood. On some of them, responses were up to 50% slower [@williamson2000].

Do the sum for Rede Aroeira. Somebody who woke at 7 am on Saturday reaches 1.30 am on Sunday, the time of gate 2, after 18 and a half hours on their feet. The most important decision of the night falls in the measured range. The study tested reaction and attention in a laboratory, and not judgement in a team, and taking the result into a cutover room is this lesson's inference. Even so, nobody would schedule gate 2 for after the second glass.

What changes in the plan:

- **Whoever decides arrives rested.** The conductor of gate 2 can sleep in the afternoon and come in at 11 pm, with somebody else conducting the start.
- **What can be decided earlier is decided earlier.** A criterion written on Tuesday is a gift to Sunday's brain.
- **Two pairs of eyes on any command that deletes.** One person reads aloud, another confirms.
- **Nobody drives home.** Pay for the transport. It is the cheapest part of the cutover.

And there is a cost that does not enter the spreadsheet. Cutovers happen at night, on public holidays, with people who have small children, another job or a life. If the cutovers always fall on the same people, the quality of the 3 am decision drops, and the team shrinks. Put into the runbook the change of shift, the rest on the following day and the name of whoever will **not** be there.

## 2.40 am: changing hands in the middle of the cutover
The previous section says to arrive rested. This one tells what to do when it is too late for that. The company, Travessias do Canal, the people and the numbers are fictional.

**11.30 pm.** The ticketing system of three ferry terminals begins to change over. The first ferry leaves at 5.30 am, full of the people who clean and open the buildings on the other side. There are 52 steps and a six-hour window. By the sum at the start of this lesson, with 10 minutes to decide, 50 of fixed return and a quarter of a minute of return per minute of advance, the last moment to turn back is **3.30 am**.

**2.35 am.** Forty steps done. Durval, whose hands are on the keyboard, reads step 41 aloud and types step 42. Geni, who keeps the log, notices and speaks up. Nothing is damaged. Odila, who is conducting, asks what time he got up. At five o'clock yesterday morning. Nobody had taken Durval off his normal shift, and he has been awake for more than twenty-one and a half hours.

"I'll finish it. I wrote this runbook. It's swapping now that is dangerous," he says.

**2.37 am.** Odila has four paths. She works each one out on the sheet, supposing a restart at 2.40.

| Path | When it ends | What weighs against it |
|---|---|---|
| Durval carries on alone | 3.20 am, with 10 minutes to spare | The next mixed-up step may be one that deletes |
| Geni takes over, with a 25-minute handover | 3.55 am; with the pause, the limit moves to 3.35 am | Goes past the point where turning back is possible |
| Geni types, Durval reads and confirms | 3.28 am, with 2 minutes to spare | Any stumble breaks the limit |
| Turn back now | Old system up at 4.28 am | Loses the night; the next window is four weeks away |

Durval is right on one annoying point: the full swap is the only path that overruns the limit. And he is wrong on another. Someone who has been tired for that long is a poor judge of his own tiredness. That is no flaw of his, and so it should not depend on him.

Geni is afraid too, and says so: "I have rehearsed this twice. If I get it wrong, they'll say you should have left it to Durval".

**2.40 am.** Odila chooses the third path, with one line written before they start again: at 3.15 am, if we are not at step 48, we turn back. She reads the line aloud and adds: "changing hands is my decision, and it is in the log under my name".

**3.15 am.** They are at step 45. The five steps were done without error and took seven minutes each, instead of four. Odila calls the return. Durval asks for ten more minutes. She points at the line.

**5.11 am.** The old system is up. At 5.30 the ferry leaves, and nobody in the queue knows what happened. The team has lost four weeks. Durval has lost the night he spent months preparing. Would carrying on have worked? Perhaps. There is no way to know, and Odila writes that in the log as well.

### Two studies that seem to disagree
**Handing work over with a script helps.** Nine hospitals trained residents to hand over their shift in a fixed sequence, spoken and written. Medical errors fell from 24.5 to 18.8 per 100 admissions, without making the conversation longer [@starmer2014]. It is a before-and-after comparison.

**Changing hands less often did no harm either.** In 117 surgical programmes in the United States, a draw separated those who kept strict shift limits from those who could stay longer. Death or a serious complication happened to 9.1% of patients in the flexible group and 9.0% in the other. In the flexible group, fewer residents reported having left in the middle of an operation: 7.0%, against 13.2% [@bilimoria2016].

Together, they take apart both certainties of that night. "Swapping is dangerous" ignores that a handover can be trained. "If tired, always swap" ignores that leaving in the middle has a cost. The second study does not acquit Durval: it compares rota rules under supervision, and not someone awake for almost 22 hours typing commands. We read the two abstracts, and the bridge to a cutover is ours. What it suggests is modest: **the moment for changing hands is chosen in the plan, at a step where things stand still, and rehearsed like the other steps.**

::: exercicio Write the handover
The next cutover has 52 steps, starts at 11.30 pm and changes hands at 1.30 am, at step 26. Write the handover from Durval to Geni, in up to six lines, to be read aloud. Then say in one sentence what Odila does if Geni does not feel ready.
:::
::: solucao
One version: "Steps 1 to 25 are done, checked by me and by the log. Step 26 has not started. Off the runbook: step 19 was repeated, and its return is unchanged. Watch step 31, which deletes the fares table; stop before it and ask for the second reading. If you need to turn back from here, start at page 4. Now tell me what you are going to do first." If Geni is not ready, Odila postpones the swap to the next still step and counts those minutes against the limit; she does not debate Geni's courage.

**Marking, from 0 to 5.** Says where things stopped and who checked (1). Tells what left the runbook and the effect on the return (1). Points to the dangerous step ahead (1). Has the other person repeat it in her own words (1). Treats "I'm not ready" as information, with an effect on the clock (1). "It's all fine, carry on" is worth zero.
:::

**One step up.** A principal looks in the runbook for the line "change of hands" and, if it is missing, sends the plan back. The director of operations approved the window, the budget and the mirror. She did not ask who would cover Durval's shift the day before. His manager had requested a replacement, and the request came back with "please cope for this one week". The cutover began to fail there, at five in the morning, with her signature on it.

# agora
## The cutover sheet, filled in
One page, written the week before and read aloud at the start. The example is from Rede Aroeira, with invented numbers.

| Field | Entry |
|---|---|
| What changes hands | Booking for the 40 clinics |
| Window | Saturday, 8 pm, to Sunday, 6 am |
| Who conducts, and who deputises | Iara; Caio |
| Who authorises going past gate 2 | Iara, having heard Rosa, who manages the clinics |
| Barriers | 40 equal totals; mirror back reading a new appointment; way back rehearsed in up to 45 min |
| Measures with a range | 30 test appointments, at most 1 with a minor defect |
| Judgement | Lúcia, from reception: "I would open with this" |
| Last minute of the clock | 1.47 am |
| What we accept losing if we go back | No appointment; the "companion" field, which the old system lacks, goes onto a printed list |
| Deadline for finding the cause | 30 minutes, counted by Davi, who repairs nothing |
| If nobody decides by 1.47 | Go back |
| End of the mirror | 30 days after the last clinic, with one month end inside |
| Who authorises releasing the rope | Rosa, in writing |
| Who rests on Monday | Iara, Bia and Caio |

Three rows tend to be missing. **"If nobody decides"** turns tiredness into a known outcome. **"What we accept losing"** forces you to look at the field with no counterpart. **"Who rests"** is the row that tells whether the organisation believes what it wrote.

## Gate 2, at 1.30 am
The dialogue is fictional. Notice who speaks first and what each person affirms.

**Iara:** It is 1.30. Until 1.47 we can go back and open at 6 with the old system. I will call you one by one. Say whether you go and what you saw. Lúcia?

**Lúcia, reception:** Go, with a reservation. I did all thirty. On two, a long name was cut off on the label. We can work with it. I want to know who answers the phone if a mother cannot find her son on the list.

**Iara:** Two is more than our range, which was one. Bia?

**Bia, data:** No-go. The totals match in 39 clinics. Ribeirinha has 412 in the old and 409 in the new. I do not know which three.

**Caio, systems:** That is three in nine thousand. We will find them tomorrow.

**Iara:** Equal totals is a barrier. Bia, what would change your mind?

**Bia:** The three names. If they are cancelled appointments, I go.

**Iara:** You have twelve minutes. Davi, call it at 1.42. If there is no name, we go back.

At 1.40, Bia finds the three: appointments booked at 7.59 pm, in the minute of the closing, that had stayed in the queue. They are real people, with a time on Monday. The draining had been declared done too early.

**Iara:** Copy the three and redo the total of the 40. If it matches by 1.46, we carry on. Lúcia, the label stays as a reservation, with your name and Rosa's. The phone is mine.

The small number was the important one. "Three in nine thousand" was true, and it was three people. The rule written the week before gave Bia the right not to yield, and gave Iara a better question than "are you sure?".

## The notice for the people who use it, written beforehand
Three texts are ready the week before, because at 3 am nobody writes well. They are from Rede Aroeira, fictional.

**Before (poster, app and radio, on Monday).** "From 8 pm on Saturday the 14th until 6 am on Sunday, it will not be possible to book appointments. Existing appointments still stand. Bring your confirmation slip next week. Urgent: ring 0800, answered by people all night."

**If we go back (Sunday, 6 am).** "The change to our system has been postponed. Existing appointments still stand, and nothing changes for you. We will announce the new date a week in advance."

**If it works, with a defect (Sunday, 6 am).** "You can book appointments again. Long names may be cut off on the label until Wednesday. Your care does not change."

The second is the most important and the least often written. Having the text for going back ready **makes going back a lighter choice**: one embarrassment fewer between the room and the right decision.

## Exercises
::: exercicio 1. The last minute
The window is 6 hours. Noticing and deciding take 30 minutes. Going back takes a fixed 45 minutes and grows by 1 minute per minute of progress. (a) What is the last instant? (b) The team cuts the growing part by half. How much does it gain? (c) And if, instead, it cuts the decision to 10 minutes?
:::

::: solucao
(a) $(360 - 30 - 45)/(1+1) = 142.5$ min. (b) With $\rho = 0.5$: $285/1.5 = 190$ min; it gains 47.5. (c) $(360-10-45)/2 = 152.5$ min; it gains 10. Reducing what grows yields more, and costs technical work weeks beforehand. Cutting the decision costs a conversation.
:::

::: exercicio 2. Four sentences to rewrite
Replace each with a sentence that can be checked: (a) "We have a rollback plan." (b) "The tests went well." (c) "The system will be unavailable for a few hours." (d) "Everybody approved."
:::

::: solucao
Examples: (a) "Until 1.47 am, we go back in at most 4 hours and 13 minutes; rehearsed on 12 March, from step 7." (b) "Of the 30 test appointments, 28 came out right; the two with a defect cut the name off on the label." (c) "From 8 pm on Saturday to 6 am on Sunday, you cannot book an appointment. Existing ones are safe." (d) "Lúcia, Bia and Caio said 'go'; Bia withdrew a 'no-go' at 1.44, after finding the three appointments."

The time in (a) comes from the calculation: by 1.47 am, 347 minutes have passed, and 253 remain, or 4 h 13 min, to decide and go back.
:::

::: exercicio 3. How many rehearsals?
(a) You did four rehearsals. What is the chance that the real cutover exceeds the worst time, under the theorem's hypothesis? (b) Management wants that chance at 5%. How many rehearsals would it take? (c) What do you propose instead?
:::

::: solucao
(a) $1/5$, or 20%. (b) $1/(n+1) \le 0.05$ asks for $n \ge 19$. (c) A margin over the worst time, a smaller cutover or a faster way back. An even better answer questions the hypothesis: the real day is not a day like the rehearsals, and the true chance is probably higher.
:::

::: exercicio 4. The ruler that changed
In your cutover, the barrier is "95% of branches trained". On the eve, it is 88%. The training department proposes counting those who watched the video, which takes the number to 96%. (a) What is legitimate in the proposal? (b) What do you do?
:::

::: solucao
(a) The video may be sufficient training, and the original measure may have been badly written. (b) Treat it as two decisions. First, the result by the agreed ruler: 88%, barrier not met. Then, the waiver: who may grant it, with what justification and with what protection for the 12%, such as an experienced person in each branch in the first week. The new ruler applies from the next cutover on. Changing the number in silence teaches the team that every barrier is negotiable on the eve.
:::

::: exercicio 5. Proof: a rehearsed way back buys risk
In the calculation "going pays if $p(qV + (1-q)L) < A$", suppose $L > V > 0$. (a) Show that the largest acceptable $p$ grows with $q$. (b) Show that, when $L$ is much greater than $V$ and $A$, halving the chance that the way back fails almost doubles the acceptable risk. (c) What does this conclusion not authorise?
:::

::: solucao
(a) The limit is $p^{*} = A/(qV + (1-q)L) = A/(L - q(L-V))$. Since $L - V > 0$, the denominator falls when $q$ rises, and $p^{*}$ grows. (b) Write $f = 1-q$. The denominator is $V + f(L-V)$. If $fL$ is much greater than $V$, it is about $fL$, and $p^{*} \approx A/(fL)$. Replacing $f$ with $f/2$ doubles $p^{*}$, approximately. The approximation fails when $f$ is so small that $V$ dominates. (c) It does not authorise putting into $L$ a price for harm to people, nor treating $q$ as known after two rehearsals.
:::

## A qualifying case: the night at Cooperativa Serra Azul
Cooperativa Serra Azul, fictional, pays 6,200 milk producers on the 10th of every month. It is going to replace its payment system in the night of 3 to 4 April, from 10 pm to 5 am. You are conducting. At 0.40 am, you have these facts.

1. The load finished 50 minutes late. The runbook said that the last instant to go back is 1.15 am.
2. The totals match in reais. They also match in number of producers. In 11 records, the bank account is different in the two systems.
3. The way back was rehearsed once, in 40 minutes, with a tenth of the volume.
4. The finance manager, who has the power to decide, is on a flight until 3 am. Her deputy says: "as far as I am concerned, carry on".
5. The person responsible for the old system retires on the 15th. Nobody else can operate it.
6. The next possible window is the night of 1 to 2 May.

Do you go, go back or do something else? Write the decision, the time, the reason and what you say to each person.

::: solucao
**What the facts say, one by one.** The 50 minutes of delay have already changed the calculation: if the 1.15 limit was worked out with the plan's pace, it has to be redone now, and is probably earlier. The total in reais does not see 11 swapped accounts, because the money goes out the same and arrives in the wrong place. A rehearsal with a tenth of the volume measures the fixed part of the return, and little of the part that grows; 40 minutes is a floor. "As far as I am concerned, carry on" is not an answer: he did not say what he saw.

**The clock of the world.** Fact 5 is the most serious and the least urgent at 0.40 am. Going back today without settling the retirement pushes the cutover to May **with nobody to operate the old system**. Today's way back may be the last. Whoever does not mention this misses the main part of the case.

**Defensible answer A: go back.** At 0.50 am, on the record. The 11 accounts are a barrier: paying the wrong person is the harm the system exists to prevent. Tomorrow, hire the person responsible for three more months, or put somebody else beside her until the 15th. Rehearse the way back with full volume before May.

**Defensible answer B: carry on with a fence.** Payment is on the 10th, and there are six days between the cutover and the harm. Open the new system for records, **block payments** until the 11 accounts have been checked by telephone, one by one, and keep the old system ready to pay on the 10th. The data's point of no return becomes the first payment, and not this night. The answer has to say who rings, by when, and what happens if three do not answer.

**Weak answer.** Carrying on because "it is only 11 in 6,200". Or going back "to be safe", without noticing that the person who knows how to go back is leaving.

**What to say.** To the deputy: "I need you to say whether you accept, in your own name, blocking payments until Friday". To the manager, in a message to read on landing: decision, time, reason, what is missing. To the producers, nothing tonight; to the 11, a telephone call from a person, without asking for a password or a code.

**Marking criteria (10 points).** Redoes the limit with the delay: 2. Sees that the total hides the swapped accounts: 2. Distrusts the small rehearsal: 1. Treats the retirement as a point of no return: 2. Separates the cutover from the first payment, or explains why not: 2. Writes the decision with a time and a name: 1. Anyone who decides for the manager without recording that she was not heard loses 2 points.
:::

## An hour to begin, on Monday
1. Take the plan for the next cutover and look for the sentence about going back. Ask: until what time?
2. Work out the last minute with the times you have, even poor ones.
3. Ask the team who decides if the person who decides does not answer.
4. Read the list of criteria and mark those that nobody can tie to a harm. Take them off the list of barriers.
5. Schedule the rehearsal of the way back from the furthest point. If it does not fit in the calendar, you have found what to tell management.

## A small and feasible study
**Question.** Do cutover criteria change in the last week, and in which direction?

**Method.** Gather the criteria sheets of 20 cutovers from one or more organisations, with their version history. Two people classify, separately, each change made in the seven days before: stricter, looser or neutral. Note too whether the measured result was already known when the criterion changed.

**Measure.** The proportion of looser changes among those made **after** the result was known, compared with those made before.

**Threats.** Whoever keeps a version history is probably more careful, and the sample comes out optimistic. Many changes happen in conversation, and not in the document: interview two people per cutover. Twenty cases allow description, and not conclusions about the country.

**What you could conclude.** If the looser changes cluster after the result, freezing the criteria a week before, with a rule for waivers, has a foundation. If not, Rio Verde is a case, and not a pattern.

# lembrar
## What is firm and what is a bet
**Proved, within the hypotheses.** There is a last instant for deciding to go back, and it arrives before the end of the window. After $n$ rehearsals, the chance of exceeding the worst is $1/(n+1)$, if the real day is like the rehearsals. Raising the chance that the way back works raises the risk worth accepting.

**Measured, in another field.** Pilots abandon the landing in about 3% of the cases in which they should. A near miss is rated as a success. In 17 hospitals, average outcomes did not get worse after a single-day cutover. Taking any of the three to systems is analogy, and not measurement.

**Documented in cases.** The way back used in live operation in air traffic control. The postponement because of the emergency path in London. The criterion waived by rule in Rio Verde.

**Opinion of this lesson.** Few barriers, the first word to those with least power, the party only after the end of the way back.

## Three open discussions
**Does preparing the way back make teams bolder than they should be?** The calculation says that the way back authorises more risk. The study of near misses suggests that feeling less risk leads to worse choices. Both may be true at the same time. *How to investigate:* compare, within one organisation, the rate of defects in cutovers with and without a rehearsed way back, separated by size. *Threat:* cutovers with a rehearsed way back tend to be the hardest ones, and a plain comparison blames the way back.

**Should the way back be automatic?** Programs already undo deployments on their own when an indicator worsens; the examples are in [aula:reversivel]. In the cutover of a system with data, an automatic return may start in the middle of a drain. *How to investigate:* in a test environment, inject defects at random instants of the runbook and compare automatic and human returns in time and in records lost. *Threat:* injected defects are clearer than real ones.

**Can the cutover be done without?** Distributed databases move pieces without stopping the service. Zephyr, already cited in the first pass, did it with few failed operations [@elmore2011]. In those papers, origin and destination speak the same language. In Londrina, Brazil, Rafael Herrera built an intermediate part to take a legacy system to a new infrastructure, and the abstract of the dissertation reports that operation was not interrupted [@herrera2024]. There, what changed was the place where the system runs, and not the system. Between a thirty-year-old system and a new one, there is always an instant in which somebody says "now". What research can shrink is the length of that instant. The one who answers for it is still a person.

## What would make this lesson change its advice
- A study of many cutovers showing that the way back is almost never used, even when it should be. In that case, the mirror's money would yield more in detecting early.
- Evidence that criteria written beforehand are waived most of the time, under pressure. The effort would go to those who have the power to say no, and less to the sheet.
- Data showing month-end and year-end defects to be the greater part of the harm. The return window would then be counted in cycles, and not in days.

## If you keep four sentences
1. The way back ends three times: on the clock, in the data and in the people. Put a date on all three.
2. Work out the last minute before you start, and write down what happens if nobody decides.
3. A criterion protects only if you accept obeying it when it hurts.
4. Ask each person "do you go, and what did you see?", starting with those who have least power.
