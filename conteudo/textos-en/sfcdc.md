# ideia
## A change channel is a log that somebody prunes
Every database writes a log of its own changes before confirming them. Capturing changes, or **CDC**, means letting another system read that log. [aula:cdc] shows the technique on a database of your own. Here the database belongs to another company, and that company decides what comes out, in what format and for how long.

Martin Kleppmann sums up the balance of power usefully: the source becomes the leader, and the copies become followers [@kleppmann2017, p. 455]. A follower accepts the leader's order. It also inherits a storage problem: keeping every change for ever is expensive, so the log gets cut. Whoever arrives after the cut needs a **snapshot**, a complete copy tied to a known position in the log [@kleppmann2017, p. 455].

::: definicao A channel with retention
It is a sequence of events in the order they were confirmed, of which the service keeps the most recent, for a set time. A reader stores the **position** of the last event it handled. It can rebuild the source from a snapshot at position $s$ if every event after $s$ still exists and none was left out.
:::

The two conditions at the end are different, and almost every bad design looks after only the first. You can measure the time limit on a clock. An omission leaves no mark.

## What the documentation promises, and what it declines to promise
The Change Data Capture guide, in version 68.0, Winter '27, is franker than a sales page tends to be. We read it on 30 December 2026.

| The guide says | Where | What it changes in your design |
|---|---|---|
| events follow the order of confirmed transactions | [@sfcdcguia, p. 18] | you can apply them in the order they arrive |
| they are kept for three days | [@sfcdcguia, p. 18] | a longer stoppage calls for a snapshot |
| in rare cases, an event is not stored, is not delivered and **cannot be recovered** | [@sfcdcguia, p. 3] | no reading of the channel proves it is complete |
| sending to the bin creates an event; deleting **from** the bin does not | [@sfcdcguia, p. 72] | whoever missed the first notice gets no second one |
| it is not recommended for an audit trail | [@sfcdcguia, p. 3] | "who changed what" calls for another source |
| continuous capture is stage 2 of three: initial copy, capture, reconciliation | [@sfcdcguia, p. 2] | whoever buys only stage 2 has a third of the work and no owner for the rest |

The last row deserves to be taken to the budget meeting. The supplier itself counts three stages. The project tends to have money for one.

## Neighbours that look the same
A **platform event** is a message that somebody decided to publish, with the content they chose. A **change event** comes out by itself when the record changes. The first can say "sale approved". The second says "the `StageName` field now holds this", and it is up to you to work out what that means for stock.

A **query by modification date** asks the source what has changed since yesterday. It does not depend on retention, but it does not see what was deleted, and it sees only the latest value. How many calls it uses is in [aula:sfapis].

**Extraction from an ERP** has routes and rules of its own: [aula:sapextrair] and [aula:protheusextrair]. The reasoning about repetition and deletion returns in all three lessons. The time limit and the permission do not.

# imagine
## What the porter's notebook teaches, and what it hides
The notebook gets order, repetition and the recycled page right. It hides three things.

- **The porter forgets too.** You imagine that every box was written down and that the risk lies in arriving late. The guide warns that a note may never have been made. Reading the notebook with care does not reveal the missing line.
- **The store room changes while you walk.** You read "something came for 42", go there and find what exists *now*. If somebody has already swapped the box, you have seen the note's future. The next page of the notebook will report the swap as news.
- **The notebook says what left, and not what was left without an owner.** If a parcel is cancelled, the porter writes it down once. Whoever skipped that line keeps a box that nobody asked for, and no future page will bring it up. That is the scene in the practical part.

# preveja
## "The reading is newer, so it is better"
At the gap, the program from the first pass asks the source. The answer is the state right now. Almost everybody stops there. But the channel goes on, and the next events may be **older** than the reading.

Sale S2 was cancelled at 6:00 by mistake and closed again at 8:00. The gap made the program read the source at 9:00: closed. After that, the events from 6:00, 8:00 and 12:00 arrive. Predict what each rule does to Jurema's bench.

```python rodar
read_at, copy = 9, "closed"
channel = [(6, "cancelled"), (8, "closed"), (12, "closed")]


def follow(stage, events):
    effects = []
    for hour, new in events:
        if new != stage:
            effects.append(f"{hour}:00, {stage} -> {new}")
        stage = new
    return stage, effects


later = [e for e in channel if e[0] > read_at]
print("accepts everything: ", follow(copy, channel))
print("only the later ones:", follow(copy, later))
```

Both rules end in the same place: closed. If you compare only the end, you conclude that it makes no difference. On the way there, the first rule cancelled a delivery that was right and created another. The **copy** corrected itself. The **effect** had already happened: one box was taken apart, and another was packed.

The problem is an old one. In 1995, a group at Stanford showed that keeping a copy that is notified by events, and that goes back to the source to ask, produces anomalies if you use the methods made for a single database, because the source changes between the notice and the question. Their way out was to send queries that compensate for the difference [@zhuge1995]. The team at Netflix gave the symptom a memorable name, time travel: an old version of the row arrives after the new one [@andreakis2020, p. 1].

Salesforce's guide handles the same case with a mark. When you receive the gap, mark the record as **dirty** and ignore its events. Read the source, store it, clear the mark. To know whether an event came before the reading, compare the modification date on the event with the one on the record you read [@sfcdcguia, p. 25]. The list `later`, in the program, is that comparison in one line.

## "An empty field means empty"
Through the Pub/Sub API, an update event carries **every** field of the record. Those that did not change arrive empty, even when they hold a value at the source [@sfcdcguia, p. 10]. Writing the event over the copy does this:

```python rodar
copy = {"stage": "proposal", "phone": "99-1234", "boxes": 6}
event = {"stage": "closed", "phone": None, "boxes": None}
changed = ["stage"]

naive = {**copy, **event}
careful = {**copy, **{c: event[c] for c in changed}}
print("writes everything:  ", naive)
print("writes what changed:", careful)
```

The phone number vanished, and nobody deleted it. The `changedFields` list, in the header, says what changed, and `nulledFields` says what was emptied on purpose. Through the Pub/Sub API, both arrive encoded and have to be decoded before you read them [@sfcdcguia, p. 9 and 10]. This fault does not show in the first test, where you create a record, because creation brings everything filled in. It shows at the first edit.

## "Without permission, there would be an error"
The channel ignores the rules for sharing records and delivers changes to every record of the object. But a field that the channel's user may not see **is left out of the message**, without notice [@sfcdcguia, p. 69 and 70]. A field missing for lack of permission and a field that did not change can end up the same in your copy. Test with the production user, and not with an administrator's. Who may see what is the subject of [aula:sfacesso].

# rodar
## Why rereading an old stretch does not spoil the copy
The first pass told you to save the position **before** the full read and then to handle events from there. The guide asks for the same after an overflow [@sfcdcguia, p. 25 and 26]. It looks wrong: you are going to apply changes that the snapshot already contains. It is worth proving that it works, because the proof also shows **where** it stops working.

Write the history as a list of events $e_1, e_2, \dots, e_n$, and each event as writes to fields: "stage receives closed". Deleting the record means writing "does not exist" to one extra field. The state of the source after $e_n$ is, for each field, the last write made to it.

::: teorema Rereading a stretch ends in the right state
Let $F$ be a snapshot taken after $e_s$. If you apply to $F$, in order, every event from $e_r$ to $e_n$, with $r \le s + 1$, the copy ends up equal to the source after $e_n$.
:::

::: demonstracao
Choose a field $c$. There are two cases.

*Some event between $e_r$ and $e_n$ writes $c$.* The last of them is also the last write to $c$ in the whole history, because nothing comes after $e_n$. Applied in order, the copy ends with that value. It is the source's value.

*No event between $e_r$ and $e_n$ writes $c$.* Then the last write to $c$ happened before $e_r$. Since $r \le s + 1$, it is among the events up to $e_s$, and the snapshot already contains it. The copy does not touch $c$ and keeps the right value.

The two cases cover every field.
:::

Read the hypotheses as a shopping list. **In order**: two programs reading the same record in parallel break the proof. **Every** event: one omission in the middle breaks it. **$r \le s + 1$**: saving the position after the snapshot can leave a hole. And the conclusion speaks of the **end**. The program draws 2,000 histories, rereads an old stretch in each and counts both things.

```python rodar
import random


def apply(record, event):
    for field, value in event.items():
        record[field] = value


def round_trip(dice):
    fields = ["stage", "amount", "town"]
    history = [{c: 0 for c in fields}]
    for n in range(1, 13):
        touched = dice.sample(fields, dice.randint(1, 2))
        history.append({c: n for c in touched})
    snapshots, current = [], {}
    for event in history:
        apply(current, event)
        snapshots.append(dict(current))
    taken = dice.randint(3, 12)
    restart = dice.randint(1, taken)
    copy, went_back = dict(snapshots[taken]), False
    for n in range(restart, len(history)):
        before = dict(copy)
        apply(copy, history[n])
        went_back |= any(copy[c] < before[c] for c in fields)
    return copy == snapshots[-1], went_back


def draw(times):
    dice = random.Random(4)
    return [round_trip(dice) for _ in range(times)]


def count(cases, column):
    return sum(c[column] for c in cases)


cases = draw(2000)
print("ended equal to the source:", count(cases, 0))
print("went back in time on the way:", count(cases, 1))
```

All of them ended right. In 1,547, more than three quarters, some field of the copy **went back** to an older value before reaching the end. If the copy is a table that somebody reads in the morning, this passes unnoticed. If each change sets off a box, an email or a charge, it does not.

```svg alt="Twelve events in a line; the saved position is 5, the snapshot was taken after 8, and events 5 to 8 are reread" legenda="The numbers are events, in order. The dashed stretch is applied twice. Saving the position before the snapshot makes sure nothing falls between the two."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="157" y="72" width="116" height="54" rx="8" fill="#3d3410" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><circle cx="50" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="50" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">1</text><circle cx="80" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="80" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">2</text><circle cx="110" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="110" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">3</text><circle cx="140" cy="99" r="11" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="140" y="104" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">4</text><circle cx="170" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="170" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><circle cx="200" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">6</text><circle cx="230" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="230" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">7</text><circle cx="260" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="260" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">8</text><circle cx="290" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="290" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">9</text><circle cx="320" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="320" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">10</text><circle cx="350" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="350" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">11</text><circle cx="380" cy="99" r="11" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="380" y="104" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">12</text><text x="215" y="30" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">reread without need</text><text x="215" y="50" font-size="15" fill="#facc15" text-anchor="middle" font-weight="400">(already in the snapshot)</text><path d="M260 186L260 128" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M260 128L255.7 137.0L264.3 137.0z" fill="#6aaeff"/><text x="260" y="206" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">snapshot</text><path d="M170 160L170 128" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M170 128L165.7 137.0L174.3 137.0z" fill="#34d399"/><text x="166" y="180" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">saved position</text><path d="M170 146H380" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M170 146H380"/></circle><text x="200" y="238" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">After 12, the copy equals the source.</text></svg>
```

From this comes a design rule that serves beyond Salesforce: **separate the copy from the effect**. First, one program keeps the copy. Then another compares the desired state, "every closed sale has a delivery", with what already exists, and acts on the difference. The effect now depends on the state, and not on the path to it.

## The window in which you do not know who came first
The rule "ignore whatever came before the reading" has to know *when* the reading happened within the history. A database rarely tells you. Netflix solved it with two marks. The program writes a mark at the source, does the reading and writes another. Both appear in the change log itself. The reading fell somewhere between them, and so every record that changed **inside the window** is thrown out of the reading: what counts is whatever comes from the log [@andreakis2020, p. 4].

The idea is elegant because it turns "I do not know the exact time" into "I know an interval that contains it". It requires writing to the source and reading in blocks. On another company's platform, each extra write uses up a limit and sets off automations. Using a record of your own as the mark is a possibility that **this lesson** raises, and not a procedure from the guide. Test it first, with volume.

| Who rereads | What they do with the overlap |
|---|---|
| Databus, from LinkedIn, and Maxwell, according to the Netflix team | accept going back in time and trust the end [@andreakis2020, p. 2] |
| DBLog | throws out of the reading whatever changed in the window [@andreakis2020, p. 4] |
| Salesforce, at a gap | marks the record as dirty and compares dates [@sfcdcguia, p. 25] |
| Salesforce, at an overflow | rereads everything and reprocesses from the saved position [@sfcdcguia, p. 25 and 26] |

The comparison between products comes from the makers of one of them. Check it before you use it to choose what to buy.

# linhas
## Line 2: four reasons for a gap, and one of them is yours
The guide lists four: an event over 1 MB; certain changes of field type; an internal error; a change made directly in the database, such as archiving activities [@sfcdcguia, p. 13]. The general considerations add a case that catches teams out: a numeric formula field whose value, padded with zeros to the configured decimal places, goes over 18 digits [@sfcdcguia, p. 73]. Somebody increases a formula's decimal places on a screen, and another system's rate of gaps goes up.

Formulas have another trap. They come in the event, but a change in the **result** does not always create an event [@sfcdcguia, p. 73]. If "total" is "boxes times price", take boxes and price and multiply at the destination. Whoever copies the total gets a number that is right on the first day and stale later.

## Line 6: what a change is called
The pair of transaction and order works because the guide numbers each change within the transaction, starting from 1 [@sfcdcguia, p. 9]. Three worse candidates turn up in real code.

- **The position, `ReplayId`.** It is opaque, it can jump, and it is not guaranteed to be unique when the organisation moves to another instance [@sfplataforma, p. 8]. It serves for resuming, and not for recognising.
- **The commit number, `commitNumber`.** The guide offers it for diagnosis and warns that it is only unique within one database [@sfcdcguia, p. 9].
- **The event's universal code, `EventUuid`.** It is the right one for platform events [@sfplataforma, p. 8]. The Pub/Sub API page on durability, read on 30 December 2026, says that the equivalent field exists on them and **not** on change events. That page is left off our list of works because it refused the automatic check of its address.

One more precaution: when several identical changes happen in the same transaction and in the same second, Salesforce merges them into one event with several records in `recordIds` [@sfcdcguia, p. 11]. The pair identifies the **event**. If you store one row per record, the key needs the record as well. The list can even hold a wildcard, such as `001*`, when a change of field type loses data [@sfcdcguia, p. 8]. That case calls for rereading the whole object.

## Line 9: how long to remember
Does the memory of handled events grow for ever? It does not need to.

::: teorema How long the memory must last
Suppose the channel never delivers an event more than $R$ hours old. If the memory keeps each key for at least $R$ hours after the event was confirmed, no repetition goes unnoticed.
:::

::: demonstracao
A repetition delivered at hour $t$ belongs to an event confirmed at hour $h$, with $t - h \le R$. The key was stored at the first handling and only leaves the memory after $h + R \ge t$. It is still there.
:::

Umbu Doce has 9,000 events a day, so 27,000 keys in three days. That is little. But the hypothesis deserves suspicion: the same Pub/Sub API page says that the purge can run late, and that events more than 72 hours old sometimes remain available. Keep a week, 63,000 keys, and the slack costs almost nothing.

## Line 11: the query that is part of the bill
Each gap is a call. On an ordinary day, there are few. On the day somebody archives 30,000 activities, gaps arrive together, and they may come grouped in `recordIds` [@sfcdcguia, p. 14]. Fetching them one at a time turns one event into thousands of calls. Gather the codes and ask in batches, as in [aula:sflimites].

## Coming back after a stoppage, with the allocation in the way
The first pass chose a single program because of the allocation. There is a second reason, and it appears when you work out the **return**. The limit counts the last 24 hours and adds up all subscribers. Whoever goes over it is disconnected [@sfcdcguia, p. 75 and 76]. After a stoppage, the accumulated queue and the new events compete for the same allocation.

The program simulates 9,000 events a day, an allocation of 25,000 and a stoppage of 24 to 71 hours. With two readers, each event is counted twice.

```python rodar
QUOTA, KEPT, PER_HOUR = 25_000, 72, 375


def back(down, readers):
    queue = [[h, PER_HOUR] for h in range(down)]
    delivered, lost, hour = {}, 0, down
    while True:
        queue.append([hour, PER_HOUR])
        while queue and hour - queue[0][0] > KEPT:
            lost += queue.pop(0)[1]
        used = sum(delivered.get(h, 0) for h in range(hour - 23, hour))
        free = (QUOTA - used) // readers
        sent = 0
        while queue and free > 0:
            take = min(free, queue[0][1])
            queue[0][1] -= take
            free, sent = free - take, sent + take
            if queue[0][1] == 0:
                queue.pop(0)
        delivered[hour] = sent * readers
        if not queue or hour > 900:
            return hour - down, lost
        hour += 1


for readers in (1, 2):
    for down in (24, 48, 60, 71):
        hours, lost = back(down, readers)
        print(f"{readers} reader(s), down {down} h:", f"caught up after {hours} h, lost {lost}")
```

With one reader, up to 60 hours of stoppage are settled in the first hour, because the allocation was idle too. With two, a 60-hour stoppage takes **three days** to clear, and a 71-hour one takes **five**. Nobody lost an event in the simulation. But during those days stock works behind time, and a second stoppage finds the allocation already spent.

```svg alt="Bars by length of stoppage. With one reader: 0, 0, 0 and 24 hours. With two: 0, 48, 72 and 120 hours" legenda="Each pair compares the same stoppage. The upper bar is one reader, the lower is two. The second reader costs nothing on an ordinary day and costs days after a stoppage."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="400">hours until caught up</text><text x="16" y="70" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">down 24 h</text><rect x="120" y="44" width="4" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="132" y="59" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0</text><rect x="120" y="68" width="4" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="132" y="83" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0</text><text x="16" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">down 48 h</text><rect x="120" y="102" width="4" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="132" y="117" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0</text><rect x="120" y="126" width="84.0" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="212.0" y="141" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">48</text><text x="16" y="186" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">down 60 h</text><rect x="120" y="160" width="4" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="132" y="175" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0</text><rect x="120" y="184" width="126.0" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="254.0" y="199" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">72</text><text x="16" y="244" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">down 71 h</text><rect x="120" y="218" width="42.0" height="18" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="170.0" y="233" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">24</text><rect x="120" y="242" width="210.0" height="18" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="338.0" y="257" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">120</text><rect x="20" y="284" width="16" height="14" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="44" y="297" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">one reader</text><rect x="180" y="284" width="16" height="14" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="204" y="297" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">two readers</text></svg>
```

The model assumes instant delivery up to the limit and a steady arrival. Real life has batches, peaks and processing time, and all of them make the sum worse. Use the result as a floor.

# quebre
## The copy can match the channel and differ from the source
Imagine you stored every event, handled gaps and overflows, and never stopped for three days. Can you state that nothing was lost?

::: teorema The channel does not prove that it is complete
No program that receives only the delivered events can decide, in every case, whether an event was left out.
:::

::: demonstracao
Build two worlds. In the first, the source had changes $a$ and $b$, and the channel delivered both. In the second, the source had $a$, $x$ and $b$, and $x$ was never stored in the channel. What reaches the program is the same in both: $a$ and $b$. The position does not help, because it can jump without loss [@sfplataforma, p. 8]. Nor does the order within the transaction, because it jumps when an object was not selected for the channel [@sfcdcguia, p. 24]. With the same input, the program gives the same answer, and that answer is wrong in one of the worlds.
:::

It is a small version of a famous argument. In 1984, Jerome Saltzer, David Reed and David Clark argued that certain guarantees can be given completely only **at the ends**, by whoever knows the goal. What the middle does to help improves performance, and does not replace the final check [@saltzer1984, p. 2 and 3]. They tell a story from MIT. The network checked every packet on every hop, and the programmers trusted it. One machine in the middle swapped bytes while copying data from one memory area to another. The files of an operating system were gradually corrupted, and the final check ended up being done by hand, against old listings [@saltzer1984, p. 3 and 4].

Notice where the proof was: in a record that did not pass through the faulty machine. Keep that for the practical part.

## Counting is not checking
The most common check compares two totals. Look at a day on which it approves a double error.

```sql rodar
CREATE TABLE source (sale VARCHAR, stage VARCHAR);
INSERT INTO source VALUES ('S1', 'closed'), ('S2', 'closed'),
  ('S4', 'closed'), ('S5', 'closed');
CREATE TABLE delivery (sale VARCHAR);
INSERT INTO delivery VALUES ('S1'), ('S2'), ('S3'), ('S4');

SELECT (SELECT count(*) FROM source WHERE stage = 'closed')
         AS closed_sales,
       (SELECT count(*) FROM delivery) AS deliveries;

SELECT coalesce(s.sale, d.sale) AS sale,
       CASE WHEN d.sale IS NULL THEN 'still to deliver'
            ELSE 'delivery without sale' END AS difference
FROM source AS s
FULL JOIN delivery AS d ON d.sale = s.sale
WHERE s.sale IS NULL OR d.sale IS NULL
ORDER BY sale;
```

Four on one side, four on the other. Sale S5 did not become a delivery, and S3's delivery belongs to a sale that no longer exists. One error covered the other. The second query is a **full** outer join, which shows what is left over on each side. Wilburt Labio and Hector Garcia-Molina studied this problem in 1996, for sources that give no notice of changes: comparing two snapshots is almost an outer join on the key [@labio1996, p. 65]. They treat it as a necessary evil that grows with volume [@labio1996, p. 63 and 64]. The change channel makes the everyday cheaper. It does not retire the comparison.

The forgotten direction is almost always the second. "Does every sale have a delivery?" is what everybody asks. "Does every delivery have a sale?" only occurs to someone who has seen a box left over. That side depends on deletion, which has two stages. Sending the record to the bin creates an event. Deleting it from the bin creates nothing [@sfcdcguia, p. 72]. If your program lost or ignored the first notice, asking the source "what is in the bin?" only works until somebody empties it. After that, the only way to find the deletion is to compare with what is still alive. The guide lists both routes in the recovery from an overflow [@sfcdcguia, p. 25 and 26]; comparison is the one that does not depend on anybody's housekeeping.

```svg alt="Four sales on one side and four deliveries on the other; three are linked. S5 has no delivery and S3 has no sale" legenda="Follow the dashes. Each question finds one loose end, and neither finds the other. The total is four on both sides."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><rect x="14" y="44" width="120" height="188" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><rect x="266" y="44" width="120" height="188" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="74" y="32" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">sales</text><text x="326" y="32" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">deliveries</text><text x="74" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">S1</text><text x="326" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">S1</text><path d="M96 70H304" stroke="#475569" stroke-width="2"/><text x="74" y="105" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">S2</text><text x="326" y="105" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">S2</text><path d="M96 100H304" stroke="#475569" stroke-width="2"/><text x="74" y="135" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">S4</text><text x="326" y="135" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">S4</text><path d="M96 130H304" stroke="#475569" stroke-width="2"/><text x="74" y="177" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">S5</text><path d="M96 172H190" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><text x="202" y="177" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="326" y="213" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">S3</text><path d="M304 208H212" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><text x="200" y="213" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">?</text><text x="16" y="262" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Does every sale have a delivery?</text><text x="384" y="262" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="400">finds S5</text><text x="16" y="288" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Does every delivery have a sale?</text><text x="384" y="288" font-size="15" fill="#facc15" text-anchor="end" font-weight="400">finds S3</text></svg>
```

There is also the time of the check. If you read the source at 10:00 pm and the copy at 10:05 pm, the sales from those five minutes appear as differences. Compare what has had time to arrive, for example records that have been still for over an hour, and confirm each difference a second time before calling anyone.

## Three failures that pass the test
| Failure | Why the test does not see it | What would show it |
|---|---|---|
| an unchanged field writes empty over the value | the test creates records and does not edit | editing one field and comparing the whole record |
| a repeated event creates two deliveries | the test environment never goes down halfway | stopping the program between the effect and saving the position |
| a stoppage longer than the retention | nobody leaves the test switched off for four days | shortening the retention to minutes in a pretend channel, and forcing the reread |

The full reread is the rarest path and the most important, and so it tends to be the least tested. Run it on a quiet day, measure how long it takes and write it down. On the bad day, the question will be "how long?", and a measured number is worth more than good architecture.

::: debate Who should keep the long history?
The authors of Databus, at LinkedIn, designed a system in which the consumer can look back with no time limit [@das2012]. Kafka offers another way out: keep the latest version of each key for ever, and so do without a new snapshot of the source [@kleppmann2017, p. 456]. Salesforce keeps three days and points to the API for the rest. Each choice puts the cost somewhere: on the platform, on your company's own channel or in your reread program. If three of your systems need the same changes, passing them on through a channel of your own pays for the long history once. If it is one, that may be a part too many.
:::

# agora
## Jurema's notebook
Read the evidence first. The explanation comes later.

Umbu Doce's integration has been live for 60 days. Every night, the check sends a message to the group. That makes 60 identical messages: **zero differences**.

Jurema has a notebook with a blue cover in which she writes down every box she packs. Nobody asked her to. In August, seven lines have an asterisk. Here are three:

| Day | What she wrote |
|---|---|
| 4 | S812, 14 jars. Ready since yesterday. The courier did not take it: no destination. |
| 19 | S840. Rang Nilo. He says that sale does not exist. |
| 28 | S871. Again. Took it apart. |

On Monday Celeste, who coordinates the operation, announces that the notebook ends on Friday. The body that certifies the co-operative's organic products has asked for **one** dispatch record, and today there are two. The notebook also takes 25 minutes a day. Jurema says "all right" and carries on writing.

**Stop here.** The check says zero. The notebook says seven. Suppose both are right about what they looked at. What has to be true for that to happen? Write two hypotheses before you go on.

### What each person knew
On Wednesday Breno, who wrote the integration, comes to the bench to explain why the notebook will not be missed. He has a good argument: no event was lost, and he can show the log. Jurema opens the notebook at the line for the 19th.

Breno looks for S840 in Salesforce. Nothing. He looks in the bin. Nothing. "That sale never existed," he says. "I packed the box," she replies.

The answer is in the channel's log. On 18 August a `DELETE` event arrived for S840. The program received it and moved on. In February, Breno had written a comment there: *deletion: ask operations*. Nobody asked operations.

And the check? It asks whether every closed sale has a delivery. S840 is no longer a closed sale. It does not even enter the question.

One piece is missing. Nilo, from sales, deletes the sales he typed twice, and on the first working day of the month he empties the bin. "So as not to leave a mess," he says. He is looking after the place. Without knowing it, he was also deleting the only clue that Breno would have found.

Notice what each person truly has:

- **Breno** did not lie. The channel delivered everything. He answered a question nobody had asked.
- **Jurema** had the proof for a month. She did not show it because the 10 pm message said "zero" to the whole group, and she thought the mistake was hers.
- **Celeste** needs a single record, on the certifier's deadline.
- **Nilo** lost a freedom that he did not know was troubling anyone.

### Two ways out, and what each one charges
**Close the notebook on Friday, as agreed.** Breno handles the deletion, corrects the check so that it asks both ways and replays the seven cases in a test environment. If all seven appear, the proof exists. Jurema gets her 25 minutes back, and the certifier receives one record. The price: if there is an eighth kind of error, nobody will be writing it down.

**Keep the notebook for another 30 days, with a job to do.** Every Friday, Breno and Jurema compare the lines with an asterisk with the differences found by the check. The notebook ends when 30 days have passed without a line that the check did not see, and Jurema is the one who declares it. The price: about 9 hours of her time in the month, and Celeste asks for more time.

They chose the second. The reason weighed more than the sum: the first uses as proof the seven errors that are already known. The notebook found what nobody was looking for, and a test built by the person who missed it the first time tends to have the same blind spot. If the certifier's deadline could not move, the first would be the better one, with a clear warning about what was left unwatched.

Two more decisions, small and with a cost. Nilo now empties the bin only after the check on the 1st, and loses a day. And a deletion whose box has **already been dispatched** does not cancel anything by itself: it becomes a task for Nilo to ring the customer. Deleting a record does not bring the box back.

### What research helps you see
In hospitals, this notebook has a name, a *workaround*. A team observed 120 professionals in 11 clinics at three institutions regarded as benchmarks for electronic records. People went on using paper, and the most consistent reasons were efficiency, memory and **awareness of what is going on** [@flanagan2013]. The abstract concludes that looking at workarounds teaches you about the system. It does not say that the paper was right, and the sample is from healthcare.

The study that disturbs anyone who trusts "the two systems agree" comes from retail. Nicole DeHoratius and Ananth Raman examined nearly 370,000 stock records from 37 shops of one chain: 65% did not match reality [@dehoratius2008]. The abstract notes that stock audits reduce the error and that complex environments increase it. It is a single chain, and the number does not hold for your company. What holds is the distinction: Salesforce and stock can agree with each other, and both disagree with the shelf. The notebook was the only one of the three sources that had touched the box.

**One step up.** Whoever runs the co-operative would read the 10 pm message with another question: *what was the last difference that this check found?* Sixty zeros in a row may be health or blindness, and the message is the same in both cases. Here, management had put "zero discrepancies" in the quarter's target. That turned the first day on which the check worked into a failure, and it made Jurema doubt herself before she doubted the number. The repair is cheap: once a month, somebody plants a difference on purpose and sees whether it appears. And the target becomes the time between the difference and the repair.

::: exercicio Breno's message
The group received "zero differences" 60 times. You are Breno. Write up to six sentences to that same group. Celeste, Nilo and Jurema will read it.
:::

::: solucao
*Everyone, the "zero differences" messages of these 60 days were incomplete, and the fault is mine. The check asked whether every sale has a delivery, and not whether every delivery has a sale; on top of that, the program ignored deleted sales. Seven boxes were packed for nothing in August. Jurema was the one who noticed, through her notes. From today, the message shows both sides and the date of the last difference found. If the shelf disagrees with the message, believe the shelf and call me.*

One point for each item, up to five: says that the earlier information was wrong, without calling it an "improvement"; explains the error in a sentence that Nilo understands; gives credit by name and for the right reason; says what changes and when; invites disagreement with the next message. Lose a point for naming Nilo's housekeeping as the cause: it hid the clue, and did not create the error. Ask Jurema first whether she wants her name there.
:::

## Exercises
::: exercicio 1. What rereading does each case call for?
Say what to reread: (a) a `GAP_UPDATE` arrived with 40 codes in `recordIds`; (b) the event carries the record `001*`; (c) the program was down for 50 hours; (d) it was down for 75 hours; (e) a `GAP_DELETE`.
:::

::: solucao
(a) The 40 records, in a batch. (b) The whole object: the wildcard does not say which records changed. (c) Nothing: resume from the saved position; the 50 hours are still in the channel. (d) Every subscribed object. Even if some old events still appear, the promised time has passed. (e) Nothing in the live source: the record is not there. Confirm the absence and apply the deletion. If the query does find the record, it was restored later; the state you read is the one that counts.
:::

::: exercicio 2. The dirty mark
A gap for S9 is timed at 10:00. The program reads the source at 10:07, and the record shows a modification at 10:05. Events for S9 arrive timed 10:03, 10:05 and 10:06. Which do you apply? And what changes if the reading had failed?
:::

::: solucao
10:03 is already in the reading: ignore it. 10:05 is the very last modification you read: ignoring or repeating it comes to the same in the copy. 10:06 is later than what was read: apply it. If the reading failed, S9 stays dirty, and none of its events goes in. The mark only comes off after a reading has been stored. A record that stays dirty for hours is a sign of trouble: count how many there are and for how long.
:::

::: exercicio 3. The total that goes stale
The sale has `Boxes__c`, `Price__c` and a formula `Total__c`, with the product. The copy stores the total that comes in the event. In what situation does the copy's total become wrong, and what design avoids it?
:::

::: solucao
The guide warns that a change in a formula does not always create an event [@sfcdcguia, p. 73]. If the formula uses a value from **another** record, such as the price list, it can change without the sale changing, and the copy of the sale is not told. Take the base fields, copy the price object too and work the total out at the destination. The price of such a solution: the rule for the total now exists in two places, and somebody has to own it. If the company changes the formula every week, query the total at the source when you need it.
:::

::: exercicio 4. Checking without reading everything
There are $n$ records, of which $d$ differ. You divide the records into $b$ equal blocks and compare one digest per block. Where the digest differs, you read the whole block. In the worst case, each difference falls in its own block. Which $b$ gives the lowest cost? Work it out for $n = 40{,}000$ and $d = 4$.
:::

::: solucao
The cost is $b$ digests plus $d$ blocks of $n/b$ records: $C(b) = b + \frac{dn}{b}$. For two positive numbers, the sum is at least twice the square root of the product, so $C(b) \ge 2\sqrt{dn}$, with equality when $b = \sqrt{dn}$. Here, $b = \sqrt{160{,}000} = 400$ blocks of 100. The cost is $400 + 4 \times 100 = 800$, instead of 40,000.

With several levels of blocks, the cost falls further. And there are methods in which the exchange is proportional to the **size of the difference**, without blocks [@eppstein2011, p. 1]. The limit is practical: somebody has to work out the digest at the source. On a rented platform, see which counts and sums it will do for you and how much of the limit they use. A digest made of a count does not see a swap that preserves the count, like S3 and S5 above.
:::

::: exercicio 5. How many readers fit
In Unlimited edition, with no add-on, the allocation is 50,000 events in 24 hours. At 9,000 events a day, how many readers fit? With the maximum number, how long does it take to recover from a 48-hour stoppage?
:::

::: solucao
$5 \times 9{,}000 = 45{,}000$ fits; $6 \times 9{,}000 = 54{,}000$ never does. With five, the stoppage accumulates $5 \times 18{,}000 = 90{,}000$ deliveries. The idle allocation releases 50,000 at once. The remaining 40,000 go out with the spare 5,000 a day: **eight days**. The lesson's program, which moves hour by hour, gives nine. "It fits the allocation" was looking at the ordinary day. The design has to fit the day after a failure as well.
:::

## Qualifying question
::: exercicio 6. Three areas and one channel
A fictional chain that rents out musical instruments uses Salesforce, Enterprise edition, and produces 11,000 changes a day. **Logistics** needs to know within seconds that a rental has closed. **Finance** wants the day's position at 7 am and tolerates no difference at month end. **Marketing** wants "everything, in real time", and has already bought a tool that subscribes to the channel by itself. The integration team has one and a half people. In December, the chain closes for six days.

Design the solution on one page. Say what each area receives, what you refused, what you do on the return in January and which number would make you change your mind.
:::

::: solucao
Two answers are defensible. **One reader that passes events on**: 11,000 a day, 14,000 to spare, and the three areas read from a channel the company owns. It costs one more part for a small team. **The channel for logistics only**, a scheduled query for finance and a daily extract for marketing. It costs telling marketing that the tool they bought will not subscribe to the channel.

Three direct subscribers add up to 33,000 and go over the allocation. Two add up to 22,000 and fit, with a slow return after any stoppage.

Marking, from 0 to 10. **Two** for doing the allocation sum including the return. **Two** for treating finance as reconciliation in both directions, and not as speed. **Two** for the return in January: six days exceed the retention, so a full reread, with the position saved beforehand. **One** for asking marketing which decision changes within seconds. **One** for naming who looks after the check with one and a half people. **One** for the channel's user, who sees every record of the object. **One** for the number that switches the choice, for example the price of the event add-on against the cost of your own part. Lose two for promising "no loss" without a check against the source.
:::

## A research project that fits in one term
**Question.** What kind of difference between CRM and stock is found by people before the automatic check finds it?

**Method.** In three companies, collect for 90 days the differences found by the check and, with authorisation, the informal records: notebook, spreadsheet, group message. Classify each case by cause and by who saw it first. Two people classify separately.

**Measure.** The proportion of cases seen first by people, the time until repair and the agreement between the classifiers.

**Threats.** Someone who keeps a notebook may stop on learning that it is being studied, or may take extra care. Informal records may hold personal data: collect as little as possible and agree how it will be destroyed. And there is an ethical risk: the notebook may become evidence against whoever wrote it. Agree with the company, in writing, that it will not be used in appraisals.

# lembrar
## What is firm and what carries a date
| Statement | What supports it |
|---|---|
| rereading in order, from before the snapshot, ends right | proof, with the hypotheses written down |
| the states along the way can go back in time | random draws you ran; described by the Netflix team |
| the channel alone does not prove that it is complete | proof |
| the memory must last at least as long as the retention | proof, if the retention is respected |
| three days, 1 MB, 100,000 changes, 25,000 deliveries | Winter '27 documentation, read on 30 December 2026 |
| people work around systems for efficiency, memory and awareness | an observational study in healthcare |
| 65% of stock records wrong | one chain of shops; do not transfer the number |

How far we read: of the 12 works in this lesson, five were read only as abstracts. They are the 1995 one on copies notified by events, the one on Databus, the one on workarounds in clinics, the one on stock records and the thesis from the University of São Paulo. Where they appear, the text says only what the abstract says.

## The debate: follow everything or compare now and then
::: debate Synchronise at once or leave it for later?
A 2011 thesis from the University of São Paulo studied databases in which an old schema and a new one live side by side during a change. The known way out kept the two equal **in the same transaction**. Its author points out that this interferes with the applications, proposes an asynchronous process and compares it in the laboratory with the earlier method [@domingues2011]. It is the same trade as Salesforce's channel: the source does not wait for you, and in exchange you run late and need to know by how much. Kleppmann notes that all asynchronous capture inherits the lag problems of replicas [@kleppmann2017, p. 455]. David Eppstein and colleagues recall the other side of the counter: a change log means writing at every alteration and assumes that the two ends share a history, while comparing sets needs neither [@eppstein2011, p. 1]. That is why the day of the repair calls for comparison, and not for more log. A daily comparison, a day late and with a known owner, may serve a small company better than a channel that works in seconds and that nobody knows how to bring back.
:::

## Open questions
::: aberto How often does the platform leave out an event?
The guide says "in rare cases" and gives no number [@sfcdcguia, p. 3]. A company can estimate its own rate: count, each month, the differences that have no matching event and no stoppage to explain them. The figure is hard to publish, because it mixes the platform's failures with those of the company's own program. Separating the two means keeping the raw channel.
:::

::: aberto How do you test the reread without stopping the business?
The full reread is rare, long and uses up limits. One way out worth studying is to reread a piece each night, so that the whole object is checked every week. It remains to be measured how much this costs in calls and how long an error stays alive, on average.
:::

## What would make this lesson change its advice
Longer retention, or retention you can buy; a sequence number without jumps, which would make an omission visible; the end of the beta stage of the subscription in which the service itself keeps the position, mentioned on the Pub/Sub API page; or a published omission rate. Check at each version.

## Five questions for Monday
1. What was the last difference that our check found?
2. Does it ask in both directions?
3. What does our program do with a deletion event?
4. When did we last run the full reread, and how long did it take?
5. Who keeps a notebook, and have we asked what it holds that the system does not?
