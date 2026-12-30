# ideia
## Every check has a blind spot, and you can describe it

The first pass showed three wrong accounts underneath two equal totals. To trust a check, it is not enough to know what it finds. You need to know **what it would never find**.

Call $d_i$ the difference in account $i$: the balance in the new system minus the balance in the old one, with zero for an account that does not exist. The list of all the differences is $d = (d_1, \dots, d_n)$. The systems match when every $d_i$ is zero and the accounts are the same.

::: definicao Blind spot of a check
The blind spot is the set of lists $d$, with at least one difference, for which the check answers "all is well".
:::

The blind spot of the total fits on one line: it is every list in which $d_1 + \dots + d_n = 0$. That of the comparison account by account is empty, as long as it starts from the union of both sides and compares with strict equality. That of a sample is every list whose differences were left out of the draw.

This way of looking changes the conversation. Instead of arguing about whether the check is "good", the team asks: *do the errors this migration usually produces fall in the blind spot?* As we shall see, those of the total do, and not by bad luck.

## Checking between systems and checking within are two jobs

The word "check" covers two comparisons that complete each other.

**Between systems.** Is the balance of account 2 the same in the old system and in the new one? It finds what the migration lost, repeated or translated badly. It does not find what was already wrong in the old system and was copied faithfully.

**Within one system.** Is today's balance equal to yesterday's plus the entries of the day? It finds a balance changed with no entry. It does not find an entry that never arrived, because without it the balance and the list are still consistent.

| Situation | Between systems | Within the new one |
|---|---|---|
| The new system did not receive an entry | Flags it | Does not flag it |
| The new system changed a balance with no entry | Flags it | Flags it |
| Both calculate the wrong fee in the same way | Does not flag it | Does not flag it |
| The old one had an error from 2009, copied to the new one | Does not flag it | Flags it, if the history was copied |

The third row is the frightening one. Two green checks, and the person pays the wrong fee. Only a third point helps there: the contract, another institution's statement, the physical count, the complaint from whoever pays. **Reconciling compares copies; it does not compare with the world.**

The distance between the database and the world can be large. DeHoratius and Raman examined nearly 370,000 stock records from 37 shops of one retailer and found 65% of them at odds with the shelf [@dehoratius2008]. We read the abstract only. If that chain changed systems and checked everything perfectly, it would have two identical databases, and both wrong in the same place for about two out of three products.

## The idea came from the network, the disk and the till

Three trades reached the same practice by different routes.

People who designed networks noticed that guaranteeing each stretch does not guarantee the journey. Saltzer, Reed and Clark tell a story from MIT. Each link in the network checked the data in transit, and the teams relied on that. One of the machines in the middle had a rare defect: when copying within its own memory, it swapped two bytes, about once in every million. Files of an operating system went through it many times, and some were damaged. The repair was to compare them by hand with old listings [@saltzer1984, p. 3 and 4]. For this lesson, notice the kind of error: two swapped bytes **do not change the sum of the bytes**. It was an error in the blind spot of a total.

People who kept equal files in distant places had expensive lines and a lot of data. In 1983, John Metzner proposed a structure of digests that finds out, with little communication, whether two large copies are equal and, if they are not, **where** they differ [@metzner1983]. It is the idea of adding up by groups and going down only where there is a difference, which the first pass mentioned as the way out for large databases.

People who look after other people's money received the requirement in writing. In 2024, after the collapse of a company that linked apps to banks, the body that insures deposits in the United States proposed a rule: banks with certain third-party accounts would have to reconcile the records of who owns the money **at least at the close of each business day** [@fdic2024, p. 8 of the file]. The text acknowledges that there are timing differences, from entries not yet posted, and asks for them to be dealt with. It was a proposal; we did not verify whether it became a final rule.

The three traditions answer different questions: *did the copy arrive?*, *where is the difference?* and *whose money is this?* A daily check in a migration needs all three.

## Compare what is stored or follow what has changed?

::: debate Photograph or diary?
**Comparing photographs.** It reads the state of both sides and finds the difference, wherever it comes from: a bad load, a human hand in the database, a disk, a program. It needs no history. Eppstein and colleagues argue for methods of this kind by recalling what the diary demands: building the record into every program that changes data, storing it and keeping track of how far each pair has already talked [@eppstein2011, p. 1].

**Following the diary.** It reads the changes on one side and checks that each one reached the other. It is cheap and almost immediate, and it sees only what went through the diary. An adjustment made straight in the table, with the record switched off, is invisible.

**What Pix does.** It offers both: the continuous record of keys added and removed, which the Brazilian Central Bank recommends following, and the digest with the full list, for verification [@dict2026, p. 61]. It is the design this lesson recommends for migrations. The diary finds the common things early. The photograph finds, late, what nobody imagined.
:::

## Four neighbours with lessons of their own

**Two numbers for the same question.** When two reports disagree because they count different things, the work is to explain the bridge between them, and it is in [aula:conflitonumero]. That lesson also has the proof that a small net figure can hide an enormous gross one. Here both sides should be **equal**, and every difference is a defect or a delay.

**Counts.** [aula:c4comp] proves that equal quantities do not guarantee equal sets. Everything that holds there for counts holds here for table rows.

**Comparing answers.** Sending the same request to both systems and comparing what they reply is [aula:sombra]. That tests behaviour; this checks what was stored.

**When to switch off.** How long to keep both systems and when to stop comparing is [aula:dualrun].

# imagine
## The canteen teaches the timing, and hides the size

The analogy of the two tills gets two things right. The sum matched because one error cancelled the other. And checking on the same day is worth more than checking better the following week, because someone still remembers the midday sale.

It hides three difficulties.

**There are two tills.** With two, checking one by one costs nothing. With 40 million accounts, the full comparison competes for the small hours with the rest of the bank. A good part of this lesson is about comparing everything without reading everything.

**The tills are closed.** The school shuts, nobody sells, and the drawers stand still. A bank receives payments at three in the morning. Checking two systems in motion is like counting the coins while someone is paying for a juice.

**The blame looks obvious.** One till is 5 short, and everyone looks at whoever was at it. In systems, the difference is hardly ever born where it appears. The till with 5 too much and the one with 5 too little may be a single mistake: a note put away in the wrong drawer. Whoever treats each difference as somebody's failing misses the pair, and may accuse a person of a program's defect. The lesson [aula:conflitonumero] tells of a case in which that destroyed lives.

# preveja
## "It would be too much of a coincidence for the errors to cancel out"

This is the first argument in favour of totals, and it seems solid. If errors were drawn at random, one at a time and with any value, it really would be rare for them to add up to zero.

But the errors of a bank migration are not drawn like that. **A transfer between two accounts of the bank takes from one and puts into the other.** If the new system loses that whole transfer, one account is left with too much money, the other with the same amount too little, and the total does not move. The same holds if it is applied twice, or with the wrong amount at both ends, or to the wrong account.

The cancelling is not a coincidence. It is the accounting rule at work. The program shows two lost transfers.

```sql rodar
create table old_side (account integer, balance integer);
insert into old_side values
  (1, 90000), (2, 30000), (3, 52000), (4, 8000), (5, 0);
create table transfer (sender integer, receiver integer, amount integer);
insert into transfer values (1, 2, 20000), (3, 4, 7000), (2, 5, 1500);
create table lost (sender integer, receiver integer, amount integer);
insert into lost values (1, 2, 20000), (2, 5, 1500);
create table new_side as
select account, balance
  + coalesce((select sum(amount) from lost where sender = account), 0)
  - coalesce((select sum(amount) from lost where receiver = account), 0)
  as balance
from old_side;
select (select count(*) from old_side) as old_accounts,
       (select count(*) from new_side) as new_accounts,
       (select sum(balance) from old_side) as old_total,
       (select sum(balance) from new_side) as new_total;
select account, o.balance as in_old, n.balance as in_new,
       n.balance - o.balance as difference
from old_side o full join new_side n using (account)
where o.balance is distinct from n.balance
order by account;
```

The same number of accounts, the same total, and three people with the wrong balance. One of them went negative. The difference in account 2, −18,500, also mixes two transfers: 20,000 failed to come in and 1,500 failed to go out.

```svg alt="Two systems: in the old one Ana has 70 and Bia 50; in the new one Ana has 90 and Bia 30; both totals are 120" legenda="Compare row by row. The two differences have the same size and opposite signs, because they are the two ends of a single payment."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="100" y="30" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">old</text><rect x="20" y="44" width="160" height="44" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="30" y="72" font-size="15" fill="#a9b7c6" text-anchor="start">Ana</text><text x="170" y="72" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">70</text><rect x="20" y="98" width="160" height="44" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="30" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">Bia</text><text x="170" y="126" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">50</text><text x="100" y="172" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">total: 120</text><text x="300" y="30" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">new</text><rect x="220" y="44" width="160" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="230" y="72" font-size="15" fill="#a9b7c6" text-anchor="start">Ana</text><text x="370" y="72" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">90</text><rect x="220" y="98" width="160" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="230" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">Bia</text><text x="370" y="126" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">30</text><text x="300" y="172" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">total: 120</text><path d="M186 66H214" stroke="#fb8b8b" stroke-width="3"/><path d="M186 120H214" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="60" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">+20</text><text x="200" y="114" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−20</text><text x="200" y="206" font-size="15" fill="#e6edf3" text-anchor="middle">Ana paid Bia 20, and the new one lost it</text><text x="200" y="228" font-size="15" fill="#fb8b8b" text-anchor="middle">the total has no way of knowing</text></svg>
```

::: teorema The total does not see an internal transfer
If the new system differs from the old one only because transfers between accounts of the system itself were lost, repeated or applied to the wrong account, with the same amount at both ends, then the totals are equal, however many of them there are.
:::

::: demonstracao
A transfer of amount $v$ changes two accounts, by $-v$ and $+v$. The two changes add up to zero. Losing it amounts to adding the opposite, which also adds up to zero. Repeating it, likewise. Applying it to the wrong account means losing one transfer and creating another, and each step adds up to zero. The total difference is a sum of terms equal to zero.
:::

Turn the result inside out and it becomes useful: **if the total differs, the problem is not (only) an internal transfer**. Look for what enters or leaves the system: deposits, withdrawals, payments, fees, the initial load.

## "Thirty clean days; you can go ahead"

If a failure appears on any given day with probability $q$, the chance of going $m$ days without seeing it is $(1-q)^m$. Thirty clean days are compatible with a $q$ of up to 9.5% a day, at the usual 95% confidence. In other words, a failure that occurs **every ten or eleven days**, on average, may still have stayed hidden by luck.

There is a mistake worse than the luck of the draw. Many defects have a date: the turn of the month, a leap year, the year-end bonus, benefit day. Thirty days in June say nothing about the year-end close. Clean days count what was exercised, and the lesson [aula:dualrun] has the case of the error that only appears in January.

## "It is a penny; it is within tolerance"

The third prediction confuses size with importance. A penny in one account is missed by nobody. A penny in half the accounts is a different rounding rule, and two sections from now it becomes a number with a name. The size of a difference says what it costs today. The **pattern** says where it comes from.

## "Our tool would find it"

The fourth is about people. In visual search tasks, when the target is rare, those who are looking start to let it through disturbingly often, according to Wolfe, Horowitz and Kenner [@wolfe2005]. We read the abstract only, and the experiment is with images, not with reports. The transfer to our case is this lesson's: a team that has opened the same empty screen for four months looks at it less and less.

The remedy in the first pass was to delete an account on purpose in a test environment and see whether the report flags it. It is worth turning that into a routine, with the team told that it exists and not told the day.

# rodar
## Four checks facing the same error

The experiment plants a pair of errors that cancel out, like a lost transfer, in a database of 100,000 accounts. Then it asks four checks whether all is well. The table shows in how many of the 20,000 trials each one wrongly answered "yes".

- **Total:** one sum.
- **Fixed groups:** 16 sums, with the accounts in number order, like branches or ranges.
- **Random groups:** 16 sums, with each account in a group chosen at random.
- **Weighted sum:** a single sum, in which each account is multiplied by a weight drawn beforehand, and the result is kept as the remainder of division by 1009.

In the first column, the two accounts of the pair are any two. In the second, their numbers are neighbours.

```python rodar
import random


def slips(difference, kind, draw, groups=16, prime=1009):
    if kind == "total":
        return sum(difference.values()) == 0
    if kind == "fixed groups":
        sums = [0] * groups
        for account, d in difference.items():
            sums[account * groups // 100_000] += d
        return not any(sums)
    if kind == "random groups":
        sums = [0] * groups
        for d in difference.values():
            sums[draw.randrange(groups)] += d
        return not any(sums)
    weighted = sum(draw.randrange(prime) * d for d in difference.values())
    return weighted % prime == 0


def rate(kind, near, trials=20_000):
    draw = random.Random(15)
    misses = 0
    for _ in range(trials):
        a = draw.randrange(99_990)
        b = a + 1 if near else draw.randrange(99_990)
        v = draw.randint(1, 1000)
        misses += a != b and slips({a: v, b: -v}, kind, draw)
    return misses / trials


print(f"{'check':<18}{'any accounts':>15}{'neighbours':>12}")
for kind in (
    "total",
    "fixed groups",
    "random groups",
    "weighted sum",
):
    spread, near = rate(kind, False), rate(kind, True)
    print(f"{kind:<18}{spread:>15.1%}{near:>12.1%}")
```

The total always fails, as the theorem said. Fixed groups look good in the first column and **always fail** in the second. This matters because money moves between people who are close: accounts opened on the same day, at the same branch, in the same family, at the same company. Adding up by branch is the most common design, and its blind spot lies exactly over the most common transfers.

Drawing the group at random repairs it: failure falls to about 1 in 16, the same in both columns. And the weighted sum, which keeps **a single number**, fails once in every thousand. The next part proves these three behaviours.

::: limite What the experiment does not show
One pair of errors per trial is the hardest case for the total and the simplest to count. With many errors at once, any check by groups flags more. The experiment also assumes both databases are standing still. Movement is the subject of the final part of this section.
:::

## How many to check in a sample

The second question is the one every team asks when the full comparison does not fit in the night: *how many accounts do I need to check?* There is an exact answer, and it depends on how many are wrong. The program works out, for 1 million accounts, the smallest draw with a 95% chance of containing **at least one** of the wrong ones.

```python rodar
from math import exp, lgamma


def log_choices(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)


def chance_of_missing(accounts, wrong, sample):
    if sample > accounts - wrong:
        return 0.0
    return exp(log_choices(accounts - wrong, sample) - log_choices(accounts, sample))


def sample_for(accounts, wrong, risk=0.05):
    low, high = 0, accounts
    while low < high:
        middle = (low + high) // 2
        if chance_of_missing(accounts, wrong, middle) <= risk:
            high = middle
        else:
            low = middle + 1
    return low


accounts = 1_000_000
print("wrong accounts | to check to find one, with 95%")
for wrong in (10_000, 1_000, 100, 10, 1):
    n = sample_for(accounts, wrong)
    print(f"{wrong:>14,} | {round(n, -2):>9,} ({n / accounts:.2%})")
```

The values are rounded to hundreds. Read from top to bottom. If 1% of the accounts are wrong, 300 are enough to see the defect. It is cheap, and it serves to find the different rounding or the swapped field, which reach many people. A United States bank supervision handbook arrives at the same place: 299 items, for a tolerance of 1% and 95% confidence [@occ2020, p. 14].

The last line ends the argument about the account of a single person. For a 95% chance of finding **the** wrong account, you have to check 95% of the accounts. There is no short cut by drawing lots. The same handbook says so in a footnote that ought to be on the wall: when the tolerance is zero, you cannot rule out that exceptions exist without testing the whole population [@occ2020, p. 11].

The lesson [aula:duplaescrita] does the neighbouring sum: what a clean sample still allows you to suppose. Here the question is the reverse, and the answer is the same: **a sample finds a defect in a rule; it does not guarantee anyone's balance**.

## Rotation beats drawing lots

If only part of the database can be read each night, there are two ways to choose: draw 1/14 of the accounts every night, or split the database into 14 parts and read one at a time. Both read the same amount.

After 14 nights, the rotation has read everything. The draw has not: an account escapes each night with chance $13/14$, and all 14 with chance $(13/14)^{14} \approx 35\%$. **More than a third of the database would still be unread**, after the same effort. The rotation gives a maximum delay, 14 nights, and the draw gives none.

The draw still wins on one point: nobody can predict what will be checked. That matters in an audit, when someone could tidy up the part whose turn it is. For program defects, prefer the deadline. And draw the order of the rotation once, so that a defect concentrated in new accounts does not wait for the last night.

## How often to check

"Every day" is a good custom, and you can find out when it is too little or too much. Call $c$ the cost of running and following up a full check. New errors appear $\lambda$ times a day on average. Each unseen error costs $L$ a day. If the check runs every $T$ days, an error waits $T/2$ on average. The average cost per day is

$$ \frac{c}{T} + \lambda L \frac{T}{2} $$

The first term falls with $T$ and the second rises. The lowest point is where the two are equal, at $T^* = \sqrt{2c/(\lambda L)}$.

::: demonstracao
The derivative in $T$ is $-c/T^2 + \lambda L/2$. It is zero when $T^2 = 2c/(\lambda L)$. Before that point it is negative and after it positive, because $c/T^2$ falls with $T$. So it is the minimum.
:::

With made-up numbers: a run costs 600 pounds, and a hidden error costs 3,000 a day. In a calm system, with a new error every 20 days, the best interval is 2.8 days. In the middle of a migration, with two new errors a day, it is 0.45 of a day: once a night is already too little, and a midday run on the busiest accounts is worthwhile.

The formula has a square root, and that calms the discussion: getting the cost wrong by a factor of 4 changes the interval by a factor of 2. What it does not accept is an unknown $L$. If nobody can say what a day of wrong balance costs, that is the sum to do, before the check.

## The initial load calls for another check

The first comparison of a migration is different from those that follow. In the initial load, millions of rows go through at once, by means of a program that will never run again. The typical errors are **bulk** errors: a forgotten partition, a type of account outside the filter, a shifted field. A sample and sums by group find them quickly. From day to day, the errors are **stray** ones: a lost message, a swapped order, a rule that applies to only a few.

So the order of the work changes. For the load, start with counts by group and a small sample read by people, contract in hand, and only then run the full comparison: there is no point in producing 4 million differences with the same cause. For the routine, start with the random sums, which do not miss the stray case.

And keep the evidence of the load. If a wrong account appears in three months' time, the first question will be *"was it already wrong on the first day?"*. Without the stored result, with its date, counts and sums by group, the answer costs a week.

## When neither side stops moving

The old system records a payment at 02:59:59. The new one receives it at 03:00:02. The check reads both at 03:00:00. The difference is real at that instant and is not an error.

There are three ways out, from the cleanest to the most practical:

1. **Check at the same point in the story.** Instead of "now", compare the balance up to entry number so-and-so. Both sides work out the balance up to there, even if at different times. The program `pt-table-checksum`, used with MySQL, does this ingeniously: the checksum query itself travels through replication and is run on each copy, which reaches it after the same changes [@percona2026].
2. **Close a day.** The cut-off is a time and a rule: whatever carries today's accounting date goes in; the rest waits for tomorrow. The rule has to be identical on both sides. Account 2 in the first pass showed what happens when it is not.
3. **Look twice.** Run it, wait longer than the longest known delay and run it again only for the accounts that differed.

The third fits any system. The query below joins two rounds and decides where each difference goes. The data is made up.

```sql rodar
create table round (hour integer, account integer, difference integer);
insert into round values
  (1, 10, 500), (1, 11, -300), (1, 12, 40), (1, 13, 900),
  (2, 11, -300), (2, 12, 75), (2, 14, 60);
select coalesce(a.account, b.account) as account,
       a.difference as before, b.difference as after,
       case when b.account is null then 'was in transit'
            when a.account is null then 'new: wait for the next'
            when a.difference = b.difference then 'queue: value unchanged'
            else 'queue: value changed' end as destination
from (from round where hour = 1) a
full join (from round where hour = 2) b on a.account = b.account
order by account;
```

Accounts 10 and 13 have left the list: the entry was in transit. Account 11 has the same value in both rounds, and goes to the queue. Account 12 still differs, by another amount, and goes too: movement on top of an error is still an error. Account 14 has appeared now and is given the benefit of the doubt until the next round.

Beware of filing away in a hurry whatever disappeared. **Count those that were in transit too.** If there were 200 yesterday and there are 9,000 today, none has become an error yet, and the copy is falling behind.

## Read in the order the data travels, and nobody disappears on the way

At Banco Alameda, a recent entry lives in the `current` database and an old one in the `history` database. Every night, a routine **copies** each expired entry to history and **then deletes it** from current. The reconciliation has to read both databases and see every entry.

One Tuesday, 14 were missing. Bento, the manager, opened the meeting with one sentence: "Tomé's routine deleted without copying". Tomé has looked after archiving for six years, and it was the third time he had heard that in six months. Ilana, who designed the reconciliation, asked for a day. All 14 were in history, intact. The fault was hers: the reconciliation read history at 1 a.m. and current at 3 a.m., and the routine ran in between.

::: teorema A reading that follows the data loses nobody
A record starts in current. The routine confirms the copy in history at instant $c$ and deletes it from current at instant $d$, with $c < d$. Nothing is deleted from history. If the reconciliation reads current at $t_1$ and history at $t_2$, with $t_1 < t_2$, it finds the record at least once.
:::

::: demonstracao
There are two cases. If the record is still in current at $t_1$, the first reading finds it. If it is not, then $d \le t_1$. Since $c < d$ and $t_1 < t_2$, we have $c < t_2$: the copy exists when history is read, and the second reading finds it.

In the opposite order, with history at $t_1$ and current at $t_2$, the record vanishes from both readings when $t_1 < c$ and $d \le t_2$: copied after the first and deleted before the second.
:::

The query shows both orders. Times are minutes after midnight, and the readings happen at minutes 60 and 180. The data is invented.

```sql rodar
create table passage (entry integer, copied integer, deleted integer);
insert into passage values (101, 30, 40), (102, 90, 100),
  (103, 170, 190), (104, 200, 210), (105, null, null);
select entry,
  (coalesce(copied, 999) <= 60)::int
    + (coalesce(deleted, 999) > 180)::int as history_first,
  (coalesce(deleted, 999) > 60)::int
    + (coalesce(copied, 999) <= 180)::int as current_first
from passage order by entry;
```

Entry 102 scores 0 in the first column: nobody saw it. The second column has no zero. It has two records seen twice, and that is the price of the right order: the union has to remove the repetition using the original entry number, or the total comes out too high. **Between seeing twice and not seeing, choose seeing twice.** A repetition leaves a clue. An absence does not.

The idea has a distinguished relative. In 1977, Leslie Lamport studied a process that reads a number while another writes it, with no lock. He proved that reading the digits in the direction opposite to the writing limits the mixture of versions you can obtain [@lamport1977, p. 807]. The same happens here: the routine writes to history first, so the reconciliation reads it last. His theorem is about versions; the one in this lesson is different, and the resemblance is our reading.

::: limite What breaks the guarantee
A delayed replica of history: the copy was confirmed on the main server and has not reached the one you read. A clean-up that deletes from history. A routine that deletes before confirming the copy. And the gap between the readings is not part of the proof; it only protects you on the day the first one runs late and overtakes the second.
:::

One part remains that the theorem does not settle. Ilana had two reasonable ways out. She could change the order in silence and watch the difference fall to zero. Nobody would ask, and Tomé would go on being "the routine that deletes". Or she could say, **in the same meeting where the accusation was made**, that the error was in the reconciliation. She chose the second and paid for it: for weeks, at every real difference, somebody asked whether it was the report again.

Each of them had a reason. Bento answers for the date of the next wave and needed a cause. Tomé was defending the name of his routine, and his irritation carried a piece of information nobody had asked for: the time at which it runs. Nelson Repenning and John Sterman describe, from studies inside companies, the tendency to blame people rather than the system they work in. When managers act on that idea, the result seems to confirm that they were right [@repenning2001, p. 77-78]. Their work is about productivity in factories and projects. The bridge to a list of differences belongs to this lesson.

In the author's practice, which is experience and not research, one rule prevents half of these scenes: the report names **the step**, and not the person, until the cause is proved. "Fourteen entries not seen between 1 and 3 a.m." invites Tomé to help. "Tomé's routine failed" invites him to defend himself.

::: exercicio Ilana's message
Write, in up to five lines, the message Ilana sends to the people who were in the meeting.
:::

::: solucao
"Tuesday's 14 entries are in history, complete. The fault was in the reconciliation, which I designed: it read the databases in the wrong order. The archiving routine worked as it should, and it was Tomé who gave me the run time that explained the case. Since yesterday we have read current first. If the number comes back, call me before you go looking for the routine."

**Criteria.** Does it say what happened to the entries before it talks about blame? Does it own the error without self-punishment? Does it undo the accusation in front of the same people who heard it? Does it give credit with a fact? Does it say what changed? A message that speaks of a "technical adjustment" and never mentions the routine leaves Tomé where he was.
:::

A principal reads the same scene one step higher and asks why two teams depended on an order nobody had written down. Whoever runs the department looks at the meeting: if the first sentence always contains somebody's name, people will learn to hide differences.

# linhas
## When the total differs, it tells you which door the error came through

The internal transfer theorem has a use almost nobody takes advantage of. Every movement in a bank is of one of two types: internal, which takes from one account and puts into another, or at the border, which puts money into the whole or takes it out. Deposits, withdrawals, payments to another bank, fees and interest are at the border.

Add up, in each system, the day's border movements, separated by type. If both started from the same total, this equality holds:

$$ T_{\text{new}} - T_{\text{old}} = \sum_{\text{type}} \left( F_{\text{new}} - F_{\text{old}} \right) + E $$

where $T$ is the total at the end of the day, $F$ is the sum of each type of border movement and $E$ is whatever changed with no entry at all. The internal ones do not appear, because they add up to zero.

With this, a different total stops being a mute alarm. A difference of 48,200 that coincides with the difference in fees points to the fee. If every type matches and the total does not, $E$ is left: someone changed a balance without an entry, and the check within the system is the next stop. And if everything matches, go back to the beginning of this lesson: the internal ones are still to be checked.

## No number of fixed sums closes the blind spot

The query in the first pass compares account by account. It is natural to want something cheaper: instead of one sum, a hundred sums. By branch, by product, by range of balance, by region. If you add up in enough ways, does the blind spot disappear?

::: teorema Fewer sums than accounts always leave a way out
Take a check that compares $m$ sums, each with fixed whole-number weights over $n$ accounts, with $m < n$. Then there is a list of whole-number differences, not all zero, that passes all $m$ sums.
:::

::: demonstracao
Write down the $m$ requirements "the sum of the differences with these weights is zero". It is a system of $m$ homogeneous linear equations with $n$ unknowns $d_1, \dots, d_n$. As there are more unknowns than equations, elimination leaves at least one free unknown, and the system has a solution other than zero. The coefficients are whole numbers, and elimination uses only the four operations; so, giving the free unknown a rational value, the solution is rational. Multiply all the values by the product of the denominators. The new list is made of whole numbers, is not all zero and still satisfies each equation, because multiplying a sum equal to zero gives zero.
:::

The theorem does not say that this error will happen. It says that it exists for any set of reports anyone puts together, and that buying more reports only moves it elsewhere. The practical question is once again that of the definition: *where did the blind spot end up, and which errors live there?*

## A random weight buys what a hundred reports do not

The way out is to let chance work in your favour. The blind spot still exists, only nobody knows in advance where it is, and no program defect can fall into it on purpose.

::: teorema A sum with random weights is hardly ever wrong
Let $p$ be a prime number larger than the size of any difference. Draw a weight $r_i$ for each account, uniformly between $0$ and $p-1$, without looking at the balances. Compare the remainders of $\sum r_i s_i$ on division by $p$, worked out in each system. If any difference exists, the chance of the two remainders being equal is exactly $1/p$.
:::

::: demonstracao
The remainders are equal when $\sum r_i d_i$ is a multiple of $p$. Choose an account $k$ with $d_k \ne 0$ and fix the weights of all the others. Only $r_k$ is left to draw. The condition becomes: $r_k d_k$ leaves the same remainder as a certain number $c$, already determined. As $d_k$ is not zero and is smaller than $p$ in size, it is not a multiple of $p$. Because $p$ is prime, the products $0 \cdot d_k, 1 \cdot d_k, \dots, (p-1) \cdot d_k$ leave $p$ remainders that are all different: if two were equal, $p$ would divide $(r - r')d_k$ with $0 < \lvert r - r' \rvert < p$, which is impossible. So there is exactly one value of $r_k$, among $p$, that makes the remainders coincide. The chance is $1/p$, whatever the other weights.
:::

In the experiment, $p$ was 1009, and the failure rate was 0.1%. With a prime near $2^{61}$, the chance is smaller than one in two quintillion. The cost is to read each row once, multiply and add.

Notice the two conditions, because that is where implementations fail. The weights have to be drawn **without looking at the balances**. And they have to be **the same** on both sides for the same account. The usual way to meet both is to work out the weight from the account number with a scrambling function and a seed for the day, equal in both systems. With that, the proof comes to depend on the quality of the function, and is no longer exact.

## Why a random group is better than the branch

::: teorema Random groups let through at most one in G
Each account goes to one of $G$ groups, by a uniform and independent draw. If any difference exists, the chance of every group sum matching is at most $1/G$.
:::

::: demonstracao
Choose an account $k$ with $d_k \ne 0$ and fix the groups of all the others. They already produce a sum of differences $S_g$ in each group $g$. When $k$ is placed in group $g$, everything matches only if $S_g + d_k = 0$ and if $S_h = 0$ in every other group $h$. Suppose this holds for two different groups, $g$ and $g'$. From the second case, $S_g = 0$; from the first, $S_g = -d_k \ne 0$. That is a contradiction. So at most one of the $G$ groups will do, and the chance of $k$ falling in it is at most $1/G$.
:::

The proof does not use how many differences there are or their values. It holds for one lost transfer and for a thousand. With 1,024 groups, at most one in a thousand gets through. And repeating with another seed the next day multiplies the chances: two nights of being fooled in a row, one in a million, if the error is still there.

Adding up by branch has another use, which the draw does not have: the difference appears with an address somebody recognises. **Use both.** The sum by branch is for people; the random one is for the guarantee.

## The number itself is already a clue

Before opening any system, look at the amount. People who have balanced tills for many years do this in their heads, and there is mathematics behind the habit.

::: teorema Digits out of order leave a multiple of nine
If a number was copied with the same digits in another order, the difference between the original and the copy is a multiple of 9.
:::

::: demonstracao
Every power of ten leaves remainder 1 on division by 9, because $10^k - 1$ is made up only of nines. So a number leaves the same remainder as the sum of its digits. Changing the order does not change the sum. Original and copy leave the same remainder, and the difference leaves remainder zero.
:::

The converse does not hold: a difference of 900 may be only an entry of 900. The clue suggests where to look first. The program combines this one with four others. The list of the day's entries is the third piece of data in each case.

```python rodar
def clue(old, new, entries):
    d = new - old
    if old and new == 100 * old:
        return "decimal point: a hundred times larger"
    if d in entries:
        return "repeated entry"
    if -d in entries:
        return "lost entry"
    if abs(d) % 2 == 0 and abs(d) // 2 in entries:
        return "entry with the wrong sign"
    if d % 9 == 0 and sorted(str(old)) == sorted(str(new)):
        return "digits out of order"
    return "no clue: investigate"


cases = [
    (10_000, 12_500, {2_500, 700}),
    (10_000, 7_500, {2_500, 700}),
    (10_000, 8_600, {2_500, 700}),
    (48_310, 43_810, {900}),
    (1_250, 125_000, {300}),
    (10_000, 10_037, {300}),
]
for old, new, entries in cases:
    d = new - old
    text = clue(old, new, entries)
    print(f"{old:>7} -> {new:>7}  difference {d:>7}: {text}")
```

The order of the questions is part of the design. A difference equal to an entry is a better explanation than a multiple of nine. And a difference equal to **twice** an entry points to a wrong sign: it took away where it should have added.

These clues are worth more as a set than in a single case. If 80% of the night's differences are "lost entry" and all come from the same channel between 02:00 and 02:15, the cause is almost written down. **Keep the clue in a field of the case, and group by it before opening the first one.** The clue closes nothing: it says which hypothesis to test, and whoever closes the case has to point to the entry.

## Go down only where it hurts

When a group differs, the account is still to be found. The method is to split the group in two, add up each half and carry on with the one that differs. The program builds this tree of weighted sums and counts how many comparisons it makes.

```python rodar
import random


def build(leaves):
    levels = [leaves]
    while len(levels[-1]) > 1:
        n = levels[-1]
        levels.append([n[i] + n[i + 1] for i in range(0, len(n), 2)])
    return levels[::-1]


def descend(a, b):
    look, compared = [0], 0
    for level in range(len(a)):
        compared += len(look)
        bad = [i for i in look if a[level][i] != b[level][i]]
        if level == len(a) - 1:
            return bad, compared
        look = [f for i in bad for f in (2 * i, 2 * i + 1)]


def test(accounts, wrong, seed=7):
    draw = random.Random(seed)
    weights = [draw.randrange(1, 2**31) for _ in range(accounts)]
    balances = [draw.randrange(10**6) for _ in range(accounts)]
    other = balances[:]
    target = sorted(draw.sample(range(accounts), wrong))
    for i, account in enumerate(target):
        other[account] += 500 if i % 2 else -500
    a = build([p * s for p, s in zip(weights, balances)])
    b = build([p * s for p, s in zip(weights, other)])
    found, compared = descend(a, b)
    return found == target, compared


accounts = 2**15
for wrong in (0, 1, 2, 10, 100, 1000):
    right, compared = test(accounts, wrong)
    ceiling = min(1 + 2 * wrong * 15, 2 * accounts - 1)
    print(f"{wrong:>5} wrong: all found? {right}", end=" | ")
    print(f"{compared:>6} comparisons, ceiling {ceiling}")
```

```svg alt="A tree of sums: the root differs, the left branch differs, and the descent reaches one account; branches that match are not opened" legenda="Read from top to bottom. The unequal sign says go down; the equal sign says stop. The grey boxes are never compared."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M200 52L108 86" stroke="#64748b" stroke-width="2"/><path d="M200 52L292 86" stroke="#64748b" stroke-width="2"/><path d="M108 120L62 154" stroke="#64748b" stroke-width="2"/><path d="M108 120L154 154" stroke="#64748b" stroke-width="2"/><path d="M292 120L246 154" stroke="#64748b" stroke-width="2"/><path d="M292 120L338 154" stroke="#64748b" stroke-width="2"/><path d="M154 188L131 222" stroke="#64748b" stroke-width="2"/><path d="M154 188L177 222" stroke="#64748b" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M200 52L108 86V120L154 154V188L177 222"/></circle><rect x="168.0" y="18" width="64" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="42" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><rect x="76.0" y="86" width="64" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="108" y="110" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><rect x="260.0" y="86" width="64" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="292" y="110" font-size="20" fill="#34d399" text-anchor="middle" font-weight="700">=</text><rect x="34.0" y="154" width="56" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="62" y="178" font-size="20" fill="#34d399" text-anchor="middle" font-weight="700">=</text><rect x="126.0" y="154" width="56" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="154" y="178" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><rect x="218.0" y="154" width="56" height="34" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="246" y="178" font-size="16" fill="#64748b" text-anchor="middle" font-weight="700">skip</text><rect x="310.0" y="154" width="56" height="34" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="338" y="178" font-size="16" fill="#64748b" text-anchor="middle" font-weight="700">skip</text><rect x="111.0" y="222" width="40" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="131" y="246" font-size="20" fill="#34d399" text-anchor="middle" font-weight="700">=</text><rect x="157.0" y="222" width="40" height="34" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="177" y="246" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">≠</text><text x="252" y="40" font-size="15" fill="#e6edf3" text-anchor="start">sum of all</text><text x="206" y="244" font-size="15" fill="#fb8b8b" text-anchor="start">the wrong account</text><text x="200" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">only the red path is followed</text></svg>
```

::: teorema The cost of the descent follows the errors, and not the database
In a binary tree with $n = 2^h$ accounts and $k$ wrong accounts, if no sum cancels out by chance, the descent compares at most $1 + 2kh$ sums.
:::

::: demonstracao
The root costs one comparison. At each of the $h$ levels below it, only the children of nodes that differed at the level above are looked at. A node differs only if it contains at least one wrong account, and each wrong account is in exactly one node per level. So at most $k$ nodes differ per level, and at most $2k$ children are looked at. Over $h$ levels, $2kh$.
:::

With 32,768 accounts and one wrong, that is 31 comparisons. With a thousand wrong, the gain shrinks, and beyond a certain point it is better to read everything. The descent suits a system that is **almost** right, which is the case of a migration past its initial phase.

What the tree saves is **comparison and traffic**. It does not save reading: someone read every row to work out the sums. To save reading, the sums have to be kept up to date at each write, and that puts them in the path of the transaction. Cassandra, for example, compares copies with trees of digests, called Merkle trees; the documentation warns that repair uses disk and network and recommends a frequent incremental version and a full one from time to time, because the incremental one does not protect against data damaged after being marked as good [@cassandra2026].

::: exemplo Split by key, and not by position
A team splits the tables into blocks of a thousand rows, in order. One row is missing at the start on one side. All the following blocks are shifted by one, and all of them differ. Andrew Tridgell describes this defect in the thesis that presented rsync, as the first attempt almost everyone suggests [@tridgell1999, p. 51]. In tables, the repair is direct: the block is a **range of account numbers**, and not a count of rows. One account missing, one block differs.
:::

## Can you find out which ones differ without going down?

The descent talks several times: add, wait, go down. Between two data centres, each round trip costs. Research on **set reconciliation** asks whether a single digest can reveal the items that differ.

It can. Yaron Minsky, Ari Trachtenberg and Richard Zippel encode each set as a polynomial and reach nearly optimal communication when there are few differences [@minsky2003]. David Eppstein and colleagues use a table in which each item falls in several cells; when the tables of the two sides are subtracted, the common items cancel out and the different ones are taken out one by one. The size follows the number of **differences**, and not that of items [@eppstein2011, p. 1]. In 2024, Lei Yang and colleagues removed a remaining nuisance, having to estimate beforehand how many differences there are: the digest is sent in pieces, until there is enough of it [@yang2024, p. 1].

For a daily check within the same company, the tree is usually enough, and it is quicker to explain in an audit. These methods come into their own when the network is the bottleneck or when the two sides are different organisations.

## The Pix synchronism verifier, seen from inside

Brazil has a set reconciliation running on a national scale. Each institution keeps a copy of its customers' Pix keys, and the central directory, DICT, keeps the version that counts. The Central Bank's manual describes the check like this [@dict2026, p. 61 and 62]:

1. From each key, with all the data linked to it, a number of 256 bits is worked out, the **CID**. Both sides work it out on their own.
2. The CIDs of one type of key are combined with the "exclusive or" operation, and the result is the **VSync**. There are five per participant: individual taxpayer number, company number, telephone, e-mail and random key.
3. The participant sends all five. DICT answers whether each one matches or not.
4. If one does not match, there are two ways out: following the record of changes or asking for the list of all the CIDs and comparing them one by one.
5. The participant's database is corrected, and the process starts again.

It is this lesson's ladder: a digest, a group per type, the full list. The compact number allows millions of keys to be checked with five short messages. And the list carries no personal data at all, only the digests.

The "exclusive or" deserves a close look. It adds without carrying: two equal values wipe each other out. That is why order does not matter, why adding or removing a key costs one operation, and why it has a blind spot of its own, which the program below shows in miniature.

```python rodar
from hashlib import sha256


def mark(row):
    return int.from_bytes(sha256(repr(row).encode()).digest()[:8])


def digest(rows):
    exclusive_or = total = 0
    for row in rows:
        exclusive_or ^= mark(row)
        total = (total + mark(row)) % 2**64
    return len(rows), exclusive_or, total


right = [("ana", 100), ("bia", 80), ("caio", 45)]
tests = {
    "another order": right[::-1],
    "changed value": [("ana", 100), ("bia", 81), ("caio", 45)],
    "extra row, twice": right + [("eva", 7), ("eva", 7)],
}
base = digest(right)
for name, rows in tests.items():
    equal = [x == y for x, y in zip(base, digest(rows))]
    print(f"{name:<22} count {equal[0]!s:<6}", end=" ")
    print(f"exclusive or {equal[1]!s:<6} sum {equal[2]}")
```

An extra row, repeated twice, vanishes from the exclusive or. The count and the sum flag it. Dwaine Clarke and colleagues studied these digests of collections and say the same in formal language: the version with exclusive or resists swaps between **sets**, with no repetition, and the version with addition also resists them between collections with repetition. Theirs also carries the count of elements and a secret key [@clarke2003, p. 2 and 5].

In DICT, a Pix key is not repeated in the directory, which rules the case out on the central side. On the participant's side, the defence is the uniqueness constraint in its own table. The manual says that equal VSyncs make it possible to *guarantee* that the sets are the same, relying on the size and randomness of the CIDs [@dict2026, p. 61]. For accidental errors, with keys that do not repeat, the statement is a good one: the chance of a mistake is negligible. This lesson's reading is that it assumes both sides are honest, because the digest was made to find defects, and not fraud.

## Tolerance: what each permitted penny hides

::: teorema Tolerance per account becomes a hidden sum
If the check accepts a difference of up to $\tau$ in each of $n$ accounts, it can answer "all is well" with a difference of up to $n\tau$ in the total. If the total has a tolerance $T$ too, the hidden gross amount can still reach $n\tau$, less at most $\tau$ when $n$ is odd and $T < \tau$.
:::

::: demonstracao
Put $+\tau$ in every account: each one passes, and the total is $n\tau$. It is the maximum, because the sum of $n$ terms of up to $\tau$ does not exceed $n\tau$. With a limit on the total, alternate $+\tau$ and $-\tau$. If $n$ is even, the sum is zero and the gross amount is $n\tau$. If $n$ is odd, leave one account at zero: the sum is still zero, and the gross amount is $(n-1)\tau$.
:::

Now a realistic case. The old system works out interest by rounding to the nearest penny. The new one cuts off the remaining decimals. There are 50,000 made-up accounts.

```python rodar
def interest(balance, rate_per_million):
    return balance * rate_per_million, 1_000_000


def cut(n, d):
    return n // d


def round_half(n, d):
    q, r = divmod(n, d)
    return q + (2 * r > d or (2 * r == d and q % 2))


def compare(new_rule, accounts=50_000):
    different = largest = total = 0
    for i in range(accounts):
        balance = 10_000 + (i * 7_919) % 990_000
        n, d = interest(balance, 5_137)
        gap = new_rule(n, d) - round_half(n, d)
        different += gap != 0
        largest = max(largest, abs(gap))
        total += gap
    return different, largest, total


for name, rule in (
    ("rounds the same way", round_half),
    ("cuts off", cut),
):
    different, largest, total = compare(rule)
    print(
        f"new one {name}: {different} different accounts,",
        end=" ",
    )
    print(f"largest difference {largest}p, sum {total}")
```

No account differs by more than 1 penny. With a tolerance of 1 penny, the check is green. Even so, half the accounts differ, always in the same direction, and in one day the bank failed to pay £249.99. The loss per person is invisible, and the claim for it, when it comes, will not be.

Two questions catch this defect, and neither looks at the size:

- **How many accounts differ?** The same rule does not produce 25,000 pennies.
- **In which direction?** If the differences were chance, half would be upwards and half downwards. With 24,999 downwards and none upwards, no draw explains it.

That leaves a short criterion. **Tolerance belongs to a cause, and not to a field.** "Up to 1 penny per account, because the old system rounds by instalment and the new one on the total, approved by Lia, until 30 June, with at most 200 accounts a day" is a tolerance. "Ignore differences up to 1 penny" is a blind spot with a nice name.

# quebre
## 126 million pounds for checking the group, and not each company

Two companies in the BNY Mellon group, in London, looked after securities for 6,089 clients in the United Kingdom. At their peak they had about 1.3 trillion and 236 billion pounds in custody. In April 2015, the British regulator fined the two of them 126 million pounds [@fcabny2015, p. 2 and 6].

The custody system was global and **did not record which company of the group each client had a contract with**. The checks with outside depositories existed, and they were made for the whole group. The rules called for records and checks by company [@fcabny2015, p. 2 and 4].

It is this lesson's blind spot on a world scale. The group's sum could match the depository's while one company had too many securities and the other too few. Nobody could state that there was a difference, or that there was none. The document is careful: **no securities were actually lost**, and it was not found that the companies acted deliberately [@fcabny2015, p. 7]. What was serious was the day that never came. If one of the two had collapsed, whoever had to return the securities would have needed to know what belonged to each, and the record did not say.

Take one question to your migration: *is the unit in which I check the unit in which someone will claim?* If the customer belongs to a cooperative, a branch or a partnership, the total of the database answers for nobody.

## Checking every day does not help if nobody checks the check

Two Aviva companies outsourced the administration of client money, checks included. In October 2016, the same regulator fined them 8.2 million pounds. The amount set apart to protect client money fell short by sums that ranged from 0.4 to 74.4 million, between February 2014 and February 2015 [@fcaaviva2016, p. 1, 2 and 11].

The details are a catalogue of what turns a daily routine into scenery:

- The spreadsheets for the daily and weekly checks carried no guidance or parameters, and there was no record of who should do each one, or of who did it [@fcaaviva2016, p. 11].
- In a sample of 60 reconciliations, 12 had not been through the weekly check, which existed to ensure that the daily ones had been done [@fcaaviva2016, p. 12].
- A monthly check confirmed a calculation error, and the negative result was left out of the report to senior management [@fcaaviva2016, p. 11].

None of these points is about technology. The check existed, ran and produced files. What was missing was an owner, a criterion and a path for bad news to travel upwards. The last item deserves a second reading: the defect was found, and the information stopped at somebody.

## Two hundred armchairs and 79 million reais

The third case is Brazilian and recent. An internal audit report from the Office of the Attorney General of the Union, on the 2024 financial year, compared Siafi, where the federal accounts live, with the report on movable property that comes out of another system, Siads. The outstanding items came to more than 100 million reais [@agu2026, p. 31].

Nearly four fifths came from one line. When registering 200 armchairs, someone typed the **total** amount of the invoice, 395,000 reais, into the field for the **unit** price. The system multiplied: 79 million. The unit noticed, deleted the items and registered them again with the right price. The wrong balance stayed. A ticket was opened with those who maintain the system [@agu2026, p. 30].

The case teaches four things.

**The check worked.** Two independent records disagreed, and that brought the error to light.

**Correcting the row did not correct the total.** If the balance is stored separately, and not worked out from the rows, the repair has to reach both. The check *within* the system, balance against entries, is the one that finds this.

**The largest error was not the oldest.** In another unit, 11.6 million had been outstanding since January 2023, had already been pointed out in the previous audit and were settled on 19 December 2024 [@agu2026, p. 29]. A queue sorted by amount would have shown one; a queue sorted by age, the other. You need to look both ways.

**"Systemic error" is a drawer.** The report uses the expression for differences that depend on whoever maintains the system, and the criterion was having an open ticket [@agu2026, p. 53]. It is an honest criterion for saying *whose move is next*. It does not close the difference. A cause assigned to another team still needs a deadline and someone to chase it.

## When not even the right amount can be stated

A report by the Federal Court of Accounts, on the 2022 accounts, deals with federal revenue. The network of banks collects the taxes, and the revenue service uses automatic controls that make a **daily** reconciliation between what entered the single account and the documents. The auditors found differences and wrote something rare and valuable: given the complexity of establishing the right amount, it was not possible to state categorically that the differences were exact. Even so, it could be concluded that the process was imprecise and the control weak [@tcu2023, p. 20].

The sentence separates two conclusions that usually come stuck together: *there is a difference* and *I know how much it is*. The first can be firm without the second. In a report of yours, write them on separate lines.

## Months to find out whose money it was

The American proposal mentioned at the beginning was born of a case. Synapse was a technology company that linked financial apps to several banks. When it filed for bankruptcy, people spent months without access to their own money. According to the text of the body that insures deposits, the banks and the court-appointed trustee had significant difficulty in obtaining, reviewing and **reconciling** Synapse's records with those of the banks. None of those banks had failed [@fdic2024, p. 1 and 5 of the file].

The money was in pooled accounts. The bank knew the total, and the list of owners was with the intermediary. While the intermediary was running, nobody needed to compare the two row by row. On the day it became necessary, there was no longer anyone to ask.

In a migration, the intermediary's role belongs to the old system and to the two or three people who understand it. **The check has to be ready while the old system still answers.** After the switch-off, a difference no longer has a second side, and the investigation becomes archaeology.

## The comparer that forgives

The cases above have checks that saw little. There are also those that were taught not to see. It happens little by little: one day the report brings 3,000 differences in accents, someone adds a clean-up, and the list gets shorter. The query below brings five of these clean-ups together. There are four accounts, and all of them have a problem.

```sql rodar
create table old_side (account varchar, balance double, name varchar);
insert into old_side values ('007', 0, 'Ana'), ('8', 10.00, 'Bia '),
  ('9', 25.50, 'Caio'), ('10', 4.00, 'Duda');
create table new_side (account varchar, balance double, name varchar);
insert into new_side values ('8', 10.004, 'BIA'), ('9', 25.50, 'Caio'),
  ('9', 25.50, 'Caio'), ('10', 4.00, null);
select count(*) as forgiving_differences
from old_side o left join (select distinct * from new_side) n
  on trim(leading '0' from o.account) = trim(leading '0' from n.account)
where round(coalesce(o.balance, 0), 2) <> round(coalesce(n.balance, 0), 2)
   or upper(trim(o.name)) <> upper(trim(n.name));
select account, o.balance as in_old, n.balance as in_new, n.times,
       o.name as old_name, n.name as new_name
from old_side o
full join (select account, balance, name, count(*) as times
           from new_side group by all) n using (account)
where o.balance is distinct from n.balance
   or o.name is distinct from n.name or n.times > 1
order by account;
```

The first query answers **zero**. The second shows all four. See what each kindness hid:

- The `LEFT JOIN` with `coalesce(..., 0)` turned account 007, which was not migrated, into an account with a zero balance, equal to the original.
- The `distinct` erased account 9, which is there twice in the new system.
- The `round` accepted 10.004 in place of 10.00.
- The `upper` and the `trim` made equal two names that will come out differently on the card.
- The `<>` sign with an empty value answered neither yes nor no, and account 10, which lost its name, was left out.

Cleaning up before comparing is not wrong. Sometimes the new system **should** store the name without the trailing space. The defect is cleaning up in silence. Each clean-up is a decision that two different things are equal, and it deserves a name, a reason and a count: *"312 rows equal after removing spaces"*. The count is what warns you when 312 becomes 40,000.

A similar care applies to the type of the number. If one side stores money in floating point, adding in another order may change the last digits, and the comparison of totals flags an error that does not exist. The temptation is to create a tolerance. The repair is to store and add up money in whole pence or in exact decimals.

## Equal, but in different languages

The two sides rarely store the same thing. The old system has the account status as `A`, `B` and `9`; the new one, as `active`, `blocked` and `closed`. The old one stores the opening date with no time. The new one stores it with a time zone.

Comparing requires translating, and there are three places to translate. Taking the old to the format of the new uses the same rule as the load and repeats its defects. Taking the new to the format of the old loses whatever the old one cannot store. Taking both to a **third format**, defined for the check, costs more and has one advantage: the definition is written in a single place, which business people are able to read and sign.

Whatever the common format cannot represent is left out of the check. Make that list. If the old system has the field `reason for blocking` and the new one does not, no difference will be flagged, and the data has been lost. The lesson [aula:bidirecional] shows the round-trip test, which finds these losses before the load.

## The comparer that agrees because it copied

If the same team, with the same reading of the rule, writes the migration and the check, both are wrong together. A program that reads the target table to check it and uses the **same conversion function** that loaded it will confirm anything that function does.

Three separations help, in order of cost: queries written from the business rule, and not from the load code; a person who did not do the load; and a source that went through neither system, such as the clearing house statement. The engineer who plans the check should answer: *which of my errors is this report unable to show?*

## Correct it alone, or stop and ask?

::: debate Should the check repair what it finds?
**In favour.** Google's reliability book tells how the Drive team taught the validators to correct on their own any mismatch between files and folder listings. In 2013, that turned a possible emergency into a calm repair on the Monday [@google2016]. In Pix, the direction of the repair is fixed: what is in DICT counts [@dict2026, p. 62].

**Against.** Repairing wipes out the trail. If the validator corrects 200 accounts every night, the database looks beautiful, and the defect that damages 200 accounts a day is still alive. The Pix manual itself asks the participant to keep every CID it has ever generated, so as to find out which key caused the divergence [@dict2026, p. 62].

**What decides.** The two experiences have something in common: there was a clear owner of the right value. In a migration, with phases in which the old system rules and phases in which the new one does ([aula:fonteverdade]), automatic correction is safe when three conditions hold: the owner of the data is defined for that account on that day; the previous value is kept; and the **number** of corrections has a limit, above which the routine stops. Money already shown to someone stays out of silent correction.
:::

## A check that is too rigid dies as well

The same Google chapter describes the opposite ending. When validation is too strict, normal changes make it fail, and the team abandons it. The recommendation is to validate what causes disaster for users and leave the rest for a lower frequency [@google2016].

The authors say that most Gmail validators run every day and find problems within 24 hours. The largest of them was split into 10 to 14 parts, one a day [@google2016]. It is worth working out what that split buys. With 14 parts, an error born on any day waits from 1 to 14 days to be seen, 7.5 on average. It is an acceptable choice for metadata, and unacceptable for a balance. The way out is to combine: sums by group over everything, every day; row by row over one fourteenth, in rotation.

## The list of differences is a risk too

The file of a full check holds the account number, the balance and sometimes the name and taxpayer number, from both sides, in a place that was not designed to hold them. It goes to a folder, then to an e-mail, then to a spreadsheet with whoever is investigating. In practice, the check creates a third copy of the bank's data, the least protected of them.

The DICT file of CIDs shows another way: it carries only the digests, with no extra information, and the manual says that this is for security [@dict2026, p. 61 and 62]. Whoever investigates looks up the detail in the system of origin, with their own permission and with an access record. For your routine, three questions: does the report need the name? How long is the file kept? Who opened it yesterday?

There is also the person at the other end of the line. They may see a wrong balance for a few hours and make a decision with it: to pay, or not to pay. When the check finds such an account, correcting the number is half the work. The other half is to tell them, to undo the fee the error generated and not to ask them to prove what the bank already knows.

# agora
## The checking night, on one page

This is the plan of Banco Alameda, a fictional bank. Copy the structure and change the numbers.

| Time | What runs | If it fails | Who answers |
|---|---|---|---|
| 00:10 | Marks the point in the story: last entry accepted on each side | No mark, no check; raise it | Data on call |
| 00:20 | Count and sum by branch and by product | Notes it and goes on | Automatic |
| 00:30 | Weighted sum in 1,024 random groups | Goes down into the groups that differ | Automatic |
| 01:10 | Account by account in the groups that differed, and in 1/14 of the database | Creates the cases | Automatic |
| 01:40 | Second round for the new cases only | What disappeared is counted as "in transit" | Automatic |
| 02:00 | Today's balance = yesterday's balance + entries, on each side | Creates cases | Automatic |
| 07:30 | A person reads the summary and signs it | No signature by 08:30, alert to management | Lia, or Rui in her absence |
| 08:30 | Opens or does not open the next wave | Decision recorded | Migration committee |

Three rows deserve a defence. The one at 00:10 exists because comparing two different moments manufactures errors. The one at 02:00 finds what the earlier ones do not. And the one at 07:30 exists because of Aviva: the routine nobody signs is the first to stop without anyone noticing.

The summary Lia signs has one line more than is customary: **what tonight's check did not look at**.

## Three colours, and never two

The dashboard has to separate three answers: **checked, and it matches**, **checked, and it differs**, **not checked**. It looks like a detail. A two-colour dashboard has to put the third answer somewhere, and it nearly always falls into green, because "no differences found" is also what a query says when it read no rows at all.

```svg alt="Three bands of a dashboard: checked and matches, checked and differs, not checked" legenda="Each state has a colour, a symbol and a sentence saying what was read or what to do."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><rect x="16" y="18" width="368" height="54" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M34 46l9 9 16-20" stroke="#34d399" stroke-width="4" fill="none"/><text x="76" y="41" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Checked, and it matches</text><text x="76" y="62" font-size="15" fill="#e6edf3" text-anchor="start">40 million rows read</text><rect x="16" y="84" width="368" height="54" rx="7" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><path d="M36 102l20 20M56 102l-20 20" stroke="#fb8b8b" stroke-width="4"/><text x="76" y="107" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Checked, and it differs</text><text x="76" y="128" font-size="15" fill="#e6edf3" text-anchor="start">9 cases, all with an owner</text><rect x="16" y="150" width="368" height="54" rx="7" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><circle cx="46" cy="177" r="11" fill="none" stroke="#a9b7c6" stroke-width="4"/><path d="M46 170v7h5" stroke="#a9b7c6" stroke-width="3" fill="none"/><text x="76" y="173" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">Not checked</text><text x="76" y="194" font-size="15" fill="#e6edf3" text-anchor="start">stopped at 02:40: call someone</text><text x="200" y="226" font-size="15" fill="#facc15" text-anchor="middle">the third must never look like the first</text></svg>
```

Four numbers, stored in every round, solve this:

- how many rows were read on each side;
- up to which point in the story each side was read;
- how many were left out, and by which filter;
- at what time it finished.

If the rows read fall to half of yesterday's, it is red, even with zero differences. If the round has not finished by 03:00, it is grey, and grey calls for action. AWS DMS separates similar states when it validates a migration: there are counts of rows validated, of rows that failed, of rows pending and of rows **suspended**, which could not be compared, for example because they never stop changing [@dmsvalida]. Look for the equivalent state in your tool and ask who watches it.

## A queue that moves

Each difference becomes a case with six fields: account, amount, age, cause, owner, next action with a date. The report on the queue is not the list of cases. It is this query:

```sql rodar
create table queue (case_no integer, opened integer, amount integer,
                   cause varchar, owner varchar);
insert into queue values
  (1, 2, 790000, 'registration', 'Rui'), (2, 9, -120, null, null),
  (3, 26, 5000, 'daily cut-off', 'Lia'), (4, 28, -5000, null, 'Lia'),
  (5, 29, 1, 'rounding', 'Rui'), (6, 30, -4999, null, null);
select case when 30 - opened <= 1 then '1: up to 1 day'
            when 30 - opened <= 5 then '2: from 2 to 5 days'
            else '3: over 5 days' end as age,
       count(*) as cases, sum(amount) as net,
       sum(abs(amount)) as gross,
       count(*) filter (where cause is null) as no_cause,
       count(*) filter (where owner is null) as no_owner
from queue group by all order by age;
```

Read the middle row. The net amount of the cases aged 2 to 5 days is **zero**, and the gross is 10,000: two cases that cancel out, probably a single transfer. Anyone who receives a report with the queue's net amount concludes that there is nothing there.

The last row has 790,000 gross, 21 days old or more, and half of it with no owner. If you can change one thing in tomorrow's meeting, replace "how many cases do we have?" with "**which is the oldest with no next action?**".

The queue obeys arithmetic. Forty cases arrive a day. Each takes 25 minutes, and two people have 6 useful hours each. They close 28. The queue grows by 12 a day and reaches 360 in a month. Hiring one more person solves it for a while. Finding out that 60% of the cases come from a single cause and correcting it brings arrivals down to 16, and the queue goes away without hiring anyone. That is why the *cause* field is worth more than the *amount* field: **repair causes, and the cases close in batches**.

## Deadlines you can defend

A single deadline for everything becomes a deadline ignored. Three questions separate the cases: is someone without money now? Is the error growing? Is the cause known?

| Situation | Deadline to act | Deadline to close |
|---|---|---|
| A person with less than they should have | The same day | The same day, with a provisional credit if needed |
| Unknown cause, in more than 10 accounts | The same day | Next wave stopped until the cause appears |
| Known cause, correction scheduled | By the scheduled date | Check on the night after the correction |
| Difference in cut-off time | Next round | If it repeats for 3 nights, it becomes an unknown cause |

These are the lesson's values, to be adapted. Consumer protection rules, contracts and the regulator's standards may demand less time: confirm with whoever answers for them in your institution.

## Exercises, from recognition to qualifying exam

::: exercicio 1. In which blind spot?
Say which check finds each error: total, sum by branch, account by account or balance against entries. (a) A transfer lost between accounts at different branches. (b) A transfer lost within the same branch. (c) A fee calculated wrongly in both systems. (d) An account with a zero balance that was not migrated.
:::

::: solucao
(a) Sum by branch and account by account. Not the total. (b) Account by account only. (c) None of the four: the sides agree, and the balance is consistent with the entries. You have to compare with the contract. (d) Account by account, with `FULL JOIN`, and also a **count** by branch, which was not on the list. Sums do not see zero.
:::

::: exercicio 2. How many groups?
The bank accepts a chance of at most one in a million of letting a difference through on one night, using plain sums in random groups. How many groups? And using one weighted sum per group, with prime 1,000,003 and a single group?
:::

::: solucao
The limit is $1/G$, so $G = 1{,}000{,}000$ groups. With random weights, the chance is $1/p$, and a single number is already below one in a million. The difference between the two methods is that the first shows where the error is and the second only says that it exists. To have both, use weighted sums in each of a thousand groups. Mind the hypothesis: the prime has to be larger than the size of any difference. With balances in pence, 1,000,003 is too small, and the right choice is a prime around $2^{61}$.
:::

::: exercicio 3. The auditor's sample
Out of 200,000 accounts, 598 were checked at random, with no difference. The manager writes: "the database is correct with 95% certainty". Correct the sentence.
:::

::: solucao
With 598 clean accounts, the largest error rate compatible with them, at 95% confidence, is $1 - 0.05^{1/598} \approx 0.5\%$. The correct sentence: "if more than 0.5% of the accounts were wrong, we would have had a 95% chance of seeing at least one". That still allows close to a thousand wrong accounts. The confidence is in the **method**, for rates above 0.5%, and not in each balance.
:::

::: exercicio 4. Two pairs on the same night
Two independent transfers were lost, between four different accounts and with different amounts. With $G$ random groups and plain sums, what is the chance of nothing showing up?
:::

::: solucao
Let the amounts be $u$ and $v$, with $u \ne v$ and both positive. The differences are $-u, +u, -v, +v$. Every group has to add up to zero. A subset of these four adds up to zero only if it is empty, a complete pair, or both pairs: any other combination gives $\pm u$, $\pm v$, $\pm(u+v)$ or $\pm(u-v)$, all different from zero. So the two accounts of the first pair have to fall together, and those of the second too. The draws are independent: $1/G^2$. The general limit $1/G$ still holds and is loose. More errors, in general, make the check more sensitive.
:::

::: exercicio 5. The other direction
Show that comparing the set of pairs (account, balance) in both directions, counting repetitions, has an empty blind spot for what is in the table. Say what is still left out.
:::

::: solucao
If each pair appears the same number of times on both sides, the two collections are equal by definition, and there is no $d$ other than zero. One direction alone will not do: "everything in the old one is in the new one" accepts extra accounts in the new one. Left out are columns not included in the pair, rows that the query's filter excluded from both sides, and everything both systems get wrong in the same way.
:::

::: exercicio 6. Add and multiply
A team wants a weighted sum in which the weight is the account number itself: $\sum i\, s_i$. Find an error with three accounts that passes the plain sum **and** this one.
:::

::: solucao
There are two fixed sums and three accounts, and the theorem on fixed sums promises a way out. For accounts 1, 2 and 3, look for $d_1 + d_2 + d_3 = 0$ and $d_1 + 2d_2 + 3d_3 = 0$. Subtracting, $d_2 + 2d_3 = 0$. With $d_3 = 100$, we get $d_2 = -200$ and $d_1 = 100$. Three neighbouring accounts, errors of 100, −200 and 100: it is what happens when the middle account loses a credit that was divided between the other two. A predictable weight does not protect.
:::

::: exercicio 7. How many children per node?
Instead of splitting each group into 2, split it into $g$ parts. With one wrong account in $n$, how many comparisons does the descent make? Which $g$ minimises that number, and why would anyone choose another?
:::

::: solucao
There are $\log_g n$ levels and $g$ comparisons in each: $g \log_g n = \ln n \cdot g/\ln g$, plus the root. The function $g/\ln g$ has derivative $(\ln g - 1)/(\ln g)^2$, which is zero at $g = e \approx 2.72$. Among whole numbers, $3/\ln 3 \approx 2.73$ narrowly beats $2/\ln 2 \approx 2.89$ and $4/\ln 4 \approx 2.89$.

In practice, the cost is in the **round trips**, and not in the comparisons. With $n = 10^6$ and $g = 100$, there are 3 levels and 300 comparisons: about eight times as many numbers as the minimum and far less waiting than the 20 levels of the binary tree. Comparing 100 sums in memory costs nothing next to a trip between data centres.
:::

## A qualifying case: ninety-nine point nine nine

::: exercicio The decision on wave 4
Banco Alameda, a fictional bank, has migrated 3 waves. Wave 4 takes 600,000 accounts of people who receive a salary. The team presents the summary of 20 nights of wave 3, with 400,000 accounts:

- Totals equal on all 20 nights.
- Account by account: on average 40 differences a night, "99.99% correct".
- 31 of the 40, on average, disappear in the second round.
- Of those that remain, 6 have a known cause (cut-off time) and 3 do not.
- On night 14, the routine did not run; the dashboard showed green.
- The 3 with no cause add up, in amount, to zero or almost zero every night.

The director of product wants to go ahead on Friday, the day before payday. The head of operations points out that turning back costs a week. Write your recommendation, with what the data supports, what is missing and the condition for going ahead.
:::

::: solucao A defensible answer, with marking criteria
**What the data supports.** The copy arrives: 31 of 40 were in transit. The remaining defect is small in number and **persistent**: 3 a night, over 19 nights checked, are up to 57 accounts.

**The hidden signal.** Cases with no cause that add up to zero every night carry the signature of an internal transfer: one end appears and the other does not, or the amount goes to the wrong account. Three is an odd number, which suggests a transfer between two accounts plus something else, or a credit divided in two. It is the first hypothesis to test: pair the differences by amount. "Totals equal" does not count in favour, because the total is blind to this.

**Night 14 is the most serious finding.** The dashboard was green with no check. As long as "did not run" and "is right" have the same colour, the other 19 nights are worth less than they seem. You need to know whether any other night failed to run.

**On 99.99%.** The percentage uses every account as its base, and most of them had no movement. The right base is that of accounts with movement. If there were 30,000 a night, 9 persistent ones are 0.03%. In wave 4, with 600,000 salary accounts moving **on the same day**, the same rate would give close to 180 people with the wrong balance on payday.

**Recommendation.** Do not go ahead on Friday. The condition for going ahead is to have the cause of the 3, with the correction in service, five nights with no new case without a cause, and a test that brings the routine down on purpose and sees the dashboard turn red. The proposed date falls after payday ([aula:diascriticos]).

**Another defensible answer.** Go ahead with a small fraction of the wave, of accounts with no salary, so as not to lose the rhythm, keeping the condition for the rest. It accepts the risk in exchange for learning and requires support to be ready for those people.

**Criteria.** (1) Sees that adding up to zero in cases with no cause is a sign, and not a relief. (2) Treats night 14 as a failure of the control. (3) Changes the base of the percentage or explains why not. (4) Considers payday. (5) Gives a condition that can be verified, and not "when it is stable". (6) Says what it does not know. Anyone who approves because of 99.99%, or refuses only because there are differences, does not pass.
:::

## A research project that fits in one term

**Question.** In databases with transfers between neighbours, how much does the sum by branch lose compared with the sum by random group?

**Data.** A public synthetic database of payments or one you generate, with a declared measure of closeness: the fraction of transfers within the same branch. Do not use real customer data.

**Method.** Plant four defects, one at a time: transfer lost, repeated, applied to the wrong account and with different rounding. Vary the closeness from 0 to 100%. Measure the fraction of nights on which each check flags something, with the same number of sums. Repeat with several seeds and show the interval.

**Threats to validity.** A planted defect does not have the distribution of a real one, and that is the main limit. Closeness may vary with the time of day. And the result measures detection, and not the time a person takes to find the cause, on which the branch may win.

**What would make the work useful.** A chart with closeness on the horizontal axis and the point at which the sum by branch is no longer worthwhile.

# lembrar
## What is proved, what is documented and what is a choice

**Proved here.** The total does not see an internal transfer. Fewer fixed sums than accounts always leave a possible error. A sum with random weights fails with chance $1/p$, and $G$ random groups, with a chance of at most $1/G$. The descent through a tree costs in proportion to the errors. Tolerance per account allows a hidden sum.

**Documented by others.** A regulator fined companies that checked by group, and not by entity [@fcabny2015], and others in which the check on the check was failing [@fcaaviva2016]. A Brazilian audit showed an error of 79 million reais that the comparison between two systems revealed and that repairing the row did not solve [@agu2026]. Cases like these are chosen because they went wrong; they do not say how often it happens.

**This lesson's choice.** Zero tolerance for balances, stopping the wave when a cause is unknown and a human signature every day. These are defensible positions, with a price, and another team may decide differently if it writes down why.

## Errors have a shape, and that is good news

A check improves when you know which errors to expect. Auditors have studied this for decades. Johnson, Leitch and Neter examined the errors in 55 accounts receivable audits and 26 inventory audits and report that some findings went against the auditors' expectations [@johnson1981]. Ham, Losell and Smieliauskas observed that accounting errors tend to be stable in aggregate, while their **sources** change from one year to the next [@ham1987]. We read only the abstracts of both.

The second observation is a warning for anyone migrating. The error rate of wave 2 may predict that of wave 3, and the causes of wave 2 may not be those of wave 3. Checking only what failed last time means preparing for the previous wave.

## Brazilian research on the subject

A master's dissertation from Mackenzie, from 2019, proposes a manual of continuous data reconciliation for small and medium-sized Brazilian banks, from the origin of the operation to its settlement, to prevent losses from operational error [@veiga2019]. The full text did not open for us, and the abstract brings no measure of the effect. Another, from PUC-SP, from 2025, points out gaps in the Brazilian standard on audit sampling and proposes ten improvements, among them standardising the calculation of sample size and defining tolerable misstatement [@ferreira2025]. There too we read only the abstract.

Both touch on the same point as this lesson: with no written rule for *how much to check* and *how much to tolerate*, each team makes up its own.

## Open questions

::: aberto Digests that are safe against someone who lies
The weighted sum and the exclusive or assume accidental error. If one of the sides wants to hide a difference, the analysis changes. Clarke and colleagues build digests of collections with proof of resistance to someone looking for collisions on purpose [@clarke2003]. Yang and colleagues include workloads created by adversaries among the cases for their method [@yang2024, p. 1]. What is missing is how much that costs in an ordinary daily check, inside an ordinary database.

*How to investigate.* Compare the time and size of four digests over the same table, inside the database, with 10 million rows. Threat: the result depends on the database and on the type of column.
:::

::: aberto Errors that have no second side
Silently, a processor can get a sum wrong. Engineers at Facebook report a case in which the size of a valid file was computed as zero, and the file was treated as empty [@dixit2021, p. 3]. If the calculation is made once and the result is copied, both sides agree. Detecting that requires recalculating on another machine or storing a check next to the data, from the origin.

*How to investigate.* Ask, for each field in your database, in how many independent places it is calculated. The answer "one" marks the limit of what any check between copies can do.
:::

::: aberto How long a person takes to reach the cause
There is a great deal of research on finding **where** two databases differ. In this search we did not find a study that measures the time between the difference and the cause in migrations. It is the expensive part of the work.

*How to investigate.* A company that keeps the age, cause and owner of each case already has the data. Compare the time with and without grouping by cause. Threat: the simpler cases close sooner, and those still open at the end of the period have to enter the calculation.
:::

## What would make this lesson change its advice

If measurements showed that the full comparison finds very little beyond the sums by random group, the row-by-row part could be left for once a month. The theorem says that the sum detects; what reading row by row adds is the address and the other columns.

And if a team demonstrated a known cause for every type of difference, with a count for each type, zero tolerance would stop being the best alarm. It would be a well-deserved luxury.

## Four sentences to take away

1. Before trusting a check, describe what it would never see.
2. An equal total is what you expect from a lost transfer.
3. A sample finds a wrong rule; only the full comparison answers for a person.
4. A difference is solved only when it has a cause, and a routine exists only when someone signs it.
