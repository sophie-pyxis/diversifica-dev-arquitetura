# ideia
## State is a function of history
Saying that "the state is the sum worked out from the facts" has an exact form. It takes three sets, an initial state and two functions. With them you can prove what a replay guarantees, and find out what it doesn't.

::: definicao Event-sourced system
Let $E$ be the set of events, $S$ the set of states and $C$ the set of commands, with an initial state $s_0 \in S$.

The **evolve** function, $f : S \times E \to S$, applies an event to a state. The **decide** function, $d : S \times C \to E^* \cup \{\text{refusal}\}$, looks at the state and the request, and returns zero or more events, or a refusal.

The state after the history $h = \langle e_1, \dots, e_n \rangle$ is the fold of $f$ over $h$:
$$ F(s_0, h) = f(\dots f(f(s_0, e_1), e_2) \dots, e_n) $$
The system stores $h$. The value $F(s_0, h)$ may be stored as well, and it is still derived.
:::

Overeem and co-authors reached a similar structure by interviewing people who build these systems: a stream is a sequence of (event, number) pairs, with consecutive natural numbers starting at 1, and the event store is a set of streams that don't overlap [@overeem2021, p. 8-9]. They call the two functions *project* and *accept*, and note that the first behaves like the fold of functional programming [@overeem2021, p. 9-10].

The separation between $f$ and $d$ carries almost all the weight of the design. **Decide** may refuse, look up a rule and depend on permission. **Evolve** can't refuse anything, because the fact has already happened. When a validation slips into $f$, an event accepted last year may be rejected by today's code, and the history no longer opens.

::: teorema A history can be cut anywhere
For every state $s$ and all histories $h_1$ and $h_2$, $F(s, h_1 \cdot h_2) = F(F(s, h_1), h_2)$, where the dot is concatenation.
:::

::: demonstracao
By induction on the length of $h_2$. If $h_2$ is empty, both sides are $F(s, h_1)$. Assume the equality for $h_2$ and add an event $e$ at the end. By the definition of the fold, $F(s, h_1 \cdot h_2 \cdot e) = f(F(s, h_1 \cdot h_2), e)$. By the hypothesis, this is $f(F(F(s, h_1), h_2), e)$, which is the definition of $F(F(s, h_1), h_2 \cdot e)$.
:::

The theorem looks modest and holds up three practices. The **snapshot** is correct because it stores $F(s_0, h_1)$ and carries on with $h_2$. The **query about the past** is correct because a history that has been cut is still a history. The **projection** can stop and resume from a position. The proof uses a hypothesis that stayed hidden: $f$ is a function in the mathematical sense. If it reads the clock, draws a random number or calls another service, the equality falls, and the three practices fall with it.

## Five authors, four definitions
There is a single name, and the definitions don't match. The difference shows in what each one makes you store.

| Authors | What is essential | What is allowed |
|---|---|---|
| Fowler (2005) | Every change of state starts from an event object, stored in the order it was applied | The official record may be the log or the current state |
| Young (2010) | The event is a fact in the past, in the language of the business, and deleting means adding a reversal | A snapshot of the state is a shortcut for reading |
| Overeem and others (2021) | The event is stored as the state of the application and matches something in the real world | Several degrees of immutability |
| Kleppmann, Beresford and Svingen (2019) | A modelling technique that prefers the log to free-form mutation | The log also links different systems |

Fowler wrote in 2005, in a text he himself marks as a draft. There, the system may keep the current state in a database and use the log only for audit and special processing [@fowler2005]. Young is stricter about language: an event is always a verb in the past tense, and what arrives from the client is a command, in the imperative, which may be refused [@young2010, p. 25-27]. Overeem and co-authors draw the boundary by the role of the event: in an event-driven architecture it serves first to communicate, and in event sourcing it serves first as state [@overeem2021, p. 1]. Kleppmann and co-authors stress the intent: "the person cancelled the enrolment" says more than the rows changed in the tables [@kleppmann2019, p. 6 of the PDF].

The practical consequence is in the first row of the table. By Fowler's definition, a balance table updated alongside a complete log is already event sourcing. By Overeem's, you still have to ask which one wins when the two disagree. In an architecture review, swap the label for the question: **if the table and the log disagree, which one do you correct?**

Erb adds a variant. In *command sourcing*, the log also stores the request that produced the events, including one that came to nothing. The log grows, and in return the intent and the refused attempt are on record [@erb2020, p. 41]. That matters to anyone investigating fraud: a refused withdrawal tells a story too.

## Four older relatives, and what each one proved first
Helland sums up the tradition in one image: accountants don't use erasers. A correction goes in as a new entry, and the balance is a fact derived from observed facts. He extends the idea to databases: the transaction log records every change, and the contents of the tables work as a cache of the latest values [@helland2015, p. 1].

Accounting is one relative. There are three more in computing, and each had already solved part of the problem.

**The database log.** The image of the cache helps and can mislead. The log of a relational database records technical changes, such as "row 71 now has these contents", and exists to recover and replicate the database. Overeem and co-authors use that difference to tell the two apart: a database transaction is a technical entity, and an event in event sourcing resembles something that happened in the business [@overeem2021, p. 5]. Having a log doesn't make a system able to explain a decision. What does is the vocabulary of the events.

Even so, the ARIES method, published in 1992, already holds two ideas that event sourcing rediscovered. Each page stores the number of the last record applied to it, and that is how recovery knows what remains to be redone. And undoing is recorded too: the compensation enters the log as a record of its own, which is redone and never undone [@mohan1992, p. 94 and 110-111]. The savings pot does the same when it corrects with a new event.

**The state machine.** Schneider gives the definition that holds up the replay. The outputs of a state machine depend only on the sequence of requests it has processed, without depending on time or on any other activity in the system [@schneider1990, p. 301]. It is the hidden hypothesis of the theorem above, written fifteen years before the name event sourcing. Schneider uses it to keep several copies equal: same sequence, same result. Event sourcing uses the same sentence to compare a copy with itself on another day. How several machines agree on the sequence is the subject of [aula:quorum].

**The temporal database.** The 2011 version of SQL standardised tables in which the system itself keeps the old versions of each row, with the period in which they held in the database, and forbids people from changing them. The article presenting the standard gives banks and legal obligations as typical cases [@kulkarni2012, p. 38-39]. For "what balance was recorded on day 9?", that table solves it without event sourcing. What it doesn't store is the reason, and an example shows it. One customer moved house. Another corrected a typing mistake. The two histories produce the same two versions of the row, with the same periods. Since different inputs lead to the same table, no query on it can tell the two cases apart. If the business needs to tell them apart, the reason has to be recorded.

## Explaining a figure is a provenance problem
"Where did this balance come from?" has a theory of its own in databases. Cheney, Chiticariu and Tan distinguish three questions: **why** the result exists, that is, which inputs are enough to produce it; **how** it was worked out from them; and **where** each value was copied from [@cheney2009, p. 381-384]. A set of inputs that is enough is called a witness.

Event sourcing hands you a witness for nothing: the history so far is always enough to produce the state. It is hardly ever the smallest. For the lesson's balance of 120, all four events appear, and "opened" contributes nothing. For "is the pot active?", one event is enough, and handing an auditor a list of 4 thousand is answering without explaining.

This changes what you promise. The log guarantees that the explanation **can be found**. Finding it is a matter of querying: which events this figure used, with which version of the rule. Anyone who often has to explain amounts stores, in the derived event, the numbers of the events it read and the version of the code. The trail between data sets, outside a service, is in [aula:catalogo].

## CQRS answers another question
Bertrand Meyer proposed that a method either changes the state or returns an answer, and never both. Young recounts that CQRS began as an extension of that rule and was later recognised as a separate pattern: instead of separating methods, it separates objects, one for commands and another for queries [@young2010, p. 17]. Fowler describes the split at the level of the conceptual model, and warns that most of the cases he had seen were not good, with the pattern leading systems into serious difficulties [@fowler2011].

The two decisions are independent, and all four combinations exist:

| | One model for reading and writing | Separate models |
|---|---|---|
| **Stores the state** | The ordinary application, with tables | A normalised write side and a view ready for the screen |
| **Stores the events** | Folds the stream on every query, workable with short streams | The design most often shown in talks and guides |

The fourth box dominates the practice that has been studied. All 19 systems analysed by Overeem and co-authors used both techniques, and the interviews didn't explain why. The authors suggest that the two are promoted together in the community [@overeem2021, p. 7]. In public questions from developers about microservices, Laigner and co-authors counted 537 posts mentioning event sourcing, 219 mentioning CQRS and 122 mentioning the pair [@laigner2024, p. 12-13]. Those are counts of mentions in a forum, not of adoption in companies.

There is a technical reason for the frequent company. Questions such as "which pots hold more than a thousand pounds?" run across every stream, and the event store only knows how to read one stream at a time. Without a read model, that question costs a replay of everything. The opposite direction has no such pull: a state-based system gains little or nothing from swapping its tables for events only because it has separated the reads. The read model itself is the subject of [aula:leituramodelo], and it appears here only where it affects writing.

## Neighbours that get mistaken for event sourcing
| Neighbour | What it stores | What it lacks to be event sourcing |
|---|---|---|
| Audit trail | Who changed what, beside the state | The state isn't worked out from it, and the two may drift apart |
| Change data capture (CDC) | The rows that changed, read from the database log | The business intent |
| Temporal table | Versions of the row, with a period | The reason for the change |
| Event queue or topic | Messages in transit, usually with an expiry | The role of state, and sometimes the retention |
| Blockchain | A list that only grows, with consensus between parties | The problem is a different one: trust between strangers |

The last row deserves care because it leads to expensive decisions. Overeem and co-authors note that the immutability of a blockchain is enforced by the technique, and that of event sourcing is a choice made by the team. Consensus and distribution don't improve the goals of anyone who wants history and audit [@overeem2021, p. 5]. There is Brazilian research that combines the two ideas for another reason: Luz proposes, for finance, an architectural style with asynchronous communication and blockchain, evaluated with a prototype and an acceptance questionnaire answered by professionals [@luz2021]. Stated acceptance and a workable prototype are evidence of possibility. They don't measure the cost of running it.

**Cleaning reveals the difference.** In change data capture, the record usually carries the whole row, and the newest one for each key is enough. A topic can discard the earlier ones, which is called compaction, and still rebuild the table [@kleppmann2017, p. 456]. In event sourcing, the event keeps the intention, one doesn't replace another, and the same cleaning destroys the state [@kleppmann2017, p. 458]. From "balance 100" and "balance 70", the second says everything. From "put in 100" and "took out 30", the second alone doesn't say how much there is. Anyone keeping events in a topic has to check that setting: it deletes in silence, and the loss shows only at the next replay. That leaves a test: **if only the last record for each key remained, would the state survive?** If it would, you have kept states, not happenings.

# imagine
## Where chess gets it right and where it misleads
The list of moves is right about something deep: it lets you know the position at any moment, and no photo allows the reverse. Two identical positions may come from different games. The fold loses information, and so there is no general way back from the state to the history.

The analogy misleads in three places. In chess, the rules don't change during the game. In a bank, the interest rule changes, and the same list of moves can then give two results. In chess, the two players take turns. In the system, two commands arrive together and compete for the next number on the list. And the letter with the move arrives in the order it was played, while an event may be recorded days after it happened.

What chess hides altogether is the duty to forget. Nobody asks to disappear from a game. A customer may ask, and the law may be on her side.

# preveja
## The commonest mistake is to treat time as one thing
In the lesson's prediction, "the balance on day 9" had one answer. That was possible because each event was recorded on the day it happened. When recording lags behind, the question splits in two, and intuition usually answers only one of them.

Research on temporal databases gave names to the two lines. **Valid time** says when the fact was true in the world. **Transaction time** says since when the database has known about it. A record that carries both is bitemporal: it occupies a region of a plane, not a point on a line [@jensen1993, p. 2].

The example below repeats the lesson's savings pot and adds a withdrawal of 40 made on day 8, at a cash machine with no connection, which only reached the bank on day 22.

```sql rodar
create table events (kind text, amount integer, happened integer, recorded integer);
insert into events values
  ('saved', 100, 3, 3), ('withdrew', -30, 9, 9),
  ('saved', 50, 20, 20), ('withdrew', -40, 8, 22);
select
  sum(amount) filter (where recorded <= 9) as "seen on day 9",
  sum(amount) filter (where happened <= 9) as "known today"
from events;
```

Both answers are right. **70** is what the screen showed on day 9, and it is the figure that explains why a withdrawal was authorised that afternoon. **30** is what was really in the pot. An audit asks for the first. Working out interest needs the second. An event with a single date can't answer both, and the missing date can't be rebuilt later.

```svg alt="A plane with the day the fact happened across and the day it was recorded up. Three events sit on the diagonal, on days 3, 9 and 20. A fourth event happened on day 8 and was recorded on day 22, well above the diagonal." legenda="Each point is an event. On the diagonal, the bank knew the same day. The yellow point shows the withdrawal that arrived late: the distance to the diagonal is the time the screen was wrong without anyone knowing."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M60 20V240H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 240L360 40" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><text x="250" y="150" font-size="15" fill="#a9b7c6">recorded at once</text><circle cx="96" cy="216" r="8" fill="#6aaeff"/><text x="108" y="230" font-size="15" fill="#e6edf3">+100</text><circle cx="168" cy="168" r="8" fill="#6aaeff"/><text x="180" y="184" font-size="15" fill="#e6edf3">−30</text><circle cx="300" cy="80" r="8" fill="#6aaeff"/><text x="312" y="96" font-size="15" fill="#e6edf3">+50</text><path d="M156 74V168" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><rect x="147" y="55" width="18" height="18" fill="#facc15"/><text x="172" y="58" font-size="16" fill="#facc15" font-weight="700">−40, arrived late</text><text x="220" y="284" font-size="16" fill="#e6edf3" text-anchor="middle">day it happened</text><text x="96" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="156" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="300" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="30" y="68" font-size="15" fill="#a9b7c6" text-anchor="middle">22</text><text x="30" y="174" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="70" y="24" font-size="16" fill="#e6edf3">day it was recorded</text></svg>
```

## What is known about the difficulty for beginners
Thirteen of the 25 engineers interviewed by Overeem and co-authors said that thinking in events is very different from thinking in current state. Among the stumbles reported is using the result of a query, which may be behind, to decide on a command [@overeem2021, p. 12]. This is an interview study with volunteers and no controlled experiment, so it shows that the difficulty is perceived, not how large it is.

It is worth keeping three wrong predictions in mind when reading someone else's code. The first is to think that the event stores the new value. "Balance is now 110" can't be undone or added to another event, while "saved 10" can. Fowler had already pointed out that an event written as a difference can be reversed without looking up the previous state [@fowler2005]. The second is to think that the replay repeats what happened. It repeats today's **interpretation** of what happened. The third is to think that immutable means impossible to correct. The correction exists, and it goes in at the end.

# rodar
## Concurrency is settled by the number of the next event
The lesson's program has one person only. In production, two requests arrive together: both read the same history, both conclude that there is enough money, and both write. The event store prevents this with a single mechanism. Whoever appends says which number they expect to take, and the store refuses if that number has an owner. This is optimistic concurrency control, and one of the people interviewed by Overeem and co-authors describes it as the strongest guarantee the store should offer [@overeem2021, p. 9].

A composite primary key plays that part in any relational database.

```python rodar
import sqlite3

database = sqlite3.connect(":memory:")
database.execute(
    "CREATE TABLE events (stream TEXT, n INTEGER, amount INTEGER, PRIMARY KEY (stream, n))"
)
database.execute("INSERT INTO events VALUES ('k7', 1, 100)")


def read():
    rows = database.execute(
        "SELECT n, amount FROM events WHERE stream = 'k7' ORDER BY n"
    ).fetchall()
    return rows[-1][0], sum(amount for _, amount in rows)


def write(who, version, balance, wanted):
    if balance < wanted:
        return f"{who}: refused, balance {balance}"
    try:
        database.execute("INSERT INTO events VALUES ('k7', ?, ?)", (version + 1, -wanted))
        return f"{who}: stored as event {version + 1}"
    except sqlite3.IntegrityError:
        return f"{who}: conflict on event {version + 1}, read again"


ana, bia = read(), read()
print(write("Ana", *ana, 80))
print(write("Bia", *bia, 80))
print(write("Bia", *read(), 80))
```

The second call didn't fail for lack of money: from what Bia had read, there was 100. It failed because the decision was made on a history that was no longer the latest. The third read again and got the right refusal. The next theorem says why this protects any rule that fits in one stream.

::: teorema Within one stream, the rule always holds
Let $I \subseteq S$ be the set of states that respect a rule, with $s_0 \in I$. Suppose that (1) every group of events is decided from $F(s_0, h_n)$ and is only stored if the stream still has exactly the $n$ events of $h_n$, and that (2) the decision only returns events that lead from a state in $I$ to another state in $I$. Then every committed state of the stream is in $I$.
:::

::: demonstracao
By induction on the number of writes. Before the first, the state is $s_0 \in I$. Suppose that after $k$ writes the history is $h_n$ and $F(s_0, h_n) \in I$. Write $k+1$ is only accepted if whoever decided had read all of $h_n$, by (1). By (2), the new events $g$ lead $F(s_0, h_n)$ to a state in $I$. By the cut theorem, that state is $F(s_0, h_n \cdot g)$, the state of the new history.
:::

The statement also shows the limit. It speaks of **one stream**. A rule that adds up two pots has no single number to compete for, and nothing in the proof protects it. That is why Overeem and co-authors treat it as a rule that a command appends to one stream only, and conclude that the design of the streams becomes more important [@overeem2021, p. 10]. When the operation really does need two, the subject becomes [aula:saga].

The refusal can be less abrupt. Khononov points out that the store knows which events came in between the read and the write, and that the business can decide whether they get in the way [@khononov2021, p. 111]. Two deposits in the same pot don't quarrel. Two withdrawals do. The theorem shows how to do this without losing the guarantee: apply the events that arrived, run the decision again on the new state and try the next number. Hypothesis (1) holds again, because the decision is now about the current history. The dangerous shortcut is a list of types that "never conflict", with no new decision. It is safe only when the rule survives the merge, the subject of the part "Break it on purpose".

Choosing the size of a stream is therefore a trade. A large stream protects more rules and causes more conflicts. A small stream lets people work in parallel and protects less. The question that decides is: **which data must be right together, at the same instant, for this rule to hold?**

## When an intermediate snapshot pays off
The lesson says that, with millions of events, you start from a snapshot. How many events apart? Microsoft's guidance is to balance the cost of storing snapshots against the time spent replaying [@azure2026]. A small model turns that balance into a sum. It belongs to this lesson, and it is there to reason with, not to predict your system.

Suppose that writing a snapshot costs $c_s$, reapplying an event costs $c_e$, and the stream is loaded $r$ times for each event stored. With a snapshot every $N$ events, a load reapplies between 0 and $N-1$ events, on average $(N-1)/2$. The cost per stored event is:
$$ g(N) = \frac{c_s}{N} + r\,c_e\,\frac{N-1}{2} $$

The first term falls with $N$, and the second rises. Treating $N$ as a real number, the derivative $-c_s/N^2 + r\,c_e/2$ is zero at
$$ N^* = \sqrt{\frac{2\,c_s}{r\,c_e}} $$

The square root has a useful consequence: getting the estimates wrong costs little. If the snapshot is four times dearer than you thought, the ideal interval only doubles. The program checks the formula by counting each operation, with $c_s = 200$, $c_e = 1$ and $r = 4$, all invented. The formula predicts $N^* = \sqrt{400/4} = 10$.

```python rodar
events, per_event, snapshot, reapply = 1000, 4, 200, 1


def cost(every):
    total = since_snapshot = 0
    for _ in range(events):
        since_snapshot += 1
        if since_snapshot == every:
            total += snapshot
            since_snapshot = 0
        total += per_event * since_snapshot * reapply
    return total / events


for every in [1, 5, 10, 20, 40, 1000]:
    print(f"snapshot every {every:>4}: {cost(every):>7.1f} per event")
```

```svg alt="A U-shaped curve. The cost per event falls from 48 with a snapshot every 5 events to 38 every 10, returns to 48 every 20 and reaches 83 every 40." legenda="Read from left to right. Too many snapshots cost writing, and too few cost replaying. The bottom of the curve is wide: between 5 and 20 the cost is at most 26% above the lowest, so a rough estimate will do."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M54 24V226H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M94 130L134 150L214 130L374 60" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="94" cy="130" r="6" fill="#6aaeff"/><circle cx="134" cy="150" r="9" fill="#facc15"/><circle cx="214" cy="130" r="6" fill="#6aaeff"/><circle cx="374" cy="60" r="6" fill="#6aaeff"/><text x="94" y="116" font-size="16" fill="#e6edf3" text-anchor="middle">48</text><text x="134" y="180" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">38</text><text x="214" y="116" font-size="16" fill="#e6edf3" text-anchor="middle">48</text><text x="366" y="46" font-size="16" fill="#e6edf3" text-anchor="middle">83</text><text x="94" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="134" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="214" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="374" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="219" y="270" font-size="16" fill="#e6edf3" text-anchor="middle">events between two snapshots</text><text x="62" y="36" font-size="16" fill="#e6edf3">cost per event</text></svg>
```

The model also suggests when **not** to use a snapshot. If the stream ends before $N^*$ events, no snapshot is ever taken. A shop order with eight events is replayed whole. Young treats the snapshot as a heuristic to avoid loading everything, not as part of the definition [@young2010, p. 33-34]. Start without it and measure the length of the streams.

There is a cost the model leaves out: the snapshot is a copy of the **interpretation**. If the evolve function changes, every old snapshot holds the result of the old code. Store in the snapshot the version of the code that produced it, and discard those that don't match. A snapshot can always be rebuilt, and that is what makes it safe.

## What has been measured, and the cost the model forgot
Three published measurements give a scale to the sum. None of them resembles a bank, so they serve as orders of magnitude.

| System | What was measured | Result |
|---|---|---|
| The OpenHands kit, for programming agents | Storing an event in a local file, over 39,870 real events | Median of 0.20 ms and 95th percentile of 0.31 ms |
| The same | Replaying the whole state | Median of 4.1 ms, and 18.9 ms in the longest conversation, with 358 events |
| Chronograph, from Erb's thesis | Replaying more than 20 million events on one machine | Under 45 seconds |

The first two rows come from [@wang2025, p. 13], and the last from [@erb2020, p. 243-244]. The reading is clear for short streams: replaying a few hundred events costs milliseconds, and a snapshot is a premature precaution.

Compare that with Khononov's rule of thumb: in most systems, replay would only become a nuisance after ten thousand events per aggregate, and in the vast majority of them an aggregate's average life would not pass a hundred [@khononov2021, p. 112]. The book doesn't say where the two numbers come from. The first is plausible. If the cost per event of the longest conversation above held steady, ten thousand would take about half a second, a lot for a screen and little for a nightly job. The advice that comes with it is worth more: before creating the snapshot, look again at the aggregate's boundary [@khononov2021, p. 113].

The thesis also measures what the earlier model left out: **space**. With a complete snapshot every 100 thousand events, the replay fell to 0.3 seconds at most. The 201 snapshots added up to 194 GB, for a log of 4.1 GB [@erb2020, p. 243]. That is 47 times the log. The cause is the size of the state, which grows with the history: the last snapshot alone took 1.53 GB.

The way out suggested in the thesis is to keep a single snapshot, replaced from time to time [@erb2020, p. 244]. It serves almost every read, which wants the present. Questions about the distant past pay for the whole replay, and whoever asks about last year can usually wait 45 seconds.

## Order matters more for deciding than for adding up
In the savings pot, adding in any order gives the same balance. The rule "it can't go negative", though, depends on order: withdrawing before saving is refused, and saving before withdrawing is accepted. The fold may be indifferent to order even when the decision isn't.

That difference sets the price of a fact that arrives late. If each event only adds a value to a state, inserting an event in the past means adding once. If order matters, everything that came afterwards has to be reapplied. Demaine, Iacono and Langerman studied the general problem, that of retroactive data structures. Undoing back to the point and redoing costs, in the worst case, a factor proportional to the number $r$ of operations after the change [@demaine2007, theorem 1]. And they prove that there is no general shortcut: there are structures with constant-time operations for which any retroactive version needs time proportional to $r$, in well-defined models of computation [@demaine2007, theorem 2].

For architecture, this becomes a design question. Before promising "if the fact arrives late, the system recalculates", find out whether the recalculation is an addition or a replay, and who has to be told about the new result.

## A faithful replay means storing what came from outside
The state machine hypothesis is broken by the most ordinary code: a decision that looks up a price, draws a random code or reads the clock. The repair is a single rule. **Everything that came in from outside becomes stored data, and the replay reads what was stored.**

```python rodar
def workflow(ask):
    rate = ask("rate")
    code = ask("draw")
    return f"bought at {rate} with code {code}"


def run(world, history=None):
    def ask(name):
        if history is None:
            return world[name]
        if name not in history:
            history[name] = world[name]
        return history[name]

    return workflow(ask)


monday, tuesday = {"rate": 1.27, "draw": 83}, {"rate": 1.31, "draw": 17}
print("Not stored, Monday: ", run(monday))
print("Not stored, Tuesday:", run(tuesday))
stored = {}
print("Storing, Monday:    ", run(monday, stored))
print("Replay on Tuesday:  ", run(tuesday, stored))
```

::: teorema Faithful replay
Take a program that is deterministic except for the answers it asks of the world. If at each request the replay returns the answer stored in the original run, in the same order, then the replay goes through the same states.
:::

::: demonstracao
By induction on the number of requests already answered. Before the first, the program is deterministic and starts from the same state: it reaches the same first request. Suppose the two runs coincide until they receive answer $k$. The next stretch doesn't consult the world and is deterministic, so it leads to the same state and to the same request $k+1$. The replay returns the stored answer, equal to the original one, and the equality carries over to $k+1$.
:::

The proof depends on the **code** being the same. If a new version adds a request in the middle, the replay of an old run looks for an answer that was never stored. It is the fourth side of the versions problem, and it affects anyone who keeps long workflows.

Microsoft's Durable Functions uses exactly this design: it records a history of events, rebuilds the workflow by replay and reuses the stored results of the tasks. The paper asks programmers to isolate non-determinism inside tasks and to limit the size of histories [@burckhardt2021, p. 4 of the PDF]. And it gives a warning that goes against a habit: delivering at least once and being idempotent is **not** enough when there is non-determinism. If the second run produces another effect, both remain, because they aren't duplicates of each other [@burckhardt2021, p. 5 of the PDF].

## A snapshot of several streams needs a consistent cut
With a single stream, any prefix is a state that existed. With several, that stops being true. Suppose a transfer that leaves one pot and enters another, with one event in each stream. Anyone who reads the first stream before the departure and the second after the arrival sees money that never existed.

::: definicao Consistent cut
A cut chooses a prefix of each stream. It is consistent when, for every event included, the events that caused it are included too.
:::

The definition comes from the study of distributed systems, and Erb's thesis takes it to event sourcing. When there is a single log, every rebuilt state is already consistent. When each entity has its own log, you have to store which events each one depends on and follow those dependencies to assemble the snapshot [@erb2020, p. 94]. Even a consistent cut may show something odd: a message already sent and not yet received appears as in transit [@erb2020, p. 116].

```python rodar
streams = {"k7": [("saved", 100, None), ("sent", -40, None)], "m2": [("received", 40, ("k7", 2))]}


def look(cut):
    total = sum(amount for s, n in cut.items() for _, amount, _ in streams[s][:n])
    causes = [cause for s, n in cut.items() for *_, cause in streams[s][:n] if cause]
    consistent = all(cut[s] >= n for s, n in causes)
    return total, "consistent" if consistent else "inconsistent"


for cut in [{"k7": 1, "m2": 0}, {"k7": 2, "m2": 0}, {"k7": 2, "m2": 1}, {"k7": 1, "m2": 1}]:
    print(cut, *look(cut))
```

The second cut adds up to 60 and is consistent: the 40 are on their way, and an honest report shows them as "in transit". The fourth adds up to 140 and is impossible. A store that numbers all events with a global position solves the reading problem, because cutting at a single position always gives a consistent cut, as long as the cause is stored before the effect. The price is one point through which every write has to pass.

# linhas
## Who owns each line of the program
The lesson's code has three owners. The `events` list belongs to the past, and nobody edits it. The `sign` dictionary and the `balance` function belong to the interpretation, and the team may change both any day. The filter by day belongs to the question. Almost all the hard problems appear when those owners get mixed up. The most studied one is the change of format, in which today's interpretation meets a past written in another language.

## Five techniques for a past in an old format
The study with 25 engineers found five techniques in use [@overeem2021, p. 13-15]. Overeem's thesis, which also includes the earlier work on data conversion, rates similar techniques on four qualities [@overeem2022, table 2.2].

| Technique | What it does | Who had used it, out of 25 | Reported price |
|---|---|---|---|
| Versioned events | Creates a new type and keeps the old one | 2 | Both versions spread through the code |
| Weak schema | Reads fields by name and accepts absence | 11 | Only handles small changes |
| Conversion on reading (*upcasting*) | Translates old into new before the fold | 12 | Functions pile up and weigh on reading |
| In-place transformation | Rewrites the stored events | 5 | Loses immutability and may lose data |
| Copy and transform | Produces a new stream and abandons the old one | 14 | Slow, and projections have to be rebuilt |

The numbers count who reported using each technique. The authors themselves warn that the sample doesn't let you say that the most mentioned is the recommended one [@overeem2021, p. 16]. Their advice is a ladder: start with versions and a weak schema, move to conversion on reading when that isn't enough, copy and transform when performance or maintenance demand it, and transform in place only where nobody needs immutability or an audit trail [@overeem2021, p. 15].

Conversion on reading, which the lesson showed, has a precise boundary. The thesis lists seventeen change operations, from the event to the whole store, and notes that merging two streams or moving an event between streams is beyond the reach of techniques that run while reading, because they see one stream at a time [@overeem2022, sections 2.4 and 2.5]. If the change you want is "one stream per person instead of one per pot", no conversion function will do it. You will have to copy.

## How to prove that a conversion is right
The works read describe conversion techniques, and none gives a criterion for saying that a conversion of events is right. The criterion below, the **faithful conversion**, is this lesson's own formulation. It adapts to the log an idea known from the evolution of relational databases, which appears shortly afterwards.

"We tested it with a few real events" is a good start, and it isn't a criterion. A criterion is that the new world, reading the converted history, reaches the same place as the old world, reading the original. That can be said with a square.

::: definicao Faithful conversion
Let $f_1 : S_1 \times E_1 \to S_1$ and $f_2 : S_2 \times E_2 \to S_2$ be the old and new evolve functions, $u : E_1 \to E_2$ the conversion of events and $\varphi : S_1 \to S_2$ the translation of states. The conversion is faithful when, for every old history $h$,
$$ \varphi(F_1(s_0, h)) = F_2(\varphi(s_0), u(h)) $$
where $u(h)$ converts event by event.
:::

::: teorema Checking one step is enough
If $\varphi(f_1(s, e)) = f_2(\varphi(s), u(e))$ for every state $s$ and every event $e$, then the conversion is faithful.
:::

::: demonstracao
By induction on the length of $h$. For the empty history, both sides are $\varphi(s_0)$. Assume the equality for $h$ and add $e$. The left side is $\varphi(f_1(F_1(s_0, h), e))$. By the step hypothesis, with $s = F_1(s_0, h)$, it equals $f_2(\varphi(F_1(s_0, h)), u(e))$. By the induction hypothesis, this is $f_2(F_2(\varphi(s_0), u(h)), u(e))$, which is $F_2(\varphi(s_0), u(h \cdot e))$.
:::

```svg alt="A square with four boxes. At the top, an old state leads to the next old state through the event in pounds. At the bottom, a new state leads to the next new state through the event in pence. Vertical arrows translate the state, multiplying by one hundred." legenda="There are two routes from the top left corner to the bottom right. If both always reach the same value, the conversion is right. Here, 70 pounds plus 50 pounds gives 12000 pence either way."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g stroke-width="2"><rect x="20" y="36" width="120" height="58" rx="9" fill="#2a3139" stroke="#a9b7c6"/><rect x="260" y="36" width="120" height="58" rx="9" fill="#2a3139" stroke="#a9b7c6"/><rect x="20" y="184" width="120" height="58" rx="9" fill="#173a30" stroke="#34d399"/><rect x="260" y="184" width="120" height="58" rx="9" fill="#173a30" stroke="#34d399"/></g><g font-size="18" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="80" y="71">£70</text><text x="320" y="71">£120</text><text x="80" y="219">7000</text><text x="320" y="219">12000</text></g><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M140 65H250"/><path d="M140 213H250"/></g><path d="M260 65l-11-6v12zM260 213l-11-6v12z" fill="#facc15"/><g stroke="#6aaeff" stroke-width="2.5" fill="none"><path d="M80 94V174"/><path d="M320 94V174"/></g><path d="M80 184l-6-11h12zM320 184l-6-11h12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M140 65H250"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M140 213H250"/></circle><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="200" y="54">+50 pounds</text><text x="200" y="202">+5000</text></g><text x="92" y="144" font-size="15" fill="#6aaeff">times 100</text><text x="308" y="144" font-size="15" fill="#6aaeff" text-anchor="end">times 100</text><text x="20" y="24" font-size="15" fill="#a9b7c6">before</text><text x="20" y="262" font-size="15" fill="#a9b7c6">after, in pence</text></svg>
```

The theorem swaps a test over infinitely many histories for a test over one step. When there are many states, a program can list the short histories and look for the smallest counterexample. The conversion below has a fault that teams really make: someone handled the types they knew and forgot the refund.

```python rodar
from itertools import product


def evolve_old(balance, event):
    kind, pounds = event
    return balance - pounds if kind == "withdrew" else balance + pounds


def evolve_new(balance, event):
    return balance + event["pence"]


def convert_wrong(event):
    kind, pounds = event
    return {"pence": pounds * 100 if kind == "saved" else -pounds * 100}


def convert_right(event):
    kind, pounds = event
    return {"pence": -pounds * 100 if kind == "withdrew" else pounds * 100}


def find_fault(convert):
    sample = [("saved", 10), ("withdrew", 3), ("refunded", 3)]
    for length in range(5):
        for history in product(sample, repeat=length):
            old, new = 0, 0
            for event in history:
                old = evolve_old(old, event)
                new = evolve_new(new, convert(event))
            if old * 100 != new:
                return history, old * 100, new
    return "no fault in 121 histories"


print("Wrong:", find_fault(convert_wrong))
print("Right:", find_fault(convert_right))
```

The smallest counterexample has one event, as the theorem announces: if there is a fault, there is a fault at some step. Listing 121 histories isn't a proof for every value. In this case the proof is short, because both functions are additions and multiplying by one hundred preserves additions. In less regular cases, the test enumerates and the person argues.

## Conversions compose, and the way back can be proved too
After five years, an event goes through four conversions in a row. Do you have to prove the whole row?

::: teorema A row of faithful conversions is faithful
If $u$ is faithful from version 1 to 2, with state translation $\varphi$, and $w$ is faithful from version 2 to 3, with translation $\psi$, then converting with $u$ and then with $w$ is faithful from 1 to 3, with translation $\psi \circ \varphi$.
:::

::: demonstracao
For every history $h$ of version 1, the faithfulness of $u$ gives $\varphi(F_1(s_0, h)) = F_2(\varphi(s_0), u(h))$. Apply $\psi$ to both sides. The faithfulness of $w$, applied to the history $u(h)$ starting from $\varphi(s_0)$, gives $\psi(F_2(\varphi(s_0), u(h))) = F_3(\psi(\varphi(s_0)), w(u(h)))$. Putting them together, $\psi(\varphi(F_1(s_0, h))) = F_3(\psi(\varphi(s_0)), w(u(h)))$.
:::

One detail of the statement needs attention: $w$ has to be faithful from **every** initial state the translation produces, not only from zero. The one-step criterion guarantees that, because it holds for every state. The consequence is welcome: each change is proved against the previous one, once, and nobody reopens the old ones.

During a gradual change of version, however, the way back is missing: the old machine receives a new event. Herrmann and co-authors faced the problem in relational databases, with several versions of the schema alive over the same data. The condition they prove for each operation of their language is going there and back without gain or loss: $\gamma_{\text{src}}(\gamma_{\text{tgt}}(D)) = D$, and the same in the other direction [@herrmann2017, p. 5 and 7 of the PDF]. When the operation loses information, they keep what would be lost in auxiliary tables.

Translated to events, you ask for a return function $v$ with $v(u(e)) = e$ for the old event. For the new one, $u(v(e'))$ loses what the old format can't express. The lesson of the auxiliary tables applies here: the conversion back must **carry along** what it doesn't understand, and never discard it silently. An old machine that reads a new event, ignores a field and stores the event again without it has erased a fact. Field-by-field compatibility rules, applied before publishing, are in [aula:schemareg].

## When no conversion exists
There are changes for which **no** faithful conversion exists. If the old event never recorded the reason for the withdrawal, a new version that requires the reason can only fill in "unknown". Overeem and co-authors note that the schema of an event store is implicit, encoded in the functions that read it [@overeem2021, p. 10 and 13]. That keeps the gap invisible until the day someone asks. An explicit "unknown" is better than an invented value that nobody can tell from the real ones.

The problem has a longer history than the name event sourcing. At UFRGS, in Brazil, Galante proposed in 2003 a model that joins time and versions to manage, in a uniform way, the history of the data and the history of the schema itself, with a prototype and an operational semantics for part of the model [@galante2003]. The lesson drawn here is direct: the schema has a past too, and it deserves to be kept with the same care.

## Changing the format while the system is running
Conversion on reading deals with new code reading old events. The opposite direction is missing. In a gradual change of version, machines with old and new code work together for a while. The first new machine stores an event in the new format, and an old machine has to read it. Overeem's thesis describes this cohabitation as the complication that comes with a rolling upgrade, and matches each conversion technique with the strategies that avoid downtime [@overeem2022, section 2.6].

The route that survives in both directions has three releases, not one:

1. The code learns to **read** the new format and keeps storing the old one. Wait until no old machine is left.
2. The code starts to **store** the new format. Whatever is running already knows how to read it.
3. The conversion of the old format stays in place while there are old events, which may be for ever.

The order matters because of the way back. If the second release fails and you return to the first, the new events already stored are still readable. A team that put reading and storing into a single release finds out, on the way back, that the history has events the restored code doesn't understand, and there is no migration that undoes them without touching the past.

Copying and transforming has another difficulty: while the copy runs, events arrive. You have to copy, catch up with those that arrived and only then switch. In the experiment reported in the thesis, done on a small scale with a copy and two parallel installations, no downtime was observed, and the conversion took longer than expected because the query store had to be rebuilt as well [@overeem2022, p. 38]. Set time aside for both rebuilds.

## Storing the request, the fact or both
The lesson's program stores facts. An alternative is to store the requests and run them again. Erb's thesis notes that, with deterministic logic, storing both is redundant for rebuilding the state. It assumes that requests are shorter, and its own measurement shows almost a tie: over 6.6 million entries from a simulated social network load, 1.4 GB of requests and 1.3 GB of events [@erb2020, p. 241]. The difference is that rebuilding from requests runs the **decision** again, and rebuilding from events only applies the result [@erb2020, p. 108 and 115].

That changes what a code correction means. If the decide function had a fault that approved withdrawals without enough money, a replay of requests, with the corrected code, refuses the old withdrawal. The money, however, has already gone. A replay of events keeps the withdrawal, and the negative balance shows up for someone to deal with. For a system that records what took place in the world, the event is the record. The request is useful beside it, as an explanation of intent and refusal, and never in its place.

## Personal data: three designs and what each one promises
The lesson took the name out of the event and put it in a separate table. The study by Overeem and co-authors found that separation in an identity system, and in two others it found anonymisation or removal, which mean rewriting events [@overeem2021, p. 12]. There is a third design: encrypt the personal data with one key per person and, on a request for deletion, destroy the key. Microsoft's documentation describes this option and warns about the cost on every read and write and about key management [@azure2026].

The idea has an academic origin. In 1996, Boneh and Lipton proposed using encryption to **forget**: instead of erasing a file from every backup tape, the system forgets the key, and the copies turn into noise. They note that everything then depends on making sure that only the latest key remains accessible [@boneh1996, p. 1 and 3].

```python rodar
import hashlib
import hmac

keys = {"k7": b"a toy key"}


def scramble(person, n, data):
    tape = hmac.new(keys[person], str(n).encode(), hashlib.sha256).digest()
    return bytes(a ^ b for a, b in zip(data, tape))


events = [
    ("k7", 1, 100, scramble("k7", 1, b"Rosa Lima")),
    ("k7", 2, -30, scramble("k7", 2, b"Rosa Lima")),
]


def statement():
    balance = sum(amount for _, _, amount, _ in events)
    person, n, _, hidden = events[0]
    name = scramble(person, n, hidden).decode() if person in keys else "unreadable"
    return name, balance


print("Before:", statement())
del keys["k7"]
print("After:", statement(), "| events intact:", len(events))
```

The program is a toy, with hand-made encryption so that it fits on the page. In a real system, use a reviewed cryptography library, with authentication, and a key vault.

What is this worth in law? The LGPD, Brazil's data protection law, says that anonymised data is no longer personal data, unless the process can be reversed with reasonable effort or by the holder's own means, and tells you to consider cost, time and available technology [@lgpd2018, art. 12]. It calls pseudonymisation the processing in which the link to the person is still possible with information kept separately [@lgpd2018, art. 13, § 4]. So while the table or the key exists, the event with `k7` is personal data.

The most recent European guidance is about blockchain, and its reasoning matters for any record that doesn't change. The European Data Protection Board recognises that deleting the key makes the content unintelligible, with three caveats: the algorithm may be broken in time, the key may already have leaked, and encrypted data is still personal data [@edpb2026, para. 51]. The recommendation is not to store personal data in clear text, encrypted or hashed directly on the blockchain, and to keep it outside [@edpb2026, para. 104]. An event store differs in one point that helps: it has an owner, who can copy and transform a stream. A public chain doesn't.

NIST's guideline on sanitising media, revised in September 2025, treats destroying the key as a legitimate technique, *cryptographic erase*, and lists conditions. Three of them fail many event systems [@nist2025, p. 11-13]:

- **The data was never in clear text in that place.** Encrypting today a log that spent two years with readable names doesn't erase the old copies.
- **The key is good and was properly generated,** with at least 128 bits of security and randomness to match.
- **Every key along the path has been destroyed.** If a master key encrypts people's keys, a backup of the vault brings them back.

The guideline also recalls that some data stays sensitive for decades, and that the encrypted text is still there waiting for a future attack [@nist2025, p. 13]. It is about media, and applying it to an event store is this lesson's inference. How to store and rotate keys is in [aula:cripto], and the person's request, in [aula:titular].

The books diverge here too. Khononov presents the destroyed key as the answer for when the law requires erasure [@khononov2021, p. 114]. Kleppmann is more sceptical: there are copies on disks, in file systems and in backups, and deleting usually means making recovery harder, more than making it impossible [@kleppmann2017, p. 463-464]. The reservations of the European board and of NIST are closer to the second.

This lesson's reading, which doesn't replace that of the legal team, is the following order of preference. First, don't put personal data in the event. Second, if it is indispensable, use one key per person and treat destroying the key as part of the process, with a record of it and with backups included. Third, keep the copy-and-transform routine for a stream ready, because some day a name will end up in the comments field.

# quebre
## The replay that changes the past
The lesson's failure is loud: a field is missing, and the program stops. The more expensive one stays silent. It happens when the evolve function contains a business rule that changes over time. The pot earns 1% up to day 10 and 2% afterwards. The figures are invented.

```python rodar
events = [("earned", 10000, 5), ("earned", 10000, 15)]


def rate_today(day):
    return 2


def rate_at_the_time(day):
    return 1 if day <= 10 else 2


def interest(rate):
    return sum(base * rate(day) // 100 for _, base, day in events)


print("Paid at the time:", 100 + 200)
print("Replay with today's rule:", interest(rate_today))
print("Replay with the rule of the time:", interest(rate_at_the_time))

stored = [("earned", 100, 5), ("earned", 200, 15)]
print("Replay of the stored amount:", sum(amount for _, amount, _ in stored))
```

The replay with today's rule returns 400 and rewrites a payment that has already been made. Fowler separates three reasons for changing the code: a new feature, a defect fix and a rule that varies over time. Only the third forces the model to know which rule applied on each date [@fowler2005]. There are two ways out, and they say different things:

- **Store the rule with its dates.** The replay recalculates with the rate of the day. It suits you when you want to be able to ask "what if the rate had been different?".
- **Store the result in the event.** The event says "earned 100", and the fold only adds. It suits you when the amount was communicated, paid or declared, and stopped being a calculation to become a fact.

For money that has already gone out, the second is safer. The test for choosing is to ask: **if the code had a defect that day, was what really happened the right amount or the wrong one?** If the customer received the wrong amount, the wrong one is the fact, and the correction is another event.

## Effects on the outside don't repeat
A replay that sends an email again is the classic example. Fowler proposes that every conversation with external systems should go through a gateway that knows whether the processing is real or a repeat [@fowler2005]. The external query is more treacherous than the message sent. If the event asked for the dollar rate on day 5 and the replay happens on day 20, the rate will be a different one. The way out is to store the answer received as part of the fact, or to query a service that can answer by date.

The design in the opening definition avoids both cases at the root: the evolve function talks to nobody. The external effect starts from a new event, processed once, with the position stored. The parts of that route are in [aula:outbox] and [aula:idem].

## The rule that doesn't fit in one stream
"Each person has only one pot" looks like a small rule. With one stream per pot, two simultaneous requests create two different streams. Both take number 1, each in its own, and there is no conflict. The read model that would list the person's pots is behind at exactly that instant. Overeem and co-authors report the stumble: teams use the result of a query to decide inside the write side, and the query hasn't seen the recent events yet [@overeem2021, p. 12].

This problem has a general result. Bailis and co-authors ask when two parties can decide without talking and still preserve a rule. The answer is a necessary and sufficient condition, which they call invariant confluence: any two valid states, reached separately from a common ancestor, must remain valid once merged [@bailis2014, theorem 1]. If the condition fails, no implementation, however clever, avoids coordination.

| Rule | Operation | Can they decide separately? |
|---|---|---|
| Unique value | Choosing a specific value | No |
| Unique value | Receiving any value | Yes |
| Balance above a minimum | Adding | Yes |
| Balance above a minimum | Subtracting | No |
| Reference to something that exists | Inserting | Yes |
| Reference to something that exists | Deleting the target | No |

The table summarises part of the paper's classification [@bailis2014, table 2]. "One pot per person" is the first row. The program looks, for a rule and two sets of operations, for a pair that each side approves and the merge rejects:

```python rodar
from itertools import product


def find_conflict(rule, from_a, from_b, start=(50, 50)):
    a, b = start
    for x, y in product(from_a, from_b):
        alone = rule(a + x, b) and rule(a, b + y)
        if alone and not rule(a + x, b + y):
            return f"conflict: {x} and {y}"
    return "no conflict in the sample"


def positive_sum(a, b):
    return a + b >= 0


def each_positive(a, b):
    return a >= 0 and b >= 0


print("Sum, withdrawing: ", find_conflict(positive_sum, [-60, -100], [-60, -100]))
print("Sum, saving:      ", find_conflict(positive_sum, [10, 60], [10, 60]))
print("Each, withdrawing:", find_conflict(each_positive, [-30, -50], [-30, -50]))
```

The third line points to a design exit. The rule about the sum can be exchanged for a quota for each pot, with the quotas adding up to the limit. If each stream respects its quota, the sum respects the limit, and each stream fits the theorem about the rule again. The price is refusing someone whose quota has run out while there is some left in the other.

For rules that can't be divided, four answers are honest. Change the boundary, with one stream per person. Reserve the name in a table with a unique key, in the same transaction as the first event, if everything is in the same database. Accept the duplicate and deal with it later as a business exception, with a deadline and an owner. Or recognise that the subject calls for an ordinary table, not event sourcing.

## The test that suits the design, and what it can't see
Because decide and evolve are functions, a rule can be tested with no database and no queue: given this history, when this command arrives, then these events come out. Microsoft's documentation recommends this form and points out that it doesn't replace integration tests for projections, repeated messages and schema evolution, an extra surface compared with a table-based system [@azure2026].

The blind spot of that test is the invented history. Whoever writes the "given" writes clean events, in the current format. The defects live in streams from years ago, with types that nobody remembers. A cheap complement is to keep, without personal data, one stream from each period and require the new code to reach the same state as the old. It is the faithful conversion of the previous part, applied to a sample.

## What the studies measure and what they don't
The available evidence is thinner than the confidence of either side of the debate. Five studies help, each with a limit.

**Interviews.** Of the 19 systems studied by Overeem and co-authors, none had gone back to a current-state model, and almost everyone said they wouldn't use event sourcing in every system [@overeem2021, p. 5]. The first fact sounds like praise, and calls for caution: people were recruited in event sourcing communities and volunteered. Those who gave the technique up were hardly likely to be there. The authors acknowledge the risk of having heard a particular group and say that they didn't reach saturation [@overeem2021, p. 4 and 16].

**Code.** Alongi and co-authors built versions of small applications with and without event sourcing, to study how well a system can be observed from outside. The number of lines grew by 26.9% and 36.5% on the two sides of the client and server application, and by 93.7% in the service-based application. The maintenance measures didn't change in any important way [@alongi2022, p. 2146]. The text warns that the cases are simple, and that in larger architectures the cost should be higher. Lines of code measure the size of the work, not the value of the history kept.

**Public questions.** Laigner and co-authors read by hand a sample of 628 questions out of more than 8,000. Changes in event formats account for 20.59% of the questions about schemas and 5.02% of the total [@laigner2024, p. 1 and 27]. A forum shows where people get stuck, not how often the problem occurs in mature systems.

**Repositories.** Özkan and co-authors analysed 2,502 open domain-driven design projects. CQRS was the main style of 285 of them, 11.39%, behind layers and clean architecture. CQRS and event sourcing stand out among the most active projects [@ozkan2026, p. 27 and 29]. The style was assigned by a language model, event sourcing has no count of its own, and a very active project may be a library that teaches the pattern. The study shows presence, not results.

**Production.** The OpenHands team compared for 15 days the old and the new version of its system, the latter with event sourcing. Errors attributable to the system fell from 78 to 30 per thousand conversations [@wang2025, p. 12]. It is tempting to credit the fall to the pattern. The text itself attributes it to the end of network communication between two components. The new version changed many things at once, and the comparison isolates none of them. What it supports is more modest: in that system, with short streams, storing events had no noticeable performance cost.

::: limite What still has to be measured
In this search we found no controlled experiment comparing the total cost of maintaining the same system with and without event sourcing over several years. The phrase "event sourcing pays for itself in time" is, today, professional experience. Treat it as a hypothesis to test in your own context.
:::

## Correcting backwards: compensate or recalculate
::: debate Three ways of dealing with a wrong fact
**Young** defends the reversal: the wrong event stays, and another undoes it. The final state is the same as that of someone who never made the mistake, and the trail shows that the mistake existed [@young2010, p. 31].

**Fowler** also describes the retroactive route: finding out what would have happened if the right event had been in place, by undoing or redoing from that point [@fowler2005].

**Erb** gives the two separate names. Retrospection only reads the past. Retroaction changes the past and recalculates what came afterwards, and it should produce a new log, like an alternative branch, without touching the original. He lists the difficulties: later decisions may no longer be valid, external effects don't come back, and a person might not even have made the request had they seen a different state [@erb2020, p. 117-121].
:::

All three are right about different questions. For the official record, compensate: other people have already acted on what was there. To answer "how much did we overpay because of the defect?", create the alternative branch, compare and throw it away. The difference between the two results becomes the amount of **one** adjustment event in the official record. Retroaction works out the figure, and compensation records it.

## The correction stays, and so does the name of whoever got it wrong
Compensating preserves the trail. The trail has an author, and almost no design asks what happens to that person. The seed bank, the people and the numbers in this scene are fictional.

A seed bank keeps 11,000 lots in cold storage. Each lot is a stream of events. In March, the history screen was opened to partner institutions, with every field showing. Look at what changed:

| | Before March | After |
|---|---|---|
| Label corrections recorded per month | 26 | 9 |
| Wrong labels with **no** correction, in the yearly check | 5 in 400 lots | 14 in 400 lots |

Clotilde, the director, put the first row on a slide: "errors fall by 65%". The second row arrived in August. Hidden mistakes had gone from 1.25% to 3.5% of the lots checked. It is a small sample from one place, and it points to an uncomfortable explanation. People had not started making fewer mistakes. They had started reporting fewer.

### Lot 3107
Two years earlier, Nélio swapped the labels of two beans. He noticed the same day and recorded the correction, as the method asks. Forty grams had already gone out to three partners, who were told. The event says: `IdentificationError, responsible: Nélio`.

In April, a visitor opened the lot and joked: "ah, you're the Nélio from 3107". Since then, he has noted swaps in a paper notebook and fixed the label without recording anything. Two colleagues do the same. He also went to Edvaldo, who maintains the system, and asked: "delete that row, I already corrected it".

Edvaldo replied that events are not deleted. That is true, and it does not answer what Nélio said.

- **Nélio** is protecting his own name. The honest correction, made on the day, has become the only thing the partners know about him.
- **Edvaldo** is protecting the promise of the log. If he rewrites one row on request, what reason will he have to refuse the next?
- **Eunice**, the curator, is protecting the science. Three partners sowed those seeds. In 2031, somebody will ask why two harvests differ, and the answer is in 3107.

### What a curtain showed in a factory
Ethan Bernstein followed a mobile phone factory in China where everything was in plain sight, on purpose. The teams hid from their supervisors the improvements they invented. Four lines chosen at random, counting each shift as one, were given a curtain around them. Defect-free output rose by as much as 10% to 15% after the first week and stayed ahead of the other 28 for five months [@bernstein2012, p. 20 to 22 of the manuscript]. Notice what the curtain did **not** remove: each line's output was still measured, hour by hour. The audience went, and the result stayed.

A meta-analysis of 94 samples on electronic monitoring at work points the same way. It found no evidence that monitoring improves performance, and linked it to more stress. Where the monitoring was more transparent and less invasive, attitudes were better [@ravid2022]. We read the abstract of that one.

That is one factory and many kinds of surveillance, and none of them is an event log. Bernstein warns that the single site is his study's largest limitation [@bernstein2012, p. 40 of the manuscript]. The bridge is ours: a history built to explain values becomes the monitoring of people on the day the screen shows the name.

### The fact and the signature are two pieces of data
| Way out | What is lost |
|---|---|
| Delete the event | the explanation of three sowings, and the word of the log |
| Leave it as it is | the corrections nobody will record any more |
| Keep in the event the fact and an authorship code; the name lives in another table, opened for a reason | conversion work, and direct contact between partner and technician |

Eunice signed the third. The event is now called `LotReclassified` and states the reason, the date it went out, the date of the correction and the partners who were told. In place of the name goes `author: p17`. The 212 old streams are copied and transformed. By the criterion in the next part, nothing is lost: as long as the table exists, `p17` leads back to the person. For the same reason, `p17` is still personal data about somebody who works there, and [aula:titular] applies to them too.

The price was written down. It is three weeks of Edvaldo's time. A partner's question now goes through Eunice's desk, and takes a day longer. And the rule does not grant anonymity. Whoever is investigating a pattern of swaps asks for the name, says why, and the request also becomes an event. If the pattern belongs to one person, the conversation is with them, in private.

By November, corrections were back to 22 a month. It may have been the code, and it may have been Clotilde, who explained in a meeting why she had withdrawn the slide. The two things changed together, and nobody there can separate them.

::: exercicio Write the correction that will stay for ever
You recorded 4 °C in a cold room that was at 14 °C, and noticed three days later. Two lots have already gone out. Write the correction event, in up to five fields, and the message to whoever received the lots, in up to four sentences.
:::
::: solucao
The event: `TemperatureCorrected; reading of 6 May; from 4 to 14 °C; reason: read the neighbouring sensor; lots affected: 812 and 840`. Authorship goes in by code, as in any event.

The message: "Lots 812 and 840 spent up to three days at 14 °C, and not at 4 °C as we told you. The mistake was mine, in reading the sensor. We do not yet know whether germination has dropped; the test comes out on the 20th. Until then, I suggest not sowing the whole lot."

**Marking, from 0 to 5.** The event gives the old value, the new one and the reason, with no adjective about the person (2). Connects the mistake to whoever was affected (1). The message owns the mistake in front of those who need to know (1) and separates what is known from what is still unknown (1). Lose a mark for writing "there was an inconsistency".
:::

**One step up.** When a principal reviews any permanent history, she asks "who appears here, to whom, and until when?". She asks before the first event, because afterwards it costs 212 copies. A director looks at her own slide. She was the one who rewarded the falling number, and for five months those who kept quiet looked better than those who recorded. Before celebrating fewer errors, she now asks for the second row of the table.

## Immutable up to what point?
Of the 19 systems studied, 8 never changed an event, 3 allowed cut-offs with a copy kept for ever, and 8 changed events on some occasions [@overeem2021, p. 6-7]. The fact troubles anyone who teaches immutability as a commandment. It isn't a licence either. The authors record that the systems in the last group don't meet the goal of a complete audit trail.

Between the extremes there is a position defended by one of the experts interviewed in the thesis: **functional** immutability. The event may be rewritten, as long as the business information remains [@overeem2022, p. 39-40]. The idea is useful and needs a criterion, because saying "the information remained" costs little, and checking it costs a lot. The faithful conversion, with a way back, is a candidate: if the old event can be recovered from the new one, nothing was lost. If it can't, the rewrite erased something, and the backup has to exist.

Pruning the log, for space or by law, has a cost that Erb states plainly: it is always a lossy operation, because some rebuild is no longer possible [@erb2020, p. 106]. Before pruning, write down which question about the past you are giving up, and who agreed to it. Kleppmann adds when space becomes a problem: a small set of data, changed all the time [@kleppmann2017, p. 463]. The position of a bus every five seconds is a poor candidate for eternal history.

# agora
Try each one on paper before opening the solution. They get harder as they go.

::: exercicio Two dates, two answers
A pot has three events: saved 200 (happened on day 1, recorded on day 1), withdrew 50 (happened on day 4, recorded on day 6) and saved 30 (happened on day 5, recorded on day 5). What was the balance on day 5 according to what the bank knew on day 5? And according to what is known today?
:::

::: solucao
On day 5, the bank knew the events recorded by then: 200 and 30. The balance shown was **230**. Today all of them are known, and all three happened by day 5: 200 minus 50 plus 30 gives **180**. If a withdrawal of 220 was authorised on day 5, the decision was right with the information of the time. The next question is a business one: who bears the difference?
:::

::: exercicio How many events apart
Writing a snapshot costs 800 units, reapplying an event costs 2, and each stored event causes 2 loads of the stream. Work out the ideal interval and the cost per event. Then say what changes if the snapshot becomes four times cheaper.
:::

::: solucao
$N^* = \sqrt{2 \cdot 800 / (2 \cdot 2)} = \sqrt{400} = 20$. The cost is $800/20 + 2 \cdot 2 \cdot 19/2 = 40 + 38 = 78$ per event. With the snapshot at 200 units, $N^* = \sqrt{100} = 10$, and the cost falls to $20 + 18 = 38$. The snapshot became four times cheaper, and the interval fell by half, not to a quarter: that is the effect of the root.
:::

::: exercicio The conversion that doesn't exist
The old event says "the balance is now $x$". The new one has to say "the balance changed by $d$". Show that no function that looks at one event at a time can do this conversion. What would solve it?
:::

::: solucao
The evolve functions are $f_1(s, x) = x$ and $f_2(s, d) = s + d$, in the same unit, so $\varphi(s) = s$. The one-step condition asks for $x = s + u(x)$ for every $s$. With $s = 0$, $u(x) = x$. With $s = 1$, $u(x) = x - 1$. The two can't hold together.

That brings down the one-step condition. It remains to see that faithfulness itself fails. Consider the histories $\langle 5 \rangle$ and $\langle 3, 5 \rangle$, starting from zero. Both end at 5. The new one needs $u(5) = 5$ from the first and $u(3) + u(5) = 5$ from the second, with $u(3) = 3$ from the history $\langle 3 \rangle$. That would give $8 = 5$.

The way out is a conversion with memory, which goes through the stream in order and works out $d = x - s$ from the previous balance. It works when reading the whole stream and doesn't work for anyone reading from the middle, which affects snapshots and consumers. That is why, in this case, copying and transforming once is usually better.
:::

::: exercicio Two right versions and a broken rule
The bank promises that the sum of a person's two pots never goes negative, and allows one of them to do so. It is the example Berenson and co-authors used in 1995 to show a database anomaly, write skew [@berenson1995, p. 9 of the PDF]. Each pot is a stream with an expected number. Build a run in which no conflict happens and the promise is broken. Then propose two repairs and give the price of each.
:::

::: solucao
Both pots hold 50. Request A reads both, adds up 100 and withdraws 100 from the first. Request B reads both at the same time, adds up 100 and withdraws 100 from the second. A stores event 2 in the first stream, and B stores event 2 in the second. No number was contested. The final sum is $-50 + (-50) = -100$.

The theorem about the rule hasn't been contradicted: it requires the decision to depend on one stream only, and here the decision read two and protected one.

**Repair 1:** one stream per person, with both pots inside. The rule now fits the theorem. The price is conflict between operations that used not to touch each other.

**Repair 2:** each withdrawal also checks the number of the stream that was only read, in the same transaction. The price is that the two streams have to live in the same database, which limits how the data can be divided.
:::

::: exercicio When inserting in the past costs one addition
**(a)** Prove that, if $f(s, e) = s + v(e)$, where addition is associative and commutative, inserting an event at any position of the history gives the same state as adding it at the end. **(b)** Change the function to $f(s, e) = \max(0, s + v(e))$, in which the balance never goes below zero. Show with a counterexample that the result of (a) no longer holds. **(c)** Say what this changes in the choice of how to handle a late event.
:::

::: solucao
**(a)** By the definition, $F(s_0, \langle e_1, \dots, e_n \rangle) = s_0 + v(e_1) + \dots + v(e_n)$: the induction is immediate, because each step adds one term. With the event $e$ inserted after position $k$, the sum has the same terms in another order. Associativity and commutativity let you take $v(e)$ to the end. So both states equal $F(s_0, h) + v(e)$, and the work is one addition, with nothing replayed.

**(b)** Start at 0 with the values $-5$ and $+10$. The first step gives $\max(0, -5) = 0$, and the second gives 10. Add $+5$ at the end: 15. Insert $+5$ at the start: 5, then 0, then 10. The results are 15 and 10.

**(c)** In case (a), the late event goes in at the end with the right date, and the current state is correct at once. In case (b), everything from the insertion point has to be reapplied. The cut at zero discards information, and order starts to matter. A team that knows this difference tries to keep the state in a form that only adds, for example the total saved and the total withdrawn separately, and applies the cut when displaying.
:::

::: exercicio Deciding together or separately
For each rule, say whether two streams can decide without talking, and give a counterexample or an argument. **(a)** No course goes above 40 enrolments, and each desk has a stream of its own. **(b)** Every receipt has a different number. **(c)** Receipts are numbered one by one, with no gap. **(d)** Every enrolment points to a course that exists, and courses are never deleted.
:::

::: solucao
**(a)** No. With 39 enrolments, each desk accepts one and reaches 40, which is valid. Together, that makes 41. Quotas per desk solve it, at the price of refusing at one while there is room at the other.

**(b)** Yes, if the rule accepts any number. Each desk uses a range or a prefix of its own, and the merge has no repeats.

**(c)** No. Both desks start from 7 and issue 8. If one of them uses 9 as a precaution, its sequence has a gap, invalid on its own. The demand for no gaps is what forces coordination, and it is worth asking the tax team whether it is really required.

**(d)** Yes. Each valid side already has the course, and merging only adds. If courses could be deleted, one desk would delete while the other enrols.
:::

::: exercicio Replaying with the new version
A workflow stored the answers to two requests: rate and code. The new version of the program also asks for the customer's limit, **between** the two. The system reads the stored answers by order, not by name. **(a)** What happens when an old run is replayed? **(b)** Does reading by name solve it? **(c)** Propose a team rule that avoids the problem.
:::

::: solucao
**(a)** The new program makes the second request, "limit", and receives the second stored answer, which is the code. There is no error: one number takes the place of another. It is the worst kind of failure in this lesson.

**(b)** In part. By name, the code is found, and the limit isn't. The system notices the absence, which is already better. But looking up the limit **now** for a run from months ago mixes periods. The replay theorem doesn't apply, because the program has changed.

**(c)** Mark each run with the version of the program in which it started, and finish it in that version. When you have to change in the middle, store the change itself as a request: "does this run use the new rule?", with a stored answer. Old runs hold the answer "no" and stay faithful.
:::

## A research plan that fits in one semester
**Question.** In open projects that use event sourcing, how do event formats change over time, and which of the five techniques appears in each change?

**Method.** Choose from 10 to 20 public repositories with at least two years of history. Extract from git each change to the event classes. Classify each one by the seventeen operations in Overeem's thesis [@overeem2022, table 2.1] and record the technique used. Two people classify a sample separately, and you report the agreement.

**Threats to validity.** An open project may be a demonstration with no production data, and then nobody needs to convert anything. Exclude those that show no sign of real use, and say how you decided. Searching by library name favours certain languages.

**What the result lets you say.** The frequency of each operation in that sample, and whether changes across streams, which conversion on reading can't reach, are rare or common.

# lembrar
## How to decide whether the history is the state
The works read offer no numerical rule. The table below is this lesson's own synthesis, to guide the conversation.

| Question | Points to event sourcing | Points to state with a trail |
|---|---|---|
| Does anyone act on the past? | They recalculate, dispute or explain amounts | They only look up who changed what |
| Is the vocabulary mature? | Business people already name the events | The names change every month |
| Does the rule fit in one stream? | Almost always | Many rules cross entities |
| Can personal data stay outside? | Yes, by reference | It is at the centre of the record |
| Who maintains the old formats? | There is a stable team | The team changes with each project |

Two answers in the right-hand column already call for a serious conversation. Microsoft's guidance goes the same way: for most systems, and most parts of a system, the traditional model is enough, and migrating in or out is costly [@azure2026].

## When it doesn't pay off, with what the data lets you say
The absence of a comparative study doesn't force anyone to decide in the dark. Five situations weigh against it, each with a different kind of support.

1. **The past has a single question, and it is "how much was it?".** A table with versions kept by the database answers it, and has been a standard feature since 2011 [@kulkarni2012, p. 38]. *Support: a standard.*
2. **The rules cross entities and can't be divided.** Coordination comes back through another door, and the benefit of the independent stream disappears [@bailis2014, theorem 1]. *Support: a proof.*
3. **The domain is still changing its names.** Practitioners report that an event stored too early becomes a conversion for ever [@overeem2021, p. 13]. *Support: reported experience.*
4. **The personal data is the record itself.** A medical file or a customer register doesn't fit "keep it outside the event". The store is still possible, and all the care of the earlier part becomes compulsory. *Support: a reading of the law and the guidelines.*
5. **The team is small and passing through.** The code study shows from 27% to 94% more lines in small applications [@alongi2022, p. 2146]. In a small system, that is a large share of the work. *Support: two cases.*

Performance isn't on the list. The measurements found don't point to it as an obstacle in short streams, and the cost of storing is low. Anyone who turns down event sourcing "because it's slow" does so for the wrong reason, and is usually thinking of replaying long streams or rebuilding screens.

## A disagreement that changes the schedule
::: debate Starting with events or arriving at them
**Fowler (2005)** writes that it is very hard to fit parallel models and retroactive events later into a system that wasn't born with event sourcing. If there is a reasonable chance of needing them, it is worth building it from the start [@fowler2005].

**Practitioners interviewed in 2021** say the opposite. One of them prefers always to start without event sourcing and adopt it only when the domain model inspires confidence. Another treats mature knowledge of the domain as a prerequisite [@overeem2021, p. 7 and 13].
:::

The gap narrows once you see what each one fears. Fowler fears losing the history that nobody kept. The practitioners fear storing for ever a history badly told. A middle position, which is this lesson's suggestion, serves both: start with state tables and store from day one, in the same transaction, a record of business facts with the date they happened and the date they were recorded. While the vocabulary matures, that record is a trail. If it proves its worth, it can be promoted to source of truth, and the past will already be there.

## What is still open
::: aberto Changing events that cross teams
**Why it is open.** Laigner and co-authors found no systematic way of managing schema changes in events between microservices, and they classify automatic support as an open and complex problem [@laigner2024, p. 27].

**How to investigate.** Take the criterion of the faithful conversion and write a tool that receives the two evolve functions and looks for counterexamples at each proposed change. Compare it with the field-by-field compatibility rules that serialisation formats already offer. **Data:** real changes from open repositories, with planted faults. **Threat:** a planted fault may be simpler to find than a real one.

**What would change the conclusion.** If the field rules catch almost all the faults, the semantic criterion doesn't pay for itself.
:::

::: aberto Replaying safely for an audit
**Why it is open.** The same study shows people trying to reproduce past behaviour from events, and concludes that current technology gives too little support for it [@laigner2024, p. 31-32].

**How to investigate.** Measure, in a test system, how many repeated runs differ from the original as you control the sources of variation one at a time: clock, external query, order between streams and version of the rule. **Threat:** a test system has fewer sources of variation than a real one, so the result is a lower bound.
:::

::: aberto Forgetting without destroying the evidence
**Why it is open.** Schwarzkopf and co-authors propose that the database itself should propagate the withdrawal of a person's data to everything derived from it, and list difficulties left for research, such as data that belongs to more than one person [@schwarzkopf2019, sections 2.1 and 2.3]. In an accounting record, the duty to keep data comes on top.

**How to investigate.** Choose a fictional stream with transfers between two people, delete one of them with each of this lesson's three designs and measure what still allows her to be identified again. **Threat:** the measure depends on the auxiliary data the investigator imagines, and failing to identify someone doesn't prove anonymity.
:::

::: aberto Changing the past in a distributed system
**Why it is open.** Erb shows retroaction in an isolated service, with a single timeline. For a system with many logs, parallel work and non-determinism, he leaves to future research both running it and explaining the result to programmers [@erb2020, p. 258].

**How to investigate.** Take two fictional services, change an event in the first and classify what happens to each event of the second: still valid, changed in value or no longer meaningful. Compare it with the classification made by business people. **Threat:** the causal relation the system records doesn't include what a person saw on the screen before acting.
:::

::: aberto Changing the event and the screen at the same time
**Why it is open.** Overeem points to the interaction between format changes in the event store and in the derived databases as a new topic that needs more study [@overeem2022, p. 182].

**How to investigate.** Start from a set of event changes and measure what fraction can be absorbed in the projection alone, without touching the event. Two of the three experts in the thesis say that there are many [@overeem2022, p. 40]. **What would change the conclusion:** if it is almost all of them, the discussion about conversion techniques matters less than it seems.
:::

What would make this lesson change its position? A study that followed pairs of similar systems for years and showed that the cost of keeping old formats is lower than feared, or a tool that made faithful conversion something you could check every day. Until then, event sourcing is justified by a business question about the past, within a small boundary, with someone responsible for reading what has already been written.
