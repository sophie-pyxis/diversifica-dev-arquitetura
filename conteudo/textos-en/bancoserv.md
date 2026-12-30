# ideia
## The owner is whoever can change the data, its format and its end
The first pass said that each service is the only one that reads and writes its own tables. The word **owner** carries more than it seems. It is worth separating the three rights it brings together.

::: definicao Owner of a piece of data
The service that decides, alone: (1) which values the data may have and when it changes; (2) how it is kept, with what names and types; (3) when it ceases to exist. The others know the data only through what the owner tells them.
:::

The definition is the lesson's. The pattern it describes was written by Chris Richardson: a service's data is private, reachable only through its interface, and the service's transactions involve only its own database. The database becomes part of the **implementation**, like a variable that nobody outside can see [@richardson].

The three rights fail separately. The customers team at Pedal Livre lost the second when trips read its table: it could no longer rename a column. If trips also wrote there, the first would go. And the third disappears in silence when another service keeps the code of a person who has been deleted. That last one is the least remembered, and "Line by line" deals with it.

## Three people who look like owners and are not
In the meeting where somebody asks "whose table is this?", three answers come first. All of them confuse the owner with a neighbour of the data.

**Whoever types it.** The attendant registers the plan at the counter, and the counter screen belongs to another team. The person typing supplies the value. The owner is whoever says whether "yearly" is still a valid plan.

**Whoever looks after the machine.** The database team makes backups, tunes indexes and answers at dawn. It keeps the data and does not know whether a customer may have two plans.

**Whoever uses it most.** Trips reads the plan 100 thousand times a month, and customers changes it 7 thousand. Use creates an interest, and an interest deserves a hearing. But if the owner were whoever reads most, ownership would change hands every time a bigger reader was born.

A quick test: imagine that the value is wrong and a person has been harmed. Who has the power and the duty to say which value is right? If the answer is "it depends on the field", the table probably holds two subjects. The conversation about ownership is usually where this appears, and [aula:donos] covers the subject outside code.

## The pattern joins two decentralisations
James Lewis and Martin Fowler, in the 2014 text that made microservices popular, speak of decentralising data in two senses. The first is the **model**: sales and support see different customers, and each may have its own. The second is the **storage**: each service looks after its own database. They note that many companies prefer a single database for several applications, and that much of this preference comes from the way suppliers charge for licences [@lewis2014].

The two usually go together and are not the same thing. You can separate the databases and carry on with a single model, copied in ten places. It is the worst of both worlds: the cost of distance and the coupling of meaning. And you can have well-separated models inside a single database, with one schema for each. If you have to choose where to begin, begin with the model. When it is separated, the database separates with far less pain.

## Inside is now, outside is the past
Pat Helland, then at Microsoft, wrote in 2005 the text that best explains why the border changes the nature of data. Inside a service, a transaction sees a well-defined present: everything that finished before it, and nothing that is half done. When data leaves in a message, the lock has already been released. Whoever receives it is looking at the **past** [@helland2005, p. 3].

He compares it with the light of a distant object. By the time you see it, it may have changed. There is no "at the same time" between two services [@helland2005, p. 3].

Read the lesson's screen again through this lens. "Customers says yearly, trips says single" is not a defect to fix. It is the distance between two services, made visible. The design does not remove that distance. It decides how much of it each decision can bear.

Helland also describes the solution that Pedal Livre uses, and calls it a shared collection. Many systems want to see and change the customer register. One special service keeps the version that counts, publishes versions from time to time and receives **requests** for change from the others. It decides whether the request is accepted [@helland2005, p. 6].

## Three fences, from the cheapest to the dearest
Separating databases does not mean buying servers. Richardson lists three forms, and the choice between them is often skipped [@richardson].

| Fence | What it separates | What stays together | When it starts to hurt |
|---|---|---|---|
| Tables for each one, in the same schema | What was agreed | Everything else | At the first shortcut |
| One schema and one credential per service | Who may read and write | Machine, memory, backup, maintenance | When one neighbour weighs on the other |
| One server per service | The machine and the failure too | The network and the people | In the bill and on call |

The second fence is the one chosen in the lesson. In PostgreSQL it is almost the factory setting: whoever does not own a schema reaches nothing inside it until the owner grants use [@pgschemas]. Richardson warns that without a barrier of this kind the temptation to skip the interface always wins [@richardson]. How to measure who has already skipped it is the subject of [aula:bancocomum].

What the second fence does **not** buy often surprises people. A heavy query from one service still slows the other. A stopped server stops both. In exchange, it keeps a quiet advantage: the backup of both is made together, at the same instant. Those who move to separate servers lose that, and [aula:poliglota] shows the size of the loss.

The third fence has a price that the cloud bill shows well. In a case study at Ericsson, the licence and support of the relational database were about 10% of the cost of the small systems and more than 25% in the large ones, because the licence follows the number of processors in the machine. The same company kept most of its services separated by **private schemas** in the same database, and a large number of services did not mean a large number of servers [@sundelin2025, p. 23-24]. If your licence is per machine, count before you multiply.

## How many teams do this? Three studies, three portraits
| Study | Who answered | What it found |
|---|---|---|
| Laigner and colleagues, 2021 | More than 120 practitioners | A server for each service in 43% of the answers |
| Xiang and colleagues, 2021 | 51 practitioners | 14 systems with no shared database, 30 with some, 7 with one central database |
| Nogueira and colleagues, 2024 | 53 practitioners, from several countries | 58% with a dedicated database, 19% with a central one |

Sources: [@laigner2021, p. 4], [@xiang2021, p. 6] and [@nogueira2024, p. 7].

The numbers seem to fight. Part of the fight is about definition. Xiang and colleagues warn that they counted the use of the **same server** as shared [@xiang2021, p. 12]. By their ruler, Pedal Livre, with its own schemas and credentials, would be among those that share. By Richardson's, it separates. Before you compare your company with a study, ask which fence the study counted.

The other part is about who answers. These are invitations to practitioners, and not random samples. The percentages describe the groups heard, and not the market.

The reasons for not separating are similar in the two studies that asked. The first is that the business rules are tied to each other. Then come the convenience of synchronising and joining data [@xiang2021, p. 6], the licence cost of each new database, and habit. One of the people heard sums up the habit: the data is "a join away" [@nogueira2024, p. 8].

## Five neighbours that share this subject
| Question | Where it is |
|---|---|
| How do you measure and undo a database that is already shared? | [aula:bancocomum] |
| May each service use a different type of database? | [aula:poliglota] |
| How do you combine answers with a deadline and a partial result? | [aula:comporapi] |
| How do you make the copy arrive without losing or reversing events? | [aula:eventos] and [aula:outbox] |
| How do you undo an operation that went through several owners? | [aula:saga] |

This lesson keeps what is left in the centre: what the border protects, what it takes from you and how to decide, one piece of data at a time, between asking and copying.

# imagine
## The neighbour is right about the request and hides her move
**Where it is right.** You ask for eggs, and not for access to the fridge. The neighbour may say "I have none today", and that answer is useful too. Whoever goes in with their own key finds an empty shelf and does not know whether the eggs ran out, moved or were never in this house.

**Where it misleads.** Borrowed eggs leave her house and become yours. A copied piece of data is still hers. If the recipe changes, the eggs on your table do not; person 9's plan changes, and your copy needs to know.

**What it hides.** One day the neighbour moves away. The house number you wrote down now points to somebody else, or to nobody. No one rang your bell to tell you. In a single database, a rule would prevent this. Between two houses, somebody has to invent the notice. It is the quietest loss for those who separate databases, and it has a proof and a program in "Line by line".

# preveja
## The average error is tiny, and it falls on whoever has recently changed
The copy lags. How many trips will be charged under the wrong plan? The most common sum gives a reassuring number, and a wrong one.

It assumes that changing plan and taking the bicycle are unrelated events. If a person changes plan $\lambda$ times per second, on average, and the copy lags by $d$ seconds, the chance that any given trip meets the old copy is close to $\lambda d$. With four changes a year and five seconds of delay, it is less than one in a million.

Now think about who changes plan. Often the person changes **because** they are about to ride. They are in front of the station, see the price, buy the yearly plan and unlock the bicycle. The program compares the two hypotheses. The numbers are invented: 20 thousand people, 100 thousand trips a month, and 30% of changes followed by a trip within a minute.

```python rodar
PEOPLE = 20_000
CHANGES_YEAR = 4
TRIPS_MONTH = 100_000
SECONDS_YEAR = 365 * 24 * 3600

changes_month = PEOPLE * CHANGES_YEAR / 12


def at_random(delay):
    chance = CHANGES_YEAR * delay / SECONDS_YEAR
    return TRIPS_MONTH * chance


def soon_after(delay, share=0.3, window=60):
    return changes_month * share * min(delay / window, 1)


print(f"plan changes per month: {changes_month:.0f}")
for delay in (1, 5, 30, 60):
    a = at_random(delay)
    b = soon_after(delay)
    print(f"{delay:2} s: at random {a:4.2f}", end="")
    print(f" | soon after changing {b:5.0f}")
```

With the same delay of five seconds, the first sum predicts one wrong trip every year and four months. The second, 167 a month. **The delay does not spread over everyone: it chooses whoever has recently acted.** And that is the person most likely to notice, because they have only now paid for the plan.

The lesson for the design: do not ask "what is the average delay?". Ask "who reads right after writing?". For that person there is a fix that does not depend on speeding up the queue. The app already knows the version of the plan they bought. It sends the version along with the request to unlock, and trips compares. If the copy is older than that, trips waits a moment or asks the owner, only in that case. The ways of doing this are in [aula:lerescrita].

::: limite What the sum assumes
The delay is fixed, and the trip falls at any point of the minute with the same chance. In real life the delay varies, and a stoppage of the queue counts for more than normal days, as [aula:sincassinc] shows. The share of 30% is the number to measure in your company: count how many reads arrive within a minute of a write by the same person.
:::

## The owner went down, and the copy carries on: for how long is it any good?
The other common prediction is optimistic: "with the copy, it makes no difference if customers goes down". It holds up to a point. While the owner is out, nobody changes plan through it, and the copy remains right. The problem is a stopped queue with the owner up: the changes happen, and the notices do not arrive.

There are $6\,667$ changes a month, or about 9 an hour. After two hours with the queue stopped, about 18 people have an old plan in the copy. After a day, 219. It looks like little in 20 thousand. But 30% of them are about to ride, and their error is certain.

Two outages with the same name on the dashboard, "integration down", ask for opposite reactions. With the owner out, wait. With the queue stopped, decide: after how long does trips stop trusting the copy and start asking? The number goes on the copy's card, in "Your turn".

## Three guesses that often fail
**"Separating databases means buying a server."** The table of the three fences shows that the border begins with permission. You can separate without changing machine.

**"If each has its own database, nobody blocks anybody."** The block changes place. If trips asks for the plan at each unlocking, an outage of customers stops the bicycles. The two databases are separate, and the two services are tied to each other. Laigner and colleagues saw this with surprise: services that should work alone end up depending on each other's state [@laigner2021, p. 2].

**"The hard part will be the query."** The query that joins data is a nuisance in the first month, and it has several known ways out. What people report as harder is something else. In a 2018 survey of 122 practitioners, conducted by researchers from Minas Gerais in Brazil and from France, transactions that cross services were the challenge that most people marked as very important, 32.8%. Expensive remote calls, so often cited in books, were considered of little importance [@viggiato2018, p. 6].

# rodar
## Today's plan or the plan at that hour?
The two lines on the screen show the copy catching up with the owner. One question is missing, which a copy of a single value does not answer. Person 9 set off at 10:00 on the single plan, bought the yearly one at 10:05 in the middle of the ride and returned the bicycle at 10:20. How much does the trip cost?

The answer depends on the rule, and not on the technology. If the plan at the **start** counts, they pay. If the one on **return** counts, they do not. What the design needs to guarantee is that the answer will be the same tomorrow, when they complain. For that, the copy keeps the history, and not only the last value. Time in the program is in minutes since midnight, and the price is in pence per minute.

```python rodar
from bisect import bisect_right

plans = {9: [(0, "single"), (605, "yearly")]}
trips = [(9, 590, 12), (9, 600, 20), (9, 610, 8)]
price = {"single": 50, "yearly": 0}


def plan_at(person, minute):
    history = plans[person]
    starts = [since for since, _ in history]
    return history[bisect_right(starts, minute) - 1][1]


for person, start, length in trips:
    at_start = plan_at(person, start)
    at_end = plan_at(person, start + length)
    a = price[at_start] * length
    b = price[at_end] * length
    print(f"start {start}: {at_start} {a}", end="")
    print(f" | on return: {at_end} {b} pence")
```

The middle trip is the only one where the two rules disagree: 10 pounds or nothing. If trips kept only the current value, the charge would depend on the time at which the charging program ran. A day's delay in processing would change the price of old trips.

Notice what this does to the delay. When the event carries the time from which the plan counts, a late copy can **correct** the bill afterwards: the event arrives, trips redoes the charges made after that time and gives the money back. Without the time in the event, the information for correcting does not exist. It is one more field, and it decides whether the error can be repaired.

::: exemplo What to record beside the charge
On the line of the charge, record the plan used and its version: "single, version 3". When somebody asks why they paid, the answer is there, even if the plan has changed ten times. This copy should **not** be updated: it is the record of a decision. Helland calls such records historic artefacts, and the bank statement is his example [@helland2005, p. 6].
:::

## Ask, copy or record: decide per decision, and not per piece of data
The same plan can be consulted in three ways, on the same day, by the same service. What changes is the decision that depends on it.

| Decision | What it needs | Path | If the owner goes down |
|---|---|---|---|
| Unlock the bicycle | An answer in an instant, always | Copy | Carries on |
| Cancel the plan with a refund | The value now, with no doubt | Ask | Waits, and the person is told |
| Explain an old charge | What counted at that hour | Record on the charge itself | Carries on |
| Add up the year by plan | All the data, a day late | Data platform | Nothing changes |

```svg alt="Three boxes with arrows: ask leads to cancel with a refund; copy leads to unlock the bicycle; record leads to explain an old charge" legenda="On the left, the path. On the right, the decision that asks for it. The data is the same plan in all three cases."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="150" height="74" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="89" y="46" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">ask</text><text x="89" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">the owner, now</text><path d="M168 51H206" stroke="#6aaeff" stroke-width="2.5"/><path d="M216 51l-10 -6v12z" fill="#6aaeff"/><text x="226" y="46" font-size="15" text-anchor="start" fill="#e6edf3">cancel with</text><text x="226" y="68" font-size="15" text-anchor="start" fill="#a9b7c6">a refund</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 51H214"/></circle><rect x="14" y="106" width="150" height="74" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="89" y="138" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">copy</text><text x="89" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">and accept delay</text><path d="M168 143H206" stroke="#34d399" stroke-width="2.5"/><path d="M216 143l-10 -6v12z" fill="#34d399"/><text x="226" y="138" font-size="15" text-anchor="start" fill="#e6edf3">unlock the</text><text x="226" y="160" font-size="15" text-anchor="start" fill="#a9b7c6">bicycle</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 143H214"/></circle><rect x="14" y="198" width="150" height="74" rx="8" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="89" y="230" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">record</text><text x="89" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">what was used</text><path d="M168 235H206" stroke="#c084fc" stroke-width="2.5"/><path d="M216 235l-10 -6v12z" fill="#c084fc"/><text x="226" y="230" font-size="15" text-anchor="start" fill="#e6edf3">explain an</text><text x="226" y="252" font-size="15" text-anchor="start" fill="#a9b7c6">old charge</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 235H214"/></circle></svg>
```

The table answers a frequent confusion. "Shall we copy or call?" is a question with no answer until you say **to decide what**. A team that chooses a single path for the whole piece of data will suffer in at least one of the rows.

## The data everyone uses and that hardly ever changes
Public holidays, the list of stations, types of bicycle. All the services need them, and they change a few times a year. To create a holidays service and ask it on every trip is to pay for network and risk to get an answer that has been the same since January.

Helland calls this reference data. One service publishes it in numbered **versions**, and each version, once published, never changes again [@helland2005, p. 5]. The others keep the whole version. It is the safest copy there is, because a version never becomes wrong. It only becomes old.

Three precautions complete the design. The new version is published **before** it counts, with its starting date. Each decision records the version it used. And somebody owns the list, even if it looks like everyone's. A list of holidays with no owner fails on a local holiday, on the day when the charge doubles.

## When the report asks for everything together
The row about reports deserves a sum, because it is there that many borders fall. Finance wants the minutes per plan in the month: 100 thousand trips.

| Way | Calls | Network time alone, at 20 ms |
|---|---|---|
| One question per trip | 100,000 | 33 minutes |
| One question per batch of 500 people | 40 | 0.8 seconds |
| Copy of the plan already in trips | 0 | 0 |

The second row assumes 20 thousand people and an owner that accepts questions in batches. It shows that the defect is usually the shape of the question, and not the border. The third uses what trips already has, and answers with the plan at each hour if the history was kept.

None of the three serves when the request becomes "all the data, for the last three years, cut any way we like". Then the answer is the data platform. The mistake that repeats itself is using the report as an argument for going back to a single database: a door is opened to everyone, every day, because of a monthly question.

## What each path costs in a bad month
Compare with numbers. Customers is down 0.5% of the time, at random hours. There are 100 thousand trips a month.

| Path | Trips that do not start | Trips with an old plan |
|---|---|---|
| Always ask | $100\,000 \times 0.005 = 500$ | 0 |
| Copy, delay of 5 s | 0 | 167 |
| Copy, with the version in the request | fewer than 1 | 0 |

In the third row, trips asks only when it notices that it is behind, which happens 167 times. Of these, 0.5% find the owner down: $167 \times 0.005 \approx 0.8$. The combination of the two paths is better than either alone, and it costs one more number in the message.

The first two rows show the true trade. A person without a bicycle in the rain and a person charged a few pounds too much are not the same mistake. The second can be refunded. **When the fault can be repaired later, copy. When it cannot, ask.** It is a rule of the lesson, and Pedal Livre's constraint already pointed to it.

# linhas
## The notice on line 7 also needs to say that somebody has gone
In the lesson's program, the event says "person 9 now has such a plan". It does not know how to say "person 9 no longer exists". In a single database, a **foreign key** takes care of this: the database refuses a trip by a person who does not exist and refuses to delete a person who has trips. Between two databases, it does not work. The GitLab documentation says so in so many words about PostgreSQL, when it explains what had to be built instead [@gitlabfk].

What exactly is lost? Less than it seems, and it can be said precisely. Peter Bailis and colleagues studied which rules survive when two copies work without talking and then join the result. For the foreign key, the answer depends on the operation [@bailis2014, p. 7]:

| Operation | Does it survive without talking? |
|---|---|
| Add a trip by a person who exists | Yes |
| Delete a person | **No** |
| Delete a person and, together, everything that points to them | Yes |

The translation to two services is this lesson's. It deserves a proof, because the second row is the origin of a defect that almost every separated system has.

::: definicao Whole reference
The set of people $P$ and the set of trips $V$ are whole when every trip in $V$ points to a person in $P$.
:::

::: teorema Adding is safe, deleting is not
The two services start from a whole state and work without talking. **(a)** If customers only adds people, and trips only adds trips by people it has already seen in $P$, the joint state remains whole. **(b)** If customers can also delete, there is an execution in which each service acted correctly by what it knew and the joint state is not whole.
:::

::: demonstracao
**(a)** Take a trip $v$ of the final state. If it already existed, its person was in $P$ at the start. If it is new, the person was seen in $P$ at some moment. As nothing leaves $P$, the person is still there.

**(b)** Start with $P = \{9\}$ and $V = \emptyset$. Trips checks that 9 exists. Customers checks, on its side, whatever it knows how to check, and deletes 9. Trips adds the trip by 9. Both steps were valid in the state that each knew. At the end, $P = \emptyset$ and the trip points to nobody.
:::

Checking beforehand does not solve it, because the answer ages on the way. Checking twice does not either: the deletion may come after the second. The way out is not to check better. It is to change the operation, from the second row of the table to the third: whoever deletes **gives notice**, and whoever receives it cleans up what was pointing.

The program uses two real SQLite databases, one for each service. A trigger notes each deletion in the same transaction in which it happens. A clean-up reads the notes later.

```python rodar
import sqlite3

customers = sqlite3.connect(":memory:")
trips = sqlite3.connect(":memory:")
customers.executescript("""
CREATE TABLE person (id INTEGER PRIMARY KEY);
CREATE TABLE deleted (id INTEGER);
CREATE TRIGGER note AFTER DELETE ON person
BEGIN INSERT INTO deleted VALUES (old.id); END;
INSERT INTO person VALUES (7), (9);
""")
trips.executescript("""
CREATE TABLE trip (
  id INTEGER PRIMARY KEY, person INTEGER);
INSERT INTO trip VALUES (1, 7), (2, 9);
""")


def orphans():
    rows = customers.execute("SELECT id FROM person")
    alive = {i for (i,) in rows}
    every = trips.execute("SELECT id, person FROM trip")
    return [t for t, p in every if p not in alive]


exists = customers.execute("SELECT 1 FROM person WHERE id = 9")
found = exists.fetchone() is not None
print("trips asked, 9 exists:", found)
customers.execute("DELETE FROM person WHERE id = 9")
trips.execute("INSERT INTO trip VALUES (3, 9)")
print("orphans before the clean-up:", orphans())

for (person,) in customers.execute("SELECT id FROM deleted"):
    trips.execute(
        "UPDATE trip SET person = NULL WHERE person = ?",
        (person,),
    )
unowned = trips.execute("SELECT count(*) FROM trip WHERE person IS NULL")
print("after: trips with no person =", unowned.fetchone()[0])
```

The first line shows the check that went right. The second shows two trips pointing to nobody: the old one, which already existed, and the one that came in after the check. The clean-up reaches both, because it runs **afterwards** and searches by code, and not by time.

It is the design that GitLab adopted under the name of loose foreign key. A trigger notes the deletions in a table, and a job that runs every minute or two deletes or empties the linked records, in batches [@gitlabfk]. The team preferred the trigger to a notice written in the application's code, because code can be skipped, by mistake or on purpose [@gitlab2022a].

::: exemplo Delete or empty: the question belongs to the business
In the program, the trip stays and loses the person. Accounts needs the minutes ridden, and not to know who rode. In another case, such as a shopping basket, deleting everything is right. Write down the choice for each link that crosses the border. If the person asked for their own data to be deleted, the clean-up stops being a nicety and becomes an obligation with a deadline; the law and the notice to recipients are in [aula:eventos].
:::

```svg alt="Two timelines. Trips checks that the person exists; customers deletes the person and notes it; trips adds the trip; a purple arrow takes the note to the clean-up; between the addition and the clean-up the trip is an orphan" legenda="Time runs to the right. The check was right when it was made. The red band is the interval that no check closes and that the clean-up ends."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">customers</text><text x="14" y="118" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">trips</text><path d="M20 58H384" stroke="#6aaeff" stroke-width="3"/><path d="M20 148H384" stroke="#34d399" stroke-width="3"/><circle cx="104" cy="148" r="8" fill="#34d399"/><path d="M104 140V70" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><path d="M104 62l-6 10h12z" fill="#a9b7c6"/><text x="76" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">checks: exists</text><circle cx="196" cy="58" r="8" fill="#fb8b8b"/><text x="200" y="86" font-size="15" text-anchor="middle" fill="#fb8b8b">deletes 9, notes it</text><circle cx="250" cy="148" r="8" fill="#facc15"/><text x="232" y="178" font-size="15" text-anchor="middle" fill="#facc15">adds a trip</text><path d="M204 62C280 74 334 90 344 134" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M345 141l-7 -10h13z" fill="#c084fc"/><text x="346" y="178" font-size="15" text-anchor="middle" fill="#c084fc">cleans</text><path d="M250 192H344" stroke="#fb8b8b" stroke-width="4"/><text x="297" y="214" font-size="15" text-anchor="middle" fill="#fb8b8b">orphan for a while</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M204 62C280 74 334 90 344 134"/></circle></svg>
```

## Two levels for the same deletion, and the choice is yours
Rodrigo Laigner's thesis, defended in Copenhagen in 2025, deals with another choice, that of the moment, and writes it as a specification. In the virtual marketplace he created to test systems, the rule is that stock always points to a product that exists. And it comes in two levels [@laigner2025, p. 74-75].

| Level | When the deletion is finished | What is lost |
|---|---|---|
| Available | As soon as the products service answers | For a while, a deleted product can still be reserved |
| Consistent | Only after stock has applied it too | The deletion waits, and fails if stock is down |

The names of the levels matter less than having a line to fill in. At Pedal Livre, both answers fit in the same system. The person who cancels the account may hear "done" at once, with the clean-up within a day. A bicycle withdrawn because of faulty brakes is another case: until trips knows, somebody may ride off on it. There, the right answer is to wait.

The question that separates the two cases is the same as for asking or copying. What happens to somebody during the interval?

## On the same server, a key between two schemas still works. Should you use it?
Pedal Livre has two schemas in the same database. The database accepts a foreign key from one to the other. The temptation is good, and there are two honest answers.

**In favour.** It removes the orphan at almost no cost. While the services share the server, to throw that guarantee away on principle is to trade a real protection for a purity that nobody will measure.

**Against.** Laigner observes that the key creates a dependency of schema and of failure between the two [@laigner2025, p. 52]. Customers can no longer delete a person without trips agreeing. And, on the day of separating the servers, it will have to go, with the handling of orphans done in a hurry.

The lesson's recommendation depends on the plan. If there is no date for separating, **keep the key** and write on the card that it exists. If there is a date, replace it beforehand with the notice and the clean-up, with the key still there to report whatever the clean-up missed. When it has gone a month without complaining, it can leave.

## A code cannot have two owners in its life
There is a cruel variation on the orphan. Person 9 was deleted, and months later the customers system gives number 9 to somebody who has only now arrived. The old trips still point to 9. Now they have an owner, and it is the wrong person.

No check finds this. The reference is whole, in the sense of the definition. The new person opens the app and sees somebody else's journeys. If the journeys show where someone lives, the defect is no longer technical.

Helland's advice fits on one line: do not recycle customer codes. He draws it from a larger principle. Data that leaves the service needs to mean the same thing in any place and at any time [@helland2005, p. 5]. A reused code means one person in March and another in September.

In practice: the code is generated by a single owner, never goes back into stock and carries no meaning, such as the city or the type of customer. And personal documents, such as a national insurance number, are an attribute of the person, and not the key that spreads through ten databases.

## Where to draw the border: count what crosses it
The lesson's program begins with the border ready. Somebody chose it. One way of choosing with data is to count, in the query log, how many times two tables are used together and how many writes each one receives. A good cut moves a lot of load and crosses little conversation.

The program tries every group of up to four tables at Pedal Livre. The numbers are invented: writes as a percentage and joint uses per minute.

```python rodar
from itertools import combinations

writes = {
    "trip": 40,
    "stop": 35,
    "charge": 10,
    "bike": 8,
    "person": 3,
    "plan": 2,
    "workshop": 2,
}
together = {
    ("trip", "stop"): 90,
    ("trip", "bike"): 25,
    ("trip", "charge"): 12,
    ("trip", "plan"): 8,
    ("person", "plan"): 60,
    ("person", "charge"): 15,
    ("bike", "workshop"): 30,
}


def assess(group):
    moved = sum(writes[t] for t in group)
    cut = sum(n for (a, b), n in together.items() if (a in group) != (b in group))
    return cut, moved, " + ".join(group)


groups = [assess(g) for k in range(1, 5) for g in combinations(writes, k)]
print("fewest crossings, any size:", min(groups))
useful = [g for g in groups if 40 <= g[1] <= 90]
for cut, moved, name in sorted(useful)[:3]:
    print(f"{cut:3} crossings, {moved}% of writes: {name}")
```

The first line and the second are **the same cut**, seen from each side: on one, what belongs to the person and the money; on the other, what belongs to the street. Nobody told the program what each table means, and it found the division that the team would recognise. That does not always happen. When the number and the conversation disagree, the number shows how the code **is**, and the conversation shows how the business **is**.

The second cut, only trip and stop, relieves almost the same load and crosses more than twice as much. It would be the choice of someone who looks only at the size of the tables.

An important caveat: the sum treats every crossing as equal. A query that joins names for a screen is cheap to redo. A transaction that writes on both sides may be impossible to redo. Holger Knoche and Wilhelm Hasselbring, in supporting the division of the system of a German insurance company, treat the two things separately: the cost of the calls and the transactions that would be severed [@knoche2025, p. 1-2]. Count the transactions apart and start with them. The limit of borders by language is in [aula:contexto2].

## A rule with two owners has no owner
The foreign key is one case of a larger problem. Suppose the rule "nobody unlocks a bicycle while owing more than 50 pounds". The debt is in **billing**, and the unlocking, in **trips**. Who guarantees it?

::: teorema Two services that do not talk cannot guarantee a shared limit
Billing and trips can each increase what the person owes, in $x$ and in $y$. The rule is $x + y \le L$. If both always accept an operation that, by what they know, respects the rule, and answer without waiting for the other, there is an execution in which it is broken.
:::

::: demonstracao
Start with $x = y = 0$. An entry of value $L$ reaches billing and, at the same time, another of value $L$ reaches trips. Billing knows $x = 0$ and the last value of $y$ it received, 0. It accepts, because $L + 0 \le L$. Trips reasons in the same way and accepts. The total is $2L > L$.
:::

The proof says what has to be given up. There are three ways out, and each lets go of one of the hypotheses.

**Leave a single owner of the rule.** Move what the rule needs to one service. If almost every operation of one consults the other, perhaps they were one service from the beginning.

**Wait for the answer.** Trips asks billing before unlocking. The rule holds, and billing gains the power to stop the bicycles.

**Share out the limit.** Billing keeps 30 of the 50 pounds and trips keeps 20. Each looks after its own part without asking. If $x \le 30$ and $y \le 20$, then $x + y \le 50$, always. The price appears at the edges: somebody with 25 pounds in trips is stopped, although the total would be allowed. From time to time, the two settle the division. Database research calls this the escrow method, and Bailis remarks that participants can rebalance the parts two by two, without gathering everyone [@bailis2015tese, p. 191].

And there is the fourth way out, which is the most used and the least written down: **accept the overshoot and deal with it later**. If it is a business rule and the average excess is 8 pounds, a message asking for payment the next morning costs less than any mechanism. What cannot happen is that nobody decided it. How to undo something with several steps is the subject of [aula:saga].

## After a restore, the two sides tell different stories
The lesson [aula:poliglota] shows why backups taken at different times do not form a single portrait. Here, what matters is the day after. Customers lost its disk and went back to its state at 02:00. Trips is in the present. What does each of them find?

Guy Pardon, Cesare Pautasso and Olaf Zimmermann classify the leftovers into three types [@pardon2018, p. 4-6]:

| Leftover | At Pedal Livre | What can be done |
|---|---|---|
| Broken link | A trip by somebody who registered at 09:00; customers no longer knows them | Ask for the registration again, or rebuild it from what trips keeps |
| Orphan state | A person deleted at 08:00 who exists again | Reapply the noted deletions |
| Missing state | The morning's plan changes | Ask for them back from whoever received them |

The third row brings a useful irony. The copy in trips is **newer** than the owner. For a few hours, it is the best source there is. The authors point to paths of this kind: use what the other kept, replay events, ask the person or accept the loss, with a record [@pardon2018, p. 7-8].

The second row is the one nobody rehearses. Somebody who asked to be deleted at 08:00 reappears at 10:00. Keep the deletions in a place that does **not** go back together with the database, and redo them before you open the doors.

Three questions for the next recovery rehearsal: if only this service goes back in time, who needs to know? What is the highest version the neighbours have already seen? And will the owner, once back, issue versions that have already been used? If so, the neighbours will ignore true changes, because they look old.

## The front door locked, and four others open
The credential of the trips service no longer reads `customers`. Is the border closed? Check the entrances that teams forget.

**Everyone's schema.** In PostgreSQL there is a schema called `public`, and by default everyone can use it [@pgschemas]. A table created without naming the schema tends to land there. A year later, half the system lives in the only room with no owner.

**The account that sees everything.** Maintenance routines, reports and dashboards often use an account with general access. If a service borrows it "for today only", the border is over.

**The read replica.** It copies the whole database. Whoever has access to the replica reads everybody's schemas, if the permissions were not thought through for it as well.

**The query tool.** People with direct access build spreadsheets that turn into a process. Nobody looks for these dependencies, because there is no code to read.

The aim is not to forbid everything. It is that each entrance should have a name, a reason and someone in charge. And there is a gain that does not appear in architecture texts: when a credential leaks, the damage is the size of what it reaches. One password per service turns a leak of everything into a leak of a part. For personal data, that difference changes how many people need to be told.

## What the copy takes, and what it leaves behind
Line 2 of the program keeps the plan only. Three questions decide what goes into a copy.

1. **Which decision uses this field?** With no decision, it stays with the owner.
2. **Who corrects it if it is wrong?** If the answer is "the copy's team", that team has become the owner of something it does not control.
3. **What happens when the person asks for deletion?** Each copy is one more place to clean.

Two fields almost always deserve to go in, although nobody asks for them: the **version** and the **time from which it counts**. The version stops a late event from undoing a new one; the proof is in [aula:eventos]. The time lets you correct the past, as we saw.

And one field should never go in without a different name: whatever the copy **calculates**. If trips deduces that the person is "frequent", that is trips' own data. To call it "suggested plan" and keep it beside the plan is the beginning of two truths.

## Asking is not writing from a distance
Line 5 says that only the owner changes the plan. Trips may **ask**: "this person has won a month of the yearly plan". The difference between asking and writing lies in what the owner may answer.

Helland gives the example of a customer's address. It looks like a change of text. For the owner, changing the address may change the tax, the sales district and the destination of a parcel that has already left. Nor does it delete the old address: it keeps the period in which it counted [@helland2005, p. 6]. Whoever writes straight into the table skips all of that, and the parcel goes to the wrong place without a single line of code having failed.

A good test for the owner's interface: does it have any operation that it sometimes **refuses**? If all it offers is "store this value", the table is still shared, now with one more step on the way.

# quebre
## What you find when somebody opens the code
Pedal Livre broke because of a visible shortcut: a direct query to the other team's table. Those who respect the border break in a quieter way. Rodrigo Laigner and colleagues, among them Marcos Kalinowski of PUC-Rio in Brazil, read nine open microservice applications, reviewed ten articles and heard more than 120 practitioners [@laigner2021, p. 2]. Three findings touch this lesson.

**The link exists and nobody declares it.** A product is deleted in one service. The basket, in another, still has it. The foreign key that a single database would have had became an assumption, and the authors did not find code that guaranteed it. They say that, in most cases, the team ignores the consequence or does not know about it [@laigner2021, p. 7].

**The check that does not hold.** Before closing the purchase, the basket asks stock whether there is any product. When the order is processed, the product may already have run out [@laigner2021, p. 7]. It is the first line of our program, in another shop.

**The hand-made copy.** Seven of the nine applications copy data between services through events without guaranteeing the order between different objects [@laigner2021, p. 6]. Whoever reads the copies may see the new order with the old customer.

The nine applications are public examples, several of them made for teaching. The authors compared what they saw with the practitioners' answers, and those point the same way: checking rules in code and fixing inconsistencies appear among the greatest pains [@laigner2021, p. 9].

## The rule written in code was put to the test
Somebody may think: "we check it in the code, so it is safe". Bailis and colleagues tested that sentence with a single database, which is the most favourable case. In a popular web development framework, the rule "every user belongs to a department that exists" was written in the application. Then they deleted each department while 64 simultaneous requests added users to it.

With no rule at all, 6,400 users were left with no department. With the rule in the code and 64 processes in parallel, it was "almost worthless". With the foreign key in the database, none [@bailis2015feral, p. 9]. It is a stress test, designed to provoke the problem. With ordinary load, the same study found few cases or none [@bailis2015feral, p. 9-10].

Both halves matter. The rule in the code fails rarely, and that is why it passes the tests. Between two databases, the option that brought the problem to zero no longer exists. What is left is the clean-up, and the discipline of measuring how many orphans there are **before** it.

## GitLab: a year to take one part out of a database
GitLab kept almost everything in a single PostgreSQL. In 2021 it was a frequent source of incidents and was approaching the limit of a machine with 96 virtual processors. The company told the story of the separation in three texts. It is the account of those who did it, with the frankness of people who keep the project open [@gitlab2022a].

**They chose the cut by measurement.** They measured size, reads and writes by group of tables. The continuous integration ones made 48.98% of the writes. Separating them split the load in half [@gitlab2022a].

**The work was in the code.** The changes for the application to accept two databases took almost a year, with at least 193 tasks. First they created detectors: one for queries that joined both sides, another for transactions that crossed. What already existed went into a list of exceptions. What was new was refused. The list could only shrink [@gitlab2022a].

**They copied the minimum.** They expected to need copies in several places. In the end, **two tables** were mirrored; the other joins were solved by rewriting the code. And the mirror has a checker that goes through it in batches, compares it with the source and schedules the repair of the differences [@gitlab2022a].

**The switch was short because it was rehearsed.** They gave up on doing everything with no stoppage, because going back would be hard. They rehearsed seven times, with the way back, and one last time. On the day, the migration took 93 minutes [@gitlab2022b]. Even so, surprises appeared that the rehearsal had not shown, such as a scheduled routine on a forgotten machine [@gitlab2022c].

Months later, the company reported little or no effect on the productivity of its programmers, because the development framework hides almost all the difference [@gitlab2022c]. The text does not give the measurement. And notice what they did **not** do: GitLab remained a single application. Giving a part its own database does not oblige you to create a service.

## GitHub: the border before the move
GitHub faced the same in 2019, with a main database that answered 950 thousand queries per second. The order they followed is the part most worth copying: first the **virtual** border, then the physical one [@github2021].

They grouped the tables into domains, in a text file. A checker, switched on in development and in tests, refuses a query that joins different domains. Another observes in production, by sampling, the transactions that cross. Each old violation gets a note in the SQL itself, and the set of notes is the list of work. A domain with no violations is ready to change machine [@github2021].

The physical move of 130 heavily used tables could then be made with a pause of tens of milliseconds in the writes. Two years later, with more queries in total, the average load per machine had fallen by half [@github2021].

```svg alt="Three stages: six connected tables in one database; the same tables with a dashed line separating two groups; the two groups in different databases" legenda="The tables are the same in all three pictures. From the first to the second, only the code changes. From the second to the third, only the place changes."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="14" y="32" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">1. All together</text><text x="14" y="54" font-size="15" text-anchor="start" fill="#e6edf3">queries mix them</text><rect x="236" y="14" width="150" height="72" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="246" y="24" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="24" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="338" y="24" width="34" height="22" rx="4" fill="#c084fc"/><rect x="246" y="52" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="52" width="34" height="22" rx="4" fill="#c084fc"/><rect x="338" y="52" width="34" height="22" rx="4" fill="#c084fc"/><path d="M280 35H292M280 63H292M326 35H338M326 63H338" stroke="#fb8b8b" stroke-width="3"/><text x="14" y="128" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Virtual border</text><text x="14" y="150" font-size="15" text-anchor="start" fill="#e6edf3">a checker refuses</text><rect x="236" y="110" width="150" height="72" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="246" y="120" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="120" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="338" y="120" width="34" height="22" rx="4" fill="#c084fc"/><rect x="246" y="148" width="34" height="22" rx="4" fill="#6aaeff"/><rect x="292" y="148" width="34" height="22" rx="4" fill="#c084fc"/><rect x="338" y="148" width="34" height="22" rx="4" fill="#c084fc"/><path d="M331 113V144H286V179" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="14" y="224" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">3. Physical border</text><text x="14" y="246" font-size="15" text-anchor="start" fill="#e6edf3">each on its machine</text><rect x="244" y="216" width="22" height="22" rx="4" fill="#6aaeff"/><rect x="276" y="216" width="22" height="22" rx="4" fill="#6aaeff"/><rect x="360" y="216" width="22" height="22" rx="4" fill="#c084fc"/><rect x="244" y="244" width="22" height="22" rx="4" fill="#6aaeff"/><rect x="328" y="244" width="22" height="22" rx="4" fill="#c084fc"/><rect x="360" y="244" width="22" height="22" rx="4" fill="#c084fc"/><rect x="236" y="206" width="70" height="72" rx="8" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="320" y="206" width="70" height="72" rx="8" fill="none" stroke="#c084fc" stroke-width="2"/></svg>
```

One detail deserves to be remembered in your next review. When a transaction really had to be a single one, they did not invent a protocol between databases. They changed the **design of the tables**, so that its data would stay in the same domain [@github2021].

## Carbon Health: 107 incidents and a lesson that was not in the plan
An American company of clinics published its own stumbles. Two engineers classified 107 incidents, from June 2020 to February 2025, a period in which more than 20 services, each with its own database, came out of a central application [@eldenk2025, p. 1-2].

| What happened | Incidents per year, from 2020 to 2024 |
|---|---|
| Database: locks, slow queries | 2, 14, 9, 4, 0 |
| Fetching too much data | 1, 7, 11, 4, 0 |
| Moving code around | 0, 0, 13, 7, 3 |

Source: [@eldenk2025, p. 3]. An incident may be in more than one category.

Read the rows in order. Database problems fell after 2021. In the same period, those of fetching too much and of reorganising the code went up. When they banned joins between domains, the work left the database, which has a query planner, and went to the application, which does not. Later, with practice, both fell [@eldenk2025, p. 3].

The authors' conclusion is a surprise in a text about microservices: the factor that helped most was **organising the central program into modules**, and not taking pieces out of it. They suggest starting there [@eldenk2025, p. 4]. And they warn of the limits: one company, a pandemic in the middle, the team growing from 10 to 100 people and going back to 30, and less detailed reports from 2024 onwards.

## The gain came from separating what?
An experiment published as a preprint in 2026 helps you not to confuse things. Swayam Katole built the same shop in two ways, in a single program and in services, and left **both with the same shared database**. With 100 simulated users, the version in services handled 5.4% more requests, and the time of the slowest 5% fell by 39%. With 50 users, they were similar [@katole2026, p. 1].

The result is modest: a test shop, one-minute runs, one author. It serves for one question. If a gain appeared **without** separating the database, then whoever attributes every benefit of services to the separation of data is adding up two things. When somebody shows you a before and after, ask what else changed that month.

## What Brazilian research adds
Daniel Krug, at the Pontifical Catholic University of Rio Grande do Sul, gathered disadvantages of microservices from articles, texts by practitioners and interviews. Data consistency appears among the three most cited in the articles, behind the complexity of operating and the initial cost [@krug2024, p. 31-32]. His recommendation repeats, in his own words, this lesson's thesis: limit the scope of data of each service, with a single party in charge of each piece of data [@krug2024, p. 57].

Taylor Lopes, at the University of Brasília, records the distance between the recommendation and the practice. The ideal is for each service to have its own database, and that is not always viable. He cites a study in which the majority migrated while **keeping** the link to the old database, knowing that this would reduce part of the benefits. The database can be left for later, he sums up, but not for ever [@lopes2021, p. 32-33].

They are master's dissertations, with small samples. Their value lies in showing that the difficulty is not the problem of those who did it wrong. It is the common path.

## When separating was the mistake
The pattern has its supporters, and the opposite advice also has data. One of the people heard by Laigner describes the origin of their problem: code that should not have been separated was separated, only because of its **size**, and eventual consistency spread everywhere [@laigner2021, p. 10].

Four signs that the border is in the wrong place:

- The two services always change in the same week.
- Almost every operation of one asks the other.
- One's copy has almost all the fields of the other.
- There is a rule that both need to check together, several times a minute.

One sign alone calls for attention. Three call for a conversation about joining. Going back to being one service is a technical decision, and it is usually treated as a defeat. Treat it as a return: what was bought did not fit.

::: debate Is sharing the database always a defect?
**Taibi, Lenarduzzi and Pahl** asked 27 experienced practitioners which practices do harm. Ten pointed to shared data, with a median harm of 6.05 on a scale up to 10. Borders in the wrong place came higher, with 8 [@taibi2019, p. 8].

**Xiang and colleagues** found sharing in 37 of 51 systems, with reasons that the teams can explain [@xiang2021, p. 6].

**The lesson's reading:** the two results agree. Sharing is a nuisance, and cutting in the wrong place is a greater one. If you do not know where to cut, stay with separate schemas on the same server, which are cheap to move, until the border stops changing.
:::

## "Eventual" needs a number
Eventual consistency means that, if the changes stop, the copies end up the same. The definition does not say when. In Laigner's survey, 15.68% of the answers about difficulties mention this point. The problem described is one of reasoning: people do not know whether the copy has arrived, nor whether a process that went through several services has finished [@laigner2021, p. 10].

The word becomes an excuse when nobody finishes the sentence. "It is eventual" closes the conversation about a defect that has lasted since Tuesday. "It is eventual, and 95% arrive within 5 seconds; above a minute, somebody is woken up" opens the right conversation. The first sentence describes a property. The second describes a service.

## Who pays for the interval
The studies count incidents, queries and tasks. The person who bought the plan in front of the station and was charged anyway does not appear in any of them. To them, the system lied: it had only that minute confirmed the purchase.

Three precautions cost little. **Say the state on the screen:** "plan confirmed; it may take a few seconds to count at the station". **Correct without waiting for a complaint:** if the event arrived after the trip, refund the amount and tell them. Those who do not complain are often those with the least time and the least information to do so. **Give the support desk both sides:** whoever answers needs to see what each service knew, and when. Without that, the person is treated as if they were mistaken.

# agora
## A plan for Monday
Choose **two** services or modules that are mixed today. The plan follows the order that worked for GitHub and GitLab, on a small scale.

1. **Make the list of tables and write an owner beside each one.** Where two names appear, stop and talk. That conversation is the most valuable step.
2. **Find what crosses.** Queries that join tables from both sides and transactions that write on both. Keep them in a file.
3. **Stop the list from growing.** A checker in the tests refuses new ones. What already exists is noted as an exception.
4. **Classify each crossing.** Ask, copy, record on the decision or take to the data platform.
5. **Solve those of the largest class first.** You gain practice with repeated cases.
6. **Change the credential.** Only when the list is empty. It is what makes the border true.
7. **Measure the physical separation.** Move to another server if one side gets in the way of the other. If it does not, you have finished.

Many teams can stop at step 6 and be fine for years.

## The card of a copy
Every copy needs to fit on a card. This is the one for trips, filled in.

| Item | Copy of the plan, in trips |
|---|---|
| Owner | Customers |
| Decision that uses the copy | Unlock and charge |
| Fields | Person's code, plan, version, start of validity |
| Agreed delay | 95% of events within 5 seconds |
| Who reads right after writing | Whoever has recently bought: the request carries the version |
| If the person is not in the copy | Charge as single and mark for review |
| If the owner deletes the person | Empty the code within 1 day |
| How to check | 500 people a minute, compared with the owner |
| Who is woken up if it lags | The trips team |
| What it may **not** do | Change the plan |

The values are invented. The line most argued over is usually the middle one, "if the person is not in the copy". It decides who suffers from the delay, and so it should not be chosen by whoever writes the code at six in the evening.

## How to talk to those who took the shortcut
Whoever read the other team's table was in a hurry and had a reason. If the conversation starts with the rule, the next shortcut will be hidden. An order that helps, suggested by the lesson:

- **"What did you need to decide?"** It takes the conversation from the table to the decision. Often the person needs less than they copied.
- **"How much delay can you bear?"** If the answer is "none", ask what happens today, with the direct database, when the page stays open for five minutes.
- **"What stopped us from offering this before?"** An owner that takes three months to create a query manufactures shortcuts.
- **"On what day can you switch, and what do you need?"** A date, a person in charge and the new query live **before** the permission goes.

The credential closes the door. It is fair only when another door is already open. Taking the permission away first and discussing later teaches teams that the border is a punishment.

### The 6.40 am spreadsheet
Sometimes the shortcut is three years old, and nobody can say what depends on it. The two messages below reached Bertolina on the same Tuesday, 10 November. The school uniform factory, the people and the numbers are fictional.

**From Severino, orders team:** "Last week we closed direct access to our tables. In September, renaming a column took three weeks, because we didn't know who was reading. We gave notice on the technical channel a month ago. It is part of the plan you approved."

**From Delfina, purchasing:** "My 6.40 am spreadsheet came up with zero new orders and no error at all. I bought fabric on the strength of it and we were 3,400 metres short. The emergency purchase came out 18% dearer. Nobody told me."

Both are telling the truth. The technical channel exists, and Delfina isn't on it. The spreadsheet got a refusal from the database and displayed it as zero. The fence is a good one, and it closed with someone inside. At 22 reais a metre, the 18% cost 13,464 reais.

**What neither message says.** Two years ago, Delfina asked the orders team for a query for purchasing. The request was closed with "out of scope". She opened the spreadsheet, got the database address from a colleague and solved it in an afternoon. The email she sends at 7 am, with the week's fabric, is read by the directors. It is what they know her for. If the orders team publishes the same number, it stops being hers.

Severino has something to protect as well. The closed border is the piece of work he means to show in his annual review. Reopening looks like a retreat.

Both are defending a territory, and that is common. Graham Brown, Craig Crossley and Sandra Robinson asked working people to talk about something important in their jobs, and asked a colleague of each to rate them. Where there was trust, feeling that you owned the thing led less often to fencing it off. But when someone fenced it off all the same, the colleague rated that person as contributing **significantly less** to the team [@brown2013]. We read the abstract, and a database table wasn't on the list. Take from it a caution for this lesson's border. Having a single owner is a technical rule. The way the door is closed tells other areas what the owner thinks of them.

**The choice, in November.** The schools' peak runs until early February, and haste gets in the way of both sides.

| Path | In its favour | The price |
|---|---|---|
| Keep it closed and build a daily file this week | The border stays standing | A new number, unchecked, in the month when a mistake costs most |
| Reopen everything until February | Delfina is back at work tomorrow | The "only for now" that nobody ends |
| Reopen three columns, in one read-only view, with a credential in Delfina's name and an end on 2 February | Little exposed, with a name and a date | 12 weeks without being able to change those columns; the orders team starts looking after them at 6.40 am |

Severino chooses the third row, reluctantly. Of the 19 columns the spreadsheet read, only three enter the fabric sum. He takes on something he didn't want: if the view fails before dawn, his team is the one that gets up. Delfina rewrites the formulas in December, the worst month, and accepts that the number will go out under the orders team's name. The 7 am email is still hers, with the part no table holds: which supplier runs late and which school always changes its mind.

::: exercicio Write the notice that reaches people you don't know
You are about to close direct access and suspect there are readers who aren't on your list. Write the notice, in up to five sentences, and say where you will send it.
:::
::: solucao
One version: "On 2 February, the orders tables will stop accepting direct reads. If you have a spreadsheet, dashboard or routine that shows orders, this probably means you, even if you have never spoken to us. Reply with the name of the file and the decision that depends on it, and we'll build the query before the date. On 12 January, from 9 to 11 am, we'll close for two hours, to see what stops. After the closure, anyone who tries to read gets an **error with this text**, and never an empty list."

**Where to send it:** to the addresses that the database's access log has shown in the last four weeks, to the heads of each area and to the technical channel, in that order.

**Marking, from 0 to 5.** Describes the reader by their situation, and not by the table's name (1). Offers the new door before closing the old one (1). Rehearses the cut (1). Makes sure the failure makes a noise (1). Looks for readers in the log, and not only among those already on the channel (1).
:::

**One step up.** A principal reads the access log before the plan and treats every hidden reader as a request that someone turned down. Bertolina read the 7 am email for three years and praised its speed, without asking where it came from. She also approved the border without asking who was on the other side. And the "out of scope" of two years ago answered to a target she had written: the orders team was measured by sales features. Serving purchasing didn't count.

## Separating in stages that have a way back
GitLab divided the change into seven phases, and in six of them going back was trivial [@gitlab2022a]. The idea serves any size. The table adapts the phases to a small team.

| Stage | What changes | How it goes back |
|---|---|---|
| 1. Note | The checker lists the crossings | Switch the checker off |
| 2. Empty | The code stops crossing | Revert the code |
| 3. Pretend | Two connections, both to the same database | Point to one only |
| 4. Lock | Each connection with its own permission | Give the permission back |
| 5. Read from the new one | Reads go to a replica | Bring the reads back |
| 6. Switch | Writes go to the new database | Only with rehearsal: here the way back costs |

Stage 3 is the most ingenious. The program behaves as if there were already two databases, and nothing has yet changed place. Every defect that appears there appears cheaply. And the table shows where a team may stop: those who only wanted the border finish at 4. The switch with the system live is the subject of [aula:migrarbanco].

## Checking the copy without stopping anything
Events get lost, and code has defects. The copy that nobody compares with the source will drift, and the first news will come from a customer. GitLab's checker goes through in batches, compares and schedules repairs [@gitlab2022a]. This is the same design, in miniature.

```python rodar
owner = {i: "yearly" if i % 3 else "single" for i in range(1, 21)}
copy = dict(owner)
copy[6] = "yearly"
del copy[14]
copy[99] = "single"
BATCH = 5


def sweep(owner, copy):
    codes = sorted(owner.keys() | copy.keys())
    for i in range(0, len(codes), BATCH):
        for c in codes[i : i + BATCH]:
            if c not in copy:
                yield i // BATCH + 1, c, "missing from the copy"
            elif c not in owner:
                yield i // BATCH + 1, c, "left over in the copy"
            elif owner[c] != copy[c]:
                yield i // BATCH + 1, c, "different value"


for batch, code, problem in sweep(owner, copy):
    print(f"batch {batch}, person {code}: {problem}")
print("equal totals prove nothing:", len(owner), len(copy))
```

Three different defects, and the last line explains why adding up does not work: the person who is missing and the one left over cancel out, and the totals are equal. Compare record by record, or by a digest of each batch.

How long does a defect stay hidden? With $N$ records and batches of $b$ a minute, one round takes $N/b$ minutes. A defect that arises at any moment waits, on average, half a round. With 20 thousand people and 500 a minute, the round takes 40 minutes, and the average wait is 20.

::: limite The checker's false alarm
The checker also reads two things at different times. If the person changed plan a second ago, it will see a difference that is not a defect. Compare the version, and count as an error only what is still different after the agreed delay. And make the repair from the owner, never from the average of the two.
:::

## Exercises
::: exercicio 1. Which fence is this?
A health centre has three services on the same server. Diary and pharmacy use their own schemas, and both use the same password. Records has its own schema and password. Which services are separated? What do you change first?
:::

::: solucao
Records is protected: whoever lacks its password does not read it. Diary and pharmacy have separate addresses and no fence, because the password is the same. The schema of their own is, there, only an agreement.

First change the password of diary and pharmacy, one for each. Before you remove permissions, record for a few weeks who reads what, so as not to discover the dependency on the day of the stoppage. Health data also calls for a check of who holds the password to the records.
:::

::: exercicio 2. Ask, copy or record
For each case, choose a path and say why: (a) the shop shows the salesperson's name in the list of orders; (b) the bank checks the balance before a withdrawal; (c) the school prints a report from a year ago with the name the class had then; (d) the board wants the average sales by region over the last five years.
:::

::: solucao
(a) Copy: a name that is minutes late changes no decision, and the list should not go down because of the register. (b) Ask, and more: the check and the debit need to be a single operation at the owner of the balance. Asking for the balance and then requesting the debit repeats the check that does not hold. (c) Record: the report is the portrait of a decision, with that year's name. (d) Data platform.

If you answered "copy" in (c), think about what happens when the class changes its name and the copy, correctly, updates itself.
:::

::: exercicio 3. The second check
A team proposes: "trips checks that the person exists, saves the trip and checks again; if they have gone, it deletes the trip". Does this guarantee that there are no orphans? Use the theorem.
:::

::: solucao
No. The deletion may arrive after the second check, and the trip is left an orphan. The proposal narrows the window and does not close it. Is it worth it? It doubles the calls to the owner and still demands the clean-up. With the clean-up in place, not even the first check is needed for integrity. It is still useful for giving a good answer to somebody who typed the wrong code.
:::

::: exercicio 4. Sharing out the limit
The limit is 50 pounds, shared as 30 for billing and 20 for trips. A person owes 5 in billing and 18 in trips and starts a ride that will cost 6. What happens? Propose a better division for somebody who uses the bicycle a lot and the rest little, and say what it risks.
:::

::: solucao
Trips works out $18 + 6 = 24 > 20$ and refuses. The total would be $5 + 24 = 29$, well below 50. It is the price of independence: unnecessary refusals.

With 10 and 40, the ride is accepted. The risk changes side: an entry of 12 in billing is now refused. One way out is to start one way and let the services transfer slack to each other when one's part goes above 80%. The transfer needs to be arranged so that the slack leaves one **before** it enters the other. In the opposite order, for an instant the sum of the limits goes above 50.
:::

::: exercicio 5. Critical reading
An article on the internet says: "GitLab separated its database and became five times faster, so let us do the same". GitLab's text speaks of reducing by at least a factor of five the average duration of the queries of one pool of asynchronous connections [@gitlab2022b]. What is wrong with the sentence?
:::

::: solucao
**The target.** The number is about a set of queries from background jobs, and not about the product.

**The cause.** The text itself explains that the improvement came when they raised the connection limit, because the new headroom allowed it. Before, those connections were held back so as not to bring the database down.

**The situation.** GitLab was approaching the limit of a very large machine. Those who use 10% of a medium one do not have the same headroom to gain.

**What to say:** "the account shows that separating by load works when load is the problem. What is our write load by group of tables?".
:::

::: exercicio 6. The database that went back in time
The customers service was restored to 02:00. It is now 10:00. The highest plan version that customers knows for person 9 is 3. Trips has version 5 of it. The person opens the app and changes plan. What happens if customers issues version 4? Propose a way out.
:::

::: solucao
Trips receives version 4, compares it with the 5 it already has and discards it as old. The true change disappears, and no error shows up.

Two defensible ways out. **Recover before opening:** customers asks its neighbours for the highest version each has seen and receives back the changes from 02:00 to 10:00. **Jump ahead:** on restoring, customers adds a large leap to the versions, such as 1,000, so that the next one is higher than any already issued. The leap avoids the discarding and does not recover the lost changes; you need to do both, or tell the people affected.
:::

::: exercicio 7. Qualifying question: the delivery cooperative
The fictional cooperative Boa Rota has a single application and a 400 GB database. The board wants four services in six months: members, deliveries, payments and reviews. A measurement shows: 71% of the writes belong to deliveries; there are 38 queries that join deliveries and members, 24 that join deliveries and payments and 2 that involve reviews. The rule "nobody is paid for a disputed delivery" is checked in one transaction that writes to deliveries and payments. A member who leaves has their data deleted today by a cascading foreign key. There are 7 people in the team. There were two stoppages in the year, both because of report queries. Write the recommendation in two pages, with what would change your mind.
:::

::: solucao
**One defensible answer: take the reports out of the database, create virtual borders and physically separate only reviews, if there is a reason.**

*What hurt.* Both stoppages came from reports. A read replica or the data platform solves the pain without creating any service. It is the first month.

*Virtual borders.* Four schemas, with credentials and a checker that refuses new crossings. The 64 crossings become a list of work. That is months 2 to 4.

*Deliveries and payments stay together.* There are 24 queries and a rule that needs a transaction. Separating them would mean redoing that rule with several steps and compensation, in exchange for a benefit that the measurement does not show.

*Reviews.* Two crossings only. It is the natural candidate for learning, if somebody needs to publish reviews at another pace.

*The member who leaves.* Even with schemas on the same server, the key between them still works, and should stay. If one day there are separate servers, replace the cascade with noted deletions and a clean-up, with a written deadline, because it is personal data.

*Seven people, four services.* Each service asks for on-call cover, monitoring and releases. The sum is in [aula:micro].

*What would change my mind.* If the writes of deliveries are close to the limit of the machine, they are the right cut, as at GitLab, and the rule about disputed payments will have to be redesigned. If the cooperative is going to split the team in two, with calendars of their own, the border between them becomes worth more.

**Marking criteria.** Link the remedy to the measured pain (2 points). Deal with the transaction between deliveries and payments (2). Deal with the deletion of the member (2). Use the crossings to choose the cut (2). A condition for change that can be checked (1). A plan that fits seven people (1). Defending the four services is possible, provided the answer explains who guarantees the payment rule and what happens in the interval.
:::

## A small, viable research project
**Question.** What share of the reads of a copy happens right after a write by the same person?

**Why it is worth it.** The first program showed that the error depends almost entirely on this share. In this search we did not find a measure of it in company systems.

**Method.** In a service with a copy, record for four weeks the time of each write at the owner and of each read at the copy, by person, with the code replaced by a meaningless number. Work out the distance between each read and the last write by the same person. Compare it with what you would expect if the two were independent.

**Threats to validity.** The screen itself may cause the read, by reloading after saving: separate reads made by the person from those made by the program. A single service does not represent others. Peak hours bring reads and writes closer without one causing the other: compare within the same hour.

**What would change a decision.** If the share is below 1%, the ordinary copy will do. If it goes above 10%, carry the version in the request.

# lembrar
## What is firm and what is still argued over
| Statement | What kind of support exists |
|---|---|
| Adding references is safe without talking; deleting is not | Proof, here and in Bailis and colleagues |
| Two services that do not talk cannot guarantee a shared limit | Proof |
| Rules checked in code let violations through under extreme load | Measured in one development framework |
| Links between services are usually left with no guarantee | Seen in nine open applications |
| Separating a large database relieves the load | Accounts by two companies, with their own measurement |
| Organising into modules first reduces incidents | One account by one company |
| A database per service makes teams faster | We found no measure that isolates this effect |

The last row is the pattern's most repeated promise. It may be true. Teams that separate the database change many other things at the same time, and none of the studies we read managed to separate one from the other.

## The debate: should the database help?
Today, those who separate the data rebuild by hand much of what the database used to do. There are three answers to this.

**Change the databases.** Laigner and colleagues conclude that programming practices are not enough on their own. They ask for a data system that knows the services and allows the links between them to be **declared**, so that somebody guarantees them [@laigner2021, p. 1, 11]. The same group created a benchmark, with a virtual marketplace, to measure what it costs to meet those guarantees on current platforms [@laigner2024].

The thesis of one of the authors takes the idea as far as a prototype. In it, each service keeps its own data, and the database sees the events that pass between them, which allows it to guarantee the transactions [@laigner2025, p. ii-iii]. It is a research system. It answers an old question, whether those who work with events are condemned to eventual consistency, with a "not necessarily".

**Change the border.** The engineers at Carbon Health propose well-separated modules inside a single program, and services only afterwards [@eldenk2025, p. 4]. The foreign key still holds, and the discipline comes from the code. The path is in [aula:modular].

**Change the expectation.** Helland accepts that each service lives in its own time and asks the design to speak of it openly. A shop that accepts yesterday's price for a few minutes after midnight does not have a defect. It has a rule [@helland2005, p. 4].

The three do not exclude each other. For a team deciding today, the second and the third are within reach. The first depends on products that are still being tested.

There is a middle ground under study. Pedro Pereira and António Rito Silva, of the University of Lisbon, tested in a simulator a guarantee stronger than the usual one: whoever reads from several services receives a set of versions that agree with each other. In a system with many business rules, they report that the code became less complex [@pereira2022]. And in Laigner's benchmark, copying while respecting cause and effect cost little more than copying any old way, in the configuration they measured [@laigner2024, p. 13]. These are prototypes on laboratory machines. Even so, they weaken the argument that looking after order is too expensive.

## Open problems
**How do you declare a link between services and know that it has been broken?** Laigner and colleagues list this among the missing features [@laigner2021, p. 11]. *How to investigate:* write the links in a file, generate the clean-up and the checker from it and measure how long each violation lasts. *Threat:* only the links that somebody remembered to write are measured.

**What does the consistency you give up cost?** The benchmark measures the speed of guaranteeing [@laigner2024]. The other side is missing: what it costs, in support and refunds, **not** to guarantee. *How to investigate:* link support tickets to the differences that the checker finds. *Threat:* many people who are harmed do not complain.

**When should you join again?** In this search we did not find a tested criterion for undoing a separation. *How to investigate:* in companies that went back, compare the crossings per day before and after. *Threat:* we know only those who told us they went back.

## Five questions for an architecture review
1. For each table, who can say that a value is wrong?
2. Which credential does each service use, and what else does it open?
3. Which decision uses each copy, and how much delay can that decision bear?
4. When the owner deletes a record, who finds out, and how soon?
5. Which rule needs data from two owners, and what happens when it fails?

The fourth is the one that most often silences a room. If nobody knows, start with it: ask for a count of orphans. The number is worth more than the discussion.

## What would make this lesson change its advice
If ordinary databases came to guarantee links between separate servers at a low cost, half of "Line by line" would become history. If a study with several teams showed that the border by schema does not hold in practice, I would recommend going straight to a separate server. And if most of the reads of copies happened far from the writes, the care with the version in the request would be excessive.

## Take this with you
- **The owner is whoever changes, defines and deletes.** If one of the three is missing, the data has no owner.
- **The fence begins with permission.** The server comes later, if one side weighs on the other.
- **The delay chooses whoever has recently acted.** Measure that person, and not the average.
- **Ask, copy or record** is a choice per decision.
- **Whoever deletes needs to give notice.** Adding is safe without talking; deleting is not.
- **Every copy has a card and a checker.**
