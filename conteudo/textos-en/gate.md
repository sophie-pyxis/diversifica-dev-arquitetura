# ideia
## Every response publishes something
"Block" sounds like doing nothing until you understand. That is not what happens. Whoever blocks today's load leaves yesterday's in place, and somebody decides with it. Whoever sets sixty rows aside publishes a total without them. Whoever warns publishes everything and bets that the warning will be read. **All three responses put a number on somebody's screen.** The choice is which number, and with what explanation next to it.

::: definicao Quality gate
A gate receives a load and a set of rules. It returns three things: what will be **published**, what was **held**, with a reason, and what will be **said** to those who use the data. To block is to hold the whole load. To quarantine is to hold some rows. To warn is to hold nothing and say something.
:::

The third return is the one missing from almost every design. The first pass asked for it: publish the count alongside. This lesson's scene shows that the count, on its own, can mislead.

## One idea from industry and one from statistics
**From the factory came the batch.** Sampling inspection accepts or refuses a whole consignment by looking at part of it. There are two ways out, and the decision is about the set. [aula:faseg] tells where it came from.

**From pattern recognition came the third way out.** In 1970, C. Chow dealt with machines that read characters and may say "I will not read this one". The paper's abstract describes an optimum rejection rule and the trade between making errors and rejecting [@chow1970]. Whoever rejects more makes fewer errors and gives somebody more work. A dissertation from the Federal University of Ceará, in Brazil, sums up the purpose: the doubtful case goes to an expert for examination, and some decisions that would have been right go with it [@oliveira2016, p. 17 and 18].

That last sentence is the quarantine. It holds good rows too. A recent review of the field separates two reasons for rejecting: the **ambiguous** case, which looks like both the good and the bad, and the **novel** case, different from everything seen before [@hendrickx2024, p. 1]. Both appear in the first pass's example. "Payment with no contract" is ambiguous. "Unknown channel" is novel. The first calls for examination. The second calls for a question to whoever looks after the channel.

## What stays with the neighbouring lessons
- [aula:contrato] says which rules exist and who agreed them. It proves which ones are decided row by row, and we use the result.
- [aula:evolucao] deals with a file whose **form** changed, and with what happens when nobody opens the tray. Here the form is right and the **value** is wrong.
- [aula:sdcontrato] works out whether to publish or hold when the alarm is often wrong, and [aula:poka] proves the general threshold for stopping.
- [aula:disjuntordados] stops the whole line because of delay or repeated failure. [aula:dlq] looks after the message that brings the program down.
- [aula:medallion] shows that accepted plus refused must add up to the total.

# imagine
## The festival gate gets the queue right and hides who stayed at the table
The picture gets the main point right: three problems, three responses, and the queue moves. It hides three things.

**The person at the side table is there.** Everyone can see them, and they complain. A held row does not complain. The one who complains is the supplier who was not paid, days later, somewhere else.

**The festival does not have to say how many were left out.** A table does. If the show starts with sixty people at the side table, the party is the same. If the month's total comes out sixty payments short, the total has changed.

**The tickets are alike.** Each is worth one person. In a table of payments, one row may be worth thirty, and another seven thousand. Counting rows treats the two as equal.

# preveja
## "Only 0.6% was left out"
The first pass set aside 60 rows in 10,000. Before you run this, write down what share of the **money** you think they represent. The amounts are invented.

::: experimento The same quarantine, in rows and in value
```sql rodar
create table payments as
select i as id,
       case when i % 166 = 0 and i <= 9960 then null else i end
         as contract,
       case when i % 166 = 0 and i <= 9960 then 7400 + i % 7 * 15
            else 80 + i % 41 end as amount
from range(1, 10001) t(i);

with sums as (
  select contract is null as held, count(*) as n,
         sum(amount) as amount
  from payments group by held
)
select held, n as row_count,
       round(100 * n / sum(n) over (), 1) as pct_rows,
       amount,
       round(100 * amount / sum(amount) over (), 1) as pct_amount
from sums order by held;
```
:::

Almost a third. The rows with no contract are large purchases, from new suppliers, and the small purchases have everything filled in. The sentence "99.4% approved" is true, and nobody who hears it would guess the 31%.

```svg alt="Two bars for the same load. In rows, 99.4% published and a thin sliver of 0.6% held. In value, 69% published and 31% held" legenda="They are the same sixty rows in both bars. Only the ruler changed."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="36" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">in rows</text><rect x="20" y="48" width="358" height="46" fill="#12281f" stroke="#34d399" stroke-width="2"/><rect x="376" y="48" width="4" height="46" fill="#fb8b8b"/><text x="180" y="77" fill="#34d399" font-size="15" text-anchor="middle">99.4% published</text><text x="380" y="114" fill="#fb8b8b" font-size="15" text-anchor="end">0.6% held</text><text x="20" y="150" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">in value</text><rect x="20" y="162" width="248" height="46" fill="#12281f" stroke="#34d399" stroke-width="2"/><rect x="268" y="162" width="112" height="46" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="144" y="191" fill="#34d399" font-size="15" text-anchor="middle">69% published</text><text x="324" y="191" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">31%</text><text x="380" y="230" fill="#fb8b8b" font-size="15" text-anchor="end">held</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" repeatCount="indefinite" path="M378 118L324 158"/></circle></svg>
```

::: teorema How far the cut moves the average
Let $q$ be the fraction of rows held, $\bar{x}_r$ their average and $\bar{x}_p$ the average of the published ones. Then the average of all rows minus the average of the published ones is $q\,(\bar{x}_r - \bar{x}_p)$.
:::
::: demonstracao
The average of all rows is $q\,\bar{x}_r + (1 - q)\,\bar{x}_p$. Subtracting $\bar{x}_p$ leaves $q\,\bar{x}_r - q\,\bar{x}_p$. $\blacksquare$
:::

The error is a product. A small $q$ guarantees a small error only if the held rows are **like** the published ones. In the example, a held row is worth 7,446 on average, and a published one 100. The product is 44, and the true average is 144.

The rule that comes out of this: every quarantine limit needs two rulers, rows **and** whatever the reader adds up. A limit of 1% of rows would have let this through. A limit of 1% of value would have blocked it.

## "What is not good is bad"
It sounds like a definition. In SQL, it is a defect. The load below has three rows: one right amount, one negative and one empty.

::: experimento Two tables that should add up to three
```sql rodar
create table load_in(id int, amount int);
insert into load_in values (1, 50), (2, -900), (3, null);

create table good as select * from load_in where amount > 0;
create table bad as select * from load_in where not (amount > 0);

select (select count(*) from load_in) as arrived,
       (select count(*) from good) as published,
       (select count(*) from bad) as held;
```
:::

Three arrived, and there is one in each table. The row with the empty amount is nowhere. For it, `amount > 0` is neither true nor false: it is unknown. `NOT` unknown is still unknown, and `WHERE` accepts only what is true. The cause is in [aula:null]. The effect here is worse than there, because the row vanished from the very place created so that nothing would vanish.

::: teorema When a rule and its negation cover everything
If a rule can give true, false or unknown, splitting by `rule` and `NOT rule` loses exactly the rows for which it gives unknown. Splitting by `rule IS TRUE` and `rule IS NOT TRUE` loses none and repeats none.
:::
::: demonstracao
`NOT` swaps true and false and keeps unknown. So a row passes the first filter if the rule is true, passes the second if it is false and passes neither if it is unknown. `IS TRUE`, on the other hand, always answers true or false: true in one of the three cases and false in the other two. `IS NOT TRUE` is the opposite answer in all three. Each row falls on one side, and on one only. $\blacksquare$
:::

::: experimento The same load, with no gap
```sql rodar
create table load_in(id int, amount int);
insert into load_in values (1, 50), (2, -900), (3, null);

select id, amount,
       case when (amount > 0) is true then 'published'
            else 'held' end as destination
from load_in order by id;
```
:::

The quarantine pattern in the Databricks documentation flags the row with `NOT(` rules `)` and then filters by false flag and true flag [@databricksq2026, Quarantine invalid records section]. In their example the rules are `IS NOT NULL`, which never give unknown, and the pattern works. Swap in a range of values and the gap opens. We did not run it on that product; the conclusion comes from the SQL rule. Test your own tool with an empty row before you trust it.

# rodar
## Three ways out, two thresholds
The challenge in the first pass found one turning point between publishing and blocking. With the quarantine in the middle, there are **two**. Think of a row that has a chance $p$ of being wrong.

- Publishing costs $E$ if it is wrong: on average, $p\,E$.
- Discarding costs $V$ if it is right: on average, $(1 - p)\,V$.
- Holding it for examination always costs $c$. We assume that the examination finds the truth.

::: teorema When the quarantine is worth it
The cheapest way out is to publish for small $p$ and to discard for large $p$. There is a band in the middle in which holding is the cheapest if, and only if,
$$ \frac{c}{E} + \frac{c}{V} < 1, $$
and the band runs from $c/E$ to $1 - c/V$. When it does not exist, the turn between publishing and discarding is at $V/(E + V)$.
:::
::: demonstracao
Holding beats publishing when $c < p\,E$, or $p > c/E$. It beats discarding when $c < (1 - p)\,V$, or $p < 1 - c/V$. Both are possible at once if, and only if, $c/E < 1 - c/V$, which is the condition in the statement. Below the band, $p\,E \le c$ and, since $p < 1 - c/V$, also $c < (1 - p)\,V$: publishing is the smallest. Above it, the argument is the same with the roles swapped. Without the band, holding is never the cheapest on its own, and publishing ties with discarding when $p\,E = (1 - p)\,V$. $\blacksquare$
:::

It is a version, for rows, of Chow's rule with a different cost for each error. The form with three constant costs is in the review by Hendrickx and colleagues [@hendrickx2024, p. 12]. The proof is ours. The program uses invented costs: 900 for publishing a wrong row, 300 for losing a right one.

::: experimento The price of the check decides whether the quarantine exists
```python rodar
def bands(error, loss, check):
    """Where each way out is cheapest, by chance of error."""
    publish_to = check / error
    discard_from = 1 - check / loss
    if publish_to < discard_from:
        return publish_to, discard_from
    turn = loss / (error + loss)
    return turn, turn


cases = {
    "cheap check": (900, 300, 12),
    "one-day check": (900, 300, 150),
    "check too expensive": (900, 300, 240),
}
for name, costs in cases.items():
    a, b = bands(*costs)
    print(f"{name:20} publish to {a:.0%}, discard from {b:.0%}")
```
:::

With a cheap check, almost everything doubtful deserves to be held. When the check takes up a day of somebody's time, the band shrinks. In the third row it has gone: the quarantine is the worst of the three ways out for **any** chance of error.

```svg alt="Three bars from 0% to 100% chance of error. With a cheap check, almost the whole bar is hold. With a one-day check, publish up to 17%, hold up to 50% and discard after that. With a check that is too expensive, the hold band disappears" legenda="Read each bar from left to right. The more expensive the check, the narrower the middle band."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">chance that the row is wrong</text><text x="30" y="62" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">cheap check</text><rect x="30.0" y="70" width="4.5" height="26" fill="#34d399"/><rect x="34.5" y="70" width="321.9" height="26" fill="#facc15"/><rect x="356.4" y="70" width="13.6" height="26" fill="#fb8b8b"/><text x="200.0" y="89" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">H</text><text x="30" y="132" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">one-day check</text><rect x="30.0" y="140" width="56.7" height="26" fill="#34d399"/><rect x="86.7" y="140" width="113.3" height="26" fill="#facc15"/><rect x="200.0" y="140" width="170.0" height="26" fill="#fb8b8b"/><text x="58.33333333333333" y="159" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">P</text><text x="143.33333333333331" y="159" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">H</text><text x="285.0" y="159" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">D</text><text x="30" y="202" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">check too expensive</text><rect x="30.0" y="210" width="85.0" height="26" fill="#34d399"/><rect x="115.0" y="210" width="0.0" height="26" fill="#facc15"/><rect x="115.0" y="210" width="255.0" height="26" fill="#fb8b8b"/><text x="72.5" y="229" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">P</text><text x="242.5" y="229" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">D</text><text x="30" y="258" fill="#a9b7c6" font-size="15" text-anchor="start">0%</text><text x="370" y="258" fill="#a9b7c6" font-size="15" text-anchor="end">100%</text><text x="200" y="280" fill="#e6edf3" font-size="15" text-anchor="middle">P publish, H hold, D discard</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M30 240H370"/></circle></svg>
```

This is where the first pass's forgotten warehouse lives. A quarantine that nobody empties has a huge cost of examination, because the examination never happens. The calculation says to close it, and to choose openly between publishing with a warning and discarding with a record. **The number that decides is $c$, and $c$ is a person's time.** Ask that person before you create the table.

## The same limit, on loads of different sizes
"Block above 1%" looks like the same rule every day. Suppose that on an ordinary day 0.6% of rows fail, and on a bad day 3%. The rows are independent, so that the calculation is possible.

::: experimento How often the 1% limit fires
```python rodar
from math import exp, lgamma, log


def chance_of_passing(n, rate, limit):
    most = n * limit // 100

    def term(k):
        c = lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
        return exp(c + k * log(rate) + (n - k) * log(1 - rate))

    return 1 - sum(term(k) for k in range(most + 1))


print("rows   good day (0.6%)    bad day (3%)")
for n in (100, 500, 2_000, 10_000):
    good = chance_of_passing(n, 0.006, 1)
    bad = chance_of_passing(n, 0.03, 1)
    print(f"{n:6}{good:15.1%}{bad:16.1%}")
```
:::

With 10,000 rows, the limit separates the two days very well. With 100, it blocks one **good** day in every eight and lets through one bad day in every five. One failure in 100 is already 1%. Two go past the limit.

Anyone who has large and small branches under the same rule is punishing the small ones. Three remedies, from the cheapest to the dearest: a minimum **number** of failures together with the rate, such as "above 1% and at least 10 rows"; grouping days for the small loads; or a limit for each size, taken from this calculation.

The fragile assumption is independence. Real failures come in clumps: one branch, one batch, one hour. In clumps, good days become more uneven, and the limit fires more often than the table promises. Use your own last ninety days in place of the formula, if you have them.

# linhas
## Line 3: the sum does not accept a quarantine
Why does "sum does not match the ledger" block everything, instead of setting aside the rows that spoil the sum? Because there is no way of knowing which they are. [aula:contrato] proves that a rule points at rows only when it holds for any part of the table and for any stack of good tables. The sum fails both.

| Type of rule | Example | What the failure points at | Possible response |
|---|---|---|---|
| row | empty contract, negative amount | the row | all three |
| group | repeated `id` | the group | hold the **group**, block or warn |
| table | sum, total rows | the load | block or warn |

The middle case calls for care. Faced with two records with the same `id`, many people keep the first and hold the second. "First" is the order in which the file came. If nothing in the rule says which one is right, hold both and say that there are two. Choosing one is a business decision disguised as cleaning.

Here too is the reason for the `limit` on line 4 of the first pass. A row rule with a 1% tolerance stops being a row rule: the **rate** is a measure of the table. The bad rows go to quarantine because of the rule. The load stops because of the rate. They are two gates, one inside the other.

## Holding one row drags others along
A contract is held because its supplier does not exist in the register. The payments under that contract are correct. If they are published, they point to a contract the table does not have. Whoever joins the two loses the payments with no warning, as in [aula:join].

::: teorema The smallest quarantine that leaves no loose end
Each row may depend on others. Let $B$ be the set of bad rows. Call $B^*$ the set formed by $B$ and by all the rows that depend on any of $B$, directly or indirectly. Then publishing everything except $B^*$ leaves no row pointing to a held one, and any other quarantine with that property that contains $B$ also contains $B^*$.
:::
::: demonstracao
Suppose a published row $x$ depends on a held row $y$, with $y$ in $B^*$. Then $x$ depends, through $y$, on some row of $B$, and would be in $B^*$. Contradiction.

Now let $Q$ be another quarantine that contains $B$ and leaves no loose end. If a row is in $B^*$, there is a chain of dependencies from it down to $B$. The last link is in $Q$, because $B \subseteq Q$. The one before depends on it, and has to be in $Q$, or it would be a loose end. Going up link by link, the whole chain is in $Q$. $\blacksquare$
:::

::: experimento Three bad rows, three sizes of quarantine
```python rodar
depends = {
    "payment 71": "contract 7",
    "payment 72": "contract 7",
    "payment 81": "contract 8",
    "receipt 71": "payment 71",
    "contract 7": "supplier A",
    "contract 8": "supplier A",
}


def drag(bad):
    held = set(bad)
    while True:
        new = {f for f, parent in depends.items() if parent in held and f not in held}
        if not new:
            return sorted(held)
        held |= new


print(drag({"receipt 71"}))
print(drag({"contract 7"}))
print(len(drag({"supplier A"})), "of 7")
```
:::

A row at the end takes only itself. A supplier takes everything. Work out the drag **before** you decide on the response: if holding one row holds half the load, blocking may be more honest. And if the drag is too large, there is a fourth way out, publishing the row flagged as "under examination", so that nothing is left loose. The price is that every reader has to know the flag.

## The gate has to stand before the door
The `dbt build` documentation describes the order of work: the model is written and **then** the data tests run on it. If a test fails, the models that depend on it are skipped [@dbtbuild2026, Skipping on failures and Tests sections]. That protects whoever comes next. Whoever reads the tested table directly is already seeing the data that failed.

The solution is to write alongside, check and only then change what the name points to.

::: experimento The reader never sees the version that failed
```python rodar
import duckdb

b = duckdb.connect()
b.execute("create table day_1 as select 1 as id, 50 as amount")
b.execute("create view payments as select * from day_1")


def publish(table, rows):
    b.execute(f"create table {table}(id int, amount int)")
    b.executemany(f"insert into {table} values (?,?)", rows)
    test = f"from {table} where (amount > 0) is not true"
    bad = len(b.execute(test).fetchall())
    if bad:
        return f"{table}: {bad} bad, the previous one stays"
    b.execute(f"create or replace view payments as select * from {table}")
    return f"{table}: published"


def show():
    return b.execute("from payments order by id").fetchall()


print(publish("day_2", [(1, 50), (2, None)]), show())
print(publish("day_3", [(1, 50), (2, 70)]), show())
```
:::

Day 2 was written and rejected, and the view stayed on day 1. The swap is a single command. Between checking and swapping, nobody may touch the new table; in a database with many people, that calls for a transaction or a table that nobody else knows about. The price is keeping two versions and a moment's wait. [aula:sdcontrato] uses the same swap in a complete case.

## The three responses do not record the same thing
The Databricks documentation has a detail that changes your Monday. The warn and drop responses leave measures of how many rows failed. The fail response, which interrupts the load, does **not**, because the run stops when it finds the bad row [@databricks2026, Expectation tracking metrics section]. On the day when you most need to know how many rows were bad, the tool knows that there was one.

There is another detail on the advanced patterns page. One of the ways of writing the quarantine joins two rules with "or" to count the held rows, while the row's flag requires both [@databricksq2026, Quarantine invalid records section]. Reading the logic, the count sees only rows in which **both** fail, and the flag holds rows in which **either** fails. The dashboard would show fewer than the table holds. This is our reading of the example on 30 December 2026, without running it on the product. The habit that remains works in any tool: the count of held rows comes from the table of held rows, and not from a second version of the rule.

# quebre
## One flight plan, and nowhere to set it aside
In August 2023, a single flight plan stopped automatic processing in the United Kingdom. The program found an absurdity in the plan and shut itself down, and the backup did the same. The story of the two identical systems is in [aula:fasecapp], and that of the first hours in [aula:primeirahora]. Here we are interested in one paragraph of the report: **why was there no quarantine?**

The panel asked, and the answers are good. The manufacturer explained that no message could be lost, because order matters: a plan may be corrected by another that arrives later, and the correction makes no sense without the original [@caa2024, p. 18]. The air traffic company added that the program had no way of knowing whether the defect belonged to that plan or to many. Carrying on without knowing did not seem safe [@caa2024, p. 18 and 19].

The panel listened and disagreed. In its view, the design should have provided something better, such as setting aside data that would make the system stop [@caa2024, p. 19]. The repair on the day, as it happens, was a quarantine made by hand: moving that plan to a pause queue, four hours after the start [@caa2024, p. 14].

The two objections deserve an answer, and not scorn. The table is ours.

| Objection | What it demands of the design |
|---|---|
| order matters | hold also everything that depends on what is held: the drag in the "Line by line" section |
| it may be one or it may be many | hold up to a number, and stop on passing it |
| somebody has to deal with what is held | measure how many the person handles per hour |

The third row has a number. On a busy day, the system handled 700 to 800 plans an hour, and manual work about 60 [@caa2024, p. 11]. A quarantine for a few plans, yes. For many, it would be a stoppage under another name. **The limit between setting aside and blocking is the capacity of whoever empties it.**

## A quarantine with a deadline written into regulation
There is a Brazilian example designed with care. Pix is the country's instant payment system. When a Pix payment arrives under suspicion of fraud, the recipient's institution holds the amount as a precaution. The rule says what hardly any quarantine table says [@bcb1, art. 39-B].

| Question | What the regulation answers |
|---|---|
| Which signs to look at? | a minimum list, and others at each institution's discretion (§ 1) |
| Who is told? | the recipient, **immediately** (§ 3) |
| Until when? | 72 hours at most (§ 4) |
| What happens in between? | an assessment of whether there is evidence to support the suspicion (§ 5) |
| How does it end? | return to the payer, or immediate release, with notice (§ 6) |

We read the text on 30 December 2026. Notice § 6: there are two ways out, and "keep waiting" is not one of them. Copy the table for your own quarantine and see how many cells stay empty. This is not legal guidance; anyone who operates Pix should talk to the area responsible.

## Who gets held?
A rule that is the same for everyone may hold some far more than others. Stefan Grafberger and colleagues built a tool that follows data preparation programs and compares the proportion of each group before and after each filter. The reason, they say, is that a filter or a join can greatly change who is represented, and across separate steps this is hard to see [@grafberger2022, p. 1103].

The question applies to tax inspection. Edmundo Trench analysed 30 thousand Brazilian income tax returns for 2019, from the Southeast, half of them held in the "fine mesh", the tax office's checking stage, and half not. According to the abstract, which is what we read, there was no significant variation by race or gender. There was by age, schooling, income, occupation and state [@trench2024]. The abstract itself lists limits, among them the absence of other regions and of how these attributes are distributed among all taxpayers. The study does not conclude whether the mesh is fair. It shows that the question has an answer when somebody asks it.

Ask it with a query: the rate of held rows by branch, by channel, by size of supplier. A difference does not prove unfairness. A branch may have a form without the field that the rule requires. In that case the rule is right and the form needs to change.

## "You told me 99.4%"
*June load approved. 99.4% of rows published.*

Zulmira sent that message on 3 July, at 8.50 am. At 9.05, Leocádio replied: "Is it complete?" She wrote: "99.4%". Both remember the words, because they went back to them many times. The Maré Cheia Institute, which runs a technical school and a laboratory, is invented, and so are the people and the amounts.

On the 5th, Leocádio, who looks after financial control, showed the board that the institute had spent £994 thousand in June, against a forecast of £1.45 million. There was 31% left over. The board approved on the spot moving £300 thousand to the repair of the sports court, a request four years old.

On the 9th, an equipment supplier phoned asking about a payment. The payment existed. It was in quarantine, with 59 others, because the purchasing department had created a new register and the contract numbers had not yet been copied across. They came to £447 thousand. June had cost £1.44 million. There was hardly anything left over.

### Two true sentences
**Zulmira** did what had been agreed. The gate's procedure, written by her and approved by financial control in March, says to report the rate of rows. That was the rate. The list of held rows was in the usual folder, with a link at the foot of the message. "Nobody opened it," she says.

**Leocádio** asked a direct question and received a high number. In his language, "99.4%" means "small change is missing". He signed a sheet on the strength of it and now has to tell the board that the sheet was wrong by £447 thousand. "I did ask," he says.

Todd Rogers and colleagues studied the use of true sentences that leave a false impression, in negotiations. According to the abstract, which is what we read, the speaker holds on to the truth of the sentence, and the listener to the impression it left. The judgement is harsher when the sentence answers a direct question [@rogers2017]. The study deals with people who mislead **on purpose**, and that is not Zulmira's case. It helps to understand why Leocádio felt misled by someone who did not lie, and why repeating "but the sentence was true" makes the conversation worse.

### Correct in silence, correct in public
**Leave June as it is and settle it in July.** The sixty payments go into the following month, and the year's totals add up. Nobody is embarrassed. Leocádio did propose this.

**Reissue June today, with a note.** The board receives both numbers, the cause and what changes. The sports court goes back in the queue.

**Block whenever something is held.** Financial control never sees an incomplete total again. Nor does it see the month until the last contract is copied across, and in June that took six days.

They reissued. What decided it was a question from Zulmira: "has anybody already done something with the number?" The board had. **A silent correction works when nobody has decided anything with the error**, and then settling it in July, with a record, would have been a reasonable choice.

The note carried both signatures. Zulmira wrote the hardest sentence: "I reported the share of rows, and not the share of value, which was 31%." Leocádio wrote his: "I presented the total without asking what was missing."

The price was high. The sports court stopped, and the head of the school heard it from the board, and not from them. Purchasing appeared in the note as the origin of the delay without having been heard first, and the head of that department spent two weeks answering in writing. She was right to complain: the new register had been approved without anybody telling her that the gate read that field.

The gate's message changed:

*June: £994 thousand published. £447 thousand held (31% of value, 60 payments), all with no contract number. **Do not use to close the month.** Next update: today, 5 pm, with Zulmira.*

::: exercicio Answer "is it complete?"
It is 9.05 am on the 3rd. Leocádio asks whether the load is complete. You know what Zulmira knew: the rate of rows, the rule that held them and the link to the list, which you have not yet opened. Write the answer, in up to four sentences.
:::
::: solucao
One version: "Not yet. Sixty payments are missing, held because they have no contract number, and I do not know how much they come to. I am looking at that now and will tell you by 9.30. If you need the total before then, let me know what for, because it may not do."

**Marking, from 0 to 5.** Starts with the "no" (1). Says what is missing in the unit of the person asking, or admits not knowing yet (2). Gives a short deadline (1). Asks what the number will be used for (1). Anyone who answers "99.4%, the list is in the link" gets the rate right and scores 0 or 1.
:::

**One step up.** A specialist treats the gate's message as part of the gate, with a test: given a quarantine of 0.6% of rows and 31% of value, does the text that comes out allow the month to be closed? Whoever is in charge looks at the date. The board decided in ten minutes about a surplus of 31% in an ordinary month, and nobody at the table found it odd. Good news of that size deserved the same suspicion as a loss. And it was the directorate that approved a new register without asking who read the old one.

## When the gate gets in the way
- **The reader is a trend, and the error is small and known.** Publish with a warning. Delaying a six-month curve because of three rows helps nobody.
- **There is no usable data from yesterday.** Blocking leaves the screen empty. On a dashboard of hospital beds or medicine stock, data flagged as suspect may be better than none. The person who acts on it decides.
- **The rule was born yesterday.** Start with a warning, as the first pass said, and write down the day on which it will be promoted or deleted. A rule on permanent warning is noise.
- **The repair is known and safe.** An extra space at the end of a text does not need a quarantine. Repair it on the way through, count how many there were and keep the original.

# agora
## The gate sheet
One per rule. The right-hand column is an example with invented values.

| Field | Example |
|---|---|
| Rule and type | empty contract; row rule |
| Response | hold, dragging the receipts |
| Limit in rows | 1% and at least 10 rows |
| Limit in value | 2% of the day's total |
| On passing the limit | block; yesterday's version stays, with its date |
| Who empties it, and how many per hour | Zulmira and purchasing; 25 |
| Deadline for each row | 2 working days; after that, financial control decides |
| What the message says | value held, what **not** to use it for, next time |
| Who gets held more | rate by branch, looked at every month |
| Review date | 30 September |

## Exercises, from the response to the opinion
::: exercicio 1. Which gate is this?
For each case, give the type of rule and a defensible response: (a) a date of birth in the future, in 3 of 8,000 records; (b) two orders with the same number; (c) today's file has 40 rows, and the usual is 9,000; (d) a `colour` column with a value never seen before.
:::
::: solucao
(a) Row. Hold, or publish with the field empty and flagged, if the date plays no part in what the user decides. (b) Group. Hold both. (c) Table. Block, and phone: a quarantine does not help, because the 40 rows may be perfect. (d) Row, and of the **novel** kind. Publish with a warning and ask whoever looks after the colours. Holding here would punish the product that has only now been launched.
:::

::: exercicio 2. Find the limit that protects
A load has 2,000 rows and adds up to 800 thousand. Fourteen rows go to quarantine, adding up to 96 thousand. (a) Work out both rates. (b) The limit is 1% of rows: does it pass? (c) Which limit in value would have stopped it? (d) How much is a held row worth, on average, compared with a published one?
:::
::: solucao
(a) 0.7% of rows and 12% of value. (b) It passes. (c) Any limit below 12%. (d) Held: $96{,}000/14 \approx 6{,}857$. Published: $704{,}000/1{,}986 \approx 354$. The ratio is about 19. That alone is a sign that the rule catches one type of row, and not bad luck spread around.
:::

::: exercicio 3. Does the quarantine pay for itself?
Publishing a wrong row costs 400. Discarding a right one costs 100. Examining each one costs 60. (a) Is there a band in which holding is best? (b) What changes if a better form brings the check down to 10? (c) What does the calculation forget?
:::
::: solucao
(a) $60/400 + 60/100 = 0.75 < 1$. There is: from 15% to 40% chance of error. (b) From $10/400 = 2.5\%$ to $1 - 10/100 = 90\%$. (c) That the examination can be wrong; that it takes time, and the time costs whoever is waiting; that the price of discarding a right row may fall on a person who is not in the calculation; and that $p$ is hardly ever known.
:::

::: exercicio 4. Prove it: two quarantines in a row
Two row rules are applied in sequence: the second looks only at what the first published. Show that the published set is the same in either order. Then say what changes in the **count by reason**, and why that matters.
:::
::: solucao
A row is published if it passes both rules. Since each rule looks only at the row, the result of one does not depend on whether the other ran before, and "passes the first and the second" is the same as "passes the second and the first".

The count changes. A row that fails both is counted under the reason of whichever rule came first. Swapping the order moves rows from one reason to the other, and the report seems to say that a defect has gone down. Record **all** the reasons for each held row, even after the first.

With a group rule the proof does not hold. If the first rule holds one of the two rows with a repeated `id`, the second sees no repetition and publishes the other. There the order changes what is published.
:::

::: exercicio 5. The row comes back
On Thursday, 12 rows from Monday's load were corrected and leave the quarantine. Write three precautions so that they enter the table once only and on the right day.
:::
::: solucao
**They enter with the date of the fact, Monday, and with the date on which they came in, Thursday.** Monday's total changes, and whoever used it needs to be able to see both numbers; [aula:viagem] shows one way. **They enter by key**, replacing the row if it already exists, so that a second attempt does not duplicate it; that is the subject of [aula:backfill]. **They go through the gate again**, whole: whoever corrected the contract may have spoiled the amount. And they leave the quarantine in the same step in which they enter the table, or the sum of arrived, published and held stops adding up.
:::

::: exercicio 6. Qualifying level: the human milk bank
A fictional network of 9 centres collects human milk and publishes, at 6 am, the list of what can be given to newborn babies in hospital. Facts: (1) each bottle has a centre, a donor, a volume, a transport temperature and a test result; (2) with no result, the bottle cannot go out; (3) in today's load, 4% of the bottles have no temperature, almost all from centre 7; (4) centre 7 is three hours away by road and changed its thermometer last week; (5) yesterday's list includes bottles already used; (6) there is one person to phone the centres, from 5 am, and each call takes 10 minutes; (7) the current limit is "above 2% of any failure, block the whole list"; (8) the coordination team wants to change the limit to 5% today, "only to get through".

Decide what to do today at 5 am and what to change afterwards. Say what is not yours to decide.
:::
::: solucao
**Today.** Blocking everything is the worst way out: yesterday's list offers bottles that do not exist, and the centres with no defect wait for centre 7. Raising the limit to 5% would publish the bottles with no temperature, if the rule only warns below it. The way out is to hold **the bottles** with no temperature and publish the rest, with the volume available per centre and a note of what is missing. The rule about the test keeps no tolerance at all.

**The 5 am call.** One person and six calls an hour: the first is to centre 7. The question is whether the temperature was measured and did not arrive, or was not measured. In the first case, somebody types it in, and the bottle goes through the gate again. In the second, it stays held.

**What is not mine.** Whether a bottle with no temperature record can be used is a decision for the health professional responsible, with their own standard in hand. The gate does not replace them, neither with a 5% limit nor with good intentions at 5 am.

**Afterwards.** Separate the rules: test and temperature are row rules, with no tolerance. The limit per **centre** takes the place of the network's limit: "centre above 20% with no temperature: phone". A limit in volume, because volume is what feeds. And centre 7 gets notice before the next change of device, with a test on the same day. Check whether distant centres are held more often over the month; if they are, the transport or the form needs to change.

**To the coordination team.** "The 5% limit would fix the message, and not the bottle. I can publish 96% now, without changing any rule."

**Marking, from 0 to 10.** Sees that yesterday's version is no use (2). Holds by bottle, and not by list (2). Keeps zero tolerance where there is a risk to health (1). Uses the real time and capacity to order the calls (1). Says what is a decision for the health area (2). Refuses the change of limit and offers another way out (1). Looks at whether the distant centre is held more often (1). Whoever raises the limit stays below 4, however well they explain it.
:::

## A small study that fits in one term
**Question.** What do people understand when a report says "99.4% of rows approved"?

**Method.** Show the same total to three groups assigned at random. The first reads the rate in rows. The second, the value held. The third, the value held and a sentence on what not to use the number for. Ask each person for a decision with the total and how confident they are.

**Data.** Decision, confidence, time and whether the person asked for more information before deciding.

**Threats to validity.** In a test, nobody loses money, and people may read more carefully than at 9 am on closing day. Training matters: compare those who work with accounts and those who do not.

**Why it is worth it.** We did not find, in this search, a study that tests the message of a data gate. It is a cheap part to change.

# lembrar
## What is firm and what is a bet
**Proved here.** The cut moves the average by the product of the fraction held and the difference between the groups. Splitting by a rule and its negation loses the unknown. The quarantine pays for itself only when the check is cheap compared with the two errors. The smallest quarantine with no loose end is the bad rows with everything that depends on them.

**Documented by others.** The flight plan with nowhere to be set aside, with the reasons of those who designed it that way and the panel's disagreement. The precautionary hold in Pix, with a deadline and two ways out. The order in which dbt writes and tests.

**Read only as an abstract.** Three of this lesson's eleven works: the 1970 rejection rule, the study on true sentences that mislead and the dissertation on held tax returns. We use from them what the abstract says.

**This lesson's choice.** Two rulers per limit, a minimum number of rows together with the rate, a deadline for each held row. They are good practice with a cost, and not research results.

## Debates that go on
::: debate Who should open the door when the rule closes it?
**The data team.** It answers in minutes and knows the rule. The risk is deciding about a business that is not its own, as in the case of the milk.

**Whoever uses the data.** They know the consequence. The risk is being in a hurry, and asking for 5% "only to get through".

**What we propose.** The user decides **whether it will do** and signs for that use. Whoever looks after the rule decides **whether the rule changes**, and not on the same day. Keeping the two keys apart stops today's hurry from becoming tomorrow's rule. [aula:gateonda] discusses changing the criterion halfway through.
:::

::: debate Publish incomplete or wait?
**Publish.** The incomplete, with an explanation, lets people work, and waiting has a price too.

**Wait.** Explanations get lost. The number is copied into a presentation, and the note is left behind. That is what happened at the board.

**When each one wins.** If the reader consumes rows, one by one, publish the good ones. If the reader consumes the **total**, and what is held weighs a lot, wait or change the name of the total. "June partial total" is another thing, and the name travels with the number.
:::

## Open questions
::: aberto How do we choose what to examine first?
The review by Hendrickx and colleagues deals with when to reject, given the costs [@hendrickx2024, p. 12]. In a quarantine, the cost changes with the queue: the tenth row of the day costs more than the first. A possible investigation: with a month of real quarantine, compare three orders (arrival, value, number of rows dragged) by the value released by midday. The threat is that the time to examine depends on the row.
:::
::: aberto How much does the quarantine distort decisions?
The tool by Grafberger and colleagues shows the change in the proportion of groups [@grafberger2022, p. 1103]. What is missing is linking that change to a decision that would have been different. A start: keep the report as it was published, redo it when the quarantine is empty and count how many conclusions change.
:::

## What would make this lesson change its advice
- If your held rows are like the published ones, in value and in group, the rate in rows already tells the story.
- If the examination can be done by a safe rule, the person leaves the calculation, and almost every doubt deserves to be held.
- If all your readers use rows and none uses totals, publishing the incomplete stops being risky.

## Six questions for Monday
1. How much are the rows held today **worth**?
2. Does arrived minus published minus held give zero? And with an empty row?
3. How many rows an hour can the person who empties it handle?
4. If the gate blocks now, which number stays up, and who decides with it?
5. Do those who read the table see it before or after the test?
6. Has anybody already done something with the number I need to correct?
