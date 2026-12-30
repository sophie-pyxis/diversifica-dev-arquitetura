# ideia
## Migrating is copying a target that moves
The first pass gave a recipe in four steps. To know when it works, and when it fails in silence, you have to say carefully what each part is.

A database has a **state**: for each key, the current value, or nothing. It also writes a **log**, the list of changes in the order in which they took effect. Each row of the log has a **position**, a number that only grows. If you take the initial state and apply the changes up to position $p$, you get the state at position $p$. Let us call it $S_p$.

::: definicao A copy that catches up with the source, in this lesson
The target **catches up** with the source at position $p$ when its content is exactly $S_p$: the same keys, with the same values, after the agreed conversion. The **lag** is the distance between $p$ and the source's current position.
:::

The definition is this lesson's own, and it clears three confusions out of the way. The target is never "equal to the source": it is equal to the source **at a position**. "It is in sync" means that the lag is small, and says nothing about being right. And "equal" depends on an agreed conversion, because a text field in one database may become a number in the other.

Migrating with the service running brings together three jobs with different rhythms. The **initial load** reads a great deal that is standing still. **Change data capture**, known as CDC, reads a little that never stops. **Verification** reads both ends and asks whether it worked. Teams estimate the first one well, forget the rhythm of the second and leave the third for the week of the cut-over.

## The question is almost fifty years old
In 1978 Daniel Rosenkrantz studied how to take a copy of a database while people were using it. He separated the methods by a question that is still useful: does the finished copy represent the database as it was at the start, at the end or at some instant in between? And he found the number that governs everything: the ratio between the speed of copying and the speed of change. For some methods it must exceed one [@rosenkrantz1978]. The "Watch it run" section does that sum, and reaches the same conclusion.

The same idea is in the backup you may already use. The PostgreSQL manual says that the starting point does **not** need to be a perfectly consistent copy of the files: any internal inconsistency is corrected when the log is applied on top [@pgpitr]. A migration without downtime is a backup that never finishes being restored, until the day someone starts using it.

What has changed since then is the size and the mixture. Copies used to go from one database to another of the same kind. Today the copy crosses different products, and one product's log is not understood by the other. That is why programs appeared that sit in the middle, read the log, translate and write. The paper on DBLog, from Netflix, dates from 2020 and deals with the problem that was left: how to make the initial load and the capture move **together**, with no lock and without swapping the order of events [@andreakis2020].

## Four ways of knowing what changed
Capture from the log is the preferred one, and not the only one. Each way sees different things, and what it does not see becomes a difference with no warning.

| Where the news of the change comes from | What it sees | What it misses |
|---|---|---|
| The database's log | Everything that was committed, in order | Needs permission and a log that is kept |
| An audit table, filled by a trigger | Everything that goes through the trigger | Adds work to every write |
| The application writes to both | What that program does | The overnight script, the manual fix, the failure halfway |
| A "changed at" column | New and changed rows | **Deleted** rows, and columns someone forgot to update |

The last row is the one most used in small systems, and the most treacherous. A deleted row has no change date, because it no longer exists. The target keeps it for ever.

::: debate Capture in the database or in the application?
**Netflix argues for the log.** The DBLog paper says that writing to both sides from the application has limits of feasibility, robustness and maintenance [@andreakis2020, p. 1].

**Stripe did it from the application**, with hundreds of millions of subscriptions. The data model was going to change as well, and the old database's log cannot speak the language of the new table. The team started writing to both tables, copied what was missing from a snapshot read outside production and compared the reads in production before switching [@xu2017].

**Notion took the middle road.** It turned down writing directly to both databases, because any failure on one side drives them apart. It also turned down PostgreSQL's replication, which could not keep up with the volume of writes during the load. It chose an audit table and a program that walks through it [@notion2021].

All three choices are defensible, and what separates them fits in one question: **does the format change along the way?** If it does not, the log is more complete. If it changes a lot, someone has to translate, and the translation can live in the program in the middle or in the application. The second option brings back the problem in [aula:duplaescrita], and is worth it only with a check that is never switched off.
:::

## Take everything first, or fetch when someone asks
The method in this lesson is **eager**: it copies everything, waits to catch up and only then switches. There is an opposite family, which switches first. The target starts almost empty and takes over. When someone asks for a piece of data that has not arrived, it is fetched from the source at that moment. Meanwhile, the rest is pushed across little by little.

Zephyr, from 2011, is an example from research. It combines the two phases, pulling on demand and pushing in the background, and its authors measured the price on the prototype: no unavailability, a few dozen operations that failed and a 10% to 20% change in average transaction time [@elmore2011]. Stripe used a modest version of the idea inside the common method: each subscription that changed was copied to the new table at that moment, and a later load took the ones nobody had touched [@xu2017].

| Question | Copy beforehand | Fetch on request |
|---|---|---|
| When the target takes over | At the end | At the start |
| The proof of equality | Before anyone depends on it | Afterwards, with people using it |
| Giving up halfway | Delete the target | Both sides already hold new truth |
| Who feels the slowness | The source, during the load | The person asking for cold data |
| Suits | Data that needs proof | Relieving a full machine in a hurry |

The third row decides most modernisation cases. In the eager copy, giving up costs the target, which nobody uses. In the lazy one, from the first minute there are writes that exist only on the new side. The research that created the second family was solving another problem: moving a customer between machines **of the same system**, with no conversion, to spread the load. Outside that setting, use it with care, and know that the point of no return has moved to the first day.

## What stays in the neighbouring lessons
This lesson takes the data to the point where the target is equal, with proof. Deciding **who is in charge** at each phase is [aula:fonteverdade]. The moment to switch, and to go back, is [aula:corte]. Changing the shape of a table inside the same database is [aula:expandir]. Keeping both sides accepting writes is [aula:bidirecional]. The check that carries on afterwards is [aula:reconciliar]. Comparing **answers** instead of data is [aula:sombra]. How the log is read from the inside is in [aula:cdc].

And there is one proof we will not repeat. A database change can be undone if, and only if, the conversion does not confuse two different rows: that is demonstrated in [aula:reversivel], with the size of the note that keeps what would be lost. Read that lesson before joining two columns into one.

# imagine
## What the notebook shows and what it hides
The picture of the notebook gets the main thing right: the mark comes **first**. Whoever marks afterwards does not notice the gap, because the copied notebook looks complete. It also shows that the two stages are different in nature. Copying the page is heavy work that stands still. Following the board is light work with no end.

It misleads in four places.

**The teacher only adds.** On the board, what has been written stays. In a database, rows change and vanish. Imagine that the teacher also rubs out and corrects what she has already written. Copying the page and then following only the new lines would leave in your notebook sentences she has withdrawn.

**You copy faster than she writes.** If she wrote faster than you, the second stage would never end. The picture assumes the opposite without saying so.

**There is one notebook and one hand.** In a migration, dozens of programs copy different pieces at the same time, while another applies the changes. Two of them may write on the same row, and the order in which they arrive decides what stays.

**You can check by looking.** Two pages can be compared in a minute. Four hundred million rows cannot. The check becomes a project with machines, a deadline and an owner.

What the picture hides is the best argument in its favour. If you lose the mark, you can make another and start again. Your classmate's notebook is still there, whole. **While the source is in charge, almost every copying error has a cheap repair.** That is the reason for spending checking time before the cut-over, not after it.

# preveja
## Five predictions that published migrations contradict
You predicted `False` for the first comparison. People running a migration make predictions with a deadline and money on top. These five turn up in almost every meeting, and the public accounts have already answered them.

**"It has copied 99.9999%, we are nearly there."** Discord moved trillions of messages to another database at up to 3.2 million a second. Days later the team gathered to watch the number reach a hundred, and it stopped at 99.9999%. The program was timing out as it read the last pieces, which held an enormous quantity of markers for deleted messages, never cleaned up. Clearing that stretch solved it in seconds [@ingram2023]. The end of a copy gathers the cases nobody foresaw, because the straightforward ones have already gone.

**"The last piece is proportional."** At Messenger, 99.9% of the accounts were moved in two weeks. The remaining 0.1% took **another two** [@messenger2018]. They were accounts that never stopped receiving messages, and a second method had to be built for them. Leave room in the plan for a route for whatever does not fit the common method.

**"Copying is slow, and catching up is quick after that."** It depends on a division, which the next section shows. The Notion team reports that the bottleneck in the final switch was precisely the speed of catching up with what was missing. The service was down for a few minutes, and the team believes that one more week spent optimising that step might have avoided the downtime [@notion2021].

**"We counted the rows, and it matched."** The defect in the first pass left a wrong account with a right count. The "Line by line" section compares four proofs with four kinds of damage, and the count notices one of them.

**"The old data is fine."** At the state treasury of Pernambuco, in Brazil, the replacement of the system that controls goods in transit had eight months to move the data. It took eighteen [@mendonca2009, p. 101]. A good part of the delay came from correcting the **source**. At some point a business rule had changed the meaning of certain columns, and nobody had recorded when [@mendonca2009, p. 106]. The copy would be faithful and wrong at the same time.

## The error of reasoning behind all five
All five have the same shape: they use the **average** to predict the **end**. The average speed, the average row, the average account. A migration ends when the last row arrives, and the last row is unlike the others. It is the largest, the oldest, the most often changed or the one with a character nobody uses any more.

A cheap remedy is to look for the worst rows **before** starting. Ask the database for the ten largest, the ten changed most often per hour, the ten oldest, and ten with an empty field where there should not be one. Migrate those forty first, in a rehearsal. If they get through, the average will too.

# rodar
## The same design, with two real databases
The program in the first pass used dictionaries. This one uses two SQLite database files, which it creates itself in the folder where it runs, and does the capture the way Notion did: three triggers at the source write each insertion, change and deletion to an audit table. The copy moves in batches of a hundred rows. Between one batch and the next the service carries on: a balance changes, an account is deleted, another is born.

```python rodar
import sqlite3


def note(action, row):
    return f"""create trigger t_{action} after {action} on account
    begin insert into log(id, balance) values ({row}); end;"""


def create():
    s = sqlite3.connect("source.db")
    s.execute("create table account(id integer primary key, balance)")
    s.executemany(
        "insert into account values (?, 100)",
        [(n,) for n in range(1, 1001)],
    )
    s.execute("""create table log(position integer primary key,
                                  id, balance)""")
    s.execute(note("insert", "new.id, new.balance"))
    s.execute(note("update", "new.id, new.balance"))
    s.execute(note("delete", "old.id, null"))
    t = sqlite3.connect("target.db")
    t.execute("create table account(id integer primary key, balance)")
    return s, t


def movement(s, turn):
    s.execute(
        "update account set balance = balance - 30 where id = ?",
        (turn * 7 + 1,),
    )
    s.execute("delete from account where id = ?", (turn * 90 + 5,))
    s.execute("insert into account values (?, 20)", (2000 + turn,))


def copy(s, t, batch=100):
    last, turn = 0, 0
    while rows := s.execute(
        "select * from account where id > ? order by id limit ?",
        (last, batch),
    ).fetchall():
        t.executemany("insert into account values (?, ?)", rows)
        last, turn = rows[-1][0], turn + 1
        if turn <= 10:
            movement(s, turn)


def apply(s, t, mark):
    for _, id, balance in s.execute(
        "select * from log where position > ? order by position",
        (mark,),
    ):
        t.execute("delete from account where id = ?", (id,))
        if balance is not None:
            t.execute("insert into account values (?, ?)", (id, balance))


def different(s, t):
    read = "select * from account"
    left = set(s.execute(read)) ^ set(t.execute(read))
    return len({id for id, _ in left})


source, target = create()
(mark,) = source.execute("select coalesce(max(position), 0) from log").fetchone()
copy(source, target)
print(
    "accounts that differ after the copy:",
    different(source, target),
)
apply(source, target, mark)
print("after the log:", different(source, target))
apply(source, target, mark)
print("applying it all again:", different(source, target))
```

Twenty accounts come out of the copy different. Ten have an old balance. The other ten are accounts **deleted** at the source that live on in the target. After applying the log from the mark, none. Applying everything a second time does no harm, because each row of the log carries the final value.

Try three kinds of damage, one at a time. Move the reading of the mark to after the copy. Take out the deletion trigger. Replace the final value with a difference, such as "take away 30". In none of the three does an error message appear.

## The sum that decides whether the copy catches up
Copying takes time, and during that time the queue of changes grows. Afterwards the target has to apply the queue **and** whatever keeps arriving.

::: teorema When the copy catches up
The initial load takes a time $T$. The source writes, on average, $w$ changes per second, and the target can apply $a$ per second. Nothing is applied during the load. If $a > w$, the queue is gone $\dfrac{wT}{a-w}$ after the end of the load, and the total since the mark is $\dfrac{aT}{a-w}$. If $a \le w$ and $w > 0$, the queue is never gone.
:::

::: demonstracao
At the end of the load there are $wT$ changes in the queue. From then on, each second $w$ arrive and $a$ leave, so the queue changes at the rate of $w - a$. If $a > w$, it shrinks by $a-w$ per second and reaches zero after $wT/(a-w)$. Adding $T$, the total is $T\,\frac{(a-w)+w}{a-w} = \frac{aT}{a-w}$. If $a \le w$, the queue does not shrink and stays at $wT > 0$ or more.
:::

It is the ratio Rosenkrantz identified in 1978, in other clothes [@rosenkrantz1978]. Cartório Digital has 400 million rows, copies 20 thousand a second and receives 800 changes a second, all invented numbers. The load takes 5 hours and 33 minutes.

| The target applies, per second | Time to catch up, after the load | Total since the mark |
|---|---|---|
| 800 | Never | Never |
| 1,000 | 22 h 13 min | 27 h 47 min |
| 1,600 | 5 h 33 min | 11 h 7 min |
| 4,000 | 1 h 23 min | 6 h 57 min |

Look at the second row. The target is 25% faster than the source, which looks like a healthy margin, and the wait is **four times** the load. The margin that matters is the difference $a - w$, not the ratio.

The last column has another use: it is the minimum time the log must be kept. If the source deletes the log when it is a day old, the second row loses changes and the migration starts again. The documentation of the AWS migration service says that 24 hours is usually enough [@awsdmscdc]. Usually. Do your own sum and double it.

```svg alt="Timeline of the queue of changes: at the mark it is zero, it rises during the load, falls while the target applies it and reaches zero when the target catches up with the source" legenda="The climb lasts as long as the load and has the slope of what the source writes. The descent has the slope of the difference between applying and writing. If the two speeds are equal, the second line lies flat and never touches the ground."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M36 40V196H388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M50 196L170 76L300 196Z" fill="#6aaeff" opacity=".22"/><path d="M50 196L170 76L300 196H384" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M50 58V196M300 110V196" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M170 76V196" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><text x="56" y="54" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">mark</text><text x="306" y="104" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">caught up</text><text x="176" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">longest queue</text><text x="110" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">load</text><text x="235" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">applies queue</text><text x="345" y="218" font-size="15" text-anchor="middle" fill="#34d399">in step</text><text x="12" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">changes waiting</text><text x="212" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">time</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 196L170 76L300 196H384"/></circle></svg>
```

## The average hides the time of day
The company does not write 800 a second all day long. Suppose 3,000 during business hours and 400 the rest of the time. The average is 1,375. The program starts at midnight, copies for six hours and shows the queue at the end of each day, for three speeds.

```python rodar
def day(applies, queue, copying):
    for hour in range(24):
        writes = 3000 if 9 <= hour < 18 else 400
        out = 0 if hour < copying else applies
        queue = max(0, queue + (writes - out) * 3600)
    return queue


print("changes in the queue at midnight, in millions")
for applies in (1300, 1500, 4000):
    queue, row = 0, []
    for n in range(5):
        queue = day(applies, queue, copying=6 if n == 0 else 0)
        row.append(round(queue / 1e6, 1))
    print(f"applies {applies}/s:", row)
```

At 1,300 a second, below the average, the queue grows by 6.5 million a day. It is the kind of problem that alarms nobody: every morning the dashboard shows the queue going down, and it never gets to the bottom. At 1,500, slightly above the average, midnight always finds 24.8 million waiting, which are gone at about six in the morning. The copy catches up, for a few hours, once a day. **The cut-over fits only in that interval.** At 4,000, it keeps pace even with the peak.

Draw your own chart of the queue by hour before setting the date of the cut-over. A migration that catches up at six in the morning cannot be cut over at six in the evening.

Three measures raise $a$ without buying machines. Apply changes to **different keys in parallel**, keeping the order within each key. Gather several changes to the same row and write the last one. Create the target's indexes after the load, not before. The first is proved in the next section.

## What the published accounts show, side by side
The numbers below come from those who did the work. They are useful for setting expectations, not for comparing teams: volume, format and risk are different.

| Case | What it moved | How long it took | Downtime for the switch |
|---|---|---|---|
| Notion, 2021 | One PostgreSQL database split into 480 parts, in 32 databases | A load of about 3 days, with 96 processors | A few minutes [@notion2021] |
| Discord, 2022 | Trillions of messages | Forecast of 3 months; with its own program, 9 days | None reported [@ingram2023] |
| Messenger, 2018 | More than 1 billion accounts, petabytes | 4 weeks, half of them for 0.1% of the accounts | None reported [@messenger2018] |
| Facebook, 2016 and 2017 | Tens of thousands of replica sets | About a year, at 200 to 300 GB an hour in each set | Change of replica [@matsunobu2020, p. 3225-3226] |
| Shopify, up to 2018 | More than 70 TB between parts of the same system | Many small moves, one shop at a time | Seconds per shop [@wu2018] |
| GitHub, 2021 | 130 of the busiest tables | Replica prepared beforehand | Tens of milliseconds, with some errors [@maurer2021] |
| Pernambuco treasury, 2008 | 129 million rows, from a mainframe to a new database | An 18-month project; 2 days per month of data | System switched in August [@mendonca2009, p. 101, 109 and 114] |

Do the sum for Discord: 3.2 million a second, for nine days, is 2.5 trillion. The published number adds up, if the top speed lasted nearly the whole time.

Two readings. The **downtime** hardly depends on the volume. It depends on the size of the queue at the moment of the switch and on what is verified with the service stopped. Academic research reached the same point: Albatross, from 2011, made for databases with shared disks, copies the state in rounds while the service carries on and stops only for the last. The measured unavailability went down to 300 milliseconds, in the best case [@das2011]. And the **duration** depends on what nobody puts in the title: correcting the source, dealing with the exceptions, waiting for neighbouring systems.

## The copy that starts from zero may never finish
A long copy meets failures: the network blinks, a machine restarts, a process runs out of memory. If it does not record where it stopped, each failure throws everything away. The effect is far larger than intuition suggests.

::: teorema The price of not saving progress
Failures happen at random, on average one every $1/\lambda$ hours. A copy of $T$ hours that starts from zero at each failure takes, on average, $\dfrac{e^{\lambda T}-1}{\lambda}$ hours. Split into $n$ parts that save their progress, it takes $n\,\dfrac{e^{\lambda T/n}-1}{\lambda}$.
:::

::: demonstracao
Let $E$ be the average wait. The first failure arrives at instant $X$, with density $\lambda e^{-\lambda x}$. If $X \ge T$, the copy finished at $T$. If $X = x < T$, $x$ hours were lost and everything starts again. So
$$ E = T e^{-\lambda T} + \int_0^T (x + E)\,\lambda e^{-\lambda x}\,dx. $$
The integral of $x\lambda e^{-\lambda x}$ is $\frac{1 - e^{-\lambda T}}{\lambda} - T e^{-\lambda T}$, and the part with $E$ is $E(1 - e^{-\lambda T})$. The two terms with $T e^{-\lambda T}$ cancel out, which leaves $E e^{-\lambda T} = \frac{1 - e^{-\lambda T}}{\lambda}$. Multiplying by $e^{\lambda T}$ gives the result. Each part is a copy of $T/n$ hours, and the averages add up.
:::

A 60-hour copy, with one failure a day on average, would take **268 hours** without saving its progress: eleven days. Split into 60 parts of one hour, it takes 61 hours and 16 minutes. The program Discord wrote recorded, in a local SQLite file, which stretches it had already copied [@ingram2023]. DBLog keeps the last key of each finished batch, so that it can pause and carry on [@andreakis2020, p. 3].

Resuming needs one precaution. The batch in progress at the moment of the failure may have been half written. Write in a way that accepts repetition: "put this value at this key", not "add this row". It is the same rule as for the log, for the same reason.

## One large copy or a million small ones
The table mixes two designs. Notion and Discord treated the database as a single thing. Messenger and Shopify migrated **by unit**: an account, a shop. The second way has an advantage that downtime figures do not show. Each unit has its own mark, its own log and its own proof, and an error reaches one unit.

Messenger describes the mechanism clearly. Each account is in one of three resting states: not migrated, writing to both, done. Between them there is a state of passage. On starting, the program writes down the account's last position in the old system. On finishing the copy, it looks again. If the position has **not moved**, nobody wrote during the copy, and the account goes forward. If it has, the program deletes what it copied and tries another time [@messenger2018].

It is a plainer method than this lesson's, because it does without the log: it trades capture for persistence. It works when most units are quiet for a few seconds. That was the case for 99.9% of them. For the others, which never stop, the team built the full route: a snapshot at a marked instant, a holding area and a queue that kept the messages until the copy was over [@messenger2018].

The design by unit charges for two things. Someone has to know, at every request, **where that account lives**, and that record becomes a critical part. And there has to be an inventory at the end: Messenger ran a process whose only purpose was to confirm that every account in the old database had been migrated. Without it, the forgotten account shows up only when the person comes back from holiday. Which units go first is the subject of [aula:coorte].

## Copying without getting in the way of the people using it
The initial load competes with customers for the same disk. The Messenger team describes the dilemma: reading too fast would bring performance down and cause errors for people [@messenger2018]. Three brakes are common. Copy in **small batches**, in key order, with a pause between them. Read from a **replica**, provided you know which position it is at. And **measure the source**, with a written rule: if the response time goes above a certain value, the copy stops by itself.

Rebecca Taft, in a doctoral thesis at MIT, uses this idea as a definition. The time to move the whole database is, for her, the shortest time in which the move has **no** noticeable effect on queries, not the time the machine could stand [@taft2017, p. 79]. The thesis worked with real data from a Brazilian retailer, B2W, whose load at the peak of the day is about ten times that of the small hours [@taft2017, p. 24]. In a company like that, the same copy can be invisible at three in the morning and disastrous at eight in the evening.

# linhas
## Why the mark comes first: the proof
The walk-through said that line 4 is the most important. Now it can be proved, and the proof also shows what else has to be true.

::: teorema The mark before, the log after
Suppose that:
1. every change committed at the source appears in the log once, with the key and the **final value** (or "deleted"), in the order in which it took effect;
2. the mark $m$ was written down before the copy's first read;
3. the copy read every key that existed at $m$ and still existed, each at some instant between $m$ and the end of the copy, seeing committed data only;
4. after the copy, the target applied, in order, every change from $m$ up to a position $p$, later than the last read.

Then the target holds exactly $S_p$.
:::

::: demonstracao
Take any key $k$. There are two cases.

**Some change to $k$ appears in the log between $m$ and $p$.** Take the last of them. It leaves in the target the final value it carries, or deletes the key, whatever the copy may have written. No later change to $k$ exists up to $p$. So the target has for $k$ the same as $S_p$.

**No change to $k$ appears between $m$ and $p$.** Then $k$ has the same value at every position in that interval, including the instant at which the copy read it. The copy wrote that value, and nothing altered it. If $k$ did not exist, the copy did not see it and the log did not create it.

In both cases, the target and $S_p$ agree on $k$. As $k$ was any key, they agree on everything.
:::

The proof uses each assumption once, and that is why it works as a checklist. Take away the first, with a trigger that does not cover deletions, and the deleted keys fall into the second case without deserving to. Take away the second, and a change made before the mark does not appear in the interval: that is the defect in the first pass. Take away the fourth by stopping early, and the target mixes instants.

That last remark deserves a sentence of its own. **Before reaching $p$, the target may hold a combination that never existed at the source.** Account A as it was at nine, and account B as it was at eleven. Nobody should query the target in that period, or check totals, or switch on a rule that ties two tables together. That is why tools ask you to remove foreign keys first [@ghostferry].

Three consequences come free with the same proof:

- **Repeating does no harm.** Applying again from $m$, or from any earlier position, leads to the same result. The PostgreSQL manual warns that, after a crash, the stream may go back to an earlier position and send changes again [@pglogical]. With final values, that is harmless.
- **Order matters only within each key.** The proof looks at one key at a time. Ten processes can apply the log at once, if each key always belongs to the same process.
- **The copy can be untidy.** Batches out of order, read at different instants, in parallel. Anything goes, as long as none is left unread and the log comes afterwards.

## When the copy and the log move together, a ghost row is born
The theorem requires the log to be applied **after** the copy. In a large database that makes the queue grow for days. The natural solution is to apply the log while copying. And that is where a rare, silent defect appears.

Follow a single account. The copying program reads the balance, 100. At the source the balance changes to 70, and then the account is deleted. The program that follows the log applies both changes to the target: it writes 70 and deletes. Only then does the copying program, which had stopped for an instant, write the 100 it was holding. The deleted account **comes back to life** in the target, and no future change will correct it.

```svg alt="Four timelines: the copy reads 100; the source changes to 70 and deletes; the log repeats both on the target, which becomes empty; last of all the copy writes 100, and the account comes back" legenda="Time runs to the right. The copy read early and wrote late. Between its two points, the log had already done the right work."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="8" y="57" font-size="15" text-anchor="start" fill="#a9b7c6">Source</text><path d="M74 52H392" stroke="#334155" stroke-width="3"/><circle cx="150" cy="52" r="8" fill="#facc15"/><text x="150" y="38" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">70</text><circle cx="224" cy="52" r="8" fill="#fb8b8b"/><text x="224" y="38" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">delete</text><text x="8" y="113" font-size="15" text-anchor="start" fill="#a9b7c6">Copy</text><path d="M74 108H392" stroke="#334155" stroke-width="3"/><circle cx="104" cy="108" r="8" fill="#6aaeff"/><text x="104" y="94" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">read 100</text><circle cx="356" cy="108" r="8" fill="#fb8b8b"/><text x="356" y="94" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">write</text><text x="8" y="169" font-size="15" text-anchor="start" fill="#a9b7c6">Log</text><path d="M74 164H392" stroke="#334155" stroke-width="3"/><circle cx="250" cy="164" r="8" fill="#facc15"/><text x="250" y="150" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">70</text><circle cx="302" cy="164" r="8" fill="#fb8b8b"/><text x="302" y="150" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">delete</text><text x="8" y="225" font-size="15" text-anchor="start" fill="#a9b7c6">Target</text><path d="M74 220H392" stroke="#334155" stroke-width="3"/><circle cx="302" cy="220" r="8" fill="#34d399"/><text x="302" y="206" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">empty</text><circle cx="356" cy="220" r="8" fill="#fb8b8b"/><text x="356" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">100</text><path d="M302 116V206" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4" opacity="0"/><path d="M356 118V182" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="254" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the deleted account came back</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M104 108H356V220"/></circle></svg>
```

The program tests every possible order of these steps. It simulates neither haste nor chance: it enumerates.

```python rodar
from itertools import permutations

STEPS = ["change", "delete", "read", "write", "apply1", "apply2"]
BEFORE = [
    ("change", "delete"),
    ("read", "write"),
    ("change", "apply1"),
    ("delete", "apply2"),
    ("apply1", "apply2"),
]


def possible(order):
    return all(order.index(a) < order.index(b) for a, b in BEFORE)


def locked(order):
    between = order[order.index("read") : order.index("write")]
    return not {"change", "delete"} & set(between)


def run(order):
    source, target, chunk = 100, None, None
    for step in order:
        if step == "change":
            source = 70
        elif step == "delete":
            source = None
        elif step == "read":
            chunk = source
        elif step == "write" and chunk is not None:
            target = chunk
        elif step == "apply1":
            target = 70
        elif step == "apply2":
            target = None
    return target == source


def count(rule):
    orders = [o for o in permutations(STEPS) if possible(o) and rule(o)]
    return len(orders), sum(not run(o) for o in orders)


def with_marks(order):
    source, log, chunk = 100, [], None
    for step in order:
        if step == "read":
            chunk = source
        else:
            source = {"change": 70, "delete": None}.get(step, source)
            log.append(step)
    target, window = None, False
    for step in log:
        if step == "low":
            window = True
        elif step == "high" and chunk is not None:
            target = chunk
        elif step in ("change", "delete"):
            target = 70 if step == "change" else None
            chunk = None if window else chunk
        window = window and step != "high"
    return target == source


def count_marks():
    right_order = [
        ("change", "delete"),
        ("low", "read"),
        ("read", "high"),
    ]
    orders = [
        o
        for o in permutations(["change", "delete", "low", "read", "high"])
        if all(o.index(a) < o.index(b) for a, b in right_order)
    ]
    return len(orders), sum(not with_marks(o) for o in orders)


print("no care: orders and errors", count(lambda o: True))
print("with a lock: orders and errors", count(locked))
print("with marks: orders and errors", count_marks())
```

With no care, 5 of the 30 orders end up wrong. In production they are far rarer, because the pause has to fall on the right piece. With billions of rows, the rare thing happens a few times, and nobody finds out.

The first protection is the **lock**: whoever copies holds the row at the source between reading and writing, and no change gets in between. Ghostferry, Shopify's tool, used to do that. Its authors modelled the algorithm in a specification language before writing the program, and the model found an ordering bug that would corrupt data in rare cases [@wu2018]. They themselves warn that checking a small model does not prove the program is correct [@ghostferry]. The price of the lock is well known: whoever is using the service waits.

The second protection is to compare **versions**. Each row carries a number that only grows, and nobody writes one version over a newer one. Notion did this: the load skipped rows that already had a more recent update, and so the load and the catch-up program could run in any order [@notion2021]. It works, on a condition that is often forgotten. A deleted row has no version, because there is no row. If the target really removes it, the late batch finds an empty space, concludes that there is nothing newer and writes the ghost. You have to keep a **tombstone**: the key, the version of the deletion and the mark that it died. The tombstones stay until the whole load is over.

## The two marks that do without the lock
DBLog, from Netflix, solves it with no lock and no tombstone. For each batch, it writes a special row at the source, the **low mark**. It reads the batch. It writes another, the **high mark**. Both appear in the log, among the ordinary changes. The program reading the log pays attention to the stretch between them, and takes out of the batch every key that changed there. When the high mark goes by, it writes what is left of the batch and carries on [@andreakis2020, p. 3-4].

::: teorema The batch between two marks tramples on nobody
Take a batch read at an instant between the low mark, at position $b$, and the high mark, at position $h$, seeing committed data only. The target applies the log in order. On reaching $h$, it writes the rows of the batch whose keys did **not** change between $b$ and $h$. Then, for each key written, the target holds the value in $S_h$.
:::

::: demonstracao
Let $k$ be a key in the batch that did not change between $b$ and $h$. Its value is the same throughout that stretch. The read fell inside it, so it brought that value, which is the one in $S_h$. The target writes it right after applying everything up to $h$, and before applying anything later. So no newer value is covered over.

The keys taken out of the batch changed between $b$ and $h$. The log has already left in them the value of the last change up to $h$, which is also the one in $S_h$.
:::

The program reading the log does not know at exactly which position the batch was read. The trick is that it does **not need to know**: it needs an interval that certainly contains it. The last row of the program's output checks every order, and none fails. Debezium, which is open source, uses the same idea in incremental loads, in blocks of 1,024 rows by default [@debezium].

The practical advantage is large. The load can stop and carry on the next day. A table can be loaded again on its own if something went wrong. And the log never piles up, which removes the queue of several days.

## When the row changes shape along the way
So far the target received the same row. Hardly any migration is like that: a field is split, a code changes, two records are joined. In which cases does the proof still hold?

Call the conversion $f$. If it looks at **one row at a time** and depends on nothing else, everything carries on. Converting what the copy read and converting each change in the log gives the same as converting the final state, because the proof already treated each key separately. The target ends at $f(S_p)$. That is the case when you change the format of a date or separate out the first name.

If the conversion **joins rows**, the proof breaks. Suppose the old database has two records for the same person, and the new one will have a single one, with the more recent telephone number. The log says: "record 7 was deleted". What does the target do? Deleting the person is wrong, because record 12 still exists. Doing nothing may leave the telephone number from 7, which is no longer valid. The final value of the new row is not in the change. It is in the change **and** in the other record.

::: exemplo Three ways out for conversions that join
**Read again.** On receiving the change, the program fetches from the source every row that makes up that person and rebuilds the whole row. It keeps nothing extra in the target, and is correct if the read is later than the change. It costs one more query at the source per change.

**Carry it raw and convert there.** The target keeps a faithful copy of both rows and builds the third from them. It costs space. It is the one that can best be checked, because there is a point on the way where the two sides are comparable row by row.

**Join them beforehand, at the source.** The duplicate records are sorted out in the old system, with people looking. The copy goes back to being one row for one row.
:::

The third looks like the worst, because it touches a system that is going to die. Stefan Strobl, after ten years of cases, argues the opposite: refusing any change to the legacy system is problematic and even dangerous for the whole effort, and each gap filled in the old system makes the migration simpler and faster [@strobl2019, p. 81-82]. The Pernambuco team reached the same choice by itself. It corrected the data at the source, so as not to fill the conversion programs with exceptions, and wrote 32 programs for that alone [@mendonca2009, p. 106].

If the join loses information, the way back after the cut-over is lost too. The sum of what to keep in order to be able to undo it is in [aula:reversivel].

## Four proofs of equality, and what each one lets through
The copy is ready. What is left is to show that it is right. The program damages a table in four ways and asks who notices.

```python rodar
from hashlib import sha256


def digest(row):
    text = repr(row).encode()
    return int(sha256(text).hexdigest()[:16], 16)


def proofs(table):
    rows = list(table.items())
    return {
        "count": len(rows),
        "sum": sum(balance for _, balance in rows),
        "digest": sum(map(digest, rows)) % 2**64,
    }


def create():
    right = {n: 100 + n for n in range(1, 1001)}
    without_7 = {k: v for k, v in right.items() if k != 7}
    return right, {
        "lost row": without_7,
        "old value": right | {7: 1},
        "errors that cancel out": right | {7: 112, 8: 103},
        "swapped balances": right | {7: 108, 8: 107},
    }


right, damage = create()
base = proofs(right)
for name, table in damage.items():
    got = proofs(table)
    found = [p for p in base if base[p] != got[p]]
    print(f"{name}: noticed by {found}")
```

The count notices one kind of damage in four. The sum notices two. The **digest** notices them all, because it depends on the key and the value of each row. The swap of balances between two accounts is the case that separates the proofs: the count is the same, the sum is the same, the list of balances is the same, and two people are holding each other's money.

The digest can fail by coincidence. If it has 64 bits and behaves like a draw, the chance of a damaged range having the same digest as the right one is $2^{-64}$. Checking 40 thousand ranges a day for 90 days, the chance of any coincidence does not exceed 2 in 10 trillion. Worry about other things. Two of them are likelier: the row written in a different way in each database, such as `10.0` and `10.00`, which reports an error where there is none; and the column that was **left out** of the digest, which hides an error where there is one.

## What "equal" means when the databases are different
Before working out the digest, both sides have to write the row **in the same way**. Call that the common form: a single text for each row, produced by a rule both databases can follow. Without it, the proof reports millions of differences that do not exist, and the team learns to ignore it.

| The data | Looks different and is equal | Looks equal and is different |
|---|---|---|
| Number | `10.0` and `10.00` | A value cut at the third decimal place |
| Text | `Ana` and `Ana ` with a space at the end | An accent replaced by a similar sign |
| Date and time | `09:00-03:00` and `12:00Z` | `09:00` without saying the time zone |
| Empty | Empty text and null, in some databases | "Not given" and "given as zero" |
| Decimal kept as an approximate number | `0.1` and `0.1000000000000000055` | Two values that a future sum will pull apart |

The left-hand column produces false alarms. The right-hand one is worse: it goes through in silence if the common form is too generous. If the rule removes spaces, it hides the record in which the space mattered. If it rounds, it hides the penny.

One discipline solves almost all of it. **Write the common form before seeing the differences**, field by field, with someone who understands the business. When a difference appears and someone proposes loosening the rule, treat it as a change of contract: reason, name and date. It is the same caution [aula:sombra] asks for with the slack of a comparison.

## Finding three rows without reading them all over the network
Bringing 400 million rows from each side to compare them in a third place is expensive. Work out the digest **inside** each database, by range of keys, and bring only the digests. Read row by row only the ranges that disagree. The example runs on DuckDB: two rows with the wrong balance, one missing and one that exists only in the target.

```sql rodar
create table source as
  select range as id, 100 + range % 50 as balance
  from range(1, 100001);
create table target as
  select id,
    case when id in (31007, 31008) then 0 else balance end
      as balance
  from source where id <> 74500;
insert into target values (100500, 20);

with rows as (
  select 's' as side, id, balance as cash from source
  union all
  select 't', id, balance from target
), numbers as (
  select side, id // 1000 as block,
         ('0x' || substr(md5(id || ':' || cash), 1, 12))::bigint
           as number
  from rows
)
select block,
       count(*) filter (where side = 's') as in_source,
       count(*) filter (where side = 't') as in_target
from numbers
group by block
having sum(number) filter (where side = 's')
  is distinct from sum(number) filter (where side = 't')
order by block;
```

Three ranges out of 101. Range 31 has the same number of rows on both sides and wrong balances. Range 74 lost a row. Range 100 has one too many in the target, which a search made only from the source would never find.

At the records company, with ranges of 10 thousand rows, that is 40 thousand digests from each side, which fit in less than a megabyte. If 40 rows are wrong, in the worst case in 40 different ranges, 400 thousand rows are read again, 0.1% of the total. Smaller ranges read less again and bring more digests. Researchers have taken the idea to its limit: David Eppstein and colleagues showed how two machines can discover what differs between two sets by exchanging data in proportion **to the difference**, not to the size of the sets [@eppstein2011]. For a migration, ranges are usually enough, and anyone can explain the result.

```svg alt="Twelve ranges in the source and twelve in the target; three do not match; one of them is opened and shows rows 31007 and 31008 with a zero balance in the target" legenda="The green ranges are not read again. For each red range, the rows on both sides are read. Here the count of the opened range is equal, and two balances are wrong."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">one digest per range</text><text x="8" y="63" font-size="15" text-anchor="start" fill="#a9b7c6">source</text><rect x="70" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="96" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="122" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="148" y="40" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="174" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="200" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="226" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="252" y="40" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="278" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="304" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="330" y="40" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="356" y="40" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="8" y="107" font-size="15" text-anchor="start" fill="#a9b7c6">target</text><rect x="70" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="96" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="122" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="148" y="84" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M153 94l11 12m0 -12l-11 12" stroke="#fb8b8b" stroke-width="2.5"/><rect x="174" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="200" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="226" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="252" y="84" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M257 94l11 12m0 -12l-11 12" stroke="#fb8b8b" stroke-width="2.5"/><rect x="278" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="304" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="330" y="84" width="21" height="32" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="356" y="84" width="21" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><path d="M361 94l11 12m0 -12l-11 12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M158 118V143" stroke="#facc15" stroke-width="2.5"/><path d="M158 152l-6 -9h12z" fill="#facc15"/><rect x="70" y="154" width="250" height="96" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="86" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">31006</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#34d399">106</text><text x="280" y="180" font-size="15" text-anchor="middle" fill="#34d399">106</text><text x="86" y="207" font-size="15" text-anchor="start" fill="#a9b7c6">31007</text><text x="200" y="207" font-size="15" text-anchor="middle" fill="#fb8b8b">107</text><text x="280" y="207" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0</text><text x="86" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">31008</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b">108</text><text x="280" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0</text><text x="195" y="276" font-size="15" text-anchor="middle" fill="#facc15">only this range is read row by row</text></svg>
```

## Comparing while everything is moving
The most delicate part is left. Both databases go on changing during the check, and the target is always a little behind. A naive comparison finds differences that are not errors.

Facebook used the cleanest way out, because both sides understood the same position: it opened a frozen read on each, at the same point in the log, and compared count and digest [@matsunobu2020, p. 3225]. Between different products that rarely exists. But the two marks are useful once more, and the consequence is this lesson's. Read the range at the source between two marks. When the target has finished applying the high mark, read the same range there. By the theorem, every key that did **not** change between the marks has to be equal. If it is not, it is a real error, not a lag. The ones that changed are left for the next round.

One discomfort remains. A row that changes all the time always falls between the marks and is never judged. The AWS service documents exactly that: rows that are modified continuously stay **suspended**, without validation [@awsdmsval]. They are the busiest accounts, the ones that matter most. For them, the only way is to stop writes for an instant, and the cut-over is a good occasion.

## A sample finds the common error and misses the rare one
When reading everything is too expensive, teams draw samples. Notion drew points in the space of keys and compared contiguous stretches from them, because a complete read would be prohibitive [@notion2021]. Discord compared a small share of the reads [@ingram2023].

Do the sum before accepting that. With 40 wrong rows in 400 million, a sample of one million rows has a 90% chance of finding **none** of them. To have a 95% chance of finding at least one takes 30 million. It is the rule of three, demonstrated in [aula:sombra], seen from the other side.

A sample is useful for discovering a **systematic** error, such as a conversion that spoils one date in every twenty. It is no use for stating that no row was lost. If your report needs that sentence, read everything, once, by ranges.

# quebre
## The safety tool that brings the source down
The mark in the wrong place damages the target, which nobody uses yet. The next defect damages the **source**, which everybody uses.

So that the log does not vanish before it is read, PostgreSQL lets you reserve a position, called a *slot*. While it exists, the database keeps everything that came after it. The manual warns that the reservation does not know whether anyone is reading: it holds the log even with no connection, and in extreme cases that can lead the database to shut itself down [@pglogical]. By default there is no limit to how much log it retains [@pgwal].

Imagine Friday. The migration program crashes at six in the evening. The service carries on, healthy, writing. The log grows all weekend. On Sunday night the **production** disk fills up. The migration, which was not yet of use to anyone, has stopped the company.

Three protections, and all three are configuration. A limit for the retained log, knowing that exceeding it invalidates the copy and forces a restart: that is the right trade, because starting again is cheap and stopping the source is not. An alarm on the **retained size**, in the hands of whoever looks after production, not of the migration team alone. And the removal of the reservation on the day the project ends or is cancelled.

## What does not travel in the log
A logical replica delivers rows. A database has more than rows, and the list of what stays behind is in the manuals, in sections few people read.

| What stays behind | What happens after the cut-over | What to do |
|---|---|---|
| A change of structure | Replication stops with an error, or the new column does not arrive | Freeze the structure, or change the target first |
| The counter that generates numbers | The first new account asks for a number already used | Move the counter forward in the target, with room to spare |
| Large objects, in some databases | The document does not open | Copy them separately, with their own check |
| The target's triggers | They do not fire on the copy, or fire twice | Decide one by one and write the decision down |
| A table with no key | Validation does not examine it | Create a key beforehand |
| A different alphabetical order | Text ranges do not line up, and validation fails | Compare using a fixed order |
| Masked columns | Validation ignores them | Check the masking rule separately |

The first three rows are in the restrictions of PostgreSQL replication [@pgrestr]. The last three are in the limitations of the AWS service's validation, which also stops validating when it goes past 10 thousand failures [@awsdmsval]. Make your list from the manual of **your own** two databases, in the version you use. The lists change: version 19 of PostgreSQL brought a command for putting the counters right that earlier ones did not have [@pgrestr].

The counter is the cruellest. Everything checks out the day before, because the counter is not a row. The cut-over works. The first person to open an account gets an error, and the team looks in the wrong place for an hour.

## The reason for deleting does not travel either
At Cartório Digital, a record leaves the active database for one of two reasons. Either it was **closed**, and a routine copied it to the archive database first. Or it was **erased**, because the person asked and the law said the request had to be met. In the active database's log, the two exits look the same: such-and-such a key was deleted.

The target has to tell them apart. If it treats everything as erasure, it wipes out the registry's history. If it treats everything as archiving, it keeps the data of someone who asked to leave.

| Path | What it solves | What it lets through |
|---|---|---|
| Copy the archive once, at the start | History up to today | Everything closed after the copy |
| Ignore deletions from the active database | Nobody vanishes by mistake | A requested erasure never reaches the target |
| Copy the archive again by hand, every month | Almost everything | Up to a month of error, and the week somebody forgets |
| Capture changes in both databases | Both reasons, by deduction | One more capture to watch |

The fourth allows a short rule: **in the archive, it was closed; in neither, it was erased.** Time needs some care. The two captures move at different speeds, and the deletion may arrive before the copy that preceded it. Decide only once the archive capture has gone past the instant at which the record left the active database. Until then, the target marks "left, reason pending".

And the rule **deduces**; it does not prove. A routine that deleted without copying gives the same signal as an erasure. That is why Cartório Digital compares with the book of requests. In one invented month there were 4,100 exits: 4,076 were in the archive and 24 were not. The book had 22 requests. The two left over were a failure of the routine, and nobody would have seen them. A confirmed erasure must also reach the target and the copies, with the exceptions the law lists [@lgpd, art. 15 and 16].

On paper, it was settled. The archive database, however, has an owner. Rute has looked after it for eleven years, and she answered the request in one line: "No capture on my database. The log will grow and fill the disk".

Caio, who recommends the solution and manages nobody there, heard the sentence in two ways. The first is technical, and **she is right**: a stalled capture holds the log and can bring down the source, as this part of the lesson has already shown. The second is a hypothesis. Until yesterday nobody touched that database without talking to her, and another team's program reading the log changes that. A hypothesis is something you ask about, not something you announce. He asked: "Apart from the disk, what else worries you?". Rute answered: "That a month from now the alarm goes off at three in the morning, and the phone is mine".

There were two reasonable answers. Take the matter up to the directors, who would order the capture to be switched on, saving the date and leaving an unhappy person at the end that matters most. Or accept her conditions and lose two weeks. Caio accepted, and the agreement fitted into three lines:

- the retained log has a ceiling, and on reaching it the capture drops by itself, without taking the database with it;
- Rute may switch the capture off without asking, and tells the team afterwards;
- the alarm rings on the migration team's side.

The price was in the second line. If she switches it off, the archive has to be copied again from the start. The project accepted that risk in writing.

Jeffrey Ford, Laurie Ford and Angelo D'Amelio criticise the view in which resistance lives only in those who receive the change. For them, whoever proposes it also produces it, by what they do and by what they leave undone, and it can be a resource [@ford2008]. It is a theoretical article, of which we read the abstract, and not proof that every objection improves a project. Some only cause delay. The practical test is to ask which condition would make the person say yes. Someone with a technical objection usually answers with a number or a limit.

::: exercicio Answer Rute
She wrote: "No capture on my database. The log will grow and fill the disk". Write the reply in up to six lines, before any meeting.
:::

::: solucao
"Rute, you are right about the log: a stalled capture holds it. I need to know which records were closed and which were erased, and today only your database can say. May I propose a ceiling for the log, with the capture dropping before the disk suffers? What limit would you set? And who should be called if something stops? If no limit works, tell me, and I will present the plan with the monthly copy and the error it brings."

**Criteria.** Does it acknowledge the part that is right with the reason, and not with a compliment? Does it say what the data is for? Does it ask her for a number, and not for a general permission? Does it show the plan if the answer is still no? Does it avoid telling her she is afraid of losing control? Anyone who copied in the directors on the first reply misses the main point.
:::

A principal would ask a different question: why does the source system not record the reason? A "left because" column would cost little in the next system and would spare the deduction. A director would see Rute as the only person who knows that database, and would deal with that before the cutover.

## Ninety-nine point nine seven per cent
The Pernambuco case deserves to come back, because it was told from the inside, defects included. The migration moved 99.97% of the data. The 0.03% that was missing came to almost 40 thousand rows, and the cause was found: failures in the **synchronisation of insertions and deletions**, the program that carried the changes made during the copy. The managers decided to accept it and solve it after going live [@mendonca2009, p. 112].

The author has a good argument in favour of the result. In earlier projects at the same organisation, 3.7% of the data was rejected on average [@mendonca2009, p. 115]. Compared with that history, it was a leap. The same text records the lesson about what nearly went wrong: synchronisation had been underestimated in the planning, needed 108 programs and could not be tested well, because the test environment held little data [@mendonca2009, p. 108-109].

The phrase "99.97%" calls for three questions before the applause. **Which** rows were missing: scattered, or all from one month, one taxpayer, one kind? **Who** is affected, and will they know? And what is written about the **date** of the repair, with an owner? Accepting a known difference can be the right decision. Accepting it without a list of rows is something else.

## The perfect copy and the bank at a standstill
In April 2018 the British bank TSB took about 5.2 million customers to a new platform, almost all of it in one weekend. The regulator records that the migration **of the data** was successful. And it records, in the same sentence, that customers were left without access to the bank on the internet, on their mobiles, by telephone and in branches, with some problems that lasted for months [@pra2022, p. 9 and 17].

TSB went wrong on many fronts, and they belong to [aula:bigbang]. Only one matters here: "the data is right" and "the service works" are independent statements. This lesson's verification proves the first. The new database still has to answer the real queries, at the real volume, with the indexes it has. That is tested with real reads repeated on the target, which is the technique in [aula:sombra], **before** the cut-over.

The Facebook paper shows the difference in practice. With the data checked, repeating real queries still found searches that returned **fewer rows** than they should, because of a defect in a filter in the new engine [@matsunobu2020, p. 3225]. The rows were there. The question did not find them.

## Whoever copies should not be whoever checks
Suppose the person who wrote the conversion misunderstood a date: they thought it was in Brasília time, and it was in universal time. They also write the checking program, with the same idea in mind. Both are three hours out in the same direction, and the check approves.

Notion noticed this and separated the roles: the migration logic and the verification logic were written by different people, because the same person would tend to repeat the same mistake at both stages [@notion2021]. It is a measure that costs almost nothing, and the only one in this lesson that appears in no tool.

The separation helps and does not guarantee. People who read the same wrong specification go wrong together, and the evidence is in [aula:sombra]. The complement is to check against something from **outside**: the total the accounts department closed for the month, the statement the customer has at home, the report already delivered to the authority. In Pernambuco, acceptance required the taxpayers' statements to come out equal in both systems for at least 24 closed months [@mendonca2009, p. 83]. That number did not come from the copying program.

## One thousand three hundred and twelve differences, and Bento read his own name
At 8.02 on a Thursday, fourteen people at Cartório Digital receive the same message: "Overnight check: 1,312 ranges with differences". It was sent by Luísa, who writes the proof. At 8.05 Heloísa, the director, replies to everyone: "Bento, what happened?".

Bento wrote the copy. He learnt of the problem together with the director, with the question already asked.

By 9.30 the two of them know what happened. Of the 1,312 ranges, 1,290 have a space at the end of the document type. The agreed rule said to ignore it, and Luísa's proof missed one column. The other 22 are Bento's mistake: a value cut at the third decimal place. **Both went wrong**, and for an hour and a half only one of them had his name in the conversation.

### Why she did not warn him first
Bento asks this in the corridor, in the low voice of someone who is angry. Luísa's answer is a good one. The lesson has only now said that whoever copies should not be the one who checks. If she shows Bento the list first, and the difference vanishes before anyone sees it, who will believe next month's zero? It has happened to her, on another project: she gave a kind warning, and the report came out clean.

Bento is right as well. He would have recognised the space in ten minutes. He has been working nights for three weeks and can bear to hear that he was wrong. What hurts is finding out in front of his boss, with no time to look.

The quarrel comes from the design. The separation of roles said **who writes** the proof. It forgot to say who receives the result, at what time and in what words.

Xihui Zhang and colleagues call testing inherently adversarial work, because someone judges what another person has made. In the model they tested, the judgements born of conflict, about the task **and about the people**, weigh against how the quality of the program is seen and against satisfaction with the job [@zhang2013]. We read only the abstract, and the study is about developers and testers, and not about database migration. It helps to choose what to change: the form of the notice, since judging is part of the service.

### Friday's agreement
They turn down two paths. Carrying on as before protects the proof and teaches Bento to dread eight o'clock. Showing it to him first, in secret, protects Bento and takes away the value of the proof.

A third is left. The result is **recorded at 6 a.m.**, with the time, in a place neither of them can alter. Both receive it in the same minute. At 10 the message goes to everyone, with the overnight number untouched and a new column:

| Where it came from | Ranges | What will be done |
|---|---|---|
| The proof | 1,290 | Luísa adds the missing column to the common form |
| The copy | 22 | Bento corrects the cut and copies the 22 again |
| The source | 0 | |
| We do not know yet | 0 | |

Bento may explain a row, and may not delete it. If the two disagree on where a difference belongs, it stays under "we do not know yet". And there is an exception, so that nothing serious is hidden: a difference in a balance or in a holder's name goes to everyone at 6, with or without an explanation.

**The price.** Management now hears four hours after the result, and two later than before. One of those mornings will cost dearly one day. And Luísa had to sign for 1,290 rows in which the mistake was hers, in front of the same fourteen people.

::: exercicio The eight o'clock notice
You check a colleague's work and have found 40 differences. You do not yet know the cause of any. Write the message to the group, in up to four sentences, and what you agree with the colleague before sending it.
:::
::: solucao
To the colleague: "The result came out at 6 and is recorded: 40 differences. I am sending it to the group at 10, with whatever we have found by then. The number does not change". To the group: "The 6 a.m. check found 40 ranges with differences. We do not yet know whether the cause is in the copy, the proof or the source. None involves a balance. We will be back at 4 p.m. with the cause of each one, or with a list of what is still to be understood".

**Marking, from 0 to 5.** The number goes out whole (1). The cause appears as unknown, with no person's name (1). The proof is on the list of suspects (1). The colleague knows beforehand, and gains no power to alter it (1). There is a time to report back and a limit for what cannot wait (1).
:::

**One step up.** A principal designs the path of the result together with the separation of roles: authorship, time, recipients and exception. A director looks at her own four words. Heloísa asked "Bento, what happened?" out of habit, naming the first person who came to mind. And she had written "zero differences" as the project's target, which turns each of Luísa's findings into bad news. She swaps that target for another: every difference explained within two days.

## Bring the migration down on purpose
The theorem speaks of a run with no accidents. Yours will have accidents, and the time to meet them is beforehand. The Facebook team included in its list of tests crashing replicas and primary servers with the new engine on purpose, to check that they recovered [@matsunobu2017]. GitHub's reports that only after preparing and exercising the script did it discover that it fitted into tens of milliseconds [@maurer2021].

A rehearsal worth having includes four failures, one at a time: the copying program in the middle of a batch, the program that follows the log, the network between the two sides and the target database. After each one, resume and run the full check. If the digest by range comes out right after all four, resuming works. If only the happy path was tested, what you know is that the happy path exists.

The rehearsal also measures. Write down the speed of the copy, the speed of applying and the size of the queue, and replace the numbers in the plan, which were guesses, with the measured ones. And keep a little humility. After years of preparation, the authors of the Facebook paper wrote that promoting the new engine to primary still required a leap of faith that every problem had been found [@matsunobu2020, p. 3226]. They kept replicas on the old engine for months.

## A visitor in the target
The demonstration assumes that only the copy writes to the target. In real projects someone "makes use" of the new database: a report that writes an auxiliary table, a test that left data behind, a service configured too early.

A digest checked yesterday does not protect against today's write. Ghostferry treats this as a separate problem and has a part dedicated to it: it follows the log **of the target** and stops everything if a write appears that does not carry the tool's signature [@ghostferry]. With no tool, the plain version is good: until the cut-over, a single credential has permission to write to the target.

## The overnight window has people in it
The source is free at night, so the copy runs at night. In Pernambuco the extraction programs started at 5 pm and were interrupted at 7 am, every day, and the team adapted its own hours to that. The project went from eight to eighteen months, with people divided between the migration and their usual work, which the author names as one of the causes of the delay [@mendonca2009, p. 101 and 110].

The cost shows in the quality as well. The most delicate decision in the project, whether to accept a difference, tends to fall at the end of a night, with few people and a strong wish to finish. Three measures help. Make the copy **stop and resume by itself**, so that nobody has to watch it. Move the decision about differences to business hours, by written rule. And count the night hours in the cost of the project, because they are work, not devotion.

## Two copies of the people
During the migration, each customer's data lives in two places, and sometimes in a third, the queue. That brings obligations that tend to surface late. If someone asks for their own data to be deleted, the deletion has to reach all three copies, and the queue keeps the old value until it is cleared. If the new database is in another country, there are rules for international transfer. And the **old** database, after the cut-over, needs a date on which it stops existing: Brazilian law orders data to be deleted when its purpose ends, apart from the exceptions it lists [@lgpd, art. 15, 16 and 33].

The conversation about the copy, the retention period and the record is in [aula:sombra] and holds in full here. The difference is one of scale: in a shadow you copy a request, and in a migration you copy everybody.

## When the data is a public register
The records company in the first pass has a problem that a shop does not. The registration of a property is not only its current state. The history of how it got there is worth as much as today's value, and is sometimes the only proof a family has.

The Brazilian rule for notary and registry offices changed in 2026 and deals with this. Provimento 213 of the National Council of Justice requires electronic acts and books to keep a verifiable history of versions, a provable record of integrity and a trail that cannot be altered without leaving a mark. It also requires audit trails with the person, the date and the time down to the second [@cnj213, art. 10 and 12].

Compare that with this lesson's method. The log carries **final values**. If a row changed nine times during the load and the program writes only the last one, the target has the right value and has lost eight versions. The old system's audit tables are not "old data nobody uses": they are part of the collection. And the time recorded in the target has to be that of the event, not that of the copy.

The same rule brings an idea that is useful to any company. It defines portability and reversibility, orders the contract with the supplier to guarantee both and asks for **evidence of a test extracting the whole collection**, without depending on the supplier's goodwill [@cnj213, art. 2º, 13 and 15]. In other words: prove that you can leave, before you need to. A migration that starts with that test done saves the month in which one discovers that the database log is "a separate service". The text cited is the one compiled with the July 2026 changes; check the current version with whoever answers for legal matters.

## When not to do it this way
This lesson's method is expensive. Do without it when one of these is true:

- **The service can stop for long enough.** If the copy takes two hours and there is a window of six, stop, copy, check, switch back on. Fewer parts, fewer defects, and the comparison is between two quiet databases.
- **The target database is the same product.** The native replica already takes care of load, capture and position. That is what GitHub used to move 130 tables [@maurer2021].
- **The data can be rebuilt.** A search index, a dashboard, a cache. Rebuilding from the source is safer than migrating.
- **Only the recent part matters.** If nobody looks at anything more than five years old, move the recent part and archive the rest. Discord considered that split and dropped it when it managed to copy everything quickly [@ingram2023].

::: limite What this lesson's evidence does not reach
The seven cases in the table were published by the teams themselves, after success, and the Pernambuco one was written by the person who proposed the method. The regulator's report on TSB is independent and deals with a failure. In this search we did not find a survey that says what fraction of migrations lose rows without noticing. By definition, whoever did not notice did not publish.
:::

# agora
## The copy plan, on one page
This is Cartório Digital's plan, filled in. Everything is invented. The right-hand column is the one that changes from project to project.

| Field | Entry |
|---|---|
| What moves | 38 tables, 400 million rows. Left out: the search index, which will be rebuilt |
| "Equal" means | Same keys; texts with no space at the end; dates in universal time; amounts with two decimal places |
| Where changes come from | The database log, final value per row |
| What the log does not carry | Counters, 2 tables with no key, images of documents. An owner for each |
| Measured speeds | Copies 20 thousand/s at night; source writes 1,375/s on average and 3,000/s at the peak; target applies 4,000/s |
| Time to catch up | About 9 hours, with the load at night. Log kept for 72 hours |
| Brake | The copy stops if the source's response goes above 80 ms for 5 minutes |
| Limit for the retained log | 200 GB. Beyond that, the copy is lost and starts again. Alarm at 100 GB, for the production on-call |
| Proofs | Count and digest per range of 10 thousand, every day, between two marks; sum per closed month against the accounts |
| Who writes the copy | Bento |
| Who writes the proof | Luísa, from the specification, without reading Bento's program |
| Who writes to the target | A single credential, until the cut-over |
| Ready means | 7 days in a row with no difference between the marks, one month-end close included, real queries repeated on the target |
| If it goes wrong before the cut-over | Delete the target and start again from a new mark. Nobody is affected |
| Old database | Read-only for 90 days; deleted on a set date, with a record |

The most useful row for whoever approves the budget is "ready means". Without it, the migration ends when someone gets tired.

## Six questions for Monday
1. Where is it written down at which instant, or position, the copy began?
2. Does the target apply changes faster than the source produces them, **over the whole day**? Show the chart of the queue.
3. If the migration program dies on Friday night, what fills up first, and who is told?
4. Does a row deleted at the source disappear from the target? Show one.
5. Who wrote the check, and what does it **not** check?
6. What happens to the first new record after the switch? Has anyone tested it?

The fourth question takes five minutes and fails more projects than the other five.

## Exercises
::: exercicio 1. The health centre's queue
An appointments system has 60 million rows. The copy reads 5 thousand a second. The source writes 300 a second and the target applies 500. How long from the mark until it catches up? How long must the log be kept?
:::

::: solucao
The load takes $60{,}000{,}000/5{,}000 = 12{,}000$ seconds, 3 h 20 min. The total is $aT/(a-w) = 500 \cdot 12{,}000/200 = 30{,}000$ seconds, 8 h 20 min. The log has to last at least that long, and double is prudent. Raising the speed of applying to 900 brings the total down to 5 hours. Doubling the speed of the copy brings it down to 4 h 10 min. Both move the result; the first also helps afterwards, the second does not.
:::

::: exercicio 2. The trigger that was missing
The team uses the "changed at" column to find what changed. Each night it copies the rows with a date later than that of the last round. Name two kinds of difference that this routine never corrects, and a proof that finds them.
:::

::: solucao
Rows **deleted** at the source stay in the target, because there is no date to read. Rows changed by a program that does not update the column get through too. There is a third, rarer kind: a slow write that receives its date at the start and is committed only after the routine has gone by. The digest by range, in both directions, finds all three. The count finds part of the first and nothing of the others.
:::

::: exercicio 3. Seven days suspended
The check between marks shows 0 differences and 212 rows always "changing", never judged, for seven days. What are they, and what do you do?
:::

::: solucao
They are rows so busy that every read lands on top of a change: high-traffic accounts, counters, rows used as a queue. They prove neither error nor correctness. Reduce the range and the distance between the marks, so that the interval lasts thousandths of a second. The ones left over, check one by one at the cut-over, with writes stopped, because 212 rows can be compared in a second. And find out why they change so much: sometimes one of them is an old defect in the application.
:::

::: exercicio 4. Prove that the order between keys does not matter
Two processes apply the log. One looks after the even keys, the other the odd ones, each in log order. Show that, when both finish at $p$, the result is the same as that of a single process. Then say what is lost along the way.
:::

::: solucao
Each change touches one key only and writes a final value. The value of a key at the end is that of the last change **to that key** applied. Each process applies the changes to its keys in log order, so the last one applied to each key is the last one in the log. The other process does not touch it. So all the keys end with the value in $S_p$.

Along the way, consistency between keys is lost. A transfer that takes from account 2 and puts into account 3 may appear by halves in the target for a few seconds. Whoever reads the target before the end needs to know that. Database rules that tie the two rows together may refuse the write, and that is why they are usually off until the copy catches up.
:::

::: exercicio 5. The sum that deceives twice
Show that equal count and sum, range by range, still allow an error, however small the range, as long as it has two rows. In which case is the sum enough?
:::

::: solucao
In a range with keys 1 and 2 and different values $x$ and $y$, swap the two. The count is 2 and the sum is $x + y$ on both sides. The error exists and the proofs do not see it. The argument works for any range with two rows of different values.

With ranges of **one** row, equal count and sum mean that the key exists and that the value is the same: the sum is the value itself. That is the row-by-row comparison. The digest exists to give a large range almost the same power.
:::

::: exercicio 6. How many pieces?
A 20-hour copy suffers, on average, one failure every 10 hours. Compare starting from zero with splitting it into 40 parts. If saving progress costs 30 seconds per part, are 400 parts better than 40?
:::

::: solucao
From zero, the average is $(e^{2} - 1)/0.1 = 63.9$ hours. With 40 parts of half an hour, $40\,(e^{0.05}-1)/0.1 = 20.5$ hours, plus 20 minutes for saving progress: 20.8 hours. With 400 parts, the loss per failure almost disappears, 20.05 hours, and saving costs 3 h 20 min: 23.4 hours. Worse.

There is a good size in the middle, and it depends on both measurements. The practical lesson is that going from one part to a few dozen gains almost everything, and that refining beyond that pays off only if saving progress is very cheap.
:::

## A case with more than one defensible answer
::: exercicio 7. Qualifying question: the Vila Nova health records
The Vila Nova health network, which is fictional, has 22 units and a records database of 180 million rows. The current supplier ends support in 75 days. You decide the plan.

**The facts.** The test copy takes 9 hours. The old database's log lasts 12 hours, and only the supplier can change that, in 30 days. The source writes little at night and a great deal from 7 am to 7 pm; averaged over the day, the target applies 20% more than the source writes. The service can stop on Sunday, from midnight to 5 am; emergencies use paper during that time. In the rehearsal, count and sum matched. The digest showed a difference in 0.2% of the ranges, all with records from before 2011. The person who can read those records is a retired nurse, willing to help for two weeks. The allergies table has no key.

Decide the route, the order of the next ten days and what would make you stop.
:::

::: solucao
**What the numbers forbid.** Copying everything with today's log: from the mark until it catches up, with a 20% margin, takes $1.2/0.2 = 6$ times the load, 54 hours, if the average holds. The log lasts 12. Stopping everything on Sunday does not fit either: 9 hours do not go into 5.

**What does not wait.** The **allergies** table. It has no key, so no automatic validation examines it, and it is the one that can kill someone. Give it a key, copy it separately and check it in full, with nursing staff. The records from before 2011: the digest is saying that the conversion reads them in another way. Count and sum did not see it. The nurse's two weeks begin tomorrow, not after the plan.

**Defensible routes.**

*Split by age.* Copy beforehand, calmly, everything that no longer changes, such as episodes closed more than two years ago, checking with the digest. What is left is a smaller, living part, which may fit into Sunday's 5 hours. It is the route that depends least on the supplier. It requires a reliable rule for "no longer changes", and a reopened record breaks it.

*Ask for a 72-hour log* today and run the continuous copy from day 30. That leaves 45 days, with two month-end closes. It depends on a supplier who is on the way out.

*Capture with your own audit*, with triggers on the old database, waiting for nobody. It adds work to every write in a health system at peak hours, and needs a load rehearsal first.

**What would make me stop.** An unexplained difference in allergy, medication or patient identification. A queue that does not reach zero for three nights. The conversion of the old records with nobody to confirm it.

**Marking criteria.** Did you work out the time to catch up and see that the log does not cover it? Did you give priority to the table with no key because of the harm, not the size? Did you read the 0.2% as a problem of meaning, not of copying? Did you use the person with the knowledge while she is available? Did you leave a plan for emergencies during the downtime? Did you say what would change your mind? A plan that migrates everything and leaves allergies "to be validated later" does not pass.
:::

## A research project that fits in one semester
**Question.** What fraction of migration defects does each type of proof find?

**Material.** Three open datasets with more than a million rows and two free databases from different products. A catalogue of twenty defects, taken from public accounts and from the limitations in the manuals: a lost deletion, a swapped time zone, a space at the end of a text, a truncated decimal place, a ghost row, a range skipped on resuming.

**Method.** Inject one defect at a time, in proportions of one row in a thousand, in a hundred thousand and in a million. Apply count, sum, sample, digest by range and repeated queries. Record who noticed, how long it took and how much was read. Someone else chooses the defects without telling whoever writes the proofs.

**What to publish.** The table of defect by proof, the programs and the cases in which a proof reported an error where there was none.

**Threats.** The catalogue comes from what someone noticed. Defects never noticed are not in it. Three datasets do not represent thirty-year-old systems, and false alarms depend heavily on the pair of products.

# lembrar
## What is firm and what is a bet
**It is firm**, because it was demonstrated: with the mark first, final values and the log applied in order until after the last read, the target is exactly the source at a position. The copy catches up only if the target applies more than the source writes, and the time depends on the **difference** between the two. Two marks around each batch avoid the ghost row without a lock. Each demonstration holds for the model as written, and a program can disobey the model.

**It is well documented**: downtime can stay within seconds even with enormous volumes, the end of the copy gathers the difficult cases, and the manuals list what the tools neither carry nor check.

**It is a bet**: the date. The public accounts speak of weeks and of years, and the difference was hardly ever the volume.

## What is still debated
::: debate Is zero downtime worth what it costs?
**In favour.** A messaging service, a shop or a hospital has no hour when nobody is using it. Stopping moves the cost of the project on to whoever is on the other side.

**Against.** Each part that avoids downtime can fail in silence, and announced downtime fails in full view. Notion accepted a few minutes. GitHub's team accepted that some requests would fail for tens of milliseconds, at the calmest time of day [@maurer2021]. Academic research treats unavailability as **one** cost among four, along with failed requests, slowness and extra data transferred [@das2011, p. 498].

**Where each side is right**, in this lesson's reading: the question is what one minute of **announced** downtime costs, compared with the risk of an unnoticed difference. For a records office that closes at night, ten announced minutes buy a complete comparison with everything quiet. For a medical emergency, no.
:::

## Open problems
::: aberto Proving the program, not the model
**Question.** How can one be sure that the tool obeys the algorithm that was demonstrated? Shopify modelled the algorithm and says clearly that this does not prove the program [@ghostferry]. **Method.** Generate real runs with forced crashes and pauses, record each step and check it against the model, automatically. **Threat.** Recording the steps may hide the race one is looking for.
:::

::: aberto Capturing changes where there is no single order
**Question.** The proofs in this lesson assume one log, in order. Databases in which several servers accept writes at the same time do not have that, and the authors of DBLog leave those cases as a next step [@andreakis2020, p. 6]. **Method.** Define what "catching up" means without a total order and test it with an open database of that kind. **What would change the conclusion:** a definition weak enough to be possible and strong enough to be good for a bank statement.
:::

::: aberto Knowing how many migrations lose data
**Question.** How often does a difference show up only months after the cut-over? **Method.** Audits of migrated public systems, comparing preserved old files with the current database, by sample and by range. **Data.** Bodies that keep the files by legal obligation. **Threat.** Only those who trust their own result take part.
:::

## What would make this lesson change its advice
If databases began to offer, between different products, a frozen read at the same position, half of the "Line by line" section would become history. And if an independent survey showed that short, announced downtime does less harm than continuous copies, measured on both sides, the first option for medium-sized systems would become stopping.

## If you keep four sentences
1. Write down the position **first**. Between repeating and losing, choose repeating.
2. The copy catches up through the difference between what the target applies and what the source writes, over the whole day. Draw the queue by hour.
3. Count and sum find what vanished. Only the digest by key finds what swapped places.
4. While the source is in charge, being wrong is cheap: delete and start again. Spend the proof **before** the cut-over, written by someone else.
