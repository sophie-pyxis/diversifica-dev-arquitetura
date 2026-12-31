# ideia
## "End to end" has two ends, and somebody chose both
The first pass drew three transactions and found one gap. The test worked because a list had been written beforehand: app, payments, front layer, old system, messages. Five steps. Where did that five come from?

The rule asks for trails of the *end-to-end* processing of data and information [@cmn4893, art. 3, § 7, I]. The text does not say where the ends are. A finance company may start at the customer's tap, or at the moment the request reaches the server. It may finish when the message leaves, or when the other institution confirms. Each choice gives the same system a different score, and none of them appears in the report.

::: definicao Complete trail, in this lesson
Given an expected path, written beforehand, the trail of a transaction is **complete** when each step has a record, each record belongs to **that** transaction, and the link between two steps was written by whoever knew both sides.
:::

The definition is ours and has three demands on purpose. The first pass examined presence, with T-02, and identity, with record 881. The third is the least obvious. A link can be right by luck. Whoever searched by amount and time would be right half of the time in the case of Rui and Bia, and nothing in the right answer would set it apart from the wrong one.

That is why the expected path deserves an owner, a date and a signature. It is the decision the whole test borrows.

## Three jobs use the word tracing, and only one accepts a sample
When the Umbu team said "we already have tracing", they meant a performance tool. The tool is good. It answers another question.

| | Performance tracing | Audit trail | History of the change |
|---|---|---|---|
| Question | Where does the delay happen? | What happened to **this** transaction? | Why did the program end up like this? |
| Who asks | Whoever operates | Customer, audit, regulator, courts | Whoever maintains the program |
| May it keep only a part? | Yes, and that is often better | No | No |
| Useful for how long? | Days or weeks | Years | The life of the program |
| A missing record | Noise | A finding | A doubt |

The work that made the first kind famous is a Google report from 2010, about a system called Dapper. Each request receives a number that travels with it through the services, exactly like T-01. And in its first production version, the system kept on average **one request in every 1,024** [@sigelman2010, p. 7]. This was not shamefaced thrift. In services with a great deal of traffic, says the text, an important pattern appears thousands of times, and the sample shows it [@sigelman2010, p. 7-8].

Carry the idea over to Rui's money. The chance that his transaction was kept would be one in a thousand. The tracking number is the same, the technology is the same, and the promise is the opposite. **Performance tracing may forget Rui. The trail exists in order not to.** Before accepting "we already have it", ask: what fraction of transactions is kept, for how many days, and who can delete them?

The third job, linking a program to the request that created it, belongs to [aula:rastrearmudanca].

## Paragraph seven asks for three things, and the hardest looks like a detail
It is worth opening the text [@cmn4893, art. 3, § 7]. The mechanisms must reach **transactions and operations** and cover, at the least, three things.

| What the text asks | What it does not say | Who decides in the house |
|---|---|---|
| Trails of end-to-end processing, with logs that make it possible to identify failures or unusual behaviour and to support analysis | Which logs, at which steps, with which fields | Architecture and security |
| A retention period set according to the **type** of processing | How many years | Legal and compliance |
| Safe keeping of the trails | Which technology | Security |

The second row is the one most often answered badly. "Five years for everything" is no answer, because the text says to vary by type. "Whatever fits on the disk" is not one either. The part "Line by line" builds a table of periods.

In the first row, notice the end of the sentence: *support analysis*. A log that only one person can read, in a format she invented, exists and supports nothing. A trail is written for people who were not there.

## Finding flaws and fixing them are two verbs, and only one can be bought
The lesson's other subject lives in the next paragraph. The assessment **and the correction** of vulnerabilities must cover tests, scans, analyses, intrusion tests and *timely correction* [@cmn4893, art. 3, § 8]. [aula:cmn5274] shows that the word correction is new.

The two paragraphs seem to have nothing in common. They share a hidden defect: **what is missing does not appear where people look.** The transaction with no record does not come up in the search. The flaw still open does not enter the average of the fixed ones. The machine nobody listed is not scanned. A repeatable test, in both cases, begins with a list of what ought to exist and ends by counting absences.

::: definicao Repeatable test, in this lesson
A written procedure in which another person, with the same list and the same draw, reaches the same result. It says where the cases come from, how many there are, what counts as a failure, what is left out and who is told.
:::

## What stays with the neighbours
How many environments to look at and who closes each control, in [aula:cmn5274]. Whether the list of cases is complete, and what a search that found nothing is worth, in [aula:controleevidencia]. The seal that shows whether somebody rewrote the log, in [aula:crisecyber]. Accounts, connections and certificates, in [aula:acessorede]. The data protection law, in [aula:lgpd].

Four questions stay here: why resemblance deceives, what a small draw fails to see, how old the open flaws really are, and who gains when a difficult piece leaves the count.

# imagine
## The luggage tag is right about the number and hides who stuck it on
**Where it is right.** The suitcase has one number, from the counter to the carousel. Whoever searches need not know its colour. The last reading gives the stretch where it vanished.

**Where it misleads.** At the airport, the tag is stuck to the suitcase. In a system it is copied by hand, so to speak, from one program to the next. Each copy can fail, and the suitcase travels on all the same. That is the case of T-02: it arrived, and one of the belts wrote nothing down.

**What it hides.** Sometimes the suitcase changes hands on the way. Another airline takes over the flight and sticks on its **own** tag. If nobody wrote down the two numbers together, at the transfer desk, both airlines hold perfect records of different suitcases. That is what happened between the front layer and Lúcia's system. The problem was never on either belt. It was at the desk between them, which belonged to nobody.

# preveja
## Four bets before measuring
Write a number for each one. Then read on.

**A medical records program logs who viewed and who changed a patient's data. What share of the logging tests does it pass?** Jason King and Laurie Williams put four open systems through 30 tests each, with the factory installation. Of the 90 cases that applied, **61 failed** [@king2014, slides 8 and 16]. The best one passed 17 out of 27. The worst passed none out of 23. Health is a sector with its own law on the matter, and what was most often missing was the record of who had **only looked**.

**Companies fix half of their servers in 56 days. How long do they take to reach 90%?** Double sounds reasonable. Platon Kotzias and colleagues looked at 28,000 companies for almost three years, and the answer was **282 days**, five times as long [@kotzias2019]. The first half is what fixes itself. The rest is what has an absent owner, an old system or fear.

**Of every ten open flaws in a company, how many are closed in a month?** About **one**, in a survey of some 300 organisations, and the proportion changed little with size [@cyentia2019, p. 5, 19]. It was commissioned by the company that sells the product behind the data.

**Among 22 organisations in critical infrastructure and government, how many follow every published flaw?** **None**, in the study by Stephanie de Smale and colleagues, not even in summarised form [@desmale2023]. We read the abstract. The text contains an uncomfortable sentence: none of them recalled an incident caused by information it had let go by.

## What the four have in common
Whoever bets high on the first trusts the notice "logging enabled". Whoever bets low on the second imagines a queue that moves at the same pace to the end. Both intuitions treat the **beginning** as a sample of the whole.

Umbu made the same slip with T-01. The team found the five records in a few minutes, and Caetano relaxed. The first one you examine tends to be the easiest to find.

# rodar
## Searching by resemblance has an error rate you can calculate
Somebody linked T-02 to record 881 because amount and time matched. There were two candidates. How many are there usually?

::: teorema How many doubles a transaction has
Transactions of the same amount arrive at random, on average $r$ per search window. The chance of there being **no** other equal record inside the window is $e^{-r}$. Whoever picks a candidate at random is right with probability
$$ \frac{1 - e^{-r}}{r} $$
:::

::: demonstracao
Random arrivals, with mean $r$, follow the Poisson distribution: the chance of $k$ doubles is $e^{-r} r^k / k!$. With $k = 0$ you get the first result. With $k$ doubles there are $k + 1$ candidates, and a random choice is right with chance $1/(k+1)$. The average is
$$ \sum_{k \ge 0} \frac{e^{-r} r^k}{k!\,(k+1)} = \frac{e^{-r}}{r} \sum_{k \ge 0} \frac{r^{k+1}}{(k+1)!} = \frac{e^{-r}}{r}\,(e^{r} - 1) $$
which is $(1 - e^{-r})/r$.
:::

In a busy hour, Umbu receives 4 transactions per second. The clocks of the two systems disagree by up to 3 seconds each way, which gives a window of 6. Round amounts are popular: 5% of payments are for £50. All invented.

```python rodar
from math import exp

PER_SECOND = 4
WINDOW = 6

cases = [
    ("£37.90", 0.0002),
    ("£100", 0.02),
    ("£50", 0.05),
]
print("amount     rivals   no rival   right clue")
for amount, share in cases:
    r = PER_SECOND * share * WINDOW
    alone = exp(-r)
    right = (1 - alone) / r
    print(f"{amount:<9} {r:>7.3f} {alone:>9.0%} {right:>11.0%}")
```

The second column is the average number of doubles. The third, the chance of there being none. The fourth, the chance of choosing correctly.

The odd amount, £37.90, hardly ever has a double. The £50 one has company in seven of every ten searches, and whoever picks is right little more than half of the time. **The clue works precisely for the amounts people use least.** Whoever tests the method with a purchase of £37.90 comes away convinced that it is sound.

The calculation also says what helps and what does not. Setting the clocks right shrinks the window and truly helps: with 1 second instead of 6, the doubles at £50 fall from 1.2 to 0.2. Growing spoils it: twice the customers means twice the doubles. A method that worked last year may have got worse without anyone touching it.

The fragile assumption is that arrivals are random. On payday, transactions come in waves, and the real situation is worse than the table.

::: debate Rebuilding paths by resemblance is a serious subject
Marcos Aguilera and colleagues showed, in 2003, how to find the path of messages in a closed system by watching times alone, without changing a line of the programs [@aguilera2003]. For their purpose it worked well: finding out where delay builds up. The article itself sets the limit. The tools need not be infallible, because they serve to help people investigate [@aguilera2003, p. 4], and they are not meant to verify whether the system behaved correctly [@aguilera2003, p. 2].

Edmundo de Santana, in a master's dissertation at the Federal University of Pernambuco, attacked the same discomfort from another side. Small programs written in many languages are hard to instrument one by one. His proposal puts intermediaries in the conversation and watches the operating system in order to link the messages, without demanding changes in the program [@santana2019]. We read the abstract. It is a close relative of what Umbu's front layer does: **when a system cannot speak, someone beside it takes notes.**
:::

## A gap is one of four defects, and the usual search shows only one
Dora looks up each number drawn and marks what is missing. That direction finds gaps. It does not find a record in the old system that **nobody asked for**. For that, you must also walk the other way.

```sql rodar
create table front(
  tracking text, internal int, amount int);
insert into front values
  ('T-01', 881, 50), ('T-02', 882, 50),
  ('T-03', 883, 70), ('T-04', 883, 90),
  ('T-05', null, 30), ('T-06', 886, 40);
create table oldsys(internal int, amount int);
insert into oldsys values
  (881, 50), (882, 50), (883, 70),
  (885, 65), (886, 400);

select 'no pair' as defect, tracking as place
  from front where internal is null
union all
select 'pair used twice', internal::text
  from front where internal is not null
  group by internal having count(*) > 1
union all
select 'nobody asked', o.internal::text
  from oldsys o left join front f
    on f.internal = o.internal
  where f.internal is null
union all
select 'different amount', f.tracking
  from front f join oldsys o
    on o.internal = f.internal
  where o.amount <> f.amount
order by defect, place;
```

Read it by what each line may mean.

| Defect | The most innocent reading | The one that cannot be ruled out |
|---|---|---|
| **No pair** (T-05) | The front layer went down between calling and writing | A path that does not go through the writing |
| **Pair used twice** (883) | A second attempt after a delay | One transaction hidden behind another |
| **Nobody asked** (885) | An operation done directly in the old system, by authorised people | Money that left without an order |
| **Different amount** (T-04 and T-06) | A fee, or pence in swapped units | An amount altered on the way |

The third row is the one that matters most in a bank, and Dora's draw **cannot** find it. She draws transactions that the app knows. A record with no order is not on the list. The remedy is cheap: draw half of the cases from the start of the path and half from the **end**, and walk backwards.

The Central Bank of Brazil reported, in October 2026, cases in which the problem only came to light after a participant or a user disputed something. In its survey of 1,365 institutions, 58% said they reconcile information to find suspicious operations [@ref2026, p. 89]. These are the institutions' own answers.

## Thirty drawn cases see the day and miss the dawn
In the decision of the first pass, the second round aimed at the small hours and found nine gaps in 30. The next round, with a plain draw, gave 30 out of 30. Both are right. How much of the problem does a plain draw see?

Suppose that 30% of the transactions at dawn lose their pair, and none in the daytime. What varies is the size of dawn.

```python rodar
from math import comb


def find(n, rate, k):
    """chance of finding k or more gaps in n"""
    fewer = sum(comb(n, i) * rate**i * (1 - rate) ** (n - i) for i in range(k))
    return 1 - fewer


BREAKS = 0.3
print("dawn       30 plain  20 plain + 10 its own")
for share in (0.01, 0.04, 0.10):
    plain = find(30, share * BREAKS, 1)
    outside = 1 - find(20, share * BREAKS, 1)
    its = 1 - find(10, BREAKS, 1)
    print(f"{share:>9.0%} {plain:>10.0%} {1 - outside * its:>20.0%}")
print("two or more, with 4%:", f"{find(30, 0.04 * BREAKS, 2):.0%}")
```

The second column is the chance that a plain draw of 30 finds **some** gap. With dawn worth 4% of the traffic, 30%. In seven months out of ten, Dora would write "30 out of 30" with the whole defect still in there. The third column uses the same work, 30 transactions, with 10 of them reserved for dawn. The chance rises to 98%.

```svg alt="Bars of the chance of finding the defect. Plain draw of 30: 9, 30 and 60 per cent, as dawn is worth 1, 4 or 10 per cent. With ten reserved for dawn: 97 to 98 per cent in all three cases" legenda="Blue: 30 drawn from the whole pile. Green: 20 from the pile and 10 from dawn. The work is the same. What changed was deciding, beforehand, where the rare lives."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">chance of finding the defect</text><path d="M30 220H385" stroke="#a9b7c6" stroke-width="2"/><rect x="52" y="205.6" width="38" height="14.4" rx="4" fill="#6aaeff"/><text x="71" y="197.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9%</text><rect x="98" y="64.79999999999998" width="38" height="155.20000000000002" rx="4" fill="#34d399"/><text x="117" y="56.79999999999998" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">97%</text><text x="94" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">1%</text><rect x="168" y="172.0" width="38" height="48.0" rx="4" fill="#6aaeff"/><text x="187" y="164.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">30%</text><rect x="214" y="63.19999999999999" width="38" height="156.8" rx="4" fill="#34d399"/><text x="233" y="55.19999999999999" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">98%</text><text x="210" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">4%</text><rect x="284" y="124.0" width="38" height="96.0" rx="4" fill="#6aaeff"/><text x="303" y="116.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">60%</text><rect x="330" y="63.19999999999999" width="38" height="156.8" rx="4" fill="#34d399"/><text x="349" y="55.19999999999999" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">98%</text><text x="326" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">10%</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">share of the traffic at dawn</text><circle cx="38" cy="290" r="7" fill="#6aaeff"/><text x="52" y="295" font-size="15" fill="#6aaeff" text-anchor="start">30 plain</text><circle cx="172" cy="290" r="7" fill="#34d399"/><text x="186" y="295" font-size="15" fill="#34d399" text-anchor="start">20 plain + 10 reserved</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M187 172V62"/></circle></svg>
```

The last line of the output says something about the case. Finding **two** gaps in a plain draw, with these proportions, happens 5% of the time. Umbu was lucky. When a weak test finds something, that is a reason to look further, and not to work out a percentage.

The price of reserving is that the sample stops being a portrait of the whole. Nine gaps in 30, at dawn, do not mean that 30% of the trails fail. Report the two parts separately, each with its own total. The rule we propose: **draw to measure and reserve to find**, and never add the two numbers.

Which groups should be reserved? The rare and different ones: refunds, high amounts, a customer's first transaction, the turn of the month, the hour when something restarts. Ask whoever operates it. Lúcia knew about the restart at 2 am. Nobody had asked her.

## The pair not written today cannot be written tomorrow
How long does the dawn defect live before someone notices it? If each monthly round finds it with chance $p$, the average number of rounds until it is found is $1/p$. At 30%, that is 3.3 months. At 98%, one month, near enough.

The difference carries weight, because the loss does not come back. The front layer only knows both numbers at the instant of the call. Afterwards, searching by resemblance is all that remains. With 3,600 transactions with no pair each month, the plain draw lets by, on average, some 12,000 before the first sign. Those are 12,000 stories nobody will be able to tell with certainty, and which the rule orders you to be able to tell.

This turns the question into "why wait for the draw?". The **no pair** line in the query above can run every morning, over all the transactions, at no noticeable cost. It would have shown the dawn on the first day. The draw is still needed for what the machine does not see: the record that exists and is illegible, the wrong time, the step missing from the expected path itself. **Count by program everything that can be counted, and save the draw for what requires a person looking.** Whoever uses the draw for both spends Dora on the machine's work.

## Two people, the same sample, and almost the same result
We called the test repeatable. That can be checked. Dora and a colleague examine the same 30 transactions without talking. Each marks three gaps. They agree on two. Dora marked one that the colleague found complete, and he marked another that she accepted.

They agreed on 28 out of 30, or 93%. It looks excellent. Only, two people who marked three gaps **at random** would also agree a great deal, because almost everything is complete. The chance of both saying "gap" would be $0.1 \times 0.1$, and of both saying "complete", $0.9 \times 0.9$. The sum is 82%.

What matters is how far agreement went beyond chance, over how far it could go:
$$ \frac{0.933 - 0.82}{1 - 0.82} \approx 0.63 $$

This measure is called **kappa**. One is perfect agreement, and zero is chance. At 0.63, the test still depends on who does it. **When the defect is rare, the percentage of agreement flatters any pair.**

The value of the sum lies in the conversation it opens. Why did the two disagree? In T-114, the front layer's record existed with the wrong time. Dora did not accept it; the colleague did. The definition did not say what to do with a wrong time. They added a line, "a time outside the possible order counts as a gap", and repeated the exercise with another 30. Do this once, at the start, and again when the person changes.

## The age of the fixed flaws lies by omission
The security team shows a good number: "half of the fixed flaws took up to 10 days". It is correct. And the ones that were not fixed?

::: teorema Looking only at the closed ones shortens the time
Let $T$ be the time to fix a flaw and $C$ the time for which it was observed, unrelated to each other. Only flaws with $T \le C$ enter the count. Then, for every deadline $t$,
$$ \Pr[T \le t \mid T \le C] \;\ge\; \Pr[T \le t] $$
The share "solved within $t$" never looks smaller than it is, and the median never looks larger.
:::

::: demonstracao
Fix $C = c$ and call $F$ the function $F(x) = \Pr[T \le x]$. The two events, $T \le t$ and $T \le c$, hold together when $T \le \min(t, c)$, with chance $\min(F(t), F(c))$. Since $F(t)$ and $F(c)$ lie between 0 and 1, that minimum is at least the product $F(t)F(c)$. Taking the average over $C$, $\Pr[T \le t,\ T \le C] \ge \Pr[T \le t]\,\Pr[T \le C]$. Divide by $\Pr[T \le C]$.
:::

The repair comes from medicine, which has the same problem with patients still in treatment. Instead of throwing away whoever has not finished, count each case **for as long as it was under observation**. On each day when something was fixed, ask: of those still open, what share closed today?

```python rodar
from statistics import median

# (days, fixed?)
flaws = [
    (3, 1),
    (5, 1),
    (8, 1),
    (12, 1),
    (20, 1),
    (35, 1),
    (10, 0),
    (30, 0),
    (60, 0),
    (75, 0),
    (90, 0),
    (120, 0),
]


def survival(data):
    alive, out = 1.0, []
    for day in sorted({d for d, end in data if end}):
        at_risk = sum(d >= day for d, _ in data)
        end = sum(d == day and f for d, f in data)
        alive *= 1 - end / at_risk
        out.append((day, alive))
    return out


closed = [d for d, end in flaws if end]
print("median of the fixed ones:", median(closed), "days")
for day, alive in survival(flaws):
    print(f"still open on day {day:>2}: {alive:.0%}")
trimmed = [f for f in flaws if f[1]]
print("if the open ones leave the list:", f"{survival(trimmed)[2][1]:.0%} on day 8")
```

These are twelve invented flaws, six fixed and six open. The median of the fixed ones is 10 days. With the open ones in the count, the share still open only falls below half on day **35**. The last line repeats the calculation after erasing the open ones: half are gone by day 8. **The same team, in the same month, takes 8, 10 or 35 days, depending on who is on the list.**

```svg alt="Two descending staircases. The one with all the flaws crosses half on day 35; the one that ignores the open ones crosses on day 8" legenda="Bottom axis: days. Height: share still open. The green staircase uses all twelve flaws; the red one, only the six that were fixed. The dashed line is half."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">share still open</text><path d="M50 46V230H385" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 140H385" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="44" y="55" font-size="14" fill="#a9b7c6" text-anchor="end">100%</text><text x="44" y="145" font-size="14" fill="#facc15" text-anchor="end">50%</text><path d="M50 50H74V80.0H90V110.0H114V140.0H146V170.0H210V200.0H330V230.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M50 50H74V65.0H90V80.0H114V95.0H146V111.9H210V128.8H330V149.0H378" fill="none" stroke="#34d399" stroke-width="3.5"/><text x="240" y="88" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">all twelve</text><text x="222" y="172" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">only the fixed</text><circle cx="114" cy="140" r="6" fill="#fb8b8b"/><circle cx="330" cy="140" r="6" fill="#34d399"/><text x="114" y="252" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">day 8</text><text x="330" y="252" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">day 35</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 50H74V65.0H90V80.0H114V95.0H146V111.9H210V128.8H330V149.0H378"/></circle></svg>
```

Look for this detail in other people's numbers. In the study by Kotzias, the patching time for desktop programs **excludes** machines that never patched, and the text says so clearly [@kotzias2019]. Among the servers, 1.5 million, in 11,905 companies, received no update at all during the period [@kotzias2019]. The Cyentia report uses the method that includes the open ones, and arrived at a median life of 100 days [@cyentia2019, p. 7].

## Closing one in ten keeps a stock of nine months
Is someone who closes 10% of open flaws each month getting better or worse? It depends on how many arrive, and the point at which the queue settles has a formula.

::: teorema The stock at which the queue stops growing
Each month $E$ new flaws arrive and the team closes a fraction $f$ of everything open, including the new arrivals. The stock tends to
$$ S = E\,\frac{1-f}{f} $$
whatever the starting point.
:::

::: demonstracao
If $S_n$ are open at the end of month $n$, at the end of the next there are $S_{n+1} = (1-f)(S_n + E)$. The fixed point solves $S = (1-f)(S + E)$, that is, $fS = (1-f)E$. The distance to it shrinks each month: $S_{n+1} - S = (1-f)(S_n - S)$. Since $0 < 1-f < 1$, it goes to zero.
:::

| Fraction closed per month | Stock that remains | In words |
|---|---|---|
| 10% | $9E$ | Nine months of arrivals |
| 25% | $3E$ | Three months |
| 50% | $E$ | One month |

The 10% fraction is the survey's, and 25% is close to that of its best performers [@cyentia2019, p. 19-20]. Notice what the formula does not contain: **heroic effort**. A blitz knocks the stock down and does not change $f$. Months later, the queue is back at almost the same size. Only the two letters move the result: fewer arrivals, with fewer programs and versions to look after, or a larger share closed, with automatic patching and a frequent window.

And the formula warns about the promise. With a permanent stock, "timely correction of everything" is not on the table. What is on the table is **choosing what stays**, and saying so. The next part deals with the choice.

# linhas
## The tracking number's sheet fits in eight lines
Umbu's decision was to create the number at the entrance and keep the pair in the front layer. A decision like that breaks on the details nobody wrote down. This is the sheet, with fictional content.

| Field | What was written | The mistake it avoids |
|---|---|---|
| Where it is born | On the server that receives the request, before any rule | The app makes up a number, and two phones make up the same one |
| What it looks like | Drawn at random, long, with no date, account or name | The number becomes personal data and cannot appear anywhere |
| Who copies it | Every program, to the next one and to its own log | A step keeps it and does not pass it on |
| Who translates | The front layer writes the pair **before** calling the old system and confirms afterwards | The call works, the writing fails, and a record with no order is born |
| New attempt | Same tracking number, with a counter beside it | Two attempts turn into two transactions |
| Time | One single reference, in UTC, with the time zone written | "2 am" means three different times |
| If it is missing | It does not invent. It writes "no number" and warns | The gap is given a false number and vanishes |
| Owner | Caetano. Stand-in: Lúcia | The table is orphaned the day he changes teams |

The fourth row settles a case that goes unnoticed. Writing **after** the call leaves a crack: if the front layer goes down in between, the money moved and the pair does not exist. Writing before leaves the opposite crack, a pair with no transaction. The second is harmless and is found by the backwards test. When you cannot close both cracks, choose the one you can see. The general problem has its own lesson, [aula:duplaescrita].

The sixth row has support. The NIST guide on logs gives an example of clocks that disagree: the log suggests that A came 45 seconds before B, when in truth A came two minutes after it [@kent2006, p. 2-9]. The Security Manual of Brazil's financial system, in its volume on Pix, the instant payment scheme, orders date and time to be recorded in UTC [@manualseg2026, p. 41]. A bank with two ends in different time zones, or one that has been through a clock change, discovers this on the worst day.

## How long to keep it depends on what the line proves
The rule asks for a period by type of processing and leaves the number to the house [@cmn4893, art. 3, § 7, II]. Other texts bring numbers. We built the table from what we read on 30 December 2026.

| What is kept | Written period | Where it is |
|---|---|---|
| Records of the operations a customer made | At least 10 years, from the first day of the following year | [@circ3978, art. 67, III] |
| Messages exchanged with the Pix channel, with the signature | 10 years | [@manualseg2026, p. 41] |
| Lookups in the directory of Pix keys | 2 years | [@manualseg2026, p. 42] |
| Results of an intrusion test and the plan of correction | 5 years, from the date of the test | [@cmn4893, art. 23, X] |
| Data and records of the monitoring and control mechanisms | 5 years, from the start of the mechanism | [@cmn4893, art. 23, VIII] |
| The internal trail between the front layer and the old system | **No number** | The house decides |

```svg alt="Bars of retention periods: operations and Pix messages, 10 years; intrusion test, 5; key lookup, 2; internal trail, with a question mark" legenda="Each bar is a period written in a rule. The last one, dashed, is the one the house has to set. The pair between the two numbers must last as long as the longest bar it connects."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">how long to keep it</text><text x="20" y="60" font-size="15" fill="#e6edf3" text-anchor="start">client operations</text><rect x="20" y="68" width="280" height="18" rx="5" fill="#6aaeff"/><text x="308" y="83" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">10 years</text><text x="20" y="114" font-size="15" fill="#e6edf3" text-anchor="start">Pix messages</text><rect x="20" y="122" width="280" height="18" rx="5" fill="#6aaeff"/><text x="308" y="137" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">10 years</text><text x="20" y="168" font-size="15" fill="#e6edf3" text-anchor="start">intrusion test</text><rect x="20" y="176" width="140" height="18" rx="5" fill="#c084fc"/><text x="168" y="191" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">5 years</text><text x="20" y="222" font-size="15" fill="#e6edf3" text-anchor="start">Pix key lookup</text><rect x="20" y="230" width="56" height="18" rx="5" fill="#34d399"/><text x="84" y="245" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2 years</text><text x="20" y="276" font-size="15" fill="#e6edf3" text-anchor="start">front layer and old system pair</text><rect x="20" y="284" width="280" height="20" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="312" y="300" font-size="20" fill="#facc15" text-anchor="start" font-weight="700">?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M26 294H294"/></circle></svg>
```

The last row is Umbu's gap, and its answer comes from the others. **The pair is worth keeping for as long as what it links.** What use is keeping the operation for ten years and deleting after two the only table that says which record in the old system corresponds to it? The same reasoning catches certificates: the manual orders those already deactivated to be kept, so that old signatures can be checked, and forbids keeping private keys for history [@manualseg2026, p. 41].

There is a limit on the other side. Brazil's data protection law orders data to be deleted at the end of processing, and allows keeping it to meet a legal or regulatory duty [@lgpd2018, art. 16, I]. "We may need it one day" is not on the list. Each line with a person's name has to point to the duty that sustains it, and whatever is left over has a date to go. The house's lawyer confirms the list, because this one is not complete.

One case is missing from the table. The NIST guide separates **retaining** from **preserving**: to retain is to keep by routine, and to preserve is to hold on to logs that would be discarded, because they matter to an investigation [@kent2006, p. 3-3]. The program that deletes what has expired does not know that an investigation exists. Somebody has to be able to say "stop deleting this", and somebody else has to be able to do it in under an hour. Test both. In many houses the order exists and the button does not.

::: limite Who these periods apply to
Resolution 4.893 does not reach every institution; payment institutions and others follow BCB Resolution 85. The Pix volume applies to those who take part in Pix. Circular 3.978 deals with preventing money laundering. Check your own list, and the wording in force on the day.
:::

## One of the steps lives in another company
Umbu's path has five systems, and the messages one belongs to a supplier. Its log stays with the supplier. The trail is Umbu's, and a fifth of it depends on a contract.

Make the supplier the same request Dora made of the front layer. Send three tracking numbers, on any day, and measure: how long the records take to arrive, in what format, with what time. The first answer tends to teach more than the contract. "We only keep 30 days" turns up there. "That needs a paid ticket" does too.

Three sentences in the contract decide whether the test works on the bad day: how long they keep it, how fast they hand it over and **what happens to the logs when the contract ends**. In the Central Bank's survey, 56% of institutions said they periodically follow whether the service meets what was agreed, and 47%, that they have procedures for ending the relationship [@ref2026, p. 86]. The wording of the clauses belongs to [aula:contratonuvem]. Here the point is shorter: a step of the trail you have never asked to see is not yet a step. It is an assumption with a company's name on it.

## Five items, five questions that do not replace one another
§ 8 lists five things, and haste folds them all into "the scan" [@cmn4893, art. 3, § 8].

| Item | What it asks | The question | What it does not answer |
|---|---|---|---|
| I | Periodic tests and analyses of the systems | Does this program have a known flaw? | Whether there are programs nobody listed |
| II | Scans for **devices improperly connected** to the network | Is something plugged in here that is not ours? | Whether ours are patched |
| III | Analysis of the technology resources | Is the whole weak at some point? | Whether someone can exploit that |
| IV | Intrusion test | Can a person get in? How far? | Everything she did not try |
| V | Timely correction | What did we do with the answers? | Whether the questions were good |

Item II is the one that disappears most often. It is not about program versions. It speaks of a device plugged in without permission that can talk to the outside: a router somebody brought to improve the signal in the room, a supplier's computer forgotten in a socket. The tool that looks for vulnerable versions walks past it in silence, because it is not on the list of machines to examine.

The repeatable test for this item has four steps. Ask for the list of authorised devices. Ask **another** source for the list of devices seen on the network. Compare in both directions. And, on a day agreed with security, plug in a test device and measure how long it takes for somebody to ring. The measure fits in one line: "strange device noticed in 3 hours and 10 minutes".

## 93% on time, out of which list?
A team reports: "93% of critical flaws fixed on time". The sentence has three hidden denominators, one inside the other.

Suppose there are 1,000 servers switched on. The equipment list knows 850. The scan manages to get into 680 of them; the others it sees only from outside, because the reading password has expired. The flaws counted are those found on these 680. Fixing 93% **of what was seen** says something about 68% of the house. Of the other 320 servers, nobody knows whether they are well. The numbers are invented.

The defect is of the same kind as Dora's draw, which started from the app. So is the remedy: three columns, side by side, in every report.

| Column | In the sum above | Who improves it |
|---|---|---|
| How many exist, by an independent source | 1,000, by the network | Infrastructure |
| How many were examined from inside | 680 | Security |
| Of what was found, how much was fixed on time | 93% | Whoever looks after each system |

The first two columns hardly ever have an owner, and so they are left out. Notice too who is rewarded without them. The team that renews the reading password and starts examining 900 servers sees the number of flaws **rise**. If the dashboard shows only flaws, taking better care looks like getting worse.

## When the patch cannot be applied
Lúcia's system runs on a program its maker no longer supports. There is no fix to install. What does "timely" mean?

There are four honest answers, and "we accept the risk" is the last.

1. **Take it out of the way.** Switch off the vulnerable function, if nobody uses it. Ask first: half of the old functions have a user who only appears at the end of the month.
2. **Put someone in front.** A layer that lets through only what the house knows. The front layer already exists and can take on this role.
3. **Watch closely.** A specific warning for that flaw's signal, with someone at the other end at 3 am.
4. **Accept it, in writing, with an end.** Whoever accepts must have authority over the possible loss, and the review date arrives in the diary by itself.

The first three reduce the chance or the damage, and none of them fixes anything. The record should say so in those words, so that the line does not turn green. The fifth answer is to retire the system, and the sum of how far a retirement date slips is in [aula:cmn5274].

## The number of days belongs to the house, and the trade behind it has been measured
Umbu chose 7, 30 and 90 days, with 7 for whatever is already exploited. Where can numbers like these come from?

Jay Jacobs and colleagues gathered some 76,000 flaws published between 2009 and 2018 and marked those that had really been exploited: 5.5% [@jacobs2020, p. 7]. Then they tested rules. Each rule has two scores. **Coverage**: of the exploited ones, how many the rule ordered to be fixed. **Efficiency**: of those it ordered to be fixed, how many were exploited.

| Rule | Orders to be fixed | Coverage | Efficiency |
|---|---|---|---|
| Severity score of 9 or more | 11,477 | 48.7% | 17.8% |
| 7 or more | 34,530 | 74.3% | 9.0% |
| 4 or more | 71,908 | 98.5% | 5.7% |
| The study's statistical model | 11,153 | 50.2% | 18.8% |

Read the first and second rows together. Tripling the work takes coverage from half to three quarters. The third row is almost "fix everything", and its efficiency is almost that of chance. And the first row leaves **half of the exploited ones out**, among them the medium ones, like Umbu's V-2.

The study's model beat the score rule by little, and the authors write that the differences are not dramatic [@jacobs2020, p. 7]. Its greater use is another: giving names to the two halves of an old quarrel. Whoever asks "fix everything" is speaking of coverage. Whoever asks "stop sending me rubbish" is speaking of efficiency. Both are right, and the chosen rule says how much of each the house has bought.

::: limite What "exploited" means there
These are signals gathered by security companies, and an attack nobody saw counts as none. The study separates the general threat from the risk to a specific company [@jacobs2020, p. 5]. And one of the partners sold flaw prioritisation.
:::

The United States government moved in this direction in June 2026. The directive that governs federal agencies now orders fixes by four factors: how exposed the equipment is, whether the flaw is already exploited, whether exploitation can be automatic, and the size of the damage. In certain cases it also orders a check on **whether someone got in before the patch** [@cisa2604]. We read the official announcement, because the directive's own page refused automatic reading. It applies to American agencies, and the idea in the last item suits any house: fixing closes the door and does not say who has already gone through.

To write your own deadline, four lines are enough for a discussion: **the number, its reason, who may accept a delay and until when**. "7 days because our channel is on the internet and the team can publish twice a week" can be defended. "7 days because it is the market standard" invites the question: which market?

# quebre
## The trail that did not watch those who could do anything
The Horizon system, used in British post offices, appears in [aula:conflitonumero] from the side of the people accused. Here the interest is a technical part of the 2019 judgment, because it describes a trail with a gap in the most expensive place.

The supplier kept a support team with access to the branches' data. The internal rule was good. Support staff would have permission to read. A greater power, with a name of its own, would only be lent for a short time, with security's authorisation, in an emergency. A note from 2011, by the supplier itself, said that it was a security breach if any writing to the database was not audited, and that each use of the greater power should have the session logs attached [@batesapp2019, § 421-422].

In practice, until 2012, **the whole team** had the greater power, all the time [@batesapp2019, § 419, 423]. The experts on both sides agreed that these people could do whatever they wanted in the system [@batesapp2019, § 423]. And the internal ticket that dealt with the correction carried the sentence: the customer is not aware of this problem or change [@batesapp2019, § 420].

Three things follow for your trail.

**The rule of logging existed, and was carried out by the people it was meant to watch.** Attaching the session log depended on whoever had used the session.

**The deviation was described precisely and kept in a ticket.** The customer, who needed to know, was not told. A finding about a trail has an addressee, or it is a diary.

**The right question is not "do you have a trail?".** It is: *does the action of the most powerful person here leave a mark somewhere she cannot reach?* Ask to see yesterday's.

::: limite What this reading does not prove
We read the technical appendix to the judgment, in paragraphs 419 to 423, and not the case files. The judge concludes that the wide permissions harmed the system's robustness. He does not state, there, how many times they were used to alter accounts; he criticises the supplier for not having investigated it [@batesapp2019, § 423].
:::

## Looking is also an event
Go back to the four record systems of King and Williams. The reasons for the failures are instructive [@king2014, slides 9 to 14].

One of the systems recorded changes and, by default, did not record **lookups**. Another recorded a change as if it were an addition. A third recorded the access without saying whether the person created, changed or deleted. None of the four noted when somebody opened **the log itself**. And switching on what was missing brought the opposite defect: opening one patient's summary generated 80 lines in two seconds.

The mistake behind this is common. The team logs what the **program** does, because that is what it sees. The trail has to log what the **person** did. "Eighty queries to the database" and "Marta opened Rui's file" are the same instant. Only the second sentence answers a complaint.

The pair's recommendation is to test from outside, without looking at the code: perform the action as a user and then look for the line [@king2014, slide 15]. It is Dora's test, applied before the system goes live. These are studies from 2012 to 2014, with four programs in their factory installation. Today's versions may be better, and the method is still useful.

Be careful with what goes into the line. One of the systems recorded the whole command, with the name of the patient's allergy inside it [@king2014, slide 13]. **A trail that copies the protected data becomes the second place it can leak from**, usually with a weaker lock than the first.

## A perfect trail of a fraudulent transaction
The Central Bank of Brazil counted 99 cyber incidents up to September 2026, against 76 in the whole of 2025; 68 of the 99 were fraud [@ref2026, p. 85]. The report itself warns that part of the rise comes from seeing better.

The detail that matters to the trail is two pages on. In several cases, the operations were sent by accounts, certificates or services that were **previously authorised**, with the look of legitimate transactions, and this made it hard to notice in time [@ref2026, p. 87]. Imagine Dora drawing one of them. Five records out of five. The number matches, the amount matches, the time matches. A complete trail.

The trail answers *what happened and where it went*. It does not answer *who wanted it*. The difference changes what gets recorded. Beside the tracking number, Umbu began to keep four fields at each entry step: the account that asked, the certificate or key that signed, the address of origin and the rule that authorised. With them, the next question has an answer in minutes: "which other transactions came in with this same certificate, from this same origin, in the small hours of today?".

This is the link the rule makes in another paragraph, when it asks that monitoring the use of certificates include the traceability mechanisms [@cmn4893, art. 3, § 12, I]. A gap in the trail stops you telling the story. A trail with no authorship tells the wrong story in full detail.

## The patch was ready, and the meeting was not
Why does an available fix take so long? The first answer that comes to mind is carelessness. Nesara Dissanayake and colleagues followed two Australian organisations for more than a year, a public health agency and the company that patched its 1,500 servers. They sat in on 66 meetings and read the task tracker [@dissanayake2022, p. 5-8].

Of the 232 closed tasks, 132 were late, or 57% [@dissanayake2022, p. 8]. The most frequent cause was **coordination**, with 24.9% of occurrences [@dissanayake2022, p. 12]: one party's task depends on another party's answer. More than half of the delays fell at the moment of installing, and not of finding.

It is a single case, two partners, one sector. Its design shows what a statistic of days conceals. If the delay lives in the calendar between teams, **buying a better scan lengthens the queue and not the flow**. The sum about the stock, in "Watch it unfold", says the same thing with one letter: $E$ rose, and $f$ stayed as it was.

## The small hours left the denominator
Dora finishes the extra round on Thursday. Nine gaps in 30, all between 2 and 3 am. At Umbu's volume, that is about 3,600 transactions with no pair each month, out of 300,000. The committee meets on Monday. The target written at the start of the year is "95% of trails complete", and it counts in the appraisal of four people.

Marisa runs operations. She rings on Friday.

"Two to three is the maintenance window. It always has been. If the system is restarting, a transaction at that hour isn't normal processing. Take it out of scope, put it in the footnote, and we show 28 out of 28."

Before answering, it is worth hearing what is right in that. The window does exist. Dawn is 4% of the traffic. Fixing it takes two months of Caetano's and Lúcia's time, the same two months that were promised to a project the board is following. And Marisa has already seen a bad number, with no context, turn into the dismissal of someone who was not to blame.

Caetano, copied in, feels relief, and a discomfort that takes a while to become a sentence: the payroll of three companies comes in at 2.10 am. "Maintenance window" is the name the team gives that hour. For the people being paid, it is the hour of their wages.

Lúcia writes only this: "The restart is at 2 because in 2016 I was asked not to get in anyone's way. I can change it. Nobody ever asked me."

### Three ways of counting the same dawn
**Inside the count.** Dora reports 28 out of 30 in the plain draw and 21 out of 30 at dawn. It is the most faithful portrait. The target may be missed, and Marisa will hear the question in front of the board, without having had a week to think about it.

**In the footnote.** 28 out of 28, with a note in small print. Nobody lied. Next year the footnote goes, because footnotes go, and dawn stops existing for the test.

**Outside the count, with a name.** The exclusion becomes a row in the table: what left, why, how many transactions, who authorised it, until when. This is what Dora proposes. It costs her Marisa's goodwill for a few weeks, and leaves the 3,600 cases open for another month.

Marisa refuses the first version of the row, which carried her name. She accepts the second, with the post and the date: "excluded until 28 February, by decision of the operations directorate; reason: restart at 2 am; effect: 3,600 transactions a month with no pair; proposal under study: move the restart". The target appears as met **with** the row underneath. In the meeting, the board's first question is about the row.

Lúcia moves the restart to 4 am the following week. It takes an afternoon. It does not solve everything: there are 200 transactions a month at 4 am, and their pair is still missing. The row shrinks and stays in the table.

### What research says about leaving cases out
The English health system pays practices for targets and allows patients to be **excluded** from the count, with a recorded reason. It exists for a good purpose: not to punish the practice because someone refused treatment. Tim Doran and colleagues examined 8,229 practices in the year 2008 to 2009. The median exclusion was low, 2.7%. The most frequent reason was logistical, at 40.6%, and the person's refusal came next, at 30.1% [@doran2012, abstract].

The finding that serves Dora is on another line. Practices that had not reached the maximum on an indicator excluded more the following year, with a rate 2.3 points above the others. It was the weightiest factor among those examined [@doran2012]. The authors do not accuse. They say that this raises the possibility of gaming, and that there are honest explanations, such as becoming better at identifying who should be left out [@doran2012].

The lesson is not to forbid exclusion. It is that **excluding must leave a deeper mark than including**: reason, quantity, author, expiry. Without the four, nobody can tell a fair exclusion from a convenient one, not even the person who made it.

Carrying this from practices to a finance company is our own step.

::: debate One step up
**As a principal**, Dora would see that the quarrel was born months earlier, when someone wrote "95% of trails" without saying *of which*. She would ask for every target to come with its denominator in the same sentence, and with a list of exclusions that expires. And she would have sought out Marisa on Thursday, before the committee, with the question "what do I need to know about 2 am?".

**Whoever leads** reads something else. The target was in the appraisal of four people, and one of them had the power to define what counted. A board that demands percentages teaches people to choose the denominator. And Lúcia had known the cause for ten years. A director who wants the cheap answer asks, aloud and without punishment: "which old rule do we obey without knowing why?".
:::

## The mark that protects also shows the person
The complete trail of a payment is, from another angle, somebody's day: where they shopped, what time they woke, who they sent money to. It is also the day of whoever works there: how many files Marta opened, how long she spent on each.

A trail created to find gaps slides into measuring people without anyone deciding so. Three brakes help. Write down **what** the trail is for, and treat another use as a new request. Give access to the trail by transaction number, and not by a person's name, to those who only investigate failures. And log who consulted the trail, which is the access the four record systems forgot.

If someone asks for the trail in order to appraise a team, the way is to talk to legal, to people management and to the team itself, **before** the first lookup.

## When this test is not the next step
- **With no written expected path.** Drawing before listing the steps measures the memory of whoever searches.
- **In the middle of an incident.** What counts then is preserving and deciding, as in [aula:crisecyber].
- **When it is a single transaction already in dispute.** That is the investigation of a case, with legal, and not a test of a control.
- **To compare teams.** The old system always loses, and Lúcia learns to say less.

# agora
## Half a morning for the first test
You need two people, one list and no new tool.

1. **Choose one type of transaction.** Only one. The most common, and not the most important.
2. **Write the expected path** with whoever operates each step. Ask where it starts and where it ends. Note who disagreed.
3. **Ask where the rare lives.** Restart, refund, turn of the month, operation done by hand. Reserve a third of the sample for two of these places.
4. **Draw in front of somebody**, from a complete list. Half from the start of the path, half from the end.
5. **Time** each search. "We found it in four hours" is a finding, even if the trail is complete.
6. **Report three separate numbers**: the plain draw, the reserved ones and what was left out, with reason and expiry.
7. **Open an item with an owner** for each gap, and book the next round before leaving the room.

Step 5 tends to surprise. A trail that exists and takes two days to assemble is no help to whoever is on the telephone with the customer.

::: exemplo Umbu's sheet, after the second round
"**Transaction:** transfer leaving the account. **Expected path:** version 3, signed by Caetano and Lúcia. **Plain draw:** 28 out of 30. **Reserved, 2 to 3 am:** 21 out of 30. **Backwards:** 10 out of 10. **Left out:** nothing. **Median time to assemble a trail:** 9 minutes; the worst, 52. **Open:** write the pair before the call, Caetano, 31 January. **Next:** 26 January, drawn by Dora."
:::

## Exercises
::: exercicio 1. Which of the three kinds of tracing?
For each request, say whether it calls for performance tracing, an audit trail or the history of the change. (a) "Why did payments become slow at 6 pm?" (b) "Who changed the fee rule, and at whose request?" (c) "The customer says he did not make this transfer." (d) "What fraction of transfers goes through more than one attempt?"
:::
::: solucao
(a) Performance; a sample will do. (b) History of the change. (c) Audit trail; the specific transaction has to be there. (d) Either of the first two can answer. A sample gives the fraction, with a margin of error. The trail gives the exact number and costs more to query. Whoever answered "trail" to everything is paying years of storage for a question of weeks.
:::

::: exercicio 2. Twice the customers
Umbu doubles its traffic and, in the same month, sets the clocks right: the search window falls from 6 to 2 seconds. For payments of £50, 5% of the total, how many doubles are there on average, before and after? Did searching by resemblance get better?
:::
::: solucao
Before: $4 \times 0.05 \times 6 = 1.2$. After: $8 \times 0.05 \times 2 = 0.8$. It got better, and the chance of having no double went from 30% to $e^{-0.8} \approx 45\%$. More than half of the searches still meet company. The method goes on serving as a clue. A complete answer notes that the gain came from the clock and that growth has already eaten part of it.
:::

::: exercicio 3. The average that improved
In November, the median of fixed flaws was 25 days. In December, 9 days. The team celebrates. Write two different stories compatible with the numbers, one good and one bad, and the question that separates them.
:::
::: solucao
Good: automatic patching arrived, and everything began to move faster. Bad: in December the team only touched the new and quick flaws, and the old ones stood still; the median of the fixed ones fell **because** the difficult left the count. The question: *how many were open at the end of each month, and how old are they?* An extra point for anyone who asks for the staircase in "Watch it unfold", with the open ones inside.
:::

::: exercicio 4. The house's stock
Forty flaws arrive each month and the team closes 20% of the open ones. (a) At what stock does the queue settle? (b) A blitz closes 100 over a weekend. Where will the queue be a year later? (c) Retiring a system cuts arrivals to 30. And now?
:::
::: solucao
(a) $40 \times 0.8 / 0.2 = 160$. (b) In the same place, almost: the distance to 160 shrinks by $0.8$ each month, and $0.8^{12} \approx 0.07$. Of the 100 closed, the advantage that remains is 7. (c) $30 \times 4 = 120$, and it stays there. Switching off a system yielded 40 fewer flaws, for good; the blitz yielded 7, after a year. The blitz may still be worth it, if the 100 are the most dangerous. The formula counts flaws, and not danger.
:::

::: exercicio 5. Answer Marisa
Write Dora's answer to Friday's call, in up to six lines, to be spoken on the telephone. Then swap with someone and mark it with the ruler, from 0 to 5.
:::
::: solucao
One point for each item: (1) it acknowledges something true in what Marisa says, with the fact, and not with praise; (2) it says what is at stake at dawn, in the language of those affected; (3) it refuses the footnote with a reason; (4) it offers the exclusion with author, quantity and expiry; (5) it asks something that Marisa knows and Dora does not.

An answer worth 5: "You're right that the window exists, and that nobody set people aside for it. At 2.10 am the payroll of three companies comes in; if a wage vanished there, today I couldn't say where it stopped. I won't sign a footnote, because next year it disappears. I can put it outside the target, in a row with the directorate, the 3,600 cases and 28 February. What has the board already heard about this window?"

Whoever accuses ("you want to hide it") loses a point, and so does whoever gives way without stating the price.
:::

::: exercicio 6. Until when should the pair be kept?
Umbu's table of pairs links ordinary transfers, Pix transfers and balance lookups. Someone proposes deleting everything more than five years old, "because the resolution speaks of five". Answer in one paragraph, with the period you would propose for each type.
:::
::: solucao
The resolution's five years are for other documents, such as the result of the intrusion test. For trails, it orders the period to be set according to the type of processing. A transfer is an operation, with a record kept for at least ten years from the following year; the pair goes with it. In Pix, the messages with the channel also have ten years. A balance lookup moves no money: we found no written number, and a short period, decided with legal and with the reason noted, protects the person better. A strong answer remembers to leave out of the clean-up whatever is under investigation.
:::

## A qualifying case: three reports about the same month
Cooperativa Mandacaru, a fictional credit cooperative, receives three reports on the same morning.

**Internal audit.** "We drew 40 transactions from the app. 40 complete trails."

**Customer service.** "Eleven customers complained of a debit they do not recognise. In seven, we found the transaction in the old system and **no** tracking number."

**Security.** "93% of critical flaws fixed within the 7-day limit. Three remain open, all on the server that connects the cooperative to the old system, for 210 days. Accepted as a risk in May."

The director asks: "Audit says everything is fine. What is wrong with the other two?"

1. Can all three be true at the same time? Show how.
2. What test do you run today, before any meeting?
3. Should the 93% change? How?
4. What do you tell the director in one minute?
5. Which decision is not yours?

::: solucao
**(1)** They can. Audit drew from the app; a transaction born in the old system never enters the draw. The seven cases are of the kind "nobody asked". Security's finding says where someone **could** have got in; it does not prove that they did.

**(2)** The backwards test, now: take the old system's records for one day and look for the pair of each. If there are thousands with no pair, there is probably a legitimate path nobody listed, such as a fee or an adjustment. If there are seven, the hypothesis of fraud rises. Before that, **preserve** the server's logs.

**(3)** The 93% is right for what it measures. What is missing, on the same line: three open for 210 days, at the most exposed point, accepted in May. Ask whether the acceptance had an end date and whether whoever accepted knew of the complaints. An acceptance given without a fact that exists today has to be redone.

**(4)** "All three are right and look in different directions. Money is leaving with no recorded order in at least seven cases, and there is an old flaw on the way. I do not yet know whether one caused the other. In four hours I will tell you how many cases there are. Until then, I recommend treating this as an incident."

**(5)** Declaring a crisis, telling the Central Bank, telling customers and switching off the server have designated owners. Your part is to take the fact to them within the hour.

**Marking criteria.** Excellent: sees that the origin of the draw explains the contradiction, proposes the backwards test with both readings of the result, and preserves the evidence. Good: notices that the reports have different scopes and investigates, without the opposite direction. Insufficient: picks which report to believe, or concludes that there was an intrusion. A defensible answer may begin by switching off the server, if it says who authorises it and what evidence is lost.
:::

## A piece of research that fits in one semester
**Question.** Does excluding cases from a control test in writing, with author and expiry, change how many cases are excluded?

**Design.** Twenty to thirty teams from one or more organisations, drawn into two groups. Both report the same indicator for four months. In one, the exclusion is a free note. In the other, a row with reason, quantity, author and end date.

**Data.** Quantity excluded per month; how many exclusions reach their end; what a blind audit finds among those excluded.

**Threats.** The teams talk to one another. Knowing about the study changes behaviour. And excluding **less** may be worse, if people stop excluding what was fair; hence the blind audit. With thirty teams, only a large effect shows.

**Care.** The individual result goes into nobody's appraisal, and this is signed before it starts.

# lembrar
## What is firm and what is a bet
| Statement | Strength | Why |
|---|---|---|
| The rule asks for an end-to-end trail, a period by type and safe keeping, and gives no number of days for fixing | Firm | Text read on 30 December 2026 |
| Searching by resemblance errs more on popular amounts and gets worse with growth | Proved, with random arrivals | Arrivals in waves make the picture worse |
| Looking only at fixed flaws shortens the time | Proved, if the observation time does not depend on the fixing time | If they depend, the size of the error changes |
| Closing a fixed fraction keeps a fixed stock | Proved in the model | Real arrivals and teams vary |
| The logs of ready-made systems tend to leave out lookups | Observed in four health programs, up to 2014 | It is not a measure of the financial sector |
| Fixing by severity score spends a lot on what nobody exploits | Well supported | "Exploited" depends on who is watching |
| Exclusion with author and expiry reduces gaming of the target | **The lesson's bet** | Supported by reasoning, with no experiment |

**How far we read.** Of the studies cited, the Pernambuco dissertation, the Ceará thesis and the Delft article were read in the abstract. King and Williams, in the pair's own slides. The numbers about Brazilian banks are the institutions' own statements.

## What is in dispute
::: debate Keep everything, or keep what you know how to use?
**Keep everything.** Nobody knows today tomorrow's question. Storage has become cheap, and a record that does not exist cannot be bought later. In Dapper, the cost that weighed most was that of collecting in a live system, and the way out was the sample [@sigelman2010]. For a money trail, the sample is not an option.

**Keep what has a written use.** Each line with a person's name is a risk and needs a reason in law [@lgpd2018, art. 16]. An enormous, illegible store gives the feeling of control, and a lookup takes days. Eighty lines per click hide things better than none.

**Our position.** Of the facts about the transaction, everything, for the longest period it demands. Of the technical detail, little and for a short time. And a quarterly proof that someone can read what is there.
:::

::: debate Fix by score, by forecast or by what has already happened?
The severity score is public and stable, and orders a great deal to be fixed. The statistical forecast does better with less work, and has to be redone and explained. Francisco da Ponte, in a doctoral thesis at the Federal University of Ceará, argues that using a single measure overstates the risk, and proposes training a model on the judgement of the organisation's own experts, explaining each recommendation afterwards [@ponte2023]. The list of what is already exploited is the most accurate and arrives **late**, by definition: somebody was the first victim.

The three can be combined. The real disagreement is over who answers when the rule lets something through. "The model said to wait" is not a person.
:::

## Open questions, and how to investigate each one
**How much of a real trail is right?** We found measures of presence and almost none of identity, that is, of records linked to the wrong transaction. Method: plant known transactions in a test environment, with repeated attempts and outages, and compare the assembled path with the true one. Threat: the test environment has no payday hour.

**Does following fewer flaws leave anyone worse off?** In the Delft study, reducing what is read by up to 95% seemed rational, because nobody recalled an incident caused by it [@desmale2023]. Memory is weak evidence: the organisation may not know how they got in. Method: cross, over some years, what each one stopped reading with the established cause of its incidents. Threat: whoever reads less also investigates less.

**Does coordination shrink?** If a quarter of the causes of delay is waiting between teams [@dissanayake2022, p. 12], a fixed window agreed each quarter ought to shorten the queue. It can be tested with a before and after in two areas, one at a time.

## What would make this lesson change its advice
If the Central Bank publishes technical requirements on trails or fixing deadlines, as article 24 allows [@cmn4893, art. 24, V], the house's numbers give way to its own. If a study of financial institutions shows that trails linked by resemblance seldom err in practice, the table of pairs loses part of its value. And if exclusion with author and expiry turns out to be one more formality, Dora's row needs another design.

## Take this to Monday
- Who wrote the expected path, and where does it start?
- Does the draw begin only at the start? What did nobody ask for that happened all the same?
- Which are the three rare places, and how much of the sample is theirs?
- How old are the **open** flaws?
- What is outside the count, on whose order, until when?
- Is yesterday's action by the most powerful person here written somewhere she cannot reach?
