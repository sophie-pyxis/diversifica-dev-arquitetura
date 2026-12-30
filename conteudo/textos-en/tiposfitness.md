# ideia
## A classification is useful when it changes what you do
Naming types fills a lesson nicely and may serve no purpose. The test is this: if you change the label on a check, does any decision change? If nothing does, the label is decoration. The lesson's three questions pass the test, because each one moves something concrete.

| question | answers | what it decides |
|---|---|---|
| **scope**: does it look at one characteristic at one point, or several together? | atomic, holistic | where to put the instrument and who looks for the cause |
| **moment**: when does it run? | triggered, temporal, continuous | how long the defect stays hidden |
| **limit**: is it fixed or does it follow the context? | fixed, dynamic | what happens when the system grows |

It is right to say where the names come from. They belong to the book by Ford, Parsons, Kua and Sadalage, which is paid for and which we did not read. The open page of exercises confirms that the authors work with several dimensions, and names three: context, cadence and scope [@katas]. The publisher's page for the chapter refused to be read. The definitions below are therefore **the lesson's own**, written so that they can be checked.

::: definicao A check and its three axes
A check is a set $(O, D, L)$. $O$ is the list of what it observes. $D$ is the set of instants at which it runs. $L$ is the rule that turns what was observed into pass or fail.

- It is **atomic** if $O$ contains one measure of one part, and **holistic** if it contains measures of several parts or several characteristics at the same time.
- It is **triggered** if $D$ is defined by events, such as a change; **temporal** if it is defined by the calendar; **continuous** if the gap between two instants is small compared with the time in which the defect does its damage.
- It has a **fixed** limit if $L$ uses nothing beyond $O$ and a number written by hand, and a **dynamic** one if it also uses the context, such as the load or the recent past.
:::

Notice the definition of continuous. "All the time" does not exist: every monitor measures every so many seconds. Measuring once a day is continuous for a certificate that expires in 40 days. For a fraud that empties an account in two minutes, measuring every hour is almost never. **The name depends on the defect**, and not on the tool.

## Two uses of "static" that do not speak to each other
One confusion gets in the way of nearly every conversation on the subject. "Static" appears in two senses.

- **Static analysis** reads the program without running it. The opposite is dynamic analysis, which runs it and watches.
- A **static limit**, or fixed limit, does not change with the context. The opposite is a dynamic limit.

The two combine in every way. Checking imports is static analysis with a fixed limit: zero. "The number of imports may not grow faster than the number of modules" is static analysis with a dynamic limit. "Answer within 400 milliseconds" is dynamic analysis with a fixed limit.

The first sense brings a limitation that no adjustment removes. Michael Ernst summed up the difference: static analysis reasons about **all** possible executions, and gives up detail in order to cope; dynamic analysis sees **exactly** the executions that happened, and nothing guarantees that the next ones will be similar [@ernst2003, p. 24-25]. The first may accuse something that will never happen. The second may be silent about what has not happened yet. The previous lesson, [aula:fitness], proves why the first will never be perfect. This one deals more with the second.

## An older division: what can be refuted in time
In 1985, Bowen Alpern and Fred Schneider gave exact form to an idea of Leslie Lamport's. Every property of a program's behaviour is the combination of two species [@alpern1985, p. 181]:

- **Safety**: "nothing bad happens". When it fails, there is an instant at which it failed, and nothing that comes later repairs it.
- **Liveness**: "something good happens in the end". While it has not happened, it still may.

The word "safety" here has nothing to do with intruders. And the division has a hard consequence for anyone who monitors.

::: teorema No monitor refutes a "will happen" with no deadline
Take the rule "every listener who asks for a programme receives it in the end". No check that observes only what has already happened can, at any moment, state with certainty that the rule has been broken.
:::

::: demonstracao
Take any instant and everything observed up to it. Imagine the continuation in which the programme asked for arrives in the next second, and all the others do too. That continuation is compatible with what was observed and satisfies the rule. So what was observed does not prove a violation. Since the instant was any instant, this is always so.
:::

The remedy fits in three words: **set a deadline**. "Every listener receives it within 5 seconds" has an instant of failure, and a monitor catches it. Schneider showed, in 2000, that a mechanism which only watches the execution and interrupts it can enforce safety properties alone [@schneider2000, p. 35], and that availability becomes one of them once a maximum waiting time is fixed. When someone writes "the system recovers", ask in how many minutes. Without that, the rule is a wish, and no type of check will save it.

## The axes are not independent
Three questions, with two, three and two answers, give twelve combinations. On paper, all of them exist. In practice, some pull others along.

- What is **holistic** tends to be expensive and slow, so it seldom runs on every change. It goes to the calendar or to production.
- What is **triggered** has to answer quickly and the same way every time. That favours an atomic measure and a fixed limit.
- What is **continuous** sees real load, which varies. That calls for a limit that follows the context.

These are tendencies, and not laws. A whole journey can run on every change if it is short. The useful consequence is another: if all your checks are in the same corner of the table, the missing ones can be predicted. Most teams have many that are atomic, triggered and fixed. What escapes is what appears in the sum, with time or with growth.

```svg alt="Table with six squares: rows atomic and holistic; columns triggered, temporal and continuous; the atomic and triggered square is full of dots, and the others nearly empty" legenda="Each dot is a check in an imaginary team. Mark your own. The empty squares show where a defect can live without being seen."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="144" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">triggered</text><text x="242" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">temporal</text><text x="340" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">continuous</text><text x="8" y="84" font-size="15" text-anchor="start" fill="#a9b7c6">atomic</text><rect x="98" y="36" width="92" height="88" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="196" y="36" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="294" y="36" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="8" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">holistic</text><rect x="98" y="132" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="196" y="132" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="294" y="132" width="92" height="88" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><circle cx="112" cy="54" r="5" fill="#facc15"/><circle cx="129" cy="54" r="5" fill="#facc15"/><circle cx="146" cy="54" r="5" fill="#facc15"/><circle cx="163" cy="54" r="5" fill="#facc15"/><circle cx="180" cy="54" r="5" fill="#facc15"/><circle cx="112" cy="72" r="5" fill="#facc15"/><circle cx="129" cy="72" r="5" fill="#facc15"/><circle cx="146" cy="72" r="5" fill="#facc15"/><circle cx="163" cy="72" r="5" fill="#facc15"/><circle cx="180" cy="72" r="5" fill="#facc15"/><circle cx="112" cy="90" r="5" fill="#facc15"/><circle cx="129" cy="90" r="5" fill="#facc15"/><circle cx="146" cy="90" r="5" fill="#facc15"/><circle cx="163" cy="90" r="5" fill="#facc15"/><circle cx="180" cy="90" r="5" fill="#facc15"/><circle cx="112" cy="108" r="5" fill="#facc15"/><circle cx="129" cy="108" r="5" fill="#facc15"/><circle cx="218" cy="80" r="5" fill="#facc15"/><circle cx="238" cy="96" r="5" fill="#facc15"/><circle cx="318" cy="76" r="5" fill="#facc15"/><circle cx="338" cy="92" r="5" fill="#facc15"/><circle cx="326" cy="100" r="5" fill="#facc15"/><circle cx="340" cy="180" r="5" fill="#facc15"/><text x="144" y="184" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="242" y="184" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">where there is no dot, a defect goes unseen</text></svg>
```

## "Triggered" by which event?
The word seems clear until you ask what counts as a change. Most pipelines wake up for one alone: someone altered the code. There are at least four others.

- **Configuration.** An address, a limit, an on-off switch. It changes the behaviour and, in many teams, goes through no pipeline at all.
- **Data.** A new price table, a record with a country nobody foresaw.
- **Dependency.** A library published another version, and your recipe accepts any.
- **Infrastructure.** The supplier changed the machine, the region or the database version.

For each, the question is the same: when this changes, does any check wake up? If configuration goes live through a screen, passing through nothing, the radio station has a back door in its architecture. A team's most useful triggered check is often one it already has, connected to an event it used to forget.

## What stays with the neighbours
How to write a rule, test it and agree the response is in [aula:fitness]. Five ready-made rules are in [aula:cincofitness]. Where the number in the limit comes from is the subject of [aula:atributos]. The limit that becomes a target and is gamed is in [aula:goodhart], and how much risk to accept, in [aula:apetite].

# imagine
## A car's dashboard has bulbs that burn out too
**Where it works.** Tyre, road test, warning light and service catch different defects. Someone who only checks the tyre does not discover that the car pulls to the right at 60 miles an hour. Someone who only waits for the light discovers it late.

**Where it misleads.** In a car, the maker has already chosen what each light watches, after decades of defects. In your system, nobody has chosen. The dashboard comes empty, and the temptation is to fill it with lights the tool offers for free.

**What it hides.** When you turn the key, the dashboard lights everything up for a second. It is a test of the bulbs themselves: if the oil light did not come on, you know that its silence means nothing. Few software monitors do this. One of the cases in this lesson cost the data of 145 million people because a device on guard had been out for months, and nobody noticed the difference between "all is well" and "I am not looking".

# preveja
## We think that checking more often is checking better
In the lesson's example, the triggered check ran on days 3, 10 and 55. Suppose the team has a lively week and runs it six times: on days 2, 3, 4, 5, 6 and 55. That is double. Will the defect stay hidden for less time?

```python rodar
def mean_wait(days, end):
    total = 0
    for defect in range(1, end + 1):
        found = next(d for d in days if d >= defect)
        total += found - defect
    return total / end


schedules = {
    "triggered, 3 runs": [3, 10, 55],
    "triggered, 6 runs": [2, 3, 4, 5, 6, 55],
    "every 15 days": [15, 30, 45, 60],
    "every day": list(range(1, 61)),
}
for name, days in schedules.items():
    average = mean_wait(days, 55)
    worst = max(b - a for a, b in zip([0] + days, days)) - 1
    print(f"{name:18} mean {average:4.1f}  worst {worst:2}")
```

It stayed hidden for **longer**. The mean wait rose from 18 to 21 days. The first five runs piled up where there was hardly anything to find, and the gap to day 55 grew. The check every 15 days ran four times and beat both comfortably.

Intuition counts the runs. The defect looks at the **gaps**. The part "Watch it run" proves the formula.

## We think that "continuous" is the luxury model
If you can look all the time, why look less? Google's reliability team does the sums for one such alarm. The promise is 99.9% success over 30 days, and the alarm rings whenever the failure rate goes above 0.1% in a 10-minute window. It catches everything that matters. It may also ring **144 times a day**, every day, without the promise being broken [@srealerta].

Looking more brings more chances of being wrong. The continuous type charges in machine money and, far more, in people woken up for nothing.

## We think that many good checks add up to confidence
Each rule in the pipeline seldom errs: once in a hundred, say, it accuses for no reason. The team has thirty. When the pipeline turns red, what is the chance that there is a real defect? Suppose that 5 in every 100 changes bring a defect, and that the rules catch it 90% of the time.

```python rodar
def red(error, rules):
    return 1 - (1 - error) ** rules


def belief(error, rules, defect=0.05, finds=0.9):
    false_red = red(error, rules)
    true_red = defect * (finds + (1 - finds) * false_red)
    return true_red / (true_red + (1 - defect) * false_red)


print("error per rule  rules  red for nothing  is a defect")
for error in [0.001, 0.01, 0.05]:
    for rules in [5, 30]:
        v = red(error, rules)
        c = belief(error, rules)
        print(f"{error:16.1%} {rules:7} {v:15.1%} {c:10.0%}")
```

With a 1% error and 30 rules, one in every four **good** changes turns red. And red means a defect 16% of the time. People learn to press "run again", and they learn correctly: most of the time, it was an error.

This has been measured in large companies. At Google, over a period of fifteen months, 1.6 million tests failed per day on average, and 4.56% of those failures came from tests that pass and fail with nothing having changed [@luo2014, p. 643]. The usual answer, running it ten times and accepting one pass, also hides the defect that appears only sometimes.

The sum supposes that the rules err independently, and the 5% is invented. What remains is the shape: **each rule's error is multiplied by the number of rules**. Doubling the rules without lowering the error makes the pipeline worse.

::: limite What the study of flaky tests shows
Qingzhou Luo and colleagues read 201 fixes in 51 projects of the Apache foundation. Three causes account for 77% of the cases classified: badly made waiting, concurrency and the order between tests. And 78% were flaky **from the day they were written** [@luo2014, p. 644-646]. The sample has only the cases that somebody fixed. Those that were abandoned may be different.
:::

## We think that green parts make a green system
That is the mistake in the part "Break it on purpose", and it has less obvious versions than adding up times. Imagine three services in a row. Each one, when it gets no answer, tries again, up to **three times**. Three attempts is a prudent number, and the atomic rule approves all three services.

The last in the row goes down. The first tries three times. Each attempt makes the second try three times. Each of those makes the third try three times. The sick service, which needed rest, receives $3 \times 3 \times 3 = 27$ requests for each person who pressed the button. No rule was broken. The bad property lives in the **combination**, and only a check that looks at the combination will find it.

# rodar
## Doing the sums on the gaps
The program in "Predict" showed that running more often can make things worse. Here is the exact reason.

::: teorema The wait grows with the square of the gap
A check runs at instants separated by intervals $g_1, g_2, \dots, g_n$, which add up to $S$. A defect appears at any instant of that period, all equally likely. The mean time until the next check is
$$ E = \frac{g_1^2 + g_2^2 + \dots + g_n^2}{2\,S} $$
For given $n$ and $S$, $E$ is as small as possible when all the intervals are equal, and then it is $S/(2n)$.
:::

::: demonstracao
The chance that the defect falls in interval $i$ is $g_i/S$: long intervals catch more defects. Once there, the wait until the end of the interval is $g_i/2$ on average. Adding up, $E = \sum_i \frac{g_i}{S}\cdot\frac{g_i}{2}$, which is the formula.

For the second part, write $g_i = S/n + d_i$, with $\sum_i d_i = 0$. Then $\sum_i g_i^2 = S^2/n + \sum_i d_i^2$. The second term is zero when the intervals are equal and positive in any other case. Dividing $S^2/n$ by $2S$ gives $S/(2n)$.
:::

With the lesson's days, the intervals are 3, 7 and 45, and $E = (9 + 49 + 2025)/110 \approx 18.9$. The program gave 18.4 because it counts whole days. Almost all of the value comes from a single term, 45 squared. **One large gap rules the mean.**

The consequence for the radio station: a triggered check has the team's rhythm, and the team's rhythm has holidays, parties and quiet months. For defects born of time, the calendar wins even when it runs less often. A scheduled task that fails silently brings the problem back, because it creates a gap nobody sees.

## The interval between being visible and being a problem
Not every defect does damage at the moment it is born. Between the moment when it **can already be noticed** and the moment when things **break**, some time passes. Maintenance engineering calls this the delay time, and we shall come back to it at the end. Call it $H$.

::: teorema The chance of catching it before the break
A defect becomes visible at any instant and breaks the system $H$ later. A check that never errs runs every $T$. The chance that it finds the defect before the break is $H/T$ when $H < T$, and it is certain when $H \ge T$.
:::

::: demonstracao
Measure the time from the instant the defect becomes visible to the next check. Since the defect appears at any point of the interval, that wait is equally likely to be anything between $0$ and $T$. The check arrives in time if the wait is shorter than $H$. If $H < T$, the fraction of cases is $H/T$. If $H \ge T$, every wait will do.
:::

| defect | delay time | a daily check catches it | to be certain |
|---|---|---|---|
| certificate, visible 30 days ahead | 30 days | always | every 30 days |
| disk that fills in 2 days | 2 days | always | every 2 days |
| queue that overflows in 3 hours | 3 hours | 1 time in 8 | every 3 hours |
| key published by mistake, used within 10 minutes | 10 minutes | 1 time in 144 | prevent it beforehand |

The times are examples. The table answers the question "how often?" with no guessing: measure $H$ and run at a shorter interval. The last row shows when to give up on discovering. If the delay is shorter than the time a person needs to read the warning and act, no frequency helps, and the only useful check is the one that blocks beforehand.

## Checking before it expires
Finding the certificate expired, even on the very day, is already too late. The station decided to give 30 days' warning. What does that rule guarantee?

If the warning should come $A$ days ahead and the check runs every $T$ days, the first warning comes with at least $A - T$ days to spare. With $A = 30$ and $T = 15$, at least 15 days remain. If the repair takes $C$ days, counting the person on holiday, the sum that has to work out is

$$ A - T \ge C $$

The inequality shows an exchange: running more often is worth the same as warning earlier. And it is going to get tighter. The forum that brings together browsers and certificate issuers approved, in 2025, a schedule that cuts the maximum validity from 398 to **47 days** by March 2029 [@cabforum2025]. With a 47-day certificate and a 30-day warning, the alarm starts ringing 17 days after each renewal and does not stop. Today's rule turns into noise without anyone having touched it. A fixed limit also ages in this way, when the world changes the size of things.

The way out is not to adjust the 30. At 47 days, renewal has to be automatic, and the check changes its question: "did the last automatic renewal work?".

## In what order to run what is triggered
On each change, the checks run in a queue, and the first to fail ends it. The order does not change what is found. It changes how long the person waits to know.

::: teorema First the one that is cheapest per chance of failing
Each check $i$ takes a time $c_i$ and fails with a chance $p_i > 0$, independently of the others. The queue stops at the first failure. The mean total time is as small as possible when they run in increasing order of $c_i / p_i$.
:::

::: demonstracao
Take two neighbours in the queue, $a$ and then $b$, and let $q$ be the chance that the queue reaches them. The part of the mean time that depends on the order of the two is $q\,(c_a + (1-p_a)\,c_b)$. Swapped, it is $q\,(c_b + (1-p_b)\,c_a)$. The rest of the queue does not change, because the chance of getting past both is the same in either order. The first order is better or equal when $c_a + c_b - p_a c_b \le c_a + c_b - p_b c_a$, that is, $p_b\,c_a \le p_a\,c_b$, or $c_a/p_a \le c_b/p_b$. If a queue has two neighbours out of this order, swapping them does not make it worse. Repeating the swaps, we arrive at the sorted queue.
:::

| check | time | fails in | time divided by chance |
|---|---|---|---|
| imports | 5 s | 2% | 250 |
| unit tests | 60 s | 6% | 1,000 |
| style | 20 s | 1% | 2,000 |
| full journey | 600 s | 10% | 6,000 |

With these invented numbers, the order in the table takes 629 seconds on average, and the worst order 676. The difference looks small because nearly every change goes through everything. Look at the person who got an import wrong: in the good order, they know in 5 seconds; in the order with the journey first, in ten minutes. The gain goes to whoever made a mistake, and that is who most needs the answer.

## The frog and the pan: the limit that gets used to it
The lesson's challenge showed the advantage of a limit that follows the context. Its illness remains to be shown.

A very common rule compares today's measure with the recent past: alert if it goes above the mean of the latest versions plus two standard deviations. Críssia Marcelino proposed, in a dissertation at the Federal University of Pernambuco, in Brazil, a method of this kind for performance tests, with a window that slides as the software evolves [@marcelino2026]. The rule adjusts itself. Let it meet a system that gets worse by 3 milliseconds per version, without missing one.

```python rodar
from statistics import mean, pstdev


def first_alert(values, window, ceiling=None):
    for i in range(window, len(values)):
        before = values[i - window : i]
        moving = mean(before) + 2 * pstdev(before)
        if ceiling is not None:
            moving = min(moving, ceiling)
        if values[i] > moving:
            return f"alert at version {i}: {values[i]} ms"
    return f"never alerts; ended at {values[-1]} ms"


slow = [200 + 3 * v for v in range(60)]
jump = [200 + (v % 3) for v in range(30)] + [230] * 30
for name, values in {"slow": slow, "jump": jump}.items():
    print(name)
    print("  moving, window 10:", first_alert(values, 10))
    print("  moving, window 5: ", first_alert(values, 5))
    capped = first_alert(values, 10, ceiling=260)
    print("  moving plus ceiling:", capped)
```

In the "slow" block, the time nearly **doubled**, from 200 to 377, and the rule with window 10 never said a word. Each measure was close to the ones before. In the "jump", a much smaller worsening, 30 milliseconds all at once, set it off immediately. The rule does not see how much worse things got. It sees how much worse they got **suddenly**.

Does changing the size of the step help? No. It is a curious fact, and it can be proved.

::: teorema Constant worsening fools the window, whatever the size of the step
A measure grows by the same amount $g > 0$ at every version. The rule alerts when the measure goes above the mean of the previous $w$ plus $k$ of their standard deviations. Then the alert does not depend on $g$. For $k = 2$, the rule always alerts if $w < 7$ and **never** if $w \ge 7$.
:::

::: demonstracao
The previous $w$ measures lie $g, 2g, \dots, wg$ below the current one. Their mean lies $g(w+1)/2$ below. The standard deviation of $w$ values equally spaced by $g$ is $g\sqrt{(w^2-1)/12}$. The rule alerts when
$$ g\,\frac{w+1}{2} > k\,g\,\sqrt{\frac{w^2-1}{12}} $$
The $g$ appears on both sides and vanishes. Squaring and cancelling $w+1$, for $w > 1$, leaves $3(w+1) > k^2(w-1)$. With $k = 2$, this is $3w + 3 > 4w - 4$, or $w < 7$.
:::

The worsening inflates both things at once: it moves the measure away from the mean and widens the margin. Getting worse three times faster widens it three times more. With the noise of a real system, the wide window becomes more tolerant still. The result and the sums are the lesson's own. The dissertation knows a relative of the problem, and removes from the past the versions in which the worsening was **confirmed**, so that they do not contaminate the reference [@marcelino2026, p. 9 of the PDF]. That solves the jump that somebody saw. The slow worsening, by definition, nobody confirmed.

The last line of each block shows the remedy: a **fixed ceiling** beside the moving rule. At 260 milliseconds, enough. The moving one catches the shock, and the fixed one catches the habit.

```svg alt="A line that rises slowly over sixty versions; the moving margin rises pressed against it, always a little above; the fixed ceiling is horizontal and is crossed at version twenty-one" legenda="The blue line is the measure. The yellow band is the limit that follows: it rises pressed against the measure, at the same speed. The red one does not move, and that is why it warns."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M44 20V220H392" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M44 155.6H392" stroke="#fb8b8b" stroke-width="3"/><text x="388" y="175.6" font-size="15" text-anchor="end" fill="#fb8b8b">fixed ceiling: 260 ms</text><polyline points="102.0,179.5 107.8,176.8 113.6,174.0 119.4,171.2 125.2,168.5 131.0,165.7 136.8,163.0 142.6,160.2 148.4,157.4 154.2,154.7 160.0,151.9 165.8,149.2 171.6,146.4 177.4,143.6 183.2,140.9 189.0,138.1 194.8,135.4 200.6,132.6 206.4,129.8 212.2,127.1 218.0,124.3 223.8,121.6 229.6,118.8 235.4,116.0 241.2,113.3 247.0,110.5 252.8,107.8 258.6,105.0 264.4,102.2 270.2,99.5 276.0,96.7 281.8,94.0 287.6,91.2 293.4,88.4 299.2,85.7 305.0,82.9 310.8,80.2 316.6,77.4 322.4,74.6 328.2,71.9 334.0,69.1 339.8,66.4 345.6,63.6 351.4,60.8 357.2,58.1 363.0,55.3 368.8,52.6 374.6,49.8 380.4,47.0 386.2,44.3" fill="none" stroke="#facc15" stroke-opacity=".55" stroke-width="13"/><polyline points="44.0,210.8 49.8,208.0 55.6,205.3 61.4,202.5 67.2,199.8 73.0,197.0 78.8,194.2 84.6,191.5 90.4,188.7 96.2,186.0 102.0,183.2 107.8,180.4 113.6,177.7 119.4,174.9 125.2,172.2 131.0,169.4 136.8,166.6 142.6,163.9 148.4,161.1 154.2,158.4 160.0,155.6 165.8,152.8 171.6,150.1 177.4,147.3 183.2,144.6 189.0,141.8 194.8,139.0 200.6,136.3 206.4,133.5 212.2,130.8 218.0,128.0 223.8,125.2 229.6,122.5 235.4,119.7 241.2,117.0 247.0,114.2 252.8,111.4 258.6,108.7 264.4,105.9 270.2,103.2 276.0,100.4 281.8,97.6 287.6,94.9 293.4,92.1 299.2,89.4 305.0,86.6 310.8,83.8 316.6,81.1 322.4,78.3 328.2,75.6 334.0,72.8 339.8,70.0 345.6,67.3 351.4,64.5 357.2,61.8 363.0,59.0 368.8,56.2 374.6,53.5 380.4,50.7 386.2,48.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="165.8" cy="152.8" r="9" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="58" y="52" font-size="15" text-anchor="start" fill="#facc15">limit that follows</text><text x="58" y="76" font-size="15" text-anchor="start" fill="#6aaeff">measure</text><text x="218" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">versions</text><text x="200" y="265" font-size="15" text-anchor="middle" fill="#e6edf3">the yellow rises too and is never crossed</text></svg>
```

## When the parts are enough
A holistic rule costs more. There is one situation in which it can be spared, and it is worth recognising.

::: teorema Atomic limits guarantee the sum only when they fit inside it
A journey goes through $n$ parts in sequence, with times $x_1, \dots, x_n$ and atomic limits $L_1, \dots, L_n$. The promise is $x_1 + \dots + x_n \le J$. Meeting all the atomic limits guarantees the promise if, and only if, $L_1 + \dots + L_n \le J$.
:::

::: demonstracao
If the sum of the limits fits in $J$, then $\sum x_i \le \sum L_i \le J$. If it does not, take $x_i = L_i$ for every $i$: all the parts are within their limits and the journey goes above $J$.
:::

At the radio station, $3 \times 200 = 600$, and the promise is 400. The atomic rules never guaranteed the journey, not even on the day they were written. This could be seen on paper, with nothing measured. A system's first holistic check can be this sum, done in pencil.

Why not squeeze each part to 133 and do without the holistic one? Because the guarantee becomes too strict. A journey with 100, 200 and 90 adds up to 390, keeps the promise and would be failed by its second part. Squeezed atomic rules exchange false silence for false alarm.

| arrangement | lets a bad journey through? | accuses a good journey? |
|---|---|---|
| atomic at 200 | yes | no |
| atomic at 133 | no | yes |
| holistic at 400 | no | no |
| holistic at 400 and atomic as a clue | no | no, if the atomic ones do not block |

The last row is the lesson's arrangement, with one detail it did not mention: the atomic ones stay to **help find where**, and the holistic one decides. If both block, you have both flaws.

For times that vary, where the promise is a percentage, sharing out needs different sums, done in [aula:atributos].

# linhas
## Five questions that choose the type
The station's decision was "choose the type from the defect". Here is the path, in the order in which the questions rule out the most options.

1. **What gives birth to the defect?** A change of ours, the passing of time, the load, or another company. The answer chooses the moment.
2. **Can it be seen in a single part?** If it vanishes when you look at each part, the scope is holistic.
3. **How long can it stay without doing damage?** That is the largest gap allowed between two runs.
4. **Does the acceptable value change with the context?** If it does, the limit has to follow. If it follows, add a ceiling too.
5. **What is done when it fails?** Block, roll back, open a task or wake someone. If the answer is "nothing", stop here: the check should not exist.

::: exemplo The station's checks, one by one
| defect feared | born of | scope | moment | limit | when it fails |
|---|---|---|---|---|---|
| the catalogue imports the database | change | atomic | triggered | fixed: 0 | block |
| the certificate expires | time | atomic | every day | fixed: 30 days | task with an owner |
| listening takes over 400 ms | load | holistic | every minute | fixed: 400 ms | wake someone if it lasts |
| idle servers | load | atomic | every hour | listeners per server | task in the week |
| the partner station goes down | third party | holistic | every minute | fixed: does the journey fall back to plan B? | notice on the dashboard |
| plan B has never been tested | time | holistic | once a month | fixed: does the switch work? | urgent task |
| a library gains a known flaw | third party | atomic | every day | fixed: 0 serious | task with a deadline |
| the page gets a little worse each month | change and time | holistic | every version | moving, with a ceiling | conversation in the team |
:::

Look at the "born of" column. Only two defects in eight are born, wholly or in part, of a change by the team. A station that puts everything in the code pipeline is looking at a quarter of the problem.

Notice the sixth row too. Plan B is a part that works only in a disaster. It rots with nobody using it, and its defect is invisible to every monitor that watches the normal path. For these, the only check that helps is to **provoke** the disaster on a small scale, at an appointed time.

## What each type cannot see
Every choice buys a blind spot with it. Write it beside the check.

| type | what it never shows | the company it needs |
|---|---|---|
| **atomic** | what appears in the sum, in the order or in the dispute for something shared | a holistic one over the journey |
| **holistic** | where the cause is | atomic ones as clues |
| **triggered** | what changes without anyone changing the code | a temporal one |
| **temporal** | what is born and does damage between two dates | a continuous one, if the damage is quick |
| **continuous** | what has not happened yet; the path nobody walks | a triggered one before, a rehearsal now and then |
| **fixed limit** | that the number has grown old | a date for reviewing the number |
| **dynamic limit** | slow worsening | a fixed ceiling |
| **static analysis** | what exists only at run time | a measure in production |
| **dynamic analysis** | the executions that did not occur | cases provoked on purpose |

The row for continuous is surprising. A monitor in production seems to see everything, and sees only what people did. If nobody tried to cancel a subscription this week, cancelling may have been broken since Monday. A known way out is to create artificial requests that walk the path from time to time. It has a price: artificial requests cover a small part of what people do, and, if they get through while people suffer, their green **hides** the problem [@srealerta].

## Only one of the moments prevents
The three moments look like points on a single line, from rare to frequent. There is a difference in kind between them, and it shows when the check fails.

A triggered check that runs **before** the change goes in can say no. The defect existed for nobody. The temporal and the continuous can only **report** that it exists. One prevents; the other two discover.

A rule for tidying up follows. When a defect is found in production, ask whether there was enough information to find it earlier. If there was, create the triggered check, and keep the other as a net. If there was not, because it depended on load or on a third party, do not force it: a load test in the pipeline, with invented data, tends to give a green that means nothing.

Between the two there is a middle way. The change goes in for a small share of the people, and a check compares that share with the rest. This is the **canary release**. It looks at real load and can still go back. Google's team gives two warnings that suit this lesson. Comparing **before and after** is risky, because time changes everything at once; it is better to compare two groups at the same instant. And the chosen share needs traffic and hours that represent the whole: a canary at three in the morning does not show a defect that appears only under load [@srecanario].

## The alarm that knows fire from smoke
A continuous check with a fixed limit falls into the 144-times-a-day problem. The solution published by Google's team changes the question. Instead of "has the rate gone above the limit?", it asks "**at what speed** are we spending the errors we can still afford?".

With a 99.9% target over 30 days, 0.1% of requests may fail. If the error rate is exactly 0.1%, the allowance runs out on the thirtieth day: speed 1. If the rate is 1%, speed 10, it runs out in three days. The team recommends three alarms as a starting point [@srealerta]:

| window | speed | already spent | what to do |
|---|---|---|---|
| 1 hour | 14.4 | 2% | wake someone |
| 6 hours | 6 | 5% | wake someone |
| 3 days | 1 | 10% | open a task |

How long does each one take?

```python rodar
def minutes_to_alert(rate, window_h, burn, target=0.001):
    limit = burn * target
    if rate <= limit:
        return None
    return limit / rate * window_h * 60


print("failing   1 h x 14.4   6 h x 6   3 days x 1")
for rate in [1.0, 0.10, 0.02, 0.008, 0.002]:
    row = []
    for window, burn in [(1, 14.4), (6, 6), (72, 1)]:
        m = minutes_to_alert(rate, window, burn)
        row.append("never" if m is None else f"{m:.0f} min")
    a, b, c = row
    print(f"{rate:6.1%} {a:>12} {b:>9} {c:>12}")
```

Read the rows as stories. If everything goes down, the first alarm rings in less than a minute. If 2% of requests fail, it takes 43 minutes, which is acceptable, because the harm is smaller. If 0.8% fail, it **never** rings, and the second catches it in four and a half hours. If 0.2% fail, only the third notices, in a day and a half, and nobody needs to wake up for that.

This is a dynamic limit in a new sense. What adjusts is not the number. It is the **urgency**. And the whole set stays anchored to a fixed agreement, the 99.9%, which protects it from the frog in the pan.

::: limite Where these sums do not work
With few requests, they lose their way. In a service that receives 10 per hour, a single failure becomes a 10% error rate for that hour, and the alarm goes off [@srealerta]. The radio station at four in the morning is in that position. At those hours, count failures, and not rates, or use a longer window.
:::

## One craft, two timetables: checking the release and looking for drift
Some checks do two jobs with the same program, and nobody notices. The one that compares the infrastructure with the text that describes it is a good example. It proves that the **release** worked. And it looks for **drift**, the change that someone made from outside.

The radio station runs that whole comparison on every release. It takes 8 minutes. With 45 releases in the month, that is 360 minutes of waiting. Nico, who releases almost every day, wants it out: "it has never found anything". Dora, who looks after security, answers: "the day you take it out, it will".

Each is defending something that would be missed. Nico sees the 6 o'clock programme waiting for a search that has nothing to do with his change. Dora knows that "we will check it later" often means never. She also fears losing the only point at which security is consulted, and that deserves to be said aloud.

Look at each job with the questions from the beginning of this part. The release is born of a change of ours: it calls for a **triggered** check. Drift is born of someone else's hand, on any day: it calls for a **temporal** one. Tying the second to the first has a worse defect than the waiting. In a month with no release, nobody looks.

| design | waiting per month | longest time without looking for drift |
|---|---|---|
| whole comparison on every release | 360 min | the longest gap between releases |
| nothing on release, comparison every night | 0 | 1 day |
| on release, only the pieces touched (2 min); every night, the whole | 90 min | 1 day |

The third row is the author's practice. The numbers are invented.

The documentation of Terraform, a tool that makes this comparison, shows both sides. The company's service has periodic assessments, with a timetable of their own, which do not depend on anyone releasing [@tfhealth]. And the option that skips reading the real state when planning is faster, but ignores what was changed from outside, and the plan may come out incomplete or wrong [@tfplan]. That is why the second row of the table is the riskiest: **having a nightly timetable does not entitle you to release blind**. This is a supplier's documentation. It says what the program does, and not how much drift each arrangement finds.

### What you do with the first finding
On the third night, the comparison finds an open network port. It was Zé, on Saturday, at 11 pm, to keep a live programme on air. He did not tell anyone.

This is where the new timetable lives or dies. If Monday morning begins with "who opened this?", the next drift will be better hidden. Dora begins another way: "the port kept the programme on air. Shall we close it or put it in the text?". The next question, "what would have made it possible to tell us on Saturday?", shows that the only official route takes four hours. An emergency route now exists: open it, say so in one line, and the port closes by itself in a day.

The arrangement has its price. Someone has to **read** the result every morning, and for up to a day there is drift that nobody has seen. For a port that faces the internet, a day is a long time: that piece gets an hourly check. Nico and Dora take turns reading, so that the benefit and the work stay with the same people.

::: exercicio Separate the two jobs
At every sale, a bookshop checks whether the stock on the shelves matches the whole system. The queue grows. Say what the two jobs are, give each its own moment and write what you would say to the person who created the check after a theft.
:::
::: solucao
One job checks **this sale**: the book left and the system recorded it. It is triggered, and looks at one item. The other looks for **a difference made from outside**: theft, a book out of place, a typing error. It is temporal, for example one bookcase every night, and the whole shop every month.

To the person: "the check stays, and will now find thefts on days with no sales too. Which bookcases would you look at every night?".

**Marking, from 0 to 5.** Separates the jobs by cause (2). Gives each a longest interval (1). The message shows what improves for someone who fears losing the check (1). Says who reads the result and what they do with it (1).
:::

**One step up.** Faced with any slow step, a principal asks how many jobs it is doing. A director notices that Nico and Dora were arguing about minutes and talking about trust. If security is heard only when it can stop a release, it will want to stop releases.

## The journey turned red and the parts are green
This is the situation that most alarms people who begin to use both scopes. Somebody always proposes switching off the holistic check, "which is faulty". Before that, go through three hypotheses, from the cheapest to the dearest.

1. **The sum.** Add the times of the parts for that minute. If the sum goes above the promise, there is no mystery: it was the atomic limits that were too loose.
2. **The gap.** If the parts add up to 300 and the journey measured 520, there are 220 that nobody measures. The time is in the network, in a queue, in a retry or in a part with no measure. The difference between the whole and the sum **is** the instrument: it measures what you forgot to measure.
3. **The dispute.** If each part is green only when measured alone, they are fighting over something shared: connections, memory, the same table. Look for what all three use.

The second hypothesis teaches the most, and the number it produces is worth keeping. "How much of the journey has no owner?" is a good dynamic check: if the gap grows, a new part has appeared that nobody put on the map.

## Every fixed limit should be born with a date
The dynamic limit has a reputation for being complicated, and the fixed one for being honest. The fixed one has a lie of its own: it looks like a truth and it is a **photograph**. "At most 5 servers" was reasonable with 400 listeners.

Beside the number, write three things: where it came from, under what condition it was chosen and when it will be looked at again. "400 ms; above that, in the March test, people closed the page; review next March or if the audience doubles." The last part is a trigger, the same as [aula:adrvivo] asks for in decisions. A limit without a date is reviewed only on the day it gets in the way, and on that day whoever reviews it is in a hurry and wants it to go up.

## What a rehearsal from a month ago is worth
The station's plan B worked in the March rehearsal. Does it work today? Nobody touched it, and everything around it changed. Confidence in a rehearsal ages, and one can form an idea of how fast.

Suppose that, with nobody noticing, something breaks plan B once every six months on average, at any moment. Someone who rehearses and repairs every $T$ months will find the plan broken, on a day taken at random, for a fraction of the time:

| rehearsal | share of the time with plan B broken |
|---|---|
| every month | 8% |
| every 3 months | 21% |
| every 6 months | 37% |
| one rehearsal only, a year ago | 86% chance of being broken today |

The sum uses $1 - \frac{1 - e^{-T/6}}{T/6}$ for the first three rows and $1 - e^{-12/6}$ for the last. The "six months" is a guess, and your history has the better number: how many times, in the latest rehearsals, did something not work?

The last row describes most disaster plans in existence. They were tested once, on the day they were approved. A plan like that is a memory, and it is treated as protection.

## Thirty parts have 435 pairs
People who discover holistic checks want to look at every combination. It cannot be done. Ten parts make 45 pairs, and thirty make 435. With trios, it goes above four thousand.

The way out is to choose **journeys**, and not combinations. A journey is a path that a person walks: listening to a programme, signing up, cancelling. Each one crosses several parts and tests, in one go, the pairs that matter. The station has thirty parts and perhaps six journeys. Start with the one that hurts most when it stops. A pair of parts that no journey crosses probably needs no guard, and perhaps does not need to exist.

## Three answers, and not two
Nearly every alarm is written with two outcomes, pass and fail. The third is missing. Compare the naive rule with one that asks, before judging, whether there is anything to judge.

```python rodar
def judge(values, minimum, ceiling):
    if len(values) < minimum:
        return "no data: nobody is looking"
    worst = max(values)
    return "fail" if worst > ceiling else "pass"


hours = {
    "ordinary day": [210, 230, 190, 205],
    "bad day": [220, 480, 510, 230],
    "silent device": [],
    "nearly silent": [200],
}
for name, values in hours.items():
    bad = any(m > 400 for m in values)
    naive = "fail" if bad else "pass"
    print(f"{name:14} naive: {naive:6}", end=" ")
    print("honest:", judge(values, minimum=3, ceiling=400))
```

On the silent device, the naive rule says "pass": no measure went above the ceiling, because there is no measure. It is the same mistake as the renamed folder in [aula:fitness], now in production. The honest rule demands a minimum of measures, and treats their absence as news.

Where does the minimum come from? From your own history. If the station has never had fewer than 40 requests in an hour, fewer than 10 is odd. If at four in the morning there are hours with zero, the minimum changes with the time of day, and you have gained a dynamic limit for a good reason.

The third answer also needs a destination. "No data" wakes nobody at three in the morning in a quiet system. It becomes a task for the next day, with an owner. What it cannot do is appear in **green** on the dashboard. Grey will do.

## How many requests does a canary need to see?
A release to a few people teaches only if there are enough of them. The station sends the new version to 1% of requests. On a day of 20,000, that is 200. The version has a defect that hits a share $p$ of requests. The chance that the canary sees **at least one** error is $1 - (1-p)^{200}$.

| defect hits | chance of appearing in 200 requests |
|---|---|
| 5% | almost certain |
| 1% | 87% |
| 0.2% | 33% |

The third defect gets through two times in three, and in a month of normal traffic it will hit about 1,200 requests. To see it with a 95% chance would take 1,500 requests, or a little over a week of canary.

And seeing an error is not the same as blaming the version. If the old one also errs now and then, the two rates have to be compared, which asks for even more requests. This is how small systems discover that the canary is a tool for people with a lot of traffic. For the rest there is the quick switch back, which protects without having to guess.

## The check that nobody automated
The classification has a fourth axis, which the short lesson left aside: who carries it out. Some checks are done by people and will go on being so.

A blind person trying to listen to a programme with a screen reader is a holistic, temporal check, with a limit that depends on the context. A program checks whether the buttons have names. It does not notice that the order of the buttons makes no sense.

The mistake is to treat the manual check as an automatic one that is not ready yet. It has the same duties as the others: an owner, a date, a written result and an agreed response. What sets it apart is that it can find what nobody had thought of looking for. The automatic one only answers questions that someone has already asked.

# quebre
## The guard who was asleep: Equifax, 2017
In 2017, intruders copied the data of at least 145.5 million people held by a credit company in the United States. The audit office of the American Congress told the story in a report [@gao2018].

The company **did have** a device to inspect network traffic and look for signs of intrusion. It was a continuous check. To read encrypted traffic, it needed a digital certificate. The certificate expired. The device began to let encrypted traffic through without inspection, and did not complain. When the intrusion began, the certificate had already been expired for about **ten months**. When it was replaced and inspection came back, the person administering the network saw the signs soon afterwards [@gao2018, p. 14].

Read it with the axes in hand. The defect was not a lack of continuous monitoring. It was a defect **born of time**, inside a continuous instrument, and the instrument did not watch itself. The missing check is the cheapest in this lesson: atomic, temporal, with a fixed limit. "Are there fewer than 30 days left?"

And another was missing, that of the program which says "no data" in the part "Line by line". A device that inspects zero messages an hour, on a network that has millions, is not at peace. It has stopped. The rule "**how many things did you look at in the last hour?**" separates the two silences.

```svg alt="Two timelines: the upper one shows the device inspecting and then empty, from the expiry until the certificate was replaced; the lower one shows that, for the people, there was no alarm at any time" legenda="Above, what the device was looking at. Below, what reached the people. During the gap, the absence of an alarm meant nothing."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">what the device looked at</text><rect x="16.0" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="31.6" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="47.2" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="62.8" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="78.4" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="94.0" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="109.6" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="125.2" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="343.6" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="359.2" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="374.8" y="42" width="9" height="34" rx="2" fill="#6aaeff"/><rect x="141" y="42" width="196" height="34" rx="5" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="239" y="65" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">nothing</text><text x="141" y="98" font-size="15" text-anchor="middle" fill="#fb8b8b">expired</text><text x="337" y="98" font-size="15" text-anchor="middle" fill="#34d399">replaced</text><text x="14" y="136" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">what reached the people</text><rect x="16" y="150" width="372" height="34" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="202" y="173" font-size="15" text-anchor="middle" fill="#34d399">no alarm</text><text x="200" y="220" font-size="15" text-anchor="middle" fill="#e6edf3">silence with a guard and without one look alike</text></svg>
```

The same report brings two more failures of type. The company ran a **scan**, a week after the public notice of the software flaw that the intruders used. The scan did not find it on the portal that was attacked. And the notice was sent to an out-of-date list of people, so those who should have fixed it did not receive it [@gao2018, p. 15]. A check that runs and does not find, and a response that does not arrive. The certificate was one piece of a set, and the report points to four factors. Whoever tells the case as "the company that forgot a certificate" loses three quarters of the lesson.

## The parts were tested and the journey was not: HealthCare.gov, 2013
On 1 October 2013, the United States government opened the site where people would take out health insurance. At launch and for some time after, those who used it met a site that was down and faulty [@hhs2016]. It joined several systems, built by different companies.

The agency's own rules required an **end-to-end** test, the one that walks the whole path. According to the audit, that test **did not take place** before launch. Nor had integration with the insurance companies been finished. The team said that there had been no time: requirements were still being defined in the middle of 2013 [@gao2015, p. 29-30].

It is the national-scale version of "green parts, red journey". The audit writes the consequence precisely: without those tests, the agency had no basis for knowing whether the systems talked to each other correctly. Notice the sentence. It does not say that the systems were wrong. It says that **nobody could know**.

The case shows a force that works against holistic checks in any project. They can run only when everything is ready, and so they are the first to lose time when something is late. Whoever relies on them at the end relies on what is left over. The defence is to have a **thin** journey working from the start, with stand-in parts in place of the missing ones, and to replace the parts little by little. Its first version checks almost nothing, and already reserves the place.

::: limite What the case does not prove
The health department's report puts the absence of clear leadership as the most critical factor, and mentions a badly managed contract [@hhs2016]. The missing test was a symptom as much as a cause. A rule in the pipeline would not have saved that launch.
:::

## Three types in sequence, and the price of each: MongoDB
David Daly and colleagues tell how the database company MongoDB tried to notice when its own product was getting slower. The story passes through three types of check, and each change cured one pain and brought another [@daly2020].

**First, people looking at charts.** Limit: the eye. It worked for large falls. People lose attention after many charts, and the number only grew.

**Then, automatic limits.** Each result was compared with the previous one, with that of a week before and with that of the last stable release. Did it change by more than 10%? Alert. See how good the design is: the third comparison is an **anchor**, precisely what is missing from the rule that gets used to things. The problem was noise. Each test trembles in its own way, and the same 10% was tight for some and loose for others. In five months there were 2,393 alerts. Once people had sorted them, 160 cases remained, **24 of them useful** [@daly2020, p. 7 of the PDF]. A hundred alerts for one finding.

**At last, a statistical method** that looks at the whole series and points to where it changes level. It became something like nine notices for six that deserved attention [@daly2020, p. 7 of the PDF]. The price: it needs several results **after** the change in order to be sure. The alert usually arrives five or six days later [@daly2020, p. 8 of the PDF].

The team exchanged speed for confidence, and did so on purpose. It was right for them, because being 5% slower brings nobody down. The same delay, in a rule about leaking data, would be a disaster. **There is no best type of limit. There is the defect that can wait a week, and the one that cannot.** The authors themselves warn that the method does not serve to judge a single result.

Noise can be fought at the source. Christoph Laaber and colleagues measured how much performance tests vary on rented machines in the cloud, with more than 4.5 million measurements. The variation ran from 0.03% to more than 100%, depending on the test and the machine. By running the old and the new version **on the same machine**, in an order drawn by lot, they could detect slowdowns of 10% or less with confidence [@laaber2019]. It is the canary's idea again: compare at the same instant and in the same place.

## Provoking the defect has an owner and a limit
Netflix describes the practice of causing failures on purpose as an experiment. You define a normal state that people notice, suppose that it will continue, introduce the failure in a small group, and compare it with another [@basiri2016]. It is the holistic check taken to its extreme, and it catches what no other catches: one example in the paper is a passing error that gets stored in fast memory and is then served to everyone [@basiri2016, p. 8 of the PDF].

The moment was thought out too. The program that brings servers down runs constantly, **on weekdays**. The rehearsal of losing a whole region takes place once a month. Confidence in an old experiment falls with time, because the system changes, and that is why it is repeated [@basiri2016, p. 8 of the PDF].

There is one question the technique does not settle. The paper does not say whether the people in the small group know that they are taking part. On a film site, the worst case is a film that does not open. In a hospital, a bank or an emergency service, "a small group of users" means people who may be hurt. Before provoking a defect where there are people, ask three questions: what is the worst that happens to someone in this group? Who interrupts it, and in how many seconds? Who approved it, other than whoever wants to learn? If one has no answer, rehearse outside production and accept that you will know less.

## The price falls on whoever is on call
Each continuous check with the response "wake someone" spends one person's night. The table of types does not show this, and the bill has to appear.

The Google team's book on operations proposes a filter: every call should ask for an action, and an action that takes thinking. If the response is always the same, a program should give it. The reason is human: a person can react with urgency only **a few times a day** before tiring [@sremonitor, section on alerting philosophy].

The same text tells the case of Bigtable, one of their storage systems. The promise was too high for what the system could manage, and there were so many warnings that nobody had time to sort them. Problems that reached people went unnoticed among them. The team did what looks like a sin: for a time it **lowered the target**, changed the measure to a more tolerant one and switched off the e-mail alerts. With the silence, there were people free to repair the causes.

The case is told by the company itself, and gives no numbers for before and after. The reasoning stands by itself. An alarm that nobody can answer does not protect the people who use the system. It protects whoever created it, who will be able to say "we did warn you".

Three questions before switching on anything that rings at night. Does the person who answers have the power to repair? How many times a week would it ring, if you ran the rule over the last three months? And are those who receive the benefit sharing the rota? If the department that asked for the alarm never wakes up, the cost has become invisible to whoever decides.

## When the scheme itself gets in the way
- **The team argues over the label.** "Is it atomic or holistic?" is a question with no prize. Ask "which defect does it let through?".
- **Each square in the table becomes a target.** Twelve combinations do not ask for twelve checks. A small radio station lives well with five.
- **The rare type becomes proof of maturity.** A disaster rehearsal in a system with no backup is theatre.
- **The calendar hides the absence of an owner.** "It runs every day" does not mean that anyone reads it.

# agora
## On Monday: the map in one hour
**Fifteen minutes.** List what already exists: tests, alarms, scheduled tasks, reviews done by people. One line each.

**Fifteen minutes.** Mark each line on the three axes. Draw the table of two rows by three columns and put in one dot per check.

**Fifteen minutes.** Write down the five worst problems of the last year. For each: in which square would it have been seen?

**Fifteen minutes.** Choose **one** empty square that would have caught two or more problems. Create a check there. And choose one check that would have caught none: it is a candidate for removal.

Before closing, ask all of them the guard's question: if you had stopped, would anyone know?

## Six questions for people who sell monitoring
Tools arrive with hundreds of ready-made checks. Take these questions to the demonstration, and ask them to answer by **showing**, and not by telling.

1. "Disconnect the source of the data. What appears on the dashboard?" If it stays green, you already know enough.
2. "Make the measure 1% worse every week. In which week do you warn us?"
3. "How many warnings would this have given in our last three months?"
4. "How do I write a rule about the whole journey, and not about one server?"
5. "How do I set a ceiling that the learning does not move?"
6. "If I stop paying, do the rules leave with me?"

The first takes a minute and separates more than an afternoon of slides.

## Exercises
::: exercicio 1. Classify it and find the blind spot
State the scope, the moment and the limit, and what each one cannot see. (a) A test, on every change, checks that no service reads another's table. (b) Every Sunday, a program restores the backup on an empty machine. (c) Every minute, an alarm compares the queue of requests with the mean of the last hour.
:::

::: solucao
**(a)** It looks at one characteristic, the ownership of tables: atomic. Triggered. Fixed, zero. It does not see a query built at run time.

**(b)** It joins backup, file, network and database: holistic. Temporal. Fixed, "restored or not". It does not see whether the restored data is yesterday's or from March. Add the question: what is the newest record?

**(c)** Atomic, continuous, dynamic. It does not see a queue that grows slowly for days: the mean rises with it. A ceiling is missing.
:::

::: exercicio 2. Which schedule is better?
A check may run four times in 60 days. Team A proposes days 15, 30, 45 and 60. Team B, days 5, 10, 15 and 60. Work out the mean wait of each for a defect that appears on any day. Is there a defect for which B is better?
:::

::: solucao
A: four intervals of 15. $E = 4 \times 225 / 120 = 7.5$ days. B: intervals of 5, 5, 5 and 45. $E = (75 + 2025)/120 = 17.5$ days.

B is better when the defect is **not** equally likely on any day. If nearly all appear in the first 15 days, soon after a change of version, for instance, B finds them in 2.5 days on average, and A in 7.5. The formula holds for the hypothesis that supports it. Changing the hypothesis may change the answer.
:::

::: exercicio 3. The three-deviation window
Redo the sums of the constant-worsening theorem for a rule with $k = 3$. For which window sizes does the rule alert?
:::

::: solucao
The inequality is $3(w+1) > k^2(w-1)$. With $k = 3$: $3w + 3 > 9w - 9$, or $12 > 6w$, or $w < 2$. The sums need $w > 1$, so **no** window will do. A three-deviation rule, much recommended for being prudent, is blind to every constant worsening.

The other side holds too. With $k^2 \le 3$, that is, $k$ up to about 1.73, the inequality is true for every window. But a rule that tight, with real noise, alerts all the time. The fixed ceiling is cheaper than any value of $k$.
:::

::: exercicio 4. Prove that the pair is better
Show that a rule which alerts when the measure goes above the moving limit **or** the ceiling never takes longer than either one alone. Does this prove that both should always be used?
:::

::: solucao
Let $t_1$ be the first instant at which the moving rule would alert, and $t_2$ that of the fixed one. The combined rule alerts at the first instant at which either does, which is $\min(t_1, t_2)$. That value is less than or equal to $t_1$ and to $t_2$.

It does not. The same reasoning holds for **false** alarms: the combined rule errs at every instant at which either errs. Joining rules gains speed and adds up errors. It is worth it here because the ceiling, set far from the normal value, almost never errs.
:::

::: exercicio 5. The 47-day certificate
Renewal is automatic and happens when 15 days are left. A person needs up to 5 days to solve a failed renewal. Propose the check: what it observes, when it runs and what the limit is.
:::

::: solucao
If renewal works, the certificate never has fewer than 15 days ahead of it, with some slack for the hour at which the robot runs. Alert at **13 days or fewer**: that happens only if renewal failed. Running once a day, the first warning comes with at least 12 days left, and 12 is more than the 5 needed.

Alerting at 30 days, as today, would ring every month with no defect at all. And observe the certificate **that the public receives**, over the internet, and not the file on the server. The file may have been replaced while the program goes on using the old one.
:::

::: exercicio 6. Discover or prevent?
A configuration mistake opens a file of listeners to the internet. Programs that sweep the network find it in about 4 hours. The team has a check that runs once a day. What is the chance that it finds the mistake first? How often would it have to run to be certain, given that a person takes 1 hour to close the file? Is there a better option?
:::

::: solucao
The delay time is 4 hours. With one run every 24, the chance of seeing it first is $4/24$, one in six. And seeing is not closing: once the hour of work is taken off, 3 useful hours remain, and the chance of **solving** it in time falls to $3/24$, one in eight.

To guarantee it, the check would have to run every 3 hours or less, with someone available in the small hours.

The better option is to change the moment: trigger the check **when the configuration changes**, before it takes effect, and refuse a file open to the public without a recorded deviation. The defect is born of a change by the team, and so it can be prevented. The periodic check continues, with another job: catching what comes in by a door nobody remembered.
:::

## A question at qualifying level
::: exercicio 7. The laboratory that is never late
A fictional network of laboratories promises results of urgent tests within 60 minutes. The system has four stages: collection, transport, analysis and report. The director receives this picture:

1. Each stage has a limit of 20 minutes and a continuous alarm. In six months, no alarm rang.
2. The alarms compare each stage's time with the mean of the last 30 days plus two standard deviations. The 20-minute limit appears only in the monthly report, as a mean.
3. The mean time of analysis rose from 9 to 16 minutes over the six months, with no jumps.
4. One hospital complained: 7 of its last 50 urgent tests took over 60 minutes.
5. The transport alarm has received no measure for the last 40 days. An app was replaced.
6. The system's supplier proposes "intelligent monitoring", which learns what is normal for each stage.

The director asks: "do our alarms work? Do I buy the intelligent one?". Answer in two pages, with what the facts support, what remains to be known, what to do this week and what to decide about the purchase.
:::

::: solucao
**Do the alarms work?** They do what they were built to do, and that is the problem. There are three different failures.

*The rule that gets used to it.* Fact 3 is slow worsening. The 30-day mean rose with it, and the alarm had no way of ringing. The lesson's theorem deals with the exact case, without noise; the real one is similar and more tolerant.

*The sum nobody looks at.* Four stages of 20 minutes add up to 80, and the promise is 60. The limits never guaranteed what was agreed, not even on day one. There is no alarm on the journey. The one who measured it was the hospital.

*The guard who stopped.* Transport has had no measure for 40 days. Its silence does not count as good news. Part of the delay may be there, and nobody knows.

**What the 7 in 50 say.** It is 14%, with a 95% interval of about 7% to 26%. It comes from a single hospital, one that complained, and so it may not represent the others. It is enough to act on, and too little to publish.

**What remains to be known.** The total time per test, in all the hospitals. The transport time. Whether analysis got worse because of volume, machines or people. And what happened to the seven patients: that question comes before the others, and the clinical side answers it.

**This week.** (a) Reconnect the transport measure and create, for every stage, the notice "no measure in 2 hours". (b) Measure the whole journey, from request to report, with a fixed limit of 60 and a warning at 45, while there is still time to hurry. (c) Set a fixed ceiling on each stage, as a clue, waking nobody for it. (d) Tell the hospitals what is known.

**The purchase.** What the supplier offers is a better version of the rule that failed. "Learns what is normal" is the definition of getting used to things. It may help with jumps and with different hours of the day. It replaces neither the ceiling nor the journey. A defensible decision is to postpone for 60 days, correct the four items and ask the supplier: "if we get 1% worse each week, in which week do you warn us?". It is also defensible to buy, if they demonstrate this with the six months of data and if the ceiling of 60 stays out of the learning's reach.

**Marking criteria.** Separates the three failures (3 points). Notices that $4 \times 20 > 60$ (2). Treats the absence of measures as a failure (1). Puts the patients in the answer (1). Gives uncertainty to the 14% (1). Proposes a test that the supplier could **fail** (2).
:::

## A research project that fits in four months
**Question.** In which square of the map do defects escape, and in which square do teams have checks?

**Data.** Public incident reports from 10 organisations, about 100 in all, and the list of checks of 5 teams that agree to take part.

**Method.** Two people classify each incident, without talking: what it was born of, which scope would show it, which moment would catch it. Measure their agreement before using the data. If it is low on one axis, that is a result: the axis is ambiguous.

**Analysis.** Two tables side by side, that of the defects and that of the checks. The interest lies in the squares where one is full and the other empty.

**Threats.** Organisations publish the incidents that look well in the telling. A defect caught in the pipeline never becomes an incident, so the triggered square will look better than it is. And this lesson's classifications may not suit other systems.

# lembrar
## Prevent beforehand or notice quickly: the debate
::: debate Where should the next pound go?
**On one side, before.** A defect stopped in the pipeline hurts nobody. The team behind the Infer tool showed that the warning given at the moment of the change is the one people fix [@distefano2019, p. 3 of the manuscript]. The earlier the better.

**On the other, after.** Netflix's team maintains that a large system is never fully reproduced outside production, and that some failures exist only there [@basiri2016, p. 8 of the PDF]. Whoever spends everything on the pipeline buys a certainty it cannot give.

**When each is right.** The first speaks of defects born of a change that can be read in the code. The second speaks of those born of interaction, load and time. The question that decides is the first of the five: **what are yours born of?** The answer is in the list of last year's incidents, and hardly anyone reads it with that question in mind.
:::

One finding is uncomfortable for both sides. At Google, very few tests ever fail at all, and those that do tend to be close to the code that changed [@memon2017]. Running everything on every change spends nearly all the effort on answers already known. Choosing **which** to trigger on each change is a type this lesson did not name.

## Maintenance engineering got there first
The question "how often should we inspect?" is an old one in factories. Christer and Waller studied, in 1984, the **delay time**: the interval between the moment when a defect can already be noticed and the moment when the machine stops [@christer1984]. If the inspection falls inside that interval, the repair comes before the breakdown. If it does not, the breakdown gives the news.

It is the third question on our list, under another name. A certificate has a long and known delay: the date is known months ahead. A disk that is filling has a delay of days. An access key published by mistake has a delay of minutes.

Gisele Salles used this kind of reasoning in a dissertation at the Federal University of Technology of Paraná, in Brazil, on the brushes of a power station's generators. Inspection forces the machine to stop, and was done every three or four months, from the teams' experience. The work simulates the wear, which varies at random, and looks for the interval that balances the cost of stopping with the risk of not stopping [@salles2020]. Replacing "it has always been every three months" with a sum based on measured wear is a step that few software teams have taken.

## What is still open
::: aberto Can a flaky test be recognised before it is run?
Rafael Soratto, in a dissertation at the same Brazilian university, trained programs to recognise flaky tests by the words in the code, in three languages. Within the same project, the results are good. For failures in an unknown project, the quality is **low** [@soratto2025].

**How to investigate.** Follow new tests from their first day, in projects that were not in the training. **Threat:** a test is only found to be flaky when it fails, and the rare ones look stable for a long time.
:::

::: aberto Which limit warns of slow worsening without shouting at noise?
This lesson's theorem holds for an exact worsening, with no noise. The MongoDB case shows a method that tolerates noise and takes days. Between the two there is a great deal of room.

**How to investigate.** Take real performance series, add slow worsenings of known size and measure, for each rule, the delay and the false alarms. **Threat:** an invented worsening may be more regular than a real one.
:::

::: aberto Does the classification help people choose better?
We did not find, in this search, a study comparing teams that use these axes with teams that do not. What exists are proposals, such as that of Philipp Zech and Irdin Pekaric for research software [@zech2026].

**How to investigate.** Give the same system and the same list of defects to groups with and without the map, and count how many defects the proposed checks would catch. **Threat:** the map may help only by making the group think for longer.
:::

What would change the conclusion? If incidents showed that nearly everything is born of the team's own changes, the pipeline alone would be enough, and half of this lesson would be a luxury.

## To take away
- Start from the defect: what it is born of, where it shows, how long it can wait.
- What rules the delay is the largest gap, and not the number of runs.
- A limit that follows needs a ceiling that does not.
- Add up the limits of the parts. If they do not fit in the promise, the journey needs a rule of its own.
- Every "will happen" asks for a deadline.
- Rehearse plan B at an appointed time. It rots with nobody using it.
- Beside each fixed limit, write the day on which it will be reviewed.
- Ask the guard how many things it looked at in the last hour.
