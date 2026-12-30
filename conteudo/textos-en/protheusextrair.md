# ideia
## A copy is a claim about the source, with a time on it

The first pass showed a load that carries the deletion mark along. What is missing is a precise statement of what a copy promises. Without one, "it's right" turns into an opinion.

Call $E(t)$ the contents of the ERP table at time $t$. Each row has a record number, which doesn't change, and a state: the values of its fields and its mark, active or deleted. Call $C$ the contents of the copy.

::: definicao A copy faithful at a point in time
$C$ is faithful to $E(t)$ when, for every record number that is **active** in $C$ or in $E(t)$, the row exists on both sides, is active on both and has the same values.
:::

Two details of the definition change the work.

**The time is part of the sentence.** "The copy matches the ERP" means nothing while the ERP is moving. "The 22:00 copy matches the 22:00 ERP" can be checked.

**The definition speaks only of active rows.** A deleted row that stayed in the copy and has already left the source doesn't break the promise, as long as the copy knows it is deleted. That slack looks like a detail. It will solve the most awkward problem in this lesson, the database purge.

## Four ways of finding out what changed, known since the 1990s

Discovering changes in a system that wasn't built to report them is an old problem. In 1996, Wilburt Labio and Hector Garcia-Molina listed three ways out for that case: change the program so that it tells you, read the database log, or compare today's snapshot with yesterday's [@labio1996, p. 63]. They weren't selling the third one. They said it doesn't keep up well as data grows, and that it was still what many people were left with.

The same article comments on a fourth path, proposed ten years earlier by another team: adding two columns to each row, an address and a **time stamp**. Labio and Garcia-Molina discard it for a reason that still holds: whoever builds the analytics usually cannot touch the source tables [@labio1996, p. 65]. Protheus is a case where the owner of the tables ended up offering both columns.

| Method | In Protheus, it would be | What it doesn't see |
|---|---|---|
| Compared snapshots | Reading everything, or a range, and comparing | What changed and changed back between two readings |
| Time stamp | The `S_T_A_M_P_` field | The row that no longer exists |
| Trigger | Already what maintains the stamp | Whatever the trigger wasn't built to keep |
| Database log | A database feature, outside the ERP | What had already left the log when you read it |

The last column is the one that matters when you choose. Reading the log has its own lesson, [aula:cdc], and the watermark in general is in [aula:incremental]. Here we care about what Protheus changes in the sums. There are three things: logical deletion, the record number and a purge that removes for good.

## What TOTVS documents, and what it leaves for you to test

We read the public pages of TDN, the TOTVS technical portal, on 30 December 2026. They change without notice: check your own version.

**The mark.** `D_E_L_E_T_` holds one character: blank for an active row, an asterisk for a deleted one. The deleted row stays in the database. On deletion, a second field, `R_E_C_D_E_L_`, receives the record number, so that two deleted rows with the same unique key don't collide [@tdnqueries].

**The record number.** `R_E_C_N_O_` is the primary key of every data table, a 4-byte integer [@tdnqueries]. The number is assigned by DBAccess, the program that connects Protheus to the database. From Protheus 12, the task can move to the database itself, in tables defined that way in the dictionary [@tdnrecno].

**The time of the change.** `S_T_A_M_P_` is filled in by the database: on insert, by a default value; on **any** change, by a trigger. The time is in UTC. Rows that already existed when the field was created stay **null** until someone changes them [@tdnstamp]. There is also `I_N_S_D_T_`, with the moment of insertion [@tdnboas].

**The purge.** Physical removal happens only when someone runs the PACK command, which requires the table to be open in exclusive mode [@tdnisam].

This answers a question that many teams leave open: *does a deletion change the stamp?* From what is written, yes. Deleting in Protheus means changing two control fields, and the trigger reacts to any change. Notice that this conclusion is **the lesson's own**, put together from two pages. Neither of them says "a deletion updates `S_T_A_M_P_`" in those words. So it becomes a five-minute test, described in "Your turn", and not a certainty.

A second question still has no public answer: after a PACK, can the highest number be used again? In SQL Server, when the database itself does the numbering, Microsoft states that values are not reused [@msidentity]. For numbering done by DBAccess, we found nothing. The way out is to design a load that withstands both cases.

# imagine
## The cinema board teaches the crossing-out, and hides the eraser

Iara's story gets the main thing right: skipping the crossed-out line looks tidy and loses information. The line through the screening **is** the news.

It hides three things.

**The board has three lines.** Iara rereads everything in ten seconds. With 40 million rows, rereading everything doesn't fit in the night. Almost all the difficulty in this lesson comes from there: choosing what not to reread, and still knowing.

**Once a week someone takes an eraser to it.** The manager rubs out the crossed-out screenings to make room. If Iara saw the line on Tuesday, Wednesday's eraser makes no difference. If she didn't come on Tuesday, she arrives on Thursday and finds an empty space, the same as a space that never held a screening. No amount of attention on Thursday brings back what was missed on Tuesday.

**Nobody at the cinema minds the copy.** In a company, the crossed-out line belongs to someone. Whoever starts to see the crossings-out starts to see who makes them, and that changes relationships. We will come back to this with names and numbers.

# preveja
## "The record number only goes up, so I read from there onwards"

It is almost everyone's first idea, and it works in the demo. The copy keeps the highest number it has seen. The next night, it reads whatever comes after.

The number goes up when a row is **born**. A corrected amount and a deletion touch old rows, with old numbers. This load never goes back to them. It is excellent for a log where rows are only added, and wrong for a table of invoices or orders.

There is a second hole, less well known. When a program asks for the record number halfway through an insert, the server writes the row **already marked as deleted**, with its fields still incomplete, and removes the mark at the end. TOTVS explains why: writing an active, incomplete row could violate a unique index [@tdninsert]. If your reading sees the row in that interval, it enters the copy as deleted. The next night it is active in the ERP, and a load by number has already gone past it.

Keep the consequence, because it goes against intuition: **a marked row can become active again.** Anyone who "optimises" the load by skipping records the copy already holds as deleted loses sales.

## "At least rereading everything every night is safe"

Rereading everything repairs values and marks. It doesn't repair **absence**. The row that has left the source for good doesn't come in the reading, and a load that inserts or updates has nothing to do with what didn't come. The experiment in the next part shows a full load that is wrong for the rest of its life, for the same reason as the filtered one.

## "The total matched, so the copy is right"

The solution in "Your turn" showed equal counts with different sums. A master's dissertation from Colorado State University helps to show the size of this. Hajar Homayouni generated automatic checks for the loads of two hospitals, which had already been tested by hand with samples. She found eleven violations that nobody had seen. Two were about row counts. The other nine appeared when comparing averages and extreme values [@homayouni2018, p. 67]. It is one project, and the number is no use as a general rate. It is useful as a warning: anyone checking only quantities would have seen two.

What each check lets through, with proof, is in [aula:reconciliar].

# rodar
## Thirty nights, four rules and one purge

The program simulates a table over 30 nights. Each day 100 rows are born, 12 are corrected and 8 are marked as deleted. On night 20, maintenance removes the marked ones for good. Four loads work side by side:

- **active only:** rereads the whole table, with the report's filter;
- **new number:** reads the records above the highest one already copied;
- **stamp:** reads what changed that day, with the mark;
- **everything:** rereads the whole table, with the mark.

The `error` column compares the total of the copy's active rows with the ERP's. The values are invented. It is a simulation in Python: it doesn't reproduce Protheus, only the logic of the rules.

```python rodar
import random


def nights(purge_before_load):
    s = random.Random(15)
    erp, copies, read = {}, {}, {}
    rules = ("active only", "new number", "stamp", "everything")
    for r in rules:
        copies[r], read[r] = {}, 0
    next_id = 1
    for night in range(1, 31):
        for _ in range(100):
            erp[next_id] = [s.randint(1, 90), False, night]
            next_id += 1
        alive = [k for k, v in erp.items() if not v[1]]
        for k in s.sample(alive, 12):
            erp[k] = [erp[k][0] + 5, False, night]
        for k in s.sample(alive, 8):
            erp[k] = [erp[k][0], True, night]
        if night == 20 and purge_before_load:
            erp = {k: v for k, v in erp.items() if not v[1]}
        for r in rules:
            c = copies[r]
            top = max(c, default=0)
            batch = {
                k: list(v)
                for k, v in erp.items()
                if (r == "active only" and not v[1])
                or (r == "new number" and k > top)
                or (r == "stamp" and v[2] == night)
                or r == "everything"
            }
            c.update(batch)
            read[r] += len(batch)
        if night == 20 and not purge_before_load:
            erp = {k: v for k, v in erp.items() if not v[1]}
    right = sum(v[0] for v in erp.values() if not v[1])
    for r in rules:
        total = sum(v[0] for v in copies[r].values() if not v[1])
        print(f"{r:<12}{read[r]:>8}{total - right:>+8}")


print("purge before the load on night 20")
print(f"{'rule':<12}{'read':>8}{'error':>8}")
nights(True)
print("purge after the load on night 20")
nights(False)
```

Read the top block first, where the purge came **before** that night's load.

The "active only" rule read 42,780 rows to be wrong by 9,665. It is the second most expensive and the most wrong: each deletion, day after day, stayed active in the copy. The new-number rule is a little less wrong in value, by luck: it also misses the corrections, which here always added.

The last two are level at +358. One read 44,740 rows and the other 3,507. **Rereading everything didn't help at all.** Both have the same error: the eight rows marked on day 20 were removed before any load saw the mark. That error neither grows nor shrinks. It stays.

Now the bottom block. The only change was the order on night 20: first the load, then the purge. The error went to zero in both, and the copy became faithful with no new part.

## Why the order solves it

::: teorema A purge is harmless when the mark has already travelled
Suppose that the purge removes only marked rows. If every row marked at the source is already marked in the copy when the purge starts, then a copy that was faithful before the purge is still faithful after it.
:::

::: demonstracao
Let $x$ be a removed row. By hypothesis, it was marked at the source and was already marked in the copy. The definition of a faithful copy deals only with rows active on one of the sides, and $x$ is active on neither: at the source it no longer exists, in the copy it is deleted. The rows that weren't removed didn't change. So the condition in the definition still holds for every active row.
:::

The hypothesis "the purge removes only marked rows" comes from the description of PACK [@tdnisam]. Anyone who removes active rows from outside, directly in the database, breaks the hypothesis and the guarantee with it.

And how do you meet the second condition, if people go on working? PACK itself helps: it requires the table in exclusive mode. The safe sequence fits in one sentence: **the table closes, the load runs one last time, the check matches, the purge starts.** The price is the load's duration added to the downtime. With a load by stamp, that is minutes. With Rede Aurora's full reread, it would be 7 hours with the system closed, and nobody would accept that.

```svg alt="Two sequences: mark, load and purge leave no error; mark, purge and load leave an error that never goes away" legenda="The same three boxes in two orders. Compare where the load sits in relation to the purge."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="16" y="30" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">safe order</text><rect x="14" y="44" width="112" height="46" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="70" y="73" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">mark</text><path d="M128 67H134" stroke="#64748b" stroke-width="2.5"/><path d="M133 62L142 67L133 72Z" fill="#64748b"/><rect x="144" y="44" width="112" height="46" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="73" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">load</text><path d="M258 67H264" stroke="#64748b" stroke-width="2.5"/><path d="M263 62L272 67L263 72Z" fill="#64748b"/><rect x="274" y="44" width="112" height="46" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="330" y="73" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">purge</text><text x="200" y="114" font-size="15" fill="#34d399" text-anchor="middle">the copy already knew: no error</text><text x="16" y="150" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">order that loses</text><rect x="14" y="164" width="112" height="46" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="70" y="193" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">mark</text><path d="M128 187H134" stroke="#64748b" stroke-width="2.5"/><path d="M133 182L142 187L133 192Z" fill="#64748b"/><rect x="144" y="164" width="112" height="46" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="193" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">purge</text><path d="M258 187H264" stroke="#64748b" stroke-width="2.5"/><path d="M263 182L272 187L263 192Z" fill="#64748b"/><rect x="274" y="164" width="112" height="46" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="330" y="193" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">load</text><text x="200" y="234" font-size="15" fill="#fb8b8b" text-anchor="middle">the mark went before it travelled: fixed error</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M14 67H386"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M14 187H386"/></circle></svg>
```

## Without the order, no reading of what changed finds the gap

The opposite is worth proving too, because this is where teams keep adjusting the filter.

::: teorema A list of changes doesn't reveal a removal
No load that receives only the rows present and changed since the last reading can, in every case, tell a row that didn't change from a row that was removed.
:::

::: demonstracao
Compare two worlds. The copy is the same in both, and in it row $x$ is active. In world A, $x$ is still at the source and nobody touched it. In world B, $x$ was marked and removed between the two readings. All other rows are the same in both worlds. In world A, $x$ is not on the list, because it didn't change. In world B, it is not there because it doesn't exist. The load receives exactly the same input in both and therefore does the same thing in both. If it keeps $x$ active, it is wrong in B. If it deletes $x$, it is wrong in A.
:::

The remedy has to bring information that the list doesn't have. There are three candidates: the **complete list of record numbers**, notice that the purge is about to happen, or the database log, which keeps the removal itself.

The first is cheaper than it looks. Each number takes 4 bytes. Rede Aurora's 40 million rows make 160 MB of numbers, against the whole table with all its fields. The database can also answer from the primary key's index, without opening the rows. The comparison is the operation that Labio and Garcia-Molina describe: join the two lists by the key and look at what is left over on each side [@labio1996, p. 65].

```sql rodar
create table erp_keys (recno integer);
insert into erp_keys values (1), (3), (4), (6);
create table replica (recno integer, amount integer,
                      deleted boolean);
insert into replica values
  (1, 100, false), (2, 50, true), (3, 70, false),
  (4, 30, false), (5, 80, false);
select coalesce(c.recno, e.recno) as recno,
       case when c.recno is null then 'not copied yet'
            when c.deleted then 'gone, and the copy knew'
            else 'gone, and the copy did not' end as reading
from replica c full join erp_keys e on e.recno = c.recno
where c.recno is null or e.recno is null
order by 1;
```

Read the three situations as three different messages. Record 2 has gone, and the copy already had it as deleted: the purge followed the agreed order, and there is nothing to do. Record 5 has gone, and the copy still had it as active: it is the defect in the theorem. Record 6 exists only in the ERP: it was born after the load, or got lost. A check that lumps the three together as "3 differences" produces alarm and little action.

## The copy can have a total that the ERP never had

There is one more effect, and it doesn't depend on deletion. The load reads in batches, and the ERP doesn't stop between one batch and the next.

Imagine two invoices, one in the first batch, for 100, and another in the seventh, for 200. The ERP adds up to 300. At 22:00 the load reads the first invoice: 100. At 22:20, someone corrects a typing error and moves 40 from the first to the second. The ERP shows 60 and 240, and still adds up to 300. At 22:40 the load reads the second: 240. The copy adds up to **340**.

No batch is wrong. Each one is true at its own time. It is the set that corresponds to no time at all. The database literature calls this *read skew*: reading one part before and another part after a change that should have been seen whole [@berenson1995, p. 9]. PostgreSQL warns that, in its default mode, two successive commands can see different data, even inside the same transaction [@pgiso].

```svg alt="The ERP shows 100 and 200, then 60 and 240, always 300; the copy read 100 at 22:00 and 240 at 22:40 and adds up to 340" legenda="At the top, three pictures of the ERP, always 300. At the bottom, what the load took from each time."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="120" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">22:00</text><text x="230" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">22:20</text><text x="340" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">22:40</text><text x="12" y="66" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">ERP</text><rect x="80" y="42" width="80" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="120" y="67" font-size="17" fill="#e6edf3" text-anchor="middle">100</text><text x="120" y="94" font-size="17" fill="#e6edf3" text-anchor="middle">200</text><text x="120" y="124" font-size="15" fill="#a9b7c6" text-anchor="middle">total 300</text><rect x="190" y="42" width="80" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="230" y="67" font-size="17" fill="#e6edf3" text-anchor="middle">60</text><text x="230" y="94" font-size="17" fill="#e6edf3" text-anchor="middle">240</text><text x="230" y="124" font-size="15" fill="#a9b7c6" text-anchor="middle">total 300</text><rect x="300" y="42" width="80" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="340" y="67" font-size="17" fill="#e6edf3" text-anchor="middle">60</text><text x="340" y="94" font-size="17" fill="#e6edf3" text-anchor="middle">240</text><text x="340" y="124" font-size="15" fill="#a9b7c6" text-anchor="middle">total 300</text><text x="12" y="186" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">copy</text><path d="M120 132V160M340 132V160" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M120 132V176"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M340 132V176"/></circle><rect x="80" y="162" width="80" height="40" rx="7" fill="#33290a" stroke="#facc15" stroke-width="2"/><text x="120" y="189" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">100</text><rect x="300" y="162" width="80" height="40" rx="7" fill="#33290a" stroke="#facc15" stroke-width="2"/><text x="340" y="189" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">240</text><text x="230" y="189" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="200" y="234" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">the copy adds up to 340; the ERP never did</text></svg>
```

The same happens between tables. Anyone who reads the invoice headers at 22:00 and the items at 23:00 finds items with no header and concludes that something is corrupt.

There are three answers, at different prices.

**Read everything inside one database snapshot.** Many databases offer a mode in which the whole transaction sees a single instant. The price is a long transaction on the production database, which makes it keep old versions. That conversation is with whoever administers the database.

**Accept the skew and correct it the next night.** The first invoice changed at 22:20, after it was read. A load by stamp that restarts from 22:00 will fetch it. The copy is wrong for a day and straightens itself out. For a trend dashboard, that will do. Say so on the dashboard.

**Publish only what has closed.** Today's report goes up to yesterday. Changes to closed days are rare, and the skew almost disappears. It is the cheapest answer, and the one that most people turn down before they know the price of the others.

::: limite What the simulation doesn't show
The 30 nights don't have two people writing at the same time, or a network, or a load that fails halfway. The program's stamp is the night, exact by construction. In real life it has a defect of its own, and the next part starts there.
:::

# linhas
## Lines 8 and 9: updating two fields out of five creates a row that never existed

When the load in the first pass finds a repeated record, it replaces the amount and the mark. The branch and invoice number stay as they were. For learning to pass a deletion on, that is enough. In production, there are two cases where it goes wrong.

The first is common: someone corrects another field, and the copy never finds out. The second is rare and worse. Suppose that, after a purge, number 4 is used again, now by another invoice, from another branch.

```sql rodar
create table replica (recno integer primary key, branch varchar,
                    doc varchar, amount integer, deleted boolean);
insert into replica values (4, '01', '000012', 30, true);
create table batch as
select 4 as recno, '02' as branch, '000044' as doc,
       900 as amount, false as deleted;
insert into replica select * from batch
on conflict (recno) do update
set amount = excluded.amount, deleted = excluded.deleted;
select * from replica;
```

The copy says that branch 01 issued invoice `000012` for 900. Invoice `000012` was worth 30 and was deleted. The one for 900 is `000044`, from branch 02. The result is a **chimera**: the head of one row, the body of another. The count and the grand total match the ERP. The total by branch doesn't.

The correction has two layers. The first is cheap: **update every copied column**, and not only the ones you expect to change. The row is then whole, whether it is the old one or the new. The second is for anyone who needs to keep the history: use as the key the record number **plus** the moment of insertion, `I_N_S_D_T_`, if the table has it. The dictionary only began to offer the option of creating that field from version 12.1.2410 [@tdnsx2]. Two records that reuse a number will have been born at different times.

::: teorema Repeating the load doesn't change the copy
If the load writes every column of each row by its key, and the source didn't change between the two runs, running the same batch twice leaves the copy the same as one run would. This holds for repeated batches in any order.
:::

::: demonstracao
Take any row of the copy. If its key is in no batch, no run touches it. If it is, each run writes the same values, because the source didn't change and every column is written. After the first write, the row already has those values, and the later ones alter nothing. The order doesn't matter because rows with different keys don't interfere with one another.
:::

The phrase "the source didn't change" carries weight. If it did, the second reading brings a **newer** state, which is good. The danger is the opposite: an old reading, delayed on the network, written after a new one. The Netflix team that built DBLog treated this as a system requirement: an earlier version of the row must not be delivered after a later one [@andreakis2020, p. 1]. In a nightly load, the practical rule is one run per table at a time, with a lock.

## Line 6: divide by the number, and not by position

`BETWEEN 1 AND 1000` divides by the key's value. The alternative that many people write is by position: skip a thousand rows, bring a thousand. The two look the same, until someone removes a row along the way.

```sql rodar
create table erp (recno integer, invoice varchar);
insert into erp values
  (1, 'A'), (2, 'B'), (3, 'C'), (4, 'D'), (5, 'E');
create table by_position as
select * from erp order by recno limit 2 offset 0;
create table by_range as
select * from erp where recno between 1 and 2;
delete from erp where recno = 1;
insert into by_position
select * from erp order by recno limit 2 offset 2;
insert into by_range
select * from erp where recno between 3 and 4;
select (select string_agg(invoice, ' ' order by recno)
        from by_position) as by_position,
       (select string_agg(invoice, ' ' order by recno)
        from by_range) as by_range;
```

Between the first batch and the second, row 1 left. Everything moved up one position. The reading by position skipped the first two of what remained, B and C, and **invoice C was never read**. Nobody got an error. The reading by range isn't troubled: C has number 3, and the range from 3 to 4 is still its own.

::: teorema Ranges of an unchanging key read each row once
If the ranges don't overlap, cover every number up to the limit and a row's number never changes, then every row that exists for the whole load is read exactly once.
:::

::: demonstracao
The row's number belongs to a single range, because they cover everything and don't overlap. As the number doesn't change, the row is in that range when it is read, and is in no other. The row exists for the whole load, so it exists at that moment.
:::

There is also the cost. To skip $n$ rows, the database usually has to go past them. With batches of size $b$ on a table of $N$ rows, reading by position goes through $b + 2b + \dots + N$, about $N^2/(2b)$ rows. With 40 million and batches of 100,000, that is 8 billion rows gone through to copy 40 million: 200 times the table. By range, with the key's index, the database goes straight to the start of each one.

DBLog uses the same idea with a variation: it keeps the last key read and asks for the next ones above it. That way the batches are always the same size, even with gaps in the numbering, and the load restarts from the last complete batch [@andreakis2020, p. 3].

And the upper limit? Read the highest number **before** the first batch and stop there. Whatever is born during the load is left for the next one. Without a limit, a very busy table makes the load chase an end that keeps moving away.

## The stamp tells when the row was changed, and not when it became visible

Now, reading only what changed. The rule looks complete: keep the time of the last load and read everything with a stamp greater than or equal to it.

The trap lies in two different times. The trigger writes the time when the change **was made**. Other people only see the change when the transaction is **committed**. Between the two there may be a second or twenty minutes.

TOTVS publishes the function that each database uses to get the time: `GETUTCDATE()` in SQL Server, `sys_extract_utc(systimestamp)` in Oracle and `timezone('utc', now())` in PostgreSQL [@tdnstamp]. The last one hides a surprise. In PostgreSQL, `now()` returns the time when the transaction **began**, and the value doesn't change until it ends [@pgdatetime]. A closing routine that opens the transaction at 21:30 and changes an invoice at 22:10 stamps the invoice with 21:30.

In the table, the first load reads at 22:00 and the second on the following night. Invoice B was changed at 21:58 and committed at 22:05.

```sql rodar
create table change (invoice varchar, stamp time, visible time);
insert into change values
  ('A', '21:50', '21:50'),
  ('B', '21:58', '22:05'),
  ('C', '22:30', '22:31');
select invoice, stamp, visible,
       visible <= time '22:00' as in_first,
       visible > time '22:00' and stamp >= time '22:00'
         as in_second,
       visible > time '22:00'
         and stamp >= time '22:00' - interval 15 minute
         as with_overlap
from change
order by invoice;
```

B doesn't appear in the first load, because at 22:00 nobody outside could see it. It doesn't appear in the second either, because its stamp is earlier than 22:00. **No future load will fetch it.** If B was a deletion, the deleted sale stays active in analytics. The last column shows the repair: restart from fifteen minutes earlier.

```svg alt="Timeline: invoice B is stamped at 21:58, the load reads at 22:00 and the invoice becomes visible only at 22:05; the next search starts after the stamp, and with an overlap it starts before" legenda="The yellow band is the time when the change exists and nobody sees it. The bottom bar covers the stamp; the middle one does not."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">invoice B</text><path d="M20 96H380" stroke="#64748b" stroke-width="3"/><path d="M110 96H320" stroke="#facc15" stroke-width="7"/><circle cx="110" cy="96" r="8" fill="#facc15"/><text x="110" y="80" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">21:58</text><circle cx="220" cy="96" r="8" fill="#6aaeff"/><text x="220" y="80" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">22:00</text><circle cx="320" cy="96" r="8" fill="#34d399"/><text x="320" y="80" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">22:05</text><text x="110" y="124" font-size="15" fill="#facc15" text-anchor="middle">stamp</text><text x="220" y="124" font-size="15" fill="#6aaeff" text-anchor="middle">load reads</text><text x="320" y="124" font-size="15" fill="#34d399" text-anchor="middle">visible</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M110 96H320"/></circle><text x="16" y="166" font-size="15" fill="#fb8b8b" text-anchor="start">the next load looks from 22:00 onwards:</text><path d="M220 182H380" stroke="#fb8b8b" stroke-width="8"/><text x="16" y="216" font-size="15" fill="#34d399" text-anchor="start">with an overlap, it looks from 21:45:</text><path d="M60 232H380" stroke="#34d399" stroke-width="8"/></svg>
```

::: teorema An overlap longer than the delay loses no change
Suppose that every change is committed at most $L$ after its stamp, measured on the database clock. Suppose that each load $k$ starts at time $r_k$ on that clock, sees everything committed up to $r_k$ and reads the rows with a stamp greater than or equal to $r_{k-1} - L$. Then every change committed between $r_{k-1}$ and $r_k$ is read by load $k$, or a newer version of the same row is.
:::

::: demonstracao
Take a change with stamp $s$, committed at $c$, with $r_{k-1} < c \le r_k$. As $c - s \le L$, we have $s \ge c - L > r_{k-1} - L$. The stamp passes the filter. As $c \le r_k$, the load sees it. If the row was changed again before the reading, the load sees the newer version. Its stamp is not less than $r_{k-1} - L$, by the same sum applied to that version, which was committed after $c$.
:::

The proof says exactly what to agree with whoever administers the database:

- **Measure $L$.** It is the longest transaction that writes to that table, and not a round number. In PostgreSQL, count from the start of the transaction.
- **Use the database clock.** Ask the database for the time at the start of the load, before the first batch, and keep that. The clock on the extracting machine may be fast, and is in another time zone.
- **Don't keep the highest stamp seen.** It looks equivalent and isn't: if the last row read has a stamp of 21:59, the next load starts there, and the proof no longer holds unless you subtract the overlap as well.
- **Repetition costs nothing in correctness.** Rows read twice do no harm, by the previous theorem. The cost is in reading: with changes well spread over the day, a 2-hour overlap adds about one twelfth.

::: limite What the stamp still doesn't cover
**Old rows.** They have a null stamp until their first change [@tdnstamp]. No comparison with null is true, and the filter silently ignores them. The first load has to be a complete one.

**Tables without the field.** A page from TOTVS itself warns that it is not yet in every table [@tdnsfa]. The page doesn't give a date.

**System updates.** The rules for updating the dictionary say that the `X2_STAMP` flag is always overwritten in packages generated by the TOTVS environment management tool [@tdnsx2]. The page doesn't say what happens to a field that already exists in the database. At the start of each load, check that the field and the trigger are still there, and stop if they aren't.

**Permanent removal.** That is the theorem in the previous part.
:::

## Three hours that change the day

The stamp is in UTC. Anyone working on Brasília time is three hours behind. An invoice corrected at 21:30 on the 14th has a stamp of 00:30 on the **15th**.

For the load, this is harmless if every time comes from the database and is in UTC. The damage appears in the report. Someone groups "corrections by day" straight from the stamp, and everything that happened after 21:00 moves to the following day. On the last day of the month, it moves to the following month. Convert to local time **before** cutting out the date.

Another loss is silent. TOTVS warns that, in a query made from inside Protheus, the field arrives with the date only, without the time, unless the query converts it to text [@tdnstamp]. A watermark that has lost its time becomes midnight. The load rereads the whole day, which is safe, or starts from the following midnight, which loses a day.

## The clock rounds too

In SQL Server, the field is of type `DATETIME` [@tdnstamp], which rounds to steps of 3 or 4 thousandths of a second [@msdatetime]. Two changes close together can have the same stamp. That is why the comparison is "greater than **or equal**", and why the stamp is no use for putting changes in order. It says *look around here*. The row says *this is how I am*.

# quebre
## The right filter in the wrong place already had a relative in 1977

The defect in the first pass has a general form: **the correction happens at the source, and the copy receives only the births**. One well-documented case is older than Protheus.

M. Lynne Markus studied two systems at two large manufacturers. In one of them, a plant she calls Athens had had its own computerised production control since 1971. Division headquarters installed another, shared by the plants. Athens began to feed both. When a physical count corrected the stock, the team recorded the correction **only in the old system**, which was the one it used. The new one grew more and more out of date. Every six months or so, after complaints from headquarters, the plant wiped everything and reloaded a snapshot [@markus1980, p. 23].

It is all there: the load that doesn't carry changes, the gap that grows, the full reload as a remedy that doesn't treat the cause. And one more thing, which no filter explains. Athens didn't correct the headquarters system because it **never looked at it**. The copy was of no use to those who fed it, and was useful to those who wanted to watch the plant from a distance.

## The load that ends well without having read anything

One quiet defect deserves a safety catch. The password expired, the view was recreated empty or the date filter ended up in the future. The reading returns zero rows, with no error. In a load that only inserts and updates, nothing happens, and the dashboard shows yesterday. In a load that deletes whatever didn't come, the whole copy is marked as deleted.

Homayouni describes a close relative: in an incremental load, start and end dates configured differently between the stages cause part of the data to be extracted and never reach the destination [@homayouni2018, p. 48].

Two catches stop most of these cases. The first compares the volume with what is usual: if the night brings less than a tenth of normal, stop and call someone. The second forbids mass deletion: if the load wants to delete more than 1% of the copy at once, it asks a person to confirm. Both limits are the lesson's starting points, and not the result of a study. Adjust them to your own history.

## When the purge was someone's request

The theorem about order says that the purge doesn't damage the copy: the row disappears from the ERP and stays in analytics, marked. For the total, that is harmless. For a person who asked for their own data to be erased, it is the opposite of what was promised.

Fidelity and erasure are different duties, and one load doesn't fulfil both by itself. The way out is to treat the request as an event of its own, with a list and an owner, that goes through every copy. Marking isn't erasing, and not all data can be erased before its retention period ends. The roles and the limits are in [aula:lgpd], and what happens in the analytics files is in [aula:apagardelta].

## Switching the stamp on in the biggest table, in December

The stamp field looks like a small request. It is worth looking at what the person who administers the ERP hears when someone says "it's only a switch".

Switching it on means adding a column to a table in use and installing a trigger that runs **on every change**, for ever. TOTVS recommends opening the table in exclusive mode when creating the field, and suggests the general configuration settings for new environments, built from scratch [@tdnboas]. We found no public measurement of how much the trigger weighs. The administrator will answer for it at two in the morning. The person who asked won't.

The hesitation has a history. In 1996, Labio and Garcia-Molina were already writing that site administrators are reluctant to give access to the database log, because it often requires high privileges [@labio1996, p. 63]. Thirty years later, the scene repeats itself in other words, and the data team still tells it as stubbornness.

A request that respects both sides has a size: one table, first in the test environment, with the company's heaviest routine measured before and after, away from the month-end close, with the way back written down. If the measurement comes out badly, the 90-day window still works, and the data team accepts the delay.

## The column that shows who deletes

This case is fictional, and so are the numbers.

Rede Aurora switched on the copy with the deletion mark. For the first time, head office can see the deleted orders. Before, to see one, you had to be at the branch.

Noemi, from the data team, runs a query out of curiosity and stops at the first row. Branch 07 deletes 4.1% of its orders. The other two she looked at delete about 1%. She shows it to Ramiro, the sales director, in a corridor conversation. That same afternoon he writes: "On Monday I want a ranking of who deletes the most orders, by person. Every month. I can already guess what it is".

Dalva has run branch 07 for nine years. She hears about it from the driver.

### What each of them is protecting

Ramiro answers for a margin that has fallen, and a deleted order is a place where diversion of money hides. Asking is his duty. Dalva answers for twenty-two people who will read that ranking as an accusation, without having been heard. Noemi wants her work to be useful for something, and realises too late that she told a number before she understood it.

And there is Otto, who administers the ERP and is silent in the meeting. He knows something the others don't: a year ago, at the directors' request, he removed the sales staff's permission to correct the payment terms of an order already saved.

### The second column changes the first

Noemi asks the question again. Of the deleted orders, how many were typed in again, for the same customer and the same amount?

```sql rodar
create table sales_order as
select f.branch, n as record, n as customer,
       100 + n % 41 as amount, n <= f.deleted as deleted
from (values ('01', 2000, 22), ('03', 1000, 12),
             ('07', 3000, 126)) as f(branch, orders, deleted),
     range(1, 3001) as t(n)
where n <= f.orders;
insert into sales_order
select p.branch, p.record + 3000, p.customer, p.amount, false
from sales_order p
join (values ('01', 7), ('03', 3), ('07', 99)) as r(branch, n)
  on r.branch = p.branch and p.record <= r.n;
with flagged as (
  select p.*, exists (
    select 1 from sales_order q
    where q.branch = p.branch and q.customer = p.customer
      and q.amount = p.amount and q.record > p.record
      and not q.deleted) as retyped_flag
  from sales_order p
)
select branch, count(*) as rows_found,
       count(*) filter (where deleted) as deleted_orders,
       count(*) filter (where deleted and retyped_flag) as retyped,
       round(100.0 * count(*) filter (where deleted)
             / count(*), 1) as pct_deleted,
       round(100.0 * count(*)
               filter (where deleted and not retyped_flag)
             / count(*), 1) as pct_not_back
from flagged group by branch order by branch;
```

At branch 07, 99 of the 126 deleted orders came back. Without those, 0.9% is left, the same as branch 03. Dalva's team doesn't delete more sales than the others. It **corrects** more, by the only path the system left open: delete and type again. A phone call explains why: branch 07 sells to repair garages, which change the form of payment as they close the deal.

The figure of 4.1% was true. The sentence "branch 07 deletes too much" was an interpretation, and it travelled faster than the sum. Notice too the limit of the second column: an order retyped with another amount appears as deleted and not back. And 27 orders deleted and not back still have no explanation. Most must be customers changing their minds. "Must be" is not evidence.

### What to do on Monday

**Delivering the ranking by person** satisfies the director and costs a great deal. A synthesis of 94 samples, with 23,461 people, found no gain in performance from electronic monitoring, and found more stress [@ravid2022, p. 2 of the manuscript]. In this company there is a more immediate cost: the team at branch 07 learns not to delete. It leaves the wrong order active and opens another. The dashboard improves, and the copy starts to carry sales that don't exist.

**Hiding the column** protects Dalva today and takes apart what the whole lesson built. The mark is what makes the copy faithful. And, if money is being diverted, someone chose not to see.

**Delivering by branch and by cause, after Dalva has read it first**, is what Noemi proposes. The table shows deleted, retyped and not back, with no person's name. The 27 go to internal control, which has the method and the duty of confidentiality to look at them case by case. The permission that Otto removed goes back on the table. The price is real: a week's delay, a displeased director and the chance that, among the 27, there is something a week helps to hide. That is why she tells internal control **the same day**, and not on Monday.

A suspicion about a person isn't settled on a dashboard. It goes to the channel the company has for it, in confidence, and the person has the right to be heard.

### What the research predicted

The other system that Markus studied is almost this scene. Accountants in the divisions kept their own transactions and sent summaries to head office, with unusual situations already explained. With the new system, everything went into a single database, and head office could look inside each division at any time [@markus1980, p. 13-14]. Those who gained access liked it. Those who lost control complained for years, and one division kept its old books in parallel for two [@markus1980, p. 15].

Her general prediction is useful to anyone who extracts data: a distribution that makes a group's performance more visible tends to be resisted by that group and welcomed by those who want to influence it [@markus1980, p. 10]. These are two cases, at companies in the United States in the 1970s, and the author is defending a thesis. She herself examines the rival explanation, that the system was only poor to use, and recognises that it accounts for a good part of what was seen [@markus1980, p. 27-29].

A Brazilian study balances the picture. Diogo Nóbrega interviewed ten people who used the ERP of a public water and sewerage company, six years after it went in. They told of a lot of resistance at the beginning, with fear of losing their posts [@nobrega2009, p. 131]. Most were also satisfied with the speed it brought [@nobrega2009, p. 147]. Resisting a system and approving of its result fit in the same person, in different years. Resistance carries information: here, it carried the permission that had been removed.

What changes the mood, in the synthesis by Ravid and colleagues, is knowing what is collected. More transparency came with better attitudes: an association of 0.25, with an interval from 0.11 to 0.39 [@ravid2022, p. 33 of the manuscript]. It is a correlation, and small to moderate. It points to the cheapest gesture in the story: **telling the branches, before switching the copy on, that deletions would now be seen, by whom and what for**. Nobody did. The lesson [aula:metricaspessoas] deals with what to measure and what to leave unmeasured.

### One step up

Someone who is a reference between departments learns to treat a new extraction as a change in visibility, and asks beforehand: *who will start to see what about whom?* The question fits in the same document that lists the tables.

Anyone in a director's seat should reread the story from the beginning. The rule that took the permission away was theirs. It pushed up the number of deletions, and nobody measured that effect. A year later, the same directors saw the number and looked for a culprit at the branch. The dashboard was showing the consequence of a head office decision with branch 07's address on it.

# agora
## The five-minute test that replaces an opinion

Before you trust the stamp, follow this script in the **test environment**, on a table that you are going to extract, with whoever administers the ERP beside you. Use the system's screens, and not commands sent straight to the database: it is the path of the screens that you want to know.

1. Choose an old row and note its stamp. If it comes back null, that agrees with the documentation.
2. Correct a field on the screen. The stamp should change.
3. Delete the row on the screen. Check `D_E_L_E_T_` and see whether the stamp changed **again**. This is the line that decides the design.
4. Insert a row. See whether the stamp is filled in from birth.
5. Run a bulk import or a closing routine. Compare the stamp with the time when it finished: the difference is your first measurement of $L$.
6. Compare the time in the stamp with the clock on the wall. In Brasília they should be three hours apart.

Keep the result with the date, the Protheus version, the DBAccess version and the database. Do it again after every update. If step 3 fails, you have saved months of a dashboard that only grows.

## A reading agreement, on one page

Technique solves half of it. The other half is a written understanding between those who extract and those who answer for the system. This is Rede Aurora's, fictional, already filled in.

| Subject | What was agreed |
|---|---|
| What goes out | 6 tables, columns listed, with the mark and record number. No payroll data |
| When | From 22:00 to 03:00. If it runs past 03:00, the load stops by itself and restarts from the last batch |
| Who reads the database | One read-only user, with an owner and a review date |
| Purge | Announced 5 days ahead. The load runs with the table closed; Noemi confirms; Otto purges |
| ERP update | Otto gives notice; the stamp test is repeated before the first night |
| Who sees deletions | The branch manager, internal control and audit. By person, internal control only |
| If the ERP gets slow | Otto switches the load off without asking. The conversation comes afterwards |

The last row usually surprises the data team, and it is the one that buys the most trust. Someone who can stop the load has less reason to prevent it from starting.

There is one question left: whether reading the database directly is allowed under **your** contract, especially if the supplier hosts the system. The TOTVS support portal refused our automated reading, so we state nothing about the rule. Get the answer in writing. The sister lesson, [aula:sapextrair], shows what happens when that question is left until the end, and [aula:acordoescrito] helps with the wording.

## Exercises, from recognition to qualifying level

::: exercicio 1. Which defect is this?
Match each symptom to a likely cause. (a) The copy always has more money than the ERP, and the difference grows slowly. (b) The difference appeared one day, doesn't grow and doesn't go away. (c) The grand total matches, and the total by branch doesn't. (d) The difference changes sign and disappears the next day.
:::

::: solucao
(a) Deletions that don't arrive: an active filter in the extraction, or the mark left out of the `DO UPDATE`. (b) A purge before the load, or a change committed too late in a load with no overlap. (c) A field that the load doesn't update, such as the branch, or a reused record number. (d) Read skew: the table changed between one batch and the next. Item (b) has two good answers. Look in the maintenance log to tell them apart.
:::

::: exercicio 2. How much overlap?
In one table, the stamp is the time of the change. The longest transaction measured in a month took 11 minutes. The database is about to move to PostgreSQL. The team wants to use a 15-minute overlap. What do you ask?
:::

::: solucao
First, 11 minutes is the highest value **observed**, and not a limit. The annual close wasn't in the month measured. Second, in PostgreSQL the stamp becomes that of the start of the transaction [@pgdatetime]. The distance to the commit is no longer "from the change to the end" and becomes the whole transaction, which may be a good deal longer. You have to measure again, with that definition. As repeated reading doesn't spoil the copy, the overlap can be generous. Two hours cost about 8% more rows read, if changes are uniform over the day. A weekly check is still necessary for whatever goes past the two hours.
:::

::: exercicio 3. The fingerprint that fails every hundred days
To find changed rows in a table with no stamp, the team keeps, for each row, a 32-bit digest of the fields and compares it with the previous night's. Labio and Garcia-Molina work out that, with about 1.79 million rows, 2,430 days pass on average until a comparison goes wrong [@labio1996, p. 67]. Redo the sum for 40 million rows. What do you recommend?
:::

::: solucao
Two different rows have the same digest with chance $e = 2^{-32}$. The chance of a night with no error among $n$ comparisons is $(1-e)^n$, and the average wait is $1/(1-(1-e)^n)$, close to $2^{32}/n$ when $n$ is small beside $2^{32}$. With 1,789,570 rows that gives 2,400 days. The article's 2,430 comes from rounding $e$ to $2.3 \times 10^{-10}$. With 40 million it gives **108 days**. A little over three months. With 64 bits, the wait goes past a hundred billion days. Recommend 64 bits.

There is a point in favour of the 32. The sum assumes that every row changed, because only a changed row can be mistaken for an equal one. If 60,000 change each night, the wait goes up to about 196 years. The article's number is a worst case.
:::

::: exercicio 4. Prove that "never reread deleted rows" is wrong
A colleague proposes: "if the copy already has the record as deleted, skip it; it won't come back". Show a sequence of events, compatible with what TOTVS documents, in which the rule loses a sale. Then say which hypothesis would make it correct.
:::

::: solucao
A program starts to insert invoice 500 and asks for the record number. The server writes the row marked as deleted [@tdninsert]. The load reads at that instant and copies "500, deleted". The program finishes, and the mark is removed. The next night, the rule finds 500 as deleted in the copy and skips it. The invoice is active in the ERP and deleted in analytics, for ever.

The sequence requires the load to see the intermediate state. If the whole insert runs inside one transaction and the load reads only what has been committed, the interval is invisible. The rule would be correct if the mark were final: once deleted, never active. The documentation doesn't promise that.
:::

::: exercicio 5. What changes if the purge gives no notice?
The company that maintains the database purges whenever it likes. The load uses a stamp, with an overlap. Propose the smallest change that restores fidelity, say how long it takes to discover the error and what part of the history is lost.
:::

::: solucao
Every week, read the complete list of record numbers and join it with the copy. Whatever is active in the copy and absent from the source was removed without the mark having travelled. Mark it as deleted, with one more field: "discovered by absence". The error lasts a week at most. What is lost is the time of the deletion and the final state of the row: if the amount was corrected before it was deleted, nobody will know.

A compulsory catch: if the list comes back empty or much shorter than the previous one, mark nothing and call someone. A list cut off in the middle and treated as true deletes half the copy.
:::

::: exercicio 6. Answer Ramiro
Write Noemi's message to the director, in no more than 120 words. Then, out loud, answer his reply: "Who are you protecting?".
:::

::: solucao
An example: "Ramiro, the number I showed you was incomplete, and that was my mistake. Branch 07 deletes 4.1% of its orders, but 99 of the 126 were typed in again for the same amount. Without them it is 0.9%, the same as branch 03. The likely cause is the permission to correct payment, removed a year ago. That leaves 27 unexplained: today I passed the list to internal control, who can look case by case. On Friday I'll deliver the table by branch and cause, once Dalva has checked it. I recommend against a ranking by person. Will you decide whether we give the permission back, with a record of who used it?"

To the reply, one possible answer: "Your decision. A wrong ranking makes the evidence disappear, and the team with it. If money is being diverted, internal control will find it with method, and I'll give them everything I have."

Give one point for each item, from 0 to 5: owns the mistake without grovelling; brings the new number and its limit; points to the cause without blaming the directors; sends the suspicion to the right channel the same day; ends with a decision that belongs to the director.
:::

## A qualifying question

::: exercicio 7. Three systems, one night
Cooperativa Lajeado, which is fictional, has merged three companies. Each has its own Protheus. Company A has a stamp in every table, tested. Company B has a stamp only in tables created after 2024. Company C is on an old version, without the field, with 25 million item rows and 3 free hours a night; reading everything takes 5 hours. The directors want, within 60 days, a single margin dashboard, updated every day. Company C's team says that its system will be replaced in a year. Propose the load for each company, what the dashboard promises and what you refuse. There is more than one defensible answer.
:::

::: solucao One answer, with comments
**A:** a stamp with a measured overlap, a weekly list of record numbers and an agreed purge.

**B:** the new tables follow A. For the old ones, creating the field is possible, and the existing rows will be null. A first full load solves that, if it **starts after** the trigger is installed. In the opposite order, a change made between the reading and the installation is lost.

**C:** it isn't worth installing anything new in a system with a year to live. A recent window each night, by movement date, and the whole table divided over the weekend. If only the night exists, 25 million in 5 hours is 5 million an hour, and 3 hours give 15 million: the table fits in two nights, with no room for the window. Divide it into three or four.

**The dashboard promises** closed days, with the date of the last check beside each company. A and B are good up to yesterday. In C, a change to an old row may take up to four days. Adding the three into one number, without that notice, is the project's most likely failure.

**What to refuse:** a single mechanism for all three, for elegance, and the promise of near real time.

**Another good answer** leaves C off the dashboard until the replacement and delivers A and B in 30 days. It loses a third of the view and gains trust. Defend it by the cost of building something that will be thrown away.

*Marking, from 0 to 10.* Two points for the order between trigger and first load in B. Two for C's arithmetic. Two for dealing with permanent removal in each company. Two for stating the age of the data on the dashboard. One for measuring the overlap instead of choosing it. One for asking who administers C and what that person gains by helping a project that announces the end of their system.
:::

## A small piece of research that fits in a term

**Question.** How often does a load by stamp with no overlap lose changes in a real ERP, and how much does the overlap cost?

**Method.** In a test environment, replay a recorded month's workload, with the closing routine. For each change, record the stamp and the time of the commit, read from the database log. For overlaps from 0 to 4 hours, work out how many changes escape and how many extra rows are read.

**Threats to validity.** One company, one database. The test environment has less contention for rows, and therefore shorter transactions. Ideally you would repeat it on SQL Server and PostgreSQL, because the time in the stamp means different things in the two.

# lembrar
## What is firm, what was read and what is a choice

**Proved here.** The purge doesn't spoil a copy that has already received the marks. A list of changes doesn't reveal a removal. An overlap longer than the delay loses no change. Key ranges read each row once. Each proof holds within the hypotheses written in it.

**Documented by TOTVS**, on public pages read on 30 December 2026: the control fields, the trigger, the time in UTC, the null in old rows, the insert that is born marked and PACK in exclusive mode. Several pages carry no date or are more than ten years old. The version installed at your company has the last word.

**The lesson's conclusion, with no official sentence that says so:** a logical deletion changes the stamp. Test it.

**Not found:** whether a record number can come back after the purge when DBAccess does the numbering, and how much the trigger costs in performance.

**Design choices:** the 90-day window, the limits of the safety catches, the week between lists of numbers. Change them with your own data.

Of the studies and pages cited we read the text, whole or in part, and the list of sources says which parts. None was read in the abstract only.

## Stamp, snapshot or database log?

::: debate Which method deserves to be the default?
**In favour of the database log.** The DBLog team chose it because it brings inserts, changes and **removals**, in the order in which they were committed [@andreakis2020, p. 3]. Machado and colleagues, in a Brazilian project with a steelworks, also start from it. They cite a comparison in which it was the method with the least impact on the database [@machado2019, p. 5]. Their load fell from an hour to less than a second per batch of a hundred records, and they themselves warn that the comparison isn't fair: the earlier system was old, ran in batches and sat on a single machine [@machado2019, p. 17].

**In favour of reading by query.** It asks for a read-only user, and not high privileges on the database. It works the same on all three databases. Whoever inherits the load reads a `SELECT` and understands. And the database log keeps only a short stretch of history: DBLog itself has to read the tables in batches to build the initial copy [@andreakis2020, p. 1].

**How the lesson decides.** If the dashboard is daily, a query with a tested stamp and a weekly list of numbers. If someone needs the data within minutes, or the purge happens without notice, the database log is worth the work. In both cases, the check goes on. It is the only part that doesn't depend on the load being right.
:::

## Open problems

::: aberto A copy that can say what time it is from
DBLog brackets each batch with two marks written to the database log, to place the reading among the changes [@andreakis2020, p. 4]. Those who have only `SELECT` can't do that. *How to investigate:* writing a table of marks at the source is technically small, but requires write access, which the reading agreement usually denies. Measuring how often read skew alters a published total would show whether the effort is worth it. *Threat:* the answer depends heavily on how much the company works at night.
:::

::: aberto How much a deletion says about the design of a screen
In the story of branch 07, deleting was a way of correcting. In this search, we found no study that classifies an ERP's logical deletions by reason. *How to investigate:* cross deleted rows with later inserts for the same customer and interview those who deleted. *Threat:* people interviewed about deletions know that they are being watched.
:::

## What would make this lesson change its advice

An official TOTVS sentence about deletion and the stamp would turn the test into a formality. A public measurement showing that the trigger weighs heavily on large tables would put the 90-day window back in first place. A supplier's rule forbidding you to read the database would move all of this to the API, the subject of [aula:protheusrest].

## If you keep four sentences

1. Being deleted is a change, and changes are copied.
2. First the load, then the purge.
3. The stamp says when someone touched the row; the overlap covers the time until everyone sees it.
4. Before you show who deletes, ask why deleting was the way.
