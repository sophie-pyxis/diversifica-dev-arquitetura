# ideia
## "Transaction cost" and "cost per transaction" are two ideas
The title of this lesson has a false friend. Look up "transaction cost" in an economics book and you find something else. In 1937, Ronald Coase used the expression for the effort of doing business: finding someone to deal with, agreeing terms, writing the contract, checking up on it. Oliver Williamson built a whole theory on that, explaining why a firm does some things in-house and contracts others out [@williamson2009, p. 458]. That idea belongs to [aula:makebuy].

Here the transaction is the operation the person on the other side wanted to complete: a payment made, an appointment booked, a certificate issued. The cost **per** transaction is the whole bill divided by those.

::: definicao The two measures in this lesson
**Cost per completed transaction:** the total cost of the service over a period, divided by the number of operations that reached the requested result in the same period.
**Lead time:** the time between the moment someone decides to alter the service and the moment the alteration is of use to somebody. The stretch from committed code to production is what the DORA programme measures.
:::

The two seem unrelated, so they tend to live in reports from different departments. Finance follows the first. Technology follows the second. Architecture decides both at once, with the same design, and is hardly ever held to account for either. This lesson puts the two on one sheet.

## A government wrote the definition down, and it takes three precautions
The United Kingdom's digital service manual carries one of the clearest public definitions. The cost per transaction is what the government spends **each time someone completes** the task the service exists for. The sum adds up spending across **all channels**, including the cost of helping people who cannot use the internet, and divides it by the total number of completed transactions [@govukcpt].

Three details in that text save long arguments.

- **Completed.** Someone who gave up halfway does not go below the line. The money spent on that person stays above it.
- **All channels.** If the app pushes people towards the telephone, the telephone is in the sum.
- **Twelve months.** After the first year, the measure comes out every three months, always over the previous twelve. A busy December does not become a record.

The manual says to leave out start-up costs that can be capitalised and to include their depreciation. That is a sound accounting choice, and anyone comparing two architectures needs to remember it: the migration project will show up little by little, diluted. The rules are in [aula:capex] and [aula:depreciar].

## Fixed and variable describe a contract, not nature
The first pass treated the fixed cost and the cost per transaction as given parts of the proposal. It is worth asking where they come from.

A cost is fixed **up to a certain volume and for a certain time**. Rent is fixed for a year. A server is fixed until it fills up. A team is fixed until someone resigns. In the long run, everything varies. When an architect chooses between buying capacity and paying per use, the choice is about **who carries the risk that the volume never arrives**. With pay per use, the supplier keeps the machine running and charges for that risk in every transaction. With your own capacity, the risk is yours, and the transaction comes out cheap.

This reading changes Fábio's sentence. "We charge five times less per transaction" also means "the volume risk is now yours".

To compare two architectures without depending on a single volume, there is a better number than the unit price. It is the **cost elasticity**: by what percentage the total cost rises when the volume rises by 1%.

::: teorema Elasticity is the variable share of the bill
If the total cost is $C(N) = F + vN$, with $F$ fixed and $v$ per transaction, the cost elasticity at volume $N$ is

$$ \varepsilon(N) = \frac{vN}{F + vN} $$

It always lies between 0 and 1, grows with volume and equals the ratio between the cost of the next transaction and the average cost.
:::

::: demonstracao
Elasticity is the percentage change in cost divided by the percentage change in volume, $\frac{dC}{dN}\cdot\frac{N}{C}$. Since $\frac{dC}{dN} = v$, it equals $\frac{vN}{F+vN}$, which is the variable share of the total. Dividing top and bottom by $N$ gives $v$ over $C/N$: the cost of the next one divided by the average cost. The value grows with $N$ because $1 - \varepsilon = \frac{F}{F+vN}$ shrinks.
:::

| Volume per month | Lean | Robust |
|---|---|---|
| 200,000 | 0.50 | 0.06 |
| 350,000 | 0.64 | 0.10 |
| 500,000 | 0.71 | 0.14 |
| 900,000 | 0.82 | 0.23 |

Read it like this: today, doubling the number of customers would raise the lean bill by 50% and the robust one by 6%. The same table read backwards warns of the danger: if half the customers leave, lean cuts 25% of the bill, and robust, 3%. **Low elasticity is splendid on the way up and cruel on the way down.**

```svg alt="Stacked bars of cost per transaction at 200, 500 and 900 thousand. Lean: 0.20, 0.14 and 0.12, mostly per use. Robust: 0.32, 0.14 and 0.09, mostly fixed" legenda="Blue is the fixed cost shared among the transactions; it shrinks as volume grows. Outlined yellow is the per-use part; it never shrinks. Lean runs out of blue to dilute, and robust still has plenty."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="12" width="14" height="14" rx="3" fill="#6aaeff"/><text x="34" y="25" font-size="15" text-anchor="start" fill="#6aaeff">fixed share</text><rect x="190" y="12" width="14" height="14" rx="3" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="210" y="25" font-size="15" text-anchor="start" fill="#facc15">per use</text><rect x="28" y="168" width="44" height="52" fill="#6aaeff"/><rect x="29" y="116" width="42" height="52" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="50" y="109.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0.20</text><text x="50" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><rect x="84" y="199" width="44" height="21" fill="#6aaeff"/><rect x="85" y="147" width="42" height="52" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="106" y="140.2" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0.14</text><text x="106" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><rect x="140" y="208" width="44" height="12" fill="#6aaeff"/><rect x="141" y="156" width="42" height="52" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="162" y="149.44444444444446" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0.12</text><text x="162" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">900</text><text x="106" y="264" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">lean</text><rect x="218" y="64" width="44" height="156" fill="#6aaeff"/><rect x="219" y="54" width="42" height="10" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="240" y="46.6" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0.32</text><text x="240" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><rect x="274" y="158" width="44" height="62" fill="#6aaeff"/><rect x="275" y="147" width="42" height="10" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="296" y="140.2" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0.14</text><text x="296" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><rect x="330" y="185" width="44" height="35" fill="#6aaeff"/><rect x="331" y="175" width="42" height="10" fill="#2a2612" stroke="#facc15" stroke-width="2.5"/><text x="352" y="167.93333333333334" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0.09</text><text x="352" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">900</text><text x="296" y="264" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">robust</text><path d="M14 220H388" stroke="#64748b" stroke-width="2"/><text x="200" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">thousands of transactions a month</text></svg>
```

## Lead time has more than one starting point
DORA defines change lead time from the code being committed to its reaching production [@dora2025]. The choice is practical: both moments are recorded by a machine. The customer, however, starts counting earlier.

| Where the clock starts | What it includes | Who tends to use it |
|---|---|---|
| The need appears | decision queue, priority, design, code, delivery | whoever is waiting |
| Work begins | design, code, review, delivery | team management |
| The code is committed | final review, testing, delivery | DORA |

Marli said in the meeting that a fix takes 30 days to reach the customer. If the technology team answers "our lead time is two days", both may be right. The 28 days of difference are queue. Writing the start of the clock next to the number costs half a line and avoids that quarrel. The study of a financial organisation that you will meet in "Break it on purpose" shows what happens when the clock starts late.

DORA's measures, one by one, are in [aula:dora]. How to apply them to an internal platform is in [aula:metricaplataforma].

## Where this lesson ends
The choice of unit, the costs that go into the sum and the natural fall of average cost are in [aula:unitario]. Sharing out common costs is in [aula:showback]. Money over time is in [aula:vpl]. The option to defer or abandon is in [aula:opcoes], and the cost of keeping two systems during a switch in [aula:dualrun]. How the cost per transaction reaches a bank's results is in [aula:bancomargem]. This lesson builds the bridge: **which system design changes these two measures, by how much, and how to show it to the people who decide.**

# imagine
## What the two launderettes show and what they hide
**Where they are right.** The small one and the large one wash the same shirt. Neither is better. The sum depends on how many people walk in, and that is the question a technology meeting tends to skip.

**Where they mislead.** The large launderette seems able to serve any number between ten and a thousand. In real life, machine number five arrives on a lorry, with installation, building work and a contract. The fixed cost goes up in **steps**, and right after each step a wash becomes dear again. Systems have steps too: the database that has to be split, the second region, the on-call team.

**What they hide.** Both wash in the same time. Nobody counted how long the large one takes to start accepting duvets, or to replace a detergent that gives people a rash. If the small one changes in an afternoon and the large one in three months, the price of a wash tells half the story.

And one person is missing. The customer who lives far away, does not drive and can come only at night does not appear in "how many washes a month". She appears when the corner shop closes because the large one washes for less.

# preveja
## The price on the label beats the whole bill
In the first pass, many people answer that robust is already the cheaper one. The number 0.02 is written in the proposal, and 0.32 has to be worked out. People predict with whatever is in sight.

A second error, more subtle, catches those who did the sum correctly: believing that it answered the question. The break-even at 500,000 came from two numbers, the difference in fixed cost and the difference in price per transaction. Both are estimates.

$$ N^* = \frac{F_2 - F_1}{v_1 - v_2} = \frac{40{,}000}{0.08} = 500{,}000 $$

Suppose the difference in fixed cost and the difference in price may each be wrong by 20%, up or down.

| | Price difference 20% smaller | As in the proposal | 20% larger |
|---|---|---|---|
| **Fixed difference 20% smaller** | 500,000 | 400,000 | 333,000 |
| **As in the proposal** | 625,000 | 500,000 | 417,000 |
| **20% larger** | 750,000 | 600,000 | 500,000 |

Break-even may lie anywhere between 333,000 and 750,000. With a forecast of 350,000 for a year from now, the decision is tight in one corner of the table and comfortable in the others. That is the useful information: **the choice survives almost every 20% error, and the fragile corner is the one where the fixed difference was overstated and the difference in price per transaction understated.** Go and check those two numbers before you debate the rest. The general method is in [aula:premissas].

There is a third error, studied far from technology. Stefano DellaVigna and Ulrike Malmendier followed 7,752 people at three health clubs in the United States. Those who chose the flat fee, of more than 70 dollars a month, went 4.3 times a month on average and paid more than 17 dollars per visit. A ten-visit pass worked out at 10 dollars each [@dellavigna2006, p. 694]. The authors discuss several explanations and give weight to overconfidence: people buy the membership of the person they intend to become.

A company is not a person in January, and the study is not about systems. The question travels well, though: **are we buying capacity for the bank we are, or for the one we would like to be?** Robust, at 200,000 transactions, is the gym membership.

## The forecast volume is the most optimistic number in the room
Fábio forecast growth. How far can you trust a demand forecast made by someone who wants the project? Technology keeps few records of this. Transport keeps many.

Bent Flyvbjerg, Mette Skamris Holm and Søren Buhl compared forecast with observed traffic in 210 projects across 14 countries. In nine out of ten rail projects, the passenger forecast was too high. Leaving out the extreme cases, actual demand was on average **51% below** the forecast. For roads, half the projects were wrong by more than 20%, one way or the other. Over thirty years of data, forecasts did not improve [@flyvbjerg2013, p. 3, 7].

Rail and road go wrong in different ways, and the group puts part of the difference down to politics: a rail project needs a high number to be approved. A payment system is not a train, and carrying this over to technology is the lesson's own step. The likeness is in the structure. Whoever proposes the architecture with the high fixed cost needs a high volume to defend it, and nobody comes back five years later to check.

Apply the rail discount to the high scenario in the sales plan: 900,000 becomes about 440,000. Robust, which was winning comfortably, loses by a little. The test is crude and takes ten seconds. A better one uses your own records: **take the last three forecasts from the same department and see how far out they were.** That ratio is worth more than any new forecasting method.

## When average volume is enough, and when it misleads
Next year's volume is not a number. It is a range. Is it a mistake to use the average of the range?

::: teorema If you commit once and for all, the average volume is sufficient
If the cost of each option is a straight line, $C_i(N) = F_i + v_iN$, and the choice is made only once, before $N$ is known, then the option with the lowest expected cost is the one with the lowest cost at the average volume.
:::

::: demonstracao
The expected cost of option $i$ is $\mathbb{E}[F_i + v_iN] = F_i + v_i\,\mathbb{E}[N] = C_i(\mathbb{E}[N])$. Comparing expected costs is comparing the lines at the point $\mathbb{E}[N]$.
:::

The result is reassuring and has two emergency exits. The first: it speaks of **total** cost. Cost **per transaction** is a curve, and the average of unit costs is not the unit cost at the average volume. The second matters more: it assumes that the choice is final. If you can switch after seeing the volume, the range starts to be worth money.

```python rodar
def fmt(x):
    return f"{x:,.0f}"


scenarios = [(0.5, 250_000), (0.3, 350_000), (0.2, 900_000)]


def lean(n):
    return 20_000 + 0.10 * n


def robust(n):
    return 60_000 + 0.02 * n


def mean(f):
    return sum(p * f(n) for p, n in scenarios)


middle = mean(lambda n: n)
print(f"average volume: {fmt(middle)}")
print(f"lean for good: {fmt(mean(lean))} a month")
print(f"robust for good: {fmt(mean(robust))} a month")
best = mean(lambda n: min(lean(n), robust(n)))
print(f"choosing after seeing: {fmt(best)} a month")
swap = mean(lean) - best
print(f"being able to switch is worth up to {fmt(swap)} a month")
print(f"unit cost at average volume: {lean(middle) / middle:.3f}")
units = mean(lambda n: lean(n) / n)
print(f"average of unit costs: {units:.3f}")
```

In this invented range, lean wins on average, and being able to switch is worth up to 6,400 a month. That is the value that pays for Davi's work to isolate the payments part so it can be swapped. **Modularity has a price, and now it also has a ceiling for that price.** If keeping the part isolated costs 10,000 a month in people and slowness, isolation is too dear in this case. If it costs 2,000, it pays.

The ceiling assumes a switch with no cost and no delay. With the 90,000 for the migration and the three months of waiting, the option is worth less. The lesson [aula:opcoes] does that sum without hurry.

## The number will fall on its own, and someone will celebrate
If nothing changes in the architecture and volume goes from 200,000 to 350,000, the lean cost drops from 0.20 to 0.157. That is a 21% fall, with nobody having made a decision. Before applauding a lower cost per transaction, ask **how much of the fall volume already explained**. The sum is in [aula:unitario]. What matters here is the effect on the architect: in a growing company, every architecture seems to be improving. In a shrinking one, every architecture looks bad.

# rodar
## When do you switch, if nobody knows whether growth will continue?
The decision in the first pass ended with a hard question: what happens if growth stops next month? The answer usually comes as a forecast. There is another form, which needs no forecast, and it comes from a classic problem in computer science: **renting or buying skis**.

You are going skiing and do not know for how many days. Renting costs a little each day. Buying costs a lot, once. If you knew the number of days, the choice would be a sum. Without knowing, which rule spares you regret? The problem has been studied since the 1980s to decide what to keep in a computer's memory, and it came back to decide cloud purchases [@ai2014, p. 1-2].

In the bank's case, "renting" is staying on lean after break-even, paying an excess each month. "Buying" is paying the 90,000 for the migration. The rule is surprisingly short: **carry on until the accumulated excess reaches the price of the migration, and then migrate.**

::: teorema The accumulated excess rule never costs more than double
Suppose the excess builds up gradually, the migration costs $M$ and is immediate, and after it there is no excess. Let $S$ be the total excess there would be without migrating, until volume drops back below break-even or the service is retired. Someone who knew the future would pay $\min(S, M)$. The rule pays at most $2\min(S,M)$. And no fixed rule can guarantee a factor smaller than 2.
:::

::: demonstracao
If $S < M$, the rule never migrates and pays $S$, which is the minimum. If $S \ge M$, it pays $M$ of excess plus $M$ for the migration, $2M$ in all, against $M$ for the person who knew. The factor is at most 2.

For the second part, take any rule that migrates when the accumulated excess reaches $A$. The worst future for it is volume dropping back below break-even right after the migration. It will have paid $A + M$. Someone who knew the future would pay $\min(A, M)$. If $A \ge M$, the ratio is $(A+M)/M \ge 2$. If $A < M$, it is $(A+M)/A > 2$. A rule that never migrates has an unbounded ratio, because $S$ can grow for ever.
:::

```python rodar
MIGRATE = 90_000


def fmt(x):
    return f"{x:,.0f}"


def excesses(months):
    return [0.08 * 20_000 * m for m in range(1, months + 1)]


def by_the_rule(months):
    paid = 0
    for e in excesses(months):
        paid += e
        if paid >= MIGRATE:
            return paid + MIGRATE
    return paid


print("months above | never migrate | at the tie | rule | ideal")
for months in (6, 10, 12, 24, 36):
    never = sum(excesses(months))
    rule = by_the_rule(months)
    ideal = min(never, MIGRATE)
    print(
        f"{months:>12} | {fmt(never):>13} | {fmt(MIGRATE):>10} | {fmt(rule):>7} | {fmt(ideal):>6}"
    )
```

```svg alt="A blue curve of accumulated excess rises slowly and crosses the dashed line at 90 thousand in month eleven. There the rule migrates, the cost jumps by 90 thousand and then stays flat" legenda="Follow the blue curve: it is what staying costs, added up. When it meets the price of migrating, pay once and stop losing. The final bill is about twice the ideal, and never grows after that."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M58 206H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="211.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M58 134H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="139.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M58 62H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="67.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="58" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="136" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="214" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="292" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="370" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="214" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">months above break-even</text><path d="M58 141H376" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="66" y="160.2" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">migration: 90</text><path d="M58 206.0L84 204.8L110 202.5L136 199.1L162 194.5L188 188.7L214 181.8L240 173.7L266 164.5L292 154.2L318 142.6L344 130.0" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M344 130.0V65.2H376" fill="none" stroke="#fb8b8b" stroke-width="4"/><circle cx="344" cy="130.0" r="7" fill="#e6edf3"/><text x="332" y="83.60000000000001" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">rule: pays 90</text><text x="332" y="102.60000000000001" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">and stops</text><text x="306" y="199" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">excess so far</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M58 206.0L84 204.8L110 202.5L136 199.1L162 194.5L188 188.7L214 181.8L240 173.7L266 164.5L292 154.2L318 142.6L344 130.0"/></circle><text x="14" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">thousands</text></svg>
```

Read the table row by row. The first column says for how many months the volume stays above break-even, rising by 20,000 each month. If it is six, migrating at the tie throws away 56,400. If it is 24, never migrating costs 480,000. The rule is never the best choice and never a disaster: it stops at 195,600 in the worst case. The factor goes slightly above 2 because the excess arrives in monthly instalments, and the last instalment overshoots the limit.

So is the rule better than Fábio's forecast? It depends on what is known.

- **If a signed contract guarantees the volume**, use the ordinary sum and migrate before break-even.
- **If there is only hope**, the rule protects you from both regrets.
- **If there is a reasonable forecast**, combine them: start preparing when the forecast says so, and sign only when the accumulated excess passes a share of the price, a third, for example.

::: limite What the rule ignores
The migration takes three months, and the excess keeps running during the work. Volume may **fall** after the switch, and then robust costs more, with no way back. The technical risk of migrating with more customers on board is not in the sum. And the rule compares your purse with a fortune-teller's, not with a competitor's. Use it as an alarm, not as an autopilot.
:::

## Why large comes out cheaper even without a discount
Robust costs less per transaction because somebody negotiated it that way. There is a deeper cause, which appears in any system that serves irregular arrivals.

Picture servers that each process 10 payments a second. Payments arrive at random, and the bank promises that the average wait will be at most 10 thousandths of a second. How many servers are needed? Erlang's queueing formula gives the answer. The last column shows how many servers are used for every thousand payments a second.

```python rodar
def servers(per_second, each=10, max_wait=0.010):
    load = per_second / each
    c = int(load) + 1
    while True:
        term = total = 1.0
        for k in range(1, c):
            term *= load / k
            total += term
        top = term * load / c * c / (c - load)
        wait = top / (total + top) / (c * each - per_second)
        if wait <= max_wait:
            return c
        c += 1


print("payments/s | servers | busy | per thousand/s")
for n in (50, 100, 200, 400, 800, 1600):
    c = servers(n)
    print(f"{n:>10} | {c:>7} | {n / (10 * c):>4.0%} | {1000 * c / n:>14.0f}")
```

The small one runs at 62% busy and the large one at 96%, with the same promise to the customer. A small operation needs proportionally more slack, because two payments at once already form a queue. In the large one, the bad luck averages out. **Part of the cost per transaction is the price of irregularity, and it falls with size.**

Two conclusions for architecture follow. Splitting a system into twenty parts, each with its own slack, undoes this gain: twenty small ones in place of one large one. And a pay-per-use proposal is, in part, the purchase of other people's irregularity: the supplier pools thousands of small customers and runs at the large one's level of use. The 96% comes with a warning. A system that full has no breath to draw on when a machine fails. The subject continues in [aula:littleproc].

## The robust line has steps
The chart in the first pass draws robust as a smooth line up to 900,000. It rarely is. Suppose each block of 60,000 fixed can take 400,000 transactions, and that beyond it another must be bought. The figures are invented.

| Volume | Lean, total | Robust with steps, total | Who wins |
|---|---|---|---|
| 200,000 | 40,000 | 64,000 | lean |
| 399,000 | 59,900 | 67,980 | lean |
| 401,000 | 60,100 | 128,020 | lean, for less than half |
| 500,000 | 70,000 | 130,000 | lean |
| 800,000 | 100,000 | 136,000 | lean |
| 900,000 | 110,000 | 198,000 | lean |

With blocks of this size, robust **does not win at any volume in the table**, and the break-even at 500,000 disappears. The cause is the price of the block: 60,000 divided by 400,000 is 0.15 per transaction, more than lean's 0.10, before adding the 0.02. A block that could take 1,000,000 would hand victory back to robust.

The question missing from the meeting fits on one line: **up to what volume do the 60,000 last, and what happens the day after?** Ask for the answer in writing, with the response time promised at that volume. If the proposal gives the price and not the capacity, it has brought half the sum.

## Each delivery has a fixed cost too
Lead time enters the same mathematics. Putting a version live costs almost the same with one alteration or with ten: the meeting, the manual test, the late night, the way back. It is a fixed cost **per delivery**. When it is high, the team bundles alterations to share it. While it bundles, the ones already finished wait.

Let $K$ be the cost of a delivery, $T$ the interval between deliveries, in months, and $V$ the monthly value of the alterations that become ready each month. An alteration waits, on average, half an interval.

$$ \text{cost per month}(T) = \frac{K}{T} + \frac{V\,T}{2} $$

::: teorema The ideal interval grows with the square root of the cost of delivering
The cost is lowest at $T^* = \sqrt{2K/V}$. To halve the ideal interval, you must cut the cost of each delivery to a quarter.
:::

::: demonstracao
The derivative is $-K/T^2 + V/2$, which is zero at $T^2 = 2K/V$. The second derivative, $2K/T^3$, is positive, so the point is a minimum. Replacing $K$ with $K/4$ divides the square root by 2.
:::

The sum is a relative of the one for batch size in a factory, the subject of Ford Harris's classic article, reprinted in 1990 [@harris1990]. In the first-pass exercise, 4 alterations become ready each month, each earning 3,000 a month, so $V = 12{,}000$.

| Cost of each delivery | Ideal interval | Average wait for a finished alteration |
|---|---|---|
| 6,000 | 30 days | 15 days |
| 1,500 | 15 days | 7.5 days |
| 60 | 3 days | 1.5 days |

The table takes apart a common accusation. A team that delivers once a month may be doing exactly what its delivery cost dictates. **Asking it to deliver more often, without making delivery cheaper, raises the bill.** What changes the time is what changes $K$: automated tests, releases without downtime, a quick way back, parts that can be swapped on their own. All of these are architecture decisions.

# linhas
## Line 1: volume is a mixture, and the mixture decides
"200,000 transactions a month" adds a bakery payment at eight in the morning to payroll on the fifth working day. The two proposals see different things in that number.

Pay per use sees the **total**. Fixed capacity sees the **peak**. A service with 200,000 transactions spread over the month fits into very little. The same total packed into two afternoons demands ten times more machine. So, before comparing proposals, ask for the ratio between peak and average. The larger it is, the more pay per use wins, even with a high unit price.

::: teorema Your own capacity wins when average use exceeds the ratio of the prices
Keeping one unit of capacity ready for a month costs $c$. Buying the same unit on demand, only when it is used, would cost $u$ if the use lasted all month. Your own capacity must cover the peak. If average occupancy, meaning average use divided by the peak, is $r$, then your own costs less exactly when $r > c/u$.
:::

::: demonstracao
Let $P > 0$ be the peak. Your own capacity costs $cP$, used or not. Average use is $rP$, and buying it on demand costs $u\,rP$. Your own wins when $cP < u\,rP$. Dividing by $uP$, which is positive, this is the same as $r > c/u$.
:::

If on demand costs three times the contracted capacity, your own pays only with average occupancy above 33%. The peak becomes a number that fits on the sheet. There is also a middle way, which is to contract the base and buy the top on demand. It has its own sum in [aula:compromisso].

A published account shows the extreme case. Gojko Adzic and Robert Chatley describe a London social network whose traffic reached 70 times the usual level when a famous person posted. The company kept machines almost idle to withstand the shock. On moving to paying per execution, the team's estimate was a reduction of more than 95%. In the article's other case, a mind-mapping tool, the number of users rose by about 50% and the bill fell by almost 50%, a saving of 66% per user [@adzic2017].

The theorem explains the social network. With peaks of 70 times the usual level, and usual traffic the rest of the time, the occupancy of capacity built for the peak is close to 1.4%. On demand could cost dozens of times more per unit and would still win. That sum is the lesson's, not the article's.

These are two companies for which the change worked, one of them linked to one of the authors, and the 95% is an estimate by the people who did the work. The article shows what is possible when the peak rules. It does not say what happens with large, steady traffic.

## Lines 2 and 3: the same application, nine bills
A second study lets you see the two lines with real numbers. Juan Mera Menéndez and colleagues, at the University of Oviedo, built **nine versions** of the same small retail application and calculated the monthly cost of each for about 13 million requests. Leaving out an external database, the version with its own cluster cost 92 euros a month, the one with managed containers, 55.80, and the one that charges per execution, 17.70 [@menendez2023, p. 7].

That seems to end the conversation in favour of pay per use. Now ask Davi's question: at what volume does it turn? The per-execution version costs about 1.36 euros per million requests. If the 92-euro cluster could take more traffic without growing, the two would tie near 68 million a month. **That extrapolation is the lesson's**. It assumes a constant price and a cluster with room to spare, and the authors do not make it.

The same study has the column that is missing from commercial proposals. The versions were also tested under load, and the order changed with the database and the number of users. Some of the cheapest answered in seconds, not in milliseconds, under the stress tests [@menendez2023, p. 8]. Cost per transaction without response time beside it compares different products.

::: limite Cloud prices age
The figures are from 2023, in one region, with a demonstration application. Mario Villamizar and colleagues made a similar comparison in 2017, at the prices of the time; the first pass already warned that only a summary was read. Use these studies for their **method**, which is to build the same thing in different ways and measure, and redo the sum with the day's price list.
:::

### The change comes with an invoice too
One item is missing that neither line shows: the price of getting there. Pierangelo Rosati and colleagues estimated the bill of a small software company that rebuilt its document system for the cloud. Building the new version would cost 168,647 euros. The machines, added up over three years and with 240 customers at the end, would cost 129,701 euros [@rosati2018, p. 371-372]. **The building work came out dearer than three years of machines.** And the calculation leaves out the work of moving customers from one system to the other [@rosati2018, p. 370].

Divide by documents, which are the transaction there. The article forecasts about 176,000 per customer per year, and 80 new customers each year. Over three years, that is close to 84.5 million documents. With the machines alone, each one costs 0.15 of a euro cent. With the building work included, 0.35, more than double. The division is this lesson's and assumes each customer is there for the whole year.

It is an estimate, for one company, made by researchers who studied the subject alongside it. The method serves for any proposal: write the cost per transaction **with and without** the change, and say over how many years you spread it.

## What payments research found about scale
The bank in the story is fictional. Its question, how far cost falls when volume doubles, has been measured in real payment systems.

| Study | What it measured | Cost elasticity | Doubling volume raises cost by |
|---|---|---|---|
| Beijnen (2007), eight European processors, 1990 to 2005 | operating cost | 0.22 to 0.25 | 16% to 19% |
| Central Bank of Brazil (2007), Brazilian banks, 2005 | bank cost, electronic payments | 0.49 to 0.58 | depends on the rest of the bank |

Beijnen writes that doubling the volume would raise the cost by between 20% and 25% [@beijnen2007, p. 30]. The last column uses the elasticity estimated in the dissertation with the exact sum, $2^{0.22} \approx 1.16$ and $2^{0.25} \approx 1.19$; the difference is one of rounding, and the message is the same. Go back to the first table in the lesson: an elasticity near 0.2 is that of a **robust** option at high volume. Processing payments is a fixed-cost business.

A Federal Reserve study of three electronic services in the 1990s also found considerable scale economies. And it added a cause nobody should forget: part of the fall came from **technical progress** over the decade, which made everything cheaper, with or without volume [@adams2002, p. 1]. Beijnen's dissertation puts a size on it: among the European processors, technique cut cost by 5% to 8% **a year** [@beijnen2007, p. 27]. Over five years, with volume standing still, that would be a fall of 23% to 34%. Anyone who compares today's cost with that of five years ago and thanks the new architecture may be thanking the calendar.

The Brazilian technical note is precious for another reason: it shows the uncertainty. Using the banks' internal costs, it estimated the cost of one more electronic payment at R\$ 1.46 and of one more paper payment at R\$ 3.11, in 2005 values [@bcb2007, p. 11]. The electronic one would cost less than half. The note's own interval, however, runs from 0.82 to 2.10 for electronic and from 0.79 to 5.43 for paper. **The two ranges overlap.** The direction agrees with the international literature the note reviews. The exact figure, "half", does not stand up to being quoted without the range.

Notice, too, what was estimated: the cost that **one more** payment adds, and not the whole bill divided by all of them. They are the two ends of the elasticity theorem. When someone says "a payment costs so much", ask which of the two it is.

## Line 4: the high scenario is there for testing, and so is the low one
The sales plan brought 900,000. Nobody brought 100,000. The asymmetry is common: whoever asks for the investment presents the future in which it pays off.

The other side has a case in the same sector. In the Netherlands, between 2002 and 2009, people started using less cash and more cards. The cost per debit card payment fell from 0.49 to 0.33 euros. That of cash **rose** from 0.30 to 0.39, although the total cost of cash fell [@schmiedel2012, p. 38]. The safes, the armoured vans and the cash machines were still there, shared among fewer payments.

That is the fate of every system being replaced. The old one keeps the fixed cost and loses the volume, and its cost per transaction shoots up exactly when management wants to prove that the migration saves money. Two sums avoid the illusion. Add up both systems during the switch. And compare the **total** cost before and after, not each one's unit cost. The subject belongs to [aula:dualrun].

## Line 5: the true sentence that does not answer
"We charge five times less per transaction" is true and concerns one part. Fábio did not lie. He read the price, and Neusa read the bill. Four sentences of the same kind turn up in almost every comparison of architectures.

| Sentence | What is true | The missing question |
|---|---|---|
| "You only pay for what you use" | there is no monthly minimum | and what gets used unnoticed, such as logs, network and tests? |
| "It scales by itself" | capacity grows without being asked | up to what limit, and who gets the bill for an attack? |
| "It is open source, it costs nothing" | there is no licence fee | how many people look after it at three in the morning? |
| "The team is already there" | nobody will be hired | what does it stop doing? |

The last column has one item in common: **people**. In most proposals, the cost of people stays out because it "does not change". It does. An architecture with more parts asks for more on-call work. The amount goes in as a fixed cost, and it goes in on both sides.

## Time as money: three ways not to fool yourself
The first-pass exercise turned 20 days into 8,000 a month. The sum is correct and depends on the assumption it states: each alteration earns 3,000. How much can that assumption bear?

**First way: count the alterations that earn nothing.** Ron Kohavi and colleagues, at Microsoft, report that only **a third** of the ideas tested there improved the measure they set out to improve, and that in mature products the share is smaller still [@kohavi2013, p. 3]. These are ideas that somebody believed in enough to build. Applied to the exercise, a third of 8,000 is 2,667. After the 5,000 for automation, the balance stops being 3,000 positive and becomes **2,333 negative**.

**Second way: see whether the value is spread out or concentrated.** Eduardo Azevedo and colleagues studied the experiments of Microsoft's search engine. The best 2% of ideas accounted for 74.8% of all the gains [@azevedo2019, p. 5]. When it is like that, "each change earns 3,000" describes the world badly: almost all earn close to nothing, and one earns for all of them. The consequence is interesting for the architect. The value of fast delivery stops being "receiving sooner" and becomes **testing more ideas** until you find the rare one.

**Third way: separate what has a deadline.** A security fix, a regulator's requirement, the new year's tax table. Here time does not earn: it avoids. Kevin Hendricks and Vinod Singhal measured something related. Announcing a delay to a product launch cut the companies' market value by 5.25%, on average, in a sample of 101 [@hendricks1997]. We read the abstract; these are public announcements by listed companies, not weekly fixes. It is a reminder that a delay on something promised has a price of its own.

```svg alt="Twelve circles, four filled in green and eight outlined in red. Below, two bars of monthly gain, 8,000 if all pay and 2,667 if a third pays, with a line at the cost of 5,000" legenda="Above, the proportion reported by Kohavi and colleagues. Below, the first-pass exercise recalculated. The dashed line is what automation costs: the first bar passes it, the second falls short."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><circle cx="24" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="55" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="86" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="117" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="148" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="179" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="210" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="241" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="272" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="303" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="334" cy="52" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="365" cy="52" r="11" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">twelve ideas somebody believed in</text><text x="200" y="90" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">four improved what they aimed to improve</text><path d="M20 108H380" stroke="#334155" stroke-width="2"/><text x="14" y="144" font-size="15" text-anchor="start" fill="#e6edf3">all twelve pay</text><rect x="136" y="124" width="180" height="28" rx="5" fill="#6aaeff"/><text x="324.0" y="144" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">8,000</text><text x="14" y="188" font-size="15" text-anchor="start" fill="#e6edf3">a third pays</text><rect x="136" y="168" width="60" height="28" rx="5" fill="#34d399"/><text x="166.00375" y="188" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">2,667</text><path d="M248 116V212" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="248.5" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">cost of automating: 5,000</text></svg>
```

::: exemplo The same automation, with the sums redone
Suppose that, of the month's 4 alterations, one is compulsory, with a penalty of 9,000 per month of delay, and that, of the other three, one earns 3,000 and two earn nothing. Twenty days sooner is worth $9{,}000 \times 20/30 = 6{,}000$ on the compulsory one and $3{,}000 \times 20/30 = 2{,}000$ on the one that earns. That makes 8,000, the same total as in the first pass, with another explanation. Whoever defends the automation should bring this version: it says **where** the value comes from and what would make it vanish. The figures are invented.
:::

## Which decision moves which number
With the formulas in hand, you can link design choices to this lesson's four quantities: the fixed cost ($F$), the variable cost ($v$), the cost of delivering ($K$) and the cost of leaving. The table is the lesson's. It sums up mechanisms, and the signs may change in your case.

| Decision | Fixed | Variable | Cost of delivering | Cost of leaving |
|---|---|---|---|---|
| Keep repeated answers in memory | up a little | down | up a little | same |
| Put a queue between receiving and processing | up a little | down, from better use of the machine | up a little | same |
| Pay per execution | down | up | down at first | up, with the supplier's own services |
| Split into services | up | up, from talk over the network | down, if each team releases alone | down per part |
| Second active region | almost doubles | up a little | up | same |
| Automated testing and release | up | same | down a lot | same |
| Isolate the part behind a contract | up a little | same | down for that part | down |

Three readings. No row improves all four columns, and anyone presenting an architecture with no column that gets worse has not finished looking. The row on separate services pays only if the delivery column really falls, which requires teams that can release without asking permission; if they all still deliver together on the last Friday, the company bought the costs and turned down the gain. And the last row is the cheapest of all. It is the one Davi asked for.

Keep a copy of the table with arrows for your own system, filled in by three people from different departments, separately. The cells where they disagree are the ones worth measuring.

## The sheet that joins the two measures
Davi took a single sheet to the second meeting. It fits on one page, and each row answers a question somebody asked.

| Row | Lean | Robust |
|---|---|---|
| Cost per month at 200, 350 and 900 thousand | 40,000, 55,000, 110,000 | 64,000, 67,000, 78,000 |
| Per completed transaction, today | 0.20 | 0.32 |
| If volume halves | bill falls 25% | bill falls 3% |
| Break-even, with a 20% error in both numbers | between 333 and 750 thousand | |
| Lead time, from request to customer | 12 days | 9 days |
| Cost of each delivery | 400 | 900 |
| Response at the peak, 95% of the time | 0.8 s | 0.4 s |
| Who answers in the small hours | supplier, with a penalty | own team, 4 people on a rota |
| To leave | 3 months, 90,000 | 7 months, no estimate |

The rows on time, delivery, response and leaving are invented to show the format. The last one is the most important, and the one proposals do not bring. Without it, the comparison assumes that the choice lasts for ever.

# quebre
## A repeated attempt spoils three sums at once
April's mistake deserves to be opened up, because it is common and because it misleads in more than one place.

**Below the line.** If each attempt has a chance $p$ of working and the person keeps trying until it does, it takes on average $1/p$ attempts per payment. The cost per completed payment is then the cost per attempt divided by the success rate:

$$ \frac{\text{cost}}{\text{completed}} = \frac{\text{cost}}{\text{attempts}} \times \frac{1}{p} $$

In April, $0.10 \div 0.571 = 0.175$. It is the same sum as in the corrected version, by another road. The formula teaches a rule for dashboards: **cost per attempt and success rate make sense only when multiplied.** Apart, one rises while the other falls, and each department shows the one that suits it.

**Above the line.** In the example, spending stayed at 14,000. Under pay per use, the extra 40,000 attempts become an invoice. The supplier charges the same for the one that worked and the one that failed. In a contract like that, a fault in the system raises the revenue of whoever sells it. Ask for the contract to say what is charged when the failure is the supplier's.

**In the service itself.** Repeated attempts are load. They may be the reason the system stays down after the original cause has passed.

This third effect has a name and a literature. Nathan Bronson and colleagues call it a **metastable failure**: the system goes into overload for a passing reason and never comes out, because the overload feeds itself [@bronson2021]. Lexiang Huang and colleagues looked for cases in hundreds of public incident reports and found 21, in companies large and small (their introduction says 22). In more than half, what sustained the failure was the retry policy [@huang2022, p. 75].

These are reports written by the companies themselves, and the group chose those that seemed to show this pattern. So "more than half" describes the metastable failures found, not incidents in general. The message for this lesson stands. The system running at its limit has the lowest cost per transaction on the chart and is one shock away from the worst day of the year. How to retry without making things worse belongs to [aula:retry] and [aula:backoff].

::: exemplo What April's dashboard should have shown
| | March | April |
|---|---|---|
| People who tried to pay | 92,000 | 95,000 |
| Payments completed | 90,000 | 80,000 |
| People who gave up | 2,000 | 15,000 |
| Attempts per completed payment | 1.1 | 1.75 |
| Cost per completed | 0.156 | 0.175 |

The first and third rows are added here, with invented figures. The cost per completed payment rose by 12.5%. The number of people giving up rose more than sevenfold. **This lesson's indicator, even when calculated the right way, still tells the smaller part of the story.**
:::

## A company swapped variable for fixed and published the bill
You hardly ever see the real bill of someone who moved from one model to the other. Dropbox published its own in 2018, in the prospectus for selling its shares on the United States stock market. It had been keeping most of people's files with a cloud supplier, and it moved them to its own equipment, in rented space.

From 2015 to 2016, spending with the supplier fell by 92.5 million dollars. Spending on depreciation, facilities and support for its own equipment **rose** by 53.0 million. The balance was a reduction of 39.5 million in infrastructure. The following year, infrastructure fell by a further 35.1 million [@dropbox2018, p. 76-79].

```svg alt="Three hanging bars. Spending with the cloud supplier fell by 92.5 million, spending on its own equipment rose by 53.0 and the balance fell by 39.5" legenda="Read from left to right. The first bar goes down, the second climbs part of the way back, and the third shows what was left. The headline is usually the first; the decision is made with the third. Data from the company's prospectus."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">millions of dollars, 2015 to 2016</text><path d="M20 58H380" stroke="#64748b" stroke-width="2"/><rect x="44" y="58" width="76" height="139" rx="4" fill="#34d399"/><text x="82" y="133.375" font-size="18" text-anchor="middle" fill="#14181d" font-weight="700">−92.5</text><text x="82" y="222" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">cloud supplier</text><path d="M120 197H162" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><rect x="162" y="117" width="76" height="80" rx="4" fill="#fb8b8b"/><text x="200" y="163.0" font-size="18" text-anchor="middle" fill="#14181d" font-weight="700">+53.0</text><text x="200" y="222" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">own kit</text><path d="M238 117H280" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><rect x="280" y="58" width="76" height="59" rx="4" fill="#facc15"/><text x="318" y="93.625" font-size="18" text-anchor="middle" fill="#14181d" font-weight="700">−39.5</text><text x="318" y="222" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">balance</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">variable went out, fixed came in</text></svg>
```

It is the move from lean to robust, with a receipt. Four details in the same document temper the enthusiasm.

1. **The volume was already there.** The company declared more than 500 million registered accounts. It was far to the right of break-even.
2. **There was a doubled period.** During the move, the data was copied in both places, and the company paid for both.
3. **The margin rose for other reasons too.** From 2016 to 2017 it went from 54% to 67%, and the document mentions the 31% growth in revenue first.
4. **The narrator is the seller.** The text was written for investors. It is audited and carries legal weight, and it chooses what to highlight.

The document does not say how many people built the company's own system, nor what they did not build instead. For a company with a hundredth of the volume, copying the decision would be buying machine number five to wash ten shirts.

## A financial organisation turned lead time into a medal
DORA states that its measures predict better organisational performance and that, in most teams, speed and stability go together [@dora2025]. The page sums up research with practitioners, in which each person describes their own team. What happens when a company measures from its own records and puts the measure in play?

Callum Peacock and Tim Storer followed 1,074 projects in one area of a large financial organisation. The measures became performance indicators, with medals from bronze to platinum. The scores rose. The rise, however, began around October 2023, and the programme was launched in January 2024 [@peacock2026, p. 755]. Of the twenty projects seen up close, several improved at first and then stalled or got worse [@peacock2026, p. 756]. Among the 17 replies from developers, there is praise for collaboration. There is also someone reporting that, near the review, the order was to raise the numbers on the surface before any other work [@peacock2026, p. 757].

One detail of definition is worth the whole case. The organisation counted time **from the moment work begins**, not from the request. A request stuck for three months in the queue spoiled nobody's score.

::: limite What the study lets you say
There is no control group, one of the authors comes from the banking sector, failures were declared by the teams themselves and only 17 people replied. The article calls its attribution of cause tentative. It does not show that DORA is wrong. It shows that "lead time improved" and "the customer received it sooner" can come apart, and that the start of the clock is a decision with consequences.
:::

The consequence for Davi's sheet is clear. Lead time goes in as a **means**, tied to alterations with a name and a value. On its own, it becomes a medal. The mechanism behind this distortion belongs to [aula:goodhart].

## Does automating delivery speed delivery up?
The first-pass exercise took for granted that automation goes from 30 to 10 days. João Helis Bernardo, Uirá Kulesza and colleagues, based at the Federal University of Rio Grande do Norte in Brazil, went to check. They analysed 162,653 contributions in 87 open-source projects, before and after adopting a continuous integration service. In 72 projects, delivery time changed detectably. Of those, only 37, or **51.3%**, came to deliver faster [@bernardo2023, p. 12-13]. It is almost heads or tails.

The gain was elsewhere. Teams reported more confidence and better decisions about what to accept, with no loss of quality [@bernardo2023, p. 1]. This lesson's reading: automating the test shortens one stage, and the total time is decided by the **queue** that follows. If release is still set for the last Friday of the month, the faster test only makes the alteration start waiting sooner.

Open projects have volunteers and no customer waiting with a contract. In a company, the effect may be larger or smaller. Before promising 10 days, draw the path of three recent alterations, with dates, and see where they stood still.

## Does architecture weigh on time? The best clues
The link in this lesson's title, between design and result, is defended in many books and measured in few studies. Five deserve a place.

Daniel Sturtevant, in a doctoral thesis at MIT, studied eight versions of one software company's product. He compared badly tangled parts of the code with well-separated ones. The differences in complexity went with 50% drops in productivity, three times the defects for the same size and staff departures ten times higher [@sturtevant2013, p. 9]. It is the most quoted figure on the subject, and it comes from **one** company. The part about people leaving is the most fragile, as [aula:coesao] shows.

Bhuwan Paudel and colleagues went to another company to ask whether technical debt lengthens the time to resolve a request. In two components, yes. In two, hardly at all. In two, the relationship was the **opposite**. Debt explained between 5% and 41% of the variation, depending on the component [@paudel2024]. The rest came from size of change, number of teams, ownership of the code.

Diogo Faustino and colleagues followed the splitting of a single system into modules and then into services. Performance got markedly worse, and some functions had to be rewritten to talk less over the network [@faustino2022, p. 11-12]. One of the screens, with little data, went from 17 to 438 thousandths of a second [@faustino2022, p. 7]. Splitting in order to change faster can leave each transaction slower and dearer.

A Brazilian case tells the good side. Yan Justino's master's dissertation, at the Federal University of Rio Grande do Norte, describes the replacement of the system that serves taxpayers at that state's tax department, from a single block to services. From June to December 2017, requests went from 197,000 to 4.4 million a month, and users from 939 to 14,519. The average response stayed close to 200 thousandths of a second [@justino2018, p. 73-74].

The narrator is the person who did the project, and the result is good all the same. Now apply this lesson's sheet. Requests per person rose from 210 to 306 a month. Did each person get more done, or did each thing come to need more calls? The published figures do not answer. The evaluation chapter does not give how many requests were completed, what a month costs or how long an alteration takes. The amount of money that does appear, a fall from R\$ 107,000 to R\$ 19,600, is the price a tool puts on repairing the code [@justino2018, p. 71-72]. It measures future work avoided, not money that stopped going out.

Finally, a brake for those of us who work with design. Elvan Kula and colleagues studied delays across 185 teams at a Dutch bank, ING. According to the abstract, the factors people see as most important for delivering on time are the refinement of the request, dependencies between tasks, alignment and the politics of the organisation [@kula2022]. Architecture appears there sideways, in the dependencies. **A well-separated system does not deliver quickly a request that nobody can explain.**

| Claim | What research supports |
|---|---|
| Tangle costs productivity | yes, in one very well measured case |
| Technical debt delays delivery | sometimes; it depends on the component |
| Microservices deliver faster | in this search we found no measurement that generalises |
| Microservices cost less per transaction | the opposite appears in measured cases |

An honest architect presents the choice as a bet with signals, and agrees beforehand which signal would mean turning back.

## Cheap for whom?
The cost per transaction has an owner, and what leaves that owner's bill may land on somebody else's.

The 2012 British report that made the case for digital services carried a famous comparison: for some services, a digital transaction cost about 20 times less than one by telephone, 30 times less than one by post and 50 times less than one face to face [@gds2012]. The comparison is between **the people who use each channel today**. Difficult cases go to the counter because they are difficult. Moving a person who has lost their documents to the app does not turn them into a transaction worth a few pence. The report itself warns that the gains do not deduct the cost of the transition.

In Brazil, Fábio Santos studied INSS Digital, the digital channel of the national social security institute, in a dissertation at Fundação Getulio Vargas. We read the abstract. It suggests that the logic of cutting costs prevailed in the decisions and that this deepened the digital exclusion of older people. The author limits its reach himself: a single region, few interviews and the form of a teaching case [@santos2025]. What is missing, there and here, is the number that would settle the discussion: what it costs each person to obtain the benefit.

That number has a method. Brazil's federal government publishes a model for measuring the cost borne by **those who use** the service: travel, fees, waiting time and time being served [@govbrcusto]. It is the other half of the fraction.

::: exemplo The average improves, and fifteen people are worse off
Invented figures. Issuing a certificate at the counter costs the department 12 and the applicant 40, between the bus and a lost morning. In the app, it costs the department 2. Of every hundred people, 85 manage on their own and spend 3. The other 15 pay someone to help and spend 55.

Before, the hundred cost $100 \times (12 + 40) = 5{,}200$. After, $85 \times 5 + 15 \times 57 = 1{,}280$. The total falls by 75%, and the department's cost by 83%. Even so, fifteen people went from 40 to 55. Keeping a counter for them would cost $15 \times 12 = 180$, and the total would be $85 \times 5 + 15 \times 52 = 1{,}205$, **lower** than the 1,280. Here the fairer design is also the cheaper one. There is a condition, which is the subject of this lesson: the counter costs 12 per person only if it shares its fixed cost with other services. On its own, for fifteen people, the sum is a different one.
:::

Pix, Brazil's instant payment system, shows the other side. A study by the Bank for International Settlements records that accepting Pix cost merchants 0.22% of the amount on average, against 2.2% for credit cards in Brazil [@duarte2022, p. 7]. The cost per transaction that fell was the **merchant's**. For that to happen, the rules ruled out an interchange fee between institutions and limited what the Central Bank charges to recovering its cost [@bcbvoto2020, p. 2]. Here architecture was the smaller part of the story. The decision about who pays came first.

Three questions for your sheet:

- **What work moved to the customer?** Typing, photographing, waiting in the robot's queue. Their time appears nowhere.
- **Who can no longer manage?** An older person who gave up improves the average: they were expensive. The British manual includes the cost of helping that person precisely so that they do not vanish from the sum.
- **Who holds the small hours?** A cheap architecture with unpaid on-call work is an expensive architecture, with the bill hidden in somebody's sleep.

::: debate Is cutting the cost per transaction a good architecture goal?
**For.** It is concrete, compares options, speaks to finance and reveals waste nobody had seen.

**Against.** It pushes towards the limit of capacity, rewards taking down what is dear and difficult, and can be cut by making the service worse.

**Where each is right.** It works very well for **comparing** designs before choosing and for finding out when to reopen the choice. It works badly as a team's permanent target. For that, it has to walk with three companions on the same row: success rate, response time at the peak and people giving up.
:::

# agora
## Four questions before you open the spreadsheet
The first-pass exercise was a one-line sum. On Monday, the difficulty will come before it. Take these questions to the first conversation, in this order.

1. **"What is a completed transaction, and who says it was completed?"** Write the sentence from the customer's side. "The bill was paid and the receipt arrived" is different from "the server answered 200".
2. **"What volume do we have, what do we expect and what would a bad year look like?"** Insist on all three. If the bad one is missing, write it yourself: half the current one.
3. **"What was the last alteration that arrived late, and what did it cost?"** One alteration with a date and a consequence is worth more than the average of a hundred.
4. **"If we choose wrongly, how much time and money does it cost to leave?"** The answer often decides more than the price.

## Five days to build the sheet
The timings are the lesson's suggestion, for one person with access to the invoices.

- **Day 1.** Gather twelve months of invoices and of completed volume. Mark one point per month, with volume along the bottom and cost up the side. If the points nearly form a straight line, the slope is the variable cost, and where it cuts the axis is the fixed one. Take care: if volume hardly changed over the year, the line teaches nothing.
- **Day 2.** Separate what is people. Ask who is on call and who loses the morning after.
- **Day 3.** Draw the path of the last three alterations, from request to customer, with dates. Mark the longest wait.
- **Day 4.** Build the two lines, find break-even and redo it with a 20% error in each difference.
- **Day 5.** Write down the decision, the review trigger and who will watch the trigger. A trigger with no owner is an ornament.

## The review trigger, written so that it works
"Review at 400,000 transactions", as Fábio asked, is a good start. Four additions make it hard to forget.

| Part | Filled-in example |
|---|---|
| What is measured | completed payments per month, three-month average |
| The value | 400,000, **or** accumulated excess of 30,000 on the bill |
| Why that value | the migration takes 3 months, and break-even is at 500,000 |
| Who watches, and where | Neusa, at month end |
| What happens | a one-hour meeting, with this sheet, within ten days |
| What cancels the trigger | volume falling for three months in a row |

The three-month average stops a December from setting off the alarm. The second value uses the accumulated excess rule, with a third of the price of the migration. The last row is the most forgotten: a trigger also needs to know when it no longer applies.

## How to tell it in five minutes
The finished sheet still needs a conversation. This is the one Davi had with Neusa and the director, in the second meeting.

"Today each completed payment costs us 20 pence on lean and 32 on robust", he began. One number per option, and the unit said out loud.

"And if we grow?", asked the director. "From 500,000 a month, robust wins. With normal estimating errors, that point may lie between 333 and 750 thousand. We expect 350."

"Then why not decide now for the one that wins later?" "Because we would pay 24,000 more a month, starting now, for a volume that does not exist yet. We would rather spend part of that on being able to switch."

Neusa asked what would make the team change its mind. Davi pointed to the trigger, with her name beside it. "And Marli's 30 days?", she recalled. "Eighteen of those days come from the old system, which is hard to test, and they go away with either option. The other twelve are waiting for the release date. Automating delivery is another project, costs 5,000 a month and pays only if the alterations in the queue earn what we imagine."

Notice what he did not do. He did not say "scalable" or "state of the art". He did not present the 900,000 scenario as destiny. And he separated two problems that the meeting was treating as one: **replacing the system does not empty the queue.** Speaking to each audience has its own lesson, [aula:audiencia].

## When not to use it
- **Small, stable volume.** If the whole bill costs less than the meeting, choose the option that is plainest to run.
- **A service that must not fail.** In an emergency system, a low cost per call is a sign of little slack. Decide on availability and accept the bill.
- **A product still looking for customers.** With twenty users, the cost per transaction is enormous and means nothing. What matters is changing quickly.
- **Very different operations in the same denominator.** A payment and a mortgage do not add up. Separate them, or use weights, as [aula:unitario] shows.

## Exercises, from basic to qualifying level

::: exercicio 1. Find the break-even and the elasticity
A digital library receives two proposals for sending books: 3,000 fixed a month plus 0.50 per dispatch, or 9,000 fixed plus 0.20. Today there are 12,000 dispatches. Find break-even, today's cost per dispatch for both and how much each bill rises if dispatches double.
:::

::: solucao
Break-even: $(9{,}000 - 3{,}000)/(0.50 - 0.20) = 20{,}000$ dispatches. Today, the first costs $3{,}000 + 6{,}000 = 9{,}000$, or 0.75 per dispatch. The second, $9{,}000 + 2{,}400 = 11{,}400$, or 0.95. With 24,000 dispatches, the first goes to 15,000, up 67%, and the second to 13,800, up 21%. Those rises are today's elasticities: $6{,}000/9{,}000$ and $2{,}400/11{,}400$. Because cost is a straight line, doubling the volume adds the whole variable part once more.
:::

::: exercicio 2. The fall that is not an achievement
The cost per transaction of a service with 20,000 fixed and 0.10 per transaction fell from 0.20 to 0.15 in a year. Volume went from 200,000 to 350,000. The team wants the credit. How much does it deserve?
:::

::: solucao
Volume alone would take the cost to $20{,}000/350{,}000 + 0.10 = 0.157$. The total fall was 0.05; volume explains 0.043. That leaves 0.007 per transaction, which over 350,000 comes to nearly 2,500 a month. It is a real and small achievement, and it deserves to be stated at that size. Saying "we cut 25%" credits the team with the customers' work.
:::

::: exercicio 3. Prove it
Show that, with cost $F + vN$, the cost per transaction **never** reaches $v$, however large the volume. What does that say about the promise "at scale, the fixed cost disappears"?
:::

::: solucao
The cost per transaction is $F/N + v$. Since $F > 0$ and $N$ is finite, $F/N > 0$, so the value is always greater than $v$. It approaches $v$ as $N$ grows, without getting there. The fixed cost does not disappear: it is diluted. And the promise assumes that $F$ does not change, when in practice it goes up in steps. Each step pushes the curve upwards, and the cost per transaction of a growing company draws a saw blade, not a smooth descent.
:::

::: exercicio 4. The contract that charges for failure
A service charges 0.04 per attempt, whether it succeeds or not. The success rate is 95% in good months and 60% in a bad one. In both cases, 100,000 payments are completed a month. How much does the bill change? What clause would you ask for?
:::

::: solucao
It takes $100{,}000/0.95 \approx 105{,}263$ attempts in the good month and $100{,}000/0.60 \approx 166{,}667$ in the bad one. The bill goes from 4,211 to 6,667, up 58%, with the same result for the customer. The sum assumes that everyone keeps trying until they succeed, which is optimistic.

A possible clause: attempts that fail through the supplier's error are not charged, with the definition of error in writing and measured by a log both parties can see. Another: a cap on the charge per completed payment. Ask your legal team for the wording. Clauses in general are in [aula:sla] and [aula:clausulas].
:::

::: exercicio 5. The price of delivering
A team delivers once a month. Each delivery costs 8,000 in manual tests and on-call work. The alterations that become ready in a month earn, together, 4,000 a month. The director wants weekly deliveries. Find today's ideal interval, the cost of doing what the director asks without changing anything and the value to which the cost per delivery must fall for a week to be ideal.
:::

::: solucao
Today: $T^* = \sqrt{2 \times 8{,}000/4{,}000} = 2$ months. The team already delivers **more often** than the cost recommends. The monthly cost with one delivery a month is $8{,}000 + 2{,}000 = 10{,}000$. With weekly deliveries, taking a week as a quarter of a month, it is $32{,}000 + 500 = 32{,}500$. For $T^* = 1/4$, you need $K = V T^2/2 = 4{,}000 \times 0.0625/2 = 125$.

The number 125 answers the director better than "it cannot be done": a week is possible if delivery stops being an event. The question becomes what it costs to get to 125, and that is an architecture question. What the model ignores is also missing: smaller deliveries fail less or are less trouble to undo, which favours the director.
:::

## A qualifying case: the booking system that works and costs too much
::: exercicio 6. The Boa Consulta network
Boa Consulta, which is fictional, books appointments for 40 low-cost clinics. The current system is its own, with two servers and a team of three. A supplier offers a pay-per-use service. The finance director wants a two-page recommendation by Friday. The facts, all invented:

- **Today:** 48,000 a month, almost all fixed, including 36,000 for people. There are 60,000 appointments booked a month, at 0.80 each.
- **Proposal:** 0.35 per **call** to the service, with no fixed charge. Each booked appointment uses 1.8 calls on average when all goes well.
- **Transition:** 120,000, four months. The supplier says that "the team can be reassigned".
- **Volume:** sales forecasts doubling in two years. Last year it forecast 50% and growth was 12%.
- **Lead time:** 6 days today. At the supplier, requests go into a quarterly queue.
- **Users:** 22% of appointments are booked by telephone by people who do not use the app. The proposal does not cover the telephone.
- **New rule:** in eight months, a regulation will require identity to be confirmed in a different way.

Write the answer. Address these points: (1) the comparable cost per appointment; (2) break-even and its fragility; (3) what lead time does to the decision; (4) who is left out; (5) the recommendation, with a trigger.
:::

::: solucao One defensible answer, with comments
**(1) The comparable figure.** The pay-per-use price is $0.35 \times 1.8 = 0.63$ per booked appointment, not 0.35. But it covers only 78% of appointments. The 13,200 by telephone still need a system and people. Suppose the telephone needs 20,000 a month of the current costs. The new bill would be $46{,}800 \times 0.63 + 20{,}000 = 49{,}484$, against 48,000 today. **There is no saving at the current volume.** The 20,000 assumption has to be checked, and it decides the result.

**(2) Break-even.** Each extra appointment costs almost nothing today and 0.49 on average under the proposal ($0.78 \times 0.63$). Growing makes the proposal **worse**. Break-even exists on the way down: the proposal would win only with fewer than 57,000 appointments, close to today's volume. That turns the sales argument, which uses growth in its favour, upside down. The forecast of doubling weakens in the light of past results, and it is not even needed: with 12% or with 100%, the conclusion is the same. Multiplying by 1.8 assumes that all goes well. On a day of failures, repeated calls become an invoice.

**(3) Time.** The new rule arrives in eight months. The transition uses up four. The queue is quarterly. A delay at any point leaves 40 clinics outside the regulation. Today's 6 days are the asset nobody put in the spreadsheet. The proposal swaps a known lead time for one that depends on others, right before a compulsory change.

**(4) Who is left out.** The telephone is not a remainder. It is 13,200 appointments a month, probably from those who need them most. "Reassigning the team" also needs names: three people who know the system are the reason for the 6 days.

**(5) Recommendation.** Stay with the in-house system for twelve months and comply with the regulation on it. Use the time to reduce dependence on the three people, which is this option's real risk. Ask the supplier for a proposal that charges per completed appointment, includes the telephone and commits to a deadline for legal requirements. **Trigger:** reopen if one of the three people leaves, if the fixed cost has to rise by more than 10,000 a month or if the new proposal arrives. **Price of the recommendation:** carry on paying 48,000 and carry the risk of the small team.

**Another answer also stands:** migrate only after the regulation, starting with five clinics, to measure the true ratio of calls per appointment. It is preferable if there are already signs that someone on the team will leave. What does not stand is comparing 0.35 with 0.80.

**What would change the conclusion.** The real cost of serving people by telephone. A charge per completed appointment close to 0.40. Someone leaving the team before the regulation.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Unit | Compares 0.35 with 0.80 | Converts calls into appointments | Includes the telephone and states the assumption that decides |
| Growth | "We will double, so migrate" | Distrusts the forecast | Shows that growing makes the proposal worse |
| Time | Ignores it | Mentions the 6 days | Links the quarterly queue to the regulation, with dates |
| People | "Reassign" | Mentions the team | Treats the three people as risk and as asset, and does not forget those who ring |
| Decision | No condition | Gives a trigger | States the price of its own recommendation |

## A research project that fits in one semester
**Question.** When a team says that a change of architecture cut the cost per transaction, how much of the cut remains after deducting volume and the general fall in prices?

**Method.** Multiple case study with decomposition. Gather 8 to 12 changes already made, in at least four organisations. For each, obtain twelve months before and twelve after.

**Data.** Monthly invoice by service, completed transactions, the price list of the time and the presentation in which the saving was announced.

**Analysis.** Estimate the fixed and variable parts before the change. Project the cost the old system would have had with the new volume and the new prices. The difference from the observed cost is the effect of the change. Compare it with what was announced.

**Threats to validity.** You only hear of changes somebody wanted to talk about, and those that went wrong vanish. Volume may have grown **because of** the change. Reclassifying a cost from one account to another looks like a saving. And twelve months beforehand with flat volume do not let you separate fixed from variable.

**Ethics.** Invoices and contracts may be confidential. Agree in writing what will be published and show the results to the teams first.

# lembrar
## What is in dispute today
**Pay per use or your own capacity.** The discussion tends to turn into supporting a team. This lesson's cases point to the same place by opposite roads: a small social network, with enormous peaks, saved by paying per use; a company with hundreds of millions of accounts saved by stopping. Both were right, on different sides of break-even. What the public discussion lacks is the cases in the middle and the ones that did not work, because hardly anyone publishes a regret.

**Does speed pay?** DORA says that delivery performance predicts organisational performance [@dora2025]. The study by Peacock and Storer shows the measure rising before the programme that was meant to move it [@peacock2026, p. 755]. The one by Bernardo and colleagues shows a practice aimed at speed that sped up about half the projects in which something changed [@bernardo2023, p. 12-13]. The lesson's reading: speed pays when something worthwhile is waiting, and the job of whoever leads is to know what is in the queue.

**Is the right cost the average or that of the next one?** To decide whether a service sustains itself, the average. To decide whether to accept one more customer, the next one. The Central Bank of Brazil's note estimates the second; the company dashboard shows the first. Many arguments between finance and technology end when each side says which one it is using.

**When the transaction is a task done by artificial intelligence.** An assistant that resolves a request makes several calls to a model, gets it wrong, tries again and sometimes hands the conversation to a person. Almost all the cost is variable, and the success rate changes from week to week. The repeated attempt formula works without alteration: cost per attempt divided by the share resolved, plus the cost of whoever finishes the job when the machine gives up. Halving the price per call does not help if the share resolved falls with it. This reading is the lesson's; measuring the quality of these systems begins in [aula:avalnaoteste].

## Three open questions and how to investigate each
::: aberto Does architecture cause the difference in productivity?
**Why it is open:** Sturtevant found large differences in one company [@sturtevant2013, p. 9]; Paudel and colleagues found results that change sign from one component to another [@paudel2024].
**Method:** follow components that were reorganised, comparing them with similar components that were not, before and after.
**Data:** time from request to delivery, defects and people involved, by component and by month.
**Threat:** teams reorganise whatever bothers them most, and whatever bothers them most would improve a little anyway.
**What would change the conclusion:** if the similar components improve equally, the cause was something else, such as new people or fewer requests.
:::

::: aberto How do you stop a cheap system from being a fragile one?
**Why it is open:** Bronson and colleagues treat building systems that withstand metastable failures not yet known as an open problem [@bronson2021]. Theory is on its way: Peter Alvaro and colleagues compute recovery time from a model and report that it grows fast near the danger zone [@alvaro2025, p. 1]. Ali Farahbakhsh and colleagues challenge the definition itself, because there are failures of this kind without overload [@farahbakhsh2026, p. 1]. Neither puts cost per transaction in the sum.
**Method:** controlled overload tests, in a separate environment, at rising levels of use.
**Data:** the volume at which the system stops recovering on its own, and the cost per transaction at that point.
**Threat:** the test environment lacks the variety of real customers.
**What would change the conclusion:** if the point of no return always lies far from the point of lowest cost, the tension between the two is smaller than this lesson assumes.
:::

::: aberto What is being able to swap a part worth?
**Why it is open:** this lesson calculated a ceiling with three invented scenarios. In this search we did not find companies that had later measured whether the option to switch was used.
**Method:** collect decision records from five years ago that mention "making a future switch possible" and see what happened.
**Data:** cost of keeping the separation, switches made, switches postponed.
**Threat:** those who did not switch may have been lucky rather than wrong.
**What would change the conclusion:** if almost no option is ever used, modularity has to be justified by everyday change, not by the great switch.
:::

## Take this with you on Monday
Choose a service and write five lines:

1. What the customer considers completed.
2. The month's total cost divided by that, at three volumes: half, today's and double.
3. The last alteration that arrived late, with the date of the request and the date it became useful to someone.
4. The volume at which you would change your mind, with a 20% error either way.
5. Who will watch that volume, and on what day of the month.

If a line stays blank, you have found your next job. The most revealing is usually the fifth.
