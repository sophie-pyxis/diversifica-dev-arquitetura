# ideia

## One name hides three questions

Your first pass separates the styles by who is in command. In the literature, the word "style" often bundles three decisions that can be taken separately:

1. **Who decides the next step?** One component or each participant.
2. **Who knows the state of the request?** One record or nobody in particular.
3. **How do they communicate?** A call that waits for the answer, or a message that carries on without waiting.

Megargel, Poskitt and Shankararaman describe choreography as asynchronous message-passing and orchestration as a controller that manages the process synchronously [@megargel2021]. In that description, the third question comes tied to the first. It needn't be. The Durable Functions engine runs orchestrations whose progress sits on disk while a step takes its time, with nobody kept waiting on the line [@burckhardt2021, p. 4]. That is orchestration with asynchronous communication. The clinic in our case uses this combination, because the insurer can take hours. The three authors recognise it too, under another name: they call the design in which a controller publishes and listens to events a hybrid, or choreography with a process engine [@megargel2021, p. 5 of the PDF]. Before you disagree with someone about style, check that they aren't giving another name to the same design.

The survey by Laigner and co-authors explains where the confusion comes from: in the practice that professionals reported, mechanisms with a centre were synchronous and over HTTP, while choreographies were mostly asynchronous and event-based [@laigner2021, p. 5]. The association is a fact about **those companies**, not a law.

::: definicao Orchestration and choreography
In an **orchestration**, there is a component whose memory holds the state of each request and whose decisions determine the next command. In a **choreography**, each participant's decision depends only on what that participant has seen, and the state of the request is a union of memories that nobody joins.
:::

The definition is this lesson's. It uses questions 1 and 2 and leaves 3 open, on purpose.

```svg alt="Two-by-two table: the columns are call that waits and message; the rows are with a centre and with no centre. The cell with a centre and messages is highlighted as the clinic's case" legenda="Two independent decisions produce four designs. Read the row to see who decides and the column to see whether anyone is kept waiting. The yellow highlight is the clinic's choice: there is a centre, and nobody waits on the line."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="167" y="28">call that waits</text><text x="320" y="28">message</text></g><g font-size="16" font-weight="700" fill="#e6edf3"><text x="12" y="88">With a</text><text x="12" y="108">centre</text><text x="12" y="194">No</text><text x="12" y="214">centre</text></g><rect x="92" y="44" width="150" height="92" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><rect x="252" y="44" width="136" height="92" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="3"/><rect x="92" y="150" width="150" height="92" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><rect x="252" y="150" width="136" height="92" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="167" y="84">centre calls</text><text x="167" y="106">and waits</text><text x="320" y="78">centre notes</text><text x="320" y="98">and sleeps</text><text x="320" y="122" fill="#facc15" font-weight="700">the clinic</text><text x="167" y="190">one service</text><text x="167" y="212">calls the next</text><text x="320" y="190">each reacts</text><text x="320" y="212">to events</text></g></svg>
```

## "Choreography" means two nearly opposite things

This is the most expensive mismatch in the vocabulary. For many teams, choreography is the **absence** of a central description: each service listens and publishes. For those who study languages, it is the reverse: a **global description** of who talks to whom.

W3C used the second sense in 2005. The WS-CDL language describes peer-to-peer collaborations by defining, from a global viewpoint, their common observable behaviour, in which ordered message exchanges accomplish a goal [@wscdl2005]. The W3C page still shows it as a Candidate Recommendation, the stage at which implementations are invited. Montesi's thesis goes the same way: a choreography is a program that gives the global view of the messages, and each participant's program is generated from it [@montesi2013, p. 3 and 21 of the PDF].

The difference has practical consequences. In the first sense, nobody can say what the flow is. In the second, the flow is written down, and what doesn't exist is a **component that runs it**. You can have the best of both: no centre at run time, and a single document of the flow, maintained and tested.

| Source | What it calls choreography | Is there a description of the whole? |
|---|---|---|
| Azure, 2026 | Services exchange events with no central controller | Not required |
| Megargel and co-authors, 2021 | Communication by asynchronous messages | Not the criterion |
| WS-CDL, 2005 | A global description of peer-to-peer collaborations | Yes, it is the choreography itself |
| Montesi, 2013 | A global program that yields the local ones | Yes, and it can be executed |

The Azure row comes from the Saga pattern page [@azuresaga], and Megargel's from the section describing the patterns [@megargel2021, p. 3-4 of the PDF]. When a meeting stalls on "orchestrate or choreograph", ask first which of the two senses each person has in mind.

## What practice shows, with a caveat about who answered

Laigner and co-authors asked professionals how they coordinate operations across services. Of 162 answers, 37 ticked orchestration, 24 a saga with a coordinator and 24 a front-facing service that calls the others. Together, that is 52% of the answers. The authors estimate at about 20% those that belong to choreography, after correcting mislabelled replies [@laigner2021, p. 5].

The same paper found the opposite in open source and in the literature: there, event-based flows dominate, and only one of the nine projects analysed used saga-like orchestration [@laigner2021, p. 4]. The explanation hasn't been measured. One hypothesis from this lesson: demonstration projects have no deadline agreed with a customer, and nobody phoning to ask where the request is.

# imagine

## A stadium wave has no deadline, and a ceilidh has one caller

The analogy shows the loss of sight well. In the wave, someone in block 12 doesn't know whether it has died or is still on its way round. It misleads in three places.

**A wave is allowed to fail.** Nobody is harmed if it vanishes. A lost exam belongs to someone. The style with no centre looks light in the analogy because nothing there is obliged to finish.

**The caller is one person, and the coordinator shouldn't be.** If the caller loses their voice, the dance stops. A software coordinator can have several copies reading the same record. What can't have diverging copies is the **record**.

**The caller doesn't dance for the couples.** They call the order, and each couple knows its own steps. When the coordinator starts working out the price of the exam or the insurer's rule, it has begun to dance for the others. That is the leak of rules that the decision in your first pass names as a risk.

# preveja

## Four predictions that tend to come out wrong

I found no study that measures these mistakes of intuition. The list is this lesson's inference, with a reason for each.

**"If there was no error, it moved on."** A stalled choreography raises no exception. The absence of an event becomes information only when someone knew it should arrive.

**"It is late" is an observation.** It looks like a measurement, like a temperature. It is a decision. Here is the exact reason.

::: teorema Delay and loss can't be told apart up to any moment
Suppose the network guarantees no maximum delivery time. For any watcher and any moment $t$, there are two executions, one in which the message was lost and one in which it arrives after $t$, that are identical to the watcher up to $t$.
:::

::: demonstracao
Take an execution in which the message is lost, and let $V$ be everything the watcher has seen up to $t$. Build another that is the same, except that the message is delivered at $t+1$. This is allowed, because there is no maximum delivery time. Up to $t$, no participant received anything different in the two, so all of them acted alike and the watcher saw the same $V$. Any rule that decides on the strength of $V$ gives the same answer in both.
:::

The indistinguishability argument is a classic of distributed systems, and [aula:falhaparcial] deals with the case of a single client. For the choice of style, the consequence is direct: **someone has to choose the deadline**. In orchestration, that choice has somewhere to live. In choreography, it often doesn't.

**"No centre, no coupling."** Nadeem and Malik point out that, in larger choreographed systems, the flow becomes embedded in the code of several services, with assumptions about inputs, outputs and service level agreements that make change harder [@nadeem2022, p. 4]. The coupling doesn't disappear. It moves out of one place's code and into the **format and meaning of the events**.

**"The last event to arrive is the latest."** The challenge in your first pass shows the counterexample. [aula:relogio] explains why even a timestamp doesn't always settle it.

# rodar

## The best deadline balances two regrets

The code in your first pass uses a 30-minute deadline. Where does that number come from? A short deadline fires at answers that were only slow. A long one leaves the patient waiting for an answer that isn't coming.

Let $p$ be the chance that the answer is lost and $R$ the time taken by those that arrive. A false alarm costs $a$. Each minute of delay in noticing a loss costs $b$. With deadline $d$, the expected cost per request is:

$$ K(d) = a\,(1-p)\,\Pr[R > d] + b\,p\,d $$

::: teorema Best deadline with exponential answers
If $R$ has an exponential distribution with mean $m$ and $a(1-p) > b\,p\,m$, the cost $K$ is lowest at

$$ d^* = m \,\ln\!\left(\frac{a\,(1-p)}{b\,p\,m}\right) $$
:::

::: demonstracao
With $\Pr[R>d] = e^{-d/m}$, we have $K'(d) = -\frac{a(1-p)}{m}e^{-d/m} + bp$ and $K''(d) = \frac{a(1-p)}{m^2}e^{-d/m} > 0$. The function is convex, so the point where $K'=0$ is the minimum. Solve $e^{-d/m} = \frac{bpm}{a(1-p)}$. The condition in the statement guarantees that the right-hand side is below 1, and so $d^*>0$.
:::

```python rodar
from math import exp, log

average, loss = 10, 0.02
false_alarm, per_minute = 5, 1


def cost(deadline):
    mistake = false_alarm * (1 - loss) * exp(-deadline / average)
    delay = per_minute * loss * deadline
    return mistake + delay


formula = average * log(false_alarm * (1 - loss) / (per_minute * loss * average))
search = min(range(121), key=cost)
print(f"formula: {formula:.1f} min; search: {search} min")
for deadline in (10, search, 60):
    false = 100 * exp(-deadline / average)
    print(
        f"deadline of {deadline} min: {false:.1f}% of good answers raise an alarm, cost {cost(deadline):.3f}"
    )
```

With the example's invented numbers, the deadline comes to 32 minutes, more than three times the average. Using the average itself as the deadline, a common habit, turns 36.8% of the answers that would have arrived into alarms.

```svg alt="Cost curve by deadline shaped like a valley: high near zero, lowest at 32 minutes and rising slowly up to 80" legenda="The horizontal axis is the deadline in minutes and the vertical axis is the expected cost. To the left of the minimum the curve plunges: cutting too short is expensive. To the right it rises slowly: erring on the long side hurts less."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M44 200H386M44 200V20" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M44 24.1L52 54.5L60 79.2L68 99.2L76 115.2L84 128.1L96 142.7L108 153.0L124 161.8L140 166.8L156 169.2L172 169.9L196 168.8L220 166.2L244 162.9L268 159.1L292 155.1L316 151.0L340 146.8L364 142.5L380 139.6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="172" cy="169.8" r="7" fill="#facc15"/><path d="M172 177V200" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><g font-size="15" fill="#a9b7c6"><text x="44" y="222" text-anchor="middle">0</text><text x="172" y="222" text-anchor="middle" fill="#facc15" font-weight="700">32</text><text x="284" y="222" text-anchor="middle">60</text><text x="386" y="242" text-anchor="end">deadline in minutes</text><text x="54" y="34">cost</text></g><text x="172" y="150" font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle">lowest cost</text></svg>
```

::: limite The real curve has a tail
Partners' answers are rarely exponential. They tend to have a long tail: a few take far longer than the average. The method still works, with $\Pr[R>d]$ measured on your own data instead of the formula. What changes is the result. With a heavy tail, long deadlines buy less certainty. And $p$ and $a$ change over time: an insurer that replaces its system invalidates the deadline without telling you.
:::

Badly chosen deadlines are a studied fault. The TFix+ work separates two kinds in cloud systems: the **misused** timeout and the **missing** timeout. The system repaired 15 of the 16 real faults tested [@he2021, p. 1]. The sample is small and was chosen because it contained that fault, so it shows that the category exists, not how often it occurs.

## The promised deadline has to be shared out, and equal shares waste it

The clinic promises an answer within 3 hours. The request goes through the diary, the insurer and the message, each with its own timing. How long should you give each step before acting?

Let $D$ be the total deadline and $m_i$ the average time of step $i$, with exponential answers. We want to split $D$ into $d_1 + \dots + d_n$ so as to have the lowest expected number of steps that overrun, $\sum_i e^{-d_i/m_i}$.

::: teorema The split that overruns least
If every $d_i$ in the solution is positive, it satisfies, for one constant $\lambda$,

$$ \frac{1}{m_i}\, e^{-d_i/m_i} = \lambda \quad\text{for all } i, \qquad\text{that is,}\qquad d_i = m_i \ln\frac{1}{\lambda\, m_i} $$
:::

::: demonstracao
Each term is convex in $d_i$, and the constraint is linear. So a point at which no small exchange of time between two steps improves the sum is the minimum. Moving a time $\varepsilon$ from step $j$ to step $i$ changes the sum, to first order, by $\varepsilon\left(\frac{1}{m_j}e^{-d_j/m_j} - \frac{1}{m_i}e^{-d_i/m_i}\right)$. That is zero for every pair exactly when the expression $\frac{1}{m_i}e^{-d_i/m_i}$ is the same for all.
:::

```python rodar
from math import exp, log

averages = {"diary": 5, "insurer": 40, "message": 10}
total = 180


def overruns(deadlines):
    return 100 * sum(exp(-deadlines[s] / m) for s, m in averages.items())


def split(total):
    low, high = 1e-12, 1.0
    for _ in range(200):
        rate = (low * high) ** 0.5
        deadlines = {s: max(0, m * log(1 / (rate * m))) for s, m in averages.items()}
        low, high = (rate, high) if sum(deadlines.values()) > total else (low, rate)
    return deadlines


equal = {s: total / len(averages) for s in averages}
proportional = {s: total * m / sum(averages.values()) for s, m in averages.items()}
for name, deadlines in (
    ("equal", equal),
    ("proportional", proportional),
    ("theorem", split(total)),
):
    print(
        f"{name}: {[round(d) for d in deadlines.values()]} -> {overruns(deadlines):.1f} overruns per 100 requests"
    )
```

Equal shares give the insurer, the slow step, only 60 minutes, and nearly all the overruns come from there. Splitting in proportion to the averages is much better. The theorem's split is a little better still, because it notices that quick steps need slack relative to their own average.

```svg alt="Three stacked bars of 180 minutes shared among diary, insurer and message: 60, 60 and 60 with 22.6 overruns; 16, 131 and 33 with 11.4; 25, 113 and 42 with 8.1" legenda="Each bar is the same 180-minute deadline, shared out in one way. The numbers inside are minutes, in the order diary, insurer and message. On the right are the overruns per 100 requests."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><g font-size="16" font-weight="700" fill="#e6edf3"><text x="14" y="26">equal shares</text><text x="14" y="104">proportional to the average</text><text x="14" y="182">by the theorem</text></g><g stroke="#0f1419" stroke-width="2"><rect x="14" y="36" width="100" height="34" fill="#2f5d94"/><rect x="114" y="36" width="100" height="34" fill="#8a6d10"/><rect x="214" y="36" width="100" height="34" fill="#1f7a5a"/><rect x="14" y="114" width="27" height="34" fill="#2f5d94"/><rect x="41" y="114" width="218" height="34" fill="#8a6d10"/><rect x="259" y="114" width="55" height="34" fill="#1f7a5a"/><rect x="14" y="192" width="42" height="34" fill="#2f5d94"/><rect x="56" y="192" width="188" height="34" fill="#8a6d10"/><rect x="244" y="192" width="70" height="34" fill="#1f7a5a"/></g><g font-size="16" font-weight="700" fill="#ffffff" text-anchor="middle"><text x="64" y="59">60</text><text x="164" y="59">60</text><text x="264" y="59">60</text><text x="27.5" y="137">16</text><text x="150" y="137">131</text><text x="286" y="137">33</text><text x="35" y="215">25</text><text x="150" y="215">113</text><text x="279" y="215">42</text></g><g font-size="17" font-weight="700" fill="#facc15" text-anchor="end"><text x="388" y="59">22.6</text><text x="388" y="137">11.4</text><text x="388" y="215">8.1</text></g><text x="388" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">overruns</text></svg>
```

There is an even better way, which exists only when someone holds the whole. Instead of fixing the shares at the start, pass on the **final moment** and recalculate at each step with the time left. If the diary answered in 2 minutes, the remaining 23 go to the insurer. In orchestration, the coordinator does the sum. In choreography, the final moment has to travel inside each event, and every service has to respect it. That is one more agreement in the events' format. The model and proof are this lesson's, and they hold for exponential, independent answers.

## What you pay in messages and in stored state

For $n$ steps, a coordinator exchanges a command and a reply with each participant: $2n$ messages. In a chain of events, each step publishes one: $n$ messages. The sum favours choreography until someone asks for tracking. A watcher that listens to everything also receives the $n$ events, and total deliveries return to $2n$.

Stored state follows Little's law, which you already know. With 3,000 requests a day and an average wait of 6 hours, there are $3000/24 \times 6 = 750$ requests open on average. That is the size of the table the coordinator needs to query, not the millions in the history. An index on "open and past the deadline" is usually enough.

## What has been measured about debugging each style

Nadeem and Malik moved a reference ticket-selling system onto a workflow engine and compared the time taken to debug 22 faults with that of the original study [@nadeem2022, p. 3-4]. I recalculated the averages from their table. I left out the five environment faults, because two of them have no time in the original study: they are listed as failed.

```python rodar
from statistics import mean

interaction = [
    (13.6, 2.4),
    (13.9, 3.6),
    (12.6, 5.2),
    (5.9, 6),
    (12, 5.3),
    (12.2, 4.8),
    (10.6, 6.1),
    (13.9, 4.8),
    (19.3, 8.1),
    (16, 7.6),
]
internal = [(1.8, 0.9), (2.9, 3), (5.9, 4.1), (3.4, 3.9), (0.7, 0.7), (1.6, 1.5), (0.4, 0.5)]
for name, hours in (("between services", interaction), ("inside one service", internal)):
    before, after = mean(a for a, _ in hours), mean(d for _, d in hours)
    print(
        f"{name}: {len(hours)} faults, {before:.1f} h in the original, {after:.1f} h with the engine"
    )
```

The difference lies in faults **between** services. For internal ones there is hardly any. That fits the theory: the engine shows the order and state of the flow, not what is inside each step.

::: limite One person isn't a sample
The study calls its findings preliminary. A single person debugged on the engine, with more than two years' experience, no knowledge of the faults and some training on the tool [@nadeem2022, p. 3]. The original times came from another study. The difference mixes style, tool and person. Read it as a hint of direction, never as "orchestration is 2.4 times faster to debug".
:::

## Four studies measure different things and disagree

Few people have compared the two styles with a stated method. The four pieces of work we read use different measures, and the order of preference changes with the measure.

| Study | What it compared | What it measured | Who came out ahead |
|---|---|---|---|
| Rudrabhatla, 2018 | Sagas that fail at the last service, with 2 to 8 services, 5 runs | Time there and back | Choreography; in one case with many events, orchestration took about 40 times longer |
| Tikir, 2024 | The same ordering system in three versions, 10 runs | Throughput and response | Choreography: 74.6 orders per second against 53.6 |
| Haj Ali, 2021 | Six online shopping scenarios modelled in BPMN | Size and complexity of the model | Choreography: diameter 22 against 49 in the complete flow |
| Nadeem and Malik, 2022 | 22 faults in a reference system | Hours to find the fault | Orchestration, for faults between services |

The figures are in [@rudrabhatla2018, p. 21], [@tikir2024, p. 52-53], [@hajali2021, p. 59-60] and [@nadeem2022, p. 4]. Three readings help you avoid mistakes.

**The 40-fold difference doesn't belong to the style.** As the first study describes it, the coordinator talks through a message broker's queues, while in the choreography the event calls the next service's method directly. There was a single copy of each service [@rudrabhatla2018, p. 20-21]. In the second, both styles use the same message broker, and the difference falls to 39%. Much of the factor of 40 seems to come from the set-up. This comparison is the lesson's.

**Load reverses part of the result.** The same Rudrabhatla multiplied the frequency of events by ten. Response time grew 8.2 times in the choreography and 6.4 times in the orchestration [@rudrabhatla2018, p. 21]. The one that starts faster isn't the one that copes best.

**A smaller model isn't a more understandable system.** Haj Ali concludes that choreography is more modifiable and understandable, but didn't test that with people: the conclusion rests on a published correlation between the size of models and how well they are understood [@hajali2021, p. 61-63]. Nadeem and Malik watched one person debugging and saw the opposite. The two conclusions can stand together. The drawing of each part is smaller in choreography, and the behaviour of the whole is harder to find.

::: debate What is worth measuring
**Rudrabhatla and Tikir** measure speed in milliseconds. For the clinic, which waits hours for the insurer, that decides nothing. **Haj Ali** measures the design before any operation exists. **Nadeem and Malik** measure the work of whoever does the repair, with one person. None measures the delay felt by the person waiting, which is this lesson's criterion. The choice is still one of judgement, with some evidence.
:::

# linhas

## A coordinator that crashes must remember without repeating

Your first pass says that the coordinator records what it is waiting for, since when and until when. There are two ways to do it. The first is the one in the `UPDATE`: one row per request, with the current state. The second stores the **history** and runs the code again over it. Engines such as Durable Functions use the second: they record the workflow's events and, on resuming, run the function from the start, using the recorded results instead of redoing completed tasks [@burckhardt2021, p. 4].

The mechanism fits in a few lines. The program crashes after the second step and resumes first with the same version of the code and then with a new one.

```python rodar
class Crash(Exception):
    pass


class Engine:
    def __init__(self):
        self.history, self.world = [], []

    def run(self, flow, crash_after=None):
        position = 0

        def do(activity):
            nonlocal position
            if position < len(self.history):
                if self.history[position] != activity:
                    raise RuntimeError(
                        f"the history says {self.history[position]}, the code asked for {activity}"
                    )
            else:
                self.world.append(activity)
                self.history.append(activity)
            position += 1
            if position == crash_after:
                raise Crash

        flow(do)


def version_1(do):
    for step in ("book", "approve", "tell"):
        do(step)


def version_2(do):
    for step in ("book", "check details", "approve", "tell"):
        do(step)


for name, new in (("same version", version_1), ("new version", version_2)):
    engine = Engine()
    try:
        engine.run(version_1, crash_after=2)
    except Crash:
        pass
    try:
        engine.run(new)
        print(name, "-> finished; in the world:", engine.world)
    except RuntimeError as error:
        print(name, "-> stopped:", error)
```

With the same version, `book` and `approve` appear only once in the world, although the code went through them twice. With the new version, the engine refuses to continue. That is the safe choice: the alternative would be to hand the "check details" step another activity's answer.

The model hides a difficulty. Here, acting on the world and writing to the history are a single thing. In reality there is a moment between the two, the same one that [aula:saga] crashes at every point. The authors of Durable Functions say plainly that a guarantee of processing exactly once isn't possible in general, because redoing work after a crash may repeat an irrevocable effect on an external service [@burckhardt2021, p. 5].

Li's doctoral thesis, at MIT, makes a harsher criticism. Durable execution engines guarantee **at least once** and ask two things of the programmer: idempotent tasks and deterministic logic. As the thesis reads it, the abstraction leaks, because safety depends on promises the system doesn't check [@li2025, p. 19]. The proposal is to move up a level: atomic steps that receive messages, change state and send others, with no need for determinism [@li2025, p. 15 and 18].

::: exemplo Three lines that break replay
Inside the coordinator's code, avoid reading the current time, drawing a random number and querying a service directly. On replay, all three may answer differently, and the path changes. The way out is to turn each into an activity, so that its result enters the history. The engine's authors give the same advice: encapsulate whatever isn't deterministic in activities [@burckhardt2021, p. 4].
:::

```svg alt="Two history tapes compared: at the top, the recorded one with book and approve; below, what the new version asks for, with check details in second position marked in red" legenda="Compare the tapes position by position. The first matches. At the second, the history holds one activity and the new code asks for another. The engine stops there, because any recorded answer would be wrong."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><g font-size="15" fill="#a9b7c6"><text x="14" y="28">recorded before the crash</text><text x="14" y="132">asked for by the new version</text></g><g stroke-width="2"><rect x="14" y="40" width="112" height="48" rx="8" fill="#16273d" stroke="#6aaeff"/><rect x="138" y="40" width="120" height="48" rx="8" fill="#16273d" stroke="#6aaeff"/><rect x="14" y="144" width="112" height="48" rx="8" fill="#173a30" stroke="#34d399"/><rect x="138" y="144" width="120" height="48" rx="8" fill="#4a2327" stroke="#fb8b8b" stroke-dasharray="6 4"/><rect x="270" y="144" width="116" height="48" rx="8" fill="#17202c" stroke="#64748b"/></g><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="70" y="70">book</text><text x="198" y="70">approve</text><text x="70" y="174">book</text><text x="198" y="165">check</text><text x="198" y="184">details</text><text x="328" y="174">approve</text></g><text x="70" y="216" font-size="15" fill="#34d399" text-anchor="middle">matches</text><text x="198" y="216" font-size="15" fill="#fb8b8b" text-anchor="middle">doesn't match</text></svg>
```

## "Exactly once" holds inside the engine and stops at the door

Vendors and papers use the same phrase for different things. The work on Netherite separates the layers with care.

**Inside the engine.** Each step consumes messages, changes the instance's state and produces new messages, all in one write that behaves like a serialisable transaction. If the write fails, nothing has happened, and the engine tries again. That is why, for internal state, each message appears to be processed only once [@netherite2022, p. 1595-1596].

**At the door.** A call to an external service may go out more than once, because the step can run again before it is committed. The authors call this an unavoidable property of engines that permit external calls, and point to the known ways out: check whether the effect has already happened, or send a unique identifier [@netherite2022, p. 1596].

An earlier version of the same work avoids the phrase and defines a more honest guarantee: if a step fails, those that depend on it are aborted too, and whatever was aborted may have left a mark on the world [@burckhardt2021, p. 2 and 6]. The other foundation is the model's formal semantics. A 2021 paper describes an ideal, fault-free model and proves that execution with crashes and replayed histories is equivalent to it [@burckhardtsem2021]. That proof is what lets you write the flow as if nothing ever crashed.

**Isolation is another question.** Lasting doesn't isolate. Durable Functions offers critical sections, which lock several entities in a fixed global order to avoid deadlock [@netherite2022, p. 1595]. It is the same total order as in the qualifying exercise of [aula:saga]. It reaches only data stored in the engine itself. For the insurer's database, you are still working with sagas and countermeasures.

## The history grows, and the new version can change without warning

Rereading from the start has a cost. With nothing kept in memory, step $k$ rereads $k-1$ events, and a flow of $n$ events reads $n(n-1)/2$ in total. Restarting with a fresh history every $c$ events swaps the quadratic sum for one that grows as $n \cdot c/2$.

```python rodar
def reread(events, restart_every=None):
    total = history = 0
    for _ in range(events):
        total += history
        history += 1
        if history == restart_every:
            history = 0
    return total


for events in (10, 1_000, 20_000):
    print(
        events,
        "events:",
        reread(events),
        "read without restarting,",
        reread(events, 500),
        "restarting every 500",
    )
```

The model is pessimistic: engines keep active flows in memory and reread only after a crash or a pause. Even so, there is a ceiling. Temporal warns from 10,240 events and **terminates** an execution that exceeds 51,200 events or 50 MB; the documentation recommends continuing in a new execution [@temporallimites]. A request that queries the insurer every minute passes 10,000 events within a few days. Prefer to wait for a message or an alarm.

Temporal's documentation also shows a hole in the protection from our experiment. On replay, the engine compares each activity's **type** and identifier, not its arguments or its result [@temporaldef]. If the new version calls the same activity with a different value, there is no error. What has already run keeps the old result, and what remains uses the new value. It is the third way of failing described in the next part: behaviour that changes without warning.

## Not every flow you can draw can be choreographed

Suppose this global design: the diary tells the insurer that it has booked; **then** the till charges the patient. It looks like a two-step choreography. It can't be realised. The till takes no part in the first exchange and has no way of knowing that it happened.

Lanese, Montesi and Zavattaro use the same form of example, with two pairs that share no participant, and call such a choreography **not connected**. Their work repairs it automatically, by adding communications or reducing concurrency [@lanese2013, p. 34-35].

::: teorema When the order of two sends holds by itself
Consider two interactions in sequence: $a$ sends to $b$, then $c$ sends to $d$. With no other messages, no shared clock and no limit on speed, the order of the two sends is guaranteed if and only if $c = a$ or $c = b$.
:::

::: demonstracao
**If** $c=a$, the same participant makes both sends and follows its own order. If $c=b$, it sends only after receiving from $a$, and a message is received only after it was sent.

**Only if.** Suppose $c$ is neither $a$ nor $b$. Before its send, $c$ receives no message at all. What it does doesn't depend on what $a$ has done. Take the execution in which $a$ is delayed as long as necessary and $c$ carries on at its own pace. It is possible, because speed has no limit. In it, $c$ sends first.
:::

```python rodar
from itertools import permutations


def send_orders(exchanges):
    events = [(i, kind) for i in range(len(exchanges)) for kind in ("sends", "receives")]

    def owner(event):
        i, kind = event
        return exchanges[i][0] if kind == "sends" else exchanges[i][1]

    found = set()
    for order in permutations(events):
        when = {event: k for k, event in enumerate(order)}
        delivery = all(when[i, "sends"] < when[i, "receives"] for i in range(len(exchanges)))
        local = all(
            when[a] < when[b]
            for a in events
            for b in events
            if a[0] < b[0] and owner(a) == owner(b)
        )
        if delivery and local:
            found.add(tuple(exchanges[i][2] for i, kind in order if kind == "sends"))
    return sorted(found)


loose = [("diary", "insurer", "booked"), ("till", "patient", "charged")]
linked = [
    ("diary", "insurer", "booked"),
    ("insurer", "till", "approved"),
    ("till", "patient", "charged"),
]
print("loose: ", send_orders(loose))
print("linked:", send_orders(linked))
```

The program lists everything the network allows. In the loose design, charging before booking is possible. The extra message from the insurer to the till rules that order out. The test fits in a review: for each arrow in the drawing, ask **how the sender came to know that it was their turn**. If the answer is "from the drawing", a message is missing.

In orchestration the question doesn't arise, because the coordinator takes part in every exchange. It is a benefit of the centre that is seldom mentioned: by construction, someone always knows the order.

## Whoever chooses must tell everyone who depends on the choice

The condition above deals with sequence. The commonest broken choreography involves a **choice**. The insurer approves or refuses. The diary finds out. The till, which should charge in one case and waive the fee in the other, doesn't.

The theory of **session types** organises this reasoning. A global type describes the whole protocol. **Projection** works out what each participant sees and does. The protocol is **implementable** when the participants, each with only their own part, produce the exchanges described and don't lock up [@listutz2023, p. 1-2]. The program below makes the check for two branches: it removes from each participant what they don't see, and looks for anyone who would have to act differently without having received the information to do so.

```python rodar
def view(role, branch):
    return [exchange for exchange in branch if role in exchange[:2]]


def who_decides(a, b):
    x, y = next((x, y) for x, y in zip(a, b) if x != y)
    return x[0] if x[0] == y[0] else "two senders"


def uninformed(a, b):
    lost = []
    for role in sorted({p for exchange in a + b for p in exchange[:2]}):
        va, vb = view(role, a), view(role, b)
        while va and vb and va[0] == vb[0]:
            va, vb = va[1:], vb[1:]
        following = [v[0] if v else None for v in (va, vb)]
        sends = any(p and p[0] == role for p in following)
        if sends and following[0] != following[1] and role != who_decides(a, b):
            lost.append(role)
    return lost


yes, no = ("insurer", "diary", "yes"), ("insurer", "diary", "no")
charge, waive = ("till", "patient", "charge"), ("till", "patient", "waiver")
cases = {
    "till not told": ([yes, charge], [no, waive]),
    "till told": (
        [yes, ("diary", "till", "charge them"), charge],
        [no, ("diary", "till", "let them off"), waive],
    ),
    "with a deadline": (
        [yes, ("diary", "patient", "booked")],
        [("diary", "insurer", "gave up"), ("diary", "patient", "no slot")],
    ),
}
for name, (a, b) in cases.items():
    print(f"{name}: decided by {who_decides(a, b)}; uninformed: {uninformed(a, b)}")
```

In the first case, the till would have to guess. In the second, one message settles it. The third is the most instructive. When there is a deadline, **two** participants can open different branches: the insurer answers or the diary gives up. Each can act without knowing about the other, which is the race in the next section.

The theory has a name for this border. In a **sender-driven** choice, at each point a single participant decides the branch. The strongest results hold under that condition, and without it implementability is undecidable in general [@liwies2026, p. 5]. What follows is this lesson's inference: every flow with a deadline leaves, on paper, the ground on which automatic checking is complete. Bringing the deadline back means having a single participant turn "arrived" and "expired" into one decision, and that is the coordinator's job.

## One place decides the race between cancel and send

Your first pass settles the race with a conditional `UPDATE`. It is worth seeing why any correct solution has that form. Cancelling and sending are incompatible: only one can be accepted. If two copies of the coordinator could accept commands without consulting a common place, each would see "under review" and accept its own. It is the same indistinguishability argument: to each copy, the world in which the other received nothing looks the same as the world in which it did and hasn't said so yet.

So the decision goes through **one point that orders the commands for that request**. It may be a row in a database, a queue partition keyed by the request or a majority agreement. Orchestration already has that point. In choreography it has to be chosen: some service will own the state "sent or cancelled". Choosing the owner of each exclusive decision is the most forgotten part of a choreographed design.

The deadline joins the same race. "Expired" is a command like the others, sent by the clock. It competes with the insurer's answer that arrives at the last second. The complete table prevents surprises:

| State | "Approved" arrives | "Expired" arrives | "Cancel" arrives |
|---|---|---|---|
| Waiting | Goes to approved | Goes to compensating | Goes to compensating |
| Approved | Ignores it, a repeat | Ignores it, too late | Goes to compensating |
| Compensating | Records it and asks the insurer to undo | Ignores it | Ignores it, a repeat |
| Cancelled | Records it and asks the insurer to undo | Ignores it | Ignores it, a repeat |

The third row is the one that is often missing. The insurer approved after you had given up. On their side, there is an open approval. Ignoring the message leaves a commitment hanging, the same problem as the undo that arrives before the do.

The WS-BPEL language already had the clock as a branch of the flow: a choice between a message arriving and an alarm, with an example deadline of 3 days and 10 hours [@wsbpel2007]. LRA gives the whole action a deadline and warns that cancellation may occur while the method is still running, and that the code must cope with that [@lra2023].

## A table of weights decides less than it seems to

Megargel and co-authors propose choosing by a weighted score. There are six factors: distribution over a wide area network, predictable response time, coupling, reuse, complexity and visibility. Each style gets a score from 1 to 5 per factor, each factor gets a priority from 1 to 5, and the products are added up. If the totals are within 10 points of each other, the suggestion is the hybrid [@megargel2021, p. 5-6 of the PDF]. They apply the method to three known cases and warn that this is a demonstration, with evaluation by industry left for later [@megargel2021, p. 6 of the PDF].

The method has a merit: it makes you write down what matters. It also has a trap, which you can measure. Use four criteria and invented scores, including the deadline, which isn't on their list:

```python rodar
from collections import Counter
from itertools import product

criteria = ["coupling", "chattiness", "visibility", "deadline"]
scores = {"orchestrate": (2, 2, 5, 5), "choreograph": (5, 4, 2, 1)}


def winner(weights):
    points = {name: sum(w * n for w, n in zip(weights, row)) for name, row in scores.items()}
    if points["orchestrate"] == points["choreograph"]:
        return "tie"
    return max(points, key=points.get)


every = list(product(range(1, 6), repeat=len(criteria)))
print("the team's weights (3, 2, 4, 4):", winner((3, 2, 4, 4)))
for name, times in Counter(winner(w) for w in every).most_common():
    print(f"{name}: {times} of {len(every)} combinations of weights")
```

The team argues about weights for an hour, and orchestration was already winning in 453 of the 625 possible combinations. What decided was the table of **scores**, filled in within five minutes. Before arguing about weights, count in how many combinations each option wins. If one wins in nearly all of them, the argument should be about the scores.

Another way out is not to add up at all. A deadline with an owner is a **requirement**, not a point: if nobody can answer for the delay, the option is out, however good it is on the other criteria.

## Whoever keeps the coordinator gets to know about everyone
The sum of weights hides another question, one that often stalls the meeting without being said. A coordinator records where each order stopped. So the area that looks after it starts to see the delays of the others. The scene is composite and fictional, with invented figures.

A fibre broadband provider connects 1,900 homes a month and promises seven days. In 209 cases, the deadline is missed. The order goes through three areas: Sales sells and books the visit, Field runs the cable, Network activates the port. Aurora, the architect, recommends a coordinator, with this lesson's arguments. Nobody disagrees with the technique. The argument starts at "and where does it live?".

| Where the coordinator lives | Argument in favour | What the other areas hear |
|---|---|---|
| In Sales | they are the ones who talk to the customer | "they'll chase our delays and hide their own" |
| In Field | it is where the order spends most time | "they'll change the rule to suit their diary" |
| In a shared group, with one person from each area | no area is another's judge | "one more meeting, and nobody in charge" |
| Nowhere: events and a watcher | each area stays autonomous | "once again, nobody answers to the customer" |

### What each person knows and doesn't say
Perpétua, in Sales, wants the coordinator because hers is the team that hears "it's been twelve days". Edson, in Field, argues for choreography. He talks about coupling and a single point of failure, and the arguments are correct. He also has 60 technicians on the road and remembers the year when a route board turned into a punishment list. Mei, in Network, says nothing. She knows that three districts are short of ports, and that nobody has asked for that number.

Edson's objection is technical **and** it is fear of surveillance. Both parts deserve an answer. Answering only the first gives you a victory on the whiteboard and a coordinator fed with invented times.

### His worry has support in research
Daniel Ravid and colleagues brought together 94 samples on electronic monitoring at work, with 23,461 people. They found no evidence that it improves performance, and they found more stress [@ravid2022, p. 2 and 28-29 of the manuscript]. Attitudes were better when the monitoring was transparent and when the person had some control over it [@ravid2022, p. 31-33 of the manuscript].

The study is about watching **the people who work**. A saga coordinator follows **orders**, and the authors don't discuss it. The separation, though, depends on design choices: if each event carries the technician's name and the time, the record of orders becomes a record of people without a single line of code changing. And the abstract itself is a warning to anyone who promises a gain: "we'll measure it and everyone will run faster" doesn't have that support.

### The decision, and who pays for it
Aurora recommends the shared group, with three conditions written down before it is switched on:

1. The record keeps the **stage** and the time, and not the name of whoever carried it out.
2. The stage counts each area's waiting time, including what it waits for from the others.
3. Using the record to assess someone requires the agreement of all three areas.

The cost shows at once. Changing a rule now needs three signatures, and the first change takes 16 days. Each area gives up a good person. Perpétua hoped to be able to answer customers within a week and will wait a month. And condition 3 has a bad side: if a technician doesn't turn up, the coordinator won't say who it was. Field takes on that conversation, by other means.

::: exercicio Answer out loud, in two minutes
In the meeting, Edson asks: "is this to spy on my people?". Record your answer and listen to it once before you correct it.
:::
::: solucao
One version: "It's a fair question, because the same record could be used for that. What I'm proposing keeps the stage and time of the order, and not the technician's name. It will show when an order is waiting for Field. It will also show when Field is waiting for Sales or for Network, and today that doesn't appear anywhere. I can't promise that nobody will want to use it differently two years from now. So the rule of use is written down, and changing it needs your signature. What else would it have to say for you to trust it?"

**Marking, from 0 to 5.** Accepts that the question has grounds, without irony (1). Says what will be seen **about Field**, instead of promising that nothing will (2). Names the risk that remains and what limits it (1). Ends with a question that could change the design (1). "If you've nothing to hide, you've nothing to fear", and every variation on it, loses a point.
:::

### What the first count showed
After a month, the 209 delays have an address. In 96, the order was waiting for the customer to confirm the date, a stage that belongs to Sales. In 71, it was waiting for a technician. In 42, it was waiting for a network port. Before that, each head of area swore that the problem was next door. The one who had argued hardest for the coordinator ended up with the largest share.

**One step up.** A principal realises that "orchestrate or choreograph" was, in part, "who will be able to call me to account", and puts the rule of use on the same sheet as the design. A director sees what was planted years earlier: the route board that became a punishment didn't affect that year alone. It taught Field to fight, with good technical arguments, anything that showed where the order had stopped.

# quebre

## Silence needs a watcher, and the watcher knows the flow

Phocco Diaz's master's dissertation, at the University of São Paulo, faces the problem of watching without a centre. It proposes monitoring choreographies without interfering with them, using probabilistic service level contracts, and detects breaches by comparing distributions with a one-sided Kolmogorov-Smirnov test [@phocco2013, p. 4 and 78 of the PDF]. The choice is instructive. Instead of asking "is this request late?", it asks "do this service's times still look like the ones agreed?".

The two questions serve different people. The second serves whoever runs the service and notices degradation before disaster. The first serves the patient on the phone, and no statistic answers her. The author notes that the tests were run in a simulator and not compared with other proposals [@phocco2013, p. 78-79 of the PDF].

Notice too what the watcher in your challenge had to know: which events exist, which one is final and how long is too long. That is the flow. Whoever maintains a watched choreography maintains the central knowledge, with one difference: it sits **outside** the path and can go out of date without anything stopping. A new event the watcher doesn't know becomes a "stuck" request that is in fact moving.

## A technical trace is not the state of the request

"We have distributed tracing, so we know where each request is." The sentence mixes two tools. A trace follows one **call** through the services, with an identifier that travels along. W3C's Trace Context recommendation standardises that identifier in HTTP headers [@tracecontext2021]. The state of the request is something else, for three reasons.

**The request sleeps.** An exam that waits six hours generates several short traces, one per message processed. If nobody recorded the exam's number in each, joining them turns into an investigation.

**The trace is a sample.** The paper on Dapper, a system internal to Google, measured that tracing every search request raised average latency by 16.3%, and reports sampling as low as 1 in 1,024 for high-volume services [@dapper2010, p. 7]. For finding a bottleneck, that will do. For finding **the** stalled exam, the chance that it is in the sample is about 0.1%.

**The batch confuses the blame.** The same paper warns that, when several traced requests are processed together, only one appears responsible for the work [@dapper2010, p. 12-13]. Message-based flows process batches all the time.

The difficulty is common. In a survey of 106 practitioners, 45.3% named distributed tracing as a challenge in monitoring microservices [@waseem2021, p. 33]. The way out is to record **business events**, all of them, with the request's number, the time and the step, in a place of their own. The technical trace points to them and doesn't replace them.

## The real process can be discovered from the records

With business events stored, you can turn the question round. Instead of asking whether the system follows the design, ask **which design the system follows**. The field is called process mining. It starts from records with three fields, case, activity and time, and produces models or compares what happened with what was planned [@weisenseel2025, p. 2]. The most common starting point is counting what comes straight after what.

```python rodar
from collections import Counter

events = [
    ("p1", 1, "request"),
    ("p1", 2, "booking"),
    ("p1", 5, "approval"),
    ("p1", 6, "message"),
    ("p2", 1, "request"),
    ("p2", 3, "booking"),
    ("p2", 9, "approval"),
    ("p2", 10, "message"),
    ("p3", 2, "request"),
    ("p3", 4, "booking"),
    ("p3", 5, "message"),
    ("p3", 8, "approval"),
    ("p4", 3, "request"),
    ("p4", 4, "booking"),
]
cases = {}
for case, _, activity in sorted(events, key=lambda e: (e[1], e[0])):
    cases.setdefault(case, []).append(activity)

follows = Counter((a, b) for steps in cases.values() for a, b in zip(steps, steps[1:]))
for (before, after), times in follows.most_common():
    print(f"{before} -> {after}: {times}")
print("last step of each case:", dict(Counter(p[-1] for p in cases.values())))
```

The official design has three arrows. The record shows five. In one case, the patient was told **before** the approval, and nobody had noticed. Another stopped at the booking. Notice what the method doesn't say: whether `p4` is late or began a minute ago. That still calls for a deadline.

```svg alt="Graph with four boxes in a column: request, booking, approval and message. Blue arrows go down with 4, 2 and 2 cases; two dashed pink arrows on the right link booking to message and message to approval with 1 case each" legenda="The process that the record reveals. Blue arrows are in the official design, with the number of cases. The dashed pink ones aren't: one case was told before it was approved."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><g fill="#16273d" stroke="#6aaeff" stroke-width="2"><rect x="40" y="14" width="150" height="46" rx="9"/><rect x="40" y="96" width="150" height="46" rx="9"/><rect x="40" y="178" width="150" height="46" rx="9"/><rect x="40" y="260" width="150" height="46" rx="9"/></g><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="115" y="43">request</text><text x="115" y="125">booking</text><text x="115" y="207">approval</text><text x="115" y="289">message</text></g><g stroke="#6aaeff" stroke-width="2.5"><path d="M115 60V90"/><path d="M115 142V172"/><path d="M115 224V254"/></g><g fill="#6aaeff"><path d="M115 95l-6 -10h12z"/><path d="M115 177l-6 -10h12z"/><path d="M115 259l-6 -10h12z"/></g><g font-size="16" font-weight="700" fill="#6aaeff"><text x="126" y="82">4</text><text x="126" y="164">2</text><text x="126" y="246">2</text></g><g fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 4"><path d="M190 112H330V292H198"/><path d="M190 272H250V206H198"/></g><g fill="#f472b6"><path d="M191 292l11 -6v12z"/><path d="M191 206l11 -6v12z"/></g><g font-size="16" font-weight="700" fill="#f472b6"><text x="340" y="208">1</text><text x="260" y="246">1</text></g></svg>
```

**Without a shared number, the method can't start.** In a choreography, the diary knows the exam by its own code and the insurer uses another. Hernandez-Resendiz, Tello-Leal and Sepúlveda, from Mexico and Chile, tackle the case across organisations. They merge each participant's records using the messages exchanged, and discover the choreography. On four real logs and two artificial ones, average precision for the relationships was 0.86 and recall was 0.89 [@hernandez2024, p. 1]. In plain terms: about one in seven of the relationships found was wrong. For understanding a process, that is an excellent start. For deciding about one request, it won't do. Agreeing on an identifier beforehand costs far less.

Weisenseel and co-authors warn that the field's classic assumptions, one central log with events ordered and grouped by case, stop holding when data is born scattered and arrives as a continuous stream [@weisenseel2025, p. 1-3]. Their focus is sensors. The difficulty of ordering and grouping is the same as in choreographies.

## The clinic's case has been argued with the opposite conclusion

Besson's master's dissertation, also at the University of São Paulo, uses a clinic as its motivating example and concludes the opposite of this lesson. With many calls in parallel and many participants, the orchestrator can become a bottleneck, and choreography would be more suitable [@besson2012, p. 17 of the PDF].

::: debate Clinic: orchestrated or choreographed
**Besson** looks at care on the premises: patients, receptionists, nurses and doctors in one place, with many short interactions. If a message is lost, someone sees the person in the waiting room. Visibility comes from the physical world. **This lesson** looks at booking from a distance, with an outside insurer, hours of waiting and a promised deadline. Nobody sees the stalled request.

The bottleneck argument can be checked with a sum. If each decision by the coordinator takes 5 ms of a database that handles one at a time, the ceiling is 200 decisions a second. A chain with 3,000 requests a day and 8 decisions per request uses 24,000 a day, fewer than one a second on average. Here, the bottleneck doesn't appear. At another scale it may, and the usual way out is to split requests by key before abandoning the centre.

The same author acknowledges that orchestration is simpler to implement and manage, and that developing choreographies, testing included, was not yet a settled practice [@besson2012, p. 5 and 17 of the PDF].
:::

The tests by Štefanko and co-authors point the same way as the sum: with 10,000 orders, LRA's coordination added 22 seconds to a run of almost 9 minutes [@stefanko2019, p. 490]. At the same time, the authors record that the coordinator was a single point of failure in that version [@stefanko2019, p. 488]. Those are two different problems. The first is about **throughput**, and is seldom the coordinator's. The second is about **availability**, and is solved with more than one copy reading the same durable record.

## Changing the flow with requests halfway through

The experiment with the new version stopped with a clear message. In production there are three ways to go wrong, described in a 2026 paper that hasn't been peer reviewed yet [@maraschi2026, p. 2]:

- **The path diverges.** The new code asks for a step that the history doesn't have. The worst case is an engine that doesn't notice and uses another step's result.
- **The recorded data no longer fits.** A field the new code uses didn't exist when the step ran.
- **Behaviour changes with no error.** Replay works, and the rest of the request follows a rule that neither version intended.

The usual ways out are to keep the old version until its requests finish, or to mark in the code from which request the new path applies. The first is costly when the flow lasts weeks, which is the authors' argument for estimating the risk of each request instead of treating them all as dangerous [@maraschi2026, p. 1].

Choreography doesn't escape this. There, the old flow is in the messages already published, and each service changes on its own date. The only difference is that no engine reports the mismatch. Orchestration's loud error becomes odd, scattered behaviour.

## A theorem that fell after five years

In 2012, Basu, Bultan and Ouederni published an automatic test for whether a choreography can be realised by participants that exchange asynchronous messages. The argument reduced a problem with unbounded queues to a short comparison: if behaviour with queues of size one equals synchronous behaviour, then it would be the same for any size [@basu2012, p. 6-7].

Finkel and Lozes showed that the reduction is false, with counterexamples of three participants. The full version came out in 2023, and the first presentation was in 2017. For channels kept separate per pair of participants, they prove that deciding the property is **impossible in general**. It becomes decidable again in restricted cases, such as communication round a ring [@finkel2023, p. 1-2]. When all messages reach one mailbox per participant, the old proof that realisability can be decided loses its support, and in 2023 the authors said they knew of no solution [@finkel2023, p. 24-25].

**The question found good answers afterwards.** The way forward was to change the definition and restrict the choice. Stutz proved in 2023 that implementability with a queue per pair is decidable when the choice is sender-driven, and that a generalisation of it is undecidable [@stutz2023, p. 1]. In the same year, Li and co-authors presented the first projection that is sound, complete and efficient for these protocols: if an implementation exists, it finds it; if not, it shows a counterexample [@listutz2023, p. 1-2]. A later paper pinned down the cost of the problem for finite protocols, which is co-NP-complete [@listutz2024, p. 1].

In February 2026, Li and Wies treated the network as a parameter. For finite protocols with sender-driven choice, the problem is co-NP-complete on five kinds of network, among them the single mailbox per participant [@liwies2026, p. 1-2]. That answers the practical question that Finkel and Lozes left in 2023, with a different definition of realisability: here the requirement is that nobody locks up and the protocol is followed. The text is still a preprint.

Two lessons remain for your project. The first is about method: "I tested with a small queue and it worked" doesn't guarantee behaviour with a large one. The intuition misled experts and got past reviewers. The second is about design: instead of drawing freely and checking afterwards, restrict the drawing to forms that work by construction. Montesi's thesis takes that road, with participants generated from the global description and a proof that they don't lock up waiting for each other [@montesi2013, p. 21-22 of the PDF].

::: limite What the formal proof doesn't cover
The guarantee against locking up is about the order of messages, not about participants that crash or messages that are lost. That reading is this lesson's. Peters, Nestmann and Wagner note that traditional session types don't cover faults, and extend them with lost messages, crashes and the possibility of **suspecting** a participant [@peters2023, p. 1-2]. Even there, suspicion is a hypothesis given to the model, not something it works out. A choreography that is correct by construction still stops in silence if the insurer goes offline. The theory of order and the practice of deadlines complete each other, and neither replaces the other.
:::

# agora

## Exercises, from the basics to a qualifying paper

::: exercicio Separate the three questions
A delivery cooperative has a dashboard that listens to every event and shows where each parcel is. The services react to one another. The dashboard sends no commands. Who decides? Who knows the state? Is it orchestration?

::: solucao
Each service decides its own step. The dashboard knows the state. It isn't orchestration, because the dashboard doesn't determine the next command. It is a choreography with tracking. If tomorrow the dashboard gains a button that resends stalled requests, it starts deciding in case of delay, and the system becomes a hybrid: choreography on the happy path, coordination for the exception. That is a good design, as long as the team knows that the dashboard is now critical.
:::
:::

::: exercicio Work out a deadline
A partner answers in 4 minutes on average, with exponential times. It loses 1% of messages. A false alarm costs 2, and each minute of delay in noticing a loss costs 1. Find the best deadline and the fraction of good answers that raise an alarm.

::: solucao
$d^* = 4 \ln\frac{2 \cdot 0.99}{1 \cdot 0.01 \cdot 4} = 4 \ln 49.5 \approx 15.6$ minutes. The fraction is $e^{-15.6/4} = 1/49.5 \approx 2.0\%$.

Notice that the fraction of false alarms at the optimum is $\frac{bpm}{a(1-p)}$ and doesn't involve the logarithm. If a false alarm becomes ten times dearer, the fraction falls tenfold and the deadline grows by only $4\ln 10 \approx 9.2$ minutes.
:::
:::

::: exercicio Find the missing message
The design says: the warehouse tells the shop that it has picked the item; then the carrier books the collection with the driver. The carrier listens only to the topic "payments approved". Which execution goes wrong, and what is the smallest repair?

::: solucao
The carrier is neither the warehouse nor the shop, and the picking never reaches it. The payment is approved, the carrier books, the driver arrives and the item hasn't been picked. The smallest repair is one message: the carrier also listens to "item picked" and books only with both events. Now it has to **store** whichever arrives first, in either order, and set how long it waits for the second. The message brought a state, and the state brought a deadline.
:::
:::

::: exercicio Predict the replay
A coordinator with a history does: `if hour() < 18: do("phone") else: do("write")`, and then `do("record")`. It crashes at 17:59, after phoning, and comes back at 18:01. What happens with this lesson's engine? And with an engine that doesn't check the activity's name?

::: solucao
On return, the clock leads to `do("write")`, and the history says `phone`. This lesson's engine stops with an error. An engine that doesn't check would return the result of "phone" as if it were that of "write" and carry on. The person would have had the phone call, and the record would say it was a written message. The repair is to make reading the clock a recorded activity: on return, it answers 17:58 and the path is the same.
:::
:::

::: exercicio Change the centre without stopping
You inherit a choreography of five services and want a coordinator, without stopping the system. Propose stages that each deliver value and can be undone.

::: solucao
First, a watcher that only listens: it stores the last event and the deadline of each request, as in the challenge. It already answers "where is it?" and can be switched off with no effect. Second, the watcher starts dealing with **delays only**, resending or calling a person. Third, one service at a time swaps "I react to the previous event" for "I obey the coordinator's command", while still publishing its event for those who only want to know. At each swap, a mark on the request says which rule applies, and old requests finish under the old rule. Stop when deadline and visibility are solved. The second stage may already be enough, and the others may not pay for themselves.
:::
:::

::: exercicio Qualifying level: deadline, race and owner of the decision
A coordinator with two copies reads and writes to a record that accepts writes conditional on a version. Both copies check each request's deadline. The insurer's answers reach either one.

(a) Prove that, if every transition is a write conditional on the version read, at most one of "approved" and "expired" is accepted from "waiting". (b) Show that this doesn't prevent the compensation from being **sent** twice. (c) Give a condition that guarantees a single effect of the compensation and say where it lives.

::: solucao
(a) Both transitions start from the state "waiting" at version $v$. A conditional write is accepted only if the current version is $v$, and changes it to $v+1$. The record handles writes to one request one at a time. The first accepted changes the version. Any other based on $v$ finds a higher version and is refused. So at most one is accepted. Whoever is refused rereads and finds a state that is no longer "waiting".

(b) Copy 1 writes "compensating" and crashes before sending the order, or straight after sending it and before noting that it was sent. Copy 2 reads "compensating" with no mark of sending and has to send, because it doesn't know which of the two cases it is in. In the second case, the order goes out twice. Writing the mark before sending swaps the problem: a crash between the two means the order never goes out.

(c) The order carries a unique key per request and step, and the **participant** stores that key in the same transaction as the effect. The condition lives with whoever performs the action, not with the coordinator, because only there can the effect and its record be a single step. The coordinator's record decides **what** to do. The key at the participant guarantees that it is done once.
:::
:::

## A research plan that fits in a term

**Question.** How much of orchestration's benefit in debugging comes from the centre, and how much from **seeing** the flow?

**Why it matters.** The study by Nadeem and Malik compares a system with an engine and one without. The difference may come from the visual tool, which a choreography could have too.

**Method.** Three versions of the same system: a choreography, a choreography with a watcher and a timeline per request, and an orchestration. Inject the same interaction faults. Each participant debugs different faults in different versions, in random order, so that nobody sees the same fault twice.

**Measure.** Time to locate the cause and proportion of correct diagnoses. Record separately how long each version took to build.

**Threats to validity.** Students aren't professionals. Injected faults are cleaner than real ones. Whoever built the versions may have taken more care over one. Publish the code and the faults before recruiting.

**What it would show.** If the second version comes close to the third, the advice changes: before introducing a centre, invest in visibility.

# lembrar

## The current debate has moved from "which style" to "who guarantees"

Three positions live side by side today.

::: debate Engine, language or platform
**Nadeem and Malik** bet on the workflow engine and compare this moment to the arrival of relational databases, which took data management out of each program's code [@nadeem2022, p. 4]. It is a position paper, and the authors acknowledge technical support for the engine they evaluated [@nadeem2022, p. 5]. That doesn't invalidate the work, but it belongs in the reading. **Li** accepts the diagnosis and rejects the form: the engine passes the duty of determinism and idempotency on to people [@li2025, p. 19]. **Montesi** and the line of global choreographies want the guarantees in the language, with no centre at run time [@montesi2013, p. 21 of the PDF].

Each is right on its own ground. The engine suits varied participants and flows that last days. Li's proposal needs the pieces to run in an environment that honours the thesis's model. The global language needs every participant to be generated from one source, which is hard with an outside insurer. This assessment is the lesson's.
:::

## Open problems, and how to approach each

::: aberto Checking protocols in which the deadline competes with the answer
**Question.** Which protocols with a choice between two senders, such as "answers or expires", still admit automatic checking? Without sender-driven choice, the general case is undecidable [@liwies2026, p. 5]. Di Giusto, Lozes and Urso lift the restriction and decide realisability when the protocol comes with its complement, the description of what is forbidden [@digiusto2025, p. 1].
**Method.** Gather real protocols with deadlines, describe what is allowed and what is forbidden, and measure for how many the complement can be obtained without much effort.
**Data.** Business rules with deadlines, written by those who operate them.
**Threat.** Choosing only the protocols that fit the theory.
**What would change the conclusion.** A decidable class that included the pattern "wait for the answer until the deadline" without requiring a single decider.
:::

::: aberto Updating long flows without holding on to versions
**Question.** Can you know, before publishing, which open requests can continue on the new version? Maraschi and Collina propose a risk model that uses the difference between versions and the histories already recorded [@maraschi2026, p. 1].
**Method.** Apply the model to past changes in a system whose outcome is known, and compare the prediction with what happened.
**Data.** Histories and old versions of the code, stored together. Few teams have them.
**Threat.** Changes that went badly wrong were reverted quickly and leave little record.
**What would change the conclusion.** An independent study with real failures. The authors sign on behalf of a company, Platformatic, not a university, and the text hasn't been peer reviewed yet.
:::

::: aberto Discovering processes from scattered, continuous records
**Question.** Can you discover and watch the flow without gathering every record in one place? Weisenseel and co-authors propose an agenda for this, treating infrastructure, data and people together [@weisenseel2025, p. 1].
**Method.** Inject known deviations into a choreography and measure how many each approach finds, and how quickly.
**Data.** Business events from several services, with clocks that drift apart, the subject of [aula:relogio].
**Threat.** Artificial records are too clean.
**What would change the conclusion.** A distributed method that lost little compared with a central one and revealed less personal data.
:::

## What to take into a design review

- Ask in which sense the word choreography is being used. Ask for the written flow in both cases.
- For each arrow, ask how the sender knew that it was their turn.
- For each choice, ask who needs to know about it and which message tells them.
- For each exclusive decision, ask for the name of its single owner.
- Ask for the record of business events, with a request number shared by every service.
- Ask for the deadline's sum: chance of loss, cost of a false alarm and cost of delay.
- Ask what happens to open requests at the next change to the flow.
- Count in how many combinations of weights the preferred option wins, before arguing about the weights.
