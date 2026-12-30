# ideia
## Three clocks that do not tick together
A change to a table looks like an instant: the command runs and the table is different. In practice there are three clocks, and each one moves at its own pace.

1. **The schema** changes when the command ends. It is a jump.
2. **The program** changes little by little, one machine at a time, and sometimes goes back.
3. **The data** changes row by row, as someone writes or a process fills it in.

Whoever writes "add the column and release the new version" describes a world in which the three tick together. Expand, migrate and contract is the method for working in the world where they do not.

::: definicao Compatible
A schema $S$ is **compatible** with a version $v$ of the program when every command that $v$ sends works in $S$ and means what $v$ expects. Two versions $u$ and $v$ **coexist** in $S$ when $S$ is compatible with both and everything one of them writes is read correctly by the other.
:::

The definition has two halves, and the second is the forgotten one. "Works" is about errors: the column exists, the type accepts, the command runs. "Is read correctly" is about silence: nothing fails, and the old version shows a value that no longer holds. The first half shows up in the alarm. The second shows up in someone's electricity bill.

**To expand** is to move to a schema compatible with the old version and the next one. **To migrate** is to change versions and fill in data without leaving that compatibility. **To contract** is to move to a schema that only the new version understands, once nobody old is left.

## What changes when there is data
The lesson [aula:paralela] studied the three phases for functions and interfaces, with a proof that the period of coexistence cannot be avoided. All of that still holds. A table adds three problems that a function does not have.

**There is a past.** A new function starts empty. A new column starts empty next to ten years of rows. Someone has to fill it in, with the service live, without running over those who write at the same time.

**There is a single copy.** Two versions of a function can live on separate machines. The two versions of the program use the same database. What one spoils, the other reads.

**The command itself occupies the table.** Replacing a function makes nobody wait. Changing a table asks for a lock, and a lock requested at the wrong moment stops the whole system. One company was down for 24 minutes because of a table that received less than 0.2% of the traffic of its busiest one [@pulumi2023]. The part "Watch it run" shows how this happens, in a database that fits in a file on your machine.

## Where it came from
**2000, telephony.** Mikael Ronström needed to change the schema of a telecom database that could stop neither for reads nor for writes. He proposed using triggers so that the old schema and the new one worked at the same time, blocking no transaction, and noted that there was hardly anything like it in products or in papers [@ronstrom2000]. It is the grandfather of the code you ran in the first pass.

**2003 and 2006, agile methods.** Pramod Sadalage and Martin Fowler described the **transition phase**: a period in which the database accepts both the old and the new way of access, so that older systems can move at their own pace [@sadalage2016, section on the transition phase]. The book by Scott Ambler and Sadalage turned this into a catalogue. The idea from there that helps most here is the distinction between an ordinary change and a **destructive** one. Adding a column usually bothers nobody. Forbidding empty values is already destructive, because some old program may be writing them [@sadalage2016, section on destructive changes].

**2013, databases spread around the world.** Ian Rae and colleagues, at Google, changed the schema of a database used by hundreds of servers that did not know about each other. They gave the problem a formal model and proved that the sequence of steps was right. While building the model, they found two subtle defects in the system that was already in production [@rae2013, p. 1048]. The part "Line by line" redoes their analysis in 40 lines of Python.

**In Brazil**, Helves Domingues, at the University of São Paulo, started from Ambler's transition phase and went after the trigger: synchronous copying interferes with the normal working of applications. He proposed keeping both schemas up to date **asynchronously** and compared the two solutions in the laboratory [@domingues2011]. At the same university, Márcia Domingues designed a process in which each refactoring of the database is carried out in a controlled way, knowing its effect on performance [@domingues2014].

The story has a thread: at each stage, stopping became more expensive and coexistence became longer.

## When not to use it
Three phases cost weeks, and there are cases where they are not worth it.

- **The table is small and a stop is accepted.** A bakery that closes at eight can change the column at nine. Rehearse, take the backup and change it.
- **A single program uses the table and it runs on a single machine.** There are no two versions live. There is a stop of a few seconds.
- **The change only adds and nobody depends on it.** An optional column, which no old version notices, is already the whole expansion.

The question that decides is: *is there any instant when two versions of the program, or two programs, use this table?* If the answer is "I do not know", it is yes.

## Neighbours that share the subject
**When a way back exists**, as a function and its inverse, is proved in [aula:reversivel]. Here we use the result. **Versioning the commands** in numbered files belongs to [aula:migracao]. **Moving from one database to another** belongs to [aula:migrarbanco]. **Two systems that write into each other** belongs to [aula:bidirecional]; in this lesson the two columns live in the same database and in the same transaction, and that changes everything. **Who owns the table** is in [aula:modular], and what happens when many systems share one is in [aula:bancocomum] and [aula:soa].

# imagine
The two signs get the essential right: for a while both names hold, and the old sign comes down only when the old letters stop.

The image hides three things.

**The sign receives no reply.** The postman only reads. The old program reads *and writes*. It is as if, during the change, some people still wrote the old address on new documents. While that happens, someone has to translate every document that arrives.

**The wall is not closed off.** Hanging a sign does not close the street. A command in the database may close it, for a second or for three hours, and whoever plans seldom knows which of the two until they measure.

**Those who live in the street know when the letters stopped.** In a database, the reader of the old column may be a report that runs once a year. The absence of letters in October says nothing about the return due in March.

# preveja
## Five hunches that tend to fail
**"Adding a column never breaks anyone."** Almost never. Run this.

```python rodar falha
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bill (id INT, amount TEXT)")
db.execute("INSERT INTO bill VALUES (1, '10.50')")
print("before:", db.execute("SELECT * FROM bill").fetchall())
db.execute("ALTER TABLE bill ADD COLUMN pence INTEGER")
print("after:", db.execute("SELECT * FROM bill").fetchall())
db.execute("INSERT INTO bill VALUES (2, '7.25')")
```

The old program wrote without naming the columns. With three columns in the table, two values no longer fit. The other symptom is quieter: the second line of the output has one more field, and a program that reads "the last column" starts reading something else. **Expanding is harmless only to those who name what they use.** Before the first phase, look for `SELECT *` and for `INSERT` without a list of columns.

**"I tested it on the copy and it took less than a second."** Willie Silva tells, in a dissertation at the Federal University of Rio Grande do Norte, an example based on the Brazilian system he studied. The team added a column with a default value. In the development environment, less than a second. In production, the application stopped answering, and the command was still running almost three hours later, when they gave up. The real table was much larger, and the database locked all of it while filling in each row [@silva2023esquema, p. 11-12]. The time of a command that rewrites the table grows with the table. The test measured the wrong table.

**"We have made this change before and it was quick."** At Honeycomb, a change to a list of permitted values forced the database to rewrite the whole table, locked a shared database and used up its connections. Two earlier changes **to the same field** had caused nothing, and this very change had gone through without trouble on smaller databases [@honeycomb2024]. Adding an item at the end of the list and touching its middle are the same command, with different costs.

**"The table is little used, the risk is low."** That was Pulumi's classification before the 24 minutes of outage. The table received less than 0.2% of the traffic of the busiest one. The writes blocked on it took up, one by one, all the connections to the database, and the rest had none left [@pulumi2023]. **The risk of a lock is not proportional to how much the table is used.** It is proportional to what ends up waiting behind it.

**"The database says this operation does not block."** It says so for that version. Michael de Jong, Arie van Deursen and Anthony Cleve tested 19 changes on three versions of PostgreSQL and three of MySQL, with 50 million rows and six processes querying without pause. In PostgreSQL, 14 did not block in version 9.3, 13 in 9.4 and 14 in 9.5. **A newer version was worse**: renaming an index stopped being free in 9.4 and became free again in 9.5 [@dejong2017, p. 3-4]. The right answer comes with a version number.

## Advice that aged, inside a good piece of research
The last hunch has an example worth keeping. Silva measured, in PostgreSQL 9.6, the worst response time while the change ran on a table of 1 million rows. Adding a column with a default value made a read wait 14.6 seconds. Split into steps (empty column, then the default, then a backfill in batches), the wait fell to 0.9 seconds [@silva2023esquema, p. 32 and 58].

The measurement is right. The advice, for those on a current version, has changed. The PostgreSQL 19 documentation says that a new column with a default value **that does not vary from row to row** is settled in the metadata, without rewriting the table, and so it is very fast even on large tables. If the default changes at each row, like the time on the clock, the whole table is rewritten [@pgalter19, notes]. For the common case, the three steps became unnecessary. For the case of the clock, they still hold.

The same research leaves a lesson that does not age: it shows *how to measure*. A process repeats reads and writes while the change runs, and records the worst time. Do that on your database, on your version, with your volume.

# rodar
## Who coexists with whom: the database answers
The first pass used a trigger to keep the two columns up to date. There is another road: each version of the program writes what is needed. How many versions does it take to go from the column `amount` to the column `pence` with no trigger at all?

Describe each version by two lists: what it **writes** and what it **reads**.

| Version | Writes | Reads |
|---|---|---|
| v1 | `amount` | `amount` |
| v2 | both | `amount` |
| v3 | both | `pence` |
| v4 | `pence` | `pence` |

The following program puts two versions on the same row. One writes, the other writes, the first writes again, and after each write both read. If either reads a stale value, they do not coexist.

```python rodar
import sqlite3
from itertools import combinations

VERSIONS = {
    "v1": ("amount", "amount"),
    "v2": ("amount pence", "amount"),
    "v3": ("amount pence", "pence"),
    "v4": ("pence", "pence"),
}


def write(db, version, pence):
    for field in VERSIONS[version][0].split():
        pounds = f"{pence // 100}.{pence % 100:02}"
        new = pounds if field == "amount" else pence
        db.execute(f"UPDATE bill SET {field} = ?", (new,))


def read(db, version):
    field = VERSIONS[version][1]
    data = db.execute(f"SELECT {field} FROM bill").fetchone()[0]
    return round(float(data) * 100) if field == "amount" else data


def coexist(a, b):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE bill (amount TEXT, pence INT)")
    db.execute("INSERT INTO bill VALUES ('1.00', 100)")
    for value, who in ((725, a), (990, b), (310, a)):
        write(db, who, value)
        if read(db, a) != value or read(db, b) != value:
            return False
    return True


for a, b in combinations(VERSIONS, 2):
    print(a, "with", b, "->", "yes" if coexist(a, b) else "NO")
```

Only neighbours coexist. So the road has to pass through all of them: v1, v2, v3, v4. **That means three releases of the program, and the backfill has to fit between the second and the third**, because v3 also reads `pence` in the old rows. Skipping a stage raises no error. It puts an old value on the screen.

```svg alt="Four steps rising from left to right, from v1 to v4, with what each version writes and reads; a dashed line between v2 and v3 marks the backfill" legenda="Climb one step at a time. Only neighbouring versions can be live together. The past has to be filled in before you cross the dashed line."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="8" y="168" width="93" height="38" rx="4" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="54" y="189" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">v1</text><rect x="105" y="134" width="93" height="72" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="155" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">v2</text><rect x="202" y="100" width="93" height="106" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="248" y="121" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">v3</text><rect x="299" y="66" width="93" height="140" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="345" y="87" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">v4</text><text x="54" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">writes: old</text><text x="54" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">reads: old</text><text x="151" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">writes: both</text><text x="151" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">reads: old</text><text x="248" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">writes: both</text><text x="248" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">reads: new</text><text x="345" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">writes: new</text><text x="345" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">reads: new</text><path d="M202 206V24" stroke="#f472b6" stroke-width="2" stroke-dasharray="6 5"/><text x="196" y="40" font-size="15" text-anchor="end" fill="#f472b6">backfill here</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M54 158L151 124L248 90L345 56"/></circle></svg>
```

The staircase has a good property. As each pair of neighbours coexists, going back one step is also safe. If v3 fails, release v2 again: it reads `amount`, which v3 went on writing. That way back disappears in v4, which stops writing `amount`. **The last safe step is v3**, and it is there that you wait. Waiting costs one extra write per bill. It buys the only cheap way back there is.

## Can we save a version?
Many people try to merge v2 and v3 into a single "clever" one: it writes both columns and, on reading, uses whichever is filled in. With inserts, it works. With updates it does not, and this can be proved.

::: teorema The same version cannot serve both sides
Suppose that v1 knows only `amount`, that v4 knows only `pence`, that rows can be updated and that there is no trigger, no date of writing and no other information in the row. Then no version X, with fixed behaviour, coexists with v1 and also with v4.
:::

::: demonstracao
For v1 and v4 to read what X writes, X has to write both columns. Take a row in which X wrote 100 pence: it holds $(100, 100)$, with the text already translated into pence.

First story: v1 updates the bill to 200. The row becomes $(200, 100)$, and the right value is 200.

Second story: X writes 200, and the row becomes $(200, 200)$. Then v4 updates it to 100. The row becomes $(200, 100)$, and the right value is 100.

Both stories end in the same row. X reads the same thing and, with fixed behaviour, answers the same number. In one of the two, it is wrong.
:::

The theorem says what is missing: **information about who wrote last**. There are three ways to supply it. A trigger that corrects the other column on the spot, so that the row $(200, 100)$ never comes to exist. A column with the date of each update, which v1 will not fill in. Or two versions, where the position on the staircase answers the question: while v1 is live, `amount` holds; afterwards, `pence` does. A setting that you switch without a release acts as two versions, and it has to be switched on every machine before v4 appears.

## The complete trigger, with the part that was missing
The first pass left a warning: updates still have to be covered, taking care that one trigger does not set off the other without end. Here is the complete version, with four triggers.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE bill (id INTEGER PRIMARY KEY, amount TEXT);
INSERT INTO bill VALUES (1, '10.50'), (2, '7.25');
ALTER TABLE bill ADD COLUMN pence INTEGER;

CREATE TRIGGER fwd_i AFTER INSERT ON bill
WHEN NEW.pence IS NULL BEGIN
  UPDATE bill SET pence = CAST(ROUND(NEW.amount * 100) AS INT)
  WHERE id = NEW.id; END;
CREATE TRIGGER back_i AFTER INSERT ON bill
WHEN NEW.amount IS NULL BEGIN
  UPDATE bill SET amount = printf('%.2f', NEW.pence / 100.0)
  WHERE id = NEW.id; END;
CREATE TRIGGER fwd_u AFTER UPDATE OF amount ON bill
WHEN NEW.pence IS NOT CAST(ROUND(NEW.amount * 100) AS INT)
BEGIN
  UPDATE bill SET pence = CAST(ROUND(NEW.amount * 100) AS INT)
  WHERE id = NEW.id; END;
CREATE TRIGGER back_u AFTER UPDATE OF pence ON bill
WHEN NEW.pence IS NOT CAST(ROUND(NEW.amount * 100) AS INT)
BEGIN
  UPDATE bill SET amount = printf('%.2f', NEW.pence / 100.0)
  WHERE id = NEW.id; END;
""")
look = "SELECT id, amount, pence FROM bill ORDER BY id"
db.execute("INSERT INTO bill (id, amount) VALUES (3, '4.00')")
db.execute("INSERT INTO bill (id, pence) VALUES (4, 1990)")
db.execute("UPDATE bill SET amount = '8.00' WHERE id = 3")
db.execute("UPDATE bill SET pence = 2500 WHERE id = 4")
print("before the backfill:", db.execute(look).fetchall()[:2])
db.execute("UPDATE bill SET amount = amount WHERE pence IS NULL")
for row in db.execute(look):
    print(row)
```

The key is in the `WHEN` of the last two: the trigger acts only if the columns **disagree**. When `fwd_u` corrects `pence`, that update wakes `back_u`, which sees the columns in agreement and does nothing. The cycle dies at the first step. By default, SQLite already prevents a trigger from firing itself; do not depend on that, because other databases do it differently.

The backfill became a curious line: `SET amount = amount`. It changes nothing and wakes the trigger, which works out `pence` with **the same rule** used for new writes. There is one rule only, in one place only.

With the four triggers, v1 and v4 coexist directly. The staircase disappears, and one release is enough. The price moved: the business rule lives inside the database, where few people on the team look, and every write pays for it.

::: limite What these triggers do not solve
A command that inserts both columns with different values goes through uncorrected. One that updates both at the same time, with values that disagree, lets `amount` win. The conversion assumes two decimal places; `'10.505'` would be rounded, and the way forward would lose information. That is why the check, further on, is not optional.
:::

## The queue that stops the system, in a file on your machine
Now the lock. The experiment uses three connections to the same file: a long report, the change and the till, which only wants to read. The waiting time is set to zero, so that each block appears as an error instead of a delay.

```python rodar
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory


def attempt(who, link, command):
    try:
        link.execute(command).fetchall()
        print(f"{who}: went through")
    except sqlite3.OperationalError as error:
        print(f"{who}: {error}")


with TemporaryDirectory() as folder:
    file = Path(folder) / "power.db"
    connect = lambda: sqlite3.connect(file, timeout=0, isolation_level=None)
    report, change, till = connect(), connect(), connect()
    change.execute("CREATE TABLE bill (amount TEXT)")
    change.execute("INSERT INTO bill VALUES ('10.50'), ('7.25')")

    report.execute("BEGIN")
    report.execute("SELECT * FROM bill").fetchone()
    attempt("1 till reads", till, "SELECT * FROM bill")
    change.execute("BEGIN")
    attempt("2 change prepares", change, "ALTER TABLE bill ADD COLUMN pence INTEGER")
    attempt("3 change commits", change, "COMMIT")
    attempt("4 till reads", till, "SELECT * FROM bill")
    attempt("5 change gives up", change, "ROLLBACK")
    attempt("6 till reads", till, "SELECT * FROM bill")
    report.execute("COMMIT")
    attempt("7 change again", change, "ALTER TABLE bill ADD COLUMN pence INTEGER")
    for link in (report, change, till):
        link.close()
```

Read steps 1 and 4. It is the same command, from the same till. At step 1 it went through, with the report open. At step 4, with the same report open, it was turned away. **What turned it away was a change that had not even started.**

What happened is in the SQLite documentation. Whoever wants to write first asks for a warning lock, called `PENDING`. Readers who were already there continue; no **new** reader comes in [@sqlitelock]. The rule exists so that the write does not wait for ever. While the report does not finish, the change does not pass, and nobody passes it.

PostgreSQL has the same behaviour under other names. Most forms of `ALTER TABLE` ask for the strongest lock, which conflicts with all the others, even with that of someone who only reads [@pgalter19; @pglock19]. If a report is reading, the change goes into the queue. Whoever arrives later and conflicts with it goes in behind. GoCardless, a payments company, found this out with about 15 seconds of downtime: a command that took milliseconds got stuck behind a long read, and all the queries to the table piled up behind it [@gocardless2024].

```svg alt="Timeline with the report reading, the change waiting behind it and the till blocked behind the change; before the lock was requested, the till got through" legenda="The blue report was not in the till's way: before the yellow line, the green read went through. Once the change joined the queue, whoever arrives stops behind it. The solid yellow block is the command itself, which is very short."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="60" font-size="15" text-anchor="start" fill="#e6edf3">report</text><rect x="112" y="40" width="218" height="30" rx="5" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="221.0" y="60" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">reading for a long time</text><text x="12" y="104" font-size="15" text-anchor="start" fill="#e6edf3">change</text><rect x="170" y="84" width="160" height="30" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="250.0" y="104" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">waiting for the lock</text><rect x="334" y="84" width="16" height="30" rx="3" fill="#facc15"/><text x="12" y="148" font-size="15" text-anchor="start" fill="#e6edf3">till</text><rect x="206" y="128" width="144" height="30" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="278.0" y="148" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">blocked</text><text x="12" y="192" font-size="15" text-anchor="start" fill="#e6edf3">till</text><rect x="118" y="172" width="40" height="30" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="138.0" y="192" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">ok</text><path d="M112 218H384" stroke="#94a3b8" stroke-width="2"/><path d="M384 218l-8 -5v10z" fill="#94a3b8"/><text x="248" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">time</text><path d="M170 72V212" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#facc15">yellow line: the change asks for the lock</text></svg>
```

The repair is in step 5: **give up**. If the change does not get the lock in a short time, it lets go of its place, and the till gets through again. In PostgreSQL that is one line before the command.

```sql
SET lock_timeout = '2s';
ALTER TABLE bill ADD COLUMN pence bigint;
```

This block is for reading and does not run here. The setting aborts any command that waits longer than that for a lock, and the manual advises against fixing it for the whole server, because it would affect every session [@pgconf19]. If it fails, wait and try again.

## What it costs to have no limit
A small sum shows the difference. Forty queries a second reach the table, there are 100 connections in all and a report still has 90 seconds to go.

```python rodar
def queue(report, per_second, links, limit=None):
    wait = min(report, limit or report)
    stuck = round(per_second * wait)
    runs_out = links / per_second
    all_gone = runs_out < wait
    return wait, stuck, runs_out if all_gone else None


print("limit  change waits  requests queued  connections run out")
for limit in (None, 10, 2, 0.5):
    wait, stuck, end = queue(90, 40, 100, limit)
    end = f"in {end:.1f} s" if end else "no"
    print(f"{limit or 'none':>5} {wait:>11} s {stuck:>16} {end:>20}")
```

With no limit, 3,600 requests join the queue. Well before that, in 2.5 seconds, the connections run out, and the screens that do not even use this table stop too. A limit of 10 seconds, which seems prudent, comes to the same. **The limit has to be shorter than the time the connections can hold out**: connections divided by arrivals per second.

::: teorema The cost of trying several times
Suppose that, at each attempt, the chance of a long read being in front is $u < 1$, independently of the earlier ones. Requests arrive at $\lambda$ per second and the limit is $\tau$. Then the expected number of attempts is $1/(1-u)$, and the expected number of requests that wait because of failed attempts is $\lambda\tau\,u/(1-u)$.
:::

::: demonstracao
The number of failures before the first success has a geometric distribution, with mean $u/(1-u)$; adding the success, there are $1/(1-u)$ attempts. Each failure holds the queue for $\tau$ seconds and reaches $\lambda\tau$ requests. The product of the means gives the result, because $\lambda\tau$ is fixed.
:::

With the table busy half of the time, a limit of 2 seconds and 40 requests a second, there are 2 attempts on average and 80 requests that wait up to 2 seconds. Against 3,600 stuck and the system down, it is a trade you make without thinking. If $u$ is close to 1, because some report is always running, the limit alone does not solve it: change the hour, or take the report elsewhere.

## Three phases or one stop: the sum
The method costs something. It is worth comparing it with the honest alternative, which is to give notice, stop for a few minutes and change everything.

Call $H$ the extra hours of work that the three phases demand: additional releases, triggers, checks, the task of contracting. Call $m$ the minutes of planned downtime and $k$ the loss per minute stopped. There is also the chance $q$ that the single change goes wrong, and in that case $M$ minutes until the backup is restored. With the cost of an hour at $c$, the three phases pay off when

$$ cH < k\,(m + qM). $$

The term that nearly always decides is $qM$, and it is the one missing from meetings. The **planned** stop is short. The **possible** stop is as long as a restore.

Two cases with invented numbers. A neighbourhood library: the stop costs almost nothing, 20 minutes at nine in the evening, and a restore takes an hour. The three phases would ask for 40 hours from someone who works alone at the desk. Stop and change it. A cooperative with 300,000 accounts: the change rewrites the table in 50 minutes, there is a 5% chance of it going wrong, and a restore takes 9 hours. The right-hand side is $k(50 + 0.05 \times 540) = 77k$. If each minute stopped costs 400 pounds in support and penalties, that is 30,800 pounds; 40 hours at 200 pounds are 8,000. Use the phases.

The formula leaves out two things that weigh on the same side. Those who use the service at night do not appear in $k$. And the learning: a team that goes through the three phases on a small change knows how to do it when the large one arrives.

# linhas
## Four states, and why none of them can be skipped
Line 5 of the program adds the column in one go: it did not exist and now exists for everyone. Rae and colleagues showed that, with servers on different versions of the schema, this jump can corrupt the database. Their example uses an index, the structure that speeds up searches and has to hold one entry for each row.

Two servers use the same table. The new server already knows about the index. The old one does not. The new one inserts a row and its entry in the index. The old one deletes the row and, not knowing about the index, leaves the entry there. The index now points to a row that does not exist [@rae2013, p. 1046].

The way out is two intermediate states.

- **Delete only:** the server removes old entries and creates no new ones.
- **Write only:** the server creates and removes entries, but nobody consults the index yet.

The program tests every pair of states. In each pair, two servers make three operations in every possible order. It looks for a leftover entry or, when someone already consults the index, for a missing one.

```python rodar
from itertools import product

STATES = ("absent", "delete only", "write only", "public")


def apply(state, action, table, index):
    if action == "insert":
        table.add(1)
        if state in ("write only", "public"):
            index.add(1)
    else:
        table.discard(1)
        if state != "absent":
            index.discard(1)


def problems(a, b):
    found = set()
    steps = list(product((a, b), ("insert", "delete")))
    for starts_full in (False, True):
        for plan in product(steps, repeat=3):
            table = {1} if starts_full else set()
            full = starts_full and a in ("write only", "public")
            index = {1} if full else set()
            for state, action in plan:
                apply(state, action, table, index)
                if index - table:
                    found.add("left over in the index")
                if "public" in (a, b) and table - index:
                    found.add("missing from the index")
    return sorted(found)


for a, b in product(range(4), repeat=2):
    if a < b:
        hit = problems(STATES[a], STATES[b])
        print(f"{STATES[a]} -> {STATES[b]}:", ", ".join(hit) or "safe")
```

```svg alt="Four boxes in sequence joined by green strokes; dashed red arcs show the three jumps that fail" legenda="The green strokes are the moves that passed the test. The red arcs are the three jumps, and all of them failed."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="5" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="51" y="123" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">absent</text><path d="M98 118h6" stroke="#34d399" stroke-width="3"/><rect x="104" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="150" y="123" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">delete only</text><path d="M197 118h6" stroke="#34d399" stroke-width="3"/><rect x="203" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="249" y="123" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">write only</text><path d="M296 118h6" stroke="#34d399" stroke-width="3"/><rect x="302" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="348" y="123" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">public</text><path d="M49 90C49 50 247 50 247 90" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M148 146C148 190 346 190 346 146" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M49 90C49 14 346 14 346 90" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="20" font-size="15" text-anchor="middle" fill="#fb8b8b">skipping stages corrupts</text><text x="247" y="200" font-size="15" text-anchor="middle" fill="#fb8b8b">missing from the index</text><text x="200" y="228" font-size="15" text-anchor="middle" fill="#34d399">green: safe moves</text></svg>
```

Only three moves are safe, and they are exactly those of the chain: absent, delete only, write only, public. Every pair that skips a stage fails. The test assumes that the index has already been backfilled before the last move, and the paper proves the general case, with any number of operations [@rae2013, p. 1051].

::: teorema The chain protects as long as nobody is two stages behind
Suppose that each move between neighbouring stages is safe when all the servers are in one of the two. If a new step starts only when **nobody is left** in the stage before the current one, the whole sequence is safe.
:::

::: demonstracao
Number the stages. At the start, everyone is in stage 0, and the database is correct. Suppose it is correct when everyone is in stage $i$. Step $i+1$ starts, and while it spreads the servers are in $i$ or $i+1$. That pair is safe, so the database stays correct. The next step starts only when nobody is in $i$; at that moment everyone is in $i+1$. By induction, it holds to the end.

The hypothesis is necessary. If one server stayed in $i$ and another has already moved to $i+2$, the pair is one of those that fail in the output above.
:::

How do you make sure that nobody was left behind, if there is no list of servers? In Google's system, each server has a lease of a few minutes to use the schema it knows. If it cannot renew it, it shuts itself down. A change with no reorganisation of data takes 10 to 20 minutes, almost all of it waiting [@rae2013, p. 1054-1055]. **The time the method takes is the time it takes to be sure.**

Translate that for your team. The `pence` column walks the same chain: it does not exist; it exists and nobody fills it in; it is written and nobody reads it; it is read. And the "lease" is the answer to a question that hardly any runbook asks: *how do we know that the last machine with v1 was switched off?* Put on the list the overnight process, the spare machine and the computer of the person who does the month end.

## Filling in without running anyone over
The backfill is the longest step and the one that causes most surprises. It needs four properties. Rae and colleagues list the first three for their reorganiser [@rae2013, p. 1055].

1. **Resume.** If it falls over halfway, it goes on from where it stopped.
2. **Repeat without harm.** Running it twice comes to the same as running it once.
3. **Respect whoever wrote later.** If someone updated the row, the backfill does not overwrite it.
4. **Let go of the lock between pieces.** A single `UPDATE` over 200 million rows holds all of them until the end.

```python rodar
import sqlite3


def prepare(rows):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE bill (id INTEGER PRIMARY KEY, amount TEXT, pence INTEGER)")
    db.executemany("INSERT INTO bill (amount) VALUES (?)", [(f"{n % 90}.50",) for n in range(rows)])
    db.commit()
    return db


BATCH = """
UPDATE bill SET pence = CAST(ROUND(amount * 100) AS INT)
WHERE id > ? AND id <= ? AND pence IS NULL
"""


def backfill(db, size, last=0, stop_at=None):
    largest = db.execute("SELECT max(id) FROM bill").fetchone()[0]
    batches = 0
    while last < largest and batches != stop_at:
        db.execute(BATCH, (last, last + size))
        db.commit()
        last += size
        batches += 1
    return last, batches


db = prepare(20000)
missing = "SELECT count(*) FROM bill WHERE pence IS NULL"
mark, done = backfill(db, 1000, stop_at=7)
print("fell over at batch", done, "| missing", db.execute(missing).fetchone()[0])
mark, done = backfill(db, 1000, last=mark)
print("resumed,", done, "more batches | missing", db.execute(missing).fetchone()[0])
before = db.total_changes
backfill(db, 1000)
print("ran it all again, rows hit:", db.total_changes - before)
```

The mark `last` gives the first property. The `AND pence IS NULL` gives the second, and the last line confirms it: repeating everything touched nothing. The `commit` at each batch gives the fourth.

The third deserves an experiment of its own, because the mistake is common. Many people backfill with a program that reads the value, works it out outside the database and writes it back. Between the read and the write there is room for a customer.

```python rodar
import sqlite3


def race(guarded):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE bill (id INTEGER PRIMARY KEY, amount TEXT, pence INTEGER)")
    db.execute("INSERT INTO bill VALUES (1, '10.50', NULL)")

    seen = db.execute("SELECT amount FROM bill").fetchone()[0]
    worked_out = round(float(seen) * 100)

    db.execute("UPDATE bill SET amount = '99.00', pence = 9900")

    guard = " AND pence IS NULL" if guarded else ""
    db.execute("UPDATE bill SET pence = ? WHERE id = 1" + guard, (worked_out,))
    final = "SELECT amount, pence FROM bill"
    return db.execute(final).fetchone()


print("without guard:", race(False))
print("with guard:   ", race(True))
```

Without a guard, the 99-pound bill ended up with 1,050 pence. The backfill wrote the result of a value that no longer existed. No error appeared. Google's reorganiser follows the same rule that saved the second line: if the row has changed since the reorganisation began, leave it alone [@rae2013, p. 1055]. The guard on empty values works only if every new write already fills in `pence`. **That is why the trigger, or v2, comes before the backfill, and never after.**

How long does it take? With $N$ rows, batches of $L$, $t$ seconds for each batch and a pause of $p$ between one and the next, the duration is $(N/L)(t+p)$. With 200 million rows, batches of 5,000, 0.2 seconds a batch and a pause of 0.3, that is 20,000 seconds, about five and a half hours. The pause is what leaves room for customers. Lengthen it when the read replicas fall behind or the response time rises.

## Three places to put the copying
Someone has to keep both forms up to date during coexistence. There are three candidates, and the choice between them has divided tool builders for twenty years.

| | In the program | In the trigger | In the change log |
|---|---|---|---|
| How it works | The intermediate version writes both | The database copies in the same transaction | A process reads what the database has already recorded and applies it later |
| Covers those who write from outside? | No | Yes | Yes |
| Both become equal | In the same transaction | In the same transaction | With a delay |
| Can be paused | With a new release | No, not without losing writes | Yes |
| Cost for each write | A little | A little more, and locks on both tables | Almost nothing |

Ronström defended the trigger [@ronstrom2000]. Domingues found in it an interference with normal working and proposed the asynchronous route [@domingues2011]. The team at GitHub reached the same conclusion by another road. Their tool, `gh-ost`, copies the whole table to a ghost table and reads the database's binary log instead of using triggers. The central argument is the **pause**: with a trigger, each customer write forces another one, and there is no way to stop the migration without losing data; by reading the log, the tool suspends its work when the database is under load and resumes later [@ghost, section on decoupling].

The price appears at the end. As the copy is always a little behind, the swap of the tables has to hold writes, apply what is missing and only then exchange the names [@ghostcut]. The trigger pays a little at each write. The log pays everything in one instant.

For *one column* in the same table, with moderate volume, the trigger or the staircase of versions will do. For rewriting an enormous table, the ghost table is worth it. The choice is not a matter of taste: it is between where the guarantee sits and where the cost sits.

## The order of the commands, in PostgreSQL 19
This is one possible order for the cooperative's case. The block is for reading, does not run here, and was written from the manual [@pgalter19; @pgindex19]. Check it on your version.

```sql
-- 1. expand: fast, without rewriting the table
SET lock_timeout = '2s';
ALTER TABLE bill ADD COLUMN pence bigint;

-- 2. triggers (or release v2); then backfill in batches

-- 3. demand the filling, in two stages
ALTER TABLE bill ADD CONSTRAINT pence_full
  CHECK (pence IS NOT NULL) NOT VALID;
ALTER TABLE bill VALIDATE CONSTRAINT pence_full;

-- 4. index without blocking writes; outside a transaction
CREATE INDEX CONCURRENTLY bill_pence ON bill (pence);
```

Step 3 uses an elegant separation. `NOT VALID` makes the rule hold for what comes in **from now on**, without checking the past, and so it does not have to walk through the table holding the strong lock. `VALIDATE` walks through it later, with a weaker lock that lets others read and write [@pgalter19]. It is the same idea as the "write only" state: first secure the future, then put the past right.

Step 4 has a trap. If the creation of the index fails halfway, an invalid index is left behind, which serves no queries and still costs something at each write. The manual says to drop it and try again [@pgindex19, section on building concurrently].

Both steps have a history. In 1992, C. Mohan and Inderpal Narang complained that the databases of the day did not allow a table to be updated while an index on it was being built, and that ever larger tables made this unbearable. They proposed two algorithms that build the index while updates go on, and that resume halfway after a crash [@mohan1992]. More than thirty years later, resuming halfway and living with those who write are still the requirements of every backfill.

## A table that looks empty
There is an effect that hardly anyone expects, because it is neither a lock nor an error. The PostgreSQL manual warns that the forms of `ALTER TABLE` that **rewrite** the table do not respect isolation by versions. A transaction that took its snapshot of the database before the change, and that had not yet touched that table, will find it **empty** [@pgmvcc19].

Picture the cooperative's month end. It starts at ten at night in a single transaction, adds up customers, adds up meters and, at 10.40, reaches the bills table. At 10.30 someone changed the type of a column. The month end reads zero bills, makes no complaint and prints a revenue report full of zeros. Had it read the table earlier, the change would have waited for it; as it had not, there was nothing to hold on to.

The defence is that of the whole method: do not rewrite a live table. A new column alongside, filled in by batches, is an ordinary change of data, and older transactions see it properly. When a rewrite cannot be avoided, check that no long transaction is open, **even if it does not use that table**.

## Check before you trust
Before reading from the new column, count. This query runs in DuckDB, with five planted rows.

```sql rodar
with bill(id, amount, pence) as (
  values (1, '10.50', 1050), (2, '7.25', null),
         (3, '4.00', 400), (4, '19.90', 1909),
         (5, null, 300)
), seen as (
  select *, round(amount::decimal(12, 2) * 100)::int as expected
  from bill
)
select count(*) as rows_total,
       count(*) filter (where pence is null) as no_new,
       count(*) filter (where amount is null) as no_old,
       count(*) filter (where pence <> expected) as different,
       sum(pence) - sum(expected) as gap_in_total
from seen;
```

Each number has a cause. `no_new` is a row the backfill did not reach. `no_old` is a row the new version wrote with no way back. `different` is the serious one: someone wrote one column and not the other. The last column shows why adding up is no substitute for comparing. The gap in the total mixes two swapped digits with two absences, and it could be zero with errors that cancel out.

**Run the check for days, and not once.** A zero today proves that the backfill finished. Zero for two weeks proves that new writes stay correct, and it is this that authorises moving the readers. Checking data between two *systems* is a larger subject, which belongs to [aula:reconciliar].

## Finding out who still reads
The condition for contracting is that nobody reads the old column. You can ask the database. SQLite lets you register a function that is called for each column a command intends to read. The program uses it to watch four clients.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE bill (id INTEGER PRIMARY KEY, amount TEXT,
                   pence INTEGER);
INSERT INTO bill VALUES (1, '10.50', 1050);
CREATE VIEW month_end AS SELECT count(amount) AS n FROM bill;
""")
seen = {}


def watch(who):
    def doorkeeper(action, table, column, base, source):
        if action == sqlite3.SQLITE_READ and column == "amount":
            via = f" through the view {source}" if source else ""
            seen[who + via] = seen.get(who + via, 0) + 1
        return sqlite3.SQLITE_OK

    db.set_authorizer(doorkeeper)


for who, command in (
    ("screen", "SELECT pence FROM bill"),
    ("invoice", "SELECT id, amount FROM bill"),
    ("report", "SELECT n FROM month_end"),
    ("spreadsheet", "SELECT * FROM bill"),
):
    watch(who)
    db.execute(command).fetchall()
for who in seen:
    print("still reads amount:", who)
```

The screen left the list: it already reads the new column. The other three teach something. The invoice is written in the code, and a search would find it. The report **never mentions `amount`**: it reads a view, which reads the column. A text search through its code would return zero. The spreadsheet asked for everything, and "everything" includes the old column, although perhaps nobody uses it.

On a server the means are different and the logic is the same. Four sources, from the weakest to the strongest:

1. **Searching the code.** It finds what is in your repositories. It does not find spreadsheets, reporting tools or column names put together from pieces.
2. **The query log.** It shows what ran in the period kept. It does not show what runs in March.
3. **The database's own dependencies.** Views, triggers, functions and indexes that mention the column. This is the most forgotten one.
4. **Taking away the permission.** Deny everyone the reading of that column and wait. Whoever needs it will turn up, with a name. It is a relative of renaming the column, with one advantage: you can do it user by user, starting with those you believe have already moved.

None of them proves that there is no reader. The four together, over a full cycle of the business, leave a doubt small enough for a step that can be undone. That is why the next step has to be one that can be undone.

## What each step lets you undo
| Step | How to undo it | What is lost |
|---|---|---|
| New column, empty | Drop the column | Nothing |
| Triggers on | Drop the triggers | The two columns start to drift apart |
| Backfill | Stop; no need to undo | The time spent |
| Reading from the new one (v3) | Release v2 | Nothing, if both were equal |
| Writing only the new one (v4) | Switch the copy to the old one back on and backfill in reverse | Time; and everything the old form cannot say |
| Retiring the old one | Give the name back | Nothing; whoever still used it gets an error |
| Dropping the old one | Restore a backup | What was written after the backup |

The fifth row is the border. Up to it, undoing means releasing. From it on, undoing means working. The exact condition under which the translation back exists is the theorem in [aula:reversivel]: nothing may have been confused, and nothing new may have been said.

The sixth row is a step that hardly anyone uses, and the next experiment defends it.

## Retire before you drop
Contracting is the only step that destroys. One cheap step before it changes the nature of the risk.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE bill (id INTEGER PRIMARY KEY, amount TEXT,
                   pence INTEGER);
INSERT INTO bill VALUES (1, '10.50', 1050);
CREATE TRIGGER fwd AFTER INSERT ON bill
WHEN NEW.pence IS NULL BEGIN
  UPDATE bill SET pence = CAST(ROUND(NEW.amount * 100) AS INT)
  WHERE id = NEW.id; END;
""")


def attempt(command):
    try:
        db.execute(command)
        print("ok:", command)
    except sqlite3.OperationalError as error:
        print("error:", str(error)[:58])


attempt("ALTER TABLE bill DROP COLUMN amount")
attempt("DROP TRIGGER fwd")
attempt("ALTER TABLE bill RENAME COLUMN amount TO amount_out")
attempt("SELECT amount FROM bill")
attempt("ALTER TABLE bill RENAME COLUMN amount_out TO amount")
attempt("SELECT amount FROM bill")
```

The first command failed: SQLite does not let you drop a column that a trigger mentions. It is a good refusal. **The order of contracting is the reverse of expanding:** first the triggers, then the column.

After that, instead of dropping, the program **renamed** the column. For anyone still reading `amount`, the effect is identical to dropping it: an immediate error, with a name and an address. For the team, the difference is huge: giving the name back takes an instant, and the data is there. Leave it like this for a full cycle of the business, a month end, an annual return. Only then drop it.

The flaw of the method is deliberate: it turns a forgotten reader into an error. Do it when people are awake, with someone ready to give the name back. And give notice first. Finding readers by means of failure is the last resort, after searching the code, the query log and asking people.

## Each type of change has its own trap
The three phases are the same. What changes is what you put in the middle and where you trip.

| Change | Expand | What keeps both up to date | Where you trip |
|---|---|---|---|
| Rename the column | New column | Equal copy, both ways | Indexes, rules and permissions do not come along |
| Change the type | New column with the new type | Conversion with a single rule | Values that do not convert; rounding |
| Make it mandatory | A rule that holds only for what is new | Filling in the past | An old program still writes empty values |
| Split one field in two | Two columns | Joining is certain, splitting is a guess | Names, addresses and codes that break the pattern |
| One value becomes many | Child table | The old one sees the first | The old one writes one and wipes the others |
| Split a table | New table with the same key | Writing to both in the same transaction | Queries that used to join everything for free |
| Merge two tables | New columns in the one that stays | Deciding who wins a conflict | The same person with two records |
| Forbid repeats | Index built without blocking writes | Cleaning the repeats first | Someone writes a repeat during the cleaning |
| Change the primary key | New column with a unique index | Child tables get the new key as well | Every table that points to it repeats the process |

The fifth row deserves a warning. The old program sees one phone number, saves the record and destroys the other two that the new one had registered. The lesson [aula:paralela] shows the problem with code and gives the rule: the old form never writes the whole record from what it can see.

The last row explains why changing a key is feared. Each child table is a complete migration, and they have to finish before the old key leaves. Count the children before you promise a date.

## A view in place of the column
When **only the name** changes, there is a shortcut. Rename the table and put a view with the old name, all in one transaction. The first pass mentioned this option. See how far it goes.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE bill (id INTEGER PRIMARY KEY, amount TEXT);
INSERT INTO bill VALUES (1, '10.50');

BEGIN;
ALTER TABLE bill RENAME TO invoice;
CREATE VIEW bill AS SELECT id, amount FROM invoice;
CREATE TRIGGER bill_i INSTEAD OF INSERT ON bill BEGIN
  INSERT INTO invoice (id, amount) VALUES (NEW.id, NEW.amount);
END;
COMMIT;
""")
db.execute("INSERT INTO bill (id, amount) VALUES (2, '7.25')")
db.execute("INSERT INTO invoice (id, amount) VALUES (3, '4.00')")
print("old version reads:", db.execute("SELECT * FROM bill").fetchall())
print("new version reads:", db.execute("SELECT * FROM invoice").fetchall())
try:
    db.execute("UPDATE bill SET amount = '8.00' WHERE id = 1")
except sqlite3.OperationalError as error:
    print("old one updates:", error)
```

Both versions read the same data, with no copy, no backfill and no risk of drifting apart. The insert through the old name worked because there is a trigger that diverts it. The update did not: nobody wrote its trigger, and SQLite treats a view as read only. It would take three triggers, one for each verb. Other databases accept writes to plain views without help.

The advantage is large: **a single piece of data**. The view does not solve the case of the pence because there the form changes, and the old version writes a text that has to be converted before it comes in. And it has a long-term cost. A view is so invisible that nobody misses removing it, and years later there are views on views. Use it with a leaving date, like any other expansion.

Keeping several versions of the schema by means of views and automatic translations is a whole line of research; [aula:reversivel] presents the Dresden prototype that goes furthest in it.

## When the past cannot be rewritten
The backfill assumes that you can return to the old rows and change them. For some data this is forbidden or makes no sense: an event log that only grows, files delivered to an authority, an audit trail. The change of form is still necessary. What changes is **where** the conversion happens.

Michiel Overeem and colleagues interviewed 25 engineers about 19 systems that store events and found five tactics in use [@overeem2021, p. 1]. Read with the vocabulary of this lesson, they occupy different places on the same staircase.

- **Loose form:** the reader ignores what it does not know and tolerates what is missing. It is expansion and nothing more.
- **Version in the record:** each event says in which form it was written. It is the information that the theorem in "Watch it run" showed to be missing.
- **Convert on reading:** a function takes the old form to the new one at the moment of reading. The backfill never happens; it is redone at each read.
- **Change in place:** it is the backfill of this lesson, and whoever uses it gives up an immutable record.
- **Copy while converting:** everything goes to a new log, in the new form. It is the ghost table.

The two most used by the people interviewed were copying while converting, mentioned by 14, and converting on reading, by 12 [@overeem2021, p. 14]. Converting on reading has a cost that grows in silence: over the years there is a stack of functions, and each read of the past goes through all of them.

The comparison teaches something about the ordinary table. **Filling in is a choice**, and not an obligation. If 95% of the old rows will never be read again, converting on reading may come out cheaper, on one condition: the old version of the conversion code stays for ever. Whoever chooses not to backfill chooses never to contract completely. The lesson [aula:sourcing] deals with the event log in full.

# quebre
## Five stoppages, read side by side
The failure in the first pass, renaming in one go, is the most visible. The ones that reach public reports are others. All of these were told by the company itself, which gives detail and calls for caution: nobody from outside checked.

| Who and when | What they did | What locked up | What the test did not see |
|---|---|---|---|
| GoCardless, text updated in 2024 | A new foreign key, on tables not in use | The **referenced** table, heavily used, for about 15 s | A long read at that very moment |
| Pulumi, 2023 | A change of foreign keys | All the connections, for 24 min; 74.7% of requests failed | The copying of the table under real traffic |
| Honeycomb, account from 2024 | A list of permitted values | The shared database, out of connections | The whole table rewritten |
| GitHub, 2021 | The rename at the end of a long migration | Read replicas in deadlock, for 2 h 50 min | The last second of weeks of work |
| Basecamp, 2018 | Nothing; the number ran out | Read only for almost 5 h | The counter reaching its ceiling |

The sources are [@gocardless2024], [@pulumi2023], [@honeycomb2024], [@github2021] and [@basecamp2018].

Look at the last column from top to bottom. **In no case was the command wrong.** It did what it was meant to do. What was missing was volume, concurrency or time, and none of the three exists on the computer of the person who writes the change. Pulumi had tested in several environments and gone through review. Honeycomb had applied it in at least four environments before. One more review of the same type would have found nothing.

The GoCardless row holds a detail that fools experienced people. The tables that changed were not used by the program. A foreign key, however, also needs a lock on the table it points to. In PostgreSQL 19, the lock requested on both tables is weaker than the one in the account: it blocks those who write, and not those who read [@pgalter19]. The damage shrank, and the question remains: *what other tables does this command hold?*

The GitHub row corrects an optimism of this lesson. Their tool is made not to lock, and large migrations take weeks. The trouble came at the instant of the rename, when part of the read replicas went into deadlock; when they tried to come back, some fell over again under the load. The team preferred to take traffic away and protect the data rather than keep the site up [@github2021]. **Every method has a final instant, and the final instant is the one people rehearse least.** One of the corrections they announce is to divide the database, so as to run each migration first on a single piece. It is a canary for a table change, and the lesson [aula:coorte] shows how to choose that piece.

## The change that set its own date
The Basecamp case is of another type. A tracking table used a 32-bit integer as its row number. The largest possible value is 2,147,483,647. One morning in November 2018 it was reached, and no new row came in. The correction, moving to a larger integer, was diagnosed in eight minutes. Running the change and checking the databases took the rest of the almost five hours [@basecamp2018].

The company itself says that the subject was well known: the tool it created had moved to the larger integer two years earlier.

The lesson is about **who chooses the day**. Changing a type is this lesson's change: a new column alongside, copying, backfill, switch. Done with slack, it is a few quiet weeks. Done with the counter at its end, it is a stoppage. The sum that warns you fits on one line. If 247 million numbers are left and 2 million come in each day, there are about 124 days left, and fewer if traffic grows. Run that sum once a month for every large table and set an alarm at 60%.

There are hidden counters in other places: a two-letter code, a date field with a two-digit year, an amount in pence that fitted in 32 bits when nobody transferred more than 21 million. **Every column has a ceiling. If you do not know it, it will set the date for you.**

## When haste comes from the wish to blame someone
Fred Hebert, of Honeycomb, wrote about what came after the stoppage, and his text is worth more than a list of forbidden commands. The first reaction was to look for who did not know: the person who wrote it, those who reviewed it, the rule that called the wrong reviewers. He argues that an error is an explanation put together afterwards, and that the way you tell the story decides the repair you make [@honeycomb2024].

If the story is "knowledge was missing", the repair is training, and the next database will surprise someone who has been trained. If the story is "the tool lets a dangerous change through without a warning", the repair is an **automatic checker** that reads the command first. That was their road, and Pulumi's too, which began to demand that every change declare how it locks, checked by a tool [@pulumi2023].

There is a limit. A checker knows yesterday's patterns. Hebert himself warns that safety nets give a confidence that may be false. That is why the two defences in this lesson add up: the checker reduces the chance, and the time limit on getting the lock reduces the damage when the checker fails.

## How common this is
The cases are striking and do not tell the frequency. Two studies help.

De Jong and colleagues replayed eleven months of changes from a Dutch technology company: 95 packages, with 532 operations, about two a week. In **35 of the 95** there was an operation that would block a table in use, on the version they tested [@dejong2017, p. 7-8]. In the Brazilian system studied by Silva, with 1,499 operations in 72 months, almost every month with a change had at least one capable of blocking; the lesson [aula:reversivel] has the numbers.

These are two companies. The version of the database has changed, and part of what blocked no longer does. What the two studies support is modest and useful: **the dangerous operation is not rare, and it is not in the changes the team thinks are important**. It is in the routine.

There is also what happens to the code. Dongmei Qiu, Bixin Li and Zhendong Su followed ten open applications and found, on average, 65 elementary schema changes per released version [@qiu2013, p. 129]. Expanding and contracting in three phases for each one would be unworkable. The method is for destructive changes on tables that someone is using now. Knowing how to tell the two apart is half of the skill.

## The contraction that never comes
The most common risk of the three phases is staying at two. Danilo Sato warns, in the text that named the pattern, that without contracting you may end up worse than you started [@sato2014].

See what is left when the project ends in phase 2. Two columns with the same meaning, and each new person asks which is the right one. Four triggers that nobody remembers writing. A slower write for ever. And worst of all: new reports reading the **old** column, because it was the first one the person found. Each month, contracting gets more expensive, because the old column gains readers.

When the column holds personal data, there is one more reason, and it is in the law. Brazil's General Data Protection Law limits processing to the minimum necessary for the purpose and orders the deletion of data when processing ends, with exceptions such as compliance with a legal obligation [@lgpd, art. 6, III, and art. 16]. An old column with the full address, which no program uses, is a copy without a purpose. If one day someone asks to see or delete their own data, the team will answer from the new column and forget the other. This reading is the lesson's own; the decision on periods and exceptions belongs to whoever answers for data protection in your organisation.

The opposite mistake also exists, contracting too early by trusting a short count. Zero reads in 30 days says little about a monthly process and nothing about a yearly one. The right question is not "for how many days has nobody read it?" It is "what is the longest cycle of this business, and has it gone by in full since the count began?" In a school, it is the school year. In an energy cooperative, the annual price review. In a court, it may be longer than the career of the person asking, and then the old column goes to an archive, with a description, instead of being dropped.

Three habits help. Open the task to contract **on the same day** as the one to expand, with a date and a name. Mark the old column in the database itself, with a comment that gives the replacement and the date. And turn off the tap: a test that fails when new code mentions the old column. The sum that shows why the tap comes before the bucket is in [aula:paralela].

## The party was held at phase 2
What remains is to say **why** the contraction does not come. It is rarely forgetfulness. Take a fictional bicycle-hire network in which every person acted well.

The `trip` table held `minutes`, cut downwards. The service came to need `seconds`. In February, Tarsila's team expanded, backfilled, put in the triggers and moved the app to the new column. No stoppage at all. Honória, the director, gave the team the quarter's prize, and by March they were all on the parking map.

In October, 312 people were charged £5 after the website had told them the trip would be free. Trips are free up to 30 minutes. A trip of 30 minutes and 40 seconds has `minutes` equal to 30 and `seconds` equal to 1,840. Eugênio, hired in August, built the website screen and used the column with the clearer name. The billing program used the other one. The amount was £1,560. The mistrust cost more.

### Three "not now"s, all reasonable
Between March and October, the contraction task was postponed three times. Nobody hid it.

The person who asked to wait was Amparo. She answers for the monthly report to the city council, with fourteen queries that read `minutes`. In March there was an audit. In June, the half-year close. In September, the contract renewal. If the report is late, the fine and the phone call come to **her**. The old column gives her no work whatever. The new one would give her a week of it.

Tarsila accepted the three requests, with relief. Contracting appears nowhere in the team's appraisal. The map does.

Eugênio thought the fault was his. At the review, nobody told him that there were two columns, because everyone in the room already knew.

### The sum that was missing from the conversation
There are three defensible paths.

**Leave both, and write that down.** It costs a comment in the database and a test that blocks new code using `minutes`. It protects Amparo and the map. It keeps the triggers for ever, and the next newcomer.

**Set the date and give notice.** On 30 November the column goes. Tarsila keeps to the plan, and the December report is Amparo's problem. It is the option that looks most like discipline, and the one that moves the whole bill to the person who did not ask for the change.

**Pay for the contraction.** The fourteen queries take about 28 hours, or three and a half days. Add two and a half days for triggers, renaming and tests. That is **six days** of someone from Tarsila's team, sitting beside Amparo, with the two reports compared for a month. The price: the parking map comes out two weeks later.

Tarsila chose the third and took the new date to Honória before she could find it out. Amparo set a condition, "the column is renamed on the 2nd, and not on the 28th", because the report closes at the end of the month. The condition went into the plan. It was the information that none of the three postponements had produced, because the question put to her was always "can we do it now?".

::: exercicio The task that is born on day one
Go back to February. Write the contraction task Tarsila should have opened on the day of the expansion, in up to six lines. It has to survive a change of team.
:::
::: solucao
One version: "Remove `trip.minutes`. Owner: Tarsila, even if she changes project; when she leaves, whoever inherits it signs here. Who reads it today: billing, the website and the 14 queries of the council report (Amparo). What we offer her: three and a half days of one of our people, in April, after the audit. Renamed in the first week of a month, never at the close; dropped after one closed half-year. Until then, new code using `minutes` fails the test, and the column's comment says which one to use. The expansion counts as delivered only when this task closes."

**Marking, from 0 to 5.** Has an owner who survives the change of project (1). Lists who reads it, by name (1). Offers work to the person who will lose, instead of only giving notice (1). Picks the date by the reader's cycle (1). Keeps new readers out while it waits (1). "Remove old column when possible" is worth zero.
:::

### Taking away has to be remembered too
Adrien Fillon and colleagues asked 477 adults in France for ideas for improvement. They got 1,155 ideas for adding and 297 for taking away. A reminder, "you can take things away too", raised the share of people who proposed some removal [@fillon2025]. It is an experiment with ideas, and not with databases. It explains why nobody proposes the contraction. It does not explain why, once proposed, it was postponed three times. That is a question of who gains and who pays.

Meta handed removal over to a machine. Its system looks for unused data, notifies the owning team, blocks reads and writes for a while, as a rehearsal, and only then deletes. **It does not wait for the team to confirm.** According to the company, that came to 12.8 million types of data in a year [@meta2023]. The account comes from the people who built the tool. And it acts only when there is no use left. Amparo was using it. No robot would have held the conversation that was missing.

**One step up.** A principal measures migrations by the date on which the old thing left, and asks each month how many columns are "nearly done". Honória looks at the February prize. She celebrated phase 2, and the organisation understood that the work ended there. Nothing in her request said that someone would pay six days for a thing customers would never see. The 312 charges came from that omission, and not from Eugênio's screen.

## When two people change the same table
The three phases assume one change at a time. With two teams, they cross. On Monday, the accounts team expands `bill` to have `pence`. On Wednesday, the collections team copies the structure of the table to a history file and takes along both columns and **the triggers**. The following week, the accounts team contracts. The history is left with a column nobody can explain and a trigger that fails.

There is a more serious problem: the staircase guarantees neighbours only. If change A is on step v3 and change B requires the release of a version that branched off v1, the two meet two stages behind each other. It is the hypothesis of the chain theorem, broken by the calendar and not by a machine left behind.

Three agreements prevent most of this. **One destructive change in progress per table**, with its state visible in a place that both teams read. **Each change knows which step it is on**, and the release refuses to skip one. And **whoever starts finishes**: the change belongs to a person until the contraction, even if the project ends before. When the table belongs to many systems, the agreement needs someone with authority over it; [aula:bancocomum] and [aula:soa] show what happens when that someone does not exist.

## The test hardly anyone runs
The usual test checks the new version on the new schema. During coexistence, that is the combination that matters least. The table shows what is missing.

| Program | Schema and data | Who usually tests it |
|---|---|---|
| Old | Old | The team, for months |
| New | New, created from scratch | The automated test |
| **Old** | **Expanded, with data written by the new one** | Hardly anyone |
| New | Expanded, with old data not filled in | Hardly anyone |
| **Old** | **After the new version has been undone** | Nobody |

The third row is coexistence. The fifth is the way back: the old program meets rows that the new one wrote, and it has never seen anything like them. Yongle Zhang and colleagues studied 123 real upgrade failures in eight widely used distributed systems, and built a checker that looks for data formats that are incompatible between versions [@zhang2021]. The type of defect they pursue appears only when one version reads what the other wrote.

The cheap way to cover the middle rows is to reuse what already exists. Take the tests of the version **that is in production**, apply the expanded schema, seed it with rows written by the new version and run the old tests. If they pass, the way back is possible. If they fail, you found out on Tuesday what you would have found out in the small hours. Put this step in the release pipeline: every schema change runs the tests of **two** versions of the program.

## Who pays for the night window
The alternative to coexistence is to stop the service in the small hours, and it tends to be presented as the cheap option. Cheap for whom?

On one side, those who work: a change made at three in the morning is made by tired people, at an hour when nobody else answers the phone. On the other, those who use the service: the small hours of an energy cooperative belong to the hospital, the porter and the nurse who pays the bill on the way home from a shift. In Silva's example there was no night at all, because there were employees in other time zones [@silva2023esquema, p. 11].

The method in this lesson lets you take each step on a Tuesday at ten in the morning, with the whole team awake and a way back in minutes. **Working in business hours is not a luxury; it is a safety measure.** This judgement is the lesson's own, and not that of one of the studies cited.

## What we did not find
In this search we did not find a study that compares the number of incidents of teams that use the three phases with that of teams that stop the service. Nor did we find a measure of how many contractions are left undone. Public accounts have a clear bias: those who write have a communications team and pride in the repair. The stoppage of a small company, solved in a hurry and never told, is nowhere to be found.

# agora
## The runbook for the change, filled in
This is the plan of Cooperativa Luz do Vale, which is fictional, for `amount` to become `pence`. The dates are invented. Copy the columns, and not the numbers.

| Day | Step | Done when | If it goes wrong |
|---|---|---|---|
| 0 | Find who uses `amount`: code, queries from the last 90 days, reports, spreadsheets | A list with the name of each owner | Do not start |
| 3 | Repair `SELECT *` and `INSERT` without columns | A search of the code returns zero | |
| 7 | Create the column, with a 2 s limit on the lock | The column exists | Try again in 5 min |
| 8 | Release v2, which writes both | No machine on v1, the spare one included | Go back to v1 |
| 10 | Backfill in batches, with a pause | `no_new` = 0 | Stop; resume from the mark |
| 11 to 24 | Check every day | 14 days of zero in everything | Find who writes only one |
| 25 | Release v3, which reads the new one | Bill and invoice equal to yesterday's | Go back to v2 |
| 26 to 60 | Wait for a month end and a round of meter readings | No difference | Go back to v2 |
| 61 | Release v4, which writes only the new one | The last cheap point has gone by, and that is written down | Backfill in reverse |
| 65 | Rename `amount` to `amount_out` | 30 days without an error | Give the name back |
| 95 | Drop | A backup restored in a test | |

Notice where the time goes. The commands add up to minutes. The waiting adds up to three months. It is not laziness: it is the interval in which the rare readers appear.

## Exercises
::: exercicio 1. Expansion or destruction?
Say whether each change, alone, can break an old version of the program: (a) creating a new table; (b) creating an optional column; (c) creating a mandatory column with no default value; (d) widening a text from 50 to 100 letters; (e) creating an index that forbids repeats; (f) adding a value to the list of permitted statuses.
:::

::: solucao
(a) No. (b) Almost never: it breaks those who insert without listing columns or read by position.

(c) Yes. The old version does not send the column, and the insert is refused.

(d) The database accepts it; the old program may not. If it reserves 50 places on the screen or in the file, it cuts the text or fails when **reading**.

(e) Yes. The old version may write repeats that used to go through.

(f) Yes, on reading. Nobody old knows what to do with the new status. The database expanded; the meaning did not. The way out is to teach every version to read the value before anyone writes it.
:::

::: exercicio 2. The staircase for splitting a field
The column `name` holds "Iara Souza" and will become `first` and `rest`. Write the four versions, with what each one writes and reads. Then say what changes compared with the case of the pence.
:::

::: solucao
v1 writes and reads `name`. v2 writes all three and reads `name`. v3 writes all three and reads `first` and `rest`. v4 writes and reads only the new ones.

What changes is the translation. From pence to text there is one answer. From "Maria das Dores Lima" to first and rest there are guesses: no rule gets every name right. The automatic backfill goes wrong in silence. Fill it in, mark the rows as "not confirmed" and ask the person to confirm on the next visit. The way back, joining the two, exists if you agree on the space between them.
:::

::: exercicio 3. The right limit
A table receives 200 queries a second. The program has 300 connections. Reports of up to 5 minutes occupy the table 30% of the time. Choose the limit for the lock and estimate the effect.
:::

::: solucao
The connections run out in $300/200 = 1.5$ seconds. The limit has to stay below that, with slack: 0.5 seconds.

By the formula, with $u = 0.3$: expected attempts, $1/0.7 \approx 1.4$. Requests that wait because of failures: $200 \times 0.5 \times 0.3/0.7 \approx 43$, each for up to half a second. The attempts are independent only if there is a long interval between them. Repeating every second during a 5-minute report means trying 300 times against the same wall. Wait a few minutes between one and the next.
:::

::: exercicio 4. Find the flaw in the runbook
A team wrote: "1. create the column; 2. backfill everything; 3. release the version that writes both; 4. release the one that reads the new one". The test passed. What happens in production?
:::

::: solucao
Between steps 2 and 3, the old version goes on writing only `amount`. New rows are born empty in `pence`, and updated ones keep the old value. In the test, nobody was writing between one step and the next.

The empty ones show up in a count. The **updated** ones are the danger: they have a number in `pence` that looks right. A second backfill with `WHERE pence IS NULL` does not find them. Swap steps 2 and 3. If it has already happened, compare the two columns in every row, with the checking query.
:::

::: exercicio 5. Proof: the shortest staircase
A version is a pair: the set of columns it writes and **one** column it reads. There are updates and there is no trigger. Prove that every path from v1 = ({a}, a) to v4 = ({b}, b), in which consecutive versions coexist, has at least two versions in the middle.
:::

::: solucao
Two versions coexist only if each one writes the column the other reads; otherwise, an update made by one would be invisible to the other.

v1 and v4 do not coexist, because v1 does not write b, which v4 reads. So there is at least one in the middle. Suppose there is only one, X, which reads $c$. Because it coexists with v1, column $c$ is written by v1: $c = a$. Because it coexists with v4, $c$ is written by v4: $c = b$. That is a contradiction, because $a \neq b$. Two are necessary, and the staircase shows that two are enough when they write both columns and read, in order, a and b.

This result assumes reading from a single column. The theorem in "Watch it run" covers the version that looks at both.
:::

## A qualifying case: the meter readings
Luz do Vale has another table, `reading`, with 900 million rows. Each row holds `meter`, a 12-letter text that mixes three things: region, year and number. It has to become three columns. The data of the case, all invented:

- 600 writes a second at the peak, from 8 to 11 in the morning; 50 a second at night.
- Three systems write: the cooperative's own, the meter readers' app, which updates only when the person opens the app store, and a daily file from a partner company.
- 11% of the texts break the pattern. Nobody knows why.
- A report for the regulator reads `meter` once a year, in March. It is now October.
- The disk has 30% free. The database can pause an external process, and not a trigger.
- The board wants to finish before Christmas.

Propose the plan: where the copying lives, how to deal with the 11%, at which point the way back stops being cheap, when to contract, and the answer to the board.

::: solucao
There is more than one defensible plan. These are the points a good answer faces.

**Those who write from outside decide where the copying lives.** The meter readers' app will have old versions for months, and the partner sends the old format until the contract changes. The staircase of versions requires control over every version, and here nobody has it. The translation has to live in the database, by trigger, or at the entrance, if everyone goes through one. The answer "v2 writes both" loses points here.

**The 11% come before any command.** One week of investigation: group the texts by pattern and count. There are probably different stories, such as old meters, typing and another partner. Define for each group a rule or the mark "no translation", and **keep `meter` in the marked rows**. Whoever proposes mandatory new columns from the start will block 11% of the writes.

**A trigger at 600 writes a second calls for a measurement.** Run it on a copy with similar traffic and record the worst time. If it goes over the target, use a process that reads the change log, with a known delay.

**Backfill at night.** Batches of 5,000 make 180,000 batches. At half a second for each batch and its pause, that is about 25 hours; in nights of 8 hours, a little more than three nights. The backfill is not the bottleneck.

**The disk.** Three new columns over 900 million rows take up space, and in databases that keep the old version of a row the table may swell during the backfill. Measure with 1% of the rows first. A ghost table, which copies everything, probably does not fit in 30%.

**Contract only after March**, with the regulator's report already reading the new columns and compared with last year's. The cheap way back ends when some system writes a region that the 12-letter text cannot represent.

**The answer to the board.** "Before Christmas, the cooperative's screens use the new columns. The old column stays until April, because the March report is the evidence that is missing." Delivering value early and contracting late are compatible.

**Marking criteria (10 points).** Place of the copying justified by who writes: 2. Plan for the 11%, keeping the original: 2. Right order between copying and backfill: 1. Lock with a limit and a measurement of the worst time: 1. Border of the way back named: 1. Yearly reader dealt with: 1. Sum for the backfill and the disk: 1. Answer to the board that separates use from contraction: 1.
:::

## To use on Monday: seven questions
1. Who reads and who writes this table today, including what runs once a year?
2. Is there a `SELECT *` or an `INSERT` without columns in the way?
3. Does this command rewrite the table, **in this version** of the database? What other tables does it lock?
4. What is the limit on waiting for the lock, and is it shorter than the time the connections can hold out?
5. Does the copying of new writes start **before** the backfill?
6. Which step is the last one with a cheap way back, and who authorises going past it?
7. On what date does the old column leave, and who owns that task?

::: experimento See the queue in your own database
In a test database, open three connections. In the first, start a transaction and read a table, without finishing. In the second, try to add a column. In the third, read the same table and note how long it waits. Repeat with a short limit in the second. It takes ten minutes, and the team never again argues about whether the limit is needed.
:::

## A small and feasible piece of research
**Question.** In open projects, how many expansions are contracted, and in how much time?

**Method.** Collect projects with numbered migration files. Look for pairs: a column created and, in the same table, another one dropped later, with a similar name or use. Check a sample by hand. Treat those not yet contracted as open time, and not as zero, with survival analysis.

**Data.** The public history of the projects. Vassiliadis and others have already published collections of schema histories that serve as a starting point; see the works in [aula:migracao].

**Threats.** A similar name does not guarantee the same meaning. An open project seldom runs with two versions live, so it may not even need phases. The history shows the decision in the code, and not the day it reached production.

# lembrar
## What is firm and what is still under discussion
**Proved, within the hypotheses:** without a trigger, two intermediate versions are needed; the same version cannot serve both sides when there are updates; the chain of states protects if nobody is two stages behind.

**Observed and repeatable on your machine:** a change that waits blocks whoever arrives later; an `INSERT` without a list of columns breaks on expansion; a backfill without a guard writes a stale value.

**Measured in small studies:** about a third of one company's change packages had a blocking operation, on the version tested; commands in steps reduce the wait a great deal, with the exception of creating a primary key, which went over 4 seconds in both the update and the delete tests [@silva2023esquema, p. 58-59].

**Told by those who lived it:** the five stoppages. They teach the mechanism and not the frequency.

**Changes with the version:** which command rewrites the table. Never answer from memory.

## Three open discussions
**Should coexistence be the database's job?** This lesson's position is that the team manages the phases. Some people think that is backward. Souvik Bhattacherjee and colleagues built a database in which the change is logical and immediate, even when incompatible: the new schema holds at once, and each row is converted when someone touches it, with a guarantee of converting each one exactly once [@bhattacherjee2021]. Zhilin Zeng and colleagues took the idea to distributed databases, with an argument against Google's chain: waiting for every row to be filled in delays the arrival of the new schema [@zeng2024, p. 1-2]. The doubt that remains is this lesson's: if the old version of the program is still live, a schema that changes in one go brings it down.

**Should change commands be ordinary transactions?** Tianxun Hu, Tianzheng Wang and Qingqing Zhou propose treating a schema change as an update of data that reaches the whole table, using the version control the database already has. They criticise current solutions for piling up special cases that change with each version of the product [@hu2022, p. 1-2]. It is exactly what de Jong's table showed. Their prototype works in memory, in the laboratory. Until that reaches your database, the special cases are yours.

**Tool or discipline?** QuantumDB, by de Jong and colleagues, keeps two versions of the schema by itself, and coped with 61 of the 95 packages without help [@dejong2017, p. 8]. Many of the other 34 mixed structure with conversion of data. That is the part no tool can guess: what "11% break the pattern" means.

## What would make this lesson change its advice
If your database starts to add, change types and drop without a long lock, with a way back guaranteed by the supplier, half of the part "Watch it run" becomes history. The other half stays: two versions of the program will still be live at the same time. A study showing that short, announced stops cause less harm than weeks of coexistence, in small systems, would also change our recommendation for them. We suspect that this is true in many cases.

## If you keep four sentences
The schema changes in a jump, the program changes little by little and the data changes row by row; the plan exists because the three do not tick together.

First secure the new writes, then put the past right, and only then move the readers.

A change that waits stops the system as much as one that takes long; give it a limit.

Retire the column before you drop it, and set the date on the day you create the other one.
