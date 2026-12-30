# ideia
## There are two destinations with similar names, and the difference says who repairs
Hohpe and Woolf's catalogue separates two situations that many teams put into the same queue. In the **dead letter channel**, the one that gives up is the messaging system: it concludes that it cannot or should not deliver [@hohpewoolf2003, p. 119]. In the **invalid message channel**, delivery worked, and the one that gives up is the receiver: it read the message, and the message makes no sense to it [@hohpewoolf2003, p. 115-116].

Message `c2` in the short lesson, with the letter O in place of the zero, would be invalid in that vocabulary. Queue products use the name DLQ for both, because they count receipts and don't know why the receiver failed. The distinction is still useful when sorting:

| What happened | Who knows the reason | Who usually repairs it |
|---|---|---|
| The message expired, or the destination doesn't exist | The messaging system | Whoever operates the channel |
| Unreadable content, or content outside the contract | The receiver | The sender |
| Correct content, refused by a business rule | The receiver | The area that owns the process |
| Correct content, faulty receiver | Nobody, until someone looks | Whoever maintains the receiver |

The last row is the most misleading. The queue is called "dead letters", and the message is perfect: what was dead was the program.

The book has a warning about the third row. A well-formed message that asks for something impossible, such as deleting a record that doesn't exist, is an error of the application, and not of the message. Sending it to the invalid channel misleads whoever investigates [@hohpewoolf2003, p. 117]. A refusal by a business rule deserves a business answer: a "refused" state that someone can look up. A newer book already uses DLQ in the broad sense of the products, for whatever failed after several attempts [@fordhardparts2021, p. 279]. Agree with the team which of the senses you mean.

## The question from 1985 still decides what to try again
Gray studied why computers stop and proposed a distinction that became vocabulary. Some faults are solid: they repeat whenever the same input comes back. He called them *Bohrbugs*. Others vanish on a second attempt, because the environment has already changed a little: *Heisenbugs*. His hypothesis was that, in programs already in production, most are of the second kind, since the solid ones were found earlier [@gray1985, p. 11-12].

The experiment he reports is small and much cited. In the error log of a printing service on dozens of systems, when one process failed, a sibling tried again. Of 132 faults, only one repeated itself [@gray1985, p. 12]. The author himself calls the measurement difficult.

Fifteen years later, Chandra and Chen tested the hypothesis on three widely used open-source programs: a web server, a desktop environment and a database. They read the reports and the code for 139 serious faults. Only 12, or 9%, depended on something passing, such as the order of execution or a slow network. Another 14 depended on the environment, but on a condition that would still be there on a retry, such as a full disk. All the rest were deterministic: the same input, the same failure [@chandra2000, p. 7].

::: debate Do nearly all vanish, or hardly any?
One says 131 out of 132; the others, 12 out of 139. Both may be right, because they count different things. Gray counted **failures in operation** in a mature service. Chandra and Chen counted **reported faults**, and a passing fault, the lesson supposes, is reported less. They also note that the recovery mechanism at Tandem, Gray's company, used some knowledge of the application, and not only repetition [@chandra2000, p. 9].

For your queue, the lesson's reading is this. The fraction that vanishes depends on **where** the cause is. Network, database and restarting services vanish. Program and content come back the same. Nobody can lend you the rate of another system: it has to come from your own outcomes.
:::

**A message with wrong content is yet another population.** There, the fault is in the input, and the input comes back the same.

::: definicao Poison message
A message is **poisonous** to a receiver if every attempt to process it fails while the receiver and the environment it depends on stay as they are. The definition speaks of the pair of message and receiver: the same message may stop being poisonous after a correction to the program.
:::

## Business processes already had a map of exceptions
Before cloud queues, people who studied workflows were already classifying what goes wrong. Russell, van der Aalst and ter Hofstede separate five types: the task failed, the deadline expired, a resource is missing, a signal came from outside, a rule was broken [@russell2006, p. 4-6]. An ordinary DLQ reduces the five to one, "exceeded the attempts".

They also say that handling an exception requires three answers, not one: what to do with **this task**, what to do with **the other tasks of the same case**, and which **recovery** to apply to what has already been done [@russell2006, p. 4]. The DLQ answers only the first: it takes the message out of the way. The other two are left to you. Do the next messages for the same account go on or wait? Does what was done with the earlier ones have to be undone? The second answer appears further on, in parking by key. The third is the subject of the lesson [aula:saga].

## What the book didn't say
Asked in 2016 what he would do differently, Hohpe mentioned this channel. Answering what happens next would need a vocabulary with state [@zimmermann2016, p. 14]. The book confirms the gap: it asks for something to watch the channel and raise an alert, notes that the cause is often in code or configuration and needs a person, and stops there [@hohpewoolf2003, p. 117]. The rest of this lesson is about that "next".

Richards and Ford went one step further in 2020. The consumer hands the failing message to a separate service and moves on; that service tries to repair the content by itself and return it to the queue, and only what it cannot understand goes to a person [@richardsford2020, p. 197-198]. The idea frees the queue. Automatic repair needs a limit, which is the lesson's: change only what has **one** possible reading, keep the original and tell the sender. Removing a stray space at the end of the amount passes. Deciding whether the `5O` in `c2` was 50 or 5 is making up a value.

Before him, Bernstein and colleagues had already studied the flow of requests between clients and servers with recoverable queues. The abstract promises something strong: the server processes each request exactly once, and the client processes each reply at least once [@bernstein1990]. The promise holds inside transactions. A message that always aborts the transaction fits it badly: "exactly once" doesn't say what to do with what never succeeds.

# imagine
## The post office box hides time and the queue behind the letter
The analogy is right about setting things aside without stopping the belt, and about demanding that someone open the box. It hides three things.

The smudged letter stays smudged, but it doesn't expire. In the DLQ there is a retention period, and at the end of it the system deletes the message by itself.

Letters are independent. Messages for the same account are not: if "account opened" is in the box and "account closed" went through, the destination received a story with no beginning.

And nobody puts a thousand letters back on the belt all at once. A reprocess button does that with one click.

# preveja
## Your prediction about trying again depends on a rate you haven't measured
A message has failed three times. Is it poisonous? Intuition says yes. The answer depends on two quantities: the fraction $\pi$ of poisonous messages before any attempt, and the chance $q$ that a good message fails on one attempt. If the failures of good messages are independent, Bayes' rule gives

$$ \Pr[\text{poisonous} \mid k \text{ failures}] = \frac{\pi}{\pi + (1 - \pi)\, q^k} $$

```python rodar
def chance(poison, q, k):
    return poison / (poison + (1 - poison) * q**k)


for q in (0.05, 0.3):
    row = [f"{chance(0.01, q, k):.0%}" for k in (1, 2, 3, 5)]
    print(f"good one fails {q:.0%} of the time -> after 1, 2, 3, 5 failures:", ", ".join(row))
```

With 1% poisonous and a stable environment, where a good message fails 5% of the time, two failures already point to poison. With an unstable environment, at 30%, three failures leave the chance at 27%: three in every four messages set aside there were good. The same limit of "three attempts" is prudent in one case and hasty in the other.

The number that matters to the team is the second one: how many good messages go to the DLQ. It is $(1-\pi)\,q^k$ per message. At 30% and three attempts, that is 2.7% of everything. In a million notices a day, more than 26 thousand. Nobody opens 26 thousand envelopes.

## The assumption that breaks the sum
Independence is false precisely when it matters most. If the database was down for ten minutes, the second attempt fails because the first one did: it is the same outage. Counting attempts measures patience, not the amount of evidence. What protects you against an outage is the **time** covered by the attempts, not their number. The next part works that out.

# rodar
## How much time the attempts cover
With a starting wait $b$ that doubles after each failure, the $k$ attempts happen at times $0, b, 3b, 7b, \dots$ The interval between the first and the last is

$$ W = b\,(2^{k-1} - 1) $$

If a dependency is down for a time $D$ and messages arrive at $\lambda$ per second, a message arriving at time $t$ of the outage runs out of attempts at $t + W$. It goes to the DLQ if that happens before the outage ends. Those are the ones arriving up to $D - W$:

$$ N = \lambda \cdot \max(0,\; D - W) $$

```python rodar
def window(k, base=1):
    return base * (2 ** (k - 1) - 1)


arrivals, outage = 50, 600
for k in (3, 5, 8, 11):
    diverted = arrivals * max(0, outage - window(k))
    print(f"{k:>2} attempts cover {window(k):>4} s: {diverted:>6} good messages in the DLQ")
```

With five attempts and a wait of 1 second, a ten-minute outage sends more than 29 thousand good messages to the DLQ. With eleven, none. The missing column is the price: during the outage, messages wait somewhere, and the truly poisonous one takes 17 minutes to be recognised.

The sum ignores the random amount added to each wait, so that attempts don't all come back together, and the time of the attempt itself. It serves for the order of magnitude. The order of timeout, retry and breaker is in the lesson [aula:catalogopadroes].

## Two decisions, not one
There is a better way out than stretching the attempts for everybody: separate the reasons before counting.

1. **The error doesn't change with time**, such as unreadable text. Set it aside at the first attempt.
2. **The error belongs to the message and may change**, such as a customer record that hasn't arrived yet. Retry with a growing wait.
3. **The error belongs to everybody**, such as a database that is down. Stop consuming. The message stays in the source queue, which is the cheapest place to wait.

The third case is the one that avoids the 29 thousand. The signal that identifies it is the fraction of **different keys** failing at the same time. One account failing is a fault in the account. All of them failing is a fault of yours.

```svg alt="Decision tree. It failed. Does it change with time? If no, go to the DLQ now. If yes, are other accounts failing too? If yes, stop consuming. If no, retry with a wait, and after the limit go to the DLQ" legenda="Start at the top and answer one question at a time. The attempt counter comes in only on the last branch, at the bottom right."
<svg viewBox="0 0 400 290"><rect width="400" height="290" rx="12" fill="#0f1419"/>
<rect x="90" y="14" width="220" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="41" font-size="15" fill="#e6edf3" text-anchor="middle">Does it change with time?</text>
<path d="M130 58 L78 98" stroke="#a9b7c6" stroke-width="2"/><text x="80" y="80" font-size="15" fill="#a9b7c6">no</text>
<path d="M270 58 L290 98" stroke="#a9b7c6" stroke-width="2"/><text x="290" y="80" font-size="15" fill="#a9b7c6">yes</text>
<rect x="14" y="100" width="128" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="78" y="128" font-size="15" fill="#fb8b8b" text-anchor="middle">DLQ now</text>
<rect x="186" y="100" width="204" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="288" y="128" font-size="15" fill="#e6edf3" text-anchor="middle">Other accounts failing?</text>
<path d="M240 148 L140 192" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="170" font-size="15" fill="#a9b7c6">yes</text>
<path d="M310 148 L310 192" stroke="#a9b7c6" stroke-width="2"/><text x="318" y="175" font-size="15" fill="#a9b7c6">no</text>
<rect x="30" y="194" width="170" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="215" font-size="15" fill="#6aaeff" text-anchor="middle">Stop consuming</text><text x="115" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">wait at the source</text>
<rect x="222" y="194" width="166" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="215" font-size="15" fill="#34d399" text-anchor="middle">Retry with a wait</text><text x="305" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">at the limit: DLQ</text>
<text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">the counter rules only the last branch</text></svg>
```

## Different accounts are worth more than repeated attempts
The rule "stop when many keys fail" has a sum behind it. Suppose that, before looking, the chance of the dependency being down is $\pi_0$. During the outage, every message fails. Outside it, a message fails with chance $q$, independently between accounts.

::: teorema Evidence of an outage
After $k$ failures in a row on **different accounts**, the chance that there is an outage is
$$ \Pr[\text{outage} \mid k] = \frac{\pi_0}{\pi_0 + (1 - \pi_0)\, q^k} $$
But $k$ failures of the **same** account, which is poisonous with chance $\pi$, never take that chance above $\dfrac{\pi_0}{\pi_0 + (1-\pi_0)\,\pi}$.
:::

::: demonstracao
The first part is Bayes' rule: the chance of $k$ failures is 1 during the outage and $q^k$ outside it. For the second, outside the outage the same account fails $k$ times with chance $\pi + (1-\pi)q^k$, which is never less than $\pi$. Put $\pi$ in place of $q^k$ in the formula, and the ceiling comes out.
:::

```python rodar
def outage_chance(k, before=0.001, normal_failure=0.01):
    return before / (before + (1 - before) * normal_failure**k)


for k in range(4):
    print(f"{k} different accounts failed in a row: {outage_chance(k):.1%} chance of an outage")
```

With these invented numbers, one failure says almost nothing. Two accounts in a row already take the chance to about 91%, and three go beyond 99%. The signal is quick, and the attempt counter on each message doesn't see it, because it looks at one message at a time.

The model assumes that normal failures are independent between accounts. If a whole batch came from a partner with the wrong format, several accounts fail together with no outage at all. So compare the **reason** too: a timeout on different accounts points to the dependency; an invalid format on accounts from the same partner points to the partner.

## Poison that brings down the program kills its neighbours
The lesson's message `c2` causes an error that the program catches. Worse is the one that brings the process down, by running out of memory, for example. Consumers usually receive in batches. If it crashes in the middle, **all** the messages in the batch come back unacknowledged, and the counter goes up for every one. In SQS, the limit counts how many times the message was received [@sqsdlq], not how many times it caused the failure.

```python rodar
from collections import deque


def simulate(batch, limit=3):
    queue, received, dead = deque(range(1, 9)), {}, []
    while queue:
        group = [queue.popleft() for _ in range(min(batch, len(queue)))]
        for m in group:
            received[m] = received.get(m, 0) + 1
        if 3 in group:
            for m in reversed(group):
                if received[m] >= limit:
                    dead.append(m)
                else:
                    queue.appendleft(m)
    return sorted(dead)


for batch in (1, 4):
    print(f"batch of {batch}: in the DLQ {simulate(batch)}")
```

Only message 3 is poisonous. With a batch of four, three innocents die with it. The simulation assumes that the batch comes back whole and together, and that nothing is acknowledged before the crash. The remedy has two steps: acknowledge each message when it finishes and, after a batch fails for the first time, reprocess those messages one by one.

When you open the DLQ and find perfect messages next to a strange one, with the same time, suspect this before blaming the network.

# linhas
## Write to the side, then acknowledge the source: the order that doesn't lose
The consumer makes two writes in two places: it puts the message in the DLQ and acknowledges it in the source queue. A crash may fall between them.

::: teorema The safe order for setting aside
If the write to the DLQ is durable and the acknowledgement is made only after it, then, in any crash, the message is in the source, in the DLQ or in both. In the opposite order, there is a crash in which it is nowhere.
:::

::: demonstracao
Safe order. Crash before the write: the source wasn't acknowledged and still has the message. Crash between the steps: it is in both. Crash after the acknowledgement: it is in the DLQ. Opposite order: in the crash between the steps, the source has already been acknowledged and the DLQ hasn't received it yet.
:::

**The price of the safe order is the repeated copy.** A message may appear twice in the DLQ, or appear in the DLQ and still be processed successfully. That is why the short lesson's sorting starts with "has it already been applied?".

It is worth checking what your product does, because the default isn't always the safe order. In RabbitMQ, dead-lettered messages are republished, by default, **without** internal confirmation; the documentation warns that they may be lost if the target queue isn't available [@rabbitdlx]. Quorum queues offer dead-lettering with at-least-once delivery, and it has to be switched on: their default is still at most once [@rabbitquorum]. Anyone who imagines that "it went to the DLQ" is a guarantee is, in that configuration, relying on an attempt.

## Holding only the account: order without stopping the belt
In an ordered partition, there are two bad ways out. Stopping everything punishes the healthy accounts. Setting aside and moving on applies the future before the past. The third way out is to park by key.

::: definicao Parking by key
The consumer keeps a set $B$ of blocked keys. When it reads a message with key $c$: if $c \in B$, the message goes straight to the car park, behind the others for $c$. If not, it tries; if the attempt fails for good, it puts $c$ in $B$ and parks the message. After the repair, the messages for $c$ are reprocessed in order, and only then does $c$ leave $B$.
:::

::: teorema What parking preserves
With in-order reading and one reader per partition, (a) the effects of each key happen in the order of the partition, and (b) no message whose key is outside $B$ waits because of a parked message.
:::

::: demonstracao
(a) While $c \notin B$, messages for $c$ are applied as they are read, in order. At the first failure, $c$ enters $B$, and all the following ones go to the end of the car park for $c$, in reading order. Reprocessing follows that order, and $c$ leaves $B$ only when its car park is empty. No message for $c$ is applied before an earlier one for $c$. (b) Reading always advances: each message is applied or parked, and parking doesn't depend on the repair.
:::

```python rodar
partition = [("c1", 1), ("c2", 1), ("c3", 1), ("c2", 2), ("c1", 2), ("c2", 3)]
faulty = {("c2", 1)}
applied, blocked, parked = [], set(), []

for message in partition:
    account, version = message
    if account in blocked or message in faulty:
        blocked.add(account)
        parked.append(message)
    else:
        applied.append(message)
print("applied:", applied)
print("parked:", parked)

faulty.clear()
applied += parked
print("order of c2:", [v for c, v in applied if c == "c2"])
```

The delicate step is the last one: taking $c$ out of $B$ while new messages keep arriving. Between "the car park is empty" and "I unblocked it", a new message may be parked and forgotten. Make the check and the unblocking in the same transaction, or let the partition's own reader do both. And $B$ has to be on disk: if the consumer restarts without remembering the blocks, it applies `c2` version 3 before version 1.

Richards and Ford suggest the same arrangement for orders on a single account: when one fails, the later ones for that account wait in a temporary queue, and leave in order after the repair [@richardsford2020, p. 200]. They warn that it is laborious. The theorem and the care over the race at unblocking belong to this lesson.

## The clock that was already running
The DLQ keeps messages for a period. Counting from when? In SQS, for standard queues, the count uses the moment the message entered the **original** queue. The documentation gives the example: one day in the source and a DLQ retention of four days leave three to act. In FIFO queues, the clock restarts on the move [@sqsdlq].

Let $R$ be the retention of the DLQ and $a$ the age of the message when it gets there. The time left is $R - a$ in standard queues. In the worst case, $a$ is nearly the retention of the source. If the two retentions are equal, a message that waited a long time may reach the DLQ and be deleted before anyone's first coffee. Hence the official recommendation that the DLQ should have the longer retention.

The team's decision time counts too: weekends, holidays, the owner who changed teams. A practical rule, from this lesson: a DLQ retention of at least that of the source, plus twice the agreed time to deal with a message.

## What to store alongside
Whoever opens the message three days later doesn't have the context. Store the original body untouched, the source and position, the key, the version of the contract, the trace identifier, the reason as a **code** and as text, the version of the program that failed, the number of attempts, and the times of the first and the last.

The reason as a code is what makes grouping possible. The version of the program answers the most useful question of all: "did this start with yesterday's release?".

```sql rodar
create table dlq as select * from (values
  ('m1', 'INVALID_AMOUNT', 'v41', 9), ('m2', 'ACCOUNT_MISSING', 'v42', 3), ('m3', 'ACCOUNT_MISSING', 'v42', 3),
  ('m4', 'ACCOUNT_MISSING', 'v42', 2), ('m5', 'INVALID_AMOUNT', 'v41', 30), ('m6', 'ACCOUNT_MISSING', 'v42', 1)
) t(id, reason, program, hours);

select reason, program, count(*) as how_many, max(hours) as oldest_h,
       case when max(hours) > 24 then 'overdue' else 'on time' end as status
from dlq group by reason, program order by how_many desc, reason;
```

Six messages, two problems. One was born with version 42 and calls for a rollback or a correction to the program. The other is old, rare and past the agreed limit of 24 hours. A list of six lines in order of arrival would hide both.

# quebre
## Retrying wrongly is a common fault, and tests don't see it
Stoica and colleagues studied 70 retry problems in eight widely used open-source programs. The causes divide almost equally: **whether** to retry (36%), **when** and how many times (33%) and **how** to retry without corrupting state (31%) [@stoica2024, p. 2]. Within the first, 17 cases had the wrong policy: in 8, a recoverable error wasn't retried; in 9, an error with no remedy was retried for nothing [@stoica2024, p. 3].

Two of their examples serve as a warning for any DLQ. The first: a denied permission was contained in a general class of input and output errors, and so it was retried. The second: a library began to return a new transient error, and the program that used it took more than a year to handle it [@stoica2024, p. 3]. The list of "errors that deserve a retry" isn't a file you write once.

And the tests? Close to 10% of the unit tests went through code that could retry, but only between 0.1% and 0.5% injected a transient error [@stoica2024, p. 2]. The authors warn that the study covers programs in Java, with reports containing certain words, and may not hold for others [@stoica2024, p. 3].

Another study arrives nearby from a different side. Yuan and colleagues examined 198 failures reported by users in five distributed systems. Among the catastrophic ones, 92% came from the wrong handling of an error that was **not fatal** and that the program had noticed. In 35%, the fault was trivial: the handler was empty or only wrote to the log, brought everything down for a generic error, or carried a comment saying "to do later" [@yuan2014, p. 249-250]. In a quarter of the catastrophic ones, the error was ignored [@yuan2014, p. 256].

The `except: pass` in the lesson's broken example belongs to this family. The error code existed, and nobody had exercised it. A DLQ doesn't repair this: it receives the message only if the error reaches it. A program that swallows the error and acknowledges the message has an empty DLQ and lost data.

## Reprocessing everything is an attack on yourself
The cause has been corrected. There are 29 thousand messages in the DLQ, and the button says "resend all". Let $\mu$ be the consumer's capacity and $\lambda$ the normal arrivals. The slack is $\mu - \lambda$. If the resend pours in $N$ messages at once, the main queue gains $N$ ahead of or among the new ones, and the backlog takes $N / (\mu - \lambda)$ to disappear. With $\mu = 60$ and $\lambda = 50$ per second, that is 48 minutes in which **all** the customers wait because of the old messages.

It may be worse than waiting. If the old messages are expensive, or if the delay makes customers repeat their requests, the new load feeds itself. Huang and colleagues read hundreds of public incident reports and singled out 21 in which the system stayed unwell after the trigger had gone. These are metastable failures. They lasted from 1.5 to 73.5 hours. In more than half, what kept them alive was **retries**. About 45% of the triggers were actions by the team itself, such as a configuration or a release [@huang2022, p. 74-75]. Pressing "resend all" is an action by the team itself.

The same paper gives a useful guarantee. A trigger can lead to this state only if the load it adds, together with the capacity it takes away, reaches the slack in the system [@huang2022, p. 77]. A resend at a rate below $\mu - \lambda$ doesn't reach it. That is the reason, proved, for limiting the rate. The condition is to measure the slack **at the time of the resend**, including everything the message consumes: database, neighbouring services, and not only the consumer.

A reprocessing run that respects others has five rules: it starts with **one** message; it goes on with a small batch and checks the effect; it uses its own queue and a rate below the slack; it stops by itself if the error rate rises; and it records who ordered it, when and which messages.

## What public reports say about the day after
Two company reports show the part that manuals skip. They are texts by the companies themselves, with what they chose to tell.

**Buttondown, 2025.** A server that sends newsletters jammed with about 70 thousand messages in an uncertain state: some were listed as pending and had already gone out, others were listed as sent and hadn't. The team isolated the server, moved the traffic elsewhere and resent only what they were certain had not gone out. Even so, about 13 thousand subscribers were affected, with delays, gaps and duplicates. The alert for stuck messages existed, and depended on the database that went down [@buttondown2025].

**PagerDuty, 2025.** A fault in a new feature created a Kafka producer for every request, up to 4.2 million an hour, and exhausted the servers' memory. The company reports that no accepted event was lost. During recovery, customers received late notices from the accumulated queue, and some received repeated messages. The first mitigation didn't find the trigger, and the problem came back hours later [@pagerduty2025].

Three lessons fit on a checklist. The DLQ's alarm can't depend on the thing the DLQ watches. Knowing **what has already had an effect** is worth more than knowing what is in the queue: without it, the choice is between losing and repeating. And an old message may do harm when delivered: yesterday's incident notice, today, is noise.

Amazon's library of practices deals with the last point. When there is a backlog, customers tend to prefer seeing the fresh data first. The suggestion is to move old messages to a side queue, handled with whatever capacity is left [@awsbacklog, section Sidelining old traffic]. This reverses the order of arrival; it serves only where order doesn't rule or where there is a version.

## The DLQ that becomes routine
If every Monday the team resends the same forty messages, the DLQ has become a step in the process, done by hand and without a name. The sign is the proportion of messages that leave **with no correction at all** and succeed. They were never poisonous. What is missing is a longer wait, or a dependency that ought to be waited for on purpose.

The alarm suffers the same erosion. Google's book on operations argues that every page to the person on call should demand action and intelligence, and notes that a person can react with urgency only a few times a day [@sre, section on the philosophy of monitoring]. Amazon says it raises an alarm for any message in the DLQ, because it points to a fault to correct, and warns that this signal may come too late: watch the age in the source queue too [@awsbacklog, sections on measurement and DLQs]. "Ring on the first message", as in the short lesson's decision, works if the first is rare. If ten arrive a day, change it: an alarm for a new reason, for an age close to the limit and for rapid growth; the rest goes on the day's list.

The thesis by Gomes, defended at the Federal University of Ceará, organised 37 bad habits of observability in microservices, assessed by 60 specialists with 95% agreement, and mentions alert fatigue among the consequences of practice without standards [@gomes2026]. The number is agreement between specialists about the relevance of the list. It doesn't measure how much harm each habit does.

## Two days until the problem deletes itself
There is a queue worse than the forgotten one: the one everybody knows is there. The scene is composite and fictional, with invented figures.

An association of songwriters pays out royalties every month, £350 a person on average. The `failed-royalties` queue holds 312 messages, and each one is a payment that didn't go out. Retention is 14 days. The oldest message has been there for 12. The day after tomorrow the system starts to delete, the queue shrinks, and the alarm goes quiet.

**2 March.** The alarm rings. Renan, in IT, writes in the group: "there's something in the royalties queue". He gets two thumbs-up.

**6 March.** He says it again, with the number. Valdete, in finance, answers that she is closing the month.

**10 March.** Ivo, in member services, mentions that some songwriters have rung, and that he has already asked for a few cases to be paid by hand.

**14 March, today.** Nobody has opened a message.

### What each of them is afraid to find
Renan can read the content, and can't order a payment. If he opens it and sees names, he will have a list of people without money and no power over it. Valdete fears the opposite: if someone resends everything, the association pays twice, and the signature is hers. Ivo fears finding out that the cases he settled by hand are in the queue too.

There is a rule that nobody wrote and everybody follows: **whoever opens it becomes its owner**. As long as it holds, looking away is the sensible choice for each of them, and the sum of the three is bad for 312 payments.

### What is known about preferring not to know
Linh Vu and colleagues brought together 56 comparisons from one type of experiment, with 6,531 participants. The person chooses how much to earn, and can find out, at no cost, whether the choice harms someone. About 40% preferred **not** to know. And when the information was hidden behind that choice, generous decisions fell by 15.6 percentage points compared with people who were given the information outright [@vu2023, p. 611, 622 and 624].

This doesn't prove that Renan, Valdete and Ivo are running away. These are games with little money, between strangers, in a laboratory or online, and the authors discuss whether part of the result could come from inattention. The shortest explanation is available here too: three busy people, each supposing that another had looked. The study is useful for the design, and not for the judgement. If knowing depends on a voluntary gesture, many good people don't make the gesture. So **put the information in the way**: instead of "312 in the queue", the alarm says "312 royalty payments stuck, the oldest from 2 March, they disappear on the 16th".

### Forty minutes, three people
| Way out | Gains | Costs |
|---|---|---|
| Extend the retention | two weeks | two more weeks without the royalties, with the feeling of having acted |
| Resend everything | it ends today | pays twice for what Ivo has already settled |
| Copy the queue to a place with restricted access and open it together | each reason leaves with an owner | Valdete's closing slips by half a day |

Renan proposes the third, and changes the rule before opening: "whoever opens it doesn't become the owner; the owner is whoever has power over the reason". In forty minutes, the 312 became three lines. In 287, a bank had changed its branch codes: about £100,000 to resend at a controlled pace, with Valdete. In 19, Ivo had already paid by hand, and resending would pay twice. Six are understood by nobody, and stay with Renan until Friday.

The cost doesn't end there. Ivo had to say, in front of Valdete, that he had been paying outside the system. She didn't like it, and she was right: 19 unrecorded payments are a risk as well. Renan took on an obligation that wasn't his. And someone still has to tell 287 songwriters why the money was late, without writing "technical fault".

**One step up.** A principal tests whether the queue has an owner with one question: who can open it **and** resolve it? If those are different people, the queue has a reader and no owner. A director sees that the payment crosses three areas and that each accounts for its own part: system up, month closed, songwriter attended to. None accounts for the money in the account. She asked for three green reports, and she got them.

::: exercicio Write the invitation that gets the queue opened
It is 14 March. Write Renan's message to Valdete and Ivo, in up to six sentences.
:::
::: solucao
One version: "There are 312 royalty payments to songwriters stuck. On the 16th the system starts to delete the oldest, and then we'll no longer know who went without. This afternoon I'll copy everything to a folder that only the three of us can enter, and that doesn't change any payment. I need you both tomorrow, from 2 pm to 2.40 pm, to sort them by reason. Valdete, nothing will be resent without your yes. Ivo, please bring the list of what has already been paid by hand, so that nobody is paid twice; this isn't a reproach."

**Marking, from 0 to 5.** Says what the messages are for those who receive the royalties, and not only how many are in the queue (1). Gives the date on which the choice stops existing (1). Asks for a short, fixed time (1). Answers each person's fear, without exposing anyone (1). Says what Renan is already doing on his own, so that a "no" from the others doesn't delete the data (1). If nobody can make 2 pm, the next message goes to whoever is responsible for all three, and says so openly.
:::

## The store of personal data that nobody listed
The DLQ holds whole bodies: name, account, amount, sometimes health. It often has wider access than the database, because "it's only for debugging". In Brazil, the data protection law, the LGPD, requires personal data to be deleted once processing ends, with exceptions such as a legal obligation, and demands security measures against unauthorised access, loss and alteration [@lgpd, arts. 16 and 46]. Both rules reach the copy in the DLQ.

This pulls in opposite directions: keeping more gives time to repair, and keeping less reduces exposure. One way out is to keep a reference and the error fields in the DLQ, with the body in a place where access is controlled. Another is to mask the dashboard and open the body only with a record of who opened it. Agree this with whoever is responsible for data protection before the first incident. This lesson doesn't replace that conversation.

::: debate Stop the line or set it aside?
SQL Server's Service Broker chose to stop: if the transaction that receives messages is rolled back five times, the queue is switched off, and processing halts until someone removes the message. The documentation calls this a protection against catastrophic failures and recommends that the program detect and remove the poison by itself, without depending on it [@msbroker]. SQS and RabbitMQ offer to set the message aside. The SQS text itself advises **against** a DLQ on an ordered queue when the exact order must not break, and gives the example of a list of video edits, in which changing the order changes the meaning of the ones that follow [@sqsdlq].

Stopping is right when applying the rest without the message produces a wrong result that is expensive to undo, such as closing the accounts. Setting aside is right when the messages are independent. Parking by key covers the middle, at the cost of state and code. The Service Broker page is from an old version of the product; check the current one before deciding.
:::

# agora
## From sorting to sizing
::: exercicio Retry, set aside or stop?
Decide for each failure: (a) `account not found`, for a customer record that arrives through another queue; (b) the date `31/02/2026`; (c) every call to the database has been timing out since 14:02; (d) access denied for a single account.
:::
::: solucao
(a) Retry with a wait: the record may be on its way. Set a time limit, because it may never come. (b) Set aside at the first attempt: the date isn't going to start existing. (c) Stop consuming: the error belongs to everybody. (d) Set aside at the first attempt and raise an alert: a permission rarely corrects itself, and insisting may lock the credential. The study by Stoica and colleagues has this last case as a real fault [@stoica2024, p. 3].
:::

::: exercicio How many attempts?
The longest database outage of the past year lasted 4 minutes. The wait starts at 2 seconds and doubles. How many attempts cover the outage? How long does a message that always fails take to reach the DLQ?
:::
::: solucao
You need $2(2^{k-1} - 1) \ge 240$, or $2^{k-1} \ge 121$. As $2^6 = 64$ and $2^7 = 128$, $k = 8$. The window is $2 \cdot 127 = 254$ seconds. A poisonous message takes a little over 4 minutes to leave, if the error isn't recognised as permanent earlier. Notice how sensitive this is: with $k = 7$, the window falls by half, to 126 seconds. And a 5-minute outage wouldn't be covered: that is why consumption should stop when the error belongs to everybody.
:::

::: exercicio Outage or poison?
Within one minute these failed: account 7, five times; accounts 12, 31 and 40, once each, with "timed out". A healthy account fails 2% of the time, and outages are present in 1 out of every 500 minutes. What do you do with account 7? And with consumption?
:::
::: solucao
For consumption, what counts is the different accounts: 12, 31 and 40. The chance of an outage is $0.002 / (0.002 + 0.998 \cdot 0.02^3) \approx 99.6\%$. Stop consuming. Including account 7 would raise the certainty a little, and its four repeats add far less than four new accounts would.

For account 7, it isn't possible to say yet: if there is an outage, it may be fine. Sending it to the DLQ because of the counter would be a mistake. Wait for the dependency to return, reset the counter for failures that happened during the outage and try again. If its reason is another, such as an invalid format, the outage is irrelevant, and it goes to the DLQ now.
:::

::: exercicio How much time is left?
The source queue retains for 4 days, and so does the DLQ. The consumer was stopped for three and a half days by a fault. On its return, it sent the problem messages to the DLQ. On a standard SQS queue, how much time does the team have? What should change?
:::
::: solucao
For the oldest ones, half a day: the count runs from entry into the original queue. Raise the DLQ's retention above that of the source plus the agreed handling time. And put an alarm on the age of the oldest message in the **source** queue: a stoppage of three and a half days shouldn't have been discovered through the DLQ. In the DLQ, according to the documentation, the age metric indicates when the message moved, not when it was sent [@sqsdlq]; it doesn't show this deadline on its own.
:::

::: exercicio Resending without doing damage
There are 12,000 corrected messages. The consumer processes 80 per second, and 65 arrive. The team wants to use at most 60% of the slack. How long does it take? What should be checked before starting?
:::
::: solucao
The slack is 15 per second; 60% gives 9. That is $12{,}000 / 9 \approx 1{,}333$ seconds, about 22 minutes. Beforehand: confirm that the correction is in production; that the effect is idempotent or that those already applied are looked up; that the version of each account still accepts the message; and that there is a stop button. Resend one, check the effect at the destination, then a hundred, then the rest. If 65 is the daily average, check the arrivals at **that** time of day: at the peak, the slack may be zero.
:::

::: exercicio The limit that minimises the cost
This one would fit in a qualifying examination. Each message is poisonous with probability $\pi$. A good one fails on each attempt with probability $q$, independently. Each attempt costs $c$, and each good message in the DLQ costs $M$ in human work. (a) Write the expected cost with limit $k$. (b) Find the condition on $q^k$ under which it pays to go from $k$ to $k+1$ attempts. (c) Show that the best limit grows like the logarithm of $M/c$. (d) Say what is lost if the failures aren't independent.
:::
::: solucao
**(a)** A poisonous message uses $k$ attempts. A good one uses on average $\sum_{i=0}^{k-1} q^i = \dfrac{1-q^k}{1-q}$ and goes to the DLQ with probability $q^k$. The cost is
$$ K(k) = \pi c k + (1-\pi)\left[ c\,\frac{1-q^k}{1-q} + M q^k \right] + \text{constant} $$
where the constant is the cost of the poisonous ones in the DLQ, which doesn't depend on $k$.

**(b)** The difference is $K(k+1) - K(k) = \pi c + (1-\pi)\, q^k \left[ c - M(1-q) \right]$. If $M(1-q) \le c$, it is positive, and another attempt never pays. Otherwise, it pays if and only if
$$ q^k > \frac{\pi c}{(1-\pi)\,\left[ M(1-q) - c \right]} $$

**(c)** The left side decreases in $k$, so there is a single stopping point: the smallest $k$ at which the inequality fails. Taking logarithms, $k^{*} \approx \dfrac{\ln\left( (1-\pi)[M(1-q)-c] / (\pi c) \right)}{\ln(1/q)}$. For $M$ large compared with $c$, this grows like $\ln(M/c) / \ln(1/q)$. Multiplying the human cost by ten adds a fixed number of attempts, not ten times as many.

**(d)** With correlated failures, the chance of a good message failing $k$ times isn't $q^k$: during an outage, it is close to 1 while the attempts fit inside it. The $k$ from the formula comes out too low. The model holds for scattered failures, and the window $W$ has to be chosen separately, by the length of the outages.
:::

## A small research plan
**Question.** Of what reaches your DLQ, how much was poisonous?

**Data.** Three months of messages from the DLQ, with reason, program version and outcome. It is the question asked by Gray and by Chandra and Chen, put to your own system. **Method.** Classify the outcome into four: succeeded unchanged; succeeded after the program was corrected; succeeded after the message was corrected; discarded. Two people classify a sample separately and compare. **Measure.** The fraction in the first group, with a confidence interval; it estimates the good messages set aside for nothing. **Threats.** One large outage dominates the count: count **incidents** as well as messages. What expired before anyone looked doesn't appear in the data. **Decision tied to the result.** Choose beforehand: above 30% in the first group, change the wait, not the sorting.

# lembrar
## Four numbers and a name
A healthy DLQ can be described in one line: how many came in today, the age of the oldest, the most common reason, the fraction that left without correction, and the name of whoever answers for it. Little's law links the first two: if $\lambda$ come in per day and each takes $T$ days on average to leave, the queue holds $\lambda T$ messages on average. A DLQ that stays at 200 messages, with 20 arrivals a day, is taking ten days per message. The agreed limit was two.

```svg alt="Bar showing the lifetime of a message with four days of retention. One day was spent in the source queue. Three remain in the dead letter queue, of which two are the owner's limit and one is the margin before the system deletes it" legenda="Read from left to right, in days. The message reaches the DLQ with one day already spent. After the fourth day, the system deletes it by itself, without telling anyone."
<svg viewBox="0 0 400 200"><rect width="400" height="200" rx="12" fill="#0f1419"/>
<text x="20" y="28" font-size="15" fill="#a9b7c6">4 days of retention, standard queue</text>
<rect x="20" y="44" width="85" height="46" fill="#a9b7c6" opacity="0.4"/><text x="62" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">source</text>
<rect x="107" y="44" width="168" height="46" fill="#34d399" opacity="0.4"/><text x="191" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">owner's limit</text>
<rect x="277" y="44" width="83" height="46" fill="#facc15" opacity="0.4"/><text x="318" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">margin</text>
<path d="M20 104 H372" stroke="#a9b7c6" stroke-width="2"/>
<path d="M20 98 V110 M105 98 V110 M190 98 V110 M275 98 V110" stroke="#a9b7c6" stroke-width="2"/><path d="M360 38 V114" stroke="#fb8b8b" stroke-width="4"/>
<text x="20" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="105" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="190" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="275" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="360" y="130" font-size="15" fill="#fb8b8b" text-anchor="middle">4</text>
<text x="105" y="160" font-size="15" fill="#6aaeff" text-anchor="middle">enters the DLQ</text><text x="360" y="160" font-size="15" fill="#fb8b8b" text-anchor="end">the system deletes</text>
<text x="20" y="186" font-size="15" fill="#a9b7c6">More time at the source shrinks the margin.</text></svg>
```

## Rehearsing is the only proof
Saying that the DLQ works is a claim about a bad day. Only a bad day, or a rehearsal, confirms it. Injecting communication faults is an old technique: Jacques-Silva, in a master's dissertation at the Federal University of Rio Grande do Sul, took the idea to large-scale systems, with central control of faults on several nodes, because traditional injectors acted on one machine at a time [@jacques2005]. For your DLQ, a monthly rehearsal fits in half an hour: one unreadable message, one that brings down the consumer, one simulated database outage. Write down how long it took before anyone knew.

The opposite direction is advancing too. Alf, in a master's dissertation at PUCRS, also in southern Brazil, created a library that lets stream programs recover from failures and keep results correct, with support for exactly-once processing [@alf2025]. Mechanisms like this reduce what goes to the DLQ because of machine failure. The message with faulty content is still there, now in a larger proportion.

## Open problems
::: aberto Telling the bad message from the bad day
The products' counters look at one message at a time. The right decision depends on its neighbours. **Question:** does a classifier that uses the reason, the key, the program version and the failure rate of the last few seconds separate better than a fixed limit? **Method:** replay workloads with injected poison and outages, and measure good messages set aside and time until the poison is isolated. **Threat:** injected faults are cleaner than real ones, and this lesson's sum assumes independence between accounts. **What would change the conclusion:** if the rule "stop when many keys fail" gets nearly the same result, the classifier isn't worth it.
:::

::: aberto Keeping the retry policy alive
The case of the library that changed its error and went more than a year without being handled [@stoica2024, p. 3] shows a policy growing old. The authors combine code analysis, language models and fault injection to find faults of this kind. **Question:** can the DLQ itself give the policy away? A message that succeeded unchanged points to a transient error treated as permanent. **Data:** reprocessing outcomes linked to the error code. **Threat:** almost nobody records the outcome.
:::

::: aberto A vocabulary for what comes next
The gap that Hohpe pointed out [@zimmermann2016, p. 14] is still visible: Laigner and colleagues report that retries bring duplicates which each application has to handle by itself [@laigner2024, p. 24]. **Question:** what are the few states that a failed message goes through, and do their names serve different products? **Method:** read public operating procedures and incident reports, code the steps and test whether two people arrive at the same states. **What would change the conclusion:** if each domain has states of its own, the common vocabulary will be short, and the rest will stay with the business.
:::
