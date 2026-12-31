# ideia
## The log was written for another reader
A database's log was not born to feed reports. It exists for the day of the crash. The rule is to write the description of the change somewhere safe **before** touching the table's files; if the machine goes down, the database rereads the log and redoes what was missing [@pgwal]. The log's original reader is the database itself, as it gets back on its feet.

CDC puts a second reader in front of the same text. That explains almost everything you will meet in this lesson. What recovery needs is in the log. What only analysis needs, such as the previous value or the reason, may not be.

PostgreSQL calls the translation **logical decoding**. The log describes changes at the storage level, and a program turns them into something like "row 1, balance 30" [@pglogical]. Whoever translates decides what appears. Two translations of the same log can tell stories with different details, and "Break it on purpose" shows one of them getting a value wrong.

::: definicao Change stream
It is a sequence of events $e_1, e_2, \dots$ Each one carries a **position**, a **key**, an **operation** (create, update, delete) and the row after the change. Some also carry the row before it. The stream **reproduces** a table if, for every $n$, applying $e_1, \dots, e_n$ to an empty copy gives the state of the table right after the commit whose last event is $e_n$.
:::

The definition speaks of an empty copy, and the log rarely goes back to the beginning. Joining the initial copy to the stream, with no hole and no phantom row, has a full proof in [aula:migrarbanco]. This lesson looks after what comes next: what each event says, in what order, and what you can calculate with it.

## State and movement are two products of the same log
People who ask for "the data in real time" usually want one of two things.

- **State**: a copy of the table, as it is now. For that, only the last event of each key matters.
- **Movement**: the history of what happened on the way. For that, every event matters, including the one that lasted two seconds.

The first pass built the state. The `QUALIFY` throws away the events in the middle, and is right to do so. Anyone who needs the movement has to keep the stream before that line. They are decisions with different costs, owners and risks, and this lesson's scene comes from someone who asked for one and received both.

## Four routes, and an idea that was nearly lost
In 2000, Prabhu Ram and Lyman Do, at Boeing, noticed that research on updating data warehouses assumed the changes arrived ready made, and that extracting them was the part little studied. They compared four routes: timestamp, comparison of snapshots, trigger and archived log [@ram2000]. Those four are still the ones people choose from today.

They argued for a fifth, **Op-Delta**: capturing the *operation* the system carried out, and not the values that changed in the rows [@ram2000]. "Raise the student fare by 5%" is an operation. The row log delivers 40,000 balance changes and loses the sentence. We read the paper's abstract, and there the comparison favours the authors' own method.

In Brazil, Isabel Italiano described the log route in her dissertation at the University of São Paulo, in 2002, with a warning that has aged well: a new version of the database may change the log's structure and break the program that reads it [@italiano2002, p. 77]. Her central contribution is another one, and it is practical. **Different parts of the warehouse call for different paces**, so the design should be a hybrid, with criteria for each portion of data [@italiano2002, p. 16, 102]. Switching on capture "for the whole database" means that choice was never made.

## Neighbours that get confused with CDC
- **Business event.** It says "top-up refunded on request". CDC says that the balance of row 1 is now 30. Whoever publishes the event chose the words; whoever reads the log inherits the column names. See [aula:eventodominio] and [aula:outbox].
- **Watermark.** It asks the table what has changed since yesterday. It does not see deletions, nor what changed twice. That is [aula:incremental].
- **Audit trail.** It answers who did it, and under what authority. The row log was not designed for that, and looks as if it was. Keep that sentence in mind.
- **Replica.** It receives the log and serves the same database. The options are compared in [aula:htap].

# imagine
## The commentary gets the order right and hides who chose the words
The comparison gets the main point right. The scoreboard is a state, and the commentary is a stream of plays with a time on each. It misleads in three places.

**The commentator speaks only of what was confirmed.** A disallowed goal does get mentioned on the radio. In a log read through logical decoding, a transaction that was rolled back never appears [@pgplugin]. The "disallowed goal" you will see is something else: a confirmed change that another one later corrected.

**Two matches share the same radio.** A database serves many people at the same time, and their moves are mixed in the log. The commentator waits for each move to **finish** and only then tells the whole of it. The order of the commentary is the order of finishing, not of starting.

**The commentary talks about shirts, not intentions.** "Number 7 touched the ball" does not say whether it was a pass or a slip. An event says that the row changed. The intention stays outside.

# preveja
## The change that came first was delivered second
Place a bet. Two people touch the database at the same time. The first changes card 1 and keeps the transaction open. The second changes card 2 and commits at once. Then the first commits. In what order does the log reader receive the two?

We did this on a PostgreSQL 18.7, on our own machine, with the `test_decoding` translator that ships with the database. We replaced the positions, which are long, with short numbers that keep the same order:

| Delivered | Change | Position of the change | Position of the commit |
|---|---|---|---|
| 1st | card 2, balance 70 | 48 | 80 |
| 2nd | card 1, balance 30 | **40** | 90 |

The position of the change **went backwards**. The reader received 48 and then 40. It is not a defect: the manual says that concurrent transactions are decoded in commit order [@pgplugin].

Now the second bet. The reader stores the highest position it has seen, so as to resume from there after a crash. It crashes right after the first event. What happens to card 1?

```python rodar
# (change position, commit position, card, balance)
stream = [(48, 80, 2, 70), (40, 90, 1, 30)]


def read(column, stored):
    return [e for e in stream if e[column] > stored]


def copy_after_crash(column):
    copy = {1: 50, 2: 80}
    first = stream[0]
    copy[first[2]] = first[3]
    stored = first[column]  # crashed here and came back
    for event in read(column, stored):
        copy[event[2]] = event[3]
    return copy


print("resumes by change:", copy_after_crash(0))
print("resumes by commit:", copy_after_crash(1))
print("source:            {1: 30, 2: 70}")
```

If the stored position is that of the change, card 1 stays at 50 for ever. The filter `> 48` threw away an event at position 40 that had never been read. Nothing fails, no alarm rings, and the error only appears when two transactions cross **and** the reader crashes between them. In a test with one person, it never appears.

```svg alt="Log line with four points: edit 1 at position 40, edit 2 at 48, commit 2 at 80 and commit 1 at 90. Below, the delivery: card 2 first, position 48, then card 1, position 40" legenda="Follow the colours. A circle is a change, a square is a commit. Transaction 1 starts first and closes last, so it arrives last with the lower position."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="26" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">In the log, by position</text><path d="M20 88H380" stroke="#4b5b6e" stroke-width="3"/><circle cx="55" cy="88" r="9" fill="#6aaeff"/><text x="55" y="64" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">40</text><text x="55" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">edit 1</text><circle cx="145" cy="88" r="9" fill="#facc15"/><text x="145" y="64" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">48</text><text x="145" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">edit 2</text><rect x="236" y="79" width="18" height="18" fill="#facc15"/><text x="245" y="64" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">80</text><text x="245" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">commit 2</text><rect x="331" y="79" width="18" height="18" fill="#6aaeff"/><text x="340" y="64" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">90</text><text x="340" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">commit 1</text><path d="M55 132V146H340V132" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M145 132V138H245V132" fill="none" stroke="#facc15" stroke-width="2"/><text x="20" y="184" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">As delivered to the reader</text><rect x="20" y="198" width="165" height="40" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="215" y="198" width="165" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><path d="M187 218H211" stroke="#e6edf3" stroke-width="2"/><path d="M205 212l8 6l-8 6" fill="none" stroke="#e6edf3" stroke-width="2"/><text x="102" y="223" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">card 2 · 48</text><text x="297" y="223" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">card 1 · 40</text><text x="200" y="272" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">filter “&gt; 48” loses card 1</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="4s" repeatCount="indefinite" path="M20 88H380"/></circle></svg>
```

## Three more bets that tend to fail
**"The latest event gives the whole row."** Not always. On the same server, we changed the stage of a record that had a text of 9,000 letters. The event brought the new stage and, in place of the text, the notice `unchanged-toast-datum`: the value did not change and was not sent. Debezium replaces the gap with a marker you can configure [@debezium]. Anyone who writes the event over the row wipes the text, or stores the marker in its place.

**"Two changes in the same transaction become one."** No. Inside one transaction, we set the balance to 500 and then to 50. Both events arrived, each with its own position. Nobody querying the table would have seen the 500. The log saw it.

**"Changing the key is an ordinary change."** We changed the identifier of card 2 to 9. **One** event arrived, with the old key beside the new row. The first pass's `MERGE`, which matches on the new `id`, would leave card 2 alive:

```python rodar
stream = [
    ("c", 100, None, {"id": 2, "balance": 80}),
    ("u", 110, {"id": 2}, {"id": 9, "balance": 80}),
    ("u", 120, None, {"id": 9, "balance": 60}),
]


def apply(handles_swap):
    copy = {}
    for op, position, old_key, row in stream:
        if handles_swap and old_key:
            copy.pop(old_key["id"], None)
        copy[row["id"]] = row["balance"]
    return copy


for handles in (False, True):
    copy = apply(handles)
    print(f"handles the swap: {handles!s:5}", copy, sum(copy.values()))
```

The card's money appears twice, 140 instead of 60. Debezium avoids this by turning the swap into a deletion of the old key and a creation of the new one [@debezium]. If you read the log with another tool, ask what it does.

# rodar
## Two positions, two uses
The first pass ordered by `lsn` and it worked. The previous part showed the `lsn` going backwards. Both are true, because they answer different questions: "which of these two versions **of the same card** is newer?" and "how far have I read?".

::: teorema On the same row, the two orders agree
Suppose that whoever writes a row keeps it locked until they commit or give up. If two committed transactions $T$ and $T'$ write the same row, and the change by $T$ has a lower position in the log than the one by $T'$, then $T$ commits before $T'$.
:::
::: demonstracao
$T$ wrote first and held the lock. $T'$ could only write after $T$ had finished. Since $T$ was committed, the position of its commit comes before the write by $T'$. And the write by $T'$ comes before the commit of $T'$. In positions: $m(T) < c(T) < m(T') < c(T')$.
:::

That is why the lesson's condition `s.lsn > t.lsn` is right: it compares two versions of the **same** key. The proof depends on the lock. Between different databases there is no shared lock, and the comparison loses its meaning, as the short part warned.

::: teorema For resuming, only the commit will do
The reader receives whole transactions, in commit order. If it stores the position $p$ of the **commit** of the last transaction it applied in full, resuming with the transactions whose commit is greater than $p$ loses none. If it stores the highest **change** position seen, it may lose some.
:::
::: demonstracao
*Commit.* Every transaction with a commit up to $p$ was delivered before the last one applied, or is that one. They have been applied. The others have a commit greater than $p$ and pass the filter.

*Change.* The table in the previous part is the counterexample: after applying change 48, the one at position 40 had not yet been delivered, and the filter excludes it.
:::

Notice the words "in full". Stopping halfway through a transaction means repeating it from the start, and repeating has to do no harm. The manual warns that, after a crash, the reader may receive again what it had already received, and that avoiding the effect is the reader's job [@pglogical]. Writing the position and the data together solves it, with a proof in [aula:htap]. The next section deals with the case in which the order of arrival is lost too.

## When the order is lost on the way
Between the database and the target there is usually a channel with several lanes, retries and sometimes two programs writing. What survives that?

Think of each key in the copy as a record with position, value and status. The rule is: **keep the one with the highest position**. A maximum does not care about order, repetition or grouping. $\max(a, \max(b, c))$ equals $\max(\max(a, b), c)$, $\max(a, b)$ equals $\max(b, a)$, and $\max(a, a)$ is $a$. The family of structures built on those three properties has its own lesson, [aula:crdt].

What remains is to decide what "the record" of a deleted card is. The program tests the 120 orders of arrival of five events for the same card. It was created, updated, deleted, came back and was deleted again.

```python rodar
from itertools import permutations

stream = [
    (100, "c", 50),
    (110, "u", 40),
    (120, "d", None),
    (130, "c", 15),
    (140, "d", None),
]


def forgets(copy, event):
    position, op, balance = event
    if copy is None:
        return None if op == "d" else (position, balance)
    if position <= copy[0]:
        return copy
    return None if op == "d" else (position, balance)


def remembers(copy, event):
    position, op, balance = event
    if copy is not None and position <= copy[0]:
        return copy
    return (position, balance)


def endings(rule):
    counts = {}
    for order in permutations(stream):
        copy = None
        for event in order:
            copy = rule(copy, event)
        end = "deleted" if not copy or copy[1] is None else copy[1]
        counts[end] = counts.get(end, 0) + 1
    return counts


print("forgets the deletion:  ", endings(forgets))
print("remembers the deletion:", endings(remembers))
```

The two rules use the same condition on position. The only difference is memory. The one that erases the record got 36 of the 120 orders right. The one that keeps the record, marked as deleted, got them all right. It is the repair the first pass asked for in "Your turn". The next part shows that it is not one choice among others.

The problem is over fifty years old. In January 1975, Paul Johnson and Robert Thomas wrote about how to keep copies of a user directory on ARPANET machines. They gave each entry the mark of its last change and the rule "keep the most recent". And they wrote, in plain terms, that deletion was **the main problem** of the system: whoever really erases an entry recreates it on receiving a late change, and so has to remember the deletion until it is safe to forget [@johnson1975, p. 4-7].

# linhas
## Line 4: keeping only the last event is safe for the copy
The `QUALIFY` throws away all of a card's events except the one with the highest position. Does that change the result?

::: teorema Net effect
Take the rule "keep the record with the highest position", with the deletion stored as a record. Applying a whole batch of events, in any order and with repeats, leaves the copy the same as applying only the event with the highest position for each key.
:::
::: demonstracao
Take one key. The final record is the maximum, by position, of the record already there and all the events in the batch. The maximum of a set does not change if we remove elements that are not the greatest. Different keys do not interfere.
:::

The net effect saves work at the target. The Snowflake team, in 2023, described queries that return a table's changes between two moments, and points out that SQL had a way of **applying** changes and none of **asking** for them [@akidau2023]. When you use a feature like that, the first question for the documentation is whether it delivers the net effect or each step. A card created and deleted between the two moments vanishes from the first and appears in the second.

## Line 7: forgetting a deletion has a price that can be proved
Marking as deleted is a nuisance: every query needs the filter. Could we really erase it and invent a cleverer rule?

::: teorema Whoever forgets cannot tell apart
Suppose events may arrive repeated or out of order. A target that keeps nothing about absent keys cannot be right in every case.
:::
::: demonstracao
Two worlds. In the first, card 2 never existed at the target, and the event "created, position 105" arrives. The right thing is to insert it. In the second, card 2 was created at 105 and deleted at 130, the target applied both, and a **repeat** of "created, position 105" arrives. The right thing is to ignore it.

The target is in the same state, with nothing about card 2, and receives the same event. It will do the same thing in both worlds, and in one of them it will be wrong.
:::

The proof points to the ways out, because each one denies an assumption. If the order is guaranteed and the position is written together with the data, no repeat gets through, and the deletion can be final. If it is not, keep the memory of the deletion, known as a **tombstone**.

## The tombstone does not have to last for ever
Johnson and Thomas already had the answer: forget it once you know that no old change can still arrive [@johnson1975, p. 7-8]. In a stream from a single database, that fits in one number.

::: teorema A floor in place of the tombstones
Let $F$ be a position such that every event up to $F$ has already been applied at the target. Erase the tombstones with a position up to $F$, and from then on ignore every event with a position up to $F$ whose key is absent. The target behaves as if it had kept all the tombstones.
:::
::: demonstracao
An event at position $q$ arrives for an absent key. If $q \le F$, it has been applied before, because all those up to $F$ have. It is a repeat, and the key is absent because something at a higher position deleted it. Ignoring it is what the tombstone would do. If $q > F$, no erased tombstone has a position greater than $q$, so none would have held it back. The event follows the ordinary rule.
:::

The danger lives in the word "every". If the stream has twelve lanes and one of them has stopped, $F$ is the position of the furthest behind, and not that of the clock. A clean-up such as "erase tombstones more than seven days old" swaps the proof for a bet: that no lane stays stopped for a week. It may be a good bet. Write it down, along with the alarm that says when it no longer holds.

Nor is a tombstone a licence to keep the data of someone who asked to leave. The key and the position are enough to hold back the repeat; name, balance and telephone can be emptied at the same moment. And the key, on its own, may still identify someone. The subject continues in [aula:kafkaseg].

## Line 8: without the previous value, no total can be maintained
Copying a table needs only the after. Maintaining a **summary** needs more. The dashboard wants the sum of the balances without rereading the table at every event.

```sql rodar
CREATE TABLE event (n INT, op TEXT, before_v INT, after_v INT);
INSERT INTO event VALUES
  (1, 'c', NULL, 50), (2, 'c', NULL, 80),
  (3, 'u', 50, 30), (4, 'd', 80, NULL);

SELECT sum(coalesce(after_v, 0) - coalesce(before_v, 0)) AS with_before,
       sum(coalesce(after_v, 0)) AS only_after
FROM event;
```

With the before, each event contributes the difference, and the sum is 30, which is right. Without it, the calculation treats each change as new money.

::: teorema The sum cannot stand on its own
A target that keeps only the total and receives events with the new row, without the old one, cannot keep the total right in every case.
:::
::: demonstracao
World A: cards with 50 and 80. World B: cards with 60 and 70. The stored total is 130 in both. "Card 1 now has 30" arrives. The right total is 110 in A and 100 in B. Same state, same event, different answers.
:::

Nam Huyn gave the general form of this question in 1997. A view can maintain itself in the face of a change when the new value is the same for **every** base compatible with what the warehouse holds [@huyn1997, p. 27, 29]. The proof above exhibits two compatible bases that disagree. He also showed that views that each fail alone can sometimes hold up **together** [@huyn1997, p. 27]. That is our case: if the target keeps the copy of the rows, the before is there, and the total becomes possible again. Timothy Griffin and Leonid Libkin had already dealt with the version with duplicates, which is the one that sums and counts require [@griffin1995].

One caution: the before works for sums and counts. It does not repair the highest balance. If the card with the highest balance is deleted, knowing that it had 80 does not say which comes second. The family of summaries where this happens is in [aula:groupby].

## What each event carries is a setting, and it has a price
In PostgreSQL, the table declares what the log keeps of the old row. The name is **replica identity**. We measured the default, the full and the empty one on our server; the row about an index comes from the manual [@pgalter].

| Identity | Ordinary change | Deletion |
|---|---|---|
| default, the primary key | the new row, and the old key if it changed | only the key |
| by unique index | the index columns, if they change | the index columns |
| full | the old row and the new one | the whole old row |
| nothing | only the new row | an event with no data at all |

To have the before, the usual way out is the full identity. How much does it weigh? We updated 10,000 rows, each with a text of 200 letters, and measured how much log was written:

| What was switched on | Log written | Relative to the first |
|---|---|---|
| default identity | 4.3 MB | 1.0 |
| full identity | 6.4 MB | 1.5 |
| default identity and a trigger that writes before and after to another table | 10.1 MB | 2.4 |

It is one machine, one table and one form of trigger. Wide rows raise the bill, and large columns stored separately raise it further: they start going to the log even when they do not change. The direction of the comparison is a guide. The trigger writes a new row, inside the transaction of someone who is selling. The log was going to be written anyway.

```svg alt="Three bars of log written: default identity 4.3 MB, full identity 6.4 MB, default plus a trigger 10.1 MB" legenda="Compare the lengths. The old value has a price, and the source database pays it."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="34" fill="#e6edf3" font-size="15" text-anchor="start">default identity</text><rect x="20" y="42" width="120" height="28" rx="5" fill="#34d399"/><text x="148.39999999999998" y="62" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">4.3 MB</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.0s" repeatCount="indefinite" path="M26 56H134"/></circle><text x="20" y="108" fill="#e6edf3" font-size="15" text-anchor="start">full identity</text><rect x="20" y="116" width="179" height="28" rx="5" fill="#facc15"/><text x="207.20000000000002" y="136" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">6.4 MB</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.8s" repeatCount="indefinite" path="M26 130H193"/></circle><text x="20" y="182" fill="#e6edf3" font-size="15" text-anchor="start">default plus a trigger</text><rect x="20" y="190" width="283" height="28" rx="5" fill="#fb8b8b"/><text x="310.8" y="210" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">10.1 MB</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="3.6s" repeatCount="indefinite" path="M26 204H297"/></circle><text x="20" y="242" fill="#a9b7c6" font-size="15" text-anchor="start">10,000 updates, rows of 200 letters</text></svg>
```

Before asking the database's owner for the full identity, see whether the target already keeps the previous version. It often does, and the before comes out of a query on the copy itself.

# quebre
## The column that was right on day one and empty on Tuesday
The following case comes from the author's practice, told in a fictional library. The fine is a calculated column: days late times rate. The team switches capture on. The initial load arrives with every fine filled in, someone compares the totals, and the delivery is approved. The following week, every record that was **changed** shows an empty fine.

The initial load is a query, and the query calculates the column. The stream comes from the log, and the log only has what was written. We reproduced it on PostgreSQL 18.7 with two columns sharing the same formula, one stored on disk (`stored`) and the other calculated on reading (`virtual`):

| Route | Stored fine | Fine calculated on reading |
|---|---|---|
| query on the table | 10 | 10 |
| `test_decoding` | 10 | **null** |
| native replication, factory settings | does not arrive | does not arrive |
| native replication, with `publish_generated_columns = stored` | 10 | does not arrive |

The same log, read in three ways, gave three answers. The option of publishing the stored ones arrived in version 18; before that, native replication carried no generated column at all [@pggencols]. Debezium's documentation, read on 30 December 2026, says that the usual translator does not capture the values of generated columns [@debezium].

The way out they chose was to carry days and rate and multiply at the target. It is expensive in a quiet way: the formula now lives in two places, and someone needs a test that compares them.

The larger lesson holds for any capture. **Checking the initial load does not check the capture.** They are two programs, which read from different places. The missing test takes five minutes: at the source, create a row, change one column of each type, change the key, delete. Then compare what arrived, column by column.

## Switching capture on stopped the counter
There is a worse trap, because it hits people who asked for nothing. We created a table with no primary key, with the system running. Then we created a publication for it, the normal step for anyone switching capture on. The next update made by the **source system** returned:

```text
ERROR:  cannot update table "solta" because it does not have
a replica identity and publishes updates
```

The table was called `solta`, "loose" in Portuguese. The reader did not even exist yet. The manual says that a published table needs an identity in order to replicate updates and deletions [@pgpub]. What it does not shout is who suffers: the error comes out at the counter, not in the report. List the tables without a key **before** publishing, and publish a chosen list of tables instead of "all of them".

The other way capture can bring the source down, the log that piles up while the reader is stopped, is in [aula:htap], with the calculation of the ceiling.

## Four hours became six seconds, but not because of the log
Luís Leite describes, in his dissertation at the University of Porto, a replacement made in a course management system. Before, a daily routine made at least 8,695 calls to an API to fetch 1,739 courses, and took over four hours. After moving to capture with Debezium and Kafka, the fetch took 5.98 seconds on average, over ten measurements [@leite2024, p. 42, 45].

It is a real and useful result. The reading "CDC is 2,400 times faster" would be wrong, and the text itself gives you what you need to see that. The six seconds were measured with the tables **already synchronised** [@leite2024, p. 45]. And the change replaced thousands of small calls with six batch queries [@leite2024, p. 43-44]. Much of the gain may have come from there. A third arrangement, six batch queries straight to the source, would separate the two effects, and it was not measured.

The author also records the price that remained: 26 copied tables, 4 views and 22 queries to maintain, and changes in the source database may break them [@leite2024, p. 44-45]. The row stream delivers the tables **from the inside**. What the API used to hide became the problem of whoever copies.

## The log counted who corrected, and the room heard who made mistakes
The bus card company, the people and the numbers from here on are invented.

Capture has been live for a month, to maintain the card balances for analysis. On Monday, Januário, from audit, finds out that the stream keeps **every** change. He has been looking for something specific for a year. In 2025, someone would top up a card, print the receipt and then correct the amount. The loss was 4,100 reais, and nobody was identified. The table showed only the final value. The log shows the path.

He asks Mirtes, who built the capture, for a list of corrections by attendant. It takes her twenty minutes. Zuleide, from the North terminal, appears with 212 in the month. The next person has 31.

The request is legitimate, and the list has no wrong number. Abílio, who runs the ticket counters, reads the first line and says: "Zuleide? I watched that woman train half the team." Januário replies: "Then she knows how it is done." Both look at Mirtes.

```sql rodar
CREATE TABLE event (pos INT, topup INT, amount INT, who TEXT);
INSERT INTO event VALUES
  (1, 1, 500, 'machine 7'), (2, 1, 50, 'Zuleide'),
  (3, 2, 300, 'machine 7'), (4, 2, 30, 'Zuleide'),
  (5, 3, 40, 'Zuleide'),
  (6, 4, 200, 'Benício'), (7, 4, 20, 'Zuleide'),
  (8, 5, 900, 'machine 7'), (9, 5, 90, 'Zuleide');

WITH v AS (
  SELECT *, lag(who) OVER (
    PARTITION BY topup ORDER BY pos) AS typed_by
  FROM event)
SELECT who AS name, count(typed_by) AS fixed,
       (SELECT count(*) FROM v AS x WHERE x.typed_by = v.who)
         AS had_fixed
FROM v GROUP BY who ORDER BY fixed DESC, had_fixed DESC;
```

The query uses nine invented rows of the same kind. The `who` column is filled in by the system with **whoever wrote last**. In a correction, that person is the one who fixed it. The one who typed the corrected amount is in the **previous** event of the same top-up. Counted that way, Zuleide fixed four and had none corrected. Three were born in machine 7 and one at Benício's counter.

The real story was one phone call away. The self-service machines in the North read old notes badly, and anyone who leaves with the wrong amount is sent to her counter.

```svg alt="Two cards joined by an arrow: machine 7 writes 500 and Zuleide writes 50. Below, the list counted 4 corrections by Zuleide; the mistakes were 3 by machine 7, 1 by Benício and none by Zuleide" legenda="The name sits on the second event, and the mistake was born in the first. Both counts read the same nine rows."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="26" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">One top-up, two events</text><rect x="20" y="44" width="150" height="86" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="95" y="70" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">machine 7</text><text x="95" y="95" fill="#e6edf3" font-size="16" text-anchor="middle">amount 500</text><text x="95" y="118" fill="#a9b7c6" font-size="15" text-anchor="middle">who typed it</text><rect x="230" y="44" width="150" height="86" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="305" y="70" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">Zuleide</text><text x="305" y="95" fill="#e6edf3" font-size="16" text-anchor="middle">amount 50</text><text x="305" y="118" fill="#a9b7c6" font-size="15" text-anchor="middle">who fixed it</text><path d="M172 87H224" stroke="#e6edf3" stroke-width="2.5"/><path d="M216 80l10 7l-10 7" fill="none" stroke="#e6edf3" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M172 87H224"/></circle><text x="20" y="166" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">What the list counted</text><text x="20" y="192" fill="#fb8b8b" font-size="17" text-anchor="start" font-weight="700">Zuleide: 4 corrections</text><text x="20" y="226" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">What the room wanted to know</text><text x="20" y="252" fill="#facc15" font-size="17" text-anchor="start" font-weight="700">machine 7: 3 mistakes</text><text x="20" y="276" fill="#facc15" font-size="17" text-anchor="start" font-weight="700">Benício: 1 · Zuleide: 0</text></svg>
```

### The same data, three uses
Januário was not wrong to look. Fraud with passengers' money is his business. Nor was he wrong to think the log would help. What changed, without anyone deciding, was the **purpose**. Mirtes asked for access to the log to copy balances. The counter team never knew that each correction was being kept.

Brazil's data protection law asks for a specific and informed purpose, use compatible with it, and the minimum necessary [@lgpd, art. 6, I to III]. Whether a fraud inquiry fits there is a question for whoever answers for personal data in the company, and not for Mirtes at five in the afternoon.

**Deliver the list every week.** Januário gains speed. The price shows within a month: people who correct start avoiding the correction, or asking someone else to write it. The column he wanted to read stops telling the truth.

**Erase the events in the middle at capture.** The target receives only the final state. Nobody is exposed. The company gives up the only trace of a fraud that has already happened.

**Split into two targets.** Analysis receives the state. The corrections go to a separate table, for 90 days, with the number of the machine or counter and no name. The name is opened for a particular case, with the reason in writing and two signatures, one from audit and one from whoever looks after personal data. The team is told, with an example, what is recorded.

They chose the third. It has a cost. Januário waits two days for something he knows is ready. A fraud spread in small amounts over many counters may never add up to a reason to open a name, and he left that in writing. Mirtes gained a sensitive table to look after. And Zuleide was told by Abílio that her name had been passed around, which nobody wanted to do.

### What research says about reading people in records
Hospitals have been here before. The electronic health record writes down every access, for security, and researchers began using that record to study clinical work. Adam Rule and colleagues reviewed 85 of those studies. Only 19 checked the measure in some way, and 9 did so by watching people work, with varying accuracy [@rule2019]. We read the abstract. The figure does not prove that the measures were wrong. It says that hardly anyone had verified them.

A 2026 paper, not yet peer reviewed, explains why the reading misleads. Each row belongs at the same time to one person's work, one patient's path, one team's action and one process, and reading along a single axis is only partial [@eberhard2026, p. 2]. Zuleide's correction sits on her axis and on the machine's. The authors draw a governance rule from this: studying processes and evaluating individuals are uses of a different nature, and the second is high risk and calls for its own justification [@eberhard2026, p. 4].

It is healthcare, not transport, and the text is an argument, not an experiment. On what monitoring does to the people monitored there are meta-analyses, discussed in [aula:metricaspessoas].

::: exercicio Answer Januário
He writes: "I need the list of corrections by attendant by tomorrow, the director already knows." You are Mirtes. Write the reply in up to seven sentences.
:::
::: solucao
One version: "Januário, the record of corrections can be used in the inquiry, and I want to help. The list by attendant that I made yesterday misleads: it counts who fixed the amount, not who wrote the wrong one, so I ask that it not be passed on. Today I can send you the corrections by machine and by counter, without names, with the value before and the value after. To open names, I need the case you want to look into and the agreement of whoever looks after personal data, because capture was authorised for copying balances. If you give me dates and amounts from 2025, I will set those events aside now, so that they are not lost at the 90-day limit. I will tell the director these two points, with you in copy."

**Marking, from 0 to 5.** Recognises that the inquiry is legitimate (1). Corrects their own mistake, with the reason, and asks for the list to stop (1). Delivers something useful in time (1). Says what is missing in order to open names, without pretending it is impossible (1). Preserves the evidence that the time limit would erase (1). Zero for anyone who sends the list "only this once", and for anyone who accuses Januário of persecuting someone.
:::

**One step up.** A principal separates state from movement in the first design, and asks of each column what it reveals about the people who work there. Whoever runs the place may recognise their own sentence. Leonor, the director, had approved the capture with "take everything, we will see later what it is for". It looked like prudence. In practice, it handed a technician, an auditor and a Monday afternoon the decision to watch a whole team. The question missing from the approval fits on one line: *what shall we come to know that we do not know today, and about whom?*

# agora
## The five-minute test, written down
Before approving a capture, make these six moves at the source, on a test table with the **same columns** as the real one. Write down what reached the target.

| Move at the source | What you want to see | Defect it reveals |
|---|---|---|
| create a row | every column, including the calculated ones | a column the translator does not carry |
| change a small column | the others stay as they were | large text wiped or replaced by a marker |
| change the key | the old key has gone | a phantom row |
| change twice in the same transaction | both steps, or only the last, as agreed | state confused with movement |
| delete, then create with the same key | one row, the new one | a tombstone that blocks the creation |
| two crossed sessions, with the reader crashing between them | both changes | resuming from the wrong position |

The last row is the only one that needs two windows open, and it is the one hardly anybody tries.

## Exercises, from reading to proof
::: exercicio 1. Read the stream
These arrive, in this order, with change and commit positions: card 5, balance 20 (210, 230); card 6, balance 90 (205, 240); card 5, balance 25 (235, 250). The reader crashes after the first. What position should it have stored? What is lost if it stored that of the change? Is the final state of card 5 at risk?
:::
::: solucao
It should have stored 230. With 210, the filter throws away the change to card 6, at position 205, and card 6 keeps the old value. Card 5 is not at risk: 235 is greater than 210 and than 230, and passes both filters. The error falls on a different card from the one being processed, and that makes it hard to find.
:::

::: exercicio 2. How much more log?
The database writes 2 GB of log an hour, and half of it comes from updates to the tables you want to capture. Use the ratios measured in the lesson to estimate the log per hour with full identity on those tables, and with a trigger. Why might the estimate be far out?
:::
::: solucao
The updates write 1 GB. With full identity, $1 \cdot 1.5 = 1.5$, and the total goes to 2.5 GB. With a trigger, $1 \cdot 2.4 = 2.4$, and the total goes to 3.4 GB. The ratio depends on the width of the row, on large columns stored separately, on the indexes and on how often the database writes whole pages to the log. Measure it on your database, in a test environment, with rows of the real size.
:::

::: exercicio 3. The total by bus route
The target keeps only the total of boardings by route. An event moves a boarding from route 10 to route 32, and brings only the new row. Show that the target cannot get **two** lines of the dashboard right. What is the least information that solves it?
:::
::: solucao
From the event, the target knows there is a boarding on route 32. It does not know whether it was already there, with some other column changed, nor which route it left. World A: it came from 10. World B: it came from 41. The stored totals can be the same in both, and the right answer is different. The least information is the boarding's **old** route: subtract one from it, add one to the new one. If they are equal, nothing changes. The full identity brings that, and so does a copy of the boardings at the target.
:::

::: exercicio 4. Prove the floor, then break it
A stream has three lanes, with everything applied up to positions 900, 870 and 400. Someone erases tombstones up to position 870, "the median". Build a sequence that brings a card back to life. What is the right floor? What is gained by repairing the stopped lane?
:::
::: solucao
Card 8 is in the third lane: created at 300, updated at 500 and deleted at 600. The third lane is at 400. A second copy of the channel, used in a restart, has already brought the deletion at position 600, and the tombstone was written. The clean-up to 870 removes it. When the lane moves and delivers the update at position 500, the key is absent. If the program follows only the ordinary rule, it inserts card 8. If it ignores everything up to 870 on absent keys, it gets this one right and another wrong: a card created at 700 and not yet delivered would be thrown away for ever.

The right floor is the minimum, 400. Repairing the stopped lane makes the floor jump from 400 to close to 870 and frees all the tombstones in between. The slowest lane decides how much the target needs to remember.
:::

::: exercicio 5. A link that never existed
The source has orders and items. One transaction creates order 7 and two of its items. The two tables travel on separate channels. The target refuses an item without an order. Give two solutions and the price of each. What does the transaction identifier help you do?
:::
::: solucao
**Accept the orphan item** in a waiting area, and join it when the order arrives. The price is deciding how long to wait and what to do with those that never find a partner. **Apply by transaction**: gather the events by the identifier and write them all at once. Debezium can add to each event the transaction identifier and the event's order within it [@debezium]. The price is waiting for the whole transaction, including the one that changed a million rows.

Removing the integrity rule from the target also "solves" it, and passes the doubt on to whoever queries. On consistent cuts across tables, see [aula:htap].
:::

::: exercicio 6. Qualifying level: the hospital that wants everything
A fictional hospital wants to capture its bed database. **Operations** needs to know within a minute that a bed has been freed. **Finance** wants the month's total of bed days, with no difference. **Quality** wants to study how often a discharge is recorded and undone. **Research** asks for "every event, for ever". The database belongs to a supplier, who allows the log to be read and does not allow tables to be changed. Three of the 40 tables have no key. The total of bed days is a column calculated on reading.

Write one page: what each area receives, what is refused, which test comes before delivery and which fact would change the design.
:::
::: solucao
**One defensible answer.** Operations receives the state of one table, with a filter by position and a tombstone. Finance receives the total calculated at the target, from the copied bed days, because the calculated column does not travel; it is checked against the hospital's own closing figures, and not against the copy itself. Quality receives the movement of **one** column, the discharge status, without identifying who recorded it. Research receives a no with a door in it: state the question, and the time limit and the columns follow from it.

The three tables without a key stay out of the publication until the supplier creates a key, because publishing them may block updates in the hospital. If reading the before is necessary and the supplier refuses the full identity, the before comes from the copy at the target.

**Another defensible answer.** For operations, a notice published by the supplier's own system, if there is one, in place of the log. It is steadier when the supplier changes the tables, and depends on the supplier's goodwill.

**Marking, from 0 to 10.** Separates state and movement by area (2). Notices the calculated column and where the calculation belongs (2). Treats the tables without a key as a risk to the hospital, and not to the analysis (2). Limits the data on who recorded the discharge, with a written purpose (2). Describes the test with deletion, key change and crossed sessions (1). Names the fact that changes the design, for example the supplier moving to a new database version (1).
:::

## A research plan that fits in a month
**Question.** What share of a table's changes lasts less than the interval of the daily load, and therefore exists only in the log?

**Data.** A table of yours, with authorisation, for four weeks: key, position, commit time and name of the column that changed. No values and no people.

**Method.** For each change, work out how long the value lasted until the next one. Plot the whole distribution. Mark the share that lasted less than a minute, an hour and a day.

**Threats.** Routines that write the row without changing anything inflate the count: separate them. Four weeks may not include a quarter end. And the presence of the study changes behaviour, if the team knows that corrections are being counted; say that the study is about the table, and keep to it.

**What would change your mind.** If hardly anything lasts less than a day, a daily load with a list of keys to find deletions delivers almost the same, with one part fewer.

# lembrar
## What is firm, what was measured and what is a choice
- **Proved, with the assumptions in view.** On the same row, the position of the change gives the right order. For resuming the reading, only the position of the commit will do. Keeping the last event of each key is enough for the state. Whoever forgets the deletion cannot always be right. A total on its own cannot be maintained without the previous value.
- **Measured by us, on PostgreSQL 18.7.** The delivery order went backwards in position. A table without a key stopped accepting updates when it was published. The column calculated on reading arrived empty. The full identity wrote 1.5 times the log; the trigger, 2.4 times. The manual cited is that of version 19, released in November 2026.
- **Choice.** Which tables go in, state or movement, for how long, and who may see the path.

How far we read: of the 18 works in this lesson, 4 were read only in the abstract, the one from 2000 on the four routes, the one from 1995 on views with duplicates, the Snowflake one and the review of access records. The note on each one says so.

## The debate: read the log or ask the application
::: debate Whose is what sits in the log?
**Read the log.** Nobody has to change the source system, and nothing escapes: the correction made by hand in the database appears too. It is the argument of whoever inherited a system they cannot alter.

**Ask the application.** The log exposes column names, values in the middle and internal decisions. When the source team renames a column, it breaks something it never knew existed. The Porto dissertation shows both sides in the same case: reading the log removed the wait, and the 26 copied tables became a dependency [@leite2024, p. 44-45]. Op-Delta, in 2000, was already betting on capturing the operation, closer to the intention [@ram2000].

The two positions agree on something the design tends to forget: the team that owns the database needs to **know** it is being read. The written request is [aula:confirmarorigem]; how to publish what was agreed, [aula:contrato].
:::

## Open problems
::: aberto A view that maintains itself, for any query
Budiu and colleagues show how to turn any query, within a rich language, into another that works only with the changes [@budiu2022, p. 1-2]. The cost does not vanish: joins require storing a volume of data proportional to the tables [@budiu2022, p. 2]. **Question:** which of your company's dashboards fit in a small state? **Method:** classify the most used queries as linear, with a join and with a maximum, and measure the state each one needs. **Threat:** a query seldom used may be the one for the year end. **It would change the conclusion:** if nearly all are sums and counts, copying by changes wins comfortably.
:::
::: aberto Measures about people taken from machine records
The review of the 85 studies found few measures checked by observation [@rule2019], and the 2026 text asks for tests at several sites before comparing [@eberhard2026, p. 3-4]. **Question:** whom does your record name, the person who did it, the one who fixed it or the one whose session was open? **Method:** draw 50 events at random and ask the people involved. **Threat:** memory fails after a few days, and whoever answers may feel judged. **It would change the conclusion:** high and stable agreement, verified by someone from outside the area.
:::

## For Monday
1. Which position does our reader resume from, that of the change or that of the commit?
2. Which published tables have no key?
3. Which columns are calculated, and what arrived of them after an **update**?
4. How long does a tombstone last, and what alarm says when that time is no longer safe?
5. What has the stream come to know about the people who work here, and who decided that?

To go on, read the text by Johnson and Thomas, which is ten pages long and contains half of this lesson. Then open two sessions on a test database, cross two transactions and watch the position go backwards. The lesson [aula:connect] takes this stream to Kafka, and [aula:backfill] shows what to do when it has been wrong for a whole week.
