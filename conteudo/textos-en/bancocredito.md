# ideia
## One word, three measures that disagree
The first pass showed that the same portfolio can read 4.50% or 5.33%. The trouble starts before the arithmetic, in the word itself. In 2009 Clodoaldo Annibal, of the Central Bank of Brazil, gathered the default measures used in Brazil and abroad and sorted them into three families, according to what sits in the numerator [@annibal2009, p. 7-10].

| Family | What is divided by what | What it really measures |
|---|---|---|
| By provision | Loss reserves over total lending | The bank's opinion of the loss |
| By exposure | Balance over 90 days late over total lending | The stock of money that has stalled |
| By count | Loans that have newly fallen behind over those that were up to date | The flow of broken promises |

The ratio in the newspapers belongs to the second family. It is useful for knowing how much of the balance sheet is compromised today. Annibal argues that it does not measure default in the strict sense, because it mixes the broken promise with the size of the debt, and because it compares contracts signed in the past with today's total [@annibal2009, p. 9]. The question "are people paying less reliably?" belongs to the third family.

::: definicao Non-performing loans, in this lesson
Three records that move separately. The **stock** is the balance more than 90 days overdue on a date. The **inflow** is the balance that passed 90 days during a period. The **outflow** is what left the stock in the same period, through payment, restructuring or write-off. The non-performing loan ratio is the stock divided by the portfolio. It tells you neither the inflow nor the outflow.
:::

## Ninety days is a convention, and it has exceptions
Why 90, and not 60 or 120? Because a number had to be agreed. The Basel Committee studied 28 jurisdictions and 39 banks and concluded that there was no international standard for classifying problem loans. The same word covered different situations in different countries [@bcbs2017, p. 1 and 3]. In 2017 it proposed a common definition of non-performing exposure, with two routes in: more than 90 days overdue, or the conclusion that full payment is unlikely without turning to the collateral.

The same document recalls that, when capital is worked out with internal models, the limit could be 180 days for retail and public-sector lending [@bcbs2017, p. 4]. Annibal notes that many Brazilian banks used 60 days in their models when the 90-day rule arrived [@annibal2009, p. 6-7]. Two banks can therefore publish numbers that are correct and impossible to compare.

In Brazil, today's reference is Resolução CMN 4.966, a rule of the National Monetary Council, read for this lesson on 28 December 2026. Article 3 calls a loan a **problem asset** when it is more than 90 days overdue **or** shows signs that it will not be paid as agreed. The list of signs includes restructuring, bankruptcy, a court order and breach of a relevant clause. The bank must use less than 90 days when there is evidence that the ability to pay has already dropped [@cmn4966]. Ninety days, then, is the longest a bank may wait before admitting the problem, and not the recommended wait.

## The same loan seen from four chairs
The confusion also comes from the profession of whoever is speaking. Take a loan of 1,000 reais that is 95 days overdue.

For **banking supervision**, the question is whether the bank can cope. What matters is classifying alike in every bank, which is why the Basel definition looks at arrears and ability to pay and leaves the collateral out [@bcbs2017, p. 6]. For **accounting**, the question is what the asset is worth today. Collateral comes in, because it changes what will be received. For **consumer law**, the question is whether the person can pay and go on living, and the contract itself is one part of the story [@lei14181]. For **collections**, the question is what to do on Tuesday.

The four answers can differ and all be right at once. A home loan 95 days overdue is a problem for the supervisor, a small loss for the accountant, possibly a drama for the family, and a good candidate for an agreement in collections. When two departments fight over a number, ask first which question each of them is answering.

The practical effect shows up in the database. A system with a single "loan status" field forces four departments to compete for the same space, and the last one to save wins. Four fields, each with an owner and a rule, cost little and put an end to half the meetings. That suggestion is this lesson's.

## Seven neighbours that meetings mix up
Almost every discussion about lending blends these terms. It pays to have them on one sheet before you start.

| Term | What it claims | Can it happen without the one before? |
|---|---|---|
| Arrears | An instalment fell due and was not paid | Yes, even through forgetfulness |
| Non-performing | The delay passed the agreed limit | No |
| Problem asset | Full payment has become unlikely | Yes: there may be zero days overdue |
| Restructuring | The bank gave ground because the person got worse | Yes: it may come before any delay |
| Provision | The bank has already recognised part of the loss | Yes: it exists even for people up to date |
| Write-off | The loan left the balance sheet | It depends on the bank's policy |
| Realised loss | The money did not come back, costs included | Known only when collection ends |

The last row is the one that matters to the bank's result, and the last to be known. Everything before it is a signal, an estimate or an accounting decision. The provision, with its three stages, is the subject of [aula:perdaesperada].

## Credit risk is larger than default
Newcomers tend to equate credit risk with default. The Brazilian rule on risk management is wider. Resolução CMN 4.557 defines credit risk as the possibility of loss linked to four things: the counterparty not doing what was agreed; the instrument losing value because the counterparty got worse, even without missing a payment; restructuring; and the cost of recovering what has already become a problem [@cmn4557]. The second item matters: a bank can lose money on a customer who has never been a day late.

The same rule includes **concentration risk**, the loss that comes from relying too much on one person, sector, region, product or type of collateral [@cmn4557]. It appears in no individual file. A thousand loans can each be good and still form a bad portfolio, because all thousand depend on the same sugar mill. The part "Line by line" shows the sum, and the part "Break it on purpose" shows a real bank that went through it.

There is also a rule about who counts as "one" customer. People and companies linked closely enough to share the same risk must be treated as a single counterparty [@cmn4557]. If the owner of the bakery and the bakery are two records, the bank sees two medium debts where there is one large one. Credit risk begins as an identity problem in the data.

## Risk is born from a difference in information
Why does a bank not charge higher interest to riskier people and settle the matter with a price? The classic answer is from Joseph Stiglitz and Andrew Weiss, in 1981, as summarised by Juliano Assunção, Efraim Benmelech and Fernando Silva: when the lender cannot tell good payers from bad ones, adverse selection can lead to rationing. Some people would accept the rate and still get no loan [@assuncao2014, p. 4].

The mechanism has two engines. The first is **adverse selection**: by raising the rate, the bank drives away those who intend to pay and keeps those who will accept any price. The second is **moral hazard**: after signing, the borrower may change behaviour, and the bank cannot see it. Both make the risk depend on the contract on offer. The chance of default stops being a fixed trait of the person, like height.

That idea changes how the first pass should be read. There, the 3% chance stayed still while the collateral changed. It was a simplification, to isolate one effect. In the part "Line by line" you will see what happened in Brazil when collateral became quicker to enforce: the share lost fell, and the number of defaults rose.

## Four stories for the same bad portfolio
Suppose non-performing loans have gone up. What caused it? In 1997 Allen Berger and Robert DeYoung organised the discussion around four hypotheses that the whole field now cites [@berger1997, p. 4-6].

1. **Bad luck.** A factory closes in town. Customers stop paying, and the bank spends more on collection. The problem comes from outside.
2. **Bad management.** Senior managers control costs poorly and also judge customers poorly. The high spending shows first, and the arrears arrive later.
3. **Skimping.** The bank looks efficient because it spends little on getting to know applicants. The bill arrives years later.
4. **Thin capital.** Whoever has little to lose bets higher.

All four produce the same symptom. What separates them is the **order in time**: which rose first, the cost or the arrears? With data on United States banks between 1985 and 1994, the authors found signs of the first, second and fourth. The third appeared in one group only: banks that had been efficient year after year [@berger1997, p. 13-14]. They warn that the technique shows what came first, and not what caused what [@berger1997, p. 15].

Keep the third hypothesis for the next time someone celebrates a fall in the cost per credit assessment. The efficiency ratio improves today, and [aula:eficiencia] explains how to read it. The arrears that this saving may create belong to another year's accounts, and perhaps to another management team's.

# imagine
## What the library shows and what it hides
**Where it works.** The list got shorter and no book came back. The library separates two things that a balance sheet joins: what happened to the object and what happened to the paperwork. The team that crossed out the books did an honest tidy-up. The mistake belonged to whoever read the tidy-up as a return.

**Where it misleads.** An overdue book comes back whole or not at all. A loan may come back by half, in five years, after a lawsuit that cost part of what it brought in. The library also lends for free. A bank charges for risk, and the rate it charges affects who turns up at the counter and who manages to pay.

**What it hides.** In the story nobody asks why the books did not return. One person moved away, another fell ill, another sold the book. The list gives each of them the same line. In lending this has consequences: the reminder that helps someone who had a bad month is useless to someone who lost their income, and unfair to someone who was the victim of a fraud.

# preveja
## Intuition reads a level where there is movement
The most common prediction about Vera's case is that the portfolio at 5.33% is worse. The mistake has an old name in other fields: confusing stock with flow. Someone who sees a full bath assumes the tap is on, and forgets the drain. Portfolio B has the same volume coming in as portfolio A, and a narrower drain.

Annibal measured what this mistake costs. He simulated a personal loan portfolio and, between working days 700 and 742, caused a real deterioration: the chance of falling behind doubled. Then he asked when each measure would notice [@annibal2009, p. 14-17].

| | What happened | Measure by count | Measure by exposure |
|---|---|---|---|
| Start of the deterioration | day 700 | day 745 | day 798 |
| End of the deterioration | day 742 | day 800 | day 959 |
| Size | 2.00 times | 2.03 times | 1.24 times |

The measure everyone follows noticed late, showed a quarter of the deterioration, and stayed alight for 217 working days after it had ended. This is a simulation, with rules chosen by the author. With real data on companies from 2003 to 2009 the direction was the same: the measure by count followed industrial output with a lag of nine months, and the one by exposure with a lag of fourteen [@annibal2009, p. 19].

## Four predictions that always fail for the same reason
- **"The ratio fell, so the portfolio improved."** It may have grown. A new loan enters the denominator in full and takes months to appear in the numerator.
- **"The ratio rose, so the portfolio got worse."** It may have stopped growing, or the bank may have begun writing off later.
- **"With collateral, the loan is safe."** Collateral is about what comes back afterwards. The Basel Committee is explicit: it has no direct role in saying whether an exposure is in trouble, although it may influence the willingness to pay [@bcbs2017, p. 6].
- **"Last year's average loss will do for this year."** An average over several years mixes good and bad ones, and the bad year gives no notice.

## Applicants also predict badly, and the offer knows it
The bank is not the only one making a forecast. Whoever signs for a loan predicts their own life: that the job will last, that nobody will fall ill, that the month will balance. Mônica Di Stasi, in a doctoral thesis in law at Universidade Nove de Julho, brings together what psychology and economics say about that moment. Two mechanisms stand out: optimism, which makes a person treat losing a job as something that happens to others, and the excessive weight of the present, which makes today's money huge and March's instalment distant [@distasi2023].

The thesis is legal research, based on reading authors and statutes, and not on an experiment of its own. Its proposal is concrete: a compulsory cooling-off period in digital credit, with the offer held open, so that the decision leaves the hurry in which it was provoked [@distasi2023]. That joins two ends that usually sit in separate rooms. The screen that offers credit in three taps is designed to increase take-up. The risk team finds out, a year later, that the loans taken out in the small hours of Saturday pay worst. The chance of default was already in the design of the screen.

::: experimento Make your prediction before opening the report
Take the latest public quarterly report from a bank. Before looking, write three arrows: non-performing loans up or down, portfolio larger or smaller, write-offs up or down. Then check, and work out the inflow as Caetano did. What matters is how often your story about the first arrow changes once you know the other two.
:::

# rodar
## Caetano's sum is a conservation law
Caetano recovered the newly overdue amount by working backwards. His sum always holds, because no loan vanishes: what was there, plus what came in, minus what went out, is what remains. Call the stock $S$, the inflow $E$, what started paying again $C$, what was restructured and left the list $R$, and the write-offs $B$.

$$ S_{\text{end}} = S_{\text{start}} + E - C - R - B $$

A report usually publishes $S$ and $B$. The sum $E - C - R$ is what Caetano called "newly overdue". The first pass warned that the number is net. Now you can see the size of the warning: the 1,000 million may be 1,000 of inflow and nothing coming back, or 1,600 of inflow, 200 from customers who recovered and 400 of restructuring. Those are very different banks with the same result.

```svg alt="Tank holding the stock of loans over 90 days late; new arrears flow in on the left; loans paying again, restructured loans and written-off loans flow out on the right" legenda="The level of the tank is the bad-loan balance. It can fall through three exits, and the published percentage does not say which."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="130" y="70" width="140" height="130" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><rect x="132" y="112" width="136" height="86" fill="#332c12"/><path d="M132 112H268" stroke="#facc15" stroke-width="3"/><text x="200" y="150" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">stock</text><text x="200" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">over 90 days</text><path d="M20 90H118" stroke="#fb8b8b" stroke-width="3"/><path d="M130 90l-12 -7v14z" fill="#fb8b8b"/><text x="66" y="76" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">inflow</text><text x="66" y="112" font-size="15" text-anchor="middle" fill="#a9b7c6">new arrears</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M20 90H118"/></circle><path d="M270 96H288" stroke="#34d399" stroke-width="3"/><path d="M299 96l-11 -7v14z" fill="#34d399"/><text x="304" y="101" font-size="15" text-anchor="start" fill="#34d399">paid up</text><path d="M270 136H288" stroke="#6aaeff" stroke-width="3"/><path d="M299 136l-11 -7v14z" fill="#6aaeff"/><text x="304" y="141" font-size="15" text-anchor="start" fill="#6aaeff">restructured</text><path d="M270 176H288" stroke="#c084fc" stroke-width="3"/><path d="M299 176l-11 -7v14z" fill="#c084fc"/><text x="304" y="181" font-size="15" text-anchor="start" fill="#c084fc">written off</text><text x="200" y="40" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">One way in, three ways out</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Only the green exit is plainly good news</text></svg>
```

## Stock is flow times length of stay
Suppose a stable portfolio. Every month the same amount $e$ enters the stock, and each loan stays there for $T$ months on average. The stock will be $e \times T$. This is Little's law, the same one that governs queues in bakeries and in computer systems, introduced in [aula:little]. Dividing by the portfolio:

$$ \text{non-performing ratio} = \text{monthly inflow (as \% of the portfolio)} \times \text{months of stay} $$

If 0.4% of the portfolio passes 90 days each month and the bank writes off after 9 months, the ratio is 3.6%. If it writes off after 15, it is 6.0%. The customers are the same. The non-performing loan ratio is, in good part, a measure of how long the bank keeps bad loans in the cupboard.

::: exemplo Brazil ran this experiment in 2025
Until December 2024, Resolução 2.682 required a loan to be written off six months after it reached the worst risk grade. In practice, nine months after it became non-performing. Since January 2025, each bank decides on write-offs according to the prospect of recovery [@rpm2025, p. 64-65]. The length of stay went up. The Central Bank estimated what would have happened under the old rules and reached three numbers for June 2026: the ratio rose 1.76 percentage points since December 2024; 0.78 of a point comes from the change of criterion; that is about 45% of the rise [@ref2026, p. 35].

A year earlier, with data to June 2025, the share attributed to the rule was about 70% [@rpm2025, p. 64]. The two numbers do not contradict each other. The effect of the rule happens once, while the cupboard fills. The genuine deterioration goes on, and its part of the rise grows.
:::

The Central Bank itself compared the change over twelve months: 25% in the observed series and 22% in the series without the change of rule [@ref2026, p. 36]. The new criterion moved the level a lot and the pace very little. Anyone who needs an honest reading of 2025 and 2026 looks at the second column.

## From the missed instalment to the write-off, step by step
Between "up to date" and "over 90 days" there is a staircase, and Jonas works on it. Each month some of those who are behind pay and step down, and the rest **roll** into the next band. The roll rate is the share that rolls.

Suppose 40 million sit in the band of 1 to 30 days. Four in every ten reais roll to 31 to 60. Of those, six in ten reach 61 to 90. And eight in ten of those pass 90. The figures are invented.

$$ 40 \times 0.40 \times 0.60 \times 0.80 = 7.68 \text{ million} $$

Where should collections put the effort? Work out what happens if each rate falls by 5 points.

| Where to improve | New rate | Reach 90 days | Gain |
|---|---|---|---|
| First step | 35% | 6.72 million | 0.96 |
| Second step | 55% | 7.04 million | 0.64 |
| Third step | 75% | 7.20 million | 0.48 |

The same effort is worth twice as much at the start. You can prove that it always works this way: taking $d$ off a rate $r$ cuts the result by the proportion $d/r$, and the smallest rate on the staircase gives the largest proportion. In practice the first step also tends to be the cheapest and the most respectful. A message on day five finds someone who forgot, or who still has choices. On day eighty it finds someone who already owes three other lenders.

The table assumes that the 5 points cost the same on every step and that the people in each band are alike. Both assumptions deserve a test before anyone reorganises the team. Some of the people on the first step would pay with no contact at all, and collections likes to take the credit for them. The honest test leaves a randomly chosen group without the new message.

After the write-off, the staircase continues outside the balance sheet. The rule requires the bank to keep track of what was written off while collection is still possible, for at least five years [@cmn4966]. Jonas was right in the first pass: writing off forgives nobody.

## Growth hides, and braking reveals
The denominator is still missing. Imagine that the portfolio grows at a rate $g$ a year. The loans falling behind today were granted $m$ years ago, when the portfolio was smaller. The numerator looks back, and the denominator looks at today.

::: teorema The same quality looks better when you are growing
If a constant fraction $\delta$ of the portfolio of $m$ years ago becomes non-performing each year, each loan stays $T$ years in the stock, and the portfolio grows at the continuous rate $g > 0$, then the non-performing ratio is
$$ i(g) = \delta \, e^{-gm} \, \frac{1 - e^{-gT}}{g} $$
and $i(g)$ falls as $g$ rises.
:::

::: demonstracao
Let the portfolio be $L(t) = e^{gt}$. At time $u$, $\delta\, e^{g(u-m)}$ comes in. Whatever came in between $t-T$ and $t$ is in the stock at time $t$. So
$$ S(t) = \int_{t-T}^{t} \delta\, e^{g(u-m)}\, du = \delta\, e^{g(t-m)}\, \frac{1 - e^{-gT}}{g}. $$
Dividing by $e^{gt}$ gives the formula. To see that it falls, change the variable: $i(g) = \delta \int_0^T e^{-g(m+s)}\, ds$. For each $s$, the integrand falls as $g$ rises, because $m + s > 0$. A sum of falling pieces falls too. As $g$ tends to zero, $i$ tends to $\delta T$, which is Little's law.
:::

With 4% of the portfolio coming in each year, one year between the loan and the arrears, and a stay of nine months, the ratio is 3.00% with no growth, 2.62% growing at 10% a year and 1.99% growing at 30%. The fast-growing bank shows a third less in non-performing loans without having chosen a single customer better.

Rodrigo Coelho and Gilneu Vivan, of the Central Bank, did the full version of this sum in 2013, with terms, the timing of defaults and repayment. For portfolios that are almost still, they reached a rule that fits on a napkin: the published ratio is the share of loans that default over their lifetime, multiplied by the length of stay and divided by half the term [@coelho2013, p. 8-10]. Applied to Brazilian car loans and payroll loans, the corrected ratio was a good forecast of the defaults those loans would show by the end [@coelho2013, p. 20-21]. In car finance, it showed risk rising faster than the ordinary ratio indicated [@coelho2013, p. 23-24].

::: experimento A portfolio that never gets worse
In the program below, 4% of what is lent each month ends up unpaid, always. What changes is growth, which stops in month 48, and the time until write-off. The figures are invented. Change 1.03 to 1.05 and watch the jump get bigger.
:::

```python rodar
def months(growing, stays, term=24, total=0.04):
    new, rows = [], []
    for t in range(84):
        previous = new[-1] if new else 100.0
        new.append(previous * (1.03 if t < growing else 1))
        live = late = inflow = 0.0
        for age in range(min(t + 1, term + stays)):
            amount = new[t - age]
            if age < term:
                live += amount * (1 - age / term)
            for k in range(4, term + 1):
                if 0 <= age - k < stays:
                    late += amount * total / (term - 3)
            if 4 <= age <= term:
                inflow += amount * total / (term - 3)
        rows.append((100 * late / live, inflow))
    return rows


for name, growing, stays in [
    ("steady, write-off at 9 months", 0, 9),
    ("growing to month 48, 9 months", 48, 9),
    ("growing to month 48, 15 months", 48, 15),
]:
    r = months(growing, stays)
    print(name)
    for t in (47, 59, 71, 83):
        print(f"  month {t + 1}: {r[t][0]:.2f}%")
```

In month 48 the second portfolio shows 2.13%, and the directors celebrate. Then lending levels off, the ratio climbs for three years and reaches 2.88%, which was the truth from the start. No customer changed. The third portfolio adds the two effects: growth and late write-off.

```svg alt="Two bad-loan ratio curves rise from month 48 to month 84: from 2.13 to 2.88 per cent and from 3.27 to 4.80 per cent" legenda="Output of the program above. Growth stops in month 48. No loan got worse, and both curves climb."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M52 30V200H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52.0 173.4L61.2 173.2L70.3 172.7L79.5 172.0L88.7 171.0L97.8 169.9L107.0 168.7L116.2 167.3L125.3 165.9L134.5 164.3L143.7 162.7L152.8 161.1L162.0 159.5L171.2 157.9L180.3 156.4L189.5 154.8L198.7 153.4L207.8 151.9L217.0 150.6L226.2 149.2L235.3 148.0L244.5 146.9L253.7 145.9L262.8 144.9L272.0 144.2L281.2 143.5L290.3 143.0L299.5 142.7L308.7 142.4L317.8 142.2L327.0 142.1L336.2 142.1L345.3 142.0L354.5 142.0L363.7 142.0L372.8 142.0L382.0 142.0" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M52.0 125.7L61.2 125.3L70.3 124.5L79.5 123.4L88.7 122.0L97.8 120.3L107.0 118.4L116.2 116.2L125.3 113.8L134.5 111.3L143.7 108.7L152.8 105.9L162.0 103.0L171.2 100.1L180.3 97.1L189.5 94.1L198.7 91.1L207.8 88.2L217.0 85.3L226.2 82.5L235.3 79.9L244.5 77.4L253.7 75.0L262.8 72.9L272.0 70.9L281.2 69.2L290.3 67.7L299.5 66.4L308.7 65.2L317.8 64.3L327.0 63.5L336.2 62.9L345.3 62.4L354.5 62.0L363.7 61.8L372.8 61.6L382.0 61.5" fill="none" stroke="#c084fc" stroke-width="3.5" stroke-dasharray="8 5"/><text x="376" y="164.04000000000013" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2.88%</text><text x="376" y="51.47402017155389" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">4.80%</text><text x="60" y="193.44359467022718" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2.13%</text><text x="60" y="109.68898057313388" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">3.27%</text><text x="56" y="222" font-size="15" text-anchor="start" fill="#a9b7c6">month 48</text><text x="384" y="222" font-size="15" text-anchor="end" fill="#a9b7c6">month 84</text><text x="218" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Loan quality is the same in every month</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#c084fc">dashed purple: write-off after 15 months</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#facc15">solid yellow: write-off after 9 months</text></svg>
```

The practical consequence is uncomfortable. The non-performing ratio of a growing bank is a mark for the past, divided by the enthusiasm of the present. And the worst moment for the ratio coincides with the worst moment for the bank: the economy cools, lending stops, and the denominator ceases to help at exactly the time when the numerator gets worse.

## What the system must keep for this sum to exist
Half the questions in this lesson die on the same answer: "the system only has today's balance". A database that writes the new status over the old one answers for the photograph and destroys the film. To redo Caetano's sum for any month, six things have to be kept.

1. **One event per change**, with the date it happened and the date it was recorded: fell due, paid, passed 90 days, restructured, written off, recovered, sold.
2. **The original contract** behind each restructuring. Without the link, the old loan disappears as paid and the new one is born with no past.
3. **The date the loan was granted**, which does not change when the contract is restructured. It is what defines the vintage.
4. **The person**, with an identifier that crosses products, and the links between people and companies.
5. **The version of the rule** used in each classification. When the write-off policy changes, both series will have to be shown.
6. **The applications refused**, with the score and the reason, for as long as data protection allows.

The second item is the one most often missing, and it is what makes it possible to answer the fifth question on the list at the end of the lesson. The architecture that links these data to the bank's capital is in [aula:capitalarq].

## The right photograph is taken by vintage
There is a way out of the moving denominator: follow each **vintage**, the set of loans granted in the same month, and ask what share of it has passed 90 days at 6, 12 and 18 months of life. Each vintage is compared with the previous one **at the same age**.

| Vintage | At 6 months | At 12 months | At 18 months |
|---|---|---|---|
| January 2025 | 0.8% | 2.1% | 3.0% |
| July 2025 | 0.9% | 2.4% | not there yet |
| January 2026 | 1.6% | not there yet | not there yet |

The figures are invented. You read down the column. The January 2026 vintage is twice as bad as the one a year earlier at the same age. The ratio for the whole portfolio may take a year to tell you.

The vintage is not perfect. It changes if the bank alters the term of the product, because longer contracts push defaults later. It changes if restructuring resets the clock on arrears. And it takes months to mature, which makes it slow for a decision today. That is why the board of a good credit desk has three layers: early signals (15 or 30 days late in the new vintage), vintages at the same age, and the stock with its inflow and outflow.

Toni dos Santos, in a thesis at the University of São Paulo, used survival models to measure the time to default in three Brazilian loan types: working capital, vehicles and personal loans without payroll deduction. According to the abstract, each type behaves in its own way, and the quality of what was lent during the 2008 recession did not differ from that of other periods [@santos2015]. The second finding goes against the intuition that a crisis produces a bad vintage. One possible explanation, which is this lesson's, is that frightened banks choose better. The damage would be in the vintages from before.

# linhas
## Multiplying three factors hides an assumption
The challenge in the first pass multiplies chance, share lost and amount owed. The market's abbreviations are PD (probability of default, the chance), LGD (loss given default, the share that is lost) and EAD (exposure at default, the amount owed when default happens). The product spread around the world with the second Basel accord [@annibal2009, p. 7]. It looks self-evident, and it carries a condition.

Let $D$ be 1 if the customer stops paying and 0 if not, and let $G$ be the fraction lost. The loss per real lent is $D \cdot G$. The average of a product equals the product of the averages only when the two things vary with no link between them. In general:

$$ \mathbb{E}[D \cdot G] = \mathbb{E}[D] \cdot \mathbb{E}[G] + \text{Cov}(D, G) $$

The covariance is positive when the years with many defaults are also the years with little recovery. There is a good reason for that: in a crisis many people hand back cars and homes at the same time, and the price of what was repossessed falls.

::: exemplo Two possible years
In 8 years out of 10, the chance is 2% and 50% is lost. In the other 2, the chance is 7% and 80% is lost. The figures are invented.

Average chance: $0.8 \times 2\% + 0.2 \times 7\% = 3\%$. Average loss: $0.8 \times 50\% + 0.2 \times 80\% = 56\%$. The product of the averages is 1.68%.

The correct sum adds the two worlds: $0.8 \times 1.0\% + 0.2 \times 5.6\% = 1.92\%$. The plain multiplication left out 0.24 of a point, an eighth of the loss.
:::

Edward Altman, Brooks Brady, Andrea Resti and Andrea Sironi documented the link in United States corporate bonds from 1982 to 2002: when the default rate rises, recovery falls, and the first alone explains more than half of the variation in the second. In simulations with a portfolio of loans, treating the two as independent understated the expected loss and the extreme-loss measures by about 30% [@altman2003, p. 22]. The data are on traded securities, which have a price the day after default. With a bank loan, recovery takes years, and the strength of the link may differ. In Brazil, Evaristo Araújo's thesis at Fundação Getulio Vargas examined 46 private banks between 1994 and 2002, with a recovery rate built from balance sheets. The abstract indicates that it too varied with the default rate [@araujo2004].

## The chance belongs to a group and a period, and not to the person
"Rita has a 3% chance" sounds like a property of Rita. It is a sentence about a group: among many people who resemble her, in the data the bank holds, about 3 in 100 stopped paying within some period. Four questions show what is inside the number.

1. **Over what period?** Three per cent in one year and three per cent over the life of the loan are very different risks.
2. **Of what event?** Over 90 days, restructuring, bankruptcy? Changing the definition changes the chance without changing anyone.
3. **From which years are the data?** The Central Bank describes the estimate it publishes as not conditioned on the economic cycle and, by construction, dependent on the recent performance of similar portfolios [@ref2026, p. 30]. It is slow to notice that the world has turned.
4. **Who was left out?** Repayment is known only for those who received the loan. Those who were refused have no record, and the model learns from a sample that it chose itself.

Jarço Cheregati's dissertation at the University of Brasília shows the two questions a bank asks of the same data: logistic regression answers **whether** the person will fall behind, and Cox's proportional hazards model answers **when** [@cheregati2008]. The second is the one needed to add up losses over the life of the contract, the subject of the next lesson.

## The share lost has two humps, and its mean lies in the valley
Measuring how much is lost after default is harder than it seems, because it involves time, cost and interest.

::: exemplo Recovering 60% and losing 59%
A customer owes 1,000 reais and stops paying. The bank receives 300 reais after one year, spending 60 on collection, and another 300 in the second year. Ignoring time, 540 out of 1,000 came back: a loss of 46%.

With interest at 20% a year, what arrives later is worth less: $240/1.2 = 200$ and $300/1.44 \approx 208$. A total of 408. The loss is 59%. The figures are invented.
:::

Antonio Carlos da Silva, Jaqueline Marins and Myrian das Neves measured this in Brazil, with 9,557 loans to companies that defaulted between 2003 and 2007. The mean was between 47%, under the most favourable assumption, and 92%, under the least favourable [@silva2009]. The distance between the two is not a statistical margin of error. It comes from a decision: what to do with the loans whose ending is unknown.

The most useful finding is the shape. Under the favourable assumption, cases pile up near zero and near one hundred [@silva2009, p. 15]. Either almost everything comes back, or almost nothing does. The mean of 47% falls in a region where there are few loans.

```svg alt="Tall bars near zero and near one hundred per cent lost, short bars in between, with the mean marked in the centre" legenda="Illustration of the two-humped shape the Brazilian study found. The heights are not its data."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><path d="M40 40V190H372" fill="none" stroke="#64748b" stroke-width="2"/><rect x="46" y="98" width="27" height="92" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="78" y="150" width="27" height="40" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="110" y="170" width="27" height="20" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="142" y="178" width="27" height="12" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="174" y="181" width="27" height="9" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="206" y="180" width="27" height="10" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="238" y="176" width="27" height="14" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="270" y="166" width="27" height="24" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="302" y="142" width="27" height="48" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><rect x="334" y="86" width="27" height="104" rx="3" fill="#24435f" stroke="#6aaeff" stroke-width="1.5"/><path d="M206 60V190" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="206" y="50" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mean</text><text x="60" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="352" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="206" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">share lost</text><text x="78" y="84" font-size="15" text-anchor="start" fill="#e6edf3">most comes back</text><text x="330" y="76" font-size="15" text-anchor="end" fill="#e6edf3">little does</text><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The mean falls where hardly any loan is</text></svg>
```

The same study brings a lesson in method that is worth a whole course. In the regression, having collateral appeared linked to a **larger** loss. Does collateral get in the way? The authors explain: when the bank enforces the collateral, the loan leaves the database, and the method counted it as a total loss [@silva2009, p. 20]. The reversed sign described the records, and not the lending. Before debating why a number contradicts common sense, ask what happens to the record on the day when everything goes right.

## The amount owed moves as well
In a loan with instalments, the amount owed goes down. On a card or an overdraft it goes up right before default, because a person in difficulty uses the limit that is left. A customer with a balance of 1,000 and a limit of 5,000 may owe 4,000 by the time they stop. Anyone who works out the loss on today's balance is wrong by a factor of four. The Brazilian rule requires the estimated use of the limit to be taken into account [@cmn4966].

## From risk to price, and from price to who gets in
Put the pieces together and find the lowest viable rate. The bank lends 1, pays $c$ for the money and the running costs, receives $1 + r$ if all goes well and recovers $1 - \lambda$ if it does not. It breaks even when:

$$ (1-p)(1+r) + p\,(1-\lambda) = 1 + c \quad\Rightarrow\quad r^{*} = \frac{c + p\lambda}{1-p} $$

With a cost of 12%, a chance of 3% and a loss of 60%, the lowest rate is 14.2%. With collateral that cuts the loss to 40%, it is 13.6%. For a chance of 20%, the rates are 30% and 25%.

Now turn the question round. If there is a ceiling $\bar r$ that people accept or the law allows, who is the riskiest customer that still fits?

$$ p_{\max} = \frac{\bar r - c}{\bar r + \lambda} $$

With a ceiling of 30%, the cut-off is 20.0% if the loss is 60%, and 25.7% if it is 40%. Better collateral does not make the bank safer. It invites the bank to lend to people who used to be left out. This is the correction that was missing from the challenge in the first pass, where the chance stood still by assumption.

Brazil has tested that prediction. Until 2004, a bank that repossessed a car had to wait for a court decision to sell it, and the process took more than two years. Law 10,931, of August that year, allowed the sale after a short period. Assunção, Benmelech and Silva compared about 17,000 contracts from one large bank, a year before and a year after, with unsecured personal loans as the comparison [@assuncao2014, p. 8-9]. The average term rose from 34.6 to 37.7 months, the average spread fell, and credit reached riskier people and the self-employed. Defaults rose too: by 1.3 percentage points, which the authors translate as a 16.3% greater likelihood of being 90 days late.

Two cautions. The effect on defaults is significant at the 10% level, weak by the standards of the field, and the data come from a single bank. The direction, though, is the one the sum predicted, and the word the authors chose for the result is "democratization". The same law that made it quicker to take the car of someone who does not pay opened the showroom door to people who could not get in. Both halves of the sentence are true, and anyone who tells only one of them is campaigning.

## The cut-off makes two errors, and one of them is in no report
Every approval rule fails in two ways: it approves people who will not pay and refuses people who would. With a rate of 30%, a cost of 12% and a loss of 60%, the prices are different. Approving a bad payer costs 0.12 of the money plus the 0.60 that does not return: 0.72 for each real. Refusing a good payer costs the margin that never came: $0.30 - 0.12 = 0.18$. Four good payers make up for one bad one. It is another way of seeing the 20% cut-off.

The two errors have opposite visibility. The bad payer who was approved becomes a line in the non-performing loans, with a name, an amount and a meeting. The good payer who was refused becomes nothing. Nobody rings to say "I would have paid". A team judged only on non-performing loans learns to reduce the error that can be seen by increasing the one that cannot.

There are two remedies, and both cost something. The first is to approve on purpose a small, randomly chosen sample of those who fell a little below the cut-off, with limited amounts, and to measure. The second is to follow those who were refused and got credit elsewhere. Without one of the two, the bank does not know whether the cut-off is right. It knows that the people above it pay.

## Two banks with the same expected loss and opposite fates
The expected loss is an average. A bank fails in a year, and not in an average. What decides the size of the bad year is how closely the customers' fates are linked.

The most widely used model supposes that each customer has a financial health $X$ made of two parts: one common to all, the economy $Z$, and one of their own, $\varepsilon$.

$$ X = \sqrt{\rho}\, Z + \sqrt{1-\rho}\; \varepsilon $$

The customer stops paying when $X$ falls below a limit chosen so that the average chance is $p$. With $Z$ and $\varepsilon$ normal and independent, the variance of $X$ is 1 and the limit is $\Phi^{-1}(p)$. Given the economy $Z = z$, default requires $\varepsilon$ to be below what is left:

$$ p(z) = \Phi\!\left( \frac{\Phi^{-1}(p) - \sqrt{\rho}\, z}{\sqrt{1-\rho}} \right) $$

In a portfolio with many small customers, the individual part cancels out, and the fraction that stops paying is $p(z)$. The bad year is a low $z$. The program works out that fraction for an average chance of 3%.

```python rodar
from statistics import NormalDist

n = NormalDist()


def rate(chance, link, severity):
    a = n.inv_cdf(chance) + link**0.5 * n.inv_cdf(severity)
    return n.cdf(a / (1 - link) ** 0.5)


years = [("ordinary", 0.5), ("1 in 10", 0.9), ("1 in 100", 0.99), ("1 in 1,000", 0.999)]
print("year         no link        linked")
for name, severity in years:
    loose = 100 * rate(0.03, 0.0, severity)
    tied = 100 * rate(0.03, 0.15, severity)
    print(f"{name:12} {loose:8.1f}% {tied:12.1f}%")
```

With $\rho = 0$, every year is the same. With $\rho = 0.15$, a value chosen for the lesson, the ordinary year is **better** than the average, at 2.1%. The average of 3% is pulled up by a few terrible years: 14.4% in the worst of a hundred.

```svg alt="Bars: with separate fates about 30 defaults in any year; with linked fates 21 in an ordinary year, 67 in the worst of ten and 144 in the worst of a hundred" legenda="The expected loss is the same in both cases. What changes is the size of the bad year."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A thousand customers, a 3% chance each</text><text x="16" y="58" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">separate fates</text><rect x="130" y="68" width="44" height="15" rx="3" fill="#34d399"/><text x="122" y="81" font-size="15" text-anchor="end" fill="#a9b7c6">ordinary year</text><text x="179.5" y="81" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">30</text><rect x="130" y="90" width="44" height="15" rx="3" fill="#34d399"/><text x="122" y="103" font-size="15" text-anchor="end" fill="#a9b7c6">1 in 10</text><text x="179.5" y="103" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">30</text><rect x="130" y="112" width="44" height="15" rx="3" fill="#34d399"/><text x="122" y="125" font-size="15" text-anchor="end" fill="#a9b7c6">1 in 100</text><text x="179.5" y="125" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">30</text><text x="16" y="150" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">linked fates</text><rect x="130" y="160" width="30" height="15" rx="3" fill="#fb8b8b"/><text x="122" y="173" font-size="15" text-anchor="end" fill="#a9b7c6">ordinary year</text><text x="166.45" y="173" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">21</text><rect x="130" y="182" width="97" height="15" rx="3" fill="#fb8b8b"/><text x="122" y="195" font-size="15" text-anchor="end" fill="#a9b7c6">1 in 10</text><text x="233.14999999999998" y="195" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">67</text><rect x="130" y="204" width="209" height="15" rx="3" fill="#fb8b8b"/><text x="122" y="217" font-size="15" text-anchor="end" fill="#a9b7c6">1 in 100</text><text x="344.79999999999995" y="217" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">144</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">customers who stop paying</text></svg>
```

Notice what this does to memory. A management team that has lived through seven ordinary years saw 2% and concluded that the models were gloomy. It learned a false lesson from true data.

## Five thousand contracts can be worth six hundred
The link between fates also comes from size. There is a short measure for that, the Herfindahl index: add up the square of each customer's share of the portfolio. The inverse of the result tells you how many **equal** customers the portfolio amounts to.

A portfolio with 5,030 customers, in which thirty account for 21% and the other 5,000 share the rest, has an index of 0.0016. It amounts to about 627 equal customers. Whoever counts contracts sees five thousand. Whoever counts risks sees six hundred. And the measure is still kind, because it treats the thirty large ones as independent. If all of them put up buildings in the same city, what is left is little more than one customer with thirty names.

The index is a beginning, and not a limit. It sees size and does not see the sector, the region or the shared collateral. That is why the list in the Brazilian rule has six kinds of concentration, and the size of the customer is only the first [@cmn4557].

## The average is one matter, survival is another
The distance between the average and the bad year is the **unexpected loss**. Provisions cover the first, capital covers the second, and the division between the two is the subject of [aula:bancocapital] and [aula:capitalarq]. What matters here is the condition of use. Michael Gordy proved that the capital for each loan can be worked out from its own file, without looking at the rest of the portfolio, only if there is a single common risk factor and no customer is too large [@gordy2003]. A bank with thirty giant customers in the same sector breaks both conditions. That is the next case.

# quebre
## A bank that saw the loss coming and chose the lowest estimate
The hurried summary in the first pass praised a fall of 40 million. The next case has the same structure, with three more zeros, and is documented by the two British regulators.

HBOS was one of the largest banks in the United Kingdom. Its assets went from £477 billion in 2004 to £690 billion in 2008, about 10% a year. Between 75% and 80% of its lending was tied to property, which management saw as safe. The thirty largest customers of the corporate division made up 15% of its portfolio at the end of 2005 and 21% in September 2008. In 2007, with the market already turning, that division grew by 22% and the international one by 38% [@hbos2015, p. 23].

The loss indicators were calm. From 2005 to 2007, the bank recognised between £1.7 billion and £2.1 billion a year. In the first half of 2008, £1.3 billion. In the whole of 2008, £13.5 billion. By 2011 the total had reached £52.6 billion, 10% of the loans and securities held at the end of 2008 [@hbos2015, p. 24-26].

| Division | Loss recognised, 2008 to 2011 | Share of the 2008 portfolio |
|---|---|---|
| Retail | £6.6 billion | 3% |
| Corporate | £21.9 billion | 18% |
| International | £15.5 billion | 25% |

Four pieces of this lesson appear together. **Growth** kept the ratio low. **Concentration** linked the fates: thousands of contracts, a single factor. **Collateral** in property was worth a great deal while nobody needed to sell it. And there was **delay in admitting it**. The report says that the business areas were reluctant to accept that loans were going bad and to move them to the specialist team. When they did, the team could not cope with the volume. The corporate division's provisions sat, consistently, at the least prudent end of the range that the external auditors would accept [@hbos2015, p. 24-25].

That last sentence describes a decision that fits inside the rules. When there is an acceptable range, somebody chooses the point. One choice at the optimistic end proves nothing. Choosing the same end every quarter is a pattern, and a pattern can be measured.

The report is careful about cause. The recession contributed, and the lack of short-term money was what brought the bank down on 1 October 2008. The extent of the loss, however, was decided by the policies of the good years [@hbos2015, p. 26]. The story is told by the regulators, who examine their own failings in the same document. A report written seven years later also sees clearly signs that in 2006 were competing for attention with many others.

## Restructuring can save a company or hide a loss
The third exit from the tank, restructuring, is the most ambiguous. The same act serves two purposes. For a sound company that had a bad quarter, stretching the debt avoids a pointless bankruptcy. For a bank with little capital, stretching the debt of a company with no future avoids recognising the loss now. The second practice is known as evergreening.

**Japan.** Joe Peek and Eric Rosengren studied companies on the Tokyo stock exchange in the 1990s. Those in the worst condition were **more** likely to receive fresh credit, and the effect was stronger in banks close to minimum capital. The new credit paid the interest on the old [@nber2003]. The result became a landmark. In 2016 Hitoshi Inoue, Kiyotaka Nakashima and Koji Takahashi redid the sums and disagreed with one piece of it: under the original model, worked out properly, Japanese banks diverted credit to unviable companies **whatever** their level of capital [@inoue2016]. The phenomenon still stands. The explanation through low capital loses strength.

**India.** In 2008 the Indian central bank allowed loans restructured because of the crisis to stay classified as standard, with smaller provisions. The intention was to help sound companies that were short of cash for a while. Anusha Chari, Lakshita Jain and Nirupama Kulkarni followed more than 8,000 companies. The weakest banks also increased credit to insolvent ones, healthy companies in the same industries lost credit, and the pattern continued after the permission ended [@chari2021, p. 4-6]. In 2013, restructured loans were about 70% of all distressed lending in public banks and 50% in private ones. While that hidden part was rising, the official non-performing ratio was falling [@chari2021, p. 12].

**Brazil.** Frederico Mourad, Rafael Schiozer and Toni dos Santos had access to something rare: almost 13 million company loans more than 60 days overdue, from 2012 to 2018, practically the entire system. About 8.8% were restructured, and more than 80% of those restructurings happened in under four months. Three results matter here [@mourad2020, p. 7 and 25-27]:

- where collateral is hard to seize, the bank restructures more: 3.6 percentage points more than for contracts with a fiduciary lien, which can be enforced out of court;
- those restructured before are more likely to be restructured again: 0.84 of a point more for each earlier month with a restructuring;
- if the company has another loan up to date with the same bank, the likelihood rises by 1 point.

The third result has two readings, and the authors give both. The loan that is up to date may be a sign that the company can still pay. Or it may be an incentive: under the rule at the time, one bad contract forced the bank to raise provisions on all of that customer's contracts, and restructuring the bad one avoided the contagion. The data do not fully separate the hypotheses. The lesson in design remains: a rule made so that the bank would see the whole customer also gave it one more reason to dress up a part.

::: limite What none of these studies proves
All three show that restructuring serves to hide **as well**. None shows that most restructurings hide. Treating every one as fraud would be another mistake, and it punishes first the person who came to the bank early and in good faith.
:::

The practical test comes from Basel: a restructured exposure keeps a label of its own, and gaining time does not promote it to a good loan [@bcbs2017, p. 7]. To leave the list it takes a period of payments on time and evidence of ability to pay. The question for the meeting is short: "of the loans that left the stock through restructuring a year ago, how many have come back?".

## Two studies of the same Greece, two answers
Greece in the 2010s had one of the worst waves of default in Europe. Whose fault was it? Dimitrios Louzis, Angelos Vouldis and Vasilios Metaxas used data on the nine largest banks from 2003 to 2009 [@monokroussos2016, p. 11]. The abstract of their paper concludes that the economy explains most of it and that **management quality** counts as well, with differences between mortgages, business and consumer loans [@louzis2012].

Platon Monokroussos, Dimitrios Thomakos and Thomas Alexopoulos asked the question again with data from 2005 to 2015. Their answer: the fall in activity explains the surge, and there is no evidence that the banks lent too aggressively [@monokroussos2016, p. 2].

How do two serious groups disagree? The period is different: the first ends before the disaster, and the second includes a recession so large that any other factor looks small beside it. The method is different: the first compares banks, and the second follows the system as a total, in which differences between one bank and another disappear. And there is the chair of whoever is writing. The first author of the second study was chief economist at one of the large Greek banks, and the text says so near the front. That information does not cancel the result. It changes the question you put to it.

The reading that reconciles the two is this lesson's. The recession explains why **everyone** got worse. Management explains why **some** got worse than others. Whoever runs a bank answers for the second part, and tends to quote the first.

## A ruling reaches people who were not in court
Lending also depends on who settles the dispute. Pedro Amoni, in a thesis at Fundação Getulio Vargas, used a fact that is helpful for research: in Brazil, cases are allotted at random among judges in the same district. Some favour the debtor more than others, and the bank does not choose who will decide. According to the abstract, after an unfavourable ruling the bank restricts credit straight away, and the restriction hits small companies that had nothing to do with the case [@amoni2024].

A court also counts through the time it takes. Jacopo Ponticelli and Leonardo Alencar compared neighbouring municipalities after the 2005 reform of the bankruptcy law, which gave more protection to secured lenders. The law was the same across the country. Where courts were less congested, secured lending and industrial investment grew more [@ponticelli2016]. Part of what we call credit risk, then, is not in the customer or in the bank. It is in the queue at the courthouse.

The random allotment makes the first result more credible than an ordinary comparison between cities. Interpretation calls for calm. The study does not say that the judge was wrong or that the debtor in the case was not right. It says that an individual decision has a collective cost that nobody in the case represents. On the other side, quick enforcement also has a cost that does not appear in the lending chart: that of the worker who loses the car they worked with. The study of Law 10,931 measured the first half, and not the second.

## Six levers that move the ratio without moving the customer
Putting the evidence together, you can list what improves the published ratio without anyone paying better. Every lever is lawful when used for the right reason.

| Lever | Effect on the ratio | Legitimate reason | Where it leaves a trace |
|---|---|---|---|
| Write off sooner | Falls | Nothing left to recover | Write-offs, and later recoveries that look too high |
| Grow fast | Falls | There are good customers to serve | Young vintages at the same age |
| Lengthen terms | Falls for a while | The instalment fits the pocket | Average term and a slower vintage |
| Restructure | Falls | The person stumbled | Rate of return to arrears |
| Sell the bad portfolio | Falls | Someone else collects better | Sale price and loss on the day |
| Change the definition | Either way | The rule changed | Footnote and restated series |

The right-hand column is the one that matters to whoever audits or builds the dashboard. Every apparent improvement pushes the problem into another number. If the neighbouring number is not published beside it, choosing what to publish is already an opinion. The general phenomenon, a measure that loses its meaning once it becomes a target, is covered in [aula:goodhart].

## Do lenders who sell their loans judge worse? A quarrel that teaches method
The fourth way out is a sale. The bank lends and passes the contract to a fund. If the loss will be someone else's, why spend money on knowing the customer? The suspicion is old, and the case of American mortgages before 2008 looked like proof.

Benjamin Keys, Tanmoy Mukherjee, Amit Seru and Vikrant Vig found an ingenious way to test it. Buyers of mortgages used a cut-off score of 620. A person on 621 is almost the same as one on 619, but the first one's contract is quicker to sell. If lenders relax when they can sell, contracts **a little above** the cut-off should do worse, although the scores are better. That is what they saw: about 10% to 25% more defaults in the group that sold more readily [@keys2010].

Ryan Bubb, of New York University, and Alex Kaufman, of the Federal Reserve, challenged the reading. The jump at 620 existed before the resale market grew, continued after it vanished, and appeared in groups of contracts where the chance of sale made no jump at all. Their explanation: lenders also use the 620 cut-off to decide **how much to investigate**, because they were told to. Below it they investigate more, and those approved turn out better. The jump in defaults, then, does not prove that selling caused the slackness [@bubb2011, p. 1-2].

The episode is worth more for the method than for the verdict. The first paper had an elegant design and a hidden assumption: that nothing else changed at 620. The second went looking for the jump where it should not exist, and found it. That is the test to ask of any credit analysis that shows "the effect" of a cut-off rule: does the step also appear where the rule does not apply?

Bubb and Kaufman did not prove that selling is harmless. They showed that this piece of evidence is not enough to convict. The Brazilian rule settled the doubt through duty: from July 2027, the intention to pass the loan on does not excuse the bank from assessing the customer as if it were going to keep them [@cmn5349].

## A more accurate model can be a more unequal one
Banks replace plain rules with machine learning to estimate the chance of default. The gain in accuracy is real. The missing question is for whom.

Andreas Fuster and co-authors gave the theoretical answer in a sentence worth memorising: a technique that predicts better produces predictions that are more **spread out**. People who used to get the group's score start getting their own, and that creates winners and losers compared with the old rule. With data on United States mortgages, they estimated that Black and Hispanic borrowers were less likely to gain from the switch. Total lending would grow slightly for every group, and the gap in interest rates between them would widen. Most of the effect came from the model's flexibility, and only a smaller part from its ability to guess race from other information [@fuster2022]. Removing the "race" column from the data, therefore, does not solve it.

Sociology looks at the same object from another angle. Marion Fourcade and Kieran Healy recall that the credit score was also born as a promise of fairness: replacing the judgement of a manager, who refused entire neighbourhoods because of the colour of the people living there, with a sum that was the same for all. Access did increase. With it came a new division, in which each score band gets a price, and the score begins to count in insurance, renting and jobs [@fourcade2013, p. 559-562]. Advantage piles up on one side, and disadvantage on the other.

The circuit has one more turn, which this lesson derives from the price formula. Someone charged a higher rate has a larger instalment. A larger instalment raises the chance of not paying. The default confirms the score. The model seems to have predicted what it partly produced. Breaking the doubt takes a test: offer the lower rate to a small random sample and see how many pay.

## The person who cannot pay is also part of the sum
So far the loss has been the bank's. On the other side there is somebody. In Brazil, according to the Central Bank, 61.2 million borrowers had an income of up to two minimum wages, against 4.4 million above ten [@ref2026, p. 37-38]. In 2026 the share of income committed to debt reached the highest level in the series, driven by cards and unsecured loans [@ref2026, p. 31]. In those products and in car finance, the risk of each new loan grows above all once more than 40% of income is already committed [@ref2026, p. 39].

Law 14,181, of 2021, gave the problem a name. **Over-indebtedness** is the manifest impossibility for a person, in good faith, to pay all their consumer debts without compromising the minimum needed to live [@lei14181]. The definition changes the point of view: the centre is no longer the delay, and becomes the life that is left after the instalment. Someone can be perfectly up to date and over-indebted, because they pay with the food money. The non-performing ratio does not see that person.

Debt weighs on health too. Elizabeth Sweet and colleagues studied 8,400 young adults in the United States. High debt relative to assets appeared alongside more stress, more symptoms of depression, poorer self-reported health and higher diastolic blood pressure, even after allowing for the person's earlier condition [@sweet2013]. It is an association, and not proof of cause: health problems also create debt.

In November 2026 the National Monetary Council brought the matter into risk management. Resolução CMN 5.349 requires banks to measure two ratios per customer: total debt over annual income, and the monthly commitment to debt payments. Each bank defines what is high risk and what is excessive risk, limits total exposure to customers at the high level, and needs mechanisms that restrict new debt when it worsens a commitment that is already excessive. It comes into force on 1 July 2027 [@cmn5349]. Two details deserve watching. The threshold belongs to the bank, with the possibility of the Central Bank setting a standard one. And the rule also applies when the bank intends to pass the loan to third parties, a situation in which the interest in choosing well tends to be smaller.

::: debate Does refusing credit protect or exclude?
**In favour of restricting:** someone who already commits half their income tends to pay the new debt with another debt. The bank that lends knowing this profits from the interest before the fall.

**In favour of lending:** someone refused at the bank does not stop needing the money. They go to the store card, to the loan shark, or fall behind on the electricity bill. And the restriction falls hardest on people with lower and irregular incomes.

**Where each one is right:** it depends on what the new debt does. Swapping three expensive debts for one cheaper debt lowers the commitment, and the rule targets only borrowing that raises it. A debt taken on to pay another, at the same rate, postpones and adds cost. The useful question is not "how much does this person already owe?" but "does the total instalment go up or down after signing?".
:::

# agora
## Exercises, from reading a report to a qualifying exam

::: exercicio 1. The sentence in the presentation
A fictional bank says: "non-performing loans fell from 3.8% to 3.5% in a year when the portfolio grew by 28%". The length of stay in the stock is nine months, and a loan takes about a year to begin falling behind. Does the sentence let you say that lending improved?
:::

::: solucao
No. With $m = 1$ and $T = 0.75$, growth alone multiplies the ratio by $e^{-g}\,(1-e^{-0.75g})/(0.75g)$. For $g = \ln 1.28 \approx 0.247$, the factor is about 0.71. If the portfolio had been still before, unchanged quality would take 3.8% to somewhere near 2.7%. The ratio fell by **less** than growth would explain. The suspicion, then, is of deterioration.

The sum assumes that growth has lasted long enough and that it was zero before, and neither was stated. The right answer is to ask for the inflow into non-performing divided by the portfolio of a year ago.
:::

::: exercicio 2. Three numbers on the same line
Start of the half-year: 900 million more than 90 days overdue. End: 870. Write-offs: 260. Restructured loans that left the stock: 140. Customers who started paying again: 50. Work out the inflow and write the summary in two sentences.
:::

::: solucao
$E = 870 - 900 + 260 + 140 + 50 = 420$ million. Summary: "The stock fell by 30 million, because 450 went out and 420 came in. Of the outflow, 50 came from customers who started paying again; the other 400 are write-offs and restructurings, and in six months we will report how many of the restructured loans have fallen behind again."

Anyone who stopped at "fell by 30" would have left out that only a ninth of the outflow was good news.
:::

::: exercicio 3. The order of the averages
A portfolio has three scenarios for the year, with probabilities of 60%, 30% and 10%. The chances of default are 2%, 4% and 10%. The shares lost are 40%, 50% and 70%. Work out the correct expected loss, the product of the averages and the covariance. What changes if the director asks for "the loss in the most likely scenario"?
:::

::: solucao
Correct: $0.6 \times 0.8\% + 0.3 \times 2.0\% + 0.1 \times 7.0\% = 0.48 + 0.60 + 0.70 = 1.78\%$. Averages: chance of $1.2 + 1.2 + 1.0 = 3.4\%$; loss of $24 + 15 + 7 = 46\%$. Product: 1.564%. Covariance: 0.216 of a percentage point.

The most likely scenario would give 0.8%, less than half. The scenario with a 10% chance contributes almost 40% of the expected loss on its own. Asking for "the most likely" is asking not to see the part that breaks banks.
:::

::: exercicio 4. Collateral and new people
A bank charges at most 28% a year, has a cost of 13% and loses 65% without collateral. With a new form of collateral, it loses 35%. (a) Who is the riskiest customer accepted in each case? (b) Should the portfolio's non-performing loans rise or fall? (c) The directors promised shareholders "fewer non-performing loans with more collateral". What do you write to them?
:::

::: solucao
(a) Without collateral: $0.15/0.93 = 16.1\%$. With collateral: $0.15/0.63 = 23.8\%$. (b) If the bank uses the new room, they rise, because customers with a chance between 16.1% and 23.8% come in. If it keeps the old cut-off they may even fall, because people with something to lose try harder.

(c) "Collateral reduces the loss per default, and not the number of defaults. If we grow into the room it opens, non-performing loans rise and profit may rise as well. That is what was observed in Brazilian car finance after 2004. I propose that we promise a loss figure, and not a non-performing ratio, and publish both."
:::

::: exercicio 5. Proof
Prove that, in the one-factor model, the fraction of defaults in the median scenario ($z = 0$) is smaller than the average chance $p$ whenever $p < 1/2$ and $0 < \rho < 1$. Explain what this does to the experience of someone who has worked only in ordinary years.
:::

::: solucao
In the median scenario, $p(0) = \Phi\big(\Phi^{-1}(p)/\sqrt{1-\rho}\big)$. Since $p < 1/2$, the number $a = \Phi^{-1}(p)$ is negative. Since $0 < \sqrt{1-\rho} < 1$, dividing $a$ by it increases the magnitude and makes the number more negative: $a/\sqrt{1-\rho} < a$. The function $\Phi$ is increasing, so $p(0) < \Phi(a) = p$. $\blacksquare$

In more than half of all years, then, the observed rate is below the true average. Whoever accumulates ordinary years accumulates evidence that risk is lower than it is, without having made any error in the sums. The correction comes from outside one's own experience: long series, other countries, scenarios.
:::

## A qualifying case: whether to buy Banco Jatobá's portfolio
::: exercicio 6. The file
Banco Alameda can buy the personal loan portfolio of Banco Jatobá. Both are fictional, and the figures are invented. The portfolio totals 8 billion reais. The file says:

- Non-performing loans of 3.1%, against a market average of 4.6% for the product.
- The portfolio grew 45% in the last year and 40% in the one before.
- Write-off at 180 days overdue. The market average is 450 days.
- Restructurings: 9% of the portfolio in the last twelve months. The file calls them "regularised customers".
- 2024 vintages: 5.0% non-performing at twelve months. 2025 vintages: 7.1% at the same age.
- The approval model was replaced in January 2025 by a machine learning one, "with 12% more accuracy".
- 38% of customers have more than half their income committed. In 2023 it was 24%.
- The seller asks a price equivalent to an expected loss of 4%. Alameda's commercial team has a bonus tied to closing the deal.

The directors want a two-page recommendation in ten days. Cover: (1) what the 3.1% says; (2) an estimate of your own for the loss, with its assumptions; (3) what to ask for that was not supplied; (4) the recommendation, with a price or a condition; (5) the customers.
:::

::: solucao A defensible answer, with comments
**(1) The ratio.** Three forces push the 3.1% down: write-off at 180 days, growth of 45%, and 9% of restructurings outside the stock. By the stock rule, a loan stays only three months on Jatobá's list, against twelve in the market. With an equal stay, the ratio would be several times higher. The comparison with 4.6% means nothing.

**(2) The estimate.** The vintage is the best information. If 7.1% stop paying within twelve months and the contract lasts longer than that, supposing 10% to 13% over its life is prudent. It is an assumption, and must be declared. With a loss of 60% and no collateral, the expected loss is between 6% and 8% of the amount lent, and not 4%. Over the balance that remains, the number depends on the average age of the portfolio, which the file does not give. A crisis scenario, with chance and loss rising together, goes above 10%.

**(3) What is missing.** Monthly inflow at 90 days; complete vintages by month and channel; what became of the restructured loans after six months; recoveries with dates and costs; how many of the customers are already Alameda's; the new model's performance by income band, region and age; and what "12% more accuracy" measures, on which sample.

**(4) Recommendation.** Do not buy at the price asked. Two ways out are defensible. The first is to buy only the 2024 vintages, already mature, at a price for 7%. The second is to buy everything with the seller keeping the first 8% of losses for two years, which puts its interest on our side. The commercial team's bonus should move from closing the deal to the result after eighteen months. **Review:** if the monthly inflow shows a fall since July, reopen the negotiation.

**(5) The customers.** 38% with more than half their income committed is a problem before it is a number. The purchase is justified only with a plan for them: swap expensive debt for cheaper debt when the total instalment falls, and sell no new credit to people in that group. From July 2027, Resolução CMN 5.349 will require a policy for this, including for loans originated by third parties.

**Another answer also stands up:** decline, and offer credit to Jatobá's good customers one by one. It is slower and avoids inheriting a model that nobody at Alameda understands. It loses force if another buyer is ready.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Reading the 3.1% | Compares it with 4.6% | Points to write-offs or growth | Joins the three forces and gives the direction of each |
| Estimate | Accepts the 4% | Uses the vintage | Declares assumptions, gives a range and deals with a crisis |
| Data | "Ask for more data" | Lists fields | Says which decision each field changes |
| Incentives | Does not see them | Mentions the bonus | Redesigns the contract and the bonus |
| People | Absent | Mentions the debt burden | Proposes a plan that can be checked |

## A research project that fits in a term
**Question.** Did banks that changed their write-off policy more in 2025 also change more how often they explain non-performing loans by "regulatory effect" in their reports?

**Method.** A documentary study of the quarterly reports of ten to fifteen listed banks, from 2023 to 2026. From each, extract stock, inflow, write-offs and portfolio. Work out the ratio that would exist with the 2024 length of stay. Sort management's text into four kinds of explanation: rule, economy, management and mixed.

**Data.** All of it is public. Two people classify separately and report their agreement.

**Analysis.** Compare the part of the rise that your sum attributes to the rule with the part that the text attributes to it. What matters is the difference, and whether it is larger in banks where the inflow also got worse.

**Threats to validity.** Not every bank publishes the inflow, and the gap may not be random. The portfolio changes in composition. The text is written by lawyers, and silence may be caution. With fifteen banks, treat the result as description.

**What would change the conclusion.** If the difference has no relation to the deterioration in inflow, the regulatory explanation is information, and not an excuse.

# lembrar
## What is in dispute
**Predicting default or understanding its cause.** Models are getting better at ranking people by risk. They remain silent about what to do for whoever is at the end of the queue. A low score does not say whether the person needs time, another income or distance from the card. Predicting has become cheap. Acting well is still expensive.

**Prudence or inclusion.** The same change in the law took credit to people who had none and raised defaults [@assuncao2014]. No neutral number says whether it was worth it. There is a choice about how much default a society accepts so that more people can buy a car, and about who pays for it.

**Hard rule or judgement.** The old Brazilian rule required write-off on a fixed date, and gave a series that was comparable and sometimes silly. The new one asks for judgement, and gives a truer portrait of each bank and a series that nobody can compare without a footnote. The Central Bank's box on 2025 is proof that the exchange has a price.

## Three open questions and how to investigate each one
::: aberto Does loan recovery fall as defaults rise in Brazilian banks?
**Why it is open:** the strongest evidence is from American securities, and the authors themselves treat the extension to bank loans as something to be confirmed [@altman2003]. The Brazilian study with contract data had little explanatory power, less than 10% of the variation [@silva2009, p. 21].
**Method:** cohorts of contracts that defaulted in the same quarter, with recovery followed for five years.
**Data:** the Central Bank's credit register, open to its own researchers or in partnership.
**Threat:** the 2025 change of rule alters what leaves the database and when.
**What would change the conclusion:** if the link disappears once secured and unsecured loans are separated, the problem is the price of the asset, and not default.
:::

::: aberto Does restricting credit by debt burden help the people restricted?
**Why it is open:** Resolução CMN 5.349 only comes into force in July 2027, and its effect on people does not yet exist to be measured [@cmn5349].
**Method:** compare people slightly below and slightly above the threshold each bank chooses.
**Data:** total debt, arrears, household bills and credit outside the banking system, two years later.
**Threat:** informal debts do not appear in the data, and they are exactly the escape route.
**What would change the conclusion:** if people slightly above the cut-off have less total debt and no more informal debt, the protection works.
:::

::: aberto How much of the power to predict is power to produce?
**Why it is open:** Fourcade and Healy describe the accumulated advantage of the score, and Fuster and co-authors measure who gains from the model. Neither isolates how much of the default is caused by the higher rate the score imposed [@fourcade2013; @fuster2022].
**Method:** draw the rate at random within a narrow range, with the same approval.
**Data:** payment over 24 months, by entry score and rate received.
**Threat:** the ethics of the draw. It is acceptable only if everyone receives a rate equal to or lower than the normal one.
**What would change the conclusion:** if the rate does not alter payment, the score describes; if it does, the score takes part.
:::

## Take this into Monday
When someone presents the non-performing ratio, take seven questions:

1. What is the definition, and has it changed in the last two years?
2. How much came into the stock, in money and in contracts?
3. How much went out, and through which of the three doors?
4. How much did the portfolio grow, and what do vintages at the same age show?
5. Of those restructured a year ago, how many have fallen behind again?
6. Which are the ten largest names or sectors, and what do they have in common?
7. Who was refused, and how do we know the refusal was right?

If there is time for only one, choose the second. It is the only one that cannot be improved by write-off policy, by growth or by restructuring.

**When not to use this.** A cooperative with 200 loans needs no default model and no correlation. It needs to know the 200 stories and add up the arrears on one sheet. With few contracts, a single case changes the entire ratio, and statistics lend an appearance of precision that does not exist. And nothing in this lesson replaces the opinion of whoever is responsible for the accounts, for collections or for defending a person in debt: it explains the numbers, and does not advise on a real case.
