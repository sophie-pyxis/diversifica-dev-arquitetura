# ideia
## "Shared" has four floors, and only two of them hurt
The first pass counted who uses each table. Before counting further, separate what is being counted. Two teams can share four different things, and conversation tends to call all of them "the shared database".

1. **The machine.** The systems use the same server, each with its own space. They share disk, memory, the maintenance window and their fate when the server goes down.
2. **The catalogue.** Everyone's tables sit in the same place, and permissions let one system see the other's, even if nobody uses that.
3. **The table.** One system reads or writes rows that belong to another's work. Changing a column now needs an agreement.
4. **The meaning.** Two systems write to the same column, and each understands something different by the value.

The lower floors are settled with money and configuration. The upper ones need conversation between people. The guest house with the whiteboard is on the fourth floor: the fault with room 12 would happen in the same way on an expensive server, on a cheap one, and on two servers copying each other automatically.

```svg alt="Four floors of sharing, from bottom to top: machine, catalogue, table and meaning. The lower two are settled with configuration; the upper two, with conversation between teams" legenda="Climb from bottom to top. Each floor carries the risk of the ones below it. The dashed line separates what one person can settle alone from what depends on an agreement."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="60" y="14" width="280" height="54" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="37" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">meaning</text><text x="200" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">two senses in one column</text><rect x="60" y="76" width="280" height="54" rx="7" fill="#3a3414" stroke="#facc15" stroke-width="2.5"/><text x="200" y="99" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">table</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">one reads another's row</text><rect x="60" y="164" width="280" height="54" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="187" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">catalogue</text><text x="200" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">each can see the other</text><rect x="60" y="226" width="280" height="54" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="200" y="249" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">machine</text><text x="200" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">same disk, same outage</text><path d="M14 145H386" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><text x="34" y="74" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 34 74)">agreement</text><text x="34" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 34 222)">settings</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M366 276V20"/></circle><path d="M366 284V24" stroke="#94a3b8" stroke-width="2"/><path d="M366 12L360 24H372Z" fill="#94a3b8"/></svg>
```

::: definicao Private, consumed and contested table
Let $R(t)$ be the set of systems that read table $t$ and $W(t)$ the set that write to it, observed over a stated period. The table is **private** if $|R(t) \cup W(t)| = 1$; **consumed** if $|W(t)| = 1$ and some other system reads it; **contested** if $|W(t)| \ge 2$. A database is **shared by table** when at least one table is not private.
:::

The definition is this lesson's. It brings two choices that change the result. The first is the word *observed*: the classification describes what was seen in a period, and not what the documentation promises. The second is that the same count can be made by column. A contested table often has one contested column and fifteen private ones, and that changes the size of the job.

## For decades, sharing the database was the goal
Today the phrase "shared database" appears in lists of bad practices. The paper that founded the relational model, in 1970, had "large shared data banks" in its title, and sharing was the aim. Edgar Codd wanted to protect people and programs from one thing: having to know how the data is organised in the machine [@codd1970, p. 377]. The systems of the time broke when somebody changed the storage order, created or removed an index, or changed the access path [@codd1970, p. 377 and 378].

That promise was largely kept. You create an index and no program stops working. What hardly anyone quotes is another part of Codd's paper. He noted that a set of tables may deliberately keep a relation that is already half obsolete, so that old programs that call it by name go on running [@codd1970, p. 386]. It is the compatibility view of this lesson, fifty-odd years earlier.

Notice what was left out. The relational model protects a program from changes in **representation**. It does not protect it from changes in **meaning**, because the database does not know what "free" means. Much of the pain of the shared database lives in that gap.

## The same thing, seen by different people, shows different problems
In 2003, the book by Gregor Hohpe and Bobby Woolf recorded the shared database as one of the four styles of integrating applications, next to file transfer, remote calls and messaging. The text of that pattern is signed by a guest, Martin Fowler [@hohpewoolf2003, p. 47]. It has an argument in its favour that still stands: if everyone uses the same database, the data always agrees, and the gap between one change and the next is so short that errors are more visible. The price he points to is design. A schema that serves everybody is hard to create, and the difficulty is not only technical: there is politics between departments, and pressure from a critical system to break away [@hohpewoolf2003, p. 48]. And there is a limit that leaves no room for negotiation: a packaged application usually accepts only its own schema, and the vendor changes it at will [@hohpewoolf2003, p. 49].

The book disagrees with itself on a point that matters here. For Fowler, sharing the database has the virtue of **forcing** an early conversation about what each word means, before the system goes live [@hohpewoolf2003, p. 48]. The chapter on messaging replies that this general agreement is too complicated to work in practice, and that differences of meaning will return with the next package bought or the next merger; better to translate [@hohpewoolf2003, p. 55]. The guest house's database bears both of them out. Sharing the table forces the conversation only if someone calls it.

The same Fowler, in 2004, named the two poles and was harsher. In an **integration database**, several applications use the same store, and the schema becomes more general, more complex, or both. He concludes that it should be avoided [@fowlerintegration]. In an **application database**, a single application controls and accesses the data, and change is cheaper because all the use is inside it [@fowlerapplication]. At the centre of his argument is **change**.

Pat Helland, in 2005, changed the question. For him, the data that lives inside a service and the data that travels outside it differ in nature. Data on the inside is private and is reached only through the service's logic. Data on the outside has to be immutable or versioned, because whoever reads it is in another time [@helland2005, p. 1 to 5]. At the centre is **trust**: sharing a transaction means letting somebody hold a lock in your database while they make up their mind.

Chris Richardson describes both sides for microservices. In favour, familiar transactions and a single database to operate. Against, coupling at development time, when changing the table means agreeing with others, and coupling at run time, when one system's long transaction blocks another [@richardsonshared].

| Author | What is at stake | When the advice weighs less |
|---|---|---|
| Codd | The program must not depend on the representation | When what changes is the meaning |
| Fowler, in the 2003 book | Data in agreement at all times | When data may differ for minutes |
| Fowler, in 2004 | Freedom to change | When the schema hardly changes |
| Helland | Not trusting others with your lock | When there is a single team |
| Richardson | Pace of delivery and interference | When the services are released together |

None of them is wrong. They weigh different things, and the third column, which is this lesson's reading, says when each weight drops. Your answer depends on which row describes your week.

## What is not the same thing
**One system in modules with one database** is not this problem, as long as one team releases everything together. It may become so if the modules start reading each other's tables. The lessons [aula:monolito] and [aula:modular] deal with that.

**One database per service on the same server** is not it either. In 2021, a study of data in microservices found three arrangements in use: private tables in the same schema, one schema per service on the same server, and one server per service. The third was the favourite, with 43% of the answers, which leaves the majority in the other two [@laigner2021, p. 4 of the arXiv version]. That subject belongs to [aula:bancoserv].

**A store of data for analysis** gathers copies made for reading, with an agreed delay. It becomes a shared database in the worst sense when somebody starts writing to it, or when the report reads straight from the operational table.

**A common model for exchanging messages** is a close relative: a schema many people have to accept. Its limits are in [aula:canonico].

## The problem is the lack of a rule, and not common use
A whole field studies resources used by many people: pastures, fisheries, irrigation water. For years the answer looked settled. What belongs to everyone ends up destroyed, and the way out would be to divide it into owned pieces or hand it to the government. Elinor Ostrom spent decades in the field and showed that many groups look after what is common very well, for generations. She looked for what the lasting cases had and the failed ones lacked. Clear boundaries for who uses and what is used. Costs in proportion to benefits. Those affected take part in making the rule. Somebody monitors use. Sanctions start small. There is a quick, cheap place to settle a conflict [@ostrom2009, p. 422].

A review of more than 100 studies, which she cites, found support for the principles in two-thirds of them [@ostrom2009, p. 422 and 423]. There are also cases where they do not fit.

Take the list to the guest house database. The comparison is this lesson's, not Ostrom's, and a table is not a pasture: reading does not use up the row. What gets used up is the **freedom to change**. Each new reader consumes a little of it, without paying and without saying so.

| Principle observed by Ostrom | In the database |
|---|---|
| A boundary for who uses | One account per system, no common password |
| A boundary for the resource | A list of the tables and the owner of each |
| Cost tied to benefit | Whoever reads the view tests its new version |
| Those affected decide together | A notice period agreed with the readers |
| Monitoring use | The access log, read every week |
| Sanctions that start small | A warning, then a deadline, then permission removed |
| A place to settle conflict | A short conversation with a name and a day |

That table explains why Maré Mansa's decision starts with an owner and a view. A shared database that works is an agreement with rules. The one that hurts is open access, where nobody knows who came in.

# imagine
## What the whiteboard shows and what it hides
The board gets the main thing right. The ink is the same for everyone, the last writing wins, and nothing on the board records who wrote or why. A database with no control over accounts is like that: the row says `free` and does not say according to whom.

The comparison misleads in three places.

**At the board, you can see the people.** Anyone who works in the corridor knows that cleaning comes by in the morning. In the database, the reader is invisible. The report that runs on the 30th leaves no mark on the board, and it is the one that breaks when the column changes its name.

**The board has only the present.** A database can keep who wrote, when and with what intention. Many do not, because nobody asked, and this is one of the cheapest changes in this lesson.

**Buying a second board looks like a solution.** With two boards, one for reception and one for cleaning, the fight over the same line ends. And another question is born: before handing over the key, who looks at both? Separating the database does not remove the agreement. It moves it, from the board to the person who needs both.

There is one more detail the analogy helps to see. If reception said "nobody writes here without telling me", there would still be one board, on the same nail. What would change is that it would have an owner. That is the first stage of the way out, and it costs no server at all.

# preveja
## "I only added a column" is a change too
The most common prediction about a table change splits into two groups: deleting and renaming break things, adding does not. The second half misleads.

Andy Maule studied exactly this in his doctoral thesis at University College London, with an example of two systems on one database. He separates impact into two kinds. An **error** impact makes the query fail. A **warning** impact does not fail: the program starts behaving differently, or ought to and does not [@maule2009, p. 10 and 11]. If someone adds the column `title` as optional, the old registration screen goes on working and saves people without a title, day after day. No screen turns red.

The second kind is the one a shared database hides best. The error shows up in the team that made the change or in the one next door, on the same day. The warning shows up in next month's report, in the team nobody consulted.

A recent architecture book still follows the rule of thumb: it places new tables and columns outside the changes that break things, because in general they don't affect existing queries and writes [@fordhardparts2021, p. 134]. The sentence is right about the query, which keeps running. Maule looks at what the query comes to mean.

He also notes where the answer to "who will break?" comes from in practice. It comes from the memory of whoever administers the database, from her conversations with the teams and, when certainty is missing, from gut feeling [@maule2009, p. 12 and 13]. The first comment in this lesson's "Line by line" section is about the same thing.

## Do schemas change a lot or hardly at all? Both studies exist
Here your intuition probably depends on where you have worked. Research has split as well.

::: debate Two measurements, two portraits
Qiu, Li and Su followed **ten** popular open-source applications. They found frequent change: on average, 65 elementary changes per release and 90 per year. Each elementary change came with 10 to 100 lines of code changed, on average [@qiu2013, p. 129 and 132].

Vassiliadis looked at **327** open repositories in 2019. In 40% of them the schema file had a single version. Adding those that changed next to nothing gives 70% [@vassiliadis2021, p. 6]. He directly disputes the idea that schemas evolve a lot.
:::

Both counts can be right. The first chose large, living projects. The second took what was there and found a great deal standing still. The sentence that matters for this lesson is in Vassiliadis's conclusion, and he presents it as a conjecture: perhaps the schema does not change because changing it is **hard**, and not because there is no need [@vassiliadis2021, p. 11]. He leans on an earlier survey, of 20 database administrators in three companies in the Boston area, who said they avoided touching the schema even when the business changed [@vassiliadis2021, p. 6].

This changes how to read a number your team may use in favour of the common database: "that table has not changed in three years". It may be stability. It may be fear. To tell them apart, ask how many times somebody **wanted** to change it and gave up.

::: limite What these studies do not reach
Both deal with open-source programs, where the database usually serves one application. Neither measures a database shared between teams in a company, and Vassiliadis says that schema histories from industry are hardly ever available [@vassiliadis2021, p. 4 and 11]. There is also a question about the measurement itself. When one group tried to repeat a study of schema evolution in four applications, it obtained identical numbers in one and close numbers in two others [@braininger2020, abstract].
:::

## When database access fails, where is the bug?
Another intuition to test. When picturing a fault caused by the database, many people think of a slow server or one that is down.

Liu, Mondal and Chen read by hand 423 database access bugs in seven open-source Java applications. Wrong queries, the schema and misuse of the library added up to 84.2% [@liu2024, abstract]. The schema alone accounted for 95 of the 423. Almost half of those 95 were violations of a rule kept in the database, such as a foreign key or a required field, which the person writing the program might not even have known about [@liu2024, p. 12].

One slice is useful here. In programs that write SQL by hand, a little over a third of the schema bugs were a table or column that no longer existed, mostly because the database had changed and the code had not. In those using a central mapping between object and table, there were 2 in 44 [@liu2024, p. 17]. A single place to change the name already helps inside **one** system. A view plays that part between several.

## Three predictions to make before measuring
Write down the answers before running the next section. They are worth more when you can compare.

1. How many systems use the most important table in your work? Write a number.
2. Does any of them write to it without the owning team knowing?
3. Is there a column that everyone reads and nobody can say who fills in?

In Maré Mansa's sample workload, the declared list had five accesses. The experiment that follows finds more, with the same four systems.

# rodar
## Measure first: who reads and who writes, according to the database itself
Asking the teams is useful and not enough. The database knows more than they do, because every query goes through it. The program below builds Maré Mansa's database on your machine and puts an inspector at the door.

SQLite offers that inspector ready-made. Before running a statement it compiles it, and for each table or column touched it calls a function of yours, with the action, the table, the column and, where there is one, the name of the view or trigger the access went through [@sqliteauth]. The Python module exposes the same function [@pythonsqlite]. Its intended use is to block dangerous statements. Here it only takes notes.

```python rodar
import sqlite3

SCHEMA = """
create table rooms (number integer primary key,
  status text, rate integer, guest_id integer);
create table bills (id integer primary key,
  room integer, amount integer);
create table guests (id integer primary key,
  name text, document text);
create table history (room integer, status text);
create view occupancy as
  select number, status from rooms;
create trigger keeper after update of status on rooms
begin
  insert into history values (new.number, new.status);
end;
create table accesses (system text, tbl text,
  col text, action text, via text);
"""
WORKLOAD = [
    ("bookings", "update rooms set status = 'taken', guest_id = 7 where number = 12"),
    ("bookings", "insert into guests (name) values ('Ana')"),
    ("cleaning", "update rooms set status = 'free' where number = 12"),
    ("cleaning", "select name from guests where id = 7"),
    ("billing", "insert into bills (room, amount) select number, rate from rooms"),
    ("reports", "select sum(amount) from bills"),
    ("reports", "select count(*) from occupancy where status = 'free'"),
]
READS = sqlite3.SQLITE_READ
WRITES = {sqlite3.SQLITE_INSERT, sqlite3.SQLITE_UPDATE, sqlite3.SQLITE_DELETE}


def measure():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript(SCHEMA)
    seen = []
    for system, statement in WORKLOAD:

        def inspector(action, tbl, col, database, via):
            if action == READS or action in WRITES:
                kind = "reads" if action == READS else "writes"
                seen.append((system, tbl, col or "*", kind, via or "direct"))
            return sqlite3.SQLITE_OK

        db.set_authorizer(inspector)
        db.execute(statement)
    db.set_authorizer(None)
    db.executemany("insert into accesses values (?, ?, ?, ?, ?)", seen)
    return db


db = measure()
print("WHO USES EACH TABLE")
for row in db.execute("""
    select distinct tbl, action, system from accesses
    where tbl <> 'occupancy' order by tbl, action, system
    """):
    print("{:10} {:6} {}".format(*row))
print("ACCESSES NOBODY WROTE")
for row in db.execute("""
    select distinct system, action, tbl, via from accesses
    where via <> 'direct' and (action = 'writes'
      or via = 'occupancy') order by system
    """):
    print("{} {} {}, from inside {}".format(*row))
```

Read the first list slowly. The `rooms` table is touched by all four systems. The version made from memory, at the start of the lesson, said three.

Now the second list, which is the reason for measuring through the database. **Reports** queried a view called `occupancy`, and its code does not mention `rooms` anywhere. Anyone searching the programs for the word `rooms` would not find it. **Bookings** and **cleaning** write to `history` without knowing, because a trigger does it for them. If somebody moves `rooms` to another database, the trigger is left behind and the history stops growing, in silence.

There is one more finding, and it is not technical. Cleaning reads `guests`. Perhaps it only wants the name for a welcome note. The same table holds the person's identity document. The "Break it on purpose" section comes back to this.

::: experimento Do it with your own test database
Copy the program, swap `SCHEMA` for yours and put one statement from each system in `WORKLOAD`. Five statements per system are usually enough for a surprise. Use a test database and invented data. The inspector sees the structure of the access, not the values; even so, a statement copied from production may carry somebody's name and document inside its text.
:::

## Go down to the column: the contest is usually small
Is the whole table contested, or only part of it? The same log answers. Here it is summarised, with the columns that matter to the case.

```sql rodar
create table accesses (
  system text, tbl text, col text, action text);
insert into accesses values
  ('bookings',   'rooms',  'status',   'writes'),
  ('cleaning',    'rooms',  'status',   'writes'),
  ('reports', 'rooms',  'status',   'reads'),
  ('bookings',   'rooms',  'guest_id', 'writes'),
  ('billing',   'rooms',  'rate',     'reads'),
  ('billing',   'bills',   'amount',      'writes'),
  ('reports', 'bills',   'amount',      'reads'),
  ('bookings',   'guests', 'name',       'writes'),
  ('cleaning',    'guests', 'name',       'reads');
with uses as (
  select tbl, col,
    count(distinct system) filter (action = 'writes') as writers,
    count(distinct system) filter (action = 'reads') as readers
  from accesses group by tbl, col
)
select *, case
    when writers > 1 then 'contested'
    when writers = 0 then 'no writer seen'
    when readers > 0 then 'has readers'
    else 'private' end as kind
from uses order by writers desc, readers desc, tbl, col;
```

Only `status` is contested. It is a column, not a table, and the fix in the first pass dealt with precisely that. `guest_id` is already private to bookings. This changes the plan: instead of "separate `rooms`", the first task becomes "separate a meaning".

The last row deserves attention. Billing reads `rate`, and **nobody was seen writing to it**. Somebody sets the price. It may be a screen used once a year, a spreadsheet imported by hand, or a person with direct access. A column that is read and never written is the cheapest sign that someone is missing from your list.

## How long to look before believing the list
A one-week measurement finds what happens every week. The month-end close, the annual return and the repair someone runs when the network drops stay out.

You can work it out. If an access happens at a fixed interval of $P$ days and your window of $d$ days starts on an arbitrary day, the chance of it appearing is $\min(1, d/P)$. If it happens at random, once every $P$ days on average and with no memory, the chance is $1 - e^{-d/P}$.

The opposite question has an answer too. You looked for $d$ days and saw nothing. How often could a random access still be happening? The chance of seeing nothing in $d$ days, at a rate of $r$ per day, is $e^{-rd}$. It falls below 5% when $r > -\ln(0.05)/d \approx 3/d$. So, with 95% confidence, the rate is at most three occurrences per window.

```python rodar
from math import exp, log

rhythms = {"daily": 1, "weekly": 7, "monthly": 30, "yearly": 365}
print("window", *(f"{name:>8}" for name in rhythms), "  bound")
for days in [7, 30, 90, 395]:
    shares = [min(1, days / p) for p in rhythms.values()]
    ceiling = -log(0.05) / days
    print(f"{days:4} d", *(f"{v:8.0%}" for v in shares), f"  1 every {1 / ceiling:.0f} days")
print("random monthly, 90 days:", f"{1 - exp(-90 / 30):.0%}")
```

Thirty days catch what is monthly and fixed, and miss nine in ten of the yearly accesses. Ninety days without seeing anyone only let you say that the access, if it exists, is rarer than one a month. **A month's silence does not authorise deleting a table.** It authorises a smaller, reversible step: removing the permission for a few days and waiting for someone to complain, with the way back ready. That is more honest than deleting and faster than waiting 13 months.

The model has a flaw you need to know about. It assumes the world stays the same during the window. A process that only runs when something is on fire has no rhythm at all. For that one, ask the people in operations what they do on a bad day.

## The same measurement in a production database
SQLite is excellent for learning and poor as a mirror: it is a file, with no user accounts. On a server, the missing piece is **one account per system**. If everyone comes in with the same password, the database sees a single user, and no tool can undo that afterwards.

In PostgreSQL, the `pg_stat_statements` extension keeps one row per combination of database, user and statement shape, with the constants replaced by symbols [@pgstat]. The excerpt below is for reading. It does not run here, because it needs a server with the extension switched on.

```sql
select r.rolname as system, s.calls, s.query
from pg_stat_statements s
join pg_roles r on r.oid = s.userid
where s.query ilike '%rooms%'
order by s.calls desc;

select grantee, table_name, privilege_type
from information_schema.role_table_grants
where table_schema = 'public'
order by table_name, grantee;
```

The first query shows who **used** it. The second, who **can** use it. The difference between the two is a ready-made list of permissions to review. Three cautions:

- the extension keeps a maximum number of distinct statements, 5,000 by default, and discards the least executed when it goes over [@pgstat]. Whatever runs once a month is the first candidate to vanish;
- searching for `%rooms%` reads the text of the statement, and not what it touches. It repeats the mistake of searching the code: anyone using the `occupancy` view escapes;
- the counters per table, in `pg_stat_all_tables`, say how many reads and writes there were [@pgmon], and do not say whose.

When the question is one of audit, with a name and a date, there is the pgAudit extension, made to log access per session or per object [@pgaudit]. It produces volume, and the log itself then contains sensitive data. Switch it on for a few tables, for a set period.

## The neighbour who hardly appears and takes up almost everything
Counting accesses measures who depends on whom. It does not measure who gets in whose way. The same extension keeps the total execution time of each statement, in milliseconds [@pgstat], and the figure per system is a grouping. The numbers are invented.

```sql rodar
create table usage_log (
  system text, statement text, times integer, total_ms integer);
insert into usage_log values
  ('bookings', 'see room',            52000, 104000),
  ('bookings', 'take room',             900,   5400),
  ('cleaning', 'finish cleaning',      1100,   4400),
  ('billing',  'add up rates',          850,  17000),
  ('reports',  'occupancy of the year',  12, 540000);
select system, sum(times) as times,
  round(100.0 * sum(times) / sum(sum(times)) over (), 1)
    as pct_times,
  round(100.0 * sum(total_ms) / sum(sum(total_ms)) over (), 1)
    as pct_time,
  max(total_ms / times)::integer as worst_mean_ms
from usage_log group by system order by pct_time desc;
```

Reports made twelve queries. By number of times, that rounds to zero. By time, it took more than three-quarters of the database. Bookings is the opposite: almost all of the calls, less than a fifth of the time.

Anyone looking only at the first column concludes that reports is a reader of no importance. Anyone looking at both finds that the cheapest way out may be to remove **a reader**, and not a table: a copy from the day before for the yearly report, and the operational database can breathe. No contract changes.

Execution time is not the same as waiting caused. A statement may take long because it is waiting for someone else's lock. Use the column to choose where to investigate, and confirm with the locks before accusing anyone.

## Who has to talk to whom
With the list of uses, the coupling between teams comes out of joining the table to itself.

```sql rodar
with uses(system, tbl) as (values
  ('bookings', 'rooms'), ('cleaning', 'rooms'),
  ('billing', 'rooms'), ('reports', 'rooms'),
  ('billing', 'bills'), ('reports', 'bills'),
  ('bookings', 'guests'), ('cleaning', 'guests'))
select a.system as one, b.system as other,
  string_agg(a.tbl, ', ' order by a.tbl) as because_of
from uses a join uses b
  on a.tbl = b.tbl and a.system < b.system
group by all order by one, other;
```

There are six pairs. With four systems, six is the maximum possible. **Everyone has to agree with everyone**, and `rooms` is in all six pairs, four times on its own. No architecture drawing of the guest house would show this picture, because the drawing has a cylinder in the middle and four tidy arrows.

Marcelo Cataldo and colleagues measured something close to this in a real project. When people coordinated in line with the true dependencies of the work, change requests were resolved in less time. And the dependencies that counted were the **logical** ones, taken from what changes together, far more than those visible in calls and data [@cataldo2008, abstract]. The table of pairs above is a good first list. The list of files that change together, taken from the code history, is the second.

```svg alt="On the left, four systems all linked to each other by six lines. On the right, the same four systems, with three lines reaching the owner of the table" legenda="On the left, no owner: six conversations. On the right, with an owner and a published view: three. The table is the same and so is the server."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M48 70L152 70" stroke="#fb8b8b" stroke-width="2.5"/><path d="M48 70L152 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M48 70L48 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M152 70L152 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M152 70L48 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M152 176L48 176" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="48" cy="70" r="13" fill="#6aaeff" stroke="#0f1419" stroke-width="3"/><text x="48" y="48" font-size="15" text-anchor="middle" fill="#6aaeff">bookings</text><circle cx="152" cy="70" r="13" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="152" y="48" font-size="15" text-anchor="middle" fill="#34d399">cleaning</text><circle cx="152" cy="176" r="13" fill="#f472b6" stroke="#0f1419" stroke-width="3"/><text x="152" y="210" font-size="15" text-anchor="middle" fill="#f472b6">billing</text><circle cx="48" cy="176" r="13" fill="#c084fc" stroke="#0f1419" stroke-width="3"/><text x="48" y="210" font-size="15" text-anchor="middle" fill="#c084fc">reports</text><text x="100" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">no owner: 6</text><text x="300" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">with an owner: 3</text><path d="M200 12V232" stroke="#33404f" stroke-width="2"/><path d="M232 176L300 70" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 70L232 176"/></circle><path d="M300 176L300 70" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M300 70L300 176"/></circle><path d="M368 176L300 70" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M300 70L368 176"/></circle><circle cx="300" cy="70" r="16" fill="#6aaeff" stroke="#0f1419" stroke-width="3"/><text x="300" y="48" font-size="15" text-anchor="middle" fill="#6aaeff">bookings</text><circle cx="232" cy="176" r="13" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="232" y="210" font-size="15" text-anchor="middle" fill="#34d399">cleaning</text><circle cx="300" cy="176" r="13" fill="#f472b6" stroke="#0f1419" stroke-width="3"/><text x="300" y="230" font-size="15" text-anchor="middle" fill="#f472b6">billing</text><circle cx="368" cy="176" r="13" fill="#c084fc" stroke="#0f1419" stroke-width="3"/><text x="368" y="210" font-size="15" text-anchor="middle" fill="#c084fc">reports</text></svg>
```

::: teorema An owner swaps a count that grows with the square for one that grows in a line
If $k$ systems use a table and any of them may change what the others depend on, there are $k(k-1)/2$ pairs that have to understand each other. If only one changes it, and publishes a contract, there are $k-1$.
:::

::: demonstracao
With no owner, a change may start from any system and reach any other. Each unordered pair of distinct systems is a possible dependency, and there are $\binom{k}{2} = k(k-1)/2$ of them. With an owner, change starts only from that system, and each of the other $k-1$ depends on it and on nobody else. The readers do not depend on one another, because none of them alters what another reads.
:::

With 4 systems, the swap is 6 for 3. With 10, it is 45 for 9. The count holds as long as the owner publishes a contract and respects it. If the contract changes every week, the $k-1$ conversations become $k-1$ fires.

# linhas
## The view survives when the change does not erase the answer
This lesson's decision tells the other systems to read through a view published by the owner. Why does a view protect, and how far? Start by seeing it work. The owner split `status` into two columns, as in the fix of the first pass. The old readers still ask for `status`.

```sql rodar
create table rooms_base (
  number integer, taken boolean, clean boolean, rate integer);
insert into rooms_base values
  (11, false, true, 90), (12, true, true, 90),
  (13, false, false, 120), (14, true, false, 90);
create view rooms as
select number,
  case when clean and not taken then 'free'
       else 'taken' end as status,
  rate
from rooms_base;
select number, status, rate from rooms order by number;
```

The table changed its name and its shape. Anyone asking for `rooms` receives the same three columns as before. The old name has become a door, with a different room behind it.

Now the general rule. In [aula:reversivel], a database change is a function $f$, which takes each old content to a new content, and the way back exists if, and only if, $f$ does not confuse two contents. For a reader, that demand is too high. A reader does not need the whole old database. A reader needs **their question**.

::: teorema When a reader survives the change
Let $f: A \to B$ be the change and $q: A \to C$ a reader's question about the old content. There is a view $v$, defined on the new contents that came from old ones, with $v(f(a)) = q(a)$ for every $a$, if, and only if,
$$ f(a) = f(a') \implies q(a) = q(a') $$
for every pair of old contents $a$ and $a'$.
:::

::: demonstracao
Suppose $v$ exists and $f(a) = f(a')$. Then $q(a) = v(f(a)) = v(f(a')) = q(a')$.

Now suppose the condition. For each $b$ in $f(A)$, choose any $a$ with $f(a) = b$ and define $v(b) = q(a)$. The definition does not depend on the choice: if $a'$ also leads to $b$, the condition gives $q(a') = q(a)$. By construction, $v(f(a)) = q(a)$.
:::

Two extreme cases help you feel the theorem. If the reader asks for everything, $q$ is the identity, and the condition becomes "$f$ confuses nothing": it is the theorem of the way back, from the other lesson. If the reader only wants to know how many rooms the guest house has, almost any change will do.

**A change that loses information may be safe for one reader and fatal for another.** So "is this change compatible?" is an incomplete question. It has to say for whom.

## A compatibility test that fits in one query
The condition of the theorem is checked by grouping. Gather the old contents that fall into the same new content and count how many different answers the reader had. If there is more than one, that reader's view does not exist.

In the example, somebody proposes swapping the room's four statuses for a single field, `sellable`, true or false.

```sql rodar
with before(state) as (
  values ('free'), ('dirty'), ('taken'), ('under repair')
), after as (
  select state, state = 'free' as sellable from before
), questions as (
  select sellable, 'bookings: can I sell it?' as reader,
    (state = 'free')::text as answer from after
  union all
  select sellable, 'cleaning: do I clean it?',
    (state = 'dirty')::text from after
), confusion as (
  select reader, sellable, count(distinct answer) as answers
  from questions group by reader, sellable
)
select reader, max(answers) as answers_per_new_content,
  max(answers) = 1 as view_possible
from confusion group by reader order by reader desc;
```

Bookings passes: with `sellable`, its answer is unique. Cleaning does not. "Dirty" and "under repair" became the same thing, and one calls for cleaning while the other does not. Nobody needed a meeting to find that out. They needed the list of each reader's questions, which is what the access log delivers.

```svg alt="Four old statuses on the left lead to two new values on the right. Free leads to yes; dirty, taken and under repair lead to no. The bookings question still has a single answer; the cleaning question is lost, because dirty got mixed with the others" legenda="Follow the lines. The bottom three arrive at the same place. Anyone who only asks whether they can sell does not notice. Anyone who asks whether they must clean has lost the answer."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="74" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">before</text><text x="312" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">sellable</text><rect x="14" y="38" width="120" height="38" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="74" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">free</text><path d="M136 57L240 60" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M136 57L240 60"/></circle><rect x="14" y="88" width="120" height="38" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="74" y="113" font-size="15" text-anchor="middle" fill="#e6edf3">dirty</text><path d="M136 107L240 160" stroke="#fb8b8b" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6999999999999997s" repeatCount="indefinite" path="M136 107L240 160"/></circle><rect x="14" y="138" width="120" height="38" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="74" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">taken</text><path d="M136 157L240 160" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="3.0s" repeatCount="indefinite" path="M136 157L240 160"/></circle><rect x="14" y="188" width="120" height="38" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="74" y="213" font-size="15" text-anchor="middle" fill="#e6edf3">under repair</text><path d="M136 207L240 160" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="3.3s" repeatCount="indefinite" path="M136 207L240 160"/></circle><rect x="246" y="38" width="132" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="312" y="66" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">yes</text><rect x="246" y="138" width="132" height="44" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="312" y="166" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">no</text><text x="312" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b">which was dirty?</text></svg>
```

The test above uses a complete list of statuses. With real data, it only sees what is in the table today. **It proves that a view does not exist; it does not prove that one exists for ever.** A combination nobody has saved yet may break the rule tomorrow.

And could you write a program that decides this in general, for any set of views and any question? No. Tomasz Gogacz and Jerzy Marcinkowski proved it undecidable, already for the plainest queries, those that only join and filter by equality: given a set of views and a question, no algorithm always answers whether the views determine the result in every finite database [@gogacz2016, p. 1]. The problem had been posed thirty years earlier.

The result does not spoil your Tuesday. Particular cases are decidable, and yours usually is one. It serves to make you wary of a tool that promises to say "compatible" for any change, and to defend the habit of keeping each reader's questions as tests that run with every version.

## Writing through the view is another matter
The view solved reading. The next temptation is to let everyone write through it as well. See what the `rooms` view knows about the table behind it.

```sql rodar
with base as (
  select taken, clean,
    case when clean and not taken then 'free'
         else 'taken' end as status
  from (values (true), (false)) a(taken)
  cross join (values (true), (false)) b(clean)
)
select status, count(*) as possible_states,
  string_agg(
    (case when taken then 'guest inside' else 'vacant' end)
    || ' and ' || (case when clean then 'clean' else 'dirty' end),
    '; ' order by taken, clean) as which
from base group by status order by status;
```

Somebody writes `taken` for room 11 through the old view. Which of the three states should the database keep? The statement does not say. And `free`, which has a single state, is worse: if room 14 has a guest and is dirty, writing `free` only becomes true if the database records that the guest has left. Cleaning meant "I have finished cleaning" and would end up evicting somebody in the system.

It is the fault from the "Break it on purpose" section, back through another door. Reading goes from the detailed to the summarised, and that is a function. Writing would have to go from the summarised to the detailed, and there is more than one path.

PostgreSQL is prudent: it only accepts automatic writes on a plain view, over one table, with no join, grouping or aggregate, and a computed column is read-only [@pgview]. For the rest, somebody has to spell out by hand what each write means. The language of the Dresden group, which the lesson [aula:reversivel] presents, goes further and generates both directions. In the authors' example, evolving the schema by hand took 359 lines of SQL, against 3 in their language [@herrmann2017, p. 9 and 10]. The price is accepting the operations it knows, and this is a research prototype.

**The rule that remains is asymmetrical.** Read through a view. Write through a command of the owner's, named after what happened: `cleaning_finished(12)`, and not `status = 'free'`. The verb carries the intention the column lost.

## Ownership, in practice, is a permission
"The table belongs to bookings" written in a document is an opinion. The version that works on its own is in the database. The excerpt is for reading, in PostgreSQL.

```sql
create schema bookings authorization bookings_owner;
alter table public.rooms set schema bookings;

create view bookings.rooms_v1 as
  select number, status, rate from bookings.rooms;

grant usage on schema bookings to billing, reports;
grant select on bookings.rooms_v1 to billing, reports;
revoke all on bookings.rooms from billing, reports;
```

By default, whoever reads the view does not need permission on the table: the view owner's applies [@pgview]. That is what lets you close the table and keep the reader served. A schema works like a folder, and anyone who is not the owner only gets in if given permission to use it [@pgschemas].

The `_v1` in the name is not decoration. `create or replace view` accepts new columns at the end and refuses to change the name, order or type of the existing ones [@pgview]. The database itself already treats the view as a contract that only grows. For a real change, publish `rooms_v2` alongside, give notice, wait for use of the first to reach zero and then remove it. The step-by-step of that swap, with two versions live, is the lesson [aula:expandir].

One caution: moving the table to another schema breaks whoever calls it `public.rooms`. Change its place **after** the measurement shows every reader on the view. Or leave a view with the old name in the old place, as in the first example of this section.

## Who becomes the owner of a column that two teams write
The `alter table` above takes a second. Before it, somebody has to decide **who** `bookings_owner` is. When there are two candidates, the permission becomes a decision about people. The case is composite and fictional, with invented numbers.

A factory that makes furniture to order keeps its orders in one table. This is the history of a single row, the wardrobe in order 1,187:

| Who wrote to `delivery` | Value | What it meant |
|---|---|---|
| Day 3, Sales | day 30 | "it's what I promised the customer" |
| Day 9, Production | day 41 | "it's what the queue allows" |
| Day 10, Sales | day 30 | "the customer rang, and we agreed on 30" |
| Day 16, Production | day 41 | "the wood only arrives on day 35" |

The column held two true pieces of information, one rubbing out the other. In thirty days there were 312 writes, 118 from Sales and 194 from Production. Kenji, who looks after the database, proposed what this lesson teaches: one owner. And both of them wanted to be it.

Evandro, from Sales, argues that the date is a promise, and he is the one who promises. Marli, from Production, argues that the date is a calculation, and she is the one who knows the queue. Each has already had to explain to a customer a date that the other had written. Neither of them made the problem up.

### The separation shows what the column was hiding
Kenji swaps the dispute for two columns: `promised`, written only by Sales, and `forecast`, written only by Production. The day before publishing, he compares the two. Of the 240 open orders, 38 have a promise earlier than the forecast, 16% of the total. The delay had always existed. While there was one column, it showed up for a few days and vanished with the next write.

The new screen was going onto the dashboard of Ivete, who owns the factory. Evandro asks Kenji to wait. "It will look as if I lie to customers." Marli wants to publish now. "I've been warning you for two years."

Both requests are reasonable. Publishing at once protects the 38 customers and puts one person in the dock for a defect that belonged to the table. Waiting gives Evandro the chance to put right what is his and turns Kenji into someone who knows about a delay and keeps quiet. He picks a middle way, and tells all three in the same message: Ivete learns today that there are 38 cases and that the full list comes out in four weeks; until then, Evandro and Marli go through them order by order, together, on Tuesdays.

By the deadline, 11 orders fitted their date after a swap in the queue. Thirteen customers were told and accepted another one. And **14 ran late without a warning**, because their turn in the conversation came too late. That was the price of waiting, and those who paid it were not on the message.

### What research says about defending what feels like yours
Graham Brown, Craig Crossley and Sandra Robinson asked people about something at work that felt like theirs and, separately, heard from a colleague of each one. Where the atmosphere was one of trust, feeling like an owner came with **less** defending of territory. And, in that same atmosphere, anyone who defended it all the same was seen as contributing less to the team [@brown2013]. We read the abstract. It is a questionnaire, with varied people and objects of work, and not tables.

The finding cuts both ways. It suggests looking after trust before handing out owners. And it warns that the label "territorial" weighs on a person, sometimes unfairly. Evandro was defending the column. He was also defending a customer who had been given a date.

**One step up.** A principal does not ask "whose table is it?". She asks how many meanings the column carries and what will become visible on the day they part, and she talks to whoever is going to appear. Ivete faces a less comfortable sum. She pays Sales per order closed and holds Production to deadlines met. Nobody in the factory answered for the distance between the two numbers, and the disputed column was the only place where they met.

::: exercicio Write the notice before the screen
You have split one column into two, and the difference between them exposes a team. The screen goes out in a week. Write the message to both teams and to whoever leads them, in up to eight sentences.
:::
::: solucao
One version: "The `delivery` column held two things: the date promised and the date forecast. Separated, they show 38 orders, out of 240, with a promise earlier than the forecast. The difference already existed, and the table rubbed it out with each write. I am asking Evandro and Marli to start tomorrow with the orders due this week. Sales will tell those customers by Friday. The full list goes onto the dashboard on the 20th, with what has been solved alongside. I do not know yet why the promises come out short. If anyone does, I want to hear it before the 20th."

**Marking, from 0 to 5.** It tells everybody the same thing on the same day (1). It attributes the defect to what the table allowed, without hiding the effect (1). It puts first the people outside who may be harmed now (2). It gives a date for full publication and says what is not known (1). A message that reaches only one of the teams loses the first point.
:::

## The contract has more in it than columns
Publishing the view answers "which fields". Readers depend on other things, and none of them appears in the `create view`. Write them on one page, next to the view. This is Maré Mansa's.

| Clause | What is written for `rooms_v1` |
|---|---|
| Owner | The bookings team; who answers and how fast |
| One row is | One existing room. A room under repair **appears**, as `taken` |
| Meaning | `free` means "can be sold now", and not "is clean" |
| Empty | `rate` never comes empty |
| Freshness | Read at the moment. In version 2, up to 5 minutes behind |
| Order | None promised |
| Load | Up to 50 reads per second per system |
| Change | A new column may appear without notice. Anything else, with 60 days |
| End | 30 September, or when use stays at zero for 35 days |

The second row prevents the most common fault. If one day the owner starts hiding the rooms under repair, no column changes, no structure test complains, and the occupancy report climbs by itself. The clause "a new column may appear" has a consequence for readers: `select *` is no longer acceptable.

The theorem covers this page as well. The reader's "question" $q$ includes how many rows come and what each value means. When the contract does not say, each reader assumes, and the set of assumptions becomes the real contract.

## View, copy or service: three doors to the same data
The view is the first door because it is the cheapest. It does not suit every reader. The difference between the three is **when** the data arriving belongs to.

Helland sums up the change with an image from physics. Inside the transaction there is a "now". Outside it, what arrives is the past, because nobody is holding the row while you read the message [@helland2005, p. 3]. A monthly statement is stable, and means the same today and in a year's time. Anything called "current" is not [@helland2005, p. 5].

| Door | The reader receives | Still tied to | Good for |
|---|---|---|---|
| View | The now, in their transaction | Same server, same maintenance window | Joining with their own data, a stage on the way out |
| Copy | The past, with a time stamp | The published format | Reports, search, work while the owner is down |
| Service | An answer to a question | The owner being up | A decision that has to hold now |

Billing wants the nightly rate to work out the bill. The rate **when**? Today's, if the price changed halfway through the stay, gives the wrong bill. It needs the price agreed at booking, which is a fact with a date. Here the view of the moment was the wrong door from the start, and nobody noticed because the price changes twice a year.

Ask every reader on the list this question: "from when is the data you need?". The answer chooses the door. The copy through events is in [aula:eventos], and saving the notice together with the change, in [aula:outbox].

## Many vetoes and nobody responsible
Go back to the pairs of the previous section. Besides meaning more conversation, they have an effect on dates. Suppose each neighbouring team can accept the change within the month with chance $p$, independently of the others. The change only goes out that month if **all** accept, and the chance is $p^{k-1}$. With $p = 0.8$, which sounds like willing people, one neighbour gives 80%; three give 51%; seven give 21%.

Economics has a name for this. With a common resource, many can **use** and nobody can block; the risk is overuse. In the symmetrical case, many can **block**, and the resource stands idle. James Buchanan and Yong Yoon showed that the two situations are symmetrical in several respects and pointed to the second as a source of waste in bureaucracies [@buchanan2000, abstract].

A database with no owner manages both at once, and this reading is the lesson's. For **reading**, the door is open and use grows without limit. For **changing**, each reader holds a veto they do not know they have. That is why the schema looks stable.

Giving it an owner does not remove the readers' veto. It turns it into a deadline: 60 days for the new version, with the old one still live. Change then depends on the calendar, and not on the busiest team.

## The coupling that only shows while the program runs
So far, we have talked about change. There is the other half: one system gets in another's way without anyone changing anything. Here, billing writes to `bills` and takes a while to finish. Bookings wants to write to `rooms`, which is **another table**.

```python rodar
import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "guesthouse.db"

    def connect():
        return sqlite3.connect(path, timeout=0, isolation_level=None)

    billing, bookings = connect(), connect()
    bookings.execute("create table rooms (number, status)")
    bookings.execute("create table bills (id, amount)")

    billing.execute("begin immediate")
    billing.execute("insert into bills values (1, 90)")
    found = bookings.execute("select count(*) from rooms")
    print("bookings reads rooms:", found.fetchone()[0], "rows")
    try:
        bookings.execute("insert into rooms values (12, 'x')")
    except sqlite3.OperationalError as error:
        print("bookings writes to rooms:", error)

    billing.execute("commit")
    bookings.execute("insert into rooms values (12, 'x')")
    print("after billing finishes: written")
    billing.close()
    bookings.close()
```

The read went through, and the write did not. SQLite locks the whole file for a writer, so two tables with no relation at all are tied to each other. It is an extreme case, and for that reason instructive: the shared resource appears in neither statement.

Servers lock rows and tables, far more finely, and the effect returns at other points. In PostgreSQL, an ordinary read takes the lightest lock, which conflicts only with the heaviest. The heaviest is the one many forms of `alter table` ask for [@pglock; @pgalter]. While a forty-minute report reads `rooms`, the column change waits. With no limit configured, it waits indefinitely [@pglock].

From this comes a practice that suits any shared database: a structural change carries a short deadline for getting its lock, with `lock_timeout`, and gives up if it fails [@pgclient]. Trying again in the small hours is better than stopping four systems at ten in the morning.

Willie Silva measured the size of this problem in a Brazilian accounting system. In 72 months, there were schema changes in 64, and 63 of those had at least one operation capable of blocking access to the data [@silva2023esquema, p. 35 and 36]. Recent research tries to take this cost out of the way. A group from Simon Fraser University and Tencent treated a schema change as an ordinary write that reaches the whole table. In an in-memory prototype the service stayed up, with a loss that often did not go beyond 10% in the other operations, even in changes that copy the data [@hu2022, p. 1 and 2]. Even if this reaches everyday databases, it solves the **waiting**. The conversation between teams is still needed.

## Separating the database does not make the system fail less
The most repeated argument for separating is isolated failure. Do the sum before using it.

Suppose a database server is up 99.9% of the time, and failures of different servers are independent. With one server for the four systems, the whole chain stops for about 8.8 hours a year. With four servers, each system stops for the same 8.8 hours, on different days.

Add up by system: 35 hours in both cases. **The amount of failure is the same. Its shape changes**: four systems stopped once, or one at a time, with four times as many calls in the night.

Now the part that tends to be forgotten. If selling a room requires all four to answer at once, the sale only works when all are up, and $0.999^4 \approx 99.6\%$. That is 35 hours a year without selling, against 8.8 before. Separation made the journey **worse**.

The gain exists on one condition: each system must be able to work without the others for a while, with a copy, a queue or a partial result. Whoever separates the database and keeps the direct call has paid the full price and taken the bad half. The independence assumption is optimistic too, because the four servers usually share a network, a supplier and the person who applies the update.

Neal Ford and colleagues list fault tolerance among the reasons to separate, and define it as part of the system staying up while another part goes down [@fordhardparts2021, p. 143-144]. The sum above doesn't contradict them. It shows what the definition leaves to you: finding out whether the part that stayed up can still sell a room.

## Three ways out, one sum
How much does it cost to stay, to tidy up or to separate? The model below is small on purpose, and the numbers are invented for the lesson. There are three teams. Each change to the table takes 10 hours of conversation per neighbouring team. With an owner and a view, only one change in four crosses the contract. Tidying up costs 60 hours plus 20 a year. Separating costs 400 hours plus 150 a year. The initial work is spread over four years.

```python rodar
def year(changes, teams=3, hours=10, contract=0.25):
    talk = changes * (teams - 1) * hours
    return {
        "as it is": talk,
        "owner and view": 60 / 4 + 20 + contract * talk,
        "own database": 400 / 4 + 150 + contract * talk,
    }


for changes in [1, 2, 6, 12, 24]:
    costs = year(changes)
    best = min(costs, key=costs.get)
    print(f"{changes:2} changes:", *(f"{h:4.0f} h" for h in costs.values()), best)
```

With up to two changes a year, leaving things as they are wins. From there on, an owner and a view. The turning point comes out of the sum: staying costs $20m$ and tidying up costs $35 + 5m$, for $m$ changes a year, so the switch pays when $m > 35/15 \approx 2.3$.

And the separate database? It **never** wins in this table, and that does not depend on the values I invented, as long as it costs more than the view. The reason is in the formula. A service has a contract too, and the share of changes that crosses it is the same. Whoever buys physical separation to reduce conversation is paying for what the view already gave.

What separation buys is something else: the neighbour's lock and long query stop being a nuisance, each system scales and chooses its technology on its own, and the permission becomes impossible to get round. If none of those three is your problem, your way out ends before the new server.

Scaling often runs first into a number few people remember, the number of connections. Four systems, with three copies each and ten connections per copy, ask for 120. If the database accepts 100, somebody waits; double the copies over a bank holiday and it is 240. Ford and colleagues treat this as a reason to separate in its own right and, before that, suggest giving each system a quota. They also warn that a quota worked out per copy loses its meaning when the copies multiply. The sign to watch is the time spent waiting for a connection [@fordhardparts2021, p. 138-143]. The numbers in this paragraph are invented.

# quebre
## An audit court that dropped its views after creating them
The most complete Brazilian case we found is in a specialisation dissertation from the Federal University of Rio Grande do Norte, of 2019. Joir Ramalho describes the overhaul of the databases at the Tribunal de Contas do Estado do Rio Grande do Norte, the state's audit court.

The starting point was a single database with every system in it. Any alteration one team made to a module could reach others [@ramalho2019, p. 16]. There were three environments for all development, and problems arose when one team altered objects or data the others also used [@ramalho2019, p. 45].

The first stage gave each new project its own database and gathered what belonged to everybody in a common one. Applications read the common data through views, with read-only permission, and each view returned the necessary fields and hid the restricted ones [@ramalho2019, p. 25, 26 and 43]. It is the design in this lesson.

And the author tells what the design cost. The views created coupling between each application database and the common one, and forced them all to live on the same instance, or to use a link between servers [@ramalho2019, p. 43]. That link, for large queries, proved unworkable [@ramalho2019, p. 44]. In the fourth stage, new projects moved to APIs. Those already running stayed on the views until somebody adjusted them [@ramalho2019, p. 46].

Three lessons, in our reading:

- **The view was a stage, and worked as a stage.** It gave access control on day one. When it became an obstacle, the team already knew who read what.
- **The view ties down the place.** The reader stops depending on the shape of the table and goes on depending on where it is. Anyone planning to separate servers needs another door.
- **The temporary stayed.** The text gives no deadline for the systems that remained on the views. There may be one; the work does not record it.

::: limite What this case does not show
It is an account by someone who took part in the overhaul. There is no before-and-after measurement: number of incidents, time to change or direct accesses left. The old system was still running when the text ended [@ramalho2019, p. 50].
:::

## A bank with 198 tables and the table not worth taking out
Alessandra Levcovitz, Ricardo Terra and Marco Tulio Valente, from two federal universities in Minas Gerais, analysed a large system at a Brazilian bank the paper does not name: 750,000 lines of C, 198 tables and about 2 million transactions a day [@levcovitz2016, p. 5].

Their method starts from the tables. Each goes to a subsystem, that is, an area of the business. Then a graph links entry points, functions and tables. An operation that has to write to tables of two subsystems in the same transaction is ruled out as a candidate to leave [@levcovitz2016, p. 3 and 4].

Two results matter here. Some tables appeared in more than one subsystem, and the subsystems owning them were set aside, because the method assumes a single party responsible per table [@levcovitz2016, p. 5 and 7]. And the clients subsystem, with **a single table**, was turned down: more than 50 functions would have to be split and more than 50 gateways created. The effort would probably exceed the gain [@levcovitz2016, p. 7].

Keep the second one. The table most mentioned in every meeting, the clients table, was the one the analysis said to leave. In the guest house it is called `guests` and scores 10 points in the "Your turn" section.

The work recommends taking out four of the five subsystems assessed. It did not follow the departure, which was left as future study [@levcovitz2016, p. 7 and 8].

## Two tables changed and seven in ten queries were hit
How much damage fits in a small change? The evolution of Wikipedia's database gives a measure. In one version of the schema, the change touched **2 of the 24 tables**. More than 70% of the query templates were affected and needed maintenance [@curino2008, p. 764].

So counting tables misleads. The weight lies in how many questions pass through them. For the same reason, the points in the first pass use systems and not columns.

The same paper tested how much can be saved with automatic rewriting and views. It took 66 query templates, written for an old version, and carried them to the later versions. Unchanged, only 16% would work. With the tool, 74% in the worst case. Rewritten by a person, 84% [@curino2008, p. 770]. The rest, which not even the person saved, recalls the theorem in the previous section: when the information is gone, no view brings it back.

## Finding who depends: what reading the code catches and misses
Searching the code is the most used route. Maule built an analyser that reads the program, works out the possible queries and says which ones a change reaches. He tested it on a commercial system with 127,000 lines and up to 101 tables, comparing with the changes the team had really made. It missed none of them, and the largest number of alerts for one change was 25 [@maule2009, p. 109 to 112].

The author is the first to put the brakes on the result. The analysis is not safe in the mathematical sense: it may leave queries out [@maule2009, p. 107]. The study covers one system. And it analyses **one** program, with the code at hand. In a shared database, the dangerous reader is the one in another repository, in a spreadsheet or in a reporting tool.

| Where to look | Catches | Misses |
|---|---|---|
| The systems' code | What has not run yet, such as the year-end close | Spreadsheets, reports, somebody's script |
| The database log | Everything that ran in the window, wherever it came from | What did not run in the window |
| Permissions | Who could use it | Whether they do, and what for |
| Asking people | The reason, and next month's plan | What they forgot or do not know |

The four rows go wrong in different places. An access confirmed by two of them is solid. An access that shows up in only one is your list of questions for the week.

## The schema nobody dares to clean up
OSCAR is an open-source electronic medical record, used in hundreds of clinics in Canada. Researchers from Belgium and Canada rebuilt ten years of its database. It went from 88 tables to 445. In the version they analysed there were no declared relationships between tables, and no documentation of the schema [@cleve2015, p. 114 and 116].

While trying to export vaccination data, they found two structures that seemed to cover the same subject. The history showed that one had replaced the other, which was kept because of old data [@cleve2015, p. 114]. Tables were hardly ever removed, because developers were reluctant to touch what others might be using [@cleve2015, p. 117].

That is the fate of the database with no owner when nobody makes a mistake. It does not explode. It **puts on weight**, and each new person takes longer to learn which of the two vaccine tables counts. In healthcare, that doubt touches people.

## When the shared database is the right choice
The last few pages showed the cost. The other side has a bill as well, and it arrives when you separate too soon.

The study of open-source microservice applications found what happens to the rules the database used to guarantee. A product is removed in one service, and the basket in another goes on pointing at it. The links between tables exist in the head of whoever wrote the program, and nothing checks them [@laigner2021, p. 7 and 8 of the arXiv version]. In the single database, one line of `foreign key` did that job, with no code in the application.

Stay with the shared database, without guilt, when most of these sentences are true:

1. **One team looks after everything**, or the teams release together anyway.
2. **A rule has to hold at the same instant** in two tables, and undoing it later is costly for someone. The ways out when it crosses services are in [aula:saga].
3. **The schema changes little**, and you asked whether that is stability or fear.
4. **One system's load does not get in another's way**, measured and not assumed.
5. **The organisation has nobody to run more databases.** A backup nobody has tested on four servers is worse than on one.
6. **It is a crossing with a date.** The common database holds the present while the new border forms.

Shopify is a public example of the middle of the road. With more than a thousand people having worked on the same code, the company turned down a switch to microservices. It chose to separate by domain inside the same program: each part with a public door and **exclusive ownership of its data**. An internal tool tracked how much each part still broke the border [@shopify2019]. The account is the company's own, from 2019, written with the work under way, and it says the team could not finish alone, since it depended on specialists from each area.

## What gets lost on the way, measured
If the decision is to separate, the foreign key between `bills` and `rooms` ceases to exist on moving day. Somebody removes room 13, which has become a store cupboard. The old database would have refused. The two new ones accept.

```sql rodar
create table rooms (number integer);
insert into rooms values (11), (12), (14);
create table bills (id integer, room integer, amount integer);
insert into bills values
  (1, 11, 180), (2, 12, 90), (3, 13, 240), (4, 13, 120),
  (5, null, 60);
select case
    when b.room is null then 'no room given'
    when r.number is null then 'points to a room that is gone'
    else 'right' end as status,
  count(*) as bills, sum(b.amount) as amount
from bills b left join rooms r on r.number = b.room
group by 1 order by bills desc, status;
```

Two bills point to a room that is gone, and one never had a room. They are different cases. The first two were born of the separation. The last already existed, and the foreign key did **not** catch it, because an empty field passes through.

Run this query before separating, to know your starting point, and every day afterwards. The money in the last column decides urgency better than the count. The habit of checking both sides every day is the lesson [aula:reconciliar].

Notice the real correction too. The owner of rooms should not **delete** a room that has had guests. It should mark it as out of use. Many foreign keys were hiding a business decision nobody had taken.

## Five ways out that lead nowhere
**The eternal view.** `rooms_v1` was created for three months and is four years old. A view with no end date is the old table under another name. Fix: the date goes in the comment of the view itself, and its use on the same chart as the direct accesses.

**The number that falls by mistake.** Direct accesses went from 40 to 3. Someone found that the teams had started using the owning system's account, which was not counted. Every measure that becomes a target gets this kind of visitor. Fix: also count **how many connections per account**, and be suspicious of the owner's account growing.

**Two owners for a while.** The new system writes to its own database, the old one goes on writing to the common one, and a process copies in both directions. When they differ, nobody knows who is right. The lessons [aula:fonteverdade] and [aula:bidirecional] exist for this reason.

**The API that is a table in disguise.** The new service offers `GET /rooms?status=free` with every column. The server is different, and the contract is the same as before, with a network in the middle. The reader needs "can I sell room 12 today?", which is another question.

**The separation without the report.** Bookings left for its own database, and the monthly report lost the join between `rooms` and `bills`. The reports team, the smallest of all, started putting it together by hand. The cost did not disappear. It moved to another desk.

## Who pays the bill nobody sees
Read that last one again. In meetings about the shared database, the teams that build systems speak. Those who **only read** tend to be left out: the person in finance with a saved query, the one in customer service with a spreadsheet linked to the database. The access log gives them a place on the list. Call them before publishing the date.

The owner of a table gains power, and that should be said aloud. They can delay a request, demand a form, charge for attention. A good agreement brings the duty with it: a response time, a minimum notice before changing, and a route for those who disagree.

And there is someone who was never in the meeting or in the spreadsheet: the guest. Cleaning was reading `guests`, the table where her identity document is. Brazil's data protection law tells organisations to limit processing **to the minimum necessary** for its purpose [@lgpd, art. 6º, III]. An account that sees the whole table because it needed a first name has a design problem. Whether it is also a legal problem is for the company's data protection officer to answer, and not for this lesson. A view with two columns solves the design one the same afternoon.

## What we did not find
We looked for a study comparing companies before and after leaving a shared database, with a measurement of time to change or of failures. We did not find one in this search, made in Portuguese and English. What exists are accounts by those who did it, analyses of one system and opinion surveys. The strength of the advice "separate the databases" comes from argument and experience. Treat it that way.

# agora
## The order of departure has a second criterion
The points in the challenge put the tables from the calmest to the hardest. There is a question they do not ask: **which tables change in the same transaction?** If a guest's arrival writes to `rooms` and `guests` together, taking one of them out cuts the operation in half.

The log of writes shows the groups. Two tables are linked when one operation writes to both, and the link is passed on. The program does the sum twice: with every operation and then only with those that happen at least twice a month. The numbers are invented.

```sql rodar
create table writes_log (
  operation text, tbl text, times integer);
insert into writes_log values
  ('guest arrival', 'rooms', 900),
  ('guest arrival', 'guests', 900),
  ('payment', 'bills', 850), ('payment', 'receipts', 850),
  ('purchase', 'products', 40), ('purchase', 'suppliers', 40),
  ('month-end close', 'rooms', 1),
  ('month-end close', 'bills', 1),
  ('new rate', 'rates', 2);
with recursive cuts(minimum) as (values (1), (2)),
linked as (
  select minimum, a.tbl as src, b.tbl as dst
  from cuts, writes_log a join writes_log b using (operation)
  where a.times >= minimum
), reach as (
  select minimum, src, dst from linked
  union
  select a.minimum, a.src, l.dst
  from reach a join linked l
    on l.minimum = a.minimum and l.src = a.dst
), groups as (
  select minimum, src as tbl, min(dst) as grp
  from reach group by minimum, src
)
select minimum as at_least_per_month,
  string_agg(tbl, ' + ' order by tbl) as leave_together
from groups group by minimum, grp
order by minimum, leave_together;
```

With every operation, four tables form one block. When you ignore what happens once a month, the block splits in two: `guests + rooms` and `bills + receipts`. **A single monthly operation was gluing them together.** The month-end close can become a process that reads both sides and settles the difference the next day. The guest's arrival, 900 times a month, cannot.

Use the two criteria together. The points say where to learn. The groups say what not to separate.

## The exit sheet, filled in
A plan for leaving fits in a table with five columns. This is Maré Mansa's, with invented numbers.

| Stage | What changes | Proof that it is done | Way back | Deadline |
|---|---|---|---|---|
| 1. Separate accounts | Each system comes in with its own | No connection through the common account in 35 days | Reactivate the common account | 31 Jan |
| 2. Owner and meaning | `status` becomes `taken` and `clean`; bookings owns it | No contested column in the log | A view with the old name | 31 Mar |
| 3. Reading through a view | Billing and reports read `rooms_v1` | Zero direct reads of `rooms` for 35 days | Give the permission back | 30 Jun |
| 4. Door closed | Direct permission removed | 13 months with no request to restore it, or the yearly job tested first | Give the permission back | 31 Jul |
| 5. Decide whether to separate | Measure locks, load and technology | A written decision, even if it is to stay | Not applicable | 30 Sep |

Three details hold the sheet up. Each stage improves the guest house even if the plan stops there. Each proof is a number the database answers by itself. And the fifth stage is a **decision**, with the option of staying written down beforehand. A plan that only accepts one ending tends to reach it without asking whether it still makes sense.

```svg alt="Direct accesses to the rooms table over six months: 40, 40, 31, 12, 3 and 0. The permission is removed after the number reaches zero" legenda="The height is the number of direct statements per day, in invented numbers. The dashed line marks when the permission goes. It comes after the zero, and not before."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M36 200H388" stroke="#94a3b8" stroke-width="2"/><rect x="44" y="56" width="34" height="144" fill="#6aaeff"/><text x="61" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">40</text><text x="61" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Jan</text><rect x="94" y="56" width="34" height="144" fill="#6aaeff"/><text x="111" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">40</text><text x="111" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Feb</text><rect x="144" y="88" width="34" height="112" fill="#6aaeff"/><text x="161" y="80" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">31</text><text x="161" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Mar</text><rect x="194" y="157" width="34" height="43" fill="#6aaeff"/><text x="211" y="149" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="211" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Apr</text><rect x="244" y="189" width="34" height="11" fill="#6aaeff"/><text x="261" y="181" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="261" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">May</text><circle cx="311" cy="194" r="5" fill="#34d399"/><text x="311" y="180" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="311" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun</text><path d="M352 60V206" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="388" y="34" font-size="15" text-anchor="end" fill="#facc15">permission</text><text x="388" y="52" font-size="15" text-anchor="end" fill="#facc15">removed</text></svg>
```

The 35 days are not magic: they cover a monthly cycle with room to spare. What is yearly does not fit in the wait, and so it has to be **provoked**. Run the yearly report on a test database, with the permission already removed, and see who complains.

## The conversation that opens the way out
The log shows the systems. Leaving depends on people, and the first message decides whether they help. Compare two versions.

*The version that closes doors:* "We have identified improper accesses by your team to the `rooms` table. Please rectify by the 15th."

*The version that opens them:* "Hi, Rita. We saw that the occupancy report uses the `rooms` table, through the `occupancy` view. We are going to split the `status` column in March and do not want to break your report. Could you tell us three things? Which question it answers. From when the data has to be. What happens if it is a day late. With that, we will publish a view for you to test first. Nothing changes without your reply by 28 February."

The second brings the fact, the reason and the date. It accuses nobody, because there is nothing to accuse: the permission existed. And it asks for exactly what the theorem needs, the reader's question.

The meeting with each reader fits in 20 minutes, with four items:

1. Show the line in the log and ask whether it is right. Sometimes the access belongs to someone who has left.
2. Ask for the question in one sentence, and not the query. The query brings columns nobody uses.
3. Ask what they **stopped doing** because of the database. That is the information no log has.
4. Agree on the test and the name of whoever runs it.

Write the answers down in text the other side can correct. A year from now, that list is worth more than the architecture drawing.

## Exercises
::: exercicio 1. Private, consumed or contested?
A repair shop has three systems. The diary writes to `jobs` and reads `parts`. Stock writes to `parts`. The till reads `jobs` and writes the column `paid` in `jobs`. Classify the two tables and the column `paid`. What is the first conversation?
:::

::: solucao
`parts` is consumed: only stock writes, and the diary reads. `jobs` is contested, because the diary and the till write to it. The column `paid`, on its own, is private to the till, if the diary never writes to it.

The first conversation is about `paid`, and it is short: it can leave `jobs` for a table of the till's, and the diary reads it if need be. After that, `jobs` has a single owner. If your answer was "separate `jobs`", you chose the big task before the small one.
:::

::: exercicio 2. The 45-day window
A quarterly access, at a fixed interval of 90 days, has what chance of appearing in a 45-day window? And if you saw zero accesses in those 45 days, what is the fastest random rhythm still plausible, with 95% confidence?
:::

::: solucao
The chance is $\min(1, 45/90) = 50\%$. It is the toss of a coin.

The fastest plausible rhythm is $-\ln(0.05)/45 \approx 0.067$ per day, or one every 15 days. Notice that the two answers use different models. The first assumes a calendar; the second, chance. The 45 days of silence do not disprove a quarterly access on a calendar.
:::

::: exercicio 3. Does the view exist?
The register keeps `full_name`. The proposed change keeps `first_name` and `last_name`, and drops the middle. For each reader, say whether a view is possible: (a) a badge, which uses the first name; (b) a contract, which uses the full name; (c) a list in surname order.
:::

::: solucao
(a) It exists: two names that become the same pair have the same first name. (b) It does not: "Ana Lima Reis" and "Ana Souza Reis" become the same pair, and the contract tells them apart. (c) It depends on the question. If the order uses only the last name, it exists. If ties are broken by the middle name, it does not.

Item (c) is the one most like real life. The person answers "I use the surname", and only the code says how ties are broken.
:::

::: exercicio 4. Proof: the change in two steps
Let $f: A \to B$ be the first step and $g: B \to D$ the second. Show that, if a reader $q$ survives the complete change $g \circ f$, then $q$ survives $f$. Show with an example that the converse fails. What does this say about plans in stages?
:::

::: solucao
Suppose that $g(f(a)) = g(f(a'))$ implies $q(a) = q(a')$. If $f(a) = f(a')$, then $g(f(a)) = g(f(a'))$, so $q(a) = q(a')$. The reader survives $f$.

The converse fails: take $f$ as the identity and $g$ constant. Every reader survives $f$, and only a reader who always gives the same answer survives $g \circ f$.

Consequence: if you checked the reader against the **final state** of the plan, the intermediate states are covered, as long as each leads to the next through a function. If you checked only the first step, you know nothing about the last. Test against the end.
:::

::: exercicio 5. Is it worth separating to fail less?
Two systems share a server that is up 99.95% of the time. The proposal is to give each its own server, of the same quality. The main screen calls both at once. Work out the hours per year the screen is down, before and after. What change in the program would make separating worthwhile?
:::

::: solucao
Before: $8760 \times 0.0005 = 4.38$ hours. After: $8760 \times (1 - 0.9995^2) \approx 8.76$ hours. It doubled.

It would be worthwhile if the screen could open with the second system down, showing what it has and saying what is missing. Then it goes back to depending on one server, 4.38 hours, and the second system stops going down with the first. How to put together that partial answer is the subject of [aula:comporapi].
:::

::: exercicio 6. The contract that changed without changing
The `rooms_v1` view returns the same three columns as ever. On Tuesday, the occupancy report fell from 78% to 71%, with no error. On Monday, bookings published a version that started showing rooms under repair, hidden until then, with the value `under repair`. In this version of the story, the contract said nothing about it. Who was wrong, and what changes so that it does not happen again?
:::

::: solucao
Looking for who was wrong leads nowhere much. Bookings broke nothing in writing, and reports had no way of knowing. What was missing was the line "one row is...".

In numbers, the report divided taken rooms by existing rooms. Out of 100 rooms, 78 were taken. Then 10 under repair came in, which do not count as taken in the report's rule: $78/110 \approx 71\%$. The whole fall comes from the denominator.

Three changes: write the clause; add to the reader's test a check on the **number of rows**, with an alert if it varies by more than 5% from one day to the next; and treat a change of population as a change of contract, with the same notice as a removed column.
:::

## A qualifying case: the readers table
Rede de Bibliotecas Vale do Sereno, a fictional network of libraries, has five systems on one database. Management wants to put `readers` in its own database by March, before the new app. There are 500 approved hours and four people. You received these sources:

| Source | What it says |
|---|---|
| The teams' inventory | Three systems use `readers` |
| Database log, 21 days | Five accounts. `state_report` appeared once; `admin`, 14 times |
| Code search | Four systems, among them `census`, which is not in the log |
| Log of writes | A loan writes to `copies` and `readers` in the same transaction, 2,000 times a day |
| Request history | 8 changes requested to `readers` in the year; 5 given up |
| Operations | Two database outages in the year, 3 hours in all, from a full disk |

Write one page: what you know, what you do not know, what you recommend and what would change your mind.

::: solucao
**What the sources say together.** The inventory is incomplete, and that is nobody's fault. `census` does not appear in 21 days, which is to be expected if it is yearly: the chance of seeing it was 21/365, close to 6%. `admin` is the most important finding. A person or a process with full access used the table 14 times, and no other source mentions it.

**What nobody knows.** What the five abandoned changes cost. Who `admin` is. What a loan writes to `readers`: if it is a counter of books, it can be calculated; if it is a block, it has to hold at once.

**Three defensible recommendations.**

1. *Owner and view now; decide on separation in June.* It is the one best protected by the data: the transaction that runs 2,000 times a day ties the two tables together, and the outages came from the disk, which separation does not fix. Weakness: management hears "no" to March.
2. *Separate `readers` and `copies` together.* It respects the transaction and delivers a separate database. Weakness: they are the two most used tables, and little time is left for the unknown readers.
3. *Separate only `readers`, replacing the counter with a calculation.* It meets the date, if what a loan writes really is a counter. Weakness: it bets everything on a question with no answer yet. Start by answering it, in a day.

**What changes the decision.** If `admin` is a person correcting records, the first delivery is a screen for them. If the five abandoned changes held up the new app, recommendation 1 has to deliver the view in January, and not in March.

**How to mark an answer.** Two points for treating the sources as measurements with different reach, instead of choosing one. Two for noticing the transaction. Two for saying that the reason given, or the outages, is not solved by separating. Two for a recommendation with a price and a trigger. One for asking who `admin` is without accusing. One for protecting the reader who only reads. An answer that recommends separating without mentioning the loan does not pass, however well written.
:::

## To use on Monday: seven questions
1. Does each system come into the database with its own account? If not, start here.
2. Which columns have more than one system writing?
3. Which column do many people read and nobody was seen writing?
4. Who reads through a view, a trigger, a spreadsheet or a report?
5. What change have we already given up on because of this table?
6. What rule has to hold at the same instant in two tables?
7. If the plan stops halfway, what will already have improved?

## A small, workable piece of research
**Question.** Does giving a table an owner and a view reduce the time between requesting and delivering a change to it?

**Method.** Choose tables in one database. Half receive an owner and a view in a month drawn by lot; the other half, three months later. Compare delivery time before and after in each group. Drawing the date by lot separates the effect of the measure from the effect of the calendar.

**Data.** Date requested, date delivered, how many teams were consulted, requests cancelled. All of it usually exists in the ticketing tool.

**Threats.** Few tables, and so modest conclusions. The teams know they are being measured. Requests nobody made do not appear: count the abandoned ones too, by asking. And tables differ from one another, so compare each with itself before comparing groups.

**What to publish.** The protocol beforehand, the numbers afterwards, including if nothing changes. A null result here would be news.

# lembrar
## What is firm and what is still debated
**Proved.** A reader survives a change if, and only if, it does not mix two of their answers. The number of pairs that have to agree grows with the square without an owner and in a line with one. Deciding, for any views and questions, whether the views are enough is impossible in general [@gogacz2016, p. 1].

**Measured, with limited reach.** A small table change can hit most of the queries [@curino2008, p. 764]. An elementary change comes with 10 to 100 lines of code, in ten open-source projects [@qiu2013, p. 132]. Most schemas in open-source projects change little [@vassiliadis2021, p. 6].

**Reported by those who did it.** Views work as a stage and tie down the place [@ramalho2019, p. 43]. Separating by domain inside the same program is a way out used at scale [@shopify2019].

**Expert opinion.** The integration database should be avoided [@fowlerintegration]. It is advice from experienced people, with no experiment behind it.

**The lesson's inference.** The comparison with Ostrom's common resources. The idea that physical separation does not reduce conversation beyond what the view already reduces. The model is explicit, so you can disagree with the assumption instead of disagreeing with the tone.

## Three open discussions
::: aberto Is a schema standing still a sign of health or of fear?
Vassiliadis raises the conjecture that the lack of change comes from difficulty, and not from lack of need [@vassiliadis2021, p. 11]. To test it, you have to measure what did **not** happen: abandoned requests. The data sits in the ticketing tools of companies that hardly ever publish it. Threat to validity: the request nobody ever got round to writing.
:::

::: aberto Should the database look after coexistence?
The Dresden group argues that several versions of the schema should live in the database itself, with both directions generated by it [@herrmann2017, p. 1 and 2]. Prevailing practice leaves this to the teams. What is missing is how much it costs to keep many versions for years, and what happens to performance under loads other than the paper's.
:::

::: aberto What should databases offer those who separate?
Laigner and colleagues argue that part of the difficulty of microservices with data is not solved by good engineering in the teams, and ask for support from the database system, such as rules between data with different owners [@laigner2021, p. 1 and 8 of the arXiv version]. If that comes, the border between "shared" and "separate" moves.
:::

## What would make this lesson change its advice
- A study with comparable groups showing that physical separation reduces delivery time **beyond** what an owner and a view reduce.
- Everyday databases in which changing a table with four systems live is no longer a risk. The run-time cost would fall, and the conversation cost would not.
- A cheap measurement of the access that never appears in the window. Today we depend on asking.

## If you keep five sentences
1. Sharing a server is configuration. Sharing a meaning is conversation.
2. The database knows who uses it better than the teams do. Give each system an account and ask it.
3. "Is it compatible?" only has an answer when you say for which reader.
4. Read through a view and write through a command of the owner's.
5. Separating buys independence at run time. If the problem is conversation, an owner and a view solve it sooner, and for less.
