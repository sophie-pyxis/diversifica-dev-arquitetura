# ideia
## Capital is not stored anywhere
The first pass said that capital takes losses. It did not say where capital lives, and the answer is a surprise: nowhere. Capital is a **difference**. It is what remains when everything the bank owes is taken away from the value of everything it owns.

Complete the Banco Alameda sheet with what it left out. The bank is fictional and the figures, in millions, are invented. It has 1,200 in assets: 48 in cash and securities that sell quickly, and 1,152 in loans and other slow assets. It owes 1,090 to depositors and to others who lent to it. The difference is 110.

Look for the 110 among the things it owns. No drawer carries that name. Part of it became a loan, part became a building, part became a security. That is why Selma told the chairman that the money was out on loan. She was right for a reason deeper than haste: capital records **who bears the loss**, and not **what is in the vault**.

```svg alt="Two columns of the same height. On the left, what the bank owns: a thin strip of 48 in cash and 1,152 in loans. On the right, who paid: 1,090 from creditors and 110 of capital" legenda="Figures in millions, invented. The two columns always have the same height. A loss shortens the left one, and the purple strip is the first to shrink on the right. A withdrawal shortens both, and the purple strip stays the same."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><text x="96" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">what it owns</text><text x="262" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">who paid for it</text><rect x="20" y="42" width="152" height="14" rx="0" fill="#34d399" /><rect x="20" y="58" width="152" height="226" rx="0" fill="#1d3b5c" stroke="#6aaeff" stroke-width="2" /><text x="96" y="158" font-size="15" text-anchor="middle" fill="#e6edf3">loans and</text><text x="96" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">slow assets</text><text x="96" y="204" font-size="20" text-anchor="middle" fill="#e6edf3" font-weight="700">1,152</text><rect x="186" y="42" width="152" height="220" rx="0" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="262" y="138" font-size="15" text-anchor="middle" fill="#e6edf3">depositors and</text><text x="262" y="158" font-size="15" text-anchor="middle" fill="#e6edf3">other lenders</text><text x="262" y="186" font-size="20" text-anchor="middle" fill="#e6edf3" font-weight="700">1,090</text><rect x="186" y="264" width="152" height="20" rx="0" fill="#c084fc" /><text x="262" y="280" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">capital: 110</text><text x="20" y="310" font-size="15" text-anchor="start" fill="#34d399">cash: 48, the thin strip at the top</text><text x="20" y="334" font-size="15" text-anchor="start" fill="#c084fc">capital: the difference, not a drawer</text></svg>
```

From here come two words that everyday speech mixes up.

::: definicao Solvency and liquidity
A bank is **solvent** when its assets are worth more than its debts. The question is about value: if everything were sold calmly, would anything be left?

A bank is **liquid** when it can pay each debt on the day it falls due, without selling in a hurry at a bad price. The question is about time: does the money arrive before the bill?
:::

Liquidity itself splits in two. **Funding** liquidity is how readily the bank finds new money from those who lend to it. **Market** liquidity is how readily an asset sells without pushing its price down. Both tend to vanish on the same day, and that is half the story of this lesson. The detailed measurement of liquidity, with the LCR and the NSFR line by line, belongs to [aula:liquidez]. Here they come in as the other side of the conversation.

## Three kinds of capital with the same name
When three people in a bank say "capital", they may be speaking of three numbers.

| Capital | Who uses it | Question it answers |
|---|---|---|
| **Accounting** capital, or equity | Accountants and investors | How much is left, by the rules of the balance sheet? |
| **Regulatory** capital, in Brazil the *Patrimônio de Referência* | The supervisor | How much of what is left truly absorbs losses, and when? |
| **Economic** capital | The risk team | How much would it take to survive a very bad year, by our own model? |

The distance between the first and the second teaches a great deal. Brazil's rule deducts from the best-quality capital several assets that the balance sheet accepts. They include goodwill paid when buying other companies, tax credits that are worth something only if there are future profits, and **intangible assets** [@cmn4955, art. 5]. The reason is the same for all of them: at the moment of loss, these assets are worth little or nothing.

Notice the last item, because it lives close to people who design systems. Software recorded as an asset is an intangible. On the balance sheet, investing 10 million in an in-house system swaps cash for an asset, and equity stays the same. In regulatory capital, the asset leaves the sum and the 10 million is deducted. The decision to record spending as an asset, seen in [aula:ativo], has a consequence in a bank that other companies do not face. The exact treatment depends on the type of asset and on the accounting standard: confirm it with the accounting team and the capital team of your own bank.

## Four neighbours that get mistaken for capital
In meetings, four different things are nicknamed "the bank's reserve". Telling them apart prevents half the arguments.

| Neighbour | What it is | Why it is not capital |
|---|---|---|
| **Provision** | An amount already taken off profit for losses the bank expects | It covers the **expected** loss; capital covers the unexpected one |
| **Reserve requirement** (*compulsório*) | A share of deposits held at the central bank | It is customers' money, among the assets; it does not absorb losses |
| **Liquid asset** | Cash and securities that sell quickly | It says what the bank pays with, not who loses |
| **Guarantee fund** | A fund kept up by banks that pays some depositors if one of them fails | It sits outside the bank and comes in after the failure |

The reserve requirement is the most Brazilian of the four. The central bank also uses it to speed up or slow down lending. João Barroso, Rodrigo Gonzalez and Bernardus Van Doornik followed nearly all loans to private companies in the country between 2008 and 2015. Lowering the requirement raised lending by the banks it reached, and raising it had the opposite effect, with less force [@barroso2017, p. 3]. A bank may have large reserve requirements, large provisions and little capital. The three words do not add up.

## Not all capital takes a loss at the same moment
The three minimums quoted in the first pass, 4.5%, 6% and 8%, match layers. What sets them apart is **when** each one is hit.

| Layer | What it is, in general | When it absorbs losses |
|---|---|---|
| **Common equity** | Shares and retained profit | Every day, with the bank running |
| **Additional Tier 1** | Perpetual securities that pay interest only if there is profit | Before failure, if a trigger is pulled |
| **Tier 2** | Long-dated subordinated debt | When the bank is already near the end |

The trigger is a clause written into the contract. In Brazil, an additional Tier 1 security must provide for its own cancellation, or its conversion into shares, when common equity falls below 5.125% of weighted assets. For Tier 2, the mark is 4.5% [@cmn4955, art. 15 and 20]. Those who bought these securities received higher interest in exchange for that risk.

Common equity plus additional Tier 1 makes Tier 1. Adding Tier 2 gives total capital. A bank with 14.5% of total capital may have 13% of common equity, or 8%. The headline is the same, and the ability to get through a bad year is not.

## The 8% was born of an agreement, not of a theorem
In 1988, the central banks of a group of rich countries, meeting in the Swiss city of Basel, settled on a common standard. The text states two aims: to strengthen the international banking system, and to reduce a source of unequal competition between banks from different countries [@bcbs1988, p. 1]. The second is often forgotten. A bank from a lenient country worked with less capital and charged less than the others.

The document explains the weights over many pages. The figure of 8%, by contrast, appears after "consultations and preliminary testing", as a level consistent with sound ratios over time, half of it in better-quality capital [@bcbs1988, p. 14]. There is no calculation of the chance of failure there. It is a negotiated convention. That does not make it useless: a speed limit is a convention too. It does stop anyone from defending the 8% as if it were a law of physics.

The weights of 1988 carry another mark of the table where they were written. Debt of governments in the OECD, the club of rich economies, received a weight of zero. Longer-term debt of banks from outside the club received the full weight [@bcbs1988, p. 10 and 21-22]. Those who were not in the room appeared in the table as risk.

From then on, each version answered the failure of the one before.

1. **Basel I (1988).** Few weight categories. A loan to a sound company and one to a nearly bankrupt company weighed the same. Lending to the second earned more on the same capital.
2. **Basel II (2004).** Large banks could use their own models to work out the weights, with the supervisor's permission. The weight became sensitive to risk, and also to whoever writes the model.
3. **Basel III (from 2010).** After the crisis of 2007 to 2009 came better-quality capital, buffers, an unweighted ratio as a safety net and, for the first time, liquidity requirements [@bcbs2022, p. 1].

**Brazil** adopted the five weight groups of 1988 in the year of the Real Plan, which ended very high inflation. Soon afterwards, without the income that inflation had given banks, three large institutions and several smaller ones failed. In 1997, the Brazilian requirement rose from 8% to 11%, above the international standard. The thesis by João André Pereira, of Fundação Getulio Vargas, tells this story and reads it as a result of the crises the country had lived through [@pereira2011, p. 36]. Today the minimum is back at 8%, with buffers on top, as you will see in "Line by line".

## An agreement that becomes law only when someone copies it
Many people say "the Basel rule" as if it were a treaty. The 1988 text itself speaks in another way: a set of national authorities agreed on what each one **intended** to put into practice in its own country, and invited others to do the same [@bcbs1988, p. 1]. Nobody is fined for breaking Basel. A bank is punished for breaking the rule of its own country.

In Brazil, the body that turns the standard into an obligation is the National Monetary Council, on the basis of Brazilian laws, beginning with Law 4,595 of 1964, quoted at the start of the resolution. The central bank sets out the calculation and supervises it [@cmn4958]. The difference has three effects at work.

1. **The local rule prevails.** When the Basel text and the resolution differ on a detail, the system follows the resolution. Keep both links, with the date you read them.
2. **A country may be tougher, or adapt.** The 11% of 1997 is one example, and the choice of which banks follow each rule is another.
3. **The dates do not coincide.** A version may be in force in Europe and still in transition here. A group with banks in two countries works out the same ratio in two ways.

There is also a question of legitimacy. In 1988, the accord was written by authorities from twelve countries and offered to the rest of the world. Those who proposed and those who complied were not the same people. Brazil now takes part in the Committee, and Pereira's thesis already described that seat at the table while Basel III was being built [@pereira2011, p. 38]. Sitting at the table does not guarantee that a voice carries equal weight.

## Does the solvent bank with no cash exist?
Alameda's case depends on one idea: a good bank can die for lack of cash. The idea is more than a century old and has already been declared dead.

Walter Bagehot, an English journalist and banker, wrote in 1873 that in a panic the central bank should lend a great deal, at high rates and against any good security. His reason is psychological: turning away a customer with good security spreads alarm in an instant [@bagehot1873, ch. VII]. Tradition boiled the lesson down to one phrase, that of helping those who are "illiquid and solvent".

At the end of the twentieth century, some economists said the distinction had aged. Banks lend to one another every day. If a bank is good, the others notice and lend. If nobody lends, it is because the bank is not good. In that world, solvent and illiquid never go together.

Jean-Charles Rochet and Xavier Vives rebuilt the old idea with new tools. In their model, those who lend to the bank are professional and well informed, and each receives a slightly different signal about its health. Even so, there is a range of situations in which the bank is solvent and fails, because each creditor fears that the others will leave first [@rochet2001, p. 1 and 12-13]. The section "Watch it unfold" redoes that sum with Alameda's figures.

The debate is alive, and it has data. In "Break it on purpose" you will find a study of 160 years of failures that largely sides with the sceptics.

## Why a rule is needed
No law makes a bakery hold 8% of capital. Why should a bank?

The starting point is a result from 1958. Franco Modigliani and Merton Miller showed that in a market with no tax, no cost of failure and equal information for all, the mix of debt and capital does not change the value of a company. In such a world there would be no reason to run from capital, nor to require it. The value of the theorem is that it shows where to look: if banks prefer debt, some assumption fails. Pereira groups a bank's own failings into two. The debt comes from many small lenders, who have no way of watching the bank. And there is a safety net, led by deposit insurance, that lowers the fear of those who lend [@pereira2011, p. 18].

Put the pieces together and you get what economics calls **moral hazard**. Whoever decides gains from the bet that pays off and shares with others the bill for the bet that does not. With little capital, the owners have little to lose. Anat Admati and colleagues add **debt overhang**: a bank already deep in debt avoids issuing shares, because the benefit goes first to the creditors, who then run less risk. The owners pay and others receive [@admati2010]. That is why a shortage of capital does not correct itself.

A failure also hits those who signed no contract at all: the shop that loses its credit line, the town that is not paid, the other bank that had lent to the first. The rule exists because of these people. Required capital is the share of the loss that society has decided the owners must carry.

# imagine
## What the bakery shows and what it hides
**Where it works.** Wealth and cash on the day are different things, and a person can have plenty of one and none of the other. The owner of the paid-off building is solvent. On Saturday morning, she is not liquid.

**Where it misleads.** The bakery owes one supplier. The bank owes thousands of people who may ask for everything on the same day. If the flour money is late, the supplier rings and agrees another date. If the bank is late with a withdrawal, the news travels, and people who had no plan to withdraw decide to do so. The bakery's lack of cash does not make the building worth less. The bank's does: it sells loans at a discount, the discount becomes a loss and the loss eats capital.

**What it hides.** The money the bakery owner puts at risk is hers. In the example bank, 110 belongs to the owners and 1,090 belongs to other people. Whoever decides on the risk decides mostly with someone else's money. The analogy speaks of a tight spot and does not speak of power.

# preveja
## Four predictions that sound sensible and fail
**"More capital means more cash available."** It comes from the word. In ordinary talk, capital is money to invest. The sum in "Watch it unfold" shows that the capital ratio can stand still while the cash disappears, and the other way round too.

**"A high ratio before the crisis protects against the crisis."** Òscar Jordà and colleagues gathered bank balance sheets from 17 rich countries between 1870 and 2013. The system's average capital did not help to predict crises. When any relationship showed up, it pointed the wrong way: more capital, more risk of crisis. The explanation they offer is reversed causation. When banks take more risk, the market and the supervisors ask for more capital [@jorda2017, p. 2]. The same study brings the other half. When a crisis comes, countries with better-capitalised banks recover better: the gap reaches about 5 percentage points of income per person five years later [@jorda2017, p. 3]. Capital worked less as an alarm and more as a seat belt.

::: limite What this study measures
These are averages for whole countries, by year, with balance sheet capital divided by total assets, without weights. A system with a good average may hide a weak bank. The study does not say that a bank with less capital is as safe as one with more.
:::

**"Two good tests make up for a bad one."** This was Otto's idea, and it has a hidden logic: an average assumes that a surplus in one place can be moved to another. The question to ask is whether that bridge exists. To become cash this month, spare capital needs someone to buy a loan or a new share this month. On a calm day, the bridge is there. On the day of the shock, it is the first to fall. When every requirement is necessary, the one that decides is the smallest of them, measured against its own minimum: 181%, 80% and 108%, for Alameda. The honest summary of the sheet is 80%.

**"Zero weight means zero risk."** The weight speaks of the risk of **not being paid**. A government bond may have a weight of zero, be repaid to the last penny on the agreed date and still be worth much less today, because interest rates rose. Whoever has no need to sell waits. Whoever has to sell takes the loss. This is what happened to banks in the United States in 2023, and "Break it on purpose" comes back to it.

## Well-informed people are slow to see it too
It would be comforting to think that only beginners make these mistakes. Sergio Correia, Stephan Luck and Emil Verner studied bank failures in the United States between 1863 and 2024 and noted that they were highly predictable from public balance sheet data. If it could be seen, why did people not leave earlier? The authors point out that depositors and supervisors seem to react slowly to information, and suggest inattention and neglect of unlikely losses [@correia2025, p. 5].

The consequence for your work is practical. A dashboard with the right number does not guarantee that anyone acts. An alert needs an owner, a limit and a date, as in [aula:execpainel].

# rodar
## Five events and three numbers that move in different ways
Take Alameda's full sheet and do one thing at a time. The program below stores the balance sheet, applies each event and works out three ratios again: the Basel one, the same capital over **unweighted** assets, and the lesson's simplified LCR.

```python rodar
# millions; invented figures
def ratios(b):
    assets = b["cash"] + b["other"]
    return (
        100 * b["capital"] / b["rwa"],
        100 * b["capital"] / assets,
        100 * b["cash"] / b["outflows"],
    )


def change(b, **moves):
    return {k: v + moves.get(k, 0) for k, v in b.items()}


today = dict(cash=48, other=1152, rwa=760, capital=110, outflows=60)
run = change(today, cash=-40, outflows=-40)
cases = {
    "today": today,
    "loses 20 in loans": change(today, other=-20, rwa=-20, capital=-20),
    "customers take 40": run,
    "and sells 15 for 12": change(run, cash=12, other=-15, rwa=-15, capital=-3),
    "owners put in 20": change(today, cash=20, capital=20),
    "lends 20 more": change(today, cash=-20, other=20, rwa=20),
}
print(f"{'':22}{'Basel':>9}{'no weight':>11}{'LCR':>6}")
for name, b in cases.items():
    r, a, l = ratios(b)
    print(f"{name:22}{r:8.1f}%{a:10.1f}%{l:5.0f}%")
```

Read it line by line, always comparing with "today".

- **Loses 20 in loans.** Both capital ratios fall. The LCR does not even notice. The loss was on paper: nobody withdrew anything.
- **Customers take 40.** The Basel ratio stays exactly the same. The unweighted ratio even **rises**, because the bank shrank. Only the LCR shows the danger.
- **And sells 15 for 12.** The cash comes back, and the discount of 3 comes out of capital. This is where a problem of time becomes a problem of value.
- **Owners put in 20.** Everything improves. An issue paid for in cash brings cash on the day it arrives. Once that money has been lent, only the effect on capital remains.
- **Lends 20 more.** The weighted ratio and the LCR both get worse, with no loss and no withdrawal at all.

::: experimento Change one number at a time
Change the discount on the sale: instead of 12, receive 9 for the same 15. Then change 40 to 60 in the withdrawal. Before each run, write down which of the three ratios will change and in which direction. If you get the direction wrong, go back to the definition of that ratio. The program simplifies: here, every loan lost or sold weighs 100%, and expected outflows fall by the amount withdrawn.
:::

The first case differs from the sum in the first-pass challenge, which gave 11.8%. There, weighted assets stayed at 760, out of prudence. Here, the lost loan left the denominator too, and the ratio came to 12.2%. Both sums appear in real reports. When two ratios do not match, ask first what each one did with the denominator.

## The zone where a good bank fails all the same
Now the question from the previous section: how much must the bank lose to stop being solvent, and how much must it lose to fail **if everyone runs**? The sum below adapts that of Rochet and Vives [@rochet2001, p. 12-13] to a balance sheet with deposits that stay and deposits that run. The adaptation belongs to this lesson.

Let $L$ be everything the bank owes, $M$ the cash it holds and $I$ the loans at balance sheet value. Let $R$ be what each pound of loans is really worth: $R = 1$ means it is worth what is written. The bank is solvent if $RI + M \ge L$, that is, if

$$ R \ge R_s = \frac{L - M}{I} $$

Now $w$ runs before its time. If $w$ is larger than $M$, the bank is short of $w - M$. To raise that money on the same day, it sells loans at a discount: each pound received costs $1 + \lambda$ pounds of value. The letter $\lambda$ measures the market's price for haste.

::: teorema The zone between the two lines
If $w > M$ and the bank can sell enough to pay $w$, it ends with enough value for its other debts if, and only if,
$$ R \ge R_c = R_s + \lambda \, \frac{w - M}{I} $$
Between $R_s$ and $R_c$, the bank is solvent and fails if there is a run.
:::

::: demonstracao
The bank uses all its cash $M$ and sells loans that would be worth $(1+\lambda)(w - M)$ to receive $w - M$. Loans worth $RI - (1+\lambda)(w-M)$ remain. Debts of $L - w$ remain. It meets them all if
$$ RI - (1+\lambda)(w - M) \ge L - w $$
Add $(1+\lambda)(w-M)$ to both sides. The right-hand side becomes $L - w + (w - M) + \lambda(w-M) = L - M + \lambda(w - M)$. Divide by $I$ to obtain $R_c$. As $\lambda > 0$ and $w > M$, $R_c > R_s$.
:::

With Alameda's figures, suppose 400 of the 1,090 could run and haste costs 25%.

```python rodar
def limits(debts, cash, loans, runs, discount):
    solvent = (debts - cash) / loans
    short = max(0, runs - cash)
    run = solvent + discount * short / loans
    return solvent, run


cases = [
    ("bank today", 1090, 48, 1152, 400, 0.25),
    ("40 more of capital", 1050, 48, 1152, 400, 0.25),
    ("40 more of cash", 1090, 88, 1112, 400, 0.25),
    ("40 less that runs", 1090, 48, 1152, 360, 0.25),
    ("market in panic", 1090, 48, 1152, 400, 0.50),
]
print(f"{'':20}{'solvent':>9}{'run':>9}{'zone':>7}")
for name, *data in cases:
    s, c = limits(*data)
    print(f"{name:20}{s:9.3f}{c:9.3f}{c - s:7.3f}")
```

Today's bank can bear its loans being worth 90.5% of what is written. If everyone runs, it needs them to be worth 98.1%. An Alameda with loans worth 95% is a good bank that depends on other people's calm.

```svg alt="Four horizontal bars split into three zones. Today the middle zone runs from 0.905 to 0.981; with more capital, from 0.870 to 0.946; with less money that can run, from 0.905 to 0.972; in a panic, from 0.905 to 1.057" legenda="Read from right to left: loans lose value. In the middle zone the bank is solvent and falls only if everyone runs. Capital moves the whole zone to the left; steadier deposits make it narrower; panic makes it wider. The left end of each bar is 0.80."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="38" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">bank today</text><rect x="20" y="44" width="126.0" height="26" rx="0" fill="#7a2f35" /><rect x="146.0" y="44" width="91.2" height="26" rx="0" fill="#8a6d12" /><rect x="237.2" y="44" width="142.8" height="26" rx="0" fill="#1f7a57" /><text x="142.0" y="63" font-size="15" text-anchor="end" fill="#e6edf3">0.905</text><text x="268.0" y="63" font-size="15" text-anchor="start" fill="#e6edf3">0.981</text><text x="20" y="100" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">40 more of capital</text><rect x="20" y="106" width="84.0" height="26" rx="0" fill="#7a2f35" /><rect x="104.0" y="106" width="91.2" height="26" rx="0" fill="#8a6d12" /><rect x="195.2" y="106" width="184.8" height="26" rx="0" fill="#1f7a57" /><text x="100.0" y="125" font-size="15" text-anchor="end" fill="#e6edf3">0.870</text><text x="268.0" y="125" font-size="15" text-anchor="start" fill="#e6edf3">0.946</text><text x="20" y="162" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">40 less that can run</text><rect x="20" y="168" width="126.0" height="26" rx="0" fill="#7a2f35" /><rect x="146.0" y="168" width="80.4" height="26" rx="0" fill="#8a6d12" /><rect x="226.4" y="168" width="153.6" height="26" rx="0" fill="#1f7a57" /><text x="142.0" y="187" font-size="15" text-anchor="end" fill="#e6edf3">0.905</text><text x="268.0" y="187" font-size="15" text-anchor="start" fill="#e6edf3">0.972</text><text x="20" y="224" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">market in panic</text><rect x="20" y="230" width="126.0" height="26" rx="0" fill="#7a2f35" /><rect x="146.0" y="230" width="182.4" height="26" rx="0" fill="#8a6d12" /><rect x="328.4" y="230" width="51.6" height="26" rx="0" fill="#1f7a57" /><text x="142.0" y="249" font-size="15" text-anchor="end" fill="#e6edf3">0.905</text><text x="324.4" y="249" font-size="15" text-anchor="end" fill="#e6edf3">1.057</text><path d="M260.0 30V272" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><text x="260.0" y="290" font-size="15" text-anchor="middle" fill="#e6edf3">book value</text><rect x="20" y="304" width="12" height="12" rx="0" fill="#fb8b8b" /><text x="37" y="316" font-size="15" text-anchor="start" fill="#fb8b8b">insolvent</text><rect x="130" y="304" width="12" height="12" rx="0" fill="#facc15" /><text x="147" y="316" font-size="15" text-anchor="start" fill="#facc15">a run decides</text><rect x="268" y="304" width="12" height="12" rx="0" fill="#34d399" /><text x="285" y="316" font-size="15" text-anchor="start" fill="#34d399">survives a run</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M380 57H146.0"/></circle></svg>
```

Compare the middle lines, because they answer Amauri's question about capital and Selma's about liquidity.

::: teorema What each remedy buys
Swapping stable debt for capital, with the same cash and the same loans, lowers $R_s$ and $R_c$ by the same amount and **does not change the width of the zone**. Reducing $w$, the money that can run, narrows the zone and leaves $R_s$ alone.
:::

::: demonstracao
The width is $\lambda (w-M)/I$. Capital enters only through $L$: each extra pound of capital is one pound less of debt, and $L$ appears in the same way in both lines. So they fall together. As for $w$, it appears only in the width.
:::

Capital moves the bank away from the hole. Liquidity and the quality of deposits shorten the stretch of road where fear decides. One does not replace the other because they act on different parts of the same sum. This holds inside the model, which assumes a fixed discount and a number of runners chosen from outside.

The last line is the most uncomfortable. When the whole market is in a panic, the discount rises to 50% and the second line goes past 1. Even a bank whose loans are worth everything that is written fails if everyone runs. On that day, no ratio of its own will do, and what is left is Bagehot's question: who lends against good security when nobody else lends?

## When one bank's rule becomes everyone's loss
So far, Alameda has been alone. The capital rule was designed bank by bank, and a bank that follows it can make life worse for its neighbour. The mechanism fits in a short sum, which is a model from this lesson.

Suppose the bank wants to return to the ratio $k$ after a loss. The first pass showed that losing 20 removes about 190 of room, because $20/0.105 = 190$. If it finds no new capital, it sells 190. Now suppose many banks sell the same thing and each pound sold, by pushing the price down, causes a loss of $\varphi$ of a pound on what remains. The sale of 190 creates a new loss of $190\varphi$. That loss calls for another sale.

::: teorema The spiral stops, or it does not
If the initial loss is $p$, the total loss is
$$ p + p\,\frac{\varphi}{k} + p\left(\frac{\varphi}{k}\right)^2 + \dots = \frac{p}{1 - \varphi/k} $$
when $\varphi < k$. If $\varphi \ge k$, the sum grows without limit, and selling does not restore the ratio.
:::

::: demonstracao
A loss $p$ forces a sale of $p/k$. That sale causes a loss of $\varphi p/k$. Repeat the reasoning with the new loss: each round multiplies the one before by $\varphi/k$. It is a geometric sum, which converges to $p/(1-\varphi/k)$ if the ratio is below 1 and diverges otherwise.
:::

With $k = 10.5\%$, an effect of 4% turns the loss of 20 into 32. An effect of 8% turns it into 84. The distance between "bad" and "catastrophic" is small and lies outside the bank: it depends on how many others hold the same securities and follow the same rule. The sum simplifies, because it assumes that nobody buys at the bargain price and that the fall is always proportional.

The result explains two choices in today's rule. Buffers exist to be spent, so that the first loss does not force a sale. And the supervisor looks at the system, not only at the bank. A review by the Basel Committee quotes tests carried out in Austria: forgetting the effect of a lack of liquidity on solvency led to losses being underestimated by up to 30%, nearly all of it from leaving out hurried sales [@bcbswp30, p. 2].

## What Amauri's meeting should put on record
The sentence Otto copied into his notebook is already good: "we can take losses; in a month of heavy withdrawals, we would be 12 million short". The model suggests three additions, and each one calls for data the bank must know how to find.

1. **How much value the loans can lose** before the capital is gone: 9.5%, in the sum above.
2. **How much money can leave in a few days**, and how many people it depends on. The figure of 400 was invented. In your bank, does anyone know the real one?
3. **How much is lost by selling in a hurry.** Who has already tried to sell that portfolio, when, and for how much?

# linhas
## Line 1 hides a stack
"Minimum: capital of 8%" sums up a stack with up to six floors. The bottom three are minimums. The upper ones are **buffers**, made only of common equity. The reading below is that of Resolution CMN 4,958, with the changes in force on 28 December 2026.

| Floor | Share of weighted assets | Who must meet it |
|---|---|---|
| Common equity | 4.5% | Every institution covered by the rule |
| Up to Tier 1 | 6% | The same |
| Up to total capital | 8% | The same |
| Conservation buffer | 2.5% | The same |
| Countercyclical buffer | from 0% to 2.5% | The same; the central bank sets it |
| Systemic buffer | up to 2% | Segment S1, the largest banks |

These are articles 4 to 6 and 8 [@cmn4958]. The smallest institutions, in segment S5, follow a rule of their own. The countercyclical buffer stood at 0% for Brazil in the decisions of May and August 2026 [@bcb2026, p. 9], and an increase takes effect only twelve months after it is announced.

```svg alt="A stack: 4.5, 1.5 and 2 per cent form the minimum of 8; above come 2.5 of conservation, up to 2.5 countercyclical and up to 2 systemic" legenda="Read from the bottom up. The red line separates two kinds of punishment. The dashed blocks vary: in October 2026 the countercyclical one was 0% in Brazil, and only the largest banks carry the systemic one."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="24" y="258.0" width="112" height="97.0" rx="3" fill="#1d5fa8" /><text x="80" y="311.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">4.5%</text><text x="150" y="311.5" font-size="15" text-anchor="start" fill="#e6edf3">common equity</text><rect x="24" y="225.0" width="112" height="31.0" rx="3" fill="#7c4fb0" /><text x="80" y="245.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1.5%</text><text x="150" y="245.5" font-size="15" text-anchor="start" fill="#e6edf3">up to Tier 1: 6%</text><rect x="24" y="181.0" width="112" height="42" rx="3" fill="#0f766e" /><text x="80" y="207.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2%</text><text x="150" y="207.0" font-size="15" text-anchor="start" fill="#e6edf3">up to total: 8%</text><rect x="24" y="126.0" width="112" height="53.0" rx="3" fill="#8a6d12" /><text x="80" y="157.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2.5%</text><text x="150" y="157.5" font-size="15" text-anchor="start" fill="#e6edf3">conservation</text><rect x="24" y="71.0" width="112" height="53.0" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="80" y="102.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">up to 2.5%</text><text x="150" y="102.5" font-size="15" text-anchor="start" fill="#e6edf3">countercyclical</text><rect x="24" y="27.0" width="112" height="42" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="80" y="53.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">up to 2%</text><text x="150" y="53.0" font-size="15" text-anchor="start" fill="#e6edf3">systemic (S1)</text><path d="M14 180H386" stroke="#fb8b8b" stroke-width="2.5"/><text x="386" y="202" font-size="15" text-anchor="end" fill="#fb8b8b">outside the rule</text><text x="386" y="173" font-size="15" text-anchor="end" fill="#facc15">pays less out</text><text x="200" y="382" font-size="15" text-anchor="middle" fill="#a9b7c6">share of risk-weighted assets</text></svg>
```

Minimums and buffers carry different punishments, and that difference is the heart of the design. Breaching a minimum means being outside the rule. Breaching a buffer is allowed, at a price: the bank loses the right to pay out part of what it earns.

| How much of the buffer is met | How much of bonuses and dividends is held back |
|---|---|
| less than 25% | 100% |
| from 25% to less than 50% | 80% |
| from 50% to less than 75% | 60% |
| from 75% to less than 100% | 40% |

The restriction reaches directors' bonuses, dividends and share buybacks [@cmn4958, art. 9]. Those who decide to take the risk are the first to feel it.

::: exemplo Two banks with 10.5%, and only one may pay a full dividend
Both banks are invented and have total capital of 10.5%.

**Bank A:** 8.0% of common equity, 0.5% of additional Tier 1, 2.0% of Tier 2.

**Bank B:** 7.5% of common equity, 0.5% of additional Tier 1, 2.5% of Tier 2.

Tier 1 has to reach 6%. Common equity of 4.5% plus additional Tier 1 of 0.5% gives 5%. One point is missing, and common equity covers it. With that, A has used 5.5 of its 8.0, and reaches 8% of total capital with Tier 2. That leaves 2.5 for the buffer: met.

B also uses 5.5. That leaves 2.0. This is 80% of the 2.5 required, and the bank holds back 40% of what it would have paid out.

The same common equity does not count twice: what was used to complete a minimum cannot serve the buffer [@cmn4958, art. 9, § 3]. Whoever looks only at the total does not see the difference.
:::

## Where the weight comes from: the table
The divisor in line 1, 760, hides work as well. In Brazil, most of the system uses a table from the central bank, the standardised approach. Some weights, read in the wording in force on 28 December 2026 [@bcb229]:

| Exposure | Weight | Article |
|---|---|---|
| Federal government and central bank | 0% | 23 |
| Mortgaged home, debt up to 50% of its value | 20% | 50 |
| Mortgaged home, debt between 80% and 90% of its value | 40% | 50 |
| Retail card or credit line used without financing the bill in the last year | 45% | 47 |
| Retail in general | 75% | 46 |
| Loan to a person outside the retail rules, with no property | 100% | 48 |
| Problem loan with a provision below 20% | 150% | 66 |

Each line has conditions that the table above does not show. Notice how many depend on **information**, and not on the borrower. The property has to be finished, with the document that proves it. The card needs twelve months of history. The link between data and capital is the subject of [aula:capitalarq].

## Where the weight comes from: the formula
Authorised banks may work out the weight with a model. The formula is frightening the first time, and the idea behind it fits in one sentence: *imagine a year so bad that only one in a thousand is worse, see how many customers would stop paying in it, and hold capital for the part you did not expect*.

The path has three steps, described in a note from the Basel Committee [@bcbsirb, p. 2-7].

**First, the customer.** Each one has a financial health $A_i$, which mixes the whole economy, $S$, and private luck, $e_i$. Both follow the normal curve and are independent:

$$ A_i = \sqrt{\rho}\, S + \sqrt{1-\rho}\, e_i $$

The number $\rho$ says how much the economy is in charge. The customer stops paying when $A_i$ falls below a mark $c$. If the average chance of default is $PD$, then $c = \Phi^{-1}(PD)$, where $\Phi$ is the cumulative function of the normal curve.

**Second, the bad year.** Fix the economy at $S = s$. The customer's default now depends only on private luck:

$$ \Pr[A_i < c \mid S = s] = \Phi\!\left( \frac{\Phi^{-1}(PD) - \sqrt{\rho}\, s}{\sqrt{1-\rho}} \right) $$

With thousands of small customers, one person's luck offsets another's, and this chance becomes the share of defaults in the portfolio. The worst year in a thousand is $s = \Phi^{-1}(0.001) = -\Phi^{-1}(0.999)$. Put that value into the sum and out comes the default rate of the bad year.

**Third, the unexpected part.** Multiply by what is lost in each default, $LGD$, and take off the average loss, which provisions should already cover. What remains is the capital per pound lent. Multiplied by 12.5, which is 1 divided by 8%, it becomes a weight. The official formula also includes an adjustment for maturity.

```python rodar
from math import exp, log, sqrt
from statistics import NormalDist

Z = NormalDist()


def weight(pd, lgd=0.45, years=2.5, confidence=0.999):
    w = (1 - exp(-50 * pd)) / (1 - exp(-50))
    r = 0.12 * w + 0.24 * (1 - w)
    bad = Z.inv_cdf(confidence)
    pd_bad = Z.cdf((Z.inv_cdf(pd) + sqrt(r) * bad) / sqrt(1 - r))
    b = (0.11852 - 0.05478 * log(pd)) ** 2
    adjust = (1 + (years - 2.5) * b) / (1 - 1.5 * b)
    return pd_bad, 12.5 * lgd * (pd_bad - pd) * adjust


print("mean default  in a bad year  weight")
for pd in (0.001, 0.005, 0.01, 0.02, 0.05):
    bad, p = weight(pd)
    print(f"{pd:12.1%}{bad:15.1%}{p:8.0%}")
```

Read the third line. A company with an average default chance of 1% would have 14% of defaults in the bad year, and the weight comes to 92%, close to the 100% of the old rule. A company with 0.1% weighs 30%. The program uses the formula for companies, with a loss of 45% and a maturity of two and a half years.

Three weaknesses come into view when you do the sum by hand.

- **The normal curve.** It treats large crises as nearly impossible. The 99.9% is a promise made by the model, not a measurement of the world.
- **A single economy.** The model has one common factor. A bank that lends everything to the same industry or the same town is treated as if it were diversified. The Committee's note admits the point and leaves it for the conversation with the supervisor [@bcbsirb, p. 4].
- **A small step at the entrance changes the exit.** If the bank estimates 1% and the truth is 1.5%, the weight should be 106%, not 92%. That is 13% less capital, and nobody lied.

Expected loss, which left the sum here, has its own lesson in [aula:bancocredito].

## Why little capital is an invitation to gamble
The section "The idea" spoke of moral hazard. The invitation can be seen in a sum.

The owner of a bank has **limited liability**: if the assets do not cover the debts, the owner loses what was put in and nothing more. What the owner receives at the end is $\max(A - L,\, 0)$, where $A$ is the value of the assets and $L$ that of the debts.

A bank with 100 in assets chooses between two portfolios. The **calm** one is worth 102 at the end of the year, for certain. The **gamble** is worth 120 or 80, with equal chances. On average, the gamble is worth 100: it is worse for everyone taken together.

| Capital | Debt | Owner gets, with the calm one | Owner gets, on average, with the gamble | What the owner chooses |
|---|---|---|---|---|
| 4 | 96 | 6 | 12 | gamble |
| 10 | 90 | 12 | 15 | gamble |
| 20 | 80 | 22 | 20 | calm |

With little capital, the owner prefers the worse portfolio, because half of the bad bill goes to someone else. The switch comes when $\tfrac12(120 - L) = 102 - L$, that is, $L = 84$. With 16 of capital or more, the owner's interest matches everyone's again.

::: teorema More uncertainty is worth more to those with little to lose
Between two portfolios with the same average value, where the second is the first plus a draw with mean zero, the owner never prefers the first.
:::

::: demonstracao
The function $f(A) = \max(A - L, 0)$ is convex: it is the larger of two straight lines. Let $A_2 = A_1 + e$, with the mean of $e$ equal to zero for each value of $A_1$. By Jensen's inequality, the mean of $f(A_1 + e)$, given $A_1$, is at least $f(A_1)$. Take the mean over $A_1$ and the result follows. When $L$ is so low that no outcome falls below it, $f$ is a straight line over the stretch that matters, and the two portfolios tie.
:::

The last sentence of the proof is the most economical defence of minimum capital. It does not serve only to pay for the loss. It serves to **change the decision** before the loss. The model has clear limits: one period, an owner and a manager with the same interest, no reputation to lose. And the figures in the table are invented. The thesis by Wesley Borges, at the University of São Paulo, uses the same family of models with data from Brazilian banks and concludes that capital regulation matters for the chance of failure and needs careful calibration [@borges2023].

## The weight and the net without weights
The sum without weights, the **leverage ratio**, compares Tier 1 with total exposures. In Brazil, it applies to segments S1 and S2. The current rule, in force since July 2026, keeps 3% for banks on a consolidated basis, with a staircase up to 2028 for other kinds of institution [@cmn5223, art. 2].

Which of the two requirements bites first? It depends on how much each pound of assets weighs on average. Call that average **density**, $d$: weighted assets divided by total exposure. With the conservation buffer, Tier 1 has to be 8.5% of weighted assets. Without weights, 3% of everything. The two tie when

$$ 0.085 \times d = 0.03 \quad\Rightarrow\quad d \approx 35\% $$

Above that, the weight rules. Below it, the net rules. The Alameda of the sheet has $760/1{,}200 = 63\%$. The other Alameda, from the first pass's deliberate mistake, had 300 out of 1,000, or 30%. For that bank, the unweighted requirement is 30, against 25.5 for the weighted one. The bank full of government bonds is exactly the one the unweighted net holds.

The consequence is awkward and applies to any system of targets: a bank held by the unweighted rule can swap safe assets for risky ones without needing more capital, until it reaches 35%. Each rule on its own has a side through which to escape. Together, the space shrinks. The Committee assessed the two jointly and concluded that they support each other, because they bite in different phases of the economy and in different business models [@bcbs2022, p. 3].

## Lines 2 and 3 in half a page
The LCR divides assets that sell quickly by the outflows of 30 hard days. The NSFR divides the money likely to stay for a year by what the assets require. Both also have weights, caps and tables, and anyone who wants to see inside them will find them in [aula:liquidez].

For this lesson, what matters is the family likeness. In all four tests, someone chose a scenario, turned the scenario into weights and added up. Capital imagines customers who do not pay. The LCR imagines customers who withdraw. The leverage ratio refuses to imagine. A report that shows the four side by side is showing four questions, and the chairman's sentence, in line 4, put them all into one word.

## What it costs the bank to swap debt for capital
"Capital is expensive" is the most repeated sentence in this debate. The naive version of the sum goes like this: those who buy shares want 15% a year, those who deposit accept 5%, so each pound of capital costs 10 points more.

The mistake is to assume that the 15% stands still. A share in a bank with a lot of debt is risky, because a small loss in the assets becomes a large loss for the owner. With more capital, the same loss is spread out, and investors should accept a lower return. Modigliani and Miller showed that, in their ideal world, the fall makes up for it entirely.

David Miles, Jing Yang and Gilberto Marcheggiano measured this in British banks. Their example can be followed with a pencil [@miles2011, p. 18]. Debt costs 5%.

| Situation | Capital over assets | Return asked for | Average cost of money |
|---|---|---|---|
| Before | 1/30 | 14.85% | 5.33% |
| Capital doubles and nothing else changes | 1/15 | 14.85% | 5.66% |
| Capital doubles, with the measured effect | 1/15 | 12.60% | 5.51% |
| Capital doubles, in the ideal world | 1/15 | 9.93% | 5.33% |

The first three lines come from the study; the last is this lesson's sum, with the Modigliani and Miller formula. The measured offset came to about 45% of the ideal one. Doubling capital made money dearer by 0.18 of a point, not by 0.33. Overall, the study estimates 0.10 to 0.40 of a point for a doubling [@miles2011, p. 4].

Two caveats belong on the same page. Part of the remaining cost is tax: interest is deducted from profit, and dividends are not. For the bank it is a cost; for the country, it is money that goes to the government. And the sum is a long-run one, with the capital already in place. Raising capital in the middle of a crisis is another story, and the next section deals with it.

## How much capital would be enough
If 8% was a convention, what would the calculated number be? Studies compare two sides.

**The benefit** is avoiding crises. The Committee's study group gathered historical experience: in each country, one banking crisis every 20 or 25 years, that is, a 4% to 5% chance a year. Adding up the following years, the median loss was about 60% of the country's yearly income. Each point off the yearly chance is then worth 0.6% of income a year [@bcbslei, p. 3].

**The cost** is dearer credit. In the same report, each extra point on the ratio adds 0.13 of a percentage point to loan rates, under the pessimistic assumption that the bank passes everything on [@bcbslei, p. 4].

The first extra point helps a great deal, and the tenth helps little. Going from 7% to 8% cuts the chance of a crisis three times more than going from 10% to 11% [@bcbslei, p. 3]. Somewhere the two sides meet. Where depends on who does the sum.

| Who worked it out | Conclusion |
|---|---|
| Miles and colleagues | From 16% to 20% of weighted assets, in capital that truly absorbs losses [@miles2011, p. 39] |
| The Committee's review | A range similar to that of Basel III, counting the buffers and the surplus banks already hold [@bcbswp30, p. 2] |
| Admati and colleagues | Well above what was proposed in 2010, with little or no social cost [@admati2010] |

The difference between the answers comes almost entirely from two earlier questions: how long the damage from a crisis lasts, and whether the extra tax counts as a cost. These are questions about values as much as about numbers. When you read a study of this kind, go first to the page with the assumptions.

# quebre
## The capital that existed only on paper
The first-pass mistake was in the divisor: someone forgot the weight. The more serious one lives in the number on top. The ratio is worth only what the balance sheet is worth.

Banco PanAmericano, a Brazilian bank, sold part of its loans to other banks, a common operation called **loan assignment**. In 2010, the central bank was inspecting that market and found a difference. Loans already sold were still on the books as if they belonged to the bank. There were also instalments on sold loans that the bank had received and kept. The adjustment recognised in November 2010, dated June, was BRL 2.391 billion, which also included amounts from the card business [@meirelles2011, p. 38-39]. The new management updated that figure to BRL 3.238 billion and added another BRL 1.137 billion [@meirelles2011, p. 40].

Think of the effect on both parts of the division. An asset that already belongs to another bank was inflating the assets. The difference between assets and debts, which is capital, grew along with it. No weight, however refined, corrects a loan that is not there.

The outcome matters for liquidity. The controlling owner put in money lent by a fund kept up by the banks themselves. According to the central bank, there was no run and no public spending [@meirelles2011, p. 37 and 39]. A hole in capital, found and filled quickly, did not have to become a queue.

::: limite Who is telling this story
The account is the regulator's, in a presentation to the Chamber of Deputies, at a time when it was itself being asked why it had not seen the problem earlier. It does not give the capital ratio the bank was publishing, and so this lesson does not report one. The judgement of the managers and the debate about the auditors are another story, with other documents.
:::

The measure that came afterwards matters to anyone who designs data: compulsory registration of assignments in a central registry [@meirelles2011, p. 45]. The same loan cannot have two owners if there is only one place that says who the owner is. It is the idea of a single source, applied to a bank's capital.

## A bank inside every rule, in one weekend
At the end of 2022, Credit Suisse, a Swiss bank, had common equity of 14.1%. The Swiss authority, FINMA, later wrote that it clearly met the consolidated requirement and that its ratios did not worsen materially up to mid-March 2023 [@finma2023, p. 58]. On 19 March, the bank was sold to its competitor UBS, with support from the state.

What ran short was not capital, by the ruler. It was confidence, and confidence is measured in withdrawals. On 1 October 2022, a rumour on social media said that a large bank was on the edge of the abyss. In that month alone, about 92 billion francs in deposits left. Over the quarter, 138 billion [@finma2023, p. 67]. In the second wave, in March, the money that was meant to last 30 days ran out in about 10 business days [@bcbs2023, p. 15].

```svg alt="Three panels: capital at 14.1 per cent with no large drop; deposits leaving, 92 billion in October and 138 in the quarter; a cushion meant for 30 days used up in about 10 business days" legenda="Credit Suisse, with figures from the Swiss authority and the Basel Committee. The top ruler hardly moved while the two below it told another story. Ten business days are drawn as two calendar weeks."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">the capital ruler</text><rect x="20" y="38" width="300" height="28" rx="4" fill="#1d5fa8" /><text x="170" y="57" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">end of 2022: 14.1%</text><text x="20" y="88" font-size="15" text-anchor="start" fill="#a9b7c6">no large drop until mid-March 2023</text><text x="20" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">deposits that left (CHF billion)</text><rect x="20" y="138" width="147.20000000000002" height="26" rx="4" fill="#8a6d12" /><text x="93.60000000000001" y="157" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">92</text><text x="175.20000000000002" y="157" font-size="15" text-anchor="start" fill="#e6edf3">October 2022</text><rect x="20" y="172" width="220.8" height="26" rx="4" fill="#8a6d12" /><text x="130.4" y="191" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">138</text><text x="248.8" y="191" font-size="15" text-anchor="start" fill="#e6edf3">whole quarter</text><text x="20" y="236" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">how long the cushion lasted in March</text><rect x="20" y="246" width="360" height="26" rx="4" fill="#17202c" stroke="#94a3b8" stroke-width="2" /><text x="370" y="265" font-size="15" text-anchor="end" fill="#a9b7c6">30 days expected</text><rect x="20" y="246" width="168" height="26" rx="4" fill="#7a2f35" /><text x="104" y="265" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">10 business days</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 280H188"/></circle></svg>
```

Four details of the case are worth more than the summary "it ran out of liquidity".

**Capital was topped up many times, and that was frightening.** From 2011, the bank went to the market six times and raised more than 20 billion francs, to cover losses and restructurings. FINMA notes that this clouded confidence in the bank's future [@finma2023, p. 58]. The ratio showed the level of the bucket. Those who were watching also saw the hole.

**The average hid the weak part.** The figure of 14.1% belonged to the group. The main bank inside it had lower ratios than the consolidated ones [@finma2023, p. 58]. Losses appear in a specific company, in a specific country, and money from another part of the group cannot always cross the border.

**The middle layer did not help the living bank.** Additional Tier 1 securities were supposed to relieve a bank in difficulty, by suspending interest. The bank kept paying about 1 billion francs a year and replacing old securities with more expensive ones, for fear of sending a bad signal. The securities absorbed losses only at the end, through a decision tied to the state's intervention [@bcbs2023, p. 15-16]. On paper, this is capital for a bank that is still running. In practice, it absorbed losses only after confidence had already gone.

**Using the cushion was shameful.** The bank avoided falling below the LCR and asking the central bank for help because of what people would say [@bcbs2023, p. 15]. A reserve that nobody dares to spend covers less than it seems to.

The Basel Committee sums up what the banks that fell in 2023 had in common: a lot of debt, long assets that are hard to value and deposits that leave quickly make a bank vulnerable to a loss of confidence in its **future solvency** [@bcbs2023, p. 2]. The important word is "future". The ratio is a photograph of the recent past. Those who withdraw are voting on next year.

## The loss that exists and the balance sheet does not show
The American banks of that month had another ingredient: safe securities, bought when rates were low, which lost value when rates rose. When a bank declares that it will hold a security to the end, accounting lets it keep the purchase value. The loss appears in a note, not in capital.

While nobody withdraws, the choice can be defended: the security will be repaid in full. When many people withdraw, the bank sells, the loss stops being a note and comes out of capital all at once [@bcbs2023, p. 26]. The same security changes in value according to the patience of those who deposited.

This is the arrow that links the two sides of this lesson. Declared capital assumes there will be liquidity to wait. Depositors' liquidity assumes there will be capital when the waiting ends. Each counts on the other, and a report that puts them on separate pages hides it.

::: exemplo The question that joins the two pages
Alameda holds 400 million in long securities at purchase value. If it sold today, it would receive 372. The case is invented. The Basel ratio is 14.5%. Redone as if the sale were tomorrow, capital would be $110 - 28 = 82$, and the ratio, $82/760 = 10.8\%$. The new number does not replace the official one. It says how much of the official one depends on depositors staying calm.
:::

## Weights that fall while the risk rises
A weight from a model promises to be more exact. Three sets of evidence call for care.

**Germany after 2007.** Markus Behn, Rainer Haselmann and Vikrant Vig used a peculiarity: supervisors authorised the models little by little, portfolio by portfolio, and the same customer could have one loan under the new rule and another under the old. The models estimated fewer defaults than there were, with an error of 0.5 to 1 percentage point. The portfolios under models had lower weights and larger losses. The most revealing detail is in the price: the interest charged on them was **higher**. The bank seemed to know about the risk when it charged and not to know when it worked out capital [@behn2016, p. 1-3].

**Thirty-two banks and the same portfolio.** The Committee gave 32 large banks an identical list of borrowers. The order from safest to riskiest came out much alike. The size of the risk did not. For 22 of them, the difference would move the ratio by up to 1 percentage point, starting from a benchmark of 10%. In extreme cases, it would reach 2 points up or down. Across all banks, up to three quarters of the variation in weights came from portfolios that really were different. The rest came from the way of calculating [@bcbs2013, p. 6].

**The simple rule did better, and then worse.** Andrew Haldane, then a director of the Bank of England, compared about 100 banks with more than 100 billion dollars in assets, of which 37 failed or were rescued in the crisis. The weighted ratio of 2006 did not separate the two groups. The unweighted one did: those that fell had, on average, 1.2 points less [@haldane2012, p. 10-11]. The passage is usually quoted up to this point. On the next page of the story, with 8,500 American banks, nearly all of them small, the weighted ratio predicted well and the unweighted one alone did not [@haldane2012, p. 11 and 26].

The two halves together teach more than the first. The weight helps when the bank does few things and the risk looks like that of the past. It gets in the way when whoever does the sum has thousands of choices and an interest in the result. That is why nobody serious proposes keeping only one of the two sums.

::: debate Simple, or sensitive to risk?
**In favour of the simple sum:** it is hard to manipulate, anyone can check it, and it does not pretend to know the chance of a rare crisis.

**In favour of the sum with weights:** without it, lending to the government and to a nearly bankrupt company costs the same capital, and the bank has a reason to prefer the second.

**What decides:** the complexity of the bank, the quality of the data and who checks the model. Where all three are weak, the standardised weight and the unweighted ratio are more honest than a handsome model.
:::

## Most banks that fail were already unwell
This whole lesson insists that a solvent bank can die of thirst. It is time to hear those who disagree.

Correia, Luck and Verner assembled balance sheets for about 37,000 banks in the United States, from 1863 to 2024, with more than 5,000 failures. The banks that failed came from years of growing losses, dwindling capital and ever dearer money. Those among the worst 5% both in losses and in reliance on expensive funding had a chance of more than 25% of failing within three years [@correia2025, p. 2-3]. Before deposit insurance, runs were common, and they happened mostly at weak banks. By their reckoning, runs on solvent banks explain less than 8% of the failures of that period, or 22% if we assume that failure itself destroys a fifth of the bank's value [@correia2025, p. 4].

Their reading turns the usual order around: the run tends to be the trigger of the end, and not its cause.

Another study, from the same regional central bank, brings the magnifying glass closer. Marco Cipriani and colleagues followed payments between banks in March 2023 and found 22 runs, ten times the number of failures. A few large depositors led the exit. Solvency as well as liquidity, concentration and public signals help to explain who was hit [@cipriani2026].

Can they be reconciled? In part, and the reconciliation belongs to this lesson. The first study asks why banks **fail** and looks at the deaths. The second asks who **suffers a run** and looks at the survivors too. A run on a sound bank may be frequent and seldom fatal, partly because the central bank lends. That also skews the count: if the rescue works, death from pure lack of cash hardly shows up in the data.

For Amauri, the consequence is clear. "We are only short of liquidity" is a hypothesis to test, not a comfort. The first question when faced with a low LCR is why people want to leave.

## Does asking for more capital cut lending?
The short answer is "it depends on how the bank complies". There are three ways to raise the ratio: increase capital, shrink assets, or swap heavy assets for light ones. All three give the same number and do different things to the town around them.

| Study | What happened | What it found |
|---|---|---|
| Gropp and others, Europe | In 2011, a group of banks had to raise the ratio | They raised it by cutting weighted assets, not with more capital; companies that depended on them invested less and sold less [@gropp2019] |
| Martins and Schechtman, Brazil | In December 2010, the weight of long car loans doubled, from 75% to 150% | The extra interest charged on those contracts rose by at least 13% relative to the others [@martins2013, p. 3-4] |
| Bandeira and Ornelas, Brazil | In 2020, the conservation buffer was lowered and dividends were limited | Banks with little surplus kept up lending while the others reduced it [@bandeira2026, p. 7] |
| Basel Committee | Banks from several countries, up to 2019 | No robust evidence of a fall in total lending; some indication of slower growth at banks that started from low ratios [@bcbs2022, p. 3] |

The second line deserves attention. In Brazil, a change of weight reached the price of the contract of a person buying a car. When the measure was withdrawn, the interest fell by less than it had risen [@martins2013, p. 3]. A capital rule is not only a boardroom matter.

Read together, the studies suggest that **timing** matters as much as the level. Asking for more capital in a good year, with profit to retain, costs little. Asking in the middle of a crisis makes the bank shrink at the worst moment. That is the reason for a buffer that rises in good times and falls in hard ones. Brazil kept it at zero up to August 2026, and so, in 2020, had to lower the other one.

## In Brazil, research does not agree on whether more capital brings less risk
Brazilian banks carry far more capital than the minimum. In June 2026, the system's total ratio was 17.0%, and the leverage ratio, 8.0% [@bcb2026, p. 41]. Why, and with what effect?

- **More capital, more risk.** Luiz Alberto D'Ávila de Araújo and colleagues examined the period from 2001 to 2005 and found a positive relationship between an increase in capital and risk taken. They concluded that high capitalisation does not guarantee a sturdier system [@araujo2008, p. 459-460].
- **Pressure from the supervisor, less risk.** Pereira used the grades given to banks by the central bank itself, rare data, between 2001 and 2009. Banks under pressure adjusted their leverage and, above all, their risk downwards [@pereira2011, p. 8].
- **The cost of adjusting matters.** Vinícius Belém and Ivan Gartner, with 121 banks from 2001 to 2011, found that raising capital in a hurry is expensive here, and that riskier banks hold a larger surplus [@belem2016, p. 113].

The results do not cancel each other out. If the risky bank holds a larger surplus, capital and risk go together in the photograph, without one causing the other. If the supervisor tightens, risk falls in the film. The first kind of study sees the photograph and the second looks for the film. None of the three observed a severe banking crisis in its period. The thesis by Rodrigo Gonzalez, at the University of São Paulo, tested the Brazilian requirements against shocks and suggested, adding provisions, about 17.5% for large banks and 15.3% for small ones [@gonzalez2012]. These are figures from a model, with data from another time, and not a recommendation for today.

## When insurance takes away the eyes of those who could watch
Capital is not the only defence. Those who lend to a bank can ask for higher interest when they grow suspicious. This is **market discipline**. Does it work in Brazil?

Pereira, with data from 2001 to 2009, found that it may not manage to raise banks' solvency [@pereira2011, p. 8]. José Alves de Carvalho and José Alves Dantas, with 193 institutions from 2001 to 2017, found signs of it in nearly every channel they tested: cost of funding, subordinated debt, credit rating and listed shares [@carvalho2021, p. 122]. The second period is longer and includes changes of rule. Both studies measure watchfulness through indirect signs, because nobody observes it head on.

There is one channel where watchfulness nearly vanishes by definition. Those whose deposit is covered by insurance have no need to look at the bank's balance sheet. Insurance calms people and, for the same reason, lets a weak bank collect money from many people by paying a little more.

The Brazilian regulator put this in plain words. Since 2023, a resolution has linked the volume of funding covered by the Credit Guarantee Fund to the size of the institution's equity, to restrain aggressive growth and moral hazard. In April 2026 came another demand: to show that the covered money was invested in good-quality, transparent assets. In a test with about two hundred institutions, ten would have to hold government bonds because of the new criterion [@bcb2026, p. 21].

Notice what changed. Capital asks how much loss the bank can bear. The new rule asks where the money comes from **and** where it went, in the same sum. It is a recognition, in regulation, that the two sides of the balance sheet need to be read together.

## Who pays for safety and who is left out of the sum
A capital rule shares out costs. It is worth saying to whom.

**The weight chooses who gets credit.** A home bought with a large deposit weighs 20%. A person with no property and outside the retail rules weighs 100%. The difference has a basis in risk, and it also has an effect: those who already own something use less of the bank's capital, and tend to pay less. The rule did not create the inequality. It translates it into a price, every day, without anyone needing to mean harm.

**The surplus has an owner.** Spare capital protects depositors and the public and lowers the return per share. Those who are paid by return on capital have a reason to find the surplus excessive. Check what the bonus of the person presenting the slide depends on. At Credit Suisse, the authority recorded high bonuses alongside unstable results [@finma2023, p. 58].

**Small banks carry the fixed cost.** An in-house model takes a team, data and years of history. In Germany, only large banks adopted it, gained room and grew at the expense of smaller ones [@behn2016, p. 3]. A cleverer rule can concentrate the market.

**Those who do not appear on the sheet.** The first pass showed the cut in unused limits: it improves a ratio and takes a safety net from thousands of people. None of the four tests has a line for that. If the decision goes that way, someone has to write that line by hand.

# agora
## Exercises, from reading to decision

::: exercicio 1. Which number moves?
Say whether each fact changes the Basel ratio, the LCR, both or neither, and in which direction: (a) the bank recognises a loss on a loan; (b) a company deposits 30, and the bank puts all of it into government bonds; (c) the bank pays dividends in cash; (d) a customer's debt is reassessed and goes from a weight of 75% to 150%.
:::

::: solucao
(a) Capital falls, and so does the ratio. The LCR does not change that day. (b) The Basel ratio stays the same, because the government bond weighs 0%. The LCR rises if the outflow expected for that deposit is below 30; the deposit brings a liquid asset and also brings an outflow. (c) Both fall: capital shrinks and the cash goes away. It is the only item on the list where one board decision worsens both at once. (d) The ratio falls, because the divisor grows. The LCR does not change.
:::

::: exercicio 2. The stack
A bank in segment S2 has 9.0% of common equity, 0.2% of additional Tier 1 and 0.9% of Tier 2. Does it meet the three minimums? How much of the conservation buffer does it meet? May it pay all its dividends?
:::

::: solucao
Total: 10.1%. Common equity: 9.0, above 4.5. Tier 1: 9.2, above 6. Total above 8. The three minimums are met.

Now the use. Common equity covers 4.5. For Tier 1, $6 - 4.5 - 0.2 = 1.3$ is missing. For the total, $8 - 6 - 0.9 = 1.1$ is missing. Common equity covers both gaps: $4.5 + 1.3 + 1.1 = 6.9$. That leaves $9.0 - 6.9 = 2.1$. The buffer is 2.5, and $2.1/2.5 = 84\%$. The bank holds back 40% of what it would have paid out.

There is a cheap way out: issuing 0.4 of a point of Tier 2 frees 0.4 of common equity and completes the buffer. It satisfies the rule and leaves the bank with the same ability to bear losses while it runs. Say both things.
:::

::: exercicio 3. Proving the point about the bridge
Prove that, if two requirements are necessary and nothing can be transferred between them, no weighted average with positive weights works as a test. Use $a$ and $b$, each divided by its own minimum.
:::

::: solucao
The bank passes if, and only if, $a \ge 1$ and $b \ge 1$. Suppose an average $pa + (1-p)b$, with $0 < p < 1$, and a threshold $k$ always gave the same answer. The bank with $a = b = 1$ passes, so $k \le 1$. Now take $b = 0.5$ and $a = (1 - 0.5(1-p))/p$. The average is $1 \ge k$, and the test approves. The bank has $b < 1$ and should fail. Contradiction.

The minimum $\min(a, b) \ge 1$ always gives the right answer. The assumption that holds everything up is "nothing can be transferred". If the bank could swap capital for cash at no cost and on the same day, the average would make sense.
:::

::: exercicio 4. The panic zone
A bank owes 900, has 60 in cash and 940 in loans. A total of 300 could run. The discount for haste is 20%. Find $R_s$ and $R_c$. The loans are worth 92% of the balance sheet. Is the bank solvent? Does it survive a run? What changes if 120 of the 300 become insured and do not run?
:::

::: solucao
$R_s = (900-60)/940 = 0.894$. $R_c = 0.894 + 0.20 \times 240/940 = 0.945$. At 0.92, the bank is solvent and does not survive if everyone runs.

With 180 that could run: $R_c = 0.894 + 0.20 \times 120/940 = 0.919$. The bank now survives, narrowly. Its solvency did not change at all. The example shows why deposit insurance is, at the same time, a remedy against panic and a reason to watch capital: with fewer attentive people, someone has to look.
:::

::: exercicio 5. When the unweighted rule is in charge
A bank has total exposure of 2,000 and a density of 28%. Which Tier 1 requirement bites, the weighted one with the buffer (8.5%) or the unweighted 3%? How much lending at a 100% weight can it put in place of zero-weight securities without needing more capital?
:::

::: solucao
Weighted assets: 560. Weighted requirement: 47.6. Unweighted: 60. The unweighted one is in charge. The two tie when $0.085 \times P = 60$, that is, $P = 705.9$. It can swap about 146 of securities for loans without the requirement going past 60.

The number answers the question and raises another: the bank's risk went up, and no limit complained. This is the kind of fact an honest report states in one sentence.
:::

## A qualifying case: "we are only short of liquidity"
::: exercicio 6. The memo to the board
Banco Ipê is fictional. In the same month, these facts reach the board, in millions:

- total capital of 13.1%, with 9.4% of common equity; weighted assets of 3,000;
- an LCR of 96%, against 131% six months earlier;
- 600 in long securities held at purchase value; sale value today, 545;
- ten companies in the same industry account for 38% of uninsured deposits;
- arrears in the working capital portfolio rose from 3.1% to 4.6% over the half-year, and provisions did not change;
- the finance director proposes raising 150 in one-year deposits, paying 3 points above the market, and writes: "the bank is sound; we are only short of liquidity";
- the risk director disagrees and was not heard at the previous meeting.

The board asks for one page: is this a problem of liquidity or of capital, and what should be done this week? Write it.
:::

::: solucao One defensible answer, with comments
**What is known.** Published capital passes. Redone with the securities at sale value, common equity loses 55, and $282 - 55 = 227$ over 3,000 gives 7.6%. That is still above the minimum of 4.5% and close to the point where the buffers start to run short. This is before any new provision.

**What is not known.** Whether provisions are behind. Arrears up by nearly half with provisions standing still is a sign, not proof. Without that answer, nobody can write "sound".

**Diagnosis.** Both, with an arrow between them. The LCR fell 35 points in six months. One possible reading is that well-informed customers are already suspicious. Ten companies in the same industry talk to one another.

**This week.** (1) Prepare collateral at the central bank and test access, with a small amount. (2) Review the provision on the working capital portfolio within five days, with the risk director in charge. (3) Speak to the ten companies, with numbers that are true. (4) Suspend dividends and bonuses until the review is done. (5) Tell the supervisor.

**On the proposal to raise 150.** It helps the cash. Paying 3 points above the market costs 4.5 a year and tells everyone the bank is in a hurry. Studies of failures show exactly this, ever dearer funding before the end [@correia2025, p. 2-3]. Use part of it, at a normal price and with varied maturities, after items 1 and 2.

**The sentence that replaces the director's:** "we meet the minimums; we do not know whether provisions are enough; if ten customers leave, we will have to sell securities at a loss of up to 55".

**Another answer also holds up:** asking the owners for an issue now, before the market grows suspicious. New capital paid for in cash improves both sides at once. The price is dilution, and the risk is that the announcement frightens people. It is preferable if the review of provisions points to a large loss.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Diagnosis | Picks one side | Sees both | Shows the mechanism that links one to the other |
| Numbers | Repeats the published ones | Redoes capital with the loss on securities | Says what the redone number does not prove |
| Uncertainty | "The bank is sound" | Mentions provisions | Gives a deadline and an owner for the answer |
| People | Do not appear | Mentions the ten customers | Brings back the director who was not heard |
| Decision | "Raise more" | An order of actions | Price, signal to the market and an alternative |

## A research project that fits in one term
**Question.** In Brazilian banks, does a fall in the capital ratio come before, with or after a worsening of liquidity?

**Method.** A quarterly panel with the central bank's open data by institution. For each bank, work out the change in total capital, in the ratio of loans to deposits and in the cost of funding. Record beforehand what will count as a worsening. Compare the order of events with that of similar banks where nothing happened.

**Data.** Public quarterly statements for at least ten years. The individual LCR is published by few banks; use approximate measures and say that they are approximate.

**Threats to validity.** A quarter is a long time: a whole run fits between two dates. Banks in difficulty are sold and vanish from the data; look up what became of each one. Changes of rule move the ratio without moving the bank: in January 2026, transitional rules alone took 0.60 of a point off the system's total ratio [@bcb2026, p. 41].

**What would change the conclusion.** If liquidity worsens before capital in most cases, the sentence "we are only short of liquidity" deserves less suspicion than this lesson recommended.

# lembrar
## What is under dispute today
**What kills a bank.** On one side, the tradition that runs from Bagehot to Rochet and Vives: a good bank can die of other people's fear. On the other, the record of 160 years: nearly always, the one that dies was already ill. The choice has consequences. If the first side is right, the main remedy is to lend quickly. If the second is right, lending quickly to a bankrupt bank passes the loss to whoever is left last.

**What the number on top should include.** The year 2023 reopened two questions. Should a loss that has not yet been realised come out of capital straight away? In favour: today's capital may be overstated. Against: the ratio would swing with interest rates, down and also up, and banks would sell at the worst moment. The second question is about additional Tier 1 securities, which gave Credit Suisse no relief while it was alive. The Committee set out both sides and proposed no change in that report [@bcbs2023, p. 26-27].

**The cushion nobody uses.** Buffers were designed to be spent in a crisis. Banks avoid spending them, for fear of the signal. In 2020, Brazil got round this by lowering the buffer for everyone at the same time, from 2.5% to 1.25%, and suspending dividends for everyone too. When permission is general, using it accuses nobody [@bandeira2026, p. 6-7].

## Three open questions and how to investigate each one
::: aberto A run on a sound bank: rare, or well rescued?
**Why it is open:** Correia and colleagues hardly find it among the failures. Cipriani and colleagues count 22 runs for two failures in a single month.
**Method:** follow all the banks that suffered heavy outflows, not only those that failed, and compare those that received a loan from the central bank with those that did not.
**Data:** daily payments between banks and use of the central bank's facilities, in the supervisor's protected environment.
**Threat to validity:** the central bank chooses whom to lend to, and it chooses the best.
**What would change the conclusion:** if similar banks, turned down for reasons unrelated to their health, fail often, the run returns to the role of cause.
:::

::: aberto A buffer that banks are willing to spend
**Why it is open:** Bandeira and Ornelas record that the arrangement of 2020 was improvised and that the countercyclical buffer would need a better design to work in a downturn [@bandeira2026, p. 3 and 6].
**Method:** an experiment with treasuries and investors, in which the same fictional bank uses its surplus alone or together with the others.
**Data:** the price asked to lend to it in each situation.
**Threat to validity:** in a laboratory, nobody loses a job for being the first.
**What would change the conclusion:** if the price is the same in both cases, fear of the signal is a habit, and a new rule does not cure it.
:::

::: aberto How much of the ratio depends on depositors staying calm?
**Why it is open:** the 2023 report discusses whether losses on securities held to the end should show up in capital and in liquidity, and leaves the answer to future work [@bcbs2023, p. 26].
**Method:** recalculate the ratio of a set of banks assuming that a share of deposits leaves and that securities are sold in the order in which the bank would sell them.
**Data:** notes to the accounts with the market value of securities and the share of uninsured deposits.
**Threat to validity:** banks can borrow against the securities, without selling them.
**What would change the conclusion:** if the order of banks, from strongest to weakest, is the same before and after the sum, the published ratio is enough.
:::

## Take this to work on Monday
Next time a capital ratio appears on a slide, ask these questions:

1. **Date and scope.** What day is it from? Does it cover the whole group or the company that owes the money?
2. **Layers.** How much is common equity? How much is left for the buffer after the minimums are completed?
3. **Where the change came from.** Did the ratio rise through profit, new shares, less lending or a lower weight?
4. **The unweighted sum.** What is it, and does it tell the same story?
5. **Loss not shown.** If we had to sell the securities tomorrow, how much would come out of capital?
6. **The other side.** How much can leave in five days, and how many people does it depend on?

And write the conclusion with the right verb. "Meets the minimum" is a fact. "Can bear a loss of 30 before cutting dividends" is a calculation. "Is safe" is an opinion, and it needs a "from what".

**When not to use this.** These ratios were made for banks. A payment company, a small cooperative and a shop that sells on credit have rules of their own or none, and copying the 8% there protects nobody. To decide whether **you** leave money in a bank, start with the limit of deposit insurance, which is a guarantee, and not with the ratio, which is a clue. This lesson explains rules and studies. It is not financial or legal advice, and capital decisions in a real bank go through the team in charge and the supervisor.
