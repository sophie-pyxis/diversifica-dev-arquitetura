# ideia
## A bank sells time, and time can be called back
The first pass showed two questions: does the bank get through a bad month? And is the money that funds it likely to stay? Before measuring, it is worth understanding why anyone would build a business that needs those questions.

The bank takes money from people who want to be able to withdraw today, and lends to people who will pay over years. This gap is called **maturity transformation**. It looks reckless. It is the service.

Douglas Diamond and Philip Dybvig explained this in 1983 with a short story, which Diamond himself later retold with numbers [@diamond2007, p. 191-193]. A hundred people have 1 each. The best investment available is worth 2 if left for two years and only 1 if undone in the first. Each person has a one in four chance of needing the money early and does not know who it will be. Alone, an unlucky person gets 1. A lucky one gets 2.

A bank gathers the hundred and promises something else: 1.28 to those who leave in the first year and 1.81 to those who wait. If only 25 leave early, the sum works. The unlucky get more than they would have had alone. The lucky get a little less. It is insurance against haste, paid for by those who were in no hurry.

::: definicao Creating liquidity
A bank **creates liquidity** when it offers a deposit that can be undone at a smaller loss than the asset behind it. Money in the account is more liquid than the loan on the other side of the balance sheet.
:::

That last sentence is the cause of everything that follows. If everyone wants to leave, it cannot be done: the asset behind does not turn into cash at the same speed. Fragility is not a manufacturing fault that a good manager repairs. It comes with the service.

## The same bank has two possible futures
In the model, there are two stable situations. If each person thinks only 25 will leave, those who do not need the money stay, because 1.81 is more than 1.28. The forecast comes true. If each person thinks nearly everyone will leave, the best thing is to leave too, because whoever is last gets nothing. That forecast also comes true. Diamond calls it a self-fulfilling prophecy [@diamond2007, p. 196].

Notice what did **not** change between the two futures: the loans, the management, the capital. What changed is what each person thinks the others think. The article adds a delightful detail about old banks: it made sense to have a large lobby and fast tellers, because a queue reaching the pavement tells passers-by that a run is on [@diamond2007, p. 197].

The model has a limit that should be stated early. It shows that a run **can** happen at a healthy bank. It does not say how often. Historical research suggests that most failures begin with real losses, and that debate is in [aula:bancocapital]. Here the question is another one: given that money can leave, how do you measure the exit and prepare for it?

## Why not keep everything in cash
The question is old and serious. If fragility comes from lending out deposits, one way out would be to forbid it. The bank would keep every pound in cash or short government securities, and loans would be made by another kind of company, with money from people willing to wait. The proposal has a name, the **narrow bank**, and it returns with every crisis. David Miles and colleagues describe it as one end of a line: a bank with 100% liquidity at one end, and one funded only by capital at the other [@miles2011, p. 5].

The model of the hundred people shows the price. With everything in cash, nobody runs, and nobody receives 1.28 or 1.81. The insurance against haste disappears together with the danger. Whoever needs money early is back to 1. The debate, then, is not between safety and carelessness. It is about **how much** of this insurance society wants to buy and who pays when it fails.

The LCR is an answer halfway along. It does not forbid maturity transformation. It asks the bank to have enough at hand for a scare of an agreed size. The NSFR limits how much of the transformation may rest on very flighty money. Neither puts an end to runs, and anyone who promises that is selling something else.

## Four clocks that go by the same name
"Liquidity" comes up in conversations about hours, weeks and years. Each horizon has a measure, and one does not answer for another.

| Horizon | Question | Usual measure |
|---|---|---|
| Today, hour by hour | Do I have the balance for the 11 o'clock payment? | **Intraday** position |
| Days | On which day does the money run out, if it leaves quickly? | Survival horizon, in the bank's own test |
| 30 days | Does what I can sell cover the net outflow of a bad month? | **LCR** |
| A year | Does the source of the money match what it funds? | **NSFR** |

The LCR does not cover the first line. The standard itself warns that its scenario leaves out liquidity needs within the day, expected or not [@bcbs238, § 41]. The second line escapes too, as you will see in "Watch it unfold": two banks with the same LCR may run out of cash on very different days.

## The two definitions, with the symbols in place
Write $H$ for the stock of high-quality liquid assets, already with the discounts in the rule. Let $S$ be the sum of outflows in the scenario and $E$ that of inflows.

$$ \text{LCR} = \frac{H}{S - \min(E,\; 0.75\,S)} \qquad\qquad \text{NSFR} = \frac{\text{stable money available}}{\text{stable money required}} $$

Each letter is a sum of balances multiplied by factors. In the LCR, a deposit's factor is the share that **leaves** in 30 days. In the NSFR, the factor is the share that **stays** for a year. An insured retail deposit leaves at 5% in the first and counts at 95% in the second. Both numbers come from the same idea, seen from opposite sides.

The two ratios differ in nature. The LCR speaks of an **event**: a month of stress. The NSFR speaks of a **structure**, and its denominator describes no crisis at all. It asks how much of the assets would go on needing funding over the year [@bcbs295, p. 2-3].

## Why these rulers appeared only after 2010
Capital had had a world standard since 1988. Liquidity had not. The crisis that began in 2007 showed the price of that gap. The Basel Committee wrote that many banks got into trouble **even though they met the capital requirements**, because they did not look after their liquidity [@bcbs295, p. 1]. Money that seemed plentiful and cheap vanished in weeks.

The LCR came in by stages: 60% in January 2015 and 10 points more each year, up to 100% in 2019 [@bcbs238, § 10]. The NSFR was left for 2018.

Brazil climbed the same steps, starting in October 2015 with eight banks. The Committee's assessment gave the Brazilian rules the highest grade in both cases, after adjustments made during the assessment itself [@rcapbr2017, p. 6 and 8; @rcapbr2019, p. 3]. It also contains a fact that often goes unnoticed: the central bank had been following banks' liquidity **every day since 2002** [@rcapbr2017, p. 8]. The international ruler arrived in a place that already had a lookout.

What changes now is the reach. From 2027, the requirements extend to medium-sized banks and, in a simplified version, to some of the small ones. That is why this lesson also matters to people who do not work at a giant bank.

# imagine
## What the water tank shows and what it hides
**Where it works.** Counting the rain only in part, and separating what is stored from the source for a whole year, is exactly the split between the LCR and the NSFR.

**Where it misleads.** The family does not open the taps wider because it heard that the water is running out. Depositors do. The outflow of water depends on use, and the outflow of money also depends on the rumour about the outflow of money. Besides, stored water does not lose volume when many people use it at once. A security loses value when many banks sell it on the same day.

**What it hides.** The tank does not say at what **time** the tap is opened. A house with water for a whole day still runs dry at seven in the morning, if everyone showers together. The LCR has the same blind spot: it adds up the month and does not look at the day.

# preveja
## Five intuitions that fail in the sum
**"If I receive more, the ratio improves."** It improves up to a point and then stops. In the first-pass case, accepted inflows stopped at 48.75. If Dora brought in another 20 of instalments, the LCR would still be 92%. The cap cuts off all the excess.

**"A large deposit is a good deposit."** The Brazilian rule treats size as a sign of flight, not of strength. A person with less than BRL 1.5 million at the bank, outside the stable group, has an outflow of 10%. Above that, the expected outflow doubles, to 20% [@circ3749, art. 13]. Those with a lot to lose pay more attention and have more options.

**"Thirty days is the time I have to act."** Thirty days is the size of the sum. The clock of a real case is usually another one. In March 2023, Silicon Valley Bank lost 25% of its deposits in one day [@cipriani2026, p. 1].

**"If I pay off the debt, my ratio improves."** It depends. Using cash to clear a debt shrinks both parts of the fraction. The section "Watch it unfold" proves when the result goes up and when it goes down, and the answer explains a curious habit of banks at the end of a quarter.

**"If I pass the NSFR, flight is unlikely."** The NSFR of Credit Suisse stood at 117% at the end of 2022, after the first great wave of withdrawals had already happened [@bcbs2023, p. 24-25]. The ratio never fell below 100%. It measures how sources match uses over an ordinary year, and not the fear of one week.

## Specialists also push the outflow further away
Silicon Valley Bank's own test assumed that a material share of withdrawals, in a crisis, would come only between day 31 and day 90. Supervisors found the assumption poorly supported: pulling that share inside the 30 days raised the expected outflow by up to 27 billion dollars [@barr2023, p. 58-59].

The assumption had a convenient effect. A withdrawal on day 31 does not show up in any 30-day measure. When an assumption improves the number and nobody can say where it came from, treat it as the first suspect. This holds for forecasts of cost, time and demand, and it is the subject of [aula:premissas].

# rodar
## A run among a hundred people, with the exact turning point
Go back to the bank of the hundred people. It promises 1.28 to those who leave now. What those who wait receive depends on how many leave.

```python rodar
PROMISE = 1.28  # what each person gets by leaving today
GROWS = 2.0  # what each 1 that stays is worth later


def those_who_wait(leaving, total=100):
    left = total - PROMISE * leaving
    if left <= 0 or leaving == total:
        return 0.0
    return left * GROWS / (total - leaving)


print("leave  those who wait get  better")
for leaving in (25, 40, 56, 57, 70, 79):
    value = those_who_wait(leaving)
    better = "stay" if value > PROMISE else "leave"
    print(f"{leaving:4} {value:19.2f}  {better}")
```

Between 56 and 57 people, the best answer changes. Below that, waiting pays more. Above it, leaving pays more, and each person who leaves makes leaving even more sensible for the next.

::: teorema The turning point
If the promise to those who leave early is $c$, with $1 < c < R$, and each unit that stays is worth $R$ at the end, waiting is better than leaving as long as the fraction $f$ of those who leave is below
$$ f^{*} = \frac{R - c}{c\,(R-1)} $$
:::

::: demonstracao
Out of each 1 deposited, $1 - cf$ remains after the withdrawals, and it grows to $R(1 - cf)$ to be shared among $1 - f$. Those who wait receive $\frac{R(1-cf)}{1-f}$. This is more than $c$ when $R - Rcf > c - cf$, that is, $R - c > cf(R - 1)$. Divide by $c(R-1)$, which is positive.
:::

With $R = 2$ and $c = 1.28$, this gives 0.5625, the same number as in the article [@diamond2007, p. 197]. The formula has a useful reading. The more generous the promise to those who leave early, the smaller the crowd needed for a panic. A bank that offers instant redemption with the full return has bought a customer and sold a piece of its own calm.

```svg alt="Chart: the amount received by those who wait falls from 1.81, with 25 leaving, crosses 1.28 near 56 people and reaches zero before 79" legenda="Read from left to right. The blue line is what remains for those who wait. While it stays above the yellow one, nobody has a reason to run. After the white dot, each person who leaves gives the next one a better reason to leave."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="128.5" y="24" width="103.125" height="206" rx="0" fill="#12302a" /><rect x="231.625" y="24" width="144.375" height="206" rx="0" fill="#33191d" /><path d="M46 24V230H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M128.5 104.6H376.0" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><polyline points="128.5,52.3 136.8,54.8 145.0,57.5 153.2,60.4 161.5,63.6 169.8,66.9 178.0,70.6 186.2,74.6 194.5,78.9 202.8,83.7 211.0,88.9 219.2,94.7 227.5,101.1 235.8,108.2 244.0,116.3 252.2,125.5 260.5,135.9 268.8,148.0 277.0,162.1 285.2,178.7 293.5,198.6 301.8,223.0 303.8,230.0 372.7,230.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="372.0" y="94.56" font-size="15" text-anchor="end" fill="#facc15">leaves now: 1.28</text><text x="135.1" y="42.620000000000005" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">waits</text><text x="179.98" y="216" font-size="15" text-anchor="middle" fill="#34d399">waiting wins</text><text x="310.0" y="50" font-size="15" text-anchor="middle" fill="#fb8b8b">running wins</text><circle cx="231.6" cy="104.6" r="6" fill="#e6edf3"/><text x="128.5" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">25</text><text x="230.79999999999998" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">56</text><text x="368.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="36" y="137" font-size="15" text-anchor="end" fill="#a9b7c6">1</text><text x="36" y="39" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><text x="212" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">how many people leave today, out of 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M128.5 52.6L231.6 104.6L303.7 230"/></circle></svg>
```

Deposit insurance acts here in an elegant way. If the amount due to those who wait is guaranteed, the falling line stops falling, and nobody has a reason to run. In the perfect case, the insurance is never used. It costs watchfulness, because people who are covered stop looking, and that bill is in [aula:bancocapital].

## The same LCR with three different endings
Take Banco Alameda's sheet and give it the repair from the lesson's first option: 18 in liquid assets. The LCR goes to 111%. Now spread the same outflows and the same inflows over different days.

```python rodar
def runs_out(cash, outflows, inflows):
    for day, (out, into) in enumerate(zip(outflows, inflows), 1):
        cash += into - out
        if cash < 0:
            return f"runs out on day {day}"
    return f"reaches the end with {cash:.2f}"


def spread(total, days=30):
    return [total / days] * days


calm = spread(65)
fast = [13.0] * 3 + spread(26, 27)
in_steadily = spread(48.75)
in_at_end = [0.0] * 29 + [48.75]

print(f"LCR: {18 / (65 - 48.75):.0%} in all three cases")
cases = [
    ("same outflow every day", calm, in_steadily),
    ("fast outflow", fast, in_steadily),
    ("inflow only at the end", calm, in_at_end),
]
for name, outflows, inflows in cases:
    print(f"{name}: {runs_out(18, outflows, inflows)}")
```

All three banks would report the same ratio. One gets through the month. Another runs out of money on the second day. The third holds for little more than a week, because the money due to come in arrives only at the end.

The standard knows about this hole. It asks the bank to watch for mismatches **within** the 30 days and to have assets to cover each of them [@bcbs238, § 16]. It is a request, and it does not enter the ratio. Whoever reads only the ratio never finds out.

::: experimento Find the day your money runs out
Change the speed: instead of 13 a day for three days, use 6 a day for five and spread the rest. Then raise the cash until the fast bank reaches the end. How much cash did it take? What LCR would that give? The distance between that number and 100% is the amount of trust the ratio places in customers' calm.
:::

## The average rate hides how many people it stands for
The sheet says "40% would leave". The number holds for a crowd of small companies and also for three enormous ones. The two banks have the same LCR and very different risks.

Suppose each customer has a 20% chance of leaving in the month and the bank holds a reserve for 25%. The program works out the chance of outflows going past the reserve in two situations. In the first, each customer decides alone. In the second, in one month out of ten, everyone hears the same rumour, and the chance of each one leaving goes to 65%. The average is still 20%.

```python rodar
from math import comb


def go_past(limit, n, p):
    """chance that more than `limit` of n customers leave"""
    cut = int(limit * n + 1e-9)
    up_to = sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(cut + 1))
    return 1 - up_to


print("customers  each alone  all hear the same rumour")
for n in (10, 100, 1000):
    alone = go_past(0.25, n, 0.20)
    rumour = 0.9 * go_past(0.25, n, 0.15)
    rumour += 0.1 * go_past(0.25, n, 0.65)
    print(f"{n:9} {alone:11.1%} {rumour:26.1%}")
```

In the middle column, safety comes from numbers. With ten customers, the reserve fails in one month out of three. With a thousand, practically never. This is the law of large numbers working free of charge for the retail bank.

The last column undoes the comfort. When there is a piece of news that everyone reads, going from a hundred to a thousand customers helps hardly at all. The risk stops at 10%, which is the chance of the rumour. **Spreading customers protects against bad luck, and not against a shared subject.** Ten thousand accounts of companies in the same industry, advised by the same investors, can behave like a single account.

Diamond already pointed to the way out: diversified sources of money help if no single piece of information is seen by a large number of them [@diamond2007, p. 197]. To measure this, count more than customers. Count the **industries, advisers, regions and channels** along which news travels.

## When paying a debt worsens the ratio
Selma has 1 million in cash and can clear a debt of the same amount. Does the LCR go up or down?

::: teorema The rule of the inverse
Assume inflows below the cap. A bank uses $x$ of its liquid assets to clear a debt whose outflow factor is $\alpha$. The LCR goes up if, and only if, before the payment
$$ \text{LCR} > \frac{1}{\alpha} $$
:::

::: demonstracao
Before, $\text{LCR} = H/N$, where $N$ is net outflows. After, it is $\frac{H - x}{N - \alpha x}$. The new value is larger when $(H - x)N > H(N - \alpha x)$, that is, $-xN > -\alpha x H$, or $\alpha H > N$. As $N > 0$, this is the same as $H/N > 1/\alpha$.
:::

Two cases tell the whole story.

**Debt that leaves entirely** ($\alpha = 1$), such as a loan from another bank due this week. If the LCR is above 100%, paying **improves** the ratio. If it is below, paying **worsens** it. A comfortable bank can lift the number on the eve of the report by clearing this kind of debt, and borrow it again the following week.

**A retail deposit** ($\alpha = 0.10$). The ratio would go up only if it were already above 1,000%. In practice, every withdrawal by an ordinary customer pushes the LCR down.

Read the second case again. Liquid assets exist to pay withdrawals. Paying withdrawals lowers the ratio. The more the bank uses the reserve for its purpose, the worse it looks. The standard foresees this and says that, under stress, falling below 100% is acceptable [@bcbs238, § 17]. The Brazilian rule says the same [@cmn5296, art. 6, § 2]. Whether anyone believes it when the pressure comes is another matter, and it is in "Break it on purpose".

The Alameda of the sheet is above the inflow cap, and there the sum changes: only a quarter of each outflow enters the divisor. The threshold becomes $4/\alpha$. The same proof works, with $\alpha/4$ in place of $\alpha$.

# linhas
## Line 1 has three levels, discounts and two caps
"Assets that turn into cash quickly: 15" looks like a balance. It is the outcome of a filter. The Brazilian rule sorts assets into levels and discounts those that may lose value when sold [@circ3749, art. 6 to 9].

| Level | Examples | How much counts | Cap on the total |
|---|---|---|---|
| **1** | Cash, free reserves at the central bank, federal government bonds | 100% | no cap |
| **2A** | Bonds of companies with a very high rating and frequent trading | 85% | levels 2A and 2B together: 40% |
| **2B** | Shares in the main indices, bonds of companies with a middling rating | 50% or 75% | on its own: 15% |

The caps exist because company securities become harder to sell exactly when the market takes fright. Their effect is strong and seldom remembered. If level 2 may not exceed 40% of the total, the total may not exceed $N_1/0.6$, where $N_1$ is level 1. Each pound of level 1 "releases" at most 67 pence of level 2.

```python rodar
def stock(n1, n2a, n2b):
    a, b = 0.85 * n2a, 0.50 * n2b
    b = min(b, 15 / 85 * (n1 + a), 15 / 60 * n1)
    a = min(a, 2 / 3 * n1 - b)
    return n1 + a + b


cases = [
    ("starting point", 100, 40, 20),
    ("40 more of level 2A", 100, 80, 20),
    ("another 40 of 2A", 100, 120, 20),
    ("10 more of level 1", 110, 120, 20),
]
for name, *held in cases:
    has, counts = sum(held), stock(*held)
    print(f"{name:20} has {has:3}, counts {counts:5.1f}")
```

Compare the second line with the third. The bank bought another 40 in good securities, and the stock did not move. In the fourth, 10 of level 1 adds 16.7. A treasury that does not know the cap buys the wrong asset, with good intentions and a high rating.

```svg alt="Three stacks. At the start, 144 counts. With 40 more of level 2A, 166.7 counts and a small part is left out. With another 40, 166.7 still counts and 45.3 is left out" legenda="Values after the discounts, from the program above. The blue block sets the height of the rest: above it, at most two thirds of its size. The dashed part cost real money and adds nothing to the ratio."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="24" y="135.0" width="92" height="113.5" rx="3" fill="#1d5fa8" /><text x="70" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">100</text><rect x="24" y="95.9" width="92" height="37.6" rx="3" fill="#0f766e" /><text x="70" y="120.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">34</text><rect x="24" y="84.4" width="92" height="10.0" rx="3" fill="#8a6d12" /><text x="70" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">start</text><text x="70" y="292" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">counts 144</text><rect x="150" y="135.0" width="92" height="113.5" rx="3" fill="#1d5fa8" /><text x="196" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">100</text><rect x="150" y="69.8" width="92" height="63.7" rx="3" fill="#0f766e" /><text x="196" y="107.4" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">56.7</text><rect x="150" y="58.3" width="92" height="10.0" rx="3" fill="#8a6d12" /><rect x="150" y="45.3" width="92" height="11.0" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="196" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">+40 of 2A</text><text x="196" y="292" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">counts 166.7</text><rect x="276" y="135.0" width="92" height="113.5" rx="3" fill="#1d5fa8" /><text x="322" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">100</text><rect x="276" y="69.8" width="92" height="63.7" rx="3" fill="#0f766e" /><text x="322" y="107.4" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">56.7</text><rect x="276" y="58.3" width="92" height="10.0" rx="3" fill="#8a6d12" /><rect x="276" y="6.2" width="92" height="50.1" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="322" y="37.2" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">45.3</text><text x="322" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">+40 more</text><text x="322" y="292" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">counts 166.7</text><rect x="24" y="310" width="12" height="12" rx="0" fill="#1d5fa8" /><text x="41" y="322" font-size="15" text-anchor="start" fill="#e6edf3">level 1</text><rect x="116" y="310" width="12" height="12" rx="0" fill="#0f766e" /><text x="133" y="322" font-size="15" text-anchor="start" fill="#e6edf3">2A</text><rect x="172" y="310" width="12" height="12" rx="0" fill="#8a6d12" /><text x="189" y="322" font-size="15" text-anchor="start" fill="#e6edf3">2B</text><rect x="228" y="310" width="12" height="12" rx="0" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" /><text x="247" y="322" font-size="15" text-anchor="start" fill="#fb8b8b">does not count</text></svg>
```

There is a filter that no table shows. To count, the asset must be **free**, not serving as collateral for another operation. It must be under the control of those who look after liquidity. And the bank must know how to sell it in practice, with systems and procedures ready, and test this from time to time [@bcbs238, § 29-33]. The case of Silicon Valley Bank, further on, is the story of excellent securities that did not reach the right place in time.

In Brazil, part of the reserve requirement also enters level 1, with limits of its own [@circ3749, art. 6]. It is an important local detail: money held at the central bank vanishes from day-to-day cash and reappears in the ratio.

## Lines 2 and 3 ask who the person is, not how much they have
The outflow rate is the most debated part of the LCR. The table brings together the full version and the simplified one, which will apply to smaller institutions from July 2027. It was read on 28 December 2026 and sums up rules with many conditions [@circ3749, art. 12 to 18; @bcb614, art. 8 and 12].

| Whose money it is | LCR | LCRS |
|---|---|---|
| A person with insurance and a strong tie to the bank | 5% | 6.5%, for the insurance |
| A person lacking one of the two | 10% | 13%, without insurance |
| A person with BRL 1.5 million or more | 20% | 25% on what exceeds it |
| A company that runs its cash through the bank | 25% | no line of its own |
| Another non-financial company | 40% | 40% |
| A company fully covered by insurance | 20% | 20% |
| Banks, funds and others | 100% | 100% |

A "strong tie" is defined with criteria a system can check: an account held for at least three years and the use of another product, or a salary or pension paid there [@circ3749, art. 12]. The rule turned an idea from psychology, loyalty, into two columns in a table. If the customer record does not hold the date the account was opened, the loyal customer is treated as disloyal and costs twice the reserve.

Where do the numbers come from? The standard says the scenario gathers shocks experienced in the crisis that began in 2007 [@bcbs238, § 20]. They are negotiated calibrations drawn from few cases, at banks in other countries. They are not measurements of your customers. The text itself treats the ratio as a minimum and asks each bank to build scenarios of its own [@bcbs238, § 21].

## Line 4 charges for the promise
An unused credit line is an option given away free. Whoever holds it decides when, and the customer's bad moment tends to coincide with the bank's.

The rule separates two kinds. A **credit line** is a limit for spending: 5% for retail, 10% for a non-financial company. A **liquidity line** is a limit for paying another debt that is falling due: 5% and 30% [@circ3749, art. 26]. The same contract may change category according to its purpose. So the purpose has to be in the data, not only in the text of the contract.

These rates cover limits the bank cannot cancel whenever it likes. Those it can cancel at any time, without conditions, enter at 2% [@circ3749, art. 27]. Before cancelling limits to improve the ratio, as in the third option of the first pass, find out which group they are in. The cut may frighten thousands of customers to save two pence in the pound.

## Lines 5 and 6 guarantee a floor
The instalments Dora was defending go through another discount before the cap. The rule accepts only loans that are up to date and, in retail, counts half of what falls due in the month, because it assumes the bank will go on lending so as not to lose the customer [@circ3749, art. 32 and 33]. The 60 on the sheet should be read as already after that cut. On what is left, the 75% cap acts, and it has a consequence worth remembering.

::: teorema The quarter nobody can remove
If $\text{LCR} \ge 100\%$, then $H \ge 0.25\,S$. And, when inflows exceed 75% of outflows, one more inflow does not change the ratio.
:::

::: demonstracao
Accepted inflows are $\min(E, 0.75S) \le 0.75S$. So net outflows are at least $0.25S$. If $\text{LCR} \ge 1$, then $H \ge 0.25S$. If $E \ge 0.75S$, the minimum is $0.75S$ and does not depend on $E$.
:::

The bank may have the best instalments in the world and still has to hold, on its own account, a quarter of what could leave. The rule protects against one particular kind of optimism: that other people's money arrives on time.

The second half of the theorem serves as a quality alarm. If yesterday's LCR and today's are equal and inflows changed a lot, the bank is at the cap. A dashboard that does not say so leads the team to chase instalments that do not count.

## The full sheet, with the Brazilian factors
Put the pieces together in a single case. The bank is fictional, the balances are invented and in millions, and the factors are those of the full version.

| Item | Balance | Factor | Result |
|---|---|---|---|
| Free government bonds | 90 | 100% | 90.0 |
| Government bonds pledged as collateral | 30 | does not count | 0.0 |
| Company bonds, level 2A | 20 | 85% | 17.0 |
| **Stock $H$** | | | **107.0** |
| People, strong tie and insurance | 600 | 5% | 30.0 |
| Other people, up to BRL 1.5 million | 300 | 10% | 30.0 |
| People with more than BRL 1.5 million | 100 | 20% | 20.0 |
| Companies that run their cash there | 80 | 25% | 20.0 |
| Other companies | 120 | 40% | 48.0 |
| Other banks | 10 | 100% | 10.0 |
| Retail limits that cannot be cancelled | 200 | 5% | 10.0 |
| **Outflows $S$** | | | **168.0** |
| People's instalments due, up to date | 90 | 50% | 45.0 |
| Due from other banks | 25 | 100% | 25.0 |
| **Inflows $E$**, below the cap of 126 | | | **70.0** |

The ratio is $107/(168 - 70) = 109\%$. Now touch three cells and see what each one is worth.

**The collateral.** The 30 in tied-up bonds would take the ratio to 140%, if they were released. The largest gain on the sheet is not in buying anything. It is in freeing what already belongs to the bank.

**The customer record.** Suppose half of the 600 in the first group has no opening date recorded and has to go to 10%. Outflows rise by 15, and the ratio falls to 95%. An empty field put the bank below the minimum.

**The large customer.** People with high balances and the companies at the 40% factor add up to 220. They are 18% of the money raised and account for more than 40% of outflows. That is where one conversation pays more than a campaign.

## How much to hold above the minimum
Meeting 100% is the rule. Working at exactly 100% is imprudent, because any bad Tuesday brings the ratio down. How much more?

Securities that sell quickly earn less than loans. The difference, per pound held, is the **cost of carry**. On the other side is the cost of running short: selling in a hurry, borrowing at a high price, losing customers.

::: teorema The size of the cushion
Let $c$ be the cost of carrying each pound of reserve for one period and $k > c$ the cost of each pound that falls short. Let $D$ be the outflow of the period, uncertain. The reserve $H$ that minimises the average cost satisfies
$$ \Pr[D > H] = \frac{c}{k} $$
:::

::: demonstracao
Raise the reserve by one pound. The cost of carry goes up by $c$, for certain. The cost of running short falls by $k$, but only when the outflow goes past $H$, which happens with chance $\Pr[D > H]$. It is worth raising the reserve while $k\,\Pr[D > H] > c$. As that chance shrinks when $H$ grows, the stopping point is equality. We assume $D$ is continuous, so that equality is possible.
:::

This is the classic sum for anyone deciding how much bread to bake without knowing how many customers will come. If carrying costs 1% a year and running short costs 20%, the best reserve lets a shortage happen in 5% of years. If the board thinks 5% is too much, it is saying that running short costs more than 20%. The formula turns a clash of temperaments into a question with a number: **what does a day without money really cost?**

The model has a limit that is also the justification for the rule. The cost $k$ that the bank sees is **its own**. When a bank fails, others pay. Whoever does the sum alone chooses a reserve too small for everyone. The legal minimum exists to cover that difference.

## The NSFR from the inside: the same sum, with time in place of panic
In the NSFR, each source gets an **available** factor, and each asset, a **required** factor. Some values from the international standard [@bcbs295, p. 4-10]:

| Source | Stays | Asset | Requires |
|---|---|---|---|
| Capital and debt beyond a year | 100% | Cash and reserves at the central bank | 0% |
| Stable retail, below a year | 95% | Free government bond | 5% |
| Less stable retail | 90% | Loan of up to a year | 50% |
| Non-financial company, below a year | 50% | Long, low-risk mortgage | 65% |
| Another bank, below six months | 0% | Other long loans up to date, in general | 85% |

The factors in the first-pass challenge came from here, rounded.

Read the table as a list of incentives. Lending to a company for eleven months requires 50. For thirteen, 85. Swapping a company deposit for a retail one gains 40 points. The NSFR pushes the bank towards short lending and towards ordinary people for funding. The first push can make long-term investment dearer. It is an effect to watch, and the standard says it tried to calibrate the factors so as to preserve credit to the economy [@bcbs295, p. 3].

Do the sum with the same bank as in the sheet above. It raised 1,210 and has 150 of capital. On the other side, besides the 140 in securities, it has 300 in loans of up to a year and 920 in long loans. The pledged bonds come back within six months, and so count as free. All the figures are invented.

- **Available:** $150 + 600 \times 0.95 + 400 \times 0.90 + 200 \times 0.50 + 10 \times 0 = 1{,}180$.
- **Required:** $120 \times 0.05 + 20 \times 0.15 + 300 \times 0.50 + 920 \times 0.85 = 941$.
- **NSFR:** $1{,}180/941 = 125\%$.

Now compare two changes. In the first, the bank swaps the 300 in short loans for long ones. The NSFR falls to 113%, and the LCR hardly notices on the day. In the second, it loses 300 in deposits from loyal customers and replaces them with money from other banks due within the month. The NSFR falls to 95%, and the LCR plunges from 109% to 28%. The first change is a lending decision, and it shows slowly. The second is a change of source, and it shows in both. Whoever follows only one of the ratios sees half the story.

The Brazilian version applies to segment S1 and requires at least 100% at all times [@cmn4616, art. 2 and 3]. Notice the difference in wording: the LCR allows a fall under stress. The NSFR demands permanent compliance and, if it falls short, a plan to return.

Vanessa Cardoso and colleagues, at the University of Brasília, built a similar measure for 184 Brazilian institutions between 2002 and 2014. Structural liquidity fell when the base interest rate and country risk rose. It grew with reserve requirements [@cardoso2019, p. 252]. The data predates the requirement and uses balance sheets, with less detail than the official calculation. It suggests that a bank's structure changes with the climate of the economy, even if nobody in the treasury decides anything.

## Who has to comply, and from when
The first pass gave the dates. Here is what they demand, in the wording of 28 December 2026.

| Institution | Measure | Minimum |
|---|---|---|
| S1, from 10% of GDP in size, or highly international | LCR | 100% |
| S2, from 1% to less than 10% of GDP | LCR | 90% in the first half of 2027; then 100% |
| S3 and S4 that take money from the public | LCRS | 70% from July 2027 to June 2028; then 100% |
| S1 | NSFR | 100% |

The definition of the segments is in Resolution 4,553 [@cmn4553, art. 2]. The limits are in 5,296, already amended in November 2026 [@cmn5296, art. 6 and 8]. The rule says the limit must be observed **daily**, and that the central bank must be told at once if non-compliance is expected [@cmn5296, art. 6, 8 and 9]. "Expected" is a strong word: the duty begins before the fall.

Institutions in S3 and S4 that take no money from the public today may be exempt from the minimum until the end of 2029, if they give notice in time. They still have to **calculate** it every day [@cmn5296, art. 8, § 4 and 5]. Anyone who thought they were outside the data project is not.

## Who pays for the reserve inside the bank
The reserve has a cost, and the cost has a cause. The cause is the kind of money each area brings in. If nobody charges for it, the area that raises flighty money looks cheaper than it is.

Let $r$ be the rate paid to the customer, $\alpha$ the outflow factor of that deposit and $c$ the cost of carrying a pound of liquid assets. Each pound raised obliges the bank to hold about $\alpha$ in assets that earn less. The true cost is

$$ r + \alpha\, c $$

With $c = 2\%$ a year, compare two invented proposals. A company accepts 10.0%, with a factor of 40%: it costs $10.0 + 0.8 = 10.8\%$. A group of retail customers asks for 10.4%, with a factor of 10%: it costs $10.4 + 0.2 = 10.6\%$. The money that looked dearer is the cheaper one. The order flips whenever the gap in rates is smaller than $c$ times the gap in factors.

The same sum applies to a credit limit. A limit of 1,000 that cannot be cancelled, with a factor of 5%, ties up 50. At 2% a year, it costs 1 a year, even if the customer never uses it. If the product team hands out limits as a courtesy, someone is paying.

The sum simplifies: it ignores the inflow cap and treats $c$ as fixed. It serves for the right conversation, which is between those who sell and those who hold. The technical name is **funds transfer pricing**. The human effect is that the treasury stops being the area that only says no.

## Falling below is allowed; keeping quiet is not
What happens to those who do not comply? The answer surprises anyone who expects an automatic fine.

The rule accepts that the ratio may fall in a period of stress. In return, it demands a sequence of explanations [@cmn5296, art. 9 to 11]. The bank gives warning as soon as it **expects** the fall. It states the reasons and separates its own from those of the market. It presents its contingency plan, which should already be ready, and a recovery plan with a deadline. From then on, it sends a report **every day** until it is back.

The central bank may ask for assets to be sold, for funding to be changed, for new lending to be reduced, or set a deadline for recovery. It may do so in normal times as well.

Read the list as a system specification. Whoever can produce the ratio only at the month-end close cannot give warning "at once". Whoever does not keep the series by cause cannot separate what is their own from what is the market's. An obligation written in legal language defines, without saying so, the frequency, the history and the detail of the data.

## The ratio is a data problem with a one-day deadline
The last question of the first pass was where architecture comes in. The answer can be more concrete. To work out yesterday's LCR this morning, these fields must exist, complete, for every contract:

| To decide | The data has to say |
|---|---|
| Whether the asset counts | Where it is held, whether it is pledged, who can sell it, the day's market price |
| Whether the deposit is stable | The insured amount adding up all of the person's accounts, the opening date, whether a salary is paid there |
| Whether it is retail or wholesale | The company's revenue, total exposure, companies in the same group |
| Whether the limit counts | Whether it can be cancelled, its purpose, the unused amount |
| Whether the inflow counts | Due date, days late, provision |

Three demands make the difference between a report and an instrument. **Add up by person:** insurance applies per customer and per banking group, not per account, so the single customer record becomes a part of liquidity. **Go back in time:** to explain Tuesday's number, the bank needs the data as it was on Tuesday. **Redo it with another assumption** in hours, not weeks.

The third seems excessive until you read the Swiss report. At Credit Suisse, in the middle of the flight of October 2022, the bank took **several weeks** to be able to calculate the scenarios the situation called for. It also had difficulty checking, accurately and in time, which measures had already been carried out and how much money they had brought in [@finma2023, p. 67]. The balance was in the system. The new question did not fit in it.

# quebre
## The bank that passed the ruler it was given
The first-pass mistake was to forget the cap. Expensive mistakes tend to be subtler: the sum is right, and the question is too small.

Silicon Valley Bank, in the United States, failed in March 2023. The authority that supervised it published a post-mortem of more than a hundred pages. It has a table that everyone who builds dashboards should see [@barr2023, p. 84 and 88].

| Measure, in % | Mar 2022 | Jun 2022 | Sep 2022 | Dec 2022 | Feb 2023 |
|---|---|---|---|---|---|
| LCR in the reduced version, the one the bank would answer to | 102.1 | 101.8 | 102.5 | 103.1 | 102.5 |
| Full LCR, estimated afterwards | 99.3 | 89.5 | 73.2 | 90.8 | 82.6 |

Rules from 2019 had eased the requirement for banks of that size: the reduced version multiplies outflows by 70%. The bank was not even bound by it yet, because of transition periods. Had it been, it would have passed every month. By the full ruler, it would have been about 14 billion dollars short of liquid assets in the last month [@barr2023, p. 88].

Look again at the first line. Through a year of rising rates, falling deposits and growing losses, the number stayed between 101.8 and 103.1. The second line swung by 26 points. One possible reading, which is this lesson's and not the report's, is that the bank was managing the ratio, and not the liquidity. **An indicator that does not move when the world moves** deserves a visit.

The estimated NSFR was above 100% [@barr2023, p. 88]. The one-year structure was in order, and a quarter of the money left in one day.

::: limite What the table does not prove
These are estimates made afterwards, with the data the bank was sending. The report itself warns that, had the bank been bound by the rule, it might have behaved differently [@barr2023, p. 84]. And a full LCR of 100% would not have covered the outflow: nobody holds assets in order to lose a quarter of deposits on one Thursday.
:::

## Repairing the test instead of the bank
The bank had a test of its own, tougher than the official one, and was failing it. In October 2022, management changed assumptions about credit limits and about the need for money within the day. The calculated hole shrank by about 13 billion dollars, without a single dollar coming in. The report is blunt: changing the model's assumptions, instead of improving the position, is not a proper way to return to compliance with the limit [@barr2023, p. 58].

The authority also says that the **intention** behind the change is not clear from the documents. Keep that caution. Reviewing an assumption may be right. What makes it suspicious is the timing, the direction and the lack of a record. Three questions separate a review from a disguise:

1. Was the change proposed before or after the limit was breached?
2. Does the person who approved it have a bonus tied to the result?
3. Does the report show the number with the old assumption beside the new one?

## Excellent securities in the wrong place
On the eve of the end, the bank had billions in securities of the highest quality. It could not turn them into cash in time. It had little collateral placed in advance at the central bank, had not carried out test transactions and could not move securities quickly from one custodian to another [@barr2023, p. 60].

The authority reflects that this might not have prevented the failure. It would have allowed a less disorderly end.

Notice that no line on Selma's sheet shows this problem. The balance was right. What was missing was a **path**: a signed contract, an open account, an accepted file format, a person with a password at five in the afternoon. It is the same kind of failure as a backup that nobody ever tried to restore. The remedy is the same too: a rehearsal, with a date and a small amount.

## How much really leaves
The LCR's rates can be compared with what happened. The Basel Committee gathered cases, with public data [@bcbs582, box A].

| Bank | Share of deposits that left | In how many days |
|---|---|---|
| Silicon Valley Bank, 2023, with the outflow expected for the next day | 85% | 2 |
| Credit Suisse, 2023 | 25% | 7 |
| Signature, 2023 | 20% | 1 |
| Northern Rock, 2007 | 20% | 4 |
| Washington Mutual, 2008 | 10% | 10 |
| LCR rates for retail, small companies and companies | from 3% to 40% | 30 |

```svg alt="Chart of days against share of deposits that left. The rates of the LCR form a wedge that reaches 3 to 40 per cent on day 30. The real cases sit on the left, above the wedge" legenda="The blue wedge spreads the LCR rates evenly over 30 days, a drawing choice of this lesson: the rule gives only the total. What matters is how far to the left the points are. The SVB one includes the outflow expected for the next day."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M60 26V236H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 236L360 144.0V229.1Z" fill="#6aaeff" fill-opacity=".28" stroke="#6aaeff" stroke-width="2"/><text x="356" y="134.0" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">LCR: 3% to 40%</text><circle cx="80" cy="40.5" r="6" fill="#fb8b8b"/><text x="92" y="45.5" font-size="15" text-anchor="start" fill="#e6edf3">SVB</text><circle cx="130" cy="178.5" r="6" fill="#fb8b8b"/><text x="140" y="172.5" font-size="15" text-anchor="start" fill="#e6edf3">Credit Suisse</text><circle cx="70" cy="190.0" r="6" fill="#fb8b8b"/><path d="M70 190.0L90 132.5" stroke="#fb8b8b" stroke-width="1.5"/><text x="94" y="130.5" font-size="15" text-anchor="start" fill="#e6edf3">Signature</text><circle cx="100" cy="190.0" r="6" fill="#fb8b8b"/><text x="112" y="202.0" font-size="15" text-anchor="start" fill="#e6edf3">Northern Rock</text><circle cx="160" cy="213.0" r="6" fill="#fb8b8b"/><text x="170" y="227.0" font-size="15" text-anchor="start" fill="#e6edf3">WaMu</text><text x="60" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="160" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="260" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="360" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="52" y="195.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><text x="52" y="149.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><text x="52" y="103.0" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><text x="52" y="57.0" font-size="15" text-anchor="end" fill="#a9b7c6">80%</text><text x="220" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">days</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 236L360 144.0"/></circle></svg>
```

The drawing shows what the table hides. The standard's rates are not absurd in **quantity** for several cases. They are wrong about **speed**. A bank ready to lose 20% in a month needs very different people and systems from one that loses 20% in a day.

Before concluding that the rule is badly calibrated, read the caveats in the box itself. These are the banks that went wrong, not a sample of banks. The period measured varies. With the exception of Credit Suisse, none of the 2023 cases was bound by the LCR. And governments stepped in halfway through the count.

The Committee records both sides. For some, the LCR serves to **buy time**, and the time it buys has shrunk. For others, the rule is enough, and what is missing is applying it well, because no requirement prevents every run [@bcbs2023, p. 24-25].

## Who runs first
The sheet separates people from companies. Research opens up the category "people".

Rajkamal Iyer, Manju Puri and Nicholas Ryan found a rare case: a single Indian bank, with records for every depositor, that went through **two** runs. In 2001, the bank was healthy, and the fear came from a fraud at another. In 2009, it was bankrupt. This makes it possible to ask who can tell a rumour from a problem [@iyer2015, p. 3-5].

| Who | When the bank was healthy | When it was bankrupt |
|---|---|---|
| People with a loan there | ran less than the others | ran more |
| Staff | ran less | ran more, and before the news |
| People above the insurance limit | ran more | ran much more |
| Old accounts | ran less | ran less |
| People who moved money often | ran more | ran more |

The first two lines change sign. Those who knew the bank from the inside were right both times. The last two do not change: they describe habit, not information.

There was also a **silent run**. Between the supervisor's audit, which was confidential, and the news in the paper, staff, large depositors and borrowers were already leaving [@iyer2015, p. 3]. Current account balances fell 16% before the public knew [@iyer2015, p. 10].

The study is of one cooperative bank, in one city, with insurance slow to pay. The numbers do not travel. The idea does: the tie the rule measures, "three years with an account and another product", protects against a rumour. The tie of those who know too much works the other way on the day the problem is real.

At the other extreme, Marco Cipriani and colleagues saw the runs of March 2023 through payments between banks. The **value** sent by the banks that were hit was four times the usual, and the **number** of payments rose by only 20%. It was a few very large customers. Banks with concentrated deposits ran a higher risk, even with the same solvency and the same liquidity [@cipriani2026, p. 2]. They also found out how the survivors survived: by borrowing from public sources, not by selling securities [@cipriani2026, p. 3]. The question about Bruna, the business client in the first pass, gains a number: how many Brunas fit into half of the deposits?

## Does shutting the door work?
If running is the problem, why not stop people leaving? The idea is an old one. Before deposit insurance, banks often suspended withdrawals to contain runs [@diamond2007, p. 198].

In the model of the hundred people, the promise to shut works so well that it never has to be kept. The bank announces: after person number 25, nobody withdraws until next year. Those in no hurry do the sum, see that their 1.81 is protected and stay at home. The threat removes the fear.

The charm depends on a piece of information nobody has: that **exactly** 25 are in need. If in a bad year it is 40, the bank shuts the door in the face of 15 people in real need. Diamond points out this cost, and uses it to explain why countries preferred insurance [@diamond2007, p. 198].

India in 2009 shows the door being shut in practice. The supervisor restricted withdrawals and, months later, limited them to a thousand rupees per person. Insurance existed and was slow to pay [@iyer2015, p. 10]. From the point of view of the sum, the run stopped. From the point of view of someone whose salary was there, something else began.

The same debate appears under other names in today's products: lock-in, redemption period, daily transfer limit. Each one protects those who stay and punishes those in need. The honest question for the design is who, among the customers, falls into each group, and whether they were told **before** joining.

## The reserve nobody dares to spend
Credit Suisse was bound by the full LCR and stood at 192% in the third quarter of 2022 [@finma2023, p. 67]. It is one of the cases where the whole rule was put to the test, and it showed three holes.

**The day is shorter than the month.** When confidence fell, other banks and clearing houses began to demand collateral in advance and to pay later. The bank wanted to keep its payments on time, so as not to feed the fear. The needs outside the LCR alone came close to 100% of the net outflows the ratio expected for the main company [@bcbs582, section 2]. The reserve was spent on what the sum did not include.

**Trapped money.** The group's ratio adds up reserves of companies in several countries. Part of it could not cross the border to where it was needed [@bcbs582, section 2].

**Shame.** The bank avoided going below 100% and avoided borrowing from the central bank, although the tests had been done, for fear of the signal [@finma2023, p. 68]. The proof in "Watch it unfold" explains the squeeze: using the reserve lowers the ratio, and the ratio is public.

::: debate Should the cushion be a floor or a shock absorber?
**As a floor:** if everyone knows the bank never goes below 100%, the number reassures. But then the 100% cannot be spent, and only the surplus protects.

**As a shock absorber:** the international text and the Brazilian rule say that, under stress, it is there to be used. But the market punishes those who use it, and the first to do so looks the weakest.

**What decides:** who reads the number and what they think it means. A written rule does not change that on its own. A public notice that the supervisor accepts the fall helps, provided it comes beforehand, and not on the day.
:::

## The way out works on Sunday, and the way in does not
Credit Suisse showed that the day weighs more than the month. In Brazil, the day has an asymmetry of its own, and it is written in two different rules.

Customers can transfer money through Pix, the instant payment system, **24 hours a day, every day of the year** [@bcb1]. The system through which banks move their own reserves to one another works, in its regular hours, from 6.30am to 6.30pm, on business days. There is an extra window, after closing, to top up the account that pays for Pix [@bcb105, art. 18]. The central bank's immediate liquidity line, automatic and lasting up to 45 business days, is drawn during that system's hours [@bcb374, annex I, art. 2, and annex IV, art. 20].

Put the three together. If the rumour starts on Friday at eight in the evening, requests begin at once. The money for the weekend has to be **in the right account beforehand**. The bank with an LCR of 140% and little in that account has a problem the ratio does not show. The bank with 105% and a planned weekend does not.

The exercise for Monday fits in one sentence: how much would leave through Pix, between Friday evening and Monday morning, on a bad weekend? Compare it with the balance that is usually there. The sum uses your history of normal weekends and a fear factor that someone has to sign.

The rules were read on 28 December 2026. The central bank can change the hours in extraordinary situations, and there may be other instruments this lesson did not examine. Confirm with the team that operates the account.

## Brazil in 2008, when the water was at the neighbour's house
The international crisis arrived here as a liquidity problem, and hardly reached the public. Benjamin Tabak and colleagues, from the central bank, told what went on inside [@tabak2012].

Large banks had many branches and scattered deposits. Smaller banks depended on time deposits from large customers. The authors record the point clearly: the system's liquidity was good and **was not evenly distributed** [@tabak2012, p. 13]. In 2007, institutional investors had taken about BRL 19 billion to medium-sized banks, in search of better rates, and left BRL 3 billion at the large ones. In early 2008, the flow reversed [@tabak2012, p. 14-15]. This is the behaviour of the rumour column: well-informed people look for a rate in calm times and for size when frightened.

The response used several tools at once. Reserve requirements were reduced. The central bank offered dollars and lengthened the loans it makes to banks. In 2009, a time deposit with a special guarantee from the guarantee fund was created. Between March and May, time deposits at small banks grew by 24% [@tabak2012, p. 14].

Three lessons follow. **The system's average ratio does not say who is thirsty.** **Whoever gives liquidity back, in the end, is usually public**, as Cipriani and colleagues also saw in the United States. And **the remedy forms a habit**: a new guarantee helps in the crisis and, afterwards, lets banks raise money without anyone looking at them. The discussion of insurance, in [aula:bancocapital], is the continuation of this story.

The account comes from researchers at the regulator itself, and measures what came back, not what would have happened without the measures. Treat the link between the guarantee and the 24% as likely, not as proven.

## In Brazil, the money that arrives through a platform
Someone opens a broker's app, sees a list of bank securities and picks the one that pays most. They may never have heard the bank's name. They are insured up to the guarantee fund's limit. To the bank, this money looks like retail: it comes from ordinary people and is insured.

The rule published on 10 December 2026 decided to treat it differently. From July 2027, funding raised through a third-party platform has an outflow of **100%**, in the LCR as well as in the simplified version, if it falls due within 30 days or can be redeemed earlier [@bcb614, art. 14 and 36]. A person with a tie leaves at 5% or 6.5%. The same person, through the platform, counts in full. The difference is not in who they are. It is in **who holds the relationship**.

The text of the rule does not explain the reason. This lesson's reading uses what we have already seen: a tie protects against rumour, and a platform sells precisely the absence of a tie. With two taps, the money goes to the next on the list.

The subject is not abstract here. On 18 November 2025, the central bank ordered the liquidation of Banco Master. The act cites the impairment of its economic and financial situation, **with a deterioration in liquidity**, and also breaches of the sector's rules [@bcb1369]. This lesson takes from the act no more than it says. It does not attribute the failure to a form of funding, and the full story depends on proceedings still under way. What can be said is that the rule that came later separates money with a tie from money passing through.

## The money that leaves one bank enters another
The LCR is worked out bank by bank. Add them all up and something curious appears: in an ordinary run, the money does not disappear. Whoever withdraws from one deposits in another. In March 2023, the funds went mostly to the largest banks and, through them, out of the banking system, into money market funds [@cipriani2026, p. 2].

This gives a liquidity crisis a shape of its own: **short here, plentiful there**, and what breaks is the plumbing between the two. In calm times, the bank that received lends to the one that lost, and nobody notices. In a crisis, it prefers to wait. The sum of individual prudence produces the drought.

The international standard recognises a piece of the problem when it asks supervisors to avoid responses that make a general squeeze worse [@bcbs238, § 18]. The requirement itself does not solve it. If everyone holds more on the same day, money stops moving exactly when it is most needed. It is one more reason for the central bank to exist, and for the bank to know how to use it before the need arises.

If you look at data for a whole sector, take this question with you: does the average hide who received and who lost? The right chart shows the distribution, not the line in the middle.

## Does publishing the number calm or frighten?
If the LCR measures a bank's breath, it seems obvious that everyone should see it, every day. Three findings complicate the answer.

**In favour of light.** Paulo Bianchi, in a 2026 dissertation at Fundação Getulio Vargas, starts from a gap: in Brazil, public disclosure of the LCR has concentrated on the largest groups. For the others, he had to **estimate** the ratio with models and open data [@bianchi2026]. Those who deposit at a medium-sized bank decide with less information exactly where it would make the most difference.

**Against too much light.** Rochet and Vives show, in a model, that public information from the central bank differs from private information: everyone knows that everyone saw it. This can coordinate the panic instead of preventing it [@rochet2001, p. 6].

**In practice.** Among the American banks hit in 2023, more than 80% had listed shares, against less than 40% of the rest. The share price is a signal everyone sees at the same time. It came ahead of the outflows on the days of the runs, and the reverse did not happen [@cipriani2026, p. 3].

The three can be reconciled with a distinction between **routine** and **surprise**. A number published always, on a known date, with an explanation, becomes part of the landscape. The same number, published suddenly in the middle of the rumour, is the rumour confirmed. The reconciliation is this lesson's. If it is right, the time to begin publishing is when nobody is asking.

## What the requirement does to the rest of the bank
Holding more securities has consequences. The question is who gets the bill.

Ryan Banerjee and Hitoshi Mio used a British rule from 2010, similar to the LCR, that applied to some banks and not to others. Those bound by it raised liquid assets by 12 percentage points of the total. They cut almost the same amount in short loans **to other banks**. There was no visible fall in lending to companies and households, nor higher rates [@banerjee2014, p. 1 and 3]. It is a study of banks in the United Kingdom, in years of very low interest rates, when keeping money at the central bank cost little.

A review by the Committee comes close to this for the United Kingdom and the Netherlands. It recalls, however, that simulations point to falls of 3% to 26% in lending, depending on the assumptions [@bcbswp30, p. 2]. When measurement and simulation disagree that much, it is worth asking what the simulation assumed about the bank's behaviour.

In Brazil, there is an old and partial sign. Monique Liette recalculated the LCR of ten large banks between 2010 and 2015 with public data. In May 2015, all of them were at 99% or more, before the rule applied [@liette2015, p. 41]. Banks with a lot of retail, such as Caixa, passed with room to spare. Those with little retail were close to 100%. The author notes an effect for the future: securities issued by smaller banks lose appeal, because they do not count as liquid assets for those who buy them [@liette2015, p. 42]. A rule made for the large changes the lives of the small without mentioning them.

## Who carries the time
When a bank reduces its liquidity risk, the risk does not vanish. It moves.

**The customer whose limit was cut** loses the safety the bank gained. **The company that needs long credit** finds a bank that prefers eleven months. **The small depositor** earns little on money the rule considers precious, because it is precisely their inertia that has value. The sheet shows that their balance leaves at 10% and the company's at 40%. It does not show that the company negotiates its rate, and they do not.

It also applies to those who design the app. A hidden redemption button improves the ratio. Liquidity obtained by making it hard to leave is fragile, because it turns into complaints, lawsuits and rumours. The loyalty the rule tries to measure with three years of an account is built on the opposite: the certainty that you can leave.

# agora
## Exercises, from reading to decision

::: exercicio 1. Which rate applies?
Use the Brazilian table for the full version. Give the outflow factor and the reason: (a) Lia, account for six years, salary paid there, BRL 40,000 insured; (b) Téo, account for two months, no other product, BRL 40,000 insured; (c) a manufacturer with BRL 8 million, which keeps only an investment there; (d) the same manufacturer, which pays staff and suppliers through this bank, under contract, with the balance needed for that; (e) an investment fund.
:::

::: solucao
(a) 5%: insurance and a strong tie. (b) 10%: the insurance is there, the tie is not. (c) 40%: a non-financial company, wholesale. (d) 25%: an operational deposit, provided the contract and the balance meet the conditions. Anything beyond what is needed goes back to 40%. (e) 100%.

Lia and Téo have the same balance and the same insurance. The difference is time and use. In (c) and (d), the same company changes factor because of what it **does** at the bank.
:::

::: exercicio 2. The cap nobody remembered
A bank has 60 of level 1 and 80 of level 2A. How much counts? The treasury wants to swap 10 of 2A for 10 of level 1. How much counts afterwards?
:::

::: solucao
The 2A after its discount is $80 \times 0.85 = 68$. The cap on level 2 is $\tfrac{2}{3} \times 60 = 40$. What counts is $60 + 40 = 100$.

After the swap: level 1 of 70. The 2A is worth $70 \times 0.85 = 59.5$, and the cap rises to 46.7. What counts is 116.7. The holding of securities did not change, and the stock grew by nearly 17. The gain came from leaving the wrong side of the cap.
:::

::: exercicio 3. The promise and the crowd
In the model of the hundred people, with $R = 2$, the bank cuts the promise to those who leave early from 1.28 to 1.10. How many people have to leave for running to be the best answer? How much do those who wait receive, if only 25 leave? Who gains and who loses?
:::

::: solucao
$f^* = (2 - 1.10)/(1.10 \times 1) = 0.818$. That is more than 81 people, against 56 before. Those who wait receive $2(1 - 0.275)/0.75 = 1.93$.

The bank has become harder to bring down. The unlucky receive less, and the lucky receive more. The insurance shrank. Calm was paid for by those who need money early, who tend to be those with the fewest choices.
:::

::: exercicio 4. The ratio on the eve
A bank has 130 of liquid assets and 100 of net outflows, with inflows below the cap. On the last day of the quarter, it uses 40 to clear a debt to another bank that would fall due the following week. What is the LCR before and after? The following week, it borrows the 40 again. What changed for a depositor?
:::

::: solucao
Before, 130%. After, $90/60 = 150\%$. On the way back, 130% again.

For the depositor, nothing improved. The quarterly report shows 150%. By the rule of the inverse, the trick works only because the ratio was already above 100% and the debt left entirely. A dashboard with the daily value and the average for the period undoes the effect.
:::

::: exercicio 5. Prove the cap on level 2
Show that "level 2 at most 40% of the total" is equivalent to "level 2 at most two thirds of level 1". Then show that "2B at most 15% of the total" implies 2B of at most $\tfrac{15}{85}$ of the sum of level 1 and 2A.
:::

::: solucao
Let $T = N_1 + N_2$. The condition $N_2 \le 0.4T$ is $N_2 \le 0.4N_1 + 0.4N_2$, or $0.6N_2 \le 0.4N_1$, that is, $N_2 \le \tfrac23 N_1$. Each step is an equivalence.

Let $T = N_1 + A + B$. From $B \le 0.15T$ comes $0.85B \le 0.15(N_1 + A)$, so $B \le \tfrac{15}{85}(N_1 + A)$. The program also uses a third limit on 2B, because the two caps act together: if the whole of level 2 is at its maximum, $T = N_1/0.6$, and $B \le 0.15T = \tfrac{15}{60}N_1$.
:::

## A qualifying case: the board liked the 118%
::: exercicio 6. The digital cooperative
Vereda is a fictional institution in segment S3, with 420,000 customers. The board receives this picture, in millions:

- a simulated simplified ratio of 118%, with a minimum of 70% from July 2027;
- 45% of funding arrives through three investment platforms, with an average maturity of four months; in the simulation, it was treated as insured retail, at 6.5%;
- 9% of funding through platforms falls due in the next 30 days;
- total funding of 2,000; liquid assets of 105; net outflows in the simulation of 89, with inflows below the cap;
- 40% of liquid assets is a pre-approved limit on a central bank line that has never been used;
- the data team works out the ratio once a month, in a spreadsheet, five days after the close;
- the commercial director proposes offering instant redemption in order to grow 30% this year.

The chairman writes: "we are far above the minimum; we can speed up". Answer in one page: what the 118% means, what changes in July 2027, and what to do with the commercial proposal.
:::

::: solucao One defensible answer, with comments
**The number is wrong for the rule that will apply.** Funding through a third-party platform enters at 100% of what falls due or can be redeemed within 30 days [@bcb614, art. 14]. Platforms add up to 900. In the month, 9% falls due, or 81. The simulation counted $81 \times 6.5\% = 5.3$. It should count 81. Net outflows rise from 89 to about 165, and the ratio falls to $105/165 = 64\%$. That is **below** 70%.

**The commercial proposal multiplies the problem.** With instant redemption, the whole 900 starts to count, not only the 81. The ratio would go to about 10%. A product change, decided outside the treasury, undoes the liquidity plan.

**The central bank line.** The 40% is at the maximum the rule accepts for this item [@bcb614, art. 4]. It has never been used. Carry out a small test this month.

**The data.** The rule asks for daily observation. A monthly spreadsheet with a five-day delay cannot give warning before the fall. This is the deadline that does not depend on the market: start there.

**Recommendation.** Do not offer instant redemption on platforms. Lengthen maturities, so that less than 5% falls due each month. Bring some of the customers to an account of their own, with a salary and another product. A project for the daily calculation, delivered in March, well before the rule applies. Review the 30% target.

**The sentence for the chairman:** "the 118% uses a factor that does not hold for 45% of our money; with the right factor, today we would be at 64%".

**Another answer also holds up:** keep growing through platforms and buy government bonds in the same proportion. It costs the difference between what is paid to the customer and what the bond earns. If that sum is negative, the growth is a loss that looks like success. Show the sum before refusing.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Rule | Accepts the 118% | Points out the platform factor | Redoes the ratio and quotes the start date |
| Product | Ignores it | Says it is risky | Shows that instant redemption changes the base of the sum |
| Data | "Improve reports" | Asks for a daily calculation | Links the data deadline to the duty to warn |
| Reserve | Adds everything up | Notices the line never used | Proposes a test with a date |
| Alternative | None | Refuses the proposal | Compares it with growing while buying bonds, with the sum |

## A research project that fits in one term
**Question.** Does the 100% treatment for platform funding, announced in December 2026, change the maturities that small and medium-sized banks offer on these channels before it comes into force?

**Method.** Before and after, with a comparison. Collect, every week, the securities offered on open platforms: issuer, maturity, rate, whether they can be redeemed. Compare institutions that will have to meet the LCRS with those that already met the LCR or are exempt. Write down the hypotheses and the cut-off date before looking at the data.

**Data.** Public offers on the platforms themselves, respecting each one's terms of use, and the central bank's open quarterly data by institution.

**Threats to validity.** The base interest rate changes in the same period and moves every maturity. Another rule from 2026, on the use of money covered by the guarantee fund, acts in the same direction. Platforms choose what to show.

**What would change the conclusion.** If maturities lengthen equally in both groups, the cause is the interest rate, and not the rule.

# lembrar
## What is under dispute today
**Thirty days or five?** The Basel Committee is discussing whether shorter measures are missing, such as the cash position projected over five working days, a survival period and a liquidity ratio without outflow assumptions, a relative of leverage in capital. The other position is that the standard already asks supervisors for all this, and that the problem is one of application [@bcbs2023, p. 25]. In its 2024 report, the Committee summed up the analyses and left the next steps open [@bcbs582].

**The outflow rates.** A table can be updated after each crisis. The risk is always preparing for the last crisis. Raising the rate on one kind of deposit pushes banks towards another, until the other becomes the problem. In 2026, Brazil chose to raise that of a **channel**, the platforms, and that of high balances in the simplified version.

**Access to the central bank as part of the reserve.** The simplified Brazilian version accepts counting, up to a limit, pre-approved credit with collateral already placed at the central bank [@bcb614, art. 4]. This encourages preparing the path in advance, which was what Silicon Valley Bank lacked. It also brings private reserves closer to public rescue. Where the line between the two lies is a political choice.

## Three open questions and how to investigate each one
::: aberto Did digital access speed up runs or only make them visible?
**Why it is open:** the 2024 report attributes part of the speed of 2023 to digital access and social media, and warns that it is hard to generalise, because few countries were hit and governments acted early [@bcbs582, section 2].
**Method:** compare, within the same bank, customers who use only the app with similar customers who use a branch, on the day of bad news.
**Data:** access and withdrawal records, anonymous, in the bank's own environment or the supervisor's.
**Threat to validity:** those who prefer the app are already different: younger, better informed, with more accounts.
**What would change the conclusion:** if, with the same balance and the same industry, both groups leave at the same speed, technology is the means, not the cause.
:::

::: aberto Does the tie measured by the rule predict who stays?
**Why it is open:** Iyer and colleagues show that an old account protects, and that other ties change sign according to the bank's health. The study is of a single bank [@iyer2015, p. 3-5].
**Method:** test the Brazilian criteria, three years and another product or a salary, against outflows observed in weeks of negative news.
**Data:** a deposit base with history, in partnership with an institution.
**Threat to validity:** there are hardly any runs to observe, and bad news is not a run.
**What would change the conclusion:** if the balance above insurance explains nearly everything, the age of the account is an expensive field that says little.
:::

::: aberto Does a liquidity requirement in the middle segment make credit dearer?
**Why it is open:** Banerjee and Mio found no effect in the United Kingdom, with very low interest rates. We did not find, in this search, an equivalent study for the Brazilian extension, which has yet to begin.
**Method:** compare institutions slightly above and slightly below the size limit that separates the segments, before and after July 2027.
**Data:** rates and volumes by institution, published by the central bank.
**Threat to validity:** banks near the limit may grow less on purpose, so as not to change segment.
**What would change the conclusion:** if the whole adjustment comes from loans to other banks, the Brazilian case repeats the British one.
:::

## Take this to work on Monday
A one-page liquidity report answers eight lines. The example is fictional.

| Line | Completed example |
|---|---|
| Yesterday's ratio and its range over the last 90 days | 109%; from 104% to 121% |
| What moved most since last week | Bonds pledged as collateral: −6 points |
| Are we at the inflow cap? | No; it is 56 million away |
| Day the cash runs out, if the outflow comes in three days | Day 9 |
| Ten largest depositors, and how many in the same industry | 14% of the total; six in technology |
| Reserve that depends on a path never tested | 22 million; test booked for the 12th |
| Assumptions changed this quarter | One; ratio with the old assumption: 105% |
| Who tells the central bank, and from which number | Selma; forecast below 103% |

The line on assumptions is the one most often missing from real reports. The one on the day the cash runs out is the one that changes most decisions.

**When not to use this.** The LCR was made for those who take deposits and lend. An ordinary company has a similar problem and another tool: a cash flow projected by week, with the question "and if the two largest customers pay late?". For your personal reserve, the reasoning serves and the factors do not. And when the doubt is whether the bank is **worth** more than it owes, no measure of liquidity answers. This lesson explains rules read on 28 December 2026, which may change. It does not replace reading the rule in force or the guidance of the team in charge and of those qualified for it.
