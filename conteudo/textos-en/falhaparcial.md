# ideia
## "Unknown" is a property of the observer
The payment service knows whether it took the money. It is the app that doesn't. So the unknown state does not describe the payment: it describes the relation between the payment and whoever is asking about it. Halpern and Moses gave this idea a form you can calculate with. They model a system as the set of all its possible executions. At each instant a participant has a **view**: what it has sent, received and measured so far [@halpern1990].

::: definicao Knowing and not knowing
A participant $i$ **knows** the fact $\varphi$ in an execution $r$, at time $t$, when $\varphi$ is true in every execution and at every time in which $i$ would have exactly the view it has at $(r,t)$. The result of an operation is **unknown** to $i$ when there are two possible executions with the same view for $i$: in one the operation took effect, in the other it did not.
:::

The definition explains why looking harder does not help. If both executions produce the same view, any deterministic program running on the app's side does the same thing in both. There are only two ways out: receive new information that separates the executions, or act in a way that is right in either of them. The rest of the lesson is about how to do each.

```svg alt="Two executions side by side: in the first the request is lost and the balance stays at 100; in the second the reply is lost and the balance falls to 70; below, a single box shows the same app view in both" legenda="The two executions are different worlds for the service and a single world for the app. Read from top to bottom: what happened, then what the app can see."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="10" y="12" width="184" height="140" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="206" y="12" width="184" height="140" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="102" y="38" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Execution 1</text><text x="298" y="38" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Execution 2</text><path d="M30 78H88" stroke="#6aaeff" stroke-width="3"/><path d="M94 68L112 88M112 68L94 88" stroke="#fb8b8b" stroke-width="4"/><text x="102" y="122" font-size="16" fill="#e6edf3" text-anchor="middle">request lost</text><text x="102" y="142" font-size="15" fill="#a9b7c6" text-anchor="middle">balance 100</text><path d="M226 66H366" stroke="#6aaeff" stroke-width="3"/><path d="M366 66L356 60V72Z" fill="#6aaeff"/><path d="M366 92H312" stroke="#34d399" stroke-width="3"/><path d="M288 82L306 102M306 82L288 102" stroke="#fb8b8b" stroke-width="4"/><text x="298" y="124" font-size="16" fill="#e6edf3" text-anchor="middle">reply lost</text><text x="298" y="143" font-size="15" fill="#a9b7c6" text-anchor="middle">balance 70</text><path d="M102 156L170 190M298 156L230 190" stroke="#94a3b8" stroke-width="2"/><rect x="60" y="192" width="280" height="64" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="218" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">the app's view</text><text x="200" y="242" font-size="16" fill="#e6edf3" text-anchor="middle">I sent, I waited, nothing came</text></svg>
```

## The failure is partial because one side survives to ask the question
In an ordinary function call, the caller and the callee live in the same process. If the machine goes down, both go down, and nobody is left in doubt. Bruce Nelson made this observation in the thesis that organised the study of remote procedure calls: in a local call both sides are swept away together by a crash; in a remote one, one of them usually keeps running [@nelson1981, p. 25]. It is this survivor who has to decide without knowing.

Waldo and his co-authors carried the observation over to interface design. For them, latency and memory access also separate the local from the distributed, but partial failure and concurrency are of another nature: they force the program to deal with **indeterminacy**. An interface that hides this does not remove the indeterminacy. It only takes away the place where a programmer could have handled it [@waldo1997].

It is worth separating the subject of this lesson from three neighbours:

- **Definite failure.** The service replied "insufficient funds". That is a known result. Repeating changes nothing.
- **Partial failure of a process.** Lou, Huang and Smith use the same name for something else: a program that is still alive but has one of its functions broken [@lou2020]. It is one of the causes of the silence, not the silence itself.
- **Grey failure.** Huang and others describe degraded components that one observer notices and another does not. They call this differential observability: the detector says all is well while the client suffers [@huang2017].

## Four promises a call can make
The literature on remote calls classified what can be guaranteed about the number of executions. The names are still in use, not always in their original sense.

| Promise | What the caller learns | Price |
|---|---|---|
| At most once | With a reply, it ran once. Without one, zero or one | The server has to remember what it has served |
| At least once | With a reply, it ran one or more times | The operation has to tolerate repetition |
| Last of many | The result that arrived is that of the last run | Old runs may still be going, orphaned |
| Exactly once | It ran once, with a reply | Holds only under assumptions about crashes and durable memory |

Nelson shows that "exactly once" describes a local call only while nothing crashes. With crashes, even the local call becomes something else, which he calls last-one: the program restarts, repeats and ends up with the effects of the final pass, without erasing those of the earlier ones [@nelson1981, p. 25]. The third row comes from Butler Lampson, and Nelson points to its weak spot: with three machines in a chain, an orphaned call that is still running can interfere with the new one [@nelson1981, pp. 43-45].

## Each delivered message buys one step of knowledge
Halpern and Moses arrange the knowledge of a group in steps: somebody knows, everybody knows, everybody knows that everybody knows, and so on up to common knowledge, which demands every step at once [@halpern1990]. Applied to a payment, the ladder shows what each message allows you to do. The table belongs to this lesson.

| Message that arrived | What is now known | What this permits |
|---|---|---|
| Request | The service knows what was asked | Execute |
| Reply | The app knows it was executed | Show "paid" |
| Acknowledgement of the reply | The service knows that the app knows | Delete the key's record |
| Confirmation of the acknowledgement | The app knows that the service knows that it knows | Nothing useful for the payment |

The design does not need the top of the ladder. It has to stop at the step that the next action requires. Showing "paid" needs the second. Deleting the record safely needs the third, and that is why clearing out keys is harder than it looks: it requires a message that almost no payment interface provides for.

::: debate Hide the network or show it
Birrell and Nelson wanted a remote call to look as much as possible like a local one. For that reason their system **had no timeout**: as long as the other machine kept answering probes, the caller waited indefinitely, because local calls have no timeout either [@birrell1984, p. 43]. Waldo and his co-authors argue the opposite: treating a remote object as a local one produces fragile systems, and the difference should show in the interface [@waldo1997].

Each side is right under different conditions. Birrell and Nelson's system served mostly a local research network with light load, and the authors say that this environment shaped the design [@birrell1984, pp. 40-41]. There, an endless wait was rare and a person could abort it. In a payment with somebody looking at the screen, waiting without limit is already a wrong answer. This conclusion belongs to the lesson: the deadline does not create the uncertainty, it only decides **when** the uncertainty stops being a wait and becomes a state the program has to handle.
:::

# imagine
## What the note on the door hides
The analogy is right about the main point: the silence is the same in both cases, and asking "have they been watered?" beats asking for more watering. It misleads in three ways.

- The neighbour is a reliable witness of her own past. A server that crashed may have lost the memory of what it did.
- A lost note does not reappear. On a network, a message given up for lost can arrive after your question, and the plant is watered right after the answer "not yet".
- Watering twice does small, visible damage. A double debit only shows up when somebody complains.

The second point is what defeats the most intuitive solution, and the section on how the code works inside shows the exact sequence.

# preveja
## The guess "no reply, so it did not happen" has a probability you can work out
Suppose that each request is lost with probability $p$ and each reply with probability $q$, independently. Whoever sees silence is in one of two cases: request lost, with probability $p$, or request executed and reply lost, with probability $(1-p)q$. By Bayes' rule:

$$ \Pr[\text{executed} \mid \text{silence}] = \frac{(1-p)\,q}{p + (1-p)\,q} $$

With $p=q=0.01$ the result is 0.4975. The silence tells you almost nothing: it is a coin toss. With $p=0.001$ and $q=0.02$ it becomes 0.9523. In almost every silence, the money left the account.

The second scenario deserves attention because it is plausible. The reply is only produced after the work, so everything that goes wrong during or after the execution (a slow database, a process that crashes before replying, a deadline that is too short) pushes $q$ up without touching $p$. This reading is the lesson's, not a study's. For your own service, the proportion can be measured: among the operations that ended without a reply, count how many the server recorded as executed.

```svg alt="Chart: on the horizontal axis, how many times more common the loss of a reply is than the loss of a request, from a tenth to ten; on the vertical axis, the chance that the payment happened, which rises from 9 per cent to 91 per cent and passes 50 per cent when both losses are equal" legenda="Chance that the payment happened, given the silence, for small losses. The horizontal axis is q divided by p, on a logarithmic scale. The yellow dot marks equal losses."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M60 30V210H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 120H380" stroke="#334155" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M60 193.6L100 183.3L140 166.8L180 144.9L220 120L260 95.1L300 73.2L340 56.7L380 46.4" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="220" cy="120" r="7" fill="#facc15"/><text x="52" y="126" font-size="15" fill="#e6edf3" text-anchor="end">50%</text><text x="52" y="198" font-size="15" fill="#e6edf3" text-anchor="end">9%</text><text x="52" y="52" font-size="15" fill="#e6edf3" text-anchor="end">91%</text><text x="60" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">1/10</text><text x="220" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">equal</text><text x="372" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><text x="220" y="257" font-size="15" fill="#a9b7c6" text-anchor="middle">reply loss ÷ request loss</text><text x="70" y="26" font-size="15" fill="#a9b7c6">chance it was paid</text></svg>
```

## The longer the silence lasts, the less likely it is slowness
The previous sum ignores time. Let us bring it in. Let $\pi$ be the probability that the reply never arrives, for whatever reason, and $S(t)$ the probability that a reply which will come takes longer than $t$. After $t$ seconds of silence:

$$ \Pr[\text{never comes} \mid \text{silence until } t] = \frac{\pi}{\pi + (1-\pi)\,S(t)} $$

Take $\pi=0.001$ and exponential response times with a mean of 0.2 seconds (invented numbers). After half a second, the chance that the reply never comes is 1.2%. After 1 second, 13%. After 1.5 seconds, 64%. After 2, 96%. The belief flips within a short interval, and before it the deadline accuses almost only the innocent.

The flip depends on the **tail** of the distribution, not on the mean. If slow replies are more common than the exponential predicts, $S(t)$ falls slowly and the same second of silence says much less. That is why there is no good deadline copied from another service.

## The mistakes experienced teams make follow a pattern
Four studies of real defects, all in open source systems, help to predict where intuition fails.

| Study | Sample | What matters here |
|---|---|---|
| Yuan and others [@yuan2014] | 198 failures reported by users, 5 systems | 92% of the catastrophic failures came from mishandling an error the program had already signalled |
| Alquraan and others [@alquraan2018] | 136 failures linked to network partitions, 25 systems | 88% can happen by isolating a single node |
| Dai and others [@dai2018] | 156 timeout bugs, 11 systems | 60% produce no error message; 12% produce a misleading one |
| Stoica and others [@stoica2024] | 70 retry bugs, 8 Java applications | The causes split almost evenly between whether, when and how to retry |

The first number speaks directly to this lesson: the `TimeoutError` arrived, the code caught it, and what came next was wrong. The case closest to ours is in Alquraan and others. In Elasticsearch, a replica forwards a write to the primary. The primary stores it, but the acknowledgement is lost. The replica concludes that it failed and returns an error to the client. The next read shows the value that "failed", and if the client repeats, the operation is executed twice [@alquraan2018, p. 57].

# rodar
## Retrying without a key has a price that depends only on the way back
How many times does the payment happen if the app retries with a new key until it gets a reply? Let $E$ be the expected number of executions. An attempt reaches the server with probability $1-p$. After it, the app stops only if the reply arrives too, which happens with probability $(1-p)(1-q)$. The expected number of attempts is $1/((1-p)(1-q))$, and each one executes with probability $1-p$. So:

$$ E = \frac{1-p}{(1-p)(1-q)} = \frac{1}{1-q} $$

The loss of requests drops out of the sum. It costs time, but it does not duplicate. Every duplicate is born from a lost reply. With $q=0.01$, that is about 1.01 executions per payment: one extra effect for every 99 payments.

::: experimento Check the formula by random draws
Run it and change $p$. The result hardly moves. Then change $q$. The seed is fixed, so that your output matches the one here.

```python rodar
import random


def executions(p, q, draw):
    done = 0
    while True:
        if draw.random() < p:
            continue
        done += 1
        if draw.random() >= q:
            return done


draw = random.Random(7)
for p, q in ((0.01, 0.10), (0.40, 0.10), (0.01, 0.30)):
    mean = sum(executions(p, q, draw) for _ in range(100_000)) / 100_000
    print(f"p={p:.2f} q={q:.2f}: simulated {mean:.2f}, formula {1 / (1 - q):.2f}")
```
:::

The model assumes independent losses, which is optimistic. In a real outage replies are lost in a run, for minutes on end. The average hides the worst day: all of the month's duplicates may fall within the same ten minutes, on the same people.

## The deadline trades waiting for doubt
A short deadline turns slow replies into silence. If the deadline equals the 99.9th percentile of response time, one healthy call in a thousand becomes an unknown state. The guidance published by Amazon starts right there: choose the acceptable rate of false timeouts, for example 0.1%, and read off the matching percentile [@brooker2019].

Work out the volume. In a service with 10 million payments a day (an invented number), 0.1% is 10,000 unknown states a day **with no failure at all**. Whoever treats the unknown as a rare exception, with an alert for a person to resolve, has signed up for 10,000 alerts a day. Handling has to be automatic and cheap, because the case is routine.

The other extreme is on record too. In one of the bugs studied by Dai and others, the default client timeout in HBase was the largest 32-bit integer, in milliseconds. When the server failed, the client hung for about 24 days [@dai2018, p. 4].

## The best moment to ask comes out of a derivative
Waiting costs: a person standing still, a connection held. Asking costs too: one more call, perhaps for nothing. When is it worth trading one for the other?

::: teorema Ask when the chance of the reply arriving now becomes small
Let $T$ be the time until the reply, with density $f$, $S(t)=\Pr[T>t]$ and arrival rate $h(t)=f(t)/S(t)$. Each second of waiting costs $w$ and each query costs $k$. If $h$ is decreasing and crosses the value $w/k$ at time $t^*$, the expected cost of waiting until $t$ and then querying is lowest at $t=t^*$.
:::

::: demonstracao
The wait lasts for the smaller of $T$ and $t$, whose mean is $\int_0^t S(u)\,du$. The query happens if $T>t$. The expected cost is
$$ C(t) = w\int_0^t S(u)\,du + k\,S(t) $$
Since the derivative of $S$ is $-f$, we have $C'(t) = w\,S(t) - k\,f(t) = S(t)\,\bigl(w - k\,h(t)\bigr)$. Its sign is that of $w/k - h(t)$: negative while $h(t) > w/k$ and positive afterwards. The cost falls until $t^*$ and then rises. ∎
:::

The rate $h(t)$ answers the question of whoever is waiting: given that it has not arrived so far, what is the chance of it arriving in the next instant? For a heavy tail of the Pareto kind, $h(t)=\alpha/t$, and the best moment is $t^*=\alpha k/w$. With $\alpha=1.5$ and a query that costs the same as 2 seconds of waiting, ask at 3 seconds. For exponential times, $h$ is constant and the theorem gives no moment. But include the chance $\pi$ that the reply never comes: the rate then falls to zero, and a finite moment exists again.

The result is about **querying**, which is safe. It does not license retrying without a key or declaring failure at time $t^*$.

## Pending items are a queue, and their age warns you before their number
By Little's law, the average number of pending items is the arrival rate times the time to resolve each one. Ten thousand a day, resolved in 30 seconds, give an average of 3.5 open items. If the process that resolves them stops for 6 hours, there will be 2,500, all of them silent, because each screen shows its own as normal.

That is why the useful alert is the **age of the oldest pending item**. It grows by one second per second as soon as the process stops, whether traffic is high or low. The count only draws attention much later, and on a quiet day it may not do so at all.

# linhas
## No finite exchange of confirmations removes the doubt on both sides
A recurring idea is to confirm the confirmation. Jim Gray used the paradox of the two generals to show that this never ends: two armies win only if they attack together, and they can communicate only through messengers who may get lost [@gray1978]. Halpern and Moses proved a stronger version, in terms of common knowledge: in a system where communication is not guaranteed, nothing becomes common knowledge because of messages [@halpern1990]. The proof below was written for this lesson and follows the same idea.

::: teorema There is no last message
Two participants run a deterministic protocol over a channel that may lose any message. Suppose that (a) in every execution both decide, and decide the same; (b) if no message is delivered, both decide not to act. Then both decide not to act in **every** execution.
:::

::: demonstracao
By induction on the number $k$ of messages delivered before both have decided.

**Base.** With $k=0$, assumption (b) gives the conclusion.

**Step.** Suppose the claim holds for executions with fewer than $k$ deliveries, and let $r$ be an execution with $k \ge 1$. Call the last delivered message $m$, its receiver $X$ and the other participant $Y$. Build $r'$ equal to $r$ until right before the delivery of $m$. From then on, in $r'$, the message $m$ and all later ones are lost. The channel allows this.

Compare the view of $Y$. In $r$, after $m$, nothing else is delivered, because $m$ is the last. In $r'$, nothing else is delivered either. Before $m$, the executions are identical. So $Y$ has the same view in both and, since the protocol is deterministic, decides the same. Execution $r'$ has fewer than $k$ deliveries, so in it $Y$ decides not to act. Hence $Y$ decides not to act in $r$ too, and by (a) $X$ does the same. ∎
:::

The result seems to condemn any payment, and it matters to see why it doesn't. The theorem demands a decision that is **joint and final on both sides**. A payment asks for less. The truth lives in one place, the service's record, and the app can stay in "pending" for as long as it needs, until it learns what has already been decided there. We swapped "both agree now" for "one decides and the other finds out later". That is why the pending state appears on the app's screen: it is not a patch, it is what makes the problem solvable.

## A server without durable memory cannot promise once only
The idempotency key only works if the server remembers it. The next result shows that this memory has to survive the crash **and** be born together with the effect.

::: teorema The gap between the effect and the record
Consider a deterministic server that produces an external effect when it receives a request and that, on crashing, loses everything it knew about it. No retry protocol guarantees both that (a) the effect never happens twice and (b) if the client persists and the failures stop, the effect happens.
:::

::: demonstracao
Consider two executions. In execution A, the server receives the request, produces the effect and crashes before replying. In execution B, the server crashes right before producing the effect. In both, the client sees silence, and the server returns to the same initial state. From then on the failures stop and the client persists. Since client and server have the same state in both executions and receive the same messages, they do the same things. If at some point the server produces the effect, execution A ends with two effects and breaks (a). If it never does, execution B ends with zero and breaks (b). ∎
:::

Fekete, Lynch, Mansour and Spinelli proved a deeper result for the communication layer: no reliable delivery protocol tolerates crashes that erase the memory of the stations, even when little is demanded of it and the channel only loses messages, without duplicating or reordering them [@fekete1993]. The authors list what real systems do about this: accept rare errors, keep something like an incarnation number on disk, or assume a maximum lifetime for messages [@fekete1993, p. 1090]. All three ways out reappear below, under other names.

The proof points to the remedy. The server has to tell A from B after the crash. For that, effect and record must change in a single indivisible step. If the effect is a debit in the database itself, a transaction solves it. If the effect is external (sending an email, opening a turnstile), the gap stays open, and the only defence is for the external system to recognise the key as well. The lesson on the dual write problem deals with that case.

## The result of Fischer, Lynch and Paterson is not about lost messages
This citation is often used to justify any difficulty with timeouts. It pays to read what the paper assumes. In its model, **messages are delivered correctly and exactly once** [@fischer1985, p. 375]. What is missing is a time limit: there is no clock, a message may take any finite period, and no process can tell another that has died from one that is very slow. Under those conditions, no deterministic consensus protocol is guaranteed to finish if a single process may stop.

The proof uses the same tool we used here. In the central step, the authors consider an execution in which a certain process $p$ takes no steps. The others have to decide, because $p$ may have died. But $p$ may only be slow, and the step it has not yet taken would change the decision [@fischer1985, pp. 378-379]. The silence of $p$ admits two stories.

The authors themselves warn that this does not rule out solutions in practice, and call for more refined models [@fischer1985, p. 381]. Two routes became classic:

- **Partial synchrony.** Dwork, Lynch and Stockmeyer assume that a delay limit exists, but it is unknown, or it only starts to hold after an instant nobody knows. Their methodological point applies to your service: separate **safety** (nothing wrong happens, whatever the delay) from **progress** (something finishes, when the network behaves) [@dwork1988, p. 290].
- **Detectors that make mistakes.** Chandra and Toueg accept that the detector may suspect someone who is alive and later change its mind. They ask it for two abstract properties: completeness, which is to end up suspecting whoever crashed, and accuracy, which limits the mistakes [@chandra1996]. Lívia Sampaio's master's dissertation, at the Federal University of Paraíba in Brazil, is a good route for readers of Portuguese: it summarises the impossibility result with two processors and uses these detectors to simplify fault-tolerant services [@sampaio2000, pp. 74-77].

An expired deadline is a detector of this second family. It suspects, and it can be wrong. The design rule that follows: **the correctness of the payment cannot depend on the deadline being right**. The deadline decides when to ask again. What decides whether there was a payment is the record.

## Closing works because a single place decides, and decides once
The challenge in this lesson creates the function `close`. Here is the argument that it is correct, with the assumptions in plain sight.

::: definicao Decide-once register
For each key there is a slot that starts empty. The only write operation is "store this value if the slot is empty and return what is stored", executed indivisibly and durably. The possible values are `paid` and `cancelled`. The debit happens in the same transaction that stores `paid`.
:::

::: teorema Correctness of paying and closing
With a decide-once register that never forgets, under any order of delivery, with losses, delays, repeats and crashes: (1) there is at most one debit per key; (2) every reply that reaches the app states the final value; (3) if the app receives `cancelled`, no debit will ever happen later with that key; (4) if the failures stop and the app persists, it ends up knowing the result.
:::

::: demonstracao
The slot leaves the empty state at most once, because the only write requires it to be empty. The debit goes with the storing of `paid`, so it happens at most once, which proves (1). Every reply is the content of the slot after the operation, no longer empty, and that content never changes again, which proves (2). If the reply is `cancelled`, the slot will never be `paid`, and there is no debit without that write, which proves (3). For (4), when the failures stop, some repeat of `close` and its reply are delivered, and by (2) the content is final. ∎
:::

Notice what is absent from the statement: no deadline, no clock, no assumption about speed. Safety always holds. Only item (4) needs the network to come back. It is the separation made by Dwork, Lynch and Stockmeyer applied to a payment.

In a relational database, the indivisible operation is an insert with a unique key. The example runs on DuckDB, with one connection. In production, with simultaneous requests, the guarantee comes from the uniqueness constraint and the isolation of the database in use, and has to be tested there.

```sql rodar
create table decision (key text primary key, value text not null);
insert into decision values ('k-1', 'cancelled') on conflict do nothing;
insert into decision values ('k-1', 'paid') on conflict do nothing;
insert into decision values ('k-2', 'paid') on conflict do nothing;
insert into decision values ('k-2', 'cancelled') on conflict do nothing;
select key, value from decision order by key;
```

Pix, the Brazilian instant payment system, uses the same structure on a national scale. On the main channel, an order that is not settled within 40 seconds is rejected. The central bank's manual adds the decisive detail: once the settlement system has received the order, the rejection is **always carried out by that system** and communicated to the participants [@bcb2025, p. 3]. No bank concludes alone, by its own clock, that the payment is dead. There is a deadline, but what turns the deadline into a fact is the same place that could have settled.

## Testing every possible order is cheap for a small case
Proofs convince you about the model. To find the flaw in a rule, it helps to enumerate every sequence of delivery, loss and timeout. The program below does this for one request and a single reaction to the deadline. It looks for two flaws: more than one debit, and an app that claims "not paid" when there was a debit.

```python rodar
from collections import deque


def server(kind, key, record):
    r = dict(record)
    if kind == "query":
        return record, 0, r.get(key, "not found")
    new = "paid" if kind == "pay" else "cancelled"
    effect = int(key not in r and new == "paid")
    r.setdefault(key, new)
    return tuple(sorted(r.items())), effect, r[key]


def neighbours(state, rule):
    network, record, effects, app = state
    for i, m in enumerate(network):
        rest = network[:i] + network[i + 1 :]
        yield rest, record, effects, app
        if m[0] == "reply":
            claim = app if app.startswith("says") else "says " + m[1]
            yield rest, record, effects, claim
        else:
            rec, e, value = server(*m, record)
            yield tuple(sorted(rest + (("reply", value),))), rec, effects + e, app
    if app == "wait 1":
        yield tuple(sorted(network + (rule["then"],))), record, effects, "wait 2"
    if rule.get("forgets") and record:
        yield network, (), effects, app


def explore(rule):
    start = ((("pay", "k1"),), (), 0, "wait 1")
    seen, queue = {start}, deque([start])
    while queue:
        for v in neighbours(queue.popleft(), rule):
            if v not in seen:
                seen.add(v)
                queue.append(v)
    double = any(e > 1 for _, _, e, _ in seen)
    misled = any(e and app in ("says not found", "says cancelled") for _, _, e, app in seen)
    return len(seen), double, misled


rules = {
    "retry with a new key": {"then": ("pay", "k2")},
    "retry with the same key": {"then": ("pay", "k1")},
    "same key, server forgets": {"then": ("pay", "k1"), "forgets": True},
    "query and believe": {"then": ("query", "k1")},
    "close": {"then": ("close", "k1")},
}
for name, rule in rules.items():
    states, double, misled = explore(rule)
    print(f"{name}: {states} states, double debit {double}, app misled {misled}")
```

Three lines of the output deserve slow reading. "Query and believe" misleads the app: the query arrives before the delayed request, answers "not found", and the debit happens afterwards. "Same key, server forgets" goes back to duplicating: the right key is worth nothing if the record was deleted too soon. "Close" passes both checks. The model has one request and one reaction. The flaws it finds are certain, but the absence of a flaw here does not replace the proof.

## How long to keep the key
Keeping it for ever is correct and expensive. With 500 payments a second and 200 bytes per record (invented numbers), one day takes up 8.64 GB. The useful question is what the shortest safe period is.

::: lema Minimum retention period
Suppose that the client repeats a key only until $H$ seconds after the first send, and that no message stays more than $D$ seconds in the network. If the server keeps each record for $V \ge H + D$ seconds, a record is never deleted before the last copy arrives. If $V < H + D$, there is an execution with a double effect.
:::

::: demonstracao
Measure time from the first send. The record is born at time 0 or later, so it is only deleted at $V$ or later. The last copy leaves by $H$ and arrives by $H+D \le V$. This proves the first part. For the second, let the first send arrive at once, with the record deleted at $V$, and let the repeat sent at $H$ take $D$. It arrives at $H+D > V$, finds no record and produces a new effect. ∎
:::

When different clocks measure $H$ and $V$, add the largest difference between them. The weak point is $D$: on the internet nobody guarantees it. If there is no limit, no finite $V$ is safe, and the server needs another signal. The literature offers two:

- **Acknowledgement from the client.** The client says which replies it has received, and the server deletes up to that point. Birrell and Nelson did this with an increasing sequence number per process, and discarded the state after an interval such as five minutes, counting on no old copy arriving later [@birrell1984, p. 51].
- **A lease.** RIFL, by Lee and others, gives each client a renewable lease and checks its validity on **every** call. If it has expired, the repeat is refused instead of executed. The doubt may return, but it is detected and reported, never turned into a silent duplicate [@lee2015]. The cost the authors measured was 530 nanoseconds on top of a durable write of 13.5 microseconds, in the RAMCloud system.

The thesis of Seo Jin Park, one of the authors, records the two cases in which even this does not give exactly once: the client crashes and never returns, or a message is held for an extraordinary time, such as more than 24 hours [@park2019, p. 10].

```svg alt="Timeline: the first send creates the record; the last repeat leaves at H; the slowest copy arrives at H plus D; the record has to be kept until after that" legenda="The record (green band) has to cover the last repeat plus the network's maximum delay. If the band ends before the red dot, the delayed copy becomes a second debit."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M24 130H384" stroke="#94a3b8" stroke-width="2"/><rect x="40" y="52" width="320" height="30" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="73" font-size="16" fill="#e6edf3" text-anchor="middle">record kept (V)</text><circle cx="40" cy="130" r="7" fill="#6aaeff"/><circle cx="190" cy="130" r="7" fill="#6aaeff"/><circle cx="318" cy="130" r="7" fill="#fb8b8b"/><path d="M190 118Q254 92 312 120" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="254" y="122" font-size="15" fill="#facc15" text-anchor="middle">D</text><path d="M40 146H184" stroke="#6aaeff" stroke-width="2"/><text x="112" y="164" font-size="15" fill="#6aaeff" text-anchor="middle">H</text><text x="24" y="190" font-size="15" fill="#e6edf3">first</text><text x="24" y="208" font-size="15" fill="#e6edf3">send</text><text x="190" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">last</text><text x="190" y="208" font-size="15" fill="#e6edf3" text-anchor="middle">repeat</text><text x="318" y="190" font-size="15" fill="#fb8b8b" text-anchor="middle">slow copy</text><text x="318" y="208" font-size="15" fill="#fb8b8b" text-anchor="middle">arrives</text><text x="200" y="32" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">V has to cover H + D</text></svg>
```

## The repeat that arrives halfway needs a fourth answer
Between "never seen it" and "already finished" there is "working on it". A server that only looks for finished results treats this case as new and executes in parallel. The table joins RIFL's four states [@lee2015, p. 4] with the conduct they call for in a web interface. The right-hand column is a suggestion of this lesson.

| State of the key | What the server does | What it answers |
|---|---|---|
| New | Marks it as in progress and executes | The result |
| In progress | Does not execute | Conflict, or "wait and query" |
| Completed | Does not execute | The same result as the first time |
| Stale | Does not execute | An explicit refusal, so that the doubt stays visible |

The `Idempotency-Key` draft also recommends a conflict error for a concurrent repeat [@idemkey2026, section 2.6]. The "in progress" mark creates a problem of its own: if the server crashes after setting it, the key is stuck. If the mark and the effect are in the same transaction, the crash undoes both and the key becomes new again. If they are not, the mark needs a deadline, and the gap theorem returns: when the deadline expires, nobody knows whether the effect went out.

## What the HTTP standard says about silence
RFC 9110 treats the case with precision. A client that loses the connection before the reply may repeat an idempotent method, such as `PUT` or `DELETE`, on its own. For the others it should not, unless it knows that the semantics are idempotent **or** that the original request was never applied. An intermediary must not repeat a non-idempotent request by itself [@rfc9110, section 9.2.2]. The second exception is the definition of "unknown" turned inside out: only someone who can separate the two executions may repeat.

Two status codes help you not to lie:

- `504 Gateway Timeout` says that the intermediary did not get a timely reply. It does not say that the operation failed. Treating 504 as a failure repeats the app's mistake.
- `202 Accepted` says that the request was accepted and may or may not end up being executed. It is the honest way of returning "pending", together with an address to query.

The `Idempotency-Key` header is still a draft at the IETF, without the force of a standard. Version 09, from November 2026, tells services to publish their key expiry policy and describes the use of a fingerprint of the content, to refuse the same key with a different request [@idemkey2026]. The Pix key directory already uses the idea: creating an entry carries a `RequestId`, a repeat gets a reply equivalent to the first, and the same identifier with different parameters is refused [@bcbdict].

# quebre
## Idempotent does not mean safe to repeat at any time
Storing "balance = 2" twice gives the same as storing it once. Even so, repeating late can destroy somebody else's work. The example is from Lee and others: B writes 2, the server crashes before replying, A writes 3, and then B repeats the 2 [@lee2015, p. 2].

```python rodar
class Server:
    def __init__(self):
        self.value, self.done = 0, {}

    def write(self, key, value, recognises):
        if recognises and key in self.done:
            return self.done[key]
        self.value = value
        self.done[key] = f"wrote {value}"
        return self.done[key]


for recognises in (False, True):
    s = Server()
    s.write("b-1", 2, recognises)
    s.write("a-1", 3, recognises)
    s.write("b-1", 2, recognises)
    print(f"recognises the repeat: {recognises}; final value {s.value}")
```

In the first line, A's write has vanished. The operation is idempotent **in isolation**, but the repeat is not isolated: there are others in between. What we want is for each operation to appear to happen once, at some instant between the request and the reply. That requires recognising the repeat, not only tolerating it.

## The same key can cause a defect too
The lesson recommends one key per intention. In Spark, different attempts at the same stage used the same identifier in an internal map. An old attempt, given up for dead, was still alive and updated the map together with the new one, until it was corrupted [@stoica2024, p. 67]. The full lesson has two keys:

- the key of the **intention** prevents the second effect;
- the number of the **attempt** lets you ignore news from an attempt that has been replaced.

RIFL handles the same point with four possible answers for an incoming request: new, completed, in progress and stale [@lee2015, p. 4]. "In progress" is the one that home-made implementations forget most often, in this lesson's judgement: the repeat arrives while the first is still running, finds no finished result and starts another execution.

## Reversing in doubt means betting twice
Another common way out is to undo: "I don't know whether I paid, so I'll send a reversal". The reversal travels over the network too. It can be lost, repeated or **arrive before** the delayed payment. If the service answers "nothing to reverse" and then receives the payment, the money leaves. A reversal is only safe when it carries the same key and, in the absence of the payment, takes its place. In other words, when it is a `close`. Undoing steps that have already been confirmed is the subject of the lesson on saga and compensation.

## The deadline ends the wait, not the work
When the app gives up, the service does not find out. The call carries on at the other side, with nobody to receive the result. Nelson names it an orphan and discusses two fates: exterminate it, which requires keeping the list of open calls in durable memory, or let it finish and **adopt** the result when the repeat arrives [@nelson1981, p. 47].

Adoption is what the idempotency key does: the repeat finds the orphan's work and keeps it. Extermination corresponds to cancelling, and the request to cancel is also a message that can be lost. There is a specific defect here too: Stoica and others report a case in Hive in which a cancelled task was taken for a failed one and went back to the queue [@stoica2024, p. 66]. Cancelled has to be a final state, distinct from failed.

## Doubt climbs the chain, and whoever is in the middle tends to erase it
If A calls B, and B calls C, a silence from C leaves B in doubt. What should B tell A? The rule below belongs to this lesson and holds for an operation made of steps with effects.

| What B knows about the steps | What B can claim |
|---|---|
| All completed | Success |
| One refused, and no other took effect | Definite failure |
| One refused, and another already took effect | Failure only after undoing; until then, pending |
| Any unknown | Unknown |

The last row is absorbing: one unknown step makes the whole unknown. In practice, many services in the middle catch the expired deadline and return a generic error, and whoever is above reads "it failed". The information is lost in translation. Stoica and others document a loss in the opposite direction, in Hadoop: a permission error, which should not be retried, was wrapped in a general exception that always was [@stoica2024, p. 65]. An error type of its own for "I don't know", which crosses the layers without being converted, avoids both cases.

## Saying "I don't know yet" when someone demands yes or no
The dedicated error type crosses the program's layers. The last layer is missing, and it is made of people. There, the "unknown" is often erased out of politeness, fear or hurry. The scene is composite and fictional, with made-up numbers.

At a fishing port, the auction starts at 4 am. Each winning bid is recorded by a service, which returns "sold". At 5.40, the network wavers, and 38 lots are left with no answer. The service is being restarted, and the record can only be checked again at 6.10. Baltazar, who bought seven of those lots, has his lorry running: "is it mine or isn't it?".

Jacira runs the auction system. She knows how to work out what silence says. In that system, 0.2% of requests are lost on the way out, and 1.8% of replies are lost on the way back. By the lesson's formula, the chance that a lot with no answer was sold is **90%**.

### Two sensible requests that collide
Norberto, the auction manager, wants to announce that everything is sold. Ninety per cent is a lot. Fish loses value every half hour, there are 20 lorries at the dock, and the last time the auction stopped two buyers went off to the port next door.

Cidália sells for the cooperative. If a lot was not recorded and the lorry takes it, she will have handed over fish with no sale on record, and the people waiting for the money are a boat's crew. If the lot is held for no reason, she loses too. She wants an answer, whatever it is, that won't change afterwards.

Jacira does the sum nobody asked for. With 38 lots at 90%, we expect 34 sold and 4 not. The chance that **all** of them are sold is 1.8%. Norberto is right about each lot and wrong about the announcement.

### Which costs more: hesitating or having to take it back?
People who speak with confidence are more convincing. That has been measured, and it is in Norberto's favour. Elizabeth Tenney and colleagues added what happens next. In two experiments on testimony, an error took more credibility away from someone who had stated it with certainty than from someone who had shown doubt. After the error, the less confident person could even look more trustworthy [@tenney2007].

We read the abstract. The study is about testimony, not about an auction with a lorry running, and in it the error does come out. When nobody checks, false certainty may cost nothing to whoever voiced it. At the port, the record comes back at 6.10 and checks everything.

### Three possible answers at 5.45
| Answer | Gains | Loses |
|---|---|---|
| "Everything is sold" | the lorries leave now | some 4 lots will leave with no sale, and nobody will know which until 6.10 |
| "Everything stops until the system is back" | no mistakes | half an hour of fish on the dock, for 34 lots that were right |
| "These 38 are in doubt. The rest is confirmed and can go. At 6.10 I'll tell you lot by lot" | only what has to stop stops | 25 minutes, ice, and the anger of those with their engines running |

Jacira chooses the third and says it over the loudspeaker. Baltazar shouts that she doesn't know her job. Norberto stands next to her, and that is the support that was missing, because the sentence alone can't withstand the pressure of twenty drivers. He offers the house's ice for the 38 lots.

At 6.10 the record answers: 33 sold, 5 not. The five go back to auction, and one of them goes for less. Baltazar loses a lot he took to be his. He leaves angry, with the right invoice.

What Jacira did **not** say counts too. She didn't say "it's probably sold". Baltazar would have heard the last word and loaded the lorry.

::: exercicio Answer someone who demands yes or no
An important customer asks whether their operation happened. The system didn't answer, and you will only know in half an hour. Your manager is listening. Write what you would say, in up to four sentences.
:::
::: solucao
One version: "Baltazar, I don't know yet whether these seven lots were recorded, and nobody here does. At 6.10 the record comes back, and I'll come to you with the answer for each one. Until then, they stay on ice at our expense, and nothing will be sold to anyone else. Your other four are confirmed and can be loaded now."

**Marking, from 0 to 5.** Says "I don't know" in so many words, without "probably" (1). Gives the time and who brings the answer (1). Protects the person while the doubt lasts, with something concrete (1). Separates what is already certain (1). Doesn't blame the network or a colleague (1). If the time is a guess, say that it is, and set when you will speak again.
:::

**One step up.** A principal takes the scene into the design: Jacira's screen only has "sold" and "not sold", and the third state had to come out of her own mouth. A director asks what made "I don't know" a sentence that takes courage at that port. If the last person who stopped the dock was told off and the one who guessed right was praised, she is the one who took the third state out of the system, long before the network went down.

## The detector can say "alive" while the work has stopped
Many teams try to reduce the doubt by checking the health of the service. Lou, Huang and Smith analysed 100 cases of partial failure in five systems. In 48% of them, some function was stuck while the process was still up [@lou2020]. A sign of life sent by another thread carries on as normal. Huang and others report the same in Microsoft's cloud: virtual machines without a network, whose detector received signals by a path that did not go through the broken part [@huang2017, p. 2]. Knowing that the service is alive does not answer "did my payment happen?". Only the record does.

::: limite What these studies allow us to conclude
- The samples come from defects that were **reported and fixed** in open source projects, mostly data infrastructure. Business applications may have another distribution.
- The percentages describe the defects found, not the chance that a system fails.
- Keyword searches leave cases out. Stoica and others warn that they may have missed retry problems whose reports do not use the words they searched for [@stoica2024, p. 65].
- Numbers in papers need checking too. Dai and others attribute 47% of the 156 bugs to misuse of the timeout value, but the text counts 65 bugs in that category [@dai2018, p. 3], and 65 out of 156 is 41.7%. The order of the causes does not change. The exact number calls for caution.
:::

## The guarantee still belongs at the end
Faced with all this, it is tempting to buy a queue or a bus that promises "exactly once". Saltzer, Reed and Clark were already answering this in 1984. The network can remove the copies it creates itself, but not those the application creates by retrying on its own, because to the network they are different messages. And the acknowledgement that matters is not "it arrived", it is "I did it" or "I didn't", which only the target application can give [@saltzer1984]. The product's promise holds within its own boundaries. The effect on your database sits outside them.

# agora
## Exercises
::: exercicio Classify what is known
For each situation, say whether the result is success, definite failure or unknown: (a) the reply "insufficient funds"; (b) `504` from the intermediary; (c) the connection was refused before the request was sent; (d) the connection dropped after the whole request had been sent; (e) `202`.
:::
::: solucao
(a) Definite failure: the service decided. (b) Unknown: the intermediary does not know what happened beyond it. (c) Definite failure for this attempt: nothing was sent, so nothing can have been executed by it. (d) Unknown. (e) Neither success nor failure: pending by the server's own declaration, and the server is now responsible for reporting the outcome.
:::

::: exercicio What the silence is worth
You measure $p=0.02$ and $q=0.03$. Work out the chance that the payment happened, given the silence.
:::
::: solucao
The numerator is $(1-0.02)\times 0.03 = 0.0294$. The denominator is $0.02+0.0294 = 0.0494$. The result is 0.595. Announcing "it was not paid" would be wrong in about 60% of the silences.
:::

::: exercicio Retry at most three times
With the same $p$ and $q$, the app makes up to 3 attempts with new keys. What is the expected number of debits, and the chance of ending without a reply?
:::
::: solucao
The chance that an attempt gives a reply is $s = 0.98 \times 0.97 = 0.9506$, and of silence, $0.0494$. Attempt $k$ takes place with probability $0.0494^{k-1}$ and debits with probability 0.98. The expected total is $0.98\,(1 + 0.0494 + 0.0494^2) \approx 1.0308$. The chance of three silences is $0.0494^3 \approx 0.00012$. The limit on attempts hardly reduces the duplicates, because they are already born at the second attempt.
:::

::: exercicio Find the retention period
The app retries for up to 15 minutes. The queue in the middle can hold a message for up to 4 hours. The clocks differ by up to 1 minute. The team deletes keys after 1 hour. Is that right? What would you change?
:::
::: solucao
No. The minimum is $15 + 240 + 1 = 256$ minutes, a little over 4 hours and 15 minutes. There are two corrections. The first is to keep the keys for longer, with a margin. The second attacks $D$: put a time limit in the request and have the server refuse whatever arrives after it, which makes $D$ small by decision rather than by hope. The second depends on the clocks, which is why the difference enters the sum.
:::

::: exercicio Query with a wait
A colleague proposes: "query; if it isn't found, wait 30 seconds and query again; if it still isn't found, say it was not paid". Under what assumption is this correct? Build an execution in which it fails.
:::
::: solucao
It is correct if no message can arrive more than 30 seconds after being sent and the server records on arrival. Bad execution: the request is held for 31 seconds by an intermediary; both queries answer "not found"; the app announces that it did not pay; the request arrives and debits. The proposal turns a safety problem into a bet about time. Closing does not need the bet.
:::

::: exercicio Qualifying level: a query does not separate executions
Prove: if the only operation besides `pay` is a query that does not change the server, and the network has no delay limit, no deterministic app guarantees both that (i) it never claims "not paid" about a payment that happens and (ii) when the request is lost, it ends up claiming "not paid", even with every query answered. Then say which property of `close` breaks the proof.
:::
::: solucao
Suppose such an app exists. Take the execution $r$ in which the request is lost and all queries are answered with "not found". By (ii), at some time $t$ the app claims "not paid". Build $r'$ equal to $r$ until $t$, with one difference: the request was not lost, it is being held in the network. The queries do not change the server, and it has not received anything yet, so it answers the same. The app's view is identical until $t$, so it claims "not paid" in $r'$. After $t$, the network delivers the request, which is allowed because there is no delay limit, and the debit happens. This breaks (i).

The proof uses the fact that the query leaves the server the same in both executions **after** $t$. Closing writes. In $r'$, when the request arrives, the slot is already taken and there is no debit. The impossibility does not apply because the question now changes the future answer.
:::

## A research plan for a few weeks
**Question.** In a small service with an idempotency key, at which crash points does a double effect or a wrong answer still appear?

**Method.** Write a local service with SQLite and a client that retries. Number every point between receiving the request and replying. For each point, run the service in a separate process and kill it there. Restart, let the client persist, and compare the total of debits with what the client claims. Repeat with the record in the same transaction as the debit, in a separate transaction before it and in a separate transaction after it.

**Data.** A table of points by variant, with the count of effects and of wrong claims.

**Threats to validity.** Killing the process does not simulate a power cut, which also loses what the operating system has not yet written to disk. A toy service has fewer crash points than a real one. State both limits. The result expected from the gap theorem is that only the first variant passes at every point. Finding otherwise would indicate a flaw in the experiment or in the reading of the theorem, and both are worth investigating.

# lembrar
## Where there is still dispute
::: debate Does "exactly once" exist?
Those who deny it rely on results like the ones in this lesson: with crashes and without durable memory, there is no protocol [@fekete1993]. Those who affirm it have working systems, with measurements [@lee2015]. Both statements are true because they speak of different things. Exactly-once **delivery** cannot be guaranteed. An exactly-once **effect** is obtained by repeating the delivery and recognising the repeat, as long as the record is durable, indivisible from the effect and kept for long enough. When somebody uses the expression in a meeting, ask: from which boundary to which boundary, and what happens when the record expires?
:::

::: aberto Composing guarantees across different systems
**Situation.** Beldi gives fault tolerance and transactions to serverless functions that keep state, with logs on top of existing services [@zhang2020]. ExoFlow separates recovery from execution in workflows of tasks. Its authors state that integrating several recovery techniques in one system is still rare and difficult, and that external outputs sometimes cannot be undone, so developers are usually required to make them idempotent [@zhuang2023].

**How to investigate.** *Question:* in a chain with a database, a queue and a third-party interface, what is the least information each boundary has to expose for the whole to have a single effect? *Method:* model the boundaries as in this lesson's enumeration program and remove one assumption at a time. *Data:* the minimal set of assumptions per topology. *Threat:* the model may omit a real failure mode. *What would change the conclusion:* a boundary that neither recognises keys nor allows queries, and yet admits a single effect by some other means.
:::

::: aberto Finding retry defects before production
**Situation.** Stoica and others combined fault injection, static analysis and a language model and found more than 100 new defects in eight applications. No technique covered the others: 42 through tests, 87 through analysis, 20 in common [@stoica2024, p. 64]. They treat retry as something that remains hard to implement and test.

**How to investigate.** *Question:* how many "how to retry" defects (state not cleaned up, mixed attempts) does a sequence explorer find that plain fault injection does not? *Method:* apply both to the same set of known defects. *Data:* defects found, time and false alarms. *Threat:* choosing defects that favour one of the tools. *What would change the conclusion:* a set of defects drawn at random, rather than chosen, with the opposite result.
:::

::: aberto Checking when you saw only part of the story
**Situation.** Whoever tests databases from the outside faces the same unknown. The checker Elle records a transaction without a reply as indeterminate, neither committed nor aborted, and the paper shows that the fewer such transactions there are, the more anomalies can be detected [@kingsbury2020]. Treating the indeterminate as failed would produce false accusations against the database under test.

**How to investigate.** *Question:* how much detection power is lost for each percentage point of indeterminate operations? *Method:* inject a known defect, vary the rate of lost replies and measure how often the checker finds it. *Data:* a curve of detection by rate. *Threat:* the result depends on the type of defect and on the workload. *What would change the conclusion:* defects that only appear precisely when replies are lost, which would make the curve rise before it falls.
:::

## What to take to your next decision
1. Give the unknown a state of its own, stored before the first send.
2. Let a single place decide, a single time, and have everyone else learn from it.
3. Use the deadline to decide when to ask, never to decide what happened.
4. Prefer the operation that turns doubt into fact over the query that describes an instant.
5. Write down how long the key is valid and what happens to whoever arrives later.
