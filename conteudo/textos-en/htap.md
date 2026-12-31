# ideia
## The three routes are three answers to one question: what travels?
In [aula:oltp] it was settled **whether** it is worth separating analysis from operation. This lesson begins after the "yes". Replica, CDC and HTAP look like three products on a shelf. They are better understood as three places at which to cut the path between the sale and the report.

```svg alt="Three bands: a replica with the same pages, a CDC copy in another layout and HTAP with both layouts" legenda="Compare what travels and what stays. The replica copies pages, capture copies changes, and HTAP hides a copy inside the product."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="12" y="14" width="376" height="66" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="40" fill="#6aaeff" font-size="17" text-anchor="start" font-weight="700">Replica</text><text x="24" y="64" fill="#e6edf3" font-size="15" text-anchor="start">the same pages, on another machine</text><text x="376" y="40" fill="#a9b7c6" font-size="15" text-anchor="end">by row</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2s" repeatCount="indefinite" path="M300 62H372"/></circle><rect x="12" y="92" width="376" height="66" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="118" fill="#34d399" font-size="17" text-anchor="start" font-weight="700">Copy fed by CDC</text><text x="24" y="142" fill="#e6edf3" font-size="15" text-anchor="start">the changes, in another layout</text><text x="376" y="118" fill="#a9b7c6" font-size="15" text-anchor="end">by column</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M300 140H372"/></circle><rect x="12" y="170" width="376" height="66" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="24" y="196" fill="#c084fc" font-size="17" text-anchor="start" font-weight="700">HTAP</text><text x="24" y="220" fill="#e6edf3" font-size="15" text-anchor="start">both layouts in a single product</text><text x="376" y="196" fill="#a9b7c6" font-size="15" text-anchor="end">row and column</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="4s" repeatCount="indefinite" path="M300 218H372"/></circle></svg>
```

::: definicao Three questions that describe any option
1. **What crosses over?** Pages of the database, changes to rows, or nothing, because the data is already there.
2. **In what layout does it arrive?** The same as at the source, or another, chosen for adding up.
3. **What instant is the read from?** Who guarantees that everything the report reads belongs to the same moment.
:::

The first question decides who suffers from the contest. The second decides the cost of the scan, covered in [aula:colunar]. The third hardly ever enters the comparison, and it is the one that produces the worst kind of error: the plausible number.

## HTAP changed its meaning, and authors disagree about the border
The term was defined by the consultancy Gartner in 2014 as an architecture in which in-memory technology lets both workloads run **over the same in-memory copy**. In 2018 the same consultancy widened it, and memory was no longer a condition [@zhang2024, section 2.1]. Anyone reading a brochure needs to ask which of the two definitions it uses.

Research hasn't settled the matter either. The survey by Zhang and colleagues accepts only a **tightly coupled** database, with rows and columns in one product, and leaves out arrangements of several databases joined by a loading process [@zhang2024, section 3]. At Google, Yang and colleagues built the opposite: a separate system that reads the log of transactional databases that **could not be altered** and keeps a copy by column. They called the result "HTAP as a service" [@yang2020, p. 3313].

The odd thing is that the survey includes that system among its examples. By its technical description, it is the second option in our lesson, CDC with a column-based copy. By its name, it is the third. The practical conclusion is to stop arguing about the label and answer the three questions.

## Fresh and consistent are different things
A copy's delay has many measures, compared in [aula:replica]. What matters here is a property none of them shows.

::: definicao Consistent cut
Number the commits at the source: $1, 2, 3, \dots$ A read of the copy is a **consistent cut** if there is a single $p$ such that every table appears as it was right after commit $p$.
:::

If each table is loaded at its own pace, one may be at position 4 and the other at 2. Each of them is right. Together, they show a moment that never existed.

```python rodar
# (position in the log, table, order, value)
log = [
    (1, "orders", "A", 80),
    (1, "items", "A", 80),
    (2, "orders", "B", 50),
    (2, "items", "B", 50),
    (3, "orders", "C", 70),
    (3, "items", "C", 70),
    (4, "orders", "D", 40),
    (4, "items", "D", 40),
]


def total(table, up_to):
    return sum(value for position, where, _, value in log if where == table and position <= up_to)


reached = {"orders": 4, "items": 2}
print(
    "each table as far as it got:",
    total("orders", reached["orders"]),
    "against",
    total("items", reached["items"]),
)
cut = min(reached.values())
print(
    f"both up to position {cut}:",
    total("orders", cut),
    "against",
    total("items", cut),
)
```

```svg alt="Four orders have arrived and only two sets of items; a yellow line cuts both at the same point" legenda="Filled is what has arrived, dashed is what is missing. To the right of the yellow line there are orders with no items. To the left, everything agrees."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">what has reached the copy</text><text x="12" y="69" fill="#e6edf3" font-size="15" text-anchor="start">orders</text><rect x="110" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="138" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">A</text><rect x="180" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="208" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">B</text><rect x="250" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="278" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">C</text><rect x="320" y="44" width="56" height="36" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="348" y="68" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">D</text><text x="12" y="129" fill="#e6edf3" font-size="15" text-anchor="start">items</text><rect x="110" y="104" width="56" height="36" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="138" y="128" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">A</text><rect x="180" y="104" width="56" height="36" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="208" y="128" fill="#10151c" font-size="16" text-anchor="middle" font-weight="700">B</text><rect x="250" y="104" width="56" height="36" rx="6" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="278" y="128" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">C</text><rect x="320" y="104" width="56" height="36" rx="6" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="348" y="128" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="700">D</text><g><path d="M243 36V150" stroke="#facc15" stroke-width="4" stroke-dasharray="7 4"/></g><text x="243" y="172" fill="#facc15" font-size="15" text-anchor="middle">cut: position 2</text><text x="12" y="202" fill="#fb8b8b" font-size="15" text-anchor="start">no cut: 240 against 130</text><text x="12" y="226" fill="#34d399" font-size="15" text-anchor="start">at the cut: 130 against 130</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M110 92H236"/></circle></svg>
```

::: teorema The table furthest behind is in charge
A copy receives the changes to each table $i$ in order and already has all of them up to position $p_i$. It keeps versions, as in [aula:mvcc]. Then the latest consistent cut it can serve is $p^* = \min_i p_i$.
:::
::: demonstracao
At $p^*$, every table has $p_i \ge p^*$, so it has received all the changes up to there. With the versions kept, each one can be read as it was at $p^*$. That is a consistent cut.

For $p > p^*$, take the table with $p_i = p^*$. The copy doesn't know whether it changed between $p^* + 1$ and $p$. If it did, the read would be wrong. Without other information, the copy can't promise.
:::

This is the rule in Google's system: it announces a safe instant, and the delay of that instant is that of the slowest partition [@yang2020, p. 3323]. The consequence is awkward. **Adding one more table to the copy may worsen the freshness of them all.** And a copy that shows each table "as fresh as possible" looks better on the delay dashboard and is worse to use.

# imagine
## What the bakery doesn't tell you
The analogy gets the three ways out right, and the reason for each. It hides four things.

**The counter keeps the receipts until the back room reads them.** If the person at the back is away, the receipts pile up on the counter. In a database, that pile is the log, and it takes up the disk of those who sell.

**A receipt may arrive twice.** Whoever adds up needs to know which ones are already in. A number on the receipt solves it, as long as someone checks it.

**The second, identical counter isn't independent.** It copies the first, including the order to throw away what is no longer needed. If someone at the back is still reading a slip that the front counter has ordered to be discarded, one of the two gives way.

**At the rebuilt counter, the staff are the same.** There is a selling side and an adding side, and the same person runs between the two. The furniture has a new name. The contest for hands goes on.

# preveja
## Four bets on the three options
**"The replica is on another machine, so the report doesn't touch the tills' database."** False under one of the most used settings. The next part shows a report on the replica holding 200,000 versions in the main database.

**"With HTAP, there is no more copy."** All four types of architecture in the survey by Zhang and colleagues have rows **and** columns, with some synchronisation between them [@zhang2024, section 1.1]. The copy has changed owner: the vendor looks after it. That is worth money, and it is an honest reason to buy. It isn't the same as not existing.

**"Zero delay is always better."** A 2024 test compared five systems. The one that guaranteed zero delay lost 95% of its throughput of transactions with analysis inside, with both workloads at their maximum, because the read waits for the copy to catch up [@zhang2024hy, p. 948].

**"HTAP is a category, so the products are alike."** In Ferreira's thesis, at the Federal University of Pernambuco in Brazil, three products sold as HTAP had three different architectures. On the larger database in the test, with everything in one wide table, two became faster than with a star, and the third couldn't run for lack of memory [@ferreira2024, p. 96, 98-99]. Choosing "an HTAP" is still not choosing anything.

A warning about that last study: it ran only analysis queries. It tells you how each product adds up, not how it lives alongside sales.

# rodar
## The replica has three ways out, and all three charge
The first pass said that no way out is free for the long query on the replica. You can watch this happen, and you can prove that it isn't for want of a better setting.

We set up PostgreSQL 18.7 and a replica on the same machine. On the replica, an eight-second query reads table `t`, with 10,000 rows. On the primary, 20 updates of the whole table, each followed by a clean-up. We repeated it with three settings. The script doesn't run on the page, because it needs two servers:

```sql
-- on the replica, one setting at a time
alter system set max_standby_streaming_delay = '0';   -- 1. cancel at once
alter system set max_standby_streaming_delay = '-1';  -- 2. always wait
alter system set hot_standby_feedback = on;           -- 3. tell the primary
```

| Setting on the replica | Long query | What a new query saw, 3 s later | Dead versions held on the primary | Pages in the table on the primary |
|---|---|---|---|---|
| 1. cancel at once | error: `canceling statement due to conflict with recovery` | the current value, 20 | 0 | 247 |
| 2. always wait | finished | the value from the first round, 1; 53 MB of log were still to come | 0 | 247 |
| 3. tell the primary | finished | the current value, 20 | 200,000 | 2,593 |

On the second row, notice who pays: **everyone else** reading that replica saw old data because of one query. On the third, the ones who pay are the tills, on another machine.

::: teorema A page-based replica can't serve all three corners
A replica applies a primary's records in order and keeps no versions of its own. No setting guarantees, at the same time and for queries of any length: (a) the query finishes with the right answer; (b) the replica's delay stays below a limit $D$; (c) the primary cleans up without consulting the replica.
:::
::: demonstracao
Suppose (b) and (c). Start a query on the replica, with photo $s$, that lasts longer than $D$ and reads row $x$ last. Right after it starts, the primary changes $x$ and cleans up the old version. By (c), it does so without knowing about the query. The record of the clean-up goes to the replica, which by (b) has to apply it within $D$. When the query reaches $x$, the version for photo $s$ no longer exists. It gives a wrong answer or is cancelled, against (a).
:::

```svg alt="Triangle with three corners: long query finishes, copy up to date and primary cleans up" legenda="Each side of the triangle is a PostgreSQL setting. It serves the two corners it touches and leaves the third out."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M200 52L62 200H338Z" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="200" cy="52" r="13" fill="#6aaeff"/><circle cx="62" cy="200" r="13" fill="#34d399"/><circle cx="338" cy="200" r="13" fill="#c084fc"/><text x="200" y="26" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">long query finishes</text><text x="12" y="234" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">copy up to date</text><text x="388" y="234" fill="#c084fc" font-size="16" text-anchor="end" font-weight="700">primary cleans up</text><text x="200" y="126" fill="#e6edf3" font-size="15" text-anchor="middle">choose two;</text><text x="200" y="148" fill="#e6edf3" font-size="15" text-anchor="middle">the third one pays</text><text x="200" y="184" fill="#facc15" font-size="15" text-anchor="middle"></text><circle class="pulso" r="8" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M200 52L338 200H62Z"/></circle></svg>
```

The proof also shows the **way out through the door**: denying the assumption. A copy fed by row changes, not by pages, keeps its own versions and cleans up when it likes. Google's system keeps ten hours of them [@yang2020, p. 3316]. It is an advantage of CDC that doesn't appear in the lesson's decision table, and in some cases it weighs more than the column layout.

The manual offers one consolation about the third setting: the clean-up ends up no worse than if the query ran on the primary, and the rest of its work still stays away from there [@pgstandby].

## The smallest possible delay isn't zero, and it has a formula
The exercise in the first pass found the longest interval that fitted within 300 seconds. The opposite question is more useful when buying: **what is the smallest delay this route can give?**

::: teorema Smallest worst delay of a copy loaded in batches
Capture takes $c$ seconds. A load starts every $I$ seconds and lasts $a + \rho I$: a fixed part $a$ and a part proportional to the changes that have piled up. The number $\rho$ is how **busy** the load is, the loading time that one second of changes asks for. A load only starts after the previous one ends.

If $\rho \ge 1$, the copy never keeps up. If $\rho < 1$, the smallest worst delay is
$$ c + \frac{2a}{1 - \rho}, \qquad \text{with } I = \frac{a}{1 - \rho} $$
:::
::: demonstracao
The rule about loads requires $a + \rho I \le I$, or $I(1 - \rho) \ge a$. With $\rho \ge 1$ and $a > 0$ that is impossible. With $\rho < 1$, it requires $I \ge a/(1 - \rho)$.

In the worst case, the change narrowly misses a load: it waits for the capture, one interval and the next load, $c + I + a + \rho I$. That sum grows with $I$, so the minimum is at the smallest $I$ allowed. There the load lasts exactly $I$, and the sum is $c + 2I$.
:::

```python rodar
capture, fixed = 40, 20


def load(interval, busy):
    return fixed + busy * interval


print("busy  shortest interval  worst delay")
for busy in (0, 0.5, 0.8, 0.9, 0.95):
    interval = fixed / (1 - busy)
    worst = capture + interval + load(interval, busy)
    print(f"{busy:>4.0%}{interval:>17.0f} s{worst:>11.0f} s")
```

```svg alt="Curve of the smallest possible delay, almost flat up to 80% busy and almost vertical after 90%" legenda="Further right, the load spends more of its time only keeping up with the changes. The curve crosses the limit between 80% and 90%."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M56 20V200H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M56 143H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 185L59 185L62 185L66 185L69 185L72 184L75 184L78 184L82 184L85 184L88 184L91 184L94 184L98 184L101 184L104 184L107 183L110 183L114 183L117 183L120 183L123 183L126 183L130 183L133 183L136 182L139 182L142 182L146 182L149 182L152 182L155 181L158 181L162 181L165 181L168 181L171 181L174 180L178 180L181 180L184 180L187 180L190 179L194 179L197 179L200 179L203 178L206 178L210 178L213 178L216 177L219 177L222 177L226 176L229 176L232 176L235 175L238 175L242 174L245 174L248 174L251 173L254 173L258 172L261 171L264 171L267 170L270 170L274 169L277 168L280 167L283 166L286 165L290 164L293 163L296 162L299 161L302 160L306 158L309 156L312 155L315 153L318 150L322 148L325 145L328 142L331 138L334 134L338 129L341 124L344 117L347 108L350 98L354 85L357 67L360 41" fill="none" stroke="#fb8b8b" stroke-width="4"/><text x="66" y="135.33333333333334" fill="#facc15" font-size="15" text-anchor="start">limit: 300 s</text><text x="56" y="222" fill="#a9b7c6" font-size="15" text-anchor="start">0%</text><text x="384" y="222" fill="#a9b7c6" font-size="15" text-anchor="end">busy: 95%</text><text x="66" y="34" fill="#fb8b8b" font-size="15" text-anchor="start">smallest possible worst delay</text><circle class="pulso" r="7" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M56 185L59 185L62 185L66 185L69 185L72 184L75 184L78 184L82 184L85 184L88 184L91 184L94 184L98 184L101 184L104 184L107 183L110 183L114 183L117 183L120 183L123 183L126 183L130 183L133 183L136 182L139 182L142 182L146 182L149 182L152 182L155 181L158 181L162 181L165 181L168 181L171 181L174 180L178 180L181 180L184 180L187 180L190 179L194 179L197 179L200 179L203 178L206 178L210 178L213 178L216 177L219 177L222 177L226 176L229 176L232 176L235 175L238 175L242 174L245 174L248 174L251 173L254 173L258 172L261 171L264 171L267 170L270 170L274 169L277 168L280 167L283 166L286 165L290 164L293 163L296 162L299 161L302 160L306 158L309 156L312 155L315 153L318 150L322 148L325 145L328 142L331 138L334 134L338 129L341 124L344 117L347 108L350 98L354 85L357 67L360 41"/></circle></svg>
```

The model belongs to this lesson, and it assumes a constant pace of changes. It says three things that meetings tend to get wrong. A machine 10% faster helps a lot when you are 90% busy and hardly at all when you are 50% busy. The fixed part, such as opening a connection and publishing the table, counts double. And near 100% the copy isn't "a little behind": it is lost. Sirin and colleagues observed the same in HTAP systems: when sales generate fresh data faster than the system propagates it, the query time shoots up [@sirin2021].

## The photo by page duplication
One of the first HTAP designs copied nothing on purpose. HyPer, in its first version, asked the operating system for a copy of the whole process. The two sides shared the same memory, and only the page where a sale wrote was duplicated, at that moment. The photo was ready in about 10 milliseconds, almost regardless of the size of the database [@kemper2010, p. 9 to 11 of the PDF].

The price lies in the size of the page, 4 kB: changing 100 bytes copies 4,096. How many pages end up copied? The sum is the same as for the changed rows in [aula:mvcc].

```python rodar
import math

pages, page, change = 1_000_000, 4096, 100
print("changes     pages copied  bytes per byte changed")
for changes in (10_000, 100_000, 1_000_000, 5_000_000):
    copied = pages * (1 - math.exp(-changes / pages))
    times = copied * page / (changes * change)
    print(f"{changes:>9}{copied / pages:>14.1%}{times:>22.0f}")
```

With few changes, each byte changed costs 41 copied. With many, the changes fall on pages already copied, and the price per byte drops, but almost all the memory is doubled. Raza and colleagues measured the trade with 16 identical queries: if each query wants fresh data, page duplication wins on the queries and takes throughput from sales; if several share one photo, it pays to transfer the changes in one go [@raza2020, p. 1-2]. The question "how many reports fit in one photo?" already guides the choice.

# linhas
## Four systems read from the inside
Product sheets say "real time". The authors' own papers say more, and can be cited. Every number in this table was measured by the people who built the system.

| System | What travels | How the read becomes consistent | Measured effect on operations | Measured delay |
|---|---|---|---|---|
| TiDB [@huang2020, p. 3077, 3081-3082] | the replication log, to nodes that convert it into columns | the replica asks the leader how far it must go and waits to get there | up to 10% fewer transactions | on the larger database, from 85% to over 99% of changes visible in under 1 second |
| F1 Lightning [@yang2020, p. 3316, 3323-3324] | changes captured from the source database | one safe instant, the same for every partition | not reported in the parts read | shown in a chart; they put availability before freshness |
| PolarDB-IMCI [@wang2023, p. 1-2] | the recovery log itself, reused | replays the log on read-only nodes | under 5% | under 5 ms typically, under 30 ms with a heavy workload |
| Colibri [@schmidt2024, p. 3290] | nothing: hot rows and cold columns in one engine | the database's own | up to 10 times more performance with a mixed workload | does not apply |

Notice that the second system sped up medium-sized queries almost 12 times, in processor time at the data source [@yang2020, p. 3324], without altering the source database. It is the closest result to what the pharmacy chain in the lesson is looking for.

Don't rank the table by delay. The tests use different workloads, sizes and machines, and "delay" isn't measured at the same point in all of them.

## Reserving or sharing: the shape of the contest
HTAP is often sold with the phrase "no interference". The right question is what happens when both workloads want the whole machine.

::: teorema Fixed reservation against sharing on the fly
On its own, a machine does at most $V$ sales per second or $R$ reports per hour, and the work adds up. Sharing on the fly, the possible pairs $(v, r)$ are those with $v/V + r/R \le 1$. Reserving a fraction $\alpha$ for sales, they are those with $v \le \alpha V$ and $r \le (1 - \alpha)R$. Every pair possible with a reservation is possible without it, and the two limits touch at a single point.
:::
::: demonstracao
If $v \le \alpha V$ and $r \le (1-\alpha) R$, then $v/V + r/R \le \alpha + (1 - \alpha) = 1$. Equality needs both at once: $v = \alpha V$ and $r = (1 - \alpha)R$.
:::

```svg alt="Straight line from the most reports to the most sales and, inside it, a rectangle that is half of each" legenda="The line is the shared machine; the yellow dot shows one workload growing at the expense of the other. The rectangle is smaller, but each of its sides is guaranteed."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M50 20V200H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 40L364 200" stroke="#c084fc" stroke-width="4"/><rect x="50" y="120" width="157" height="80" rx="2" fill="#6aaeff" opacity=".35"/><path d="M50 120H207V200" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="226" y="84" fill="#c084fc" font-size="15" text-anchor="start">shared on the fly</text><text x="62" y="166" fill="#6aaeff" font-size="15" text-anchor="start">half</text><text x="62" y="186" fill="#6aaeff" font-size="15" text-anchor="start">reserved</text><text x="384" y="222" fill="#a9b7c6" font-size="15" text-anchor="end">sales per second</text><text x="58" y="32" fill="#a9b7c6" font-size="15" text-anchor="start">reports per hour</text><circle class="pulso" r="7" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M50 40L364 200L50 40"/></circle></svg>
```

Sharing on the fly is never worse **in total**. What the reservation buys is something else: with it, sales don't fall when someone runs ten reports. Without it, they fall to zero, if nobody sets a limit. It is the same guarantee that [aula:oltp] worked out as idle capacity.

Milkai and colleagues turned that drawing into a measure: they run the system with various mixtures and trace the **throughput frontier** [@milkai2022]. A curve pressed against the frame of the chart means the workloads hardly see each other. A curve below the diagonal means they get in each other's way **beyond** a fair split [@zhang2024, section 5.4]. The model above doesn't explain that case, because it assumes the work only adds up. In practice the workloads also compete for fast memory: Sirin and colleagues measured a fall of up to 42% in transactions merely from sharing the machine [@sirin2021]. **Ask the vendor for the curve, not for two peak numbers.**

## Repeating without adding twice
After a crash, the log reader may receive changes it has already applied. The PostgreSQL manual says the reader's position is only saved from time to time, and that avoiding the effect of repetition is the receiver's job; it suggests storing the last position seen [@pglogical].

```python rodar
events = [
    (1, "centre", 5),
    (2, "north", 3),
    (3, "centre", 2),
    (4, "north", 4),
    (5, "centre", 1),
]


def add_directly(copy, event):
    _, shop, sold = event
    copy[shop] = copy.get(shop, 0) + sold


def add_with_position(copy, event):
    position = event[0]
    if position > copy.get("position", 0):
        add_directly(copy, event)
        copy["position"] = position


for name, apply in (
    ("directly", add_directly),
    ("with position", add_with_position),
):
    copy = {}
    for event in events[:4]:
        apply(copy, event)
    for event in events[2:]:  # crashed and resumed at position 3
        apply(copy, event)
    print(f"{name:<14} centre {copy['centre']}  north {copy['north']}")
print("correct        centre 8  north 7")
```

::: teorema Storing the position removes the repetition
The copy stores an event's position **in the same transaction** in which it applies the event. It ignores every event with a position lower than or equal to the stored one. The reader always restarts from a point already applied or from the next one, and delivers in order. Then the copy ends in the same state it would have reached with no crash at all.
:::
::: demonstracao
It always holds that the copy's state is the result of applying each event once, up to the stored position $p$. At the start, $p = 0$ and nothing has been applied. An event with a position up to $p$ is ignored, and nothing changes. The first one with a higher position is the one after $p$, because the reader skips no events: it is applied and $p$ moves on, together. If the machine crashes in between, the transaction undoes both. At every moment the property stays true.
:::

The words "in the same transaction" are the part that fails in practice. Writing the sum to one system and the position to another reopens the gap between the two. How to capture the changes and what to do with deletions is the subject of [aula:cdc].

## The log that waits for someone who isn't coming
The most dangerous price of CDC sits in the source database. PostgreSQL keeps a marker per reader, and doesn't delete log that the reader hasn't confirmed, **even with nobody connected** [@pglogical]. On our server, we created a marker and read nothing. After 5, 10, 15 and 20 updates of the 10,000-row table, it was holding 28, 60, 92 and 124 MB.

```svg alt="The disk of the tills' database fills with log while the copy's reader is stopped; a yellow line marks the ceiling" legenda="The log grows because the reader has not read it. The ceiling decides who loses: without it, the tills' database stops; with it, the copy has to be rebuilt."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="12" y="24" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">tills' disk</text><rect x="20" y="40" width="120" height="150" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect class="move" x="24" y="90" width="112" height="96" rx="4" fill="#fb8b8b" opacity=".75"><animate attributeName="height" values="6;96;142;142;6" dur="8s" repeatCount="indefinite"/><animate attributeName="y" values="180;90;44;44;180" dur="8s" repeatCount="indefinite"/></rect><text x="80" y="136" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">log</text><path d="M144 72H236" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="6 5"/><text x="190" y="62" fill="#a9b7c6" font-size="15" text-anchor="middle">stopped</text><rect x="244" y="40" width="136" height="64" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="312" y="78" fill="#34d399" font-size="15" text-anchor="middle">copy's reader</text><path d="M14 66H146" stroke="#facc15" stroke-width="3"/><text x="160" y="132" fill="#facc15" font-size="15" text-anchor="start">log ceiling</text><text x="160" y="156" fill="#e6edf3" font-size="15" text-anchor="start">below: the copy waits</text><text x="160" y="176" fill="#e6edf3" font-size="15" text-anchor="start">above: the copy dies</text></svg>
```

The time until it fills is a division: free space over the rate of log. What calls for a decision is what to do before then. The `max_slot_wal_keep_size` setting puts a ceiling on it, and the default is **no ceiling**. Above it, the log is discarded, and the copy may be unable to carry on [@pgreplica]. These are two losses of very different sizes:

| No ceiling | With a ceiling |
|---|---|
| the copy never misses a change | the copy may die and need a full load |
| the source database stops when the disk fills | the source database doesn't stop because of the copy |
| the worst case falls on those who sell | the worst case falls on those who analyse |

The product's default chose to protect the copy. Hardly any company would choose that if the question were asked out loud.

# quebre
## The number lost in citation
In a survey of the field, you read that TiDB takes **up to** 1,000 milliseconds to bring the changes to the copy [@zhang2024, section 2.2]. The lesson [aula:oltp] repeats the sentence with its source. We went to the original paper.

Its table 4 shows the distribution. With the 100-warehouse database and 32 analysis clients, 84.82% of changes were visible in under 1 second with 64 sales clients, and 87.17% with 1,024 [@huang2020, p. 3082]. **Between 13% and 15% took longer than that.** One second isn't the ceiling. It is a point on the distribution, and the tail was left out.

Nobody lied. A summary swapped "most in under 1 second" for "up to 1 second", and the second form is the one that goes into contracts. If the pharmacy dashboard had a 1-second limit, one change in every seven would arrive late. Before you compare systems on freshness, ask for the percentile that matters to the decision, and with how many queries running at once.

## The winner changes with the size of the database
HyBench, from 2024, runs the same workload on five systems: an ordinary PostgreSQL with a row-based replica and four HTAP products. It combines the throughput of sales, of analysis and of mixed operations with freshness in a single score [@zhang2024hy, p. 939, 948-949].

```svg alt="Three groups of bars; the replica is the tallest at size 1 and sits lower at 10 and 100" legenda="Yellow is an ordinary PostgreSQL replica. It wins on the small database and loses as the data grows. At size 100, one of the products has no result."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="12" y="22" fill="#a9b7c6" font-size="15" text-anchor="start">overall score, within each size</text><rect x="18" y="52.0" width="18" height="120.0" rx="3" fill="#facc15"/><rect x="40" y="131.125" width="18" height="40.875" rx="3" fill="#6aaeff"/><rect x="62" y="96.625" width="18" height="75.375" rx="3" fill="#34d399"/><rect x="84" y="72.25" width="18" height="99.75" rx="3" fill="#c084fc"/><rect x="106" y="97.0" width="18" height="75.0" rx="3" fill="#fb8b8b"/><text x="72" y="194" fill="#e6edf3" font-size="15" text-anchor="middle">size 1</text><rect x="146" y="89.56708407871199" width="18" height="82.43291592128801" rx="3" fill="#facc15"/><rect x="168" y="89.35241502683364" width="18" height="82.64758497316636" rx="3" fill="#6aaeff"/><rect x="190" y="52.0" width="18" height="120.0" rx="3" fill="#34d399"/><rect x="212" y="102.87656529516994" width="18" height="69.12343470483006" rx="3" fill="#c084fc"/><rect x="234" y="79.04830053667263" width="18" height="92.95169946332737" rx="3" fill="#fb8b8b"/><text x="200" y="194" fill="#e6edf3" font-size="15" text-anchor="middle">size 10</text><rect x="274" y="138.46288209606988" width="18" height="33.53711790393013" rx="3" fill="#facc15"/><rect x="296" y="143.70305676855895" width="18" height="28.29694323144105" rx="3" fill="#6aaeff"/><rect x="318" y="52.0" width="18" height="120.0" rx="3" fill="#34d399"/><rect x="340" y="139.64192139737992" width="18" height="32.35807860262008" rx="3" fill="#c084fc"/><text x="328" y="194" fill="#e6edf3" font-size="15" text-anchor="middle">size 100</text><rect x="12" y="208" width="14" height="14" rx="3" fill="#facc15"/><text x="32" y="221" fill="#facc15" font-size="15" text-anchor="start">row replica</text><rect x="200" y="208" width="14" height="14" rx="3" fill="#6aaeff"/><rect x="222" y="208" width="14" height="14" rx="3" fill="#34d399"/><rect x="244" y="208" width="14" height="14" rx="3" fill="#c084fc"/><rect x="266" y="208" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="294" y="221" fill="#a9b7c6" font-size="15" text-anchor="start">four HTAP</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M27 44L155 44L283 126"/></circle></svg>
```

| Size of the database | Score of the ordinary replica | Best HTAP | Place of the replica |
|---|---|---|---|
| 1 | 320 | 266 | 1st of 5 |
| 10 | 384 | 559 | 4th of 5 |
| 100 | 256 | 916 | 2nd of 4 |

On the small database, the most modest option beat all four specialised ones. It is the evidence that was missing for the lesson's condition: "if the volume is small, a replica does the job". On the large one, one of the products scored more than three times as much.

::: limite Why not decide with this table
The single score mixes four measures with a weight the authors chose. The differences in the middle of the table are small: at size 10, the replica scored 384 and the one in third place 385. And the four products appear as A1 to A4, with no names.

The reason for the anonymity teaches something about buying. The authors explain that these products' licences **forbid publishing test results** without the vendor's permission [@zhang2024hy, p. 946]. If your contract has that clause, you can measure and decide, but perhaps you can't tell. Ask the legal team before you promise a public report.
:::

## Whoever chooses the weights chooses the winner
The lesson had a decision matrix in which CDC wins. Let us go back to the meeting at the Boa Rua chain where it was made. The people and the numbers are still fictional.

The scores were already on the board, and all three people agreed with them. The weights were missing. Samara, who looks after the data, proposed scanning with a weight of 3. Dalva answers for the tills and thought cost and operation were worth more: the early mornings of those who run things appeared nowhere. Ivo, from planning, put a weight of 3 on delay. Each presented their sum.

```python rodar
from collections import Counter
from itertools import product

criteria = ("scanning", "delay", "cost", "operation")
scores = {
    "replica": (1, 4, 4, 3),
    "CDC": (4, 3, 3, 2),
    "HTAP": (3, 4, 1, 3),
}


def total(option, weights):
    return sum(n * p for n, p in zip(scores[option], weights))


def winner(weights):
    points = {option: total(option, weights) for option in scores}
    best = max(points.values())
    owners = [o for o in points if points[o] == best]
    return owners[0] if len(owners) == 1 else "tie"


def count():
    return Counter(winner(w) for w in product((1, 2, 3), repeat=4))


for who, weights in (
    ("Samara", (3, 1, 2, 1)),
    ("Dalva", (1, 1, 3, 2)),
    ("Ivo", (2, 3, 1, 3)),
):
    points = [total(o, weights) for o in scores]
    print(f"{who:<7}{weights}  {points}  wins: {winner(weights)}")
print(count().most_common())
```

Each person, with weights they would defend in public, arrived at the option they already preferred. In the 81 combinations of weights from 1 to 3, the replica wins 35, CDC 30 and HTAP 4. A matrix like this doesn't decide. It dresses a preference in arithmetic.

### What each of them hadn't said
**Samara** would gain a team with the CDC copy. It wasn't her motive, but it was an interest, and she was the first to say so: "the option I am defending makes my area bigger; take that into account".

**Dalva** had done the sum for the log. It is 2 GB an hour, with 60 GB free. If the copy's reader stops at 6 pm on Friday, the tills stop at midnight between Saturday and Sunday. The copy is Samara's; the on-call duty would be hers.

**Ivo** had a concrete case. The week before, a shop had gone without insulin for three hours because the restocking order was looking at old stock. To him, "real time" meant that.

### You can't buy off a constraint with points
The first way out was to notice an error of method. In the sum, a 4 for cost makes up for a 1 for scanning. But the replica **can't** add up three years in time, and no discount changes that. The lesson's program did the right thing: it ruled options out by constraint, one at a time. Weights only serve to choose among those that passed. The general subject is in [aula:ponderar].

The second way out was to ask Ivo which decision would change with a one-second delay. For the three-year dashboard, none: it is read on Mondays. For the insulin order, yes, and that isn't analysis. It is **one** shop, **one** product, a search by key, which the tills' database answers without strain. His need was real and was tied to the wrong option.

### What was agreed, and who lost what
They chose CDC. The log in the tills' database was given a ceiling of 40 GB. If the reader stops, there are 20 hours to repair it; after that, the copy dies, not the tills. Rebuilding it takes nine hours, and that night's duty belongs to Samara's team, in writing. The restocking screen now looks up stock directly at the source, only by shop and product.

Dalva accepted one more dependency on the database she protects. Samara accepted an on-call duty she didn't have. And Ivo was left without the one-second dashboard, which he had promised to the board; Samara went with him to give the news, with the restocking screen ready to show.

### Does fixing the criteria first change the result?
Eric Uhlmann and Geoffrey Cohen asked people to assess applications for a senior police post. They didn't see the qualifications differently according to the applicant's gender. They changed **the importance** of each qualification, in favour of whoever they preferred. In the third experiment, with 117 visitors to a beach and a fair, half stated their criteria before seeing the application. Without that statement, men rated the male applicant higher; with it, the difference disappeared [@uhlmann2005, p. 478].

These are decisions on paper about hiring, with small samples, and the step to databases is this lesson's. The scene uses the mechanism, not the size of the effect. Anyone who saw the scores before choosing the weights can no longer choose as if they hadn't. Notice too a finding from the first experiment: those who called themselves most objective were the ones who adjusted the criteria most [@uhlmann2005, p. 476-477]. Declaring yourself neutral protects nobody.

::: exercicio The weights came afterwards
In another company, the comparison of three vendors already has its scores. Your manager writes: "I adjusted the weights, now vendor B is in front; you can finish the presentation". You don't know why he changed them. Write the reply, in up to six sentences.
:::
::: solucao
One version: "Got it, Heitor. With the weights we agreed on 3 November, A is in front; with the new ones, B is. What have you seen that makes the deadline count for more now? If it is a new fact, I will write the reason and the date on the first page, and the change will be well defended. If it is a preference, I suggest showing both sums and saying which we recommend. I can finish today either way."

**Marking, from 0 to 5.** Shows that the change of weights changed the winner (1). Asks for the reason without assuming bad faith (2). Proposes recording the reason and the date (1). Offers a way that doesn't hide the first sum (1). Changing the spreadsheet in silence scores zero, and so does accusing the manager in the reply.
:::

**One step up.** A specialist separates constraint from preference before any score. A principal asks for the weights **in writing, before the scores**, from the people who will live with the result, and shows how many combinations would change the winner. A director notices what the meeting revealed about her: she asked for "real time" without saying for which decision, and three areas spent a month filling the words with what each of them needed.

# agora
## Exercises, from the sum to the examining board
::: exercicio What kind of copy is this?
Answer the three questions in the definition for each arrangement: (a) a PostgreSQL replica used by a dashboard; (b) a file with every order, generated at night; (c) a database that keeps each table in rows and, on other nodes, in columns, fed by the same log.
:::
::: solucao
(a) Pages travel, through the log. They arrive in the same layout. The read is of a state that existed, because the log is applied in order, with a delay that depends on the setting.
(b) The whole table travels. The layout is whatever the person generating it chooses. The instant is that of the photo used to generate it, **if** the whole file comes from a single photo. Two files, from two photos, don't agree with each other.
(c) Changes travel, inside the product. They arrive in columns. The instant depends on whether the read waits for the column nodes: ask the manual.
:::

::: exercicio Does it fit in two minutes?
A copy has a 15-second capture, a fixed loading part of 12 seconds and is 70% busy. The limit is 120 seconds. (a) Does it fit? (b) At month end, changes rise by 30%. Does it still fit? (c) What pays more at month end: halving the fixed part or replacing the machine with one 20% faster on the proportional part?
:::
::: solucao
(a) $15 + 2 \cdot 12/(1 - 0.7) = 15 + 80 = 95$ seconds. It fits, with an interval of 40 seconds.
(b) It becomes $0.7 \cdot 1.3 = 0.91$ busy. The smallest worst delay goes to $15 + 24/0.09 \approx 282$ seconds. It doesn't fit. A rise of 30% in changes tripled the delay.
(c) Fixed part of 6: $15 + 12/0.09 \approx 148$ seconds. A machine 20% faster: it falls to $0.91/1.2 \approx 0.758$ busy, and the delay to $15 + 24/0.242 \approx 114$ seconds. The machine pays more here, and only it fits the limit. When the load is far from busy, the answer turns round.
:::

::: exercicio A ceiling for the log
The source database generates 1.5 GB of log an hour on an ordinary day and 4 GB an hour at the peak of a promotion. There are 90 GB free, and house policy forbids using more than 70% of them for the copy. The copy's team works from 8 am to 8 pm, Monday to Friday. What ceiling do you set? What happens if the reader stops on a Friday at 8 pm?
:::
::: solucao
The highest ceiling is $0.7 \cdot 90 = 63$ GB. At the ordinary pace, that lasts 42 hours; at the peak, 15 hours and 45 minutes.

From Friday at 8 pm to Monday at 8 am there are 60 hours. Even at the ordinary pace the ceiling is reached on Sunday at 2 pm, and the copy has to be rebuilt. There are three honest answers: someone on call on Saturday, with an alarm at 20 GB; accepting in writing the reload on Monday, with the dashboard down for some hours; or more disk. Setting the ceiling at 90 GB only transfers the risk, in silence, to those who sell.
:::

::: exercicio The dashboard that doesn't add up
A dashboard shows the day's sales and the number of items. Now and then there is a sale with no item. The team checked: each table in the copy is at most 20 seconds behind. Explain the cause and give two fixes, with the price of each.
:::
::: solucao
The tables are at different positions in the log. Sales have reached position 900 and items 870, for example. Each delay is within the limit, and the cut isn't consistent.

**Fix 1:** publish a single position, the lowest among the tables, and read them all up to it. Price: the dashboard takes on the delay of the slowest, and the copy has to keep versions or publish the two tables together. **Fix 2:** put sale and items in the same load and the same write transaction. Price: the load gets bigger, and the fixed part may double the shortest interval.

Hiding the sales with no item in the query makes the symptom go away and leaves the total wrong.
:::

::: exercicio Qualifying level: do two replicas solve it?
A team proposes two page-based replicas: one with `hot_standby_feedback` on, for long reports, and another that cancels at once, for screens.
1. Does the proposal get round the theorem of the three corners?
2. Which of the two can take the primary's place in a failure, and why?
3. Let $\lambda$ be the number of changes per second and $L$ the length of the longest report. Write down how many dead versions the proposal holds on the primary and compare with running the report there.
4. Show a third architecture that meets (a), (b) and (c), and say which assumption of the theorem it denies.
:::
::: solucao
**1.** No. The theorem holds for each replica. The first gives up (c): the primary waits for it. The second gives up (a). The proposal separates **who** suffers each loss, which is useful, and removes neither.

**2.** The second. It is up to date, because nothing postpones the applying. The first also applies without postponing while the feedback works, but it carries the load of the reports at the moment of failure.

**3.** With clean-up by the mark, $\lambda L$ versions, as proved in [aula:mvcc]. It is the same number the report would hold on the primary. What changes is the rest: processor, memory and disk reads leave it.

**4.** A copy fed by row changes, with versions of its own. It denies the assumption that the replica applies the primary's clean-up. The long read holds versions **in the copy** (a), changes go on being applied (b), and the primary cleans up without knowing anything (c). The new cost: the log has to wait for the reader, and the primary's disk comes back into the sum through another door.

**Marking, from 0 to 10.** Item 1: 2 marks. Item 2: 2. Item 3: 3, with the comparison. Item 4: 3, one of them for remembering the log.
:::

## A research plan that fits in four weeks
**Question.** What is the distribution of your copy's delay, and does it change with the number of queries at once?

**Data.** A heartbeat row written at the source every second, as in [aula:replica], and the time at which it becomes visible in the copy. Store as well how many queries were running and how much log was still to come.

**Method.** Draw the whole curve, not the average. Compare hours with few and with many queries, on the same day of the week. Then change only the interval between loads on days drawn at random, and see whether the smallest delay follows the lesson's formula.

**Threats to validity.** The heartbeat measures a single table; your query reads several. A busy hour has more sales **and** more queries. The clocks of two machines disagree, which matters if the delay is a matter of milliseconds.

**What would change your mind.** If the delay doesn't depend on the queries, the contest isn't in the copy, and buying a machine for it won't help.

# lembrar
## What is proved, what was measured and what is a choice
- **Proved, within the model.** A page-based replica can't serve at once the long query, the up-to-date copy and free clean-up on the primary. A copy loaded in batches has a smallest delay, which explodes near 100% busy. The table furthest behind decides the consistent cut.
- **Measured by us, on PostgreSQL 18.7.** The replica's three settings charged three different people. A marker with no reader held 124 MB after 20 updates.
- **Measured by the builders.** Losses of 5% to 10% in sales with separate copies. Always read them with the tail.
- **A choice.** The ceiling on the log, the percentile promised, who is on call, and the weights, before the scores.

How far we read: of the 15 works in this lesson, 2 were read only as abstracts, and the note on each says so.

::: debate One system or a composed one?
**One**, argue Schmidt and colleagues: carrying data from one side to the other delays the information, and an engine with hot rows and cold columns can serve both workloads even when the data doesn't fit in memory [@schmidt2024, p. 3290].

**Composed**, answer Yang and colleagues with a real case: several transactional databases were in use, and replacing them all wasn't an option. The separate copy let each team look after its own system [@yang2020, p. 3313, 3316]. They say themselves that a new system, starting from nothing, would probably gain from a more tightly coupled design [@yang2020, p. 3314].

The two positions answer different questions: what to build, and what to do with what already exists. Ferreira's thesis reaches the same point: a single database is a good choice for those starting out, and replacing old systems brings an effort the test doesn't measure [@ferreira2024, p. 97].
:::

## Open problems
::: aberto Scheduling by all three things at once
The 2024 survey notes that known methods adjust resources by workload or by freshness, and that one is missing that considers workload, resources and freshness together [@zhang2024, section 6]. Raza and colleagues took a step: they switch the way of running according to what each query requires, with a gain of up to 50% in analysis over fixed schemes [@raza2020, p. 1].

**Question:** who defines the freshness each query needs? **Method:** ask the person querying to state it and compare with the decision taken afterwards. **Threat:** everyone asks for the maximum when asking is free. **Would change the conclusion:** if people stated generous limits, a rule-based scheduler would be enough.
:::
::: aberto A test that shows the tail and the consistency
Recent tests measure freshness with one number per query or an average [@zhang2024, sections 5.4 and 5.5]. **Question:** how many reads of a system mix different instants? **Data:** a workload in which two tables always have the same sum, such as orders and items. **Method:** count the reads in which the sums differ. **Threat:** systems that wait for the copy never fail and look perfect; measure the waiting too.
:::

## What to take into Monday
A card with six lines, to fill in before you hear any vendor: the decision the data serves; the delay accepted, with a percentile; what the query scans; who loses if the copy stops; the ceiling on the log; and the weights, signed. If the first line stays blank, the purchase can wait.

To carry on, read the F1 Lightning paper, which is the frankest about compromises, and sections 2 and 6 of the survey by Zhang and colleagues. Then set up a replica on your own machine and repeat the experiment of the three ways out.
