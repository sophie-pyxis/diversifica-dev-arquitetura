# ideia
## The number is a contract with the reader
Joaquina opens Fonte Clara's dashboard at eight in the morning and asks how much water the city used yesterday. She did not ask which system the answer came from. The data team knows that, that week, half the neighbourhoods live in one place and half in another. If that fact reaches Joaquina as a jump in the chart, the migration has leaked.

During a system change, three different things can move the same number. The **set of rows** that goes into the sum can change. The **rule** that turns a fact into a number can change. The **world** can change. The work of this lesson is to prevent the first, measure the second and let only the third through.

::: definicao A view over two sources, in this lesson
A named query that, for each **business fact** in the period covered, returns **one and only one** row, taken from one of two sources, by a rule that does not look at the value in the row. The rule is the **route**. The day, hour or cycle from which a piece of the data starts to be read from the other source is the **read cutover**.
:::

Three points in that definition prevent most accidents. "Business fact" forces you to say what a row stands for: a customer on a day, a delivery, a meter reading. "One and only one" is two requirements, and almost every team checks only the first. "Does not look at the value" forbids choosing the source that gave the nicer number.

The read cutover does not have to match the operational cutover either. A customer can start being served by the new system on Tuesday at 2 pm, and the dashboard can read from the new one from Wednesday onwards. Those are two decisions, with two owners. Who is in charge of each piece of data in the meantime belongs to [aula:fonteverdade].

## The three conditions came from statistics, before dashboards
Adding subtotals looks like arithmetic. In 1997 Hans Lenz and Arie Shoshani treated it as a question of correctness: when is a total worked out from parts equal to the total worked out from the facts? The original article did not open for us. Marouane Hachicha, Chantola Kit and Jérôme Darmont, of the University of Lyon, tell the story and list its three conditions: hierarchies must be **strict**, they must be **complete**, and the operation must **make sense** for that measure [@hachicha2013, p. 2-3].

Translate that to our view. The two parts are the groups, and the overall sum is the floor above.

| Condition | In a view over two sources | The defect it prevents |
|---|---|---|
| Strict | No fact is in both parts | Counting twice |
| Complete | Every fact is in some part | Losing in silence |
| Compatible | The operation can be redone from the parts | Adding distinct customers, adding averages |

Eric Simon and colleagues, from SAP and the Sorbonne, took the idea to the tools in which anyone joins tables with a mouse. In their proposal, the union of two analytic tables is a valid operation only when the two sets of keys **have no element in common** [@simon2021, p. 18]. Notice what that says about a `UNION ALL` written in a hurry: the database accepts it, the syntax is right, and the resulting table has no meaning.

## Who lives with two sources for ever
In some companies the two sources never become one, because the separation is the design. They solved our problem in production, and their solution is worth copying.

**Pinot** was born at LinkedIn to answer analytical queries from hundreds of millions of people. One of its hybrid tables joins a part loaded in batches and another fed in real time, and the two **overlap on purpose**. When a question arrives, the system rewrites it as two: the batch part answers for what came before a boundary in time, and the real-time part for what came from there on [@im2018, p. 587]. The overlap is slack. The boundary is what prevents the double sum.

**Summingbird**, at Twitter, did something similar with counts per batch. The program first consults the batch result, finds out how far it goes and fills in the rest with the recent pieces [@boykin2014, p. 1448]. The authors saw that this works only for operations that can be done in pieces and combined in any grouping. A sum qualifies. A maximum qualifies. A calculation in which each step depends on the previous one, in general, does not [@boykin2014, p. 1445 and 1449].

In a migration the overlap exists too, under other names: initial load, shadow, mirror. The lesson from both systems is the same. **Keep the overlap, and take away its right to be added up.** It is what lets you compare the two sources, and comparing is what will save the history later on.

## What stays in the neighbouring lessons
Copying the database without losing changes is in [aula:migrarbanco]. Comparing answers without affecting customers, in [aula:sombra]. Joining tables without multiplying rows, in [aula:joindup]. Settling two numbers for the same question, in [aula:conflitonumero]; agreeing on a definition, in [aula:glossario]. What it costs to keep both sides, in [aula:dualrun]. Here we keep what none of them answers: how a number gets through the whole change, and what to do when it cannot.

# imagine
## What the league's record book shows and what it hides
**Where it is right.** The final table does not tear up either book. Both stay whole, and the dividing line says which page counts. Anyone who finds an error in the old one can still look it up.

**Where it misleads.** A league changes books on one date. The migration changes customer by customer, and each one has its own dividing line. Picture twenty leagues, each changing at a different round, with one overall table on top. The dividing line becomes a **table** of lines, and that table turns into the most delicate part of the whole.

**What it hides.** The two books may count different things. Suppose the old one credited an own goal to the player who kicked it, and the new one to the opposing side. The dividing line is perfect, nobody counts twice, and the top scorer changes halfway through the season. The rest of the lesson is divided between those two problems: the line and the ruler.

# preveja
## Five bets that look safe
Before you read the right-hand column, cover it and answer. Each row is a sentence someone says in a migration meeting.

| The bet | What tends to happen |
|---|---|
| "If the total matched, the union is right." | One doubled row and one lost row cancel out. The total is the weakest test there is. |
| "We remove repeats with `UNION`." | It removes the true repeat and leaves the false one. The experiment is right below. |
| "Anyone missing from the route table stays in the old one." | The join wipes the person from **both** sides, without a message. |
| "The date is the same in both systems." | The field has the same name. One stores local time; the other, Greenwich time. |
| "The history was migrated, so the comparison with last year goes on." | The rows came across. The rule that produced them perhaps did not. |

The five have one thing in common, and this reading is the lesson's own: in all of them, the defect **raises no error**. It produces a plausible number. A program that stops at three in the morning wakes someone up. A total that is 2% too high goes onto the slide.

## `UNION` is wrong in both directions at once
The short text of the lesson warns that `UNION` works only if the values are identical. Five rows are enough to see the full damage. In the old system, customer 2 received two equal deliveries of 20 litres on day 2, and both are real. In the new one, the copy for customer 1 arrived with one extra litre on day 2.

```sql rodar
create table old_side(customer int, day int, litres int);
insert into old_side values
(1,1,10),(1,2,10),(2,1,20),(2,2,20),(2,2,20);
create table new_side(customer int, day int, litres int);
insert into new_side values (1,1,10),(1,2,11);

select 'truth' as method, 80 as litres
union all
select 'union all', sum(litres)
from (from old_side union all from new_side)
union all
select 'union', sum(litres)
from (from old_side union from new_side)
order by litres;
```

`UNION ALL` adds everything and overshoots: 101. `UNION` falls **below** the truth: 71. It deleted one of the two real deliveries, minus 20, and kept both versions of day 2 for customer 1, plus 11. The net error is 9, and it hides two errors of 20 and 11.

The cause is the question each operator asks. `UNION` asks "is there another row with these same values?". You needed to ask "is there another row about this same fact?". Only the **key** answers the second. It is also an argument for carrying the delivery's identifier into the analytical layer, even if no chart ever shows it.

# rodar
## A two-line proof about the dividing line
The lesson's view uses `<` on one side and `>=` on the other. The reason is stronger than "do not repeat the cutover day". The pair of filters decides on its own whether the view is right, for any data whatsoever.

::: teorema One source for each key
Let $A$ and $N$ be the two sources, with the same keys and at most one row per key in each. The view collects the rows of $A$ that pass filter $P$ and those of $N$ that pass filter $Q$, and both filters look only at the key. Then:

1. The view repeats no key, **whatever the data**, if and only if $P$ and $Q$ are never both true for the same key.
2. The view loses no key that exists in both sources if and only if, for every key, $P$ or $Q$ is true.
3. If both hold and the chosen source has the row, the view has exactly one row per key, and every sum over it counts each fact once.
:::

::: demonstracao
(1) If $P$ and $Q$ are never true together, a key $k$ enters through one side at most, and each side contributes one row at most. In the other direction, if both are true for some key $k$, put a row with that key in each source: the view repeats it. (2) If $P(k)$ or $Q(k)$ is true and both sources have $k$, the row enters through one of the sides. If both fail for some key, put $k$ in both sources: it disappears. (3) Combine the two items: exactly one filter holds for each $k$, the chosen source has one row with $k$, and it appears once. A sum over the view is then a sum over the keys.
:::

Two phrases in the statement deserve a magnifying glass. "**If the chosen source has the row**": the proof does not guarantee that the load has arrived. A perfect route that points at an empty table returns zero. "**At most one row per key**": if the old system already repeated rows, the view repeats them too. The route does not clean the source.

And a third one, hidden: "$P$ or $Q$ is true". In SQL a comparison has three possible answers.

## The null that wipes someone from both sides
`day < cutover` and `day >= cutover` are opposites when the cutover exists. If it is null, both comparisons give **unknown**, and the filter lets through only what is true. Item 2 of the theorem fails, and the person disappears. The theory is in [aula:null]. The effect is here. Customer 3 was entered in the route without a date, "to fill in later". Customer 4 joined last week and nobody put them in the route.

```sql rodar
create table route(customer int, cutover int);
insert into route values (1, 3), (2, 999), (3, null);
create table old_side(customer int, day int, litres int);
insert into old_side values
(1,1,10),(1,2,10),(1,3,10),(2,1,20),(2,2,20),(2,3,20),
(3,1,5),(3,2,5),(3,3,5),(4,1,8),(4,2,8),(4,3,8);
create table new_side(customer int, day int, litres int);
insert into new_side values
(1,1,10),(1,2,10),(1,3,10),(2,3,20);
create view consumption as
select o.*, 'old' as origin
from old_side o join route r using (customer)
where o.day < r.cutover
union all
select n.*, 'new' as origin
from new_side n join route r using (customer)
where n.day >= r.cutover;

select 'before the migration' as total, sum(litres) as litres
from old_side
union all
select 'in the view', sum(litres) from consumption;
```

39 litres are missing: 15 from customer 3 and 24 from customer 4. No row is repeated, so the duplicate check in the short lesson returns zero and everyone celebrates.

There are two ways out, and they say different things. Swapping the join for a `LEFT JOIN` with a default ("no route means old") keeps the dashboard standing. Forbidding nulls in the column, and making the load fail when a customer without a route appears, exposes the hole. Use both: the first in the view, so that the number does not fall, and the second as an alarm. The first one alone has a risk. A **new** customer, born in the new system, would fall into the "old" default and disappear all the same.

## Five questions the view answers about itself
The theorem becomes a set of checks. Each one has to return **zero**, every day, before the dashboard opens. The example uses the same view, with the route still faulty.

```sql rodar
create table route(customer int, cutover int);
insert into route values (1, 3), (2, 999), (3, null);
create table old_side as
select c as customer, d as day, [10,20,5,8][c] as litres
from range(1,5) t(c), range(1,4) u(d);
create table new_side as
from (values (1,1,10),(1,2,10),(1,3,11),(2,3,20))
  t(customer, day, litres);
create view consumption as
select o.* from old_side o join route r using (customer)
where o.day < r.cutover
union all
select n.* from new_side n join route r using (customer)
where n.day >= r.cutover;

select 'repeated key' as "check", count(*) as found
from (select 1 from consumption group by customer, day
      having count(*) > 1)
union all
select 'lost key', count(*)
from (select customer, day from old_side
      except select customer, day from consumption)
union all
select 'customer without a route', count(distinct customer)
from old_side anti join route using (customer)
union all
select 'route without a date', count(*)
from route where cutover is null
union all
select 'different value in the overlap', count(*)
from old_side o join new_side n using (customer, day)
where o.litres <> n.litres;
```

The second check says **that** something is missing. The third and fourth say **why**: six lost keys, three from each badly registered customer. The fifth looks at the overlap you kept and finds one day on which the sources disagree. It does not accuse anyone yet; the possible causes of a difference are in [aula:sombra].

The second check has a use-by date. It compares with the old system, and one day the old system stops receiving data. From then on, swap the reference list for a **calendar**: active customers multiplied by the days on which they should have a reading. Building that calendar takes work, because it forces a decision about what an active customer is. It is work the company will use long after the migration.

```svg alt="Four customer bands over time. In each one, the blue part is read from the old system and the green part from the new one, with the change on different days. The band for customer 3 has a hole and the one for customer 4 has a stretch covered by both" legenda="Each row is a customer. Blue: read from the old system. Green: read from the new one. The first two are right, with cutovers on different days. The third has a day with no owner; the fourth, a day with two. The total can match all the same."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="132" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="188" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="244" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="300" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="356" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="96" y="28" font-size="15" fill="#a9b7c6" text-anchor="end">day</text><text x="96" y="64" font-size="15" fill="#e6edf3" text-anchor="end">client 1</text><rect x="106" y="42" width="108" height="32" rx="4" fill="#6aaeff"/><rect x="218" y="42" width="164" height="32" rx="4" fill="#34d399"/><text x="96" y="110" font-size="15" fill="#e6edf3" text-anchor="end">client 2</text><rect x="106" y="88" width="220" height="32" rx="4" fill="#6aaeff"/><rect x="330" y="88" width="52" height="32" rx="4" fill="#34d399"/><text x="96" y="156" font-size="15" fill="#e6edf3" text-anchor="end">client 3</text><rect x="106" y="134" width="108" height="32" rx="4" fill="#6aaeff"/><rect x="274" y="134" width="108" height="32" rx="4" fill="#34d399"/><text x="96" y="202" font-size="15" fill="#e6edf3" text-anchor="end">client 4</text><rect x="106" y="180" width="164" height="15" rx="4" fill="#6aaeff"/><rect x="218" y="197" width="164" height="15" rx="4" fill="#34d399"/><rect x="218" y="134" width="52" height="32" rx="4" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><rect x="215" y="177" width="58" height="38" rx="4" fill="none" stroke="#f472b6" stroke-width="2.5"/><text x="244" y="155" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0</text><text x="244" y="236" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">2 ×</text><rect x="20" y="250" width="16" height="14" rx="3" fill="#6aaeff"/><text x="42" y="263" font-size="15" fill="#a9b7c6" text-anchor="start">old</text><rect x="104" y="250" width="16" height="14" rx="3" fill="#34d399"/><text x="126" y="263" font-size="15" fill="#a9b7c6" text-anchor="start">new</text><text x="196" y="263" font-size="15" fill="#facc15" text-anchor="start">0: no owner</text><text x="296" y="263" font-size="15" fill="#f472b6" text-anchor="start">2 ×: double</text></svg>
```

## From the outside, the cutover looks like a date; inside, it is a clock
It remains to decide **which** date the route compares. Every analytical fact carries at least two. Tyler Akidau and colleagues, at Google, separate the time at which the event happened from the time at which the system observed it. The first almost never changes; the second changes at every stage [@akidau2015, p. 1794].

In a migration the difference is cruel. The initial load writes three years of history into the new system with **last Saturday's load time**. If the route compares the load date, the whole history falls on the "after the cutover" side and goes into the sum. It is the most common version of the double sum, and the column's name helps to mislead: `created_at`.

The rule: the route compares a date that **was born with the fact and travelled with it**. The date of the reading, of the delivery, of the accounting period. If the two sources have no such field with the same meaning, the first task of the project is to create one.

## Three hours of time zone, three hours counted twice
Now suppose the date is the right one and the two systems store it in different ways. The old one writes Brasília time. The new one writes UTC, three hours ahead, which is a good standard. The cutover is "midnight on the 10th".

```sql rodar
create table route(customer int, cutover timestamp);
insert into route values (1, '2026-03-10 00:00');
create table old_side(id int, customer int, moment timestamp);
insert into old_side values
(1, 1, '2026-03-09 15:00'),
(2, 1, '2026-03-09 22:30'),
(3, 1, '2026-03-10 08:00');
create table new_side as
select id, customer,
  moment + interval 3 hour as moment
from old_side;

with v as (
  select id, 'old' as origin
  from old_side join route using (customer)
  where moment < cutover
  union all
  select id, 'new'
  from new_side join route using (customer)
  where moment >= cutover
)
select id, count(*) as times,
       string_agg(origin, ' and ' order by origin desc) as origins
from v group by id order by id;
```

Delivery 2 happened at 22:30 on the 9th. In the old system, that is before the cutover. In the new one, it says 01:30 on the 10th, after the cutover. It went in twice, with impeccable filters.

::: teorema The width of the doubled band
The same fact, which happened at instant $t$, is stored as $t$ in one source and as $t+h$ in the other, with $h$ constant. The view reads from the first what is before the cutover $c$ and from the second what is at $c$ or later. If $h>0$, the facts with $c-h \le t < c$ go in twice. If $h<0$, the facts with $c \le t < c-h$ do not go in at all. Outside those bands, each fact goes in once.
:::

::: demonstracao
A fact enters through the first source when $t<c$ and through the second when $t+h \ge c$, that is, $t \ge c-h$. With $h>0$, $c-h<c$, and the two conditions are true together exactly on $[c-h, c)$; at any other point exactly one holds. With $h<0$, $c-h>c$, and both are false exactly on $[c, c-h)$.
:::

The calculation explains why the defect passes the check. In a twenty-wave migration, each group repeats three hours, on a different date. In the end the whole base has counted three extra hours, scattered over twenty days. No day looks strange enough. With the opposite sign, three hours of each group are missing, and a shortage is even harder to see than a surplus.

The remedy has three lines. Convert **before** you compare, in a single layer, and never inside the filter. Store the cutover with its time zone written down. And test the view with an invented fact at 23:00 on the day before each wave's cutover, because the 15:00 case always passes.

## Do not cut on the last day; cut on the last closed day
Pinot's documentation has a detail that looks like excess zeal. The boundary is not the end of the batch data. It is the end **minus one day**, or minus one hour when the load is hourly [@pinotfronteira]. This lesson's reading: the last piece loaded may be incomplete, and it is better to read it from the other source, which already has it.

Twitter met the same problem by another road. Messages generated at the end of an hour turned up in the next hour's folder. The solution was to process a moving window of two hours and discard what did not belong to the batch; in their experience, the share that ran more than an hour late was negligible [@boykin2014, p. 1448].

Applied to Fonte Clara: if a day's readings finish arriving at 10 am the next day, the read cutover announced on Wednesday uses Tuesday at the latest, and only **after 10 am**. Measure the delay before you choose the margin. The query is one line: for each fact, the difference between arrival time and event time, and then the 99th percentile, which [aula:percentil] explains.

There is a trap for anyone who copies examples. The 2018 article describes the boundary as "before" on one side and "at or after" on the other [@im2018, p. 587]. The current documentation writes "up to and including" on one side and "after" on the other [@pinotfronteira]. Both forms are right, by the theorem. Anyone who takes half of each counts the boundary twice, or not at all. **Write the two filters on the same screen, at the same time.**

## The correction that arrives after the change
On day 20, a technician finds that customer 1's reading for day 2 was wrong: it was 14 litres, not 10. Day 2 is before the cutover, so the view reads it from the old system. But customer 1 is already served by the new one, and the new one is where the technician types. The view goes on showing 10.

The theorem was not broken. There is one row, from the source the route asked for. What changed was the hidden assumption that **the past stays still**. Repeated readings, refunds, cancellations and corrected invoices touch old days for weeks.

There are three answers, and the worst is not to choose.

| Choice | Gains | Costs |
|---|---|---|
| Every correction to an old day is made in the old system, even after the change | The view does not change | Someone keeps access and training on the system that is leaving |
| The new system records the correction and sends it back to the old one | People use one screen only | A copy back to build and watch |
| The correction becomes an **entry of its own**, with the day of the fact and the day of the record, and the view adds it | The history of who corrected what survives | The view gains a third part, and the key changes |

The third is the one that ages best, in this lesson's opinion, because it separates what was known on the day from what was learnt later. It also forces you to redefine the row: it stops being "the customer's consumption on the day" and becomes "a record about the customer's consumption on the day". The theorem holds again with the new key.

Before you choose, count. How many corrections a month touch days more than 30 days old? If there are three, an agreement with operations is enough. If there are three thousand, you have discovered a requirement of the migration.

# linhas
## Lines 3 and 7: the route needs to know how to go back
The lesson's `route` table keeps one day per customer. That describes a one-way journey. In month 3 of the migration, billing for customer 2 fails in the new system, and they return to the old one for two weeks. A single day cannot tell that story.

The way out is to keep **periods**. The 2011 SQL standard created rules for this and adopted a convention that is worth having even in a database without the feature: the period includes its start and **excludes its end** [@kulkarni2012, p. 35]. It is the same idea as `<` and `>=`, now with a name. The end of one period equals the start of the next, and no instant is left without an owner or with two.

| customer | start | end | origin |
|---|---|---|---|
| 2 | day 1 | day 2 | old |
| 2 | day 2 | day 3 | new |
| 2 | day 3 | open | old |

::: lema When a list of periods covers everything once
Sort a customer's periods by start, each with its start before its end. They cover each instant, from the first start to the last end, exactly once if and only if the end of each period equals the start of the next.
:::

::: demonstracao
If ends and starts coincide, the intervals $[a_1,a_2), [a_2,a_3), \dots$ are neighbours, with no common point and no space between them: each instant falls in one only. Now suppose that, somewhere, the next start is **before** the end. The instants from that start and before the end belong to both periods, and there is repetition. Suppose the next start is **after** the end. In the instants between the two, only an earlier period could be in force. It would have started before the previous period and ended after it, and the two would hold together: repetition. If there is no such period, there is a hole.
:::

The lemma becomes a query that fits in the overnight routine. Customer 2 went and came back. Customers 3 and 4 have a defect.

```sql rodar
create table route(
  customer int, start int, finish int, origin text);
insert into route values
(1, 1, 3, 'old'), (1, 3, 999, 'new'),
(2, 1, 2, 'old'), (2, 2, 3, 'new'), (2, 3, 999, 'old'),
(3, 1, 3, 'old'), (3, 4, 999, 'new'),
(4, 1, 4, 'old'), (4, 3, 999, 'new');

select customer, finish as ends, following as resumes,
       case when following > finish then 'hole'
            when following < finish then 'double' end as defect
from (
  select *, lead(start) over
    (partition by customer order by start) as following
  from route)
where following <> finish
order by customer;
```

A route with periods raises a question that the single date hid: **does customer 2's data for day 2, produced in the new system, still count after the return?** Technically, both answers are possible. If the old system received the mirror for that day, you can correct the route and pretend the customer never left. If it did not, day 2 exists only in the new one, and the route has to go on pointing there. Write the choice down. A year from now, someone will ask why that customer has one day in a different colour.

A recommendation of this lesson, with no study behind it: the route only receives new rows. Correcting a period creates a version, with the time and the name of whoever corrected it. That way you can answer "what was the dashboard showing last Monday?", which is a different question from "what do we now hold to be true about last Monday?".

## Line 9: the sum gets across, the count does not
Line 9 adds up litres by origin, and the sum of the parts gives the total. Swap `sum(litres)` for "how many customers" and the property vanishes.

```sql rodar
create table consumption as
select * from (values
(1,1,10,'old'),(1,2,10,'old'),(1,3,10,'new'),
(2,1,20,'old'),(2,2,20,'old'),(2,3,20,'old')
) t(customer, day, litres, origin);

select coalesce(origin, 'total') as origin,
       sum(litres) as litres,
       count(distinct customer) as customers,
       round(avg(litres), 1) as average
from consumption
group by rollup(origin)
order by consumption.origin desc nulls last;
```

The litres add up: 80 plus 10 makes 90. The customers do not: 2 plus 1 does not make 2. Customer 1 is in both origins, because they changed in the middle of the period. Nor does the average: the average of 16 and 10 is 13, and the true one is 15.

This is the third condition in the opening table, compatibility. It bites during a migration because the progress dashboard tends to show the numbers **by origin**, and someone always adds the two columns. The general proof about distinct people is in [aula:glossario].

| Measure | Can the pieces be combined? | What to keep for each origin |
|---|---|---|
| Sum, row count, maximum, minimum | Yes, directly | The value itself |
| Average, rate, proportion | Yes, by redoing the calculation | The numerator and the denominator |
| Distinct customers | Not from the totals | The list of keys |
| Median, percentile | Not from the totals | The rows, or a summary made for that purpose |

The last column is a design decision. If the old system is going to be switched off and only monthly totals will remain, whoever wants the median from the year before last will have no way of getting it. **Choose what to freeze by the most demanding measure, not by the most requested one.**

## Line 2: the `origin` column says how much is left, and whom to blame
The origin mark is there for investigation. It also creates a social risk. With the column in view, "the new one is giving less" becomes an argument in a meeting, when what there is is a different group of customers on each side.

The first to migrate are never a random draw. They tend to be the smallest, the internal ones, those who complain least. Comparing the average of the new system with that of the old compares **those customers** with the others. An honest comparison uses the same customer in both sources, in the overlap, or the same customer before and after, against those who did not change. How to choose the group so that this is possible is in [aula:coorte].

Show the origin to those who investigate and those who audit. On the board's dashboard it becomes a footnote with the share migrated, and you will soon see why that share needs to appear.

## The ruler changed little by little, and the chart showed growth
So far, both sides measured the same thing. Now the hard case. Fonte Clara's new meter records very low flows that the old one did not see. For the same customer, on the same day, the new one shows 4% more. Nobody used more water.

If everyone migrated in one night, the chart would show a 4% step, and someone would ask. With waves, the share migrated rises slowly. The fractions below, 10%, 40%, 70% and 100%, are the ones Australia used between October 2003 and August 2004, when it moved the interviews of its monthly labour survey onto computers [@brakel2017, p. 9]. Real use stays still at 100.

```sql rodar
create table migrated(month int, share double);
insert into migrated values
(0, 0), (1, 0.1), (2, 0.4), (3, 0.7), (4, 1);

select month,
       cast(100 * share as int) as "% in the new",
       100.0 as "real use",
       round(100 * (1 - share) + 104 * share, 1) as published
from migrated
order by month;
```

The published figure rises every month, with no jump. It is a **trend**, and it looks like a healthy business. An anomaly detector does not fire. The board buys more pumps.

::: teorema A ruler that changes in waves turns into a trend
In period $t$, true consumption is $X_t$, and the share of it already read from the new system is $p_t$. The new one measures each unit with a proportional addition $\delta$. The published number is
$$ M_t = X_t\,(1+\delta\,p_t) $$
and the published growth between $0$ and $t$ is
$$ \frac{M_t}{M_0} = \frac{X_t}{X_0}\cdot\frac{1+\delta\,p_t}{1+\delta\,p_0}. $$
With $p_0=0$, the exaggeration in the growth factor is exactly $\delta\,p_t$.
:::

::: demonstracao
The part read from the old system contributes $(1-p_t)X_t$. The part read from the new one, $p_tX_t(1+\delta)$. The sum is $X_t(1+\delta p_t)$. The ratio between two periods gives the second equality. With $p_0=0$, the second factor is $1+\delta p_t$.
:::

$p_t$ is the share of **consumption**, not the share of customers. If the first to migrate are small, "40% of customers" may be 12% of the litres. The migration's progress dashboard tends to show the wrong number for this calculation.

```svg alt="Chart of the published number over five months. The yellow line rises from 100 to 104 little by little, while the dashed blue line of real use stays at 100. A pink line shows the step there would be if everyone migrated in month 2" legenda="Blue: real use, still. Yellow: the published figure, with a migration in waves. Pink: the same effect if everyone changed in month 2. The step makes someone ask; the ramp looks like growth. The scale starts at 99."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M62 202H374" stroke="#a9b7c6" stroke-width="2"/><path d="M62 172H374" stroke="#22303d" stroke-width="1.5"/><text x="52" y="177" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M62 112H374" stroke="#22303d" stroke-width="1.5"/><text x="52" y="117" font-size="15" fill="#a9b7c6" text-anchor="end">102</text><path d="M62 52H374" stroke="#22303d" stroke-width="1.5"/><text x="52" y="57" font-size="15" fill="#a9b7c6" text-anchor="end">104</text><path d="M62 172H358" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 6"/><path d="M62 169H210V49H358" stroke="#f472b6" stroke-width="2.5" fill="none" stroke-dasharray="3 5"/><path d="M62 172.0L136 160.0L210 124.0L284 88.0L358 52.0" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="62" cy="172.0" r="5" fill="#facc15"/><text x="62" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><circle cx="136" cy="160.0" r="5" fill="#facc15"/><text x="136" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><circle cx="210" cy="124.0" r="5" fill="#facc15"/><text x="210" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><circle cx="284" cy="88.0" r="5" fill="#facc15"/><text x="284" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><circle cx="358" cy="52.0" r="5" fill="#facc15"/><text x="358" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="218" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">month of the migration</text><text x="330" y="163" font-size="15" fill="#6aaeff" text-anchor="middle">real use</text><text x="200" y="43" font-size="15" fill="#f472b6" text-anchor="end">all at once</text><text x="306" y="114.00000000000009" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">in waves</text></svg>
```

The formula is also the repair. Anyone who knows $\delta$ and $p_t$ divides the published figure by $1+\delta p_t$ and recovers $X_t$. The $p_t$ comes from the `origin` column. The $\delta$ has to be measured, and the only cheap time to measure it is **now**, while both sides still exist.

## Measure the difference while both rulers are on the table
A statistics institute changes its method every few years and cannot let the series break. Jan van den Brakel, of the Dutch institute, and Xichuan Zhang and Siu-Ming Tam, of the Australian one, gathered decades of that practice. Their first question separates two worlds [@brakel2017, p. 4].

**Is the raw data the same, and only the calculation changed?** Then recalculate. Put the past through the new rule, or the present through the old one. There is nothing to estimate.

**Is the raw data different?** New meter, new screen, new question. No calculation about the past brings back what the old meter did not record. You have to measure with both at the same time, for a period, on the same units.

Most changes of analytical platform belong to the first world, and teams act as if it were the second. If the raw readings were kept, the 2023 "new litre" is a query. If only totals were kept, it has become archaeology. Keeping the raw data during the migration is cheap next to what it prevents.

For the second world, the overlap you kept is the experiment. The three customers below were measured by both systems on the same three days.

```sql rodar
create table measured(
  customer int, day int, before int, after int);
insert into measured values
(1,1,100,104),(1,2,110,115),(1,3,90,93),
(2,1,50,50),(2,2,40,40),(2,3,60,60),
(3,1,200,212),(3,2,210,223),(3,3,190,201);

select coalesce(cast(customer as text), 'all') as customer,
       sum(before) as old, sum(after) as new,
       round(sum(after) / sum(before), 3) as ratio
from measured
group by rollup(customer)
order by measured.customer nulls last;
```

The overall ratio, 1.046, is right for nobody. For customer 2 there is no difference, and for customer 3 it is 6%. If the first wave takes customers like number 2, correcting by 1.046 **creates** an error where there was none. The ratio depends on who is measured, and so $\delta$ has to be worked out by group of similar customers, with enough people in each group. The criterion for the size comes before the measurement: what is the smallest difference that would change a decision? [@brakel2017, p. 12]

Two rules from these institutes serve a data team as they stand.

**Do not touch the new system during the comparison.** Each adjustment to the new system invalidates what has already been measured [@brakel2017, p. 11]. The temptation is great, because comparing reveals defects. Separate the phases: adjust first, with small samples; then freeze and measure.

**Decide whether you want the size or the cause.** If the meter, the reading time and the rounding all changed, comparing the whole measures the total effect with less data. To know how much belongs to each, you have to test combinations, which takes far more [@brakel2017, p. 11]. To continue the series, the total is enough. To argue with the meter's supplier, it is not.

## Three hundred days of measurement may be worth thirty
"We have ten days of thirty customers, so that is three hundred comparisons." The sentence counts rows. What the estimate needs is **different customers**.

The difference between the meters depends on the house: the slow leak, the water tank, the garden. In the same customer it repeats almost unchanged every day. Measuring the tenth day of customer 3 teaches a lot about customer 3 and almost nothing about the others.

Statistics has a calculation for this. With $n$ customers, $m$ days each and similarity $r$ between days of the same customer, the $nm$ measurements are worth
$$ n_{\text{useful}} = \frac{n\,m}{1+(m-1)\,r} $$
independent measurements. The proof, with garages in place of customers, is in [aula:coorte].

With $n=30$, $m=10$ and $r=0.9$, a value we assume for the lesson, the result is $300/9.1 = 33$. Ten times the work bought three customers.

How many customers are enough, then? Suppose the difference varies from one customer to another with a standard deviation of 5 percentage points, and that you want to know the mean within half a point, up or down, at 95%. The usual calculation gives $(1.96 \times 5/0.5)^2 = 384$ customers. If you accept a margin of one point, 96. Thirty customers give a margin of 1.8 points, almost half the 4% effect you want to correct.

| Customers measured | Margin, in points | Good for |
|---|---|---|
| 30 | 1.8 | Saying whether there is a large difference |
| 96 | 1.0 | Telling the board how big the step is |
| 384 | 0.5 | Converting published numbers |

The extra days are not useless. They show whether the difference changes at weekends, in the dry season, at the end of the month. That is a question about **time**, and it deserves a plan of its own. For a question about customers, bring more customers.

## Change the ruler once only, on an announced day
Here is the idea that saves most explanation, and it came from employment in the Netherlands. Between 2010 and 2012 the Dutch survey went through **two** changes of method in a row. Instead of showing both bumps, the institute used the parallel run to publish the new numbers **at the level of the old ruler** for the two years. At the end it changed level a single time and redid the past. The reader faced one change only [@brakel2017, p. 30]. The first hidden bump was of 55 thousand more unemployed people; the second, of 2 thousand fewer [@brakel2017, p. 31].

Translate that to Fonte Clara's twenty waves:

1. During the waves, the view delivers consumption **under the old definition**. Rows that come from the new system go through a conversion, dividing by the group's $1+\delta$, or through a calculation that the new system itself does with the old rule.
2. Beside it, without fanfare, the view delivers a second column, under the new definition, for those who want to prepare.
3. Once the last wave is over, on a date announced a month ahead, the main column becomes the new one. The history is redone as far back as it can be, and a mark appears on the chart at the point where it could not.

```sql
-- Both rulers in the same view. An example for reading.
select o.customer, o.day,
       o.litres            as litres_old_rule,
       o.litres * f.factor as litres_new_rule_estimated,
       'old'               as origin
from old_side o join route r using (customer)
join group_factor f using (segment)
where o.day < r.cutover
union all
select n.customer, n.day,
       n.litres / f.factor, n.litres, 'new'
from new_side n join route r using (customer)
join group_factor f using (segment)
where n.day >= r.cutover;
```

That excerpt does not run here, because the tables are missing. Notice the word `estimated` in the column name. A number converted by a factor is an estimate, and whoever exports it to a spreadsheet loses the footnote. The column name travels with it.

## Joining two series means choosing what to sacrifice
And when it is already too late? The company switched off the old system, kept only the totals, and the two series meet in a single year. Ángel de la Fuente, of the institute for economic analysis in Barcelona, compares the two usual joins. One keeps the **pace** of the old series and changes the level of everything. The other keeps the **starting level** and changes the pace. Both rewrite history, in different ways [@fuente2010, p. 2].

The old value for 2025 was 100. The new ruler, in the same year, gave 110.

```sql rodar
create table old_series(year int, amount double);
insert into old_series values
(2021, 80), (2022, 84), (2023, 90), (2024, 94), (2025, 100);

with link as (select 110.0 / 100 as factor, 2021 as base)
select year, amount as original,
       round(amount * factor, 1) as "keeps the pace",
       round(amount * factor ** ((year - base) / 4), 1)
         as "keeps the start"
from old_series, link
order by year;
```

Both reach 110. For 2021, one says 88 and the other says 80. Growth over four years is 25% in the first and 37.5% in the second. This is no detail: in the Spanish economy, according to the survey he quotes, keeping the pace raises the output of 1954 by more than 30% [@fuente2010, p. 2].

Each method carries an assumption about **when the error was born**. Keeping the pace assumes that the old ruler was always wrong by the same proportion. Keeping the start assumes that it was right in 2021 and got worse [@fuente2010, p. 4]. Fonte Clara's meter, blind to low flows, fits the first. A customer register that slowly went out of date fits the second. The question stops being statistical and becomes historical, and the person who answers it is the one who operated the meter.

::: teorema No join preserves everything
The old series is worth $x_T$ at the meeting point, and the new one, $y_T \ne x_T$. The values are positive. A correction that turns each old value $x$ into $g(x)$, with $g(x_T)=y_T$, and that preserves every **ratio** to the meeting point is $g(x)=x\,y_T/x_T$. One that preserves every **difference** is $g(x)=x+y_T-x_T$. The two coincide only at $x=x_T$. So if the series ever had a value different from the last one, there is no correction that preserves percentage growth and absolute growth at the same time.
:::

::: demonstracao
Preserving the ratio to the meeting point means requiring $g(x)/y_T = x/x_T$, which determines $g$. Preserving the difference means requiring $g(x)-y_T = x-x_T$, which also determines it. Equate the two: $x\,y_T/x_T = x + y_T - x_T$, or $x\,(y_T-x_T)/x_T = y_T-x_T$. Since $y_T \ne x_T$, only $x=x_T$ remains.
:::

Brazil has an example done with care. The monthly employment survey of IBGE, the national statistics institute, ended in 2016 and was replaced by another, broader one. IBGE itself had published, a year earlier, a table of the differences in method, and warned that they rule out comparison [@ibge2015, p. 2]. Sandro Sacchet de Carvalho, of the research institute Ipea, opens his note by saying that, **ideally, one should not** try to join the two into a single series, and that many studies need it all the same [@carvalho2016, p. 5]. He does not splice one directly onto the other. He uses a third, annual survey to fix the level, and the monthly one to supply the movement within the year. At the end he reports where it worked and where it did not: the unemployment rate fitted well, and the participation rate was left with problems in some stretches [@carvalho2016, p. 10-11].

Copy the method, and copy the last page. A joined series without the list of its bad stretches is a bigger promise than the calculation allows.

```svg alt="Chart from 2021 to 2025. The old series rises from 80 to 100. The new one starts at 110 in 2025. Two joins reach 110: one starts from 88 and the other from 80" legenda="Blue: the old series, as published. The green dot is the new ruler. Yellow keeps the pace and starts at 88. Pink keeps the start, at 80, and grows faster. Both can be defended, with different assumptions about when the error was born."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M58 206.0H366" stroke="#a9b7c6" stroke-width="2"/><path d="M66 187.2L136 168.4L206 140.2L276 121.4L346 93.2" stroke="#6aaeff" stroke-width="3.5" fill="none"/><path d="M66 149.6L136 128.9L206 97.9L276 77.2L346 46.2" stroke="#facc15" stroke-width="3.5" fill="none"/><path d="M66 187.2L136 158.9L206 119.6L276 88.7L346 46.2" stroke="#f472b6" stroke-width="3.5" fill="none" stroke-dasharray="8 5"/><circle cx="346" cy="46.2" r="7" fill="#34d399"/><circle cx="346" cy="93.2" r="5" fill="#6aaeff"/><circle cx="66" cy="149.6" r="5" fill="#facc15"/><circle cx="66" cy="187.2" r="5" fill="#f472b6"/><text x="56" y="154.6" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">88</text><text x="56" y="192.2" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">80</text><text x="360" y="51.19999999999999" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">110</text><text x="360" y="98.19999999999999" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">100</text><text x="150" y="88.5" font-size="15" fill="#facc15" text-anchor="middle">keeps the pace</text><text x="236" y="173.1" font-size="15" fill="#6aaeff" text-anchor="start">old series</text><text x="150" y="62.650000000000006" font-size="15" fill="#a9b7c6" text-anchor="middle">two joins:</text><text x="296" y="196.6" font-size="15" fill="#f472b6" text-anchor="middle">keeps the start</text><text x="66" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2021</text><text x="136" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2022</text><text x="206" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2023</text><text x="276" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2024</text><text x="346" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2025</text></svg>
```

# quebre
## The 56% jump is the kind defect
Adding both sides in full gives 140 instead of 90. It is an ugly mistake, and that makes it the least dangerous: someone calls the team within ten minutes. The defects in this part are the ones that stay.

| Defect | What the chart shows | Who notices |
|---|---|---|
| Whole history doubled | A big jump on load day | Anyone |
| Time zone band doubled | A little extra, on many dates | Almost nobody |
| Customer without a route | A small fall that does not recover | That customer's manager, months later |
| New ruler in waves | A trend | Whoever worked out $\delta$ |
| A double and a loss that cancel out | Nothing | Whoever checks by key |

The last row is the reason not to accept "the total matched" as proof. Two errors of the same size and opposite signs are rare by chance. They are common by construction: if the route is a day early for one group and a day late for another of the same size, the two almost cancel. The proof of how much a balance can hide is in [aula:conflitonumero].

## The history that breaks without losing a single row
The team checks: same rows, same litres, same dates. The history has been migrated. Then the manager of the North zone opens last year's report, and her number is different.

The old system kept which zone each customer was in at each time. The new one received the **current** register, with one zone per customer. Customer 7 moved from North to South in July.

```sql rodar
create table delivery(customer int, month int, litres int);
insert into delivery values
(7, 3, 100), (7, 5, 100), (7, 9, 100), (8, 3, 40), (8, 9, 40);
create table old_zone(customer int, since int, zone text);
insert into old_zone values
(7, 1, 'North'), (7, 7, 'South'), (8, 1, 'South');
create table new_zone(customer int, zone text);
insert into new_zone values (7, 'South'), (8, 'South');

select zone, sum(before) as "with the history",
       sum(after) as "with the current register"
from (
  select z.zone, litres as before, 0 as after
  from delivery d asof join old_zone z
    on d.customer = z.customer and d.month >= z.since
  union all
  select zone, 0, litres
  from delivery join new_zone using (customer))
group by zone order by zone;
```

The total is 380 either way. The North zone lost 200 litres from the first half of the year, which ended up in the South. No consumption row changed. What changed was the table **next door**.

André Barbosa Rocha described this loss in a dissertation in Paraíba, Brazil, in 2000: when the attribute is overwritten, the old value goes, and with it the possibility of comparing what each person in charge sold in their time [@rocha2000, p. 53]. Johann Eder and Christian Koncilia proposed, a year later, keeping versions of the master data itself and **mappings** between them, so that a question that crosses several periods still has a correct answer. We read only the abstract [@eder2001]. The techniques for keeping those versions are in [aula:scd].

For the structure of the tables, the choice is similar. A survey by Wided Oueslati and Jalel Akaichi, from Tunisia, separates two families: **evolving** the schema, by moving old data into the new format, or **versioning** it, by keeping both structures with their history [@oueslati2010, p. 15]. Every migration does the first by habit. The second is the one that lets you answer "how was this seen at the time?".

Four places where history tends to break this way, in this lesson's reading:

- **The register arrives only in today's state.** Zone, plan, manager, category.
- **The key changes.** The new system renumbers customers or merges two records of the same person. Without a table of who became whom, the 2022 customer and the 2026 one are strangers.
- **The date of birth changes.** `customer_since` becomes the load date. The whole company is three months old, and every retention analysis starts again.
- **The deleted disappear.** The old system flagged closed accounts; the load brought only the active ones. Historical churn goes to zero, because those who left have ceased to exist.

The last one deserves a pause. It is a known bias: looking only at survivors. The new dashboard shows marvellous retention in the past, and today's retention looks like a decline.

The test for all four is the same, and it fits in an afternoon. Take **three of last year's reports, already printed or exported**, and redo each one with the new system only. One by region, one of new customers per month, one of cancellations. Whatever does not add up tells you which story you have lost, while the old system is still on to tell it.

## The Netherlands, 2005: the ruler changed at the worst moment
Until 2004 the Dutch institute measured crime by asking people whether they had been victims, in face-to-face interviews. A budget cut ended that module. It continued as a separate survey, with part of the interviews by telephone and a redesigned questionnaire. There was no money to run both at the same time, not even at a small size.

The estimated number of offences rose strongly and unexpectedly. The responsible ministry was, at that moment, running a firm policy to reduce crime [@brakel2017, p. 7].

Put yourself in the place of whoever presents that chart. There may have been more crime. There may have been only a different survey. Both explanations fit inside the same jump, and **no later analysis separates the two with the confidence the parallel run would have given**. The institute used a time series model, for the first time, to try. That route assumes that the model describes the true evolution well: every deviation on the date of the change is attributed to the change [@brakel2017, p. 18]. An earlier article by the same author, with colleagues from the British institute, calls that route the second-best option, for when the parallel run does not fit in the budget, and points out the practical defect: the estimate improves only as new months pile up [@brakel2008, p. 126].

The most instructive part came afterwards. Later changes to that survey were **always** accompanied by a small parallel run. In 2008 the new design ran with about 6,500 people beside the 19 thousand of the regular one [@brakel2017, p. 7]. A third of the size was considered enough, on the assumption that the difference was similar across police regions.

That is a good argument to take to whoever decides the budget. You do not have to pay for two complete systems. You need a share of the customers, chosen with a criterion, measured by both sides.

::: limite What the Dutch case does not prove
It is told by the institute itself, which has an interest in showing that it learnt. The article does not say how much of the jump was crime and how much was method. And a sample survey has a sampling error that a water meter does not. The resemblance lies in the structure of the problem, not in the numbers.
:::

## A thousand datasets, and a sentence that changes on the way
New Relic, a monitoring company, published in April 2026 how it swapped its data warehouse for another format. There were more than a thousand datasets. The team wrote to both sides at the same time, demanded equality **row by row**, with no sampling, before moving any consumer, and moved the consumers gradually [@newrelic2026]. Those are three decisions this lesson defends.

Read the account as an exercise in definition too. At the beginning of the text, the saving of 35% to 52% is on annual spending on the **data platform**. Further on, the same range appears as a reduction in annual spending on the **previous supplier** [@newrelic2026]. They are not the same thing. If part of the spending only changed supplier, the second sentence is true and the first is not. The text does not show the calculation, so we do not know which one holds.

And there is what the account leaves out, being a success story written by the company that sells the tool it used: how many differences turned up, how long the double writing lasted, what was done with historical reports. Row-by-row equality settles the case in which both platforms receive the **same raw data**. Fonte Clara, with different meters, would not have that option.

## When the recent half does not reach the old one
Summingbird's authors describe a failure that every view over two sources can have. Recent results stay in memory for a limited time. In normal conditions there is slack between the end of the batch and the start of the recent part. If the batch runs very late, through overload or an outage, the recent part has already expired, and a **gap** is left between the two. The lookup then fails [@boykin2014, p. 1448].

Notice their choice: to fail. A less careful system would add up what exists and return a smaller number. **A view that cannot cover the period requested must say so, rather than answer with what it has.** On the dashboard, that becomes one line: "data complete up to 9 March, 23:59".

The opposite failure appears when the copy and the changes run together. An old row, read by the load, arrives after a newer one, and the customer goes back in time for a few minutes. The team at Netflix treats that case as a requirement of its capture system, and calls it time travel [@andreakis2020, p. 1]. The solution is in [aula:migrarbanco]. In the analytical layer, the defence is to read by the row's **version**, not by order of arrival.

## The same rule, written twice
While the migration lasts, the rule for "billable litres" exists in two programs. Someone corrects a case in the old one, because today's invoice comes from there, and makes a note to correct the new one later.

Twitter lived with this on purpose, with one version of the calculation for the batch and another for real time. The Summingbird article describes the situation as the motivation for the project: the same program written twice and maintained in parallel indefinitely [@boykin2014, p. 1441]. Their answer was to write the rule **once** and generate both executions from it.

Few migrations can do that, because the two systems speak different languages. You can come close. Leave in the two sources only the **raw data** and what is strictly local, and work out the business rule in the analytical layer, in one place only, after the view. When the rule really has to live on both sides, because of the invoice, freeze it during the waves. And treat every exception to the freeze as a change of ruler, with a date and a size.

The test that catches the divergence is cheap: a file with fifty cases, including the odd ones, and the right answer for each. It runs on both sides every night. Fifty cases chosen by someone who knows the exceptions are worth more than a million ordinary rows, because most customers never come near the rule that changed.

## The ready-made copy that leaves in September
Fonte Clara's old lake will be switched off in September. In May, the Customer Service team asked for a new dashboard, with consumption by neighbourhood. Otília, who looks after the old lake, offered help: "The `daily_consumption` table is ready. All you have to do is read it". It was true, and it was generous.

Davi, who recommends the design and manages neither team, put the two paths side by side. The durations are invented.

| | Read the ready-made table | Read the source |
|---|---|---|
| Dashboard live | 1 week | 4 weeks |
| Age of the data | One extra day | Same day |
| Rules along the way | Those Otília has added since 2017 | Those the team writes |
| In September | Redo it: 5 weeks, with the dashboard in use | Nothing |
| Total work | 6 weeks | 4 weeks |

As an argument, the table has a flaw: the first row is about tomorrow, and the last but one is about September. Gustavo, who asked for the dashboard, is judged on the first. He was not wrong to prefer it. He had a public hearing in three weeks and no screen to show.

In the author's practice, which is experience and not research, the rule is to go to the source, and not to the copy that is about to end: depending on it means booking a second migration. But the rule has two honest exceptions. The first is a past that exists only in the copy, because the source has already deleted it. Then you copy it as soon as you can, with whatever faults it has. The second is a date that will not move. Davi proposed the second, with four written conditions: the dashboard reads the ready-made table **until 30 June**; the screen says that the data is from the day before; work on reading the source starts in the same week; and the read permission **expires by itself** on the date. Gustavo had his dashboard for the hearing. The project paid with one week of work thrown away, and that was said out loud.

The permission that expires matters more than the agreement. Without it, in July the dashboard would be working, the team would be busy with something else, and the copy would have gained one more reader three months before its end.

That leaves Otília. When the calculation was redone from the source, the figures for two neighbourhoods came out 4% below hers. Davi asked, and she explained: since 2019, her routine has added an estimate for water meters that have stopped. It was not written down anywhere. She had not said so, and there was a kind explanation: nobody asked, and she assumed they knew.

There is another possible explanation, and it is worth knowing it without using it against anyone. Otília's work has an end date, and no manager had told her what would come next. Roman Kmieciak surveyed 118 IT specialists at a large Polish software company. Those who felt their jobs more under threat reported holding back more knowledge from their supervisors; those who felt supported by them, less [@kmieciak2021]. It is a questionnaire study, in a single company, of which we read the abstract. It shows that the two go together, and not that one causes the other. **Nor does it say anything about Otília.** It says something about the situation she had been put in.

Davi could promise nothing: he was not her manager. He could do three things, and he did. He told her manager that the project depended on what Otília knew, and that she had not yet heard a word about October. He put her name on the water-meter rule, in the document that would remain. And he stopped writing "the legacy lake" when the subject was the work of someone in the conversation.

::: exercicio Answer the offer
Otília writes: "The table is ready, all you have to do is read it. Why complicate things?". Answer in up to six lines, declining the path without declining the person.
:::

::: solucao
"Otília, thank you: with your table, Gustavo has something to show at the hearing, and we will use it until 30 June. After that I need to read the source, because the lake goes in September and I do not want to redo the dashboard while people are using it. What I do not have is the list of adjustments your routine makes. Could you take me through them, for an hour on Thursday? They will go into the new design with your name on them."

**Criteria.** Does it accept the useful part of the offer, with a date? Does it explain the reason by the date, and not by the quality of her work? Does it make a concrete request about what only she knows? Does it give credit in a document, and not only in the message? An answer that says "we will do it the right way" misses the point: it calls wrong the thing that kept the company going for years.
:::

A principal asks for the list of everything that reads the copy **before** announcing the end date, and freezes new readers on the same day. A director looks after a different order: talking to the people behind the system that is ending before they read the date in a schedule.

## Who answers for the strange number
When published consumption rises because of the ruler, someone gets the question. It is rarely the person who decided to migrate. It is the analyst who maintains the dashboard, the manager of the region that "got worse", the agent who explains the higher bill to a family.

Whoever earns a growth bonus during the ramp earns it for an effect they did not produce. Whoever serves the first customers migrated can be blamed for a decline that is in the meter. That changes behaviour: people learn that it is better to be in the last wave.

Two protections cost little. **Freeze the targets tied to a number whose ruler is about to change**, or work them out under the old definition until the announced day. And give notice: what changes, on what date, by how much, and whom to ask. The model for that notice is in [aula:glossario].

For the water bill there is one more point of care. A meter that starts to record what used to slip through **charges** for what it did not charge before. Technically it is more accurate. For the family, it is an increase. Saying "nothing has changed, only the measurement" would be false.

## "It only takes a change to my route on the dashboard"
Elza looks after the view at Fonte Clara. On Wednesday she receives this request from Telmo, manager of the East zone:

*"Elza, the new meters in the East are already installed and have been recording since March, in parallel. Only the service has not moved yet. Could you ask Operations to set my customers' read cutover to 1 March? You say yourselves that the dashboard's cutover need not match the operational one. It is one row per customer, and the meeting is on Friday."*

Technically, he is right about everything. And the request could ruin the view.

### What happens on Friday
The meeting compares the four zones by **loss**: the water that left the plant and turned up in no meter. All of them distribute the same amount, 1,000, and all lose 25% on the old ruler. The new meter records 4% more. The numbers are invented.

| Zone | Share already read from the new system | Measured consumption | Loss on the dashboard |
|---|---|---|---|
| North | 100% | 780 | 22% |
| Centre | 100% | 780 | 22% |
| South | 50% | 765 | 23.5% |
| East | 0% | 750 | **25%** |

The lowest loss earns the quarter's bonus. The East is the last wave, by choice of Operations. On Friday, Telmo will sit down as the worst of four equal managers.

He did not ask anyone to invent data. He asked to be measured like the others, and that is fair. It is the remedy that will not do. If one group's route changes **because of the number it gives**, the definition at the start of the lesson falls: the source has come to be chosen by the value. The following week, the South will make the same request. Later, someone will ask to go back to the old system in a bad month. And the theorem will still hold, because no row is repeated. The seven o'clock check will show zero.

### Everyone thinks it is a matter of fairness
Iracema, of the North zone, has already celebrated the 22% with her team. To her, the improvement is work: there were three drives against leaks. To touch the criterion now would be to change the rule after the match.

Linda Babcock and George Loewenstein brought together their own studies of this kind of certainty. People tend to think fair whatever favours them, and the bias comes from looking at part of the information. It gets in the way of agreements, including real negotiations between teachers' unions and school boards in Pennsylvania, and it can be reduced [@babcock1997]. We read only the abstract of the review, written by those who ran the experiments. Telmo and Iracema are sincere. That is why asking each of them "what is fair?" will bring two firm answers and no way out.

Elza takes Joaquina, the director, the same table **without the names of the zones**, and with the meter column in place of the loss. "Which of these four manages its water best?" Joaquina looks, takes her time and answers: "There is no telling". Only then does Elza show the names.

### The decision, and who was angry
The East's route does not change. What changes is the whole dashboard: until the announced date of the switch, the four zones appear **on the old ruler**, with the new meters' consumption converted and marked as estimated. All of them stand at 25%, and the quarter's bonus is suspended.

The price fell on someone who had done nothing wrong. Iracema explained to her team that the three points belonged to the meter, and lost the bonus she had promised them. She disputed the 4% factor, with a good argument: the North has more houses with gardens. Elza had to redo the sum by group. The converted number is an estimate, and somebody will always be able to quarrel with it.

::: exercicio Answer Telmo
Write the reply to Wednesday's request, in up to six lines. He needs to know what will not be done, why, and what will be done by Friday.
:::
::: solucao
"Telmo, you are right: as it stands, Friday's table compares meters, and not zones. I will not ask for your route to be changed, because it follows the operational cutover or the repair of a defect, and never the result. If I open it for one, the route becomes a negotiation. Today I am taking Joaquina a proposal to show the four zones on the old ruler. May I say that the question came from you?"

**Marking, from 0 to 5.** Recognises the unfairness, with the reason (1). Refuses the means, and not the person (1). States the rule that would apply to any zone (1). Brings a way out before the meeting (1). Asks leave to name whoever raised the problem (1).
:::

**One step up.** A principal adds a line to the view's record card, beside "Owner of the route": the two accepted reasons for changing a read cutover, and the sentence "the value is not a reason". A director reads Telmo's request as news about the bonus. Joaquina approved the waves in March and the league table in April, in two different meetings, and nobody put the two sheets side by side. Not even she did.

## The view that did not die
The last defect is success. The migration ended, the view works, nobody touches it. Three years later, a database that should be off is still paying for a licence because the view still reads from it. And someone who does not know what the route is for deletes it in a clean-up.

The lesson's short text says that the view is part of the building works. The demolition has four steps:

1. **Freeze.** Copy into a table of its own the rows the route chose from the old system, with the `origin` column and the date of the copy. Use the most demanding measure in the previous part's table to decide the level of detail.
2. **Check by key**, not by total, the frozen table against the view.
3. **Keep what explains it.** The whole route, with its versions; the conversion factors by group; the definition of each rule; the list of bad stretches. One page.
4. **Swap what lies beneath the name.** The dashboard goes on reading `consumption`. Now it is a table. Only then does the old system lose its last reader, and the calculation in [aula:dualrun] can close.

The `origin` column stays for ever. It takes up almost nothing, and it is the only witness that, in March 2026, the ruler changed.

## When to do none of this
**The change fits in one night, and both sides measure alike.** Load the history, check by key, switch the dashboard over. A route with a single cutover is a ceremony.

**Nobody uses the number to decide.** If the report is opened once a year, publish it with a notice and redo it later.

**The two sources do not speak of the same fact.** The old one records deliveries; the new one, meter readings. There is no dividing line that turns one thing into the other. Publish two series, with two names, and stop calling them both consumption.

**The past cannot be corrected, by law or by contract.** A report already delivered to a regulator or a court is not redone on your own initiative. The accounting rules for a change of policy and the correction of errors are summarised in [aula:conflitonumero]; for your case, call a qualified person.

# agora
## The view's record card, filled in
One page, written before the first wave and kept after the last. The values are Fonte Clara's and are invented.

| Field | What is written |
|---|---|
| Fact | Litres used by one customer on one day |
| Key | Customer and day of the reading, in Brasília time |
| Sources | Old metering, until it is switched off; new metering, from the load onwards |
| Route | Periods per customer, excluding the final day; only receives new rows |
| Owner of the route | Operations. Data only reads it |
| Date compared | Day of the reading, converted before the filter |
| Margin | One closed day, after 10 am; 99% of readings arrive within 6 hours |
| Customer without a route | Appears as "no origin" and sets off an alarm; the dashboard shows the total with a notice |
| Difference in the ruler | 1.00 in flats, 1.06 in houses with a garden; measured in 300 customers for 30 days |
| Published definition | The old one, until 30 June; the new one, from 1 July |
| Checks | Repeated, lost, without a route, route without a date: zero every day at 7 am |
| What will be frozen | Customer, day, litres, zone at the time, origin |
| End | The view becomes a table on 31 August. Responsible: Elza |

The field that causes most discussion is "published definition". Take it to the board with both options and the chart of the ramp. It is a decision for those who read the number, not for those who work it out.

## Exercises
::: exercicio 1. Which filter is missing?
One view uses `day <= cutover` for the old system and `day > cutover` for the new. Another uses `day < cutover` and `day > cutover`. A third, `day <= cutover` and `day >= cutover`. Say, for each, what happens to the cutover day. Which would you approve?
:::
::: solucao
In the first, the cutover day is read from the old system: the filters are opposites, and the view is right. In the second, the cutover day passes neither, and item 2 of the theorem fails: one day lost per customer. In the third, it passes both, and item 1 fails: one day counted twice. Approve the first, if the word "cutover" is defined as "last day of the old system". The lesson uses the other convention, "first day of the new one". Both work. The danger is a route filled in with one and a view written with the other: each customer is then read from the wrong source for one day, with no repetition and no loss. Only a comparison with operations finds it.
:::

::: exercicio 2. Nine in the evening
The old system stores UTC. The new one stores Brasília time, three hours behind. The cutover is at midnight, compared without conversion. What happens, and to which times in Brasília?
:::
::: solucao
Use the old system's time as $t$. The new one stores $t-3$, so $h=-3$. By the theorem, facts with $c \le t < c+3$ do not go in. In UTC, those are from midnight to 3 am on the cutover day. In Brasília, they are from 9 pm to midnight on the day **before**. The evening's consumption, which tends to be high, disappears. Nobody sees a repeated row, because there is none.
:::

::: exercicio 3. The ramp, with real growth
Real consumption grew by 1% in the period. The share migrated went from 0 to 60% of the litres. The new system measures 5% more. How much growth does the dashboard publish? If the board knows only that "60% of customers" have migrated, and they use 30% of the litres, what mistake does it make when correcting?
:::
::: solucao
$1.01 \times (1 + 0.05 \times 0.6) = 1.01 \times 1.03 = 1.0403$. The dashboard publishes 4.0%, and 1% is real.

In the second situation, with 30% of the litres in the new system, the published factor would be $1.01 \times 1.015 = 1.02515$. Whoever corrects with 60% divides by $1.03$ and gets $0.9953$: they conclude that consumption **fell** by 0.5%, when it rose by 1%. The sign flipped because the weight used was that of customers, not that of litres.
:::

::: exercicio 4. What to freeze
Fonte Clara is going to switch off the old system. Four requests: total consumption per month; average per customer per month; how many different customers used water in the year; median consumption by zone and quarter. Someone proposes keeping a table with the total and the number of customers, by zone and month. Which requests does it meet?
:::
::: solucao
The first, by adding the zones. The second, by dividing the sum of the totals by the sum of the customers, **if** each customer is in one zone only in that month. The third, no: the same customer appears in twelve months, and adding counts includes them twelve times. The fourth, no: the median of the quarter does not come out of totals.

The table that meets them all is customer, month, zone at the time, litres. It is bigger, and still small next to the daily readings. If even that does not fit, keep the keys of those who used water in the year and a fixed sample of customers for the median, with the sample size written in the table's name.
:::

::: exercicio 5. Proof: without an overlap, the ruler and the world cannot be told apart
You have a published series in two periods. In the first, everything came from the old system; in the second, everything came from the new one. Show that no pair $(X_1/X_0, \delta)$ can be ruled out by the published data, except those that do not reproduce the observed ratio. Then say what changes if a group of customers was measured by both sides in period 1.
:::
::: solucao
With $p_0=0$ and $p_1=1$, the published ratio is $R = \frac{X_1}{X_0}(1+\delta)$. Choose any $\delta > -1$ and define $X_1/X_0 = R/(1+\delta)$. The pair reproduces $R$ exactly. There are infinitely many, and the published data, which come down to $R$ when you look at growth, do not distinguish between them. "Nothing changed in the world" and "nothing changed in the ruler" are two of those pairs.

With a group $G$ measured by both sides in period 1, the ratio between the two measurements of $G$ is $1+\delta_G$, without going through $X_1/X_0$, because consumption is the same in both. If $\delta_G$ holds for the other customers, the pair is determined. The "if" is the assumption that is left, and it is defended by the choice of the group, not by more calculation.
:::

::: exercicio 6. The test that passes
The team checks every day: the view's total equals the old system's total. For eight weeks, the difference stayed below 0.1%. Give two defects from this lesson that the test would not see, and one that it would flag without there being a defect.
:::
::: solucao
It would not see: one group with an early cutover and another with a late one, in similar volumes; and the zone replaced by the current register, which does not alter the total. It would also let through a small customer without a route, if they weigh less than 0.1%.

It would flag without a defect: the new ruler, once the share migrated grows. With $\delta = 4\%$ and 40% of the litres in the new system, the difference is 1.6%, and it is expected. The test needs to compare under the same definition, by key, and with the expected difference taken out.

There is a bigger problem hidden in the question: after the cutover, the old system's total works as a reference only if it goes on receiving everything, as a mirror.
:::

## A case with more than one defensible answer
::: exercicio 7. Qualifying question: the milk of the Vale Novo Cooperative
Vale Novo is fictional. It buys milk from 900 producers and is replacing its scales and its measuring system, in waves. Between January and April the dashboard showed a **6%** rise in the volume received. The directors' contract pays a bonus if volume grows by **5%** or more. What is known:

- In April, 40% of the volume already came from the new system.
- Thirty producers were measured by both sides for ten days. Overall, the new one gave 3% more.
- Within the thirty, the ten largest had 4.5% more. The twenty smallest, a difference close to zero.
- The coordinator says the first waves took "people of every size". The list is not in the report.
- The new system corrects volume for temperature. The old one did not.
- Eight small producers migrated in March do not appear in the route table.

Write, in up to one page, your opinion on the growth and your recommendation about the bonus and about the producers.
:::
::: solucao A defensible answer, with comments
**The calculation.** With the average difference, the factor is $1 + 0.03 \times 0.40 = 1.012$. Growth on the old ruler is $1.06/1.012 = 1.047$, or 4.7%: below the 5%. If the volume migrated belongs to the large producers, the factor is $1.018$ and the growth is 4.1%. If it belongs to the small ones, the factor is 1 and the growth is 6%.

**What decides is the list.** The bonus exists or not depending on **who** migrated. With 40% of the volume at stake, there are probably large producers among them, but that is an inference. The opinion's first request is the list of waves with each producer's volume. It already exists, in operations.

**The missing eight** pull the other way. If they migrated and are not in the route, their volume disappeared from the view, and true growth is a little higher. They are small, but the result is close to the limit. Include them before any conclusion.

**Temperature** changes the nature of the question. The new system does not measure "more": it measures another quantity, volume at a reference temperature. The 3% difference in ten days of April may be a different one in July. Ten days do not support a correction for the whole year.

**Recommendation.** Suspend the bonus decision for a short, fixed period, with the criterion written before the result is known: growth under the old definition, with the difference estimated by size band. Work out the contract under the old definition until the end of the year. Tell the producers in writing what changed in the measurement and its effect on payment, with a channel for appeal.

**Another defensible answer** is to pay on the published number, because the contract speaks of "volume received on the dashboard" and nobody gave notice that the ruler would change. That is a reading of the contract, not of the statistics. Whoever defends it has to say that the bonus pays, in part, for the change of scales.

**Marking criteria.** Factors worked out, with the three scenarios (3 points). The list of waves requested as the deciding fact (2). The missing eight treated with the right sign (1). Temperature recognised as a change of quantity, with a limit on extrapolation (2). Bonus criterion fixed before the result (1). Producers told (1). Points are lost by anyone who picks the scenario that confirms their own opinion without saying that the others exist.
:::

## A small piece of research that fits in one semester
**Question.** When Brazilian public bodies change the system or the method behind a dashboard, is the break marked where the reader sees it?

**Method.** A documentary study. Choose 20 to 30 public dashboards with a series of five years or more. For each one, look for technical notes that record a change of system, of definition or of source. Classify: a mark on the chart, a note on the same page, a note in another document, nothing. Two people classify separately, and the agreement between them is measured, as in [aula:operacional].

**Data.** Public pages and notes, with the date of access and a copy of the screen.

**Threats to validity.** Only changes that **someone recorded** get in; the silent ones stay out, and they are the most interesting. So look for unexplained jumps in the series and ask the body concerned. The choice of dashboards may favour the better known. And the absence of a note on the page does not prove that it does not exist.

**What would already be worth the work.** A table with the proportion of visible breaks and three good examples to copy.

# lembrar
## What is firm and what is a bet
**Proved here.** Opposite filters on the key give one row per fact, for any data. A clock offset of $h$ hours creates a band of $h$ hours, doubled or lost. A different ruler in waves shows up as growth of $\delta p_t$. No join preserves both ratios and differences.

**Well supported by documented practice.** Measuring with both sides for a period, without touching the new one, and changing level once only. It comes from statistics institutes with decades of use. The leap to company dashboards is an inference of this lesson.

**The opinion of those who build.** A route that only receives new rows, a one-day margin, an `origin` column for ever. They are reasonable choices, with no comparative study that we have found.

## Redo the past or mark the break?
::: debate Two duties that do not fit together
**Redo.** The institute knows the data better than any reader. If it does not publish the adjusted series, each reader will make their own, with less information [@brakel2017, p. 30].

**Mark it and leave it.** Adjusting the past assumes that the difference measured today held before. The ruler was almost always changed **because** the world changed, so the assumption is weak exactly when it is needed. Publishing only the size of the break, at the moment of the change, avoids promising what is not known, and pushes the problem onto the reader [@brakel2017, p. 29-30].

Both arguments are in the same article, and the authors do not choose for us. A rule this lesson proposes: redo as far as the **raw data** reaches; estimate backwards for a short period, under the name of an estimate; from there on, mark. Write both limits on the chart.
:::

## Open problems
::: aberto Tools that refuse the wrong sum
**State.** Simon and colleagues defined rules to track which sums remain valid after each operation, including the union, and point out that earlier work did not deal with sequences of operations [@simon2021, p. 7]. The database you use today accepts a union that repeats keys without a warning.

**How to investigate.** Implement the check for separate keys in a data transformation tool and apply it to open projects. **Measure:** how many unions have no proof of separation, and how many in fact repeat rows. **Threat:** open projects may be more careful, or less, than company ones.
:::

::: aberto A difference that changes over time
**State.** The usual methods for redoing the past assume that the difference between the rulers does not change, and the authors themselves call that assumption strong and, for long periods, often unrealistic [@brakel2017, p. 28-29].

**How to investigate.** In a change of meters with raw readings kept, measure the difference in successive windows and check for how many months yesterday's predicts today's. **What would change the conclusion:** a difference that stays stable for a whole year, in several groups, would give grounds for longer joins.
:::

## What would make this lesson change its advice
If a study showed that readers understand two series with different names well, the case for a single number would lose strength. If tools came to work out both definitions from the same raw data, at no cost, the old ruler could accompany the new one for years, and the single date would stop mattering.

## Six questions for Monday
1. What is one row of our view, in one sentence?
2. Which check would flag a customer who disappeared from both sides?
3. Was the date the route compares born with the fact, or with the load?
4. Does the same customer, on the same day, give the same value in both systems? Who measured it?
5. Which of last year's reports have we already redone with the new system only?
6. On what day does the view become a table, and who does it?

## If you keep four sentences
The right view gives **one** row per fact, and "one" is two checks: none repeated and none lost.

A total that matches is the weakest test. Check by key.

A new ruler, in waves, looks like growth. Measure the difference while both are still on the table.

Change definition once only, on an announced day, and leave a mark on the chart.
