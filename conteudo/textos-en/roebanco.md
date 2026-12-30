# ideia
## An identity that cannot fail and, for that reason, does not explain on its own
The first pass showed that ROE is ROA times leverage. That sentence is never wrong, and it pays to understand why before trusting it.

::: definicao The three ratios
Let $L$ be net profit for a period, $\bar A$ the average of assets and $\bar E$ the average of equity over the same period. Then $\text{ROA} = L/\bar A$, $\text{ROE} = L/\bar E$ and leverage is $\lambda = \bar A/\bar E$.
:::

$$ \text{ROE} = \frac{L}{\bar E} = \frac{L}{\bar A} \times \frac{\bar A}{\bar E} = \text{ROA} \times \lambda $$

The term $\bar A$ appears above and below the line and cancels out. This is an **accounting identity**: it holds by construction, in any bank, in any year, well run or badly run. An identity splits a number into parts. It does not say which part caused the other, nor whether one of them can change without moving the rest.

That caveat has a practical consequence. The first pass swapped 40 million of equity for debt and kept profit at 15, with a warning that it was ignoring the interest. In the real world the swap changes the profit, because new debt pays interest. The decomposition on the sheet is still correct after the swap. What it does not do is predict the new ROA.

## There are two ROAs, and the lever acts on the one before interest
The ROA on the sheet uses profit **after** paying interest to depositors. It already carries a piece of the funding choice. To see the lever at work, you need what the assets earn **before** interest. Anat Admati, Peter DeMarzo, Martin Hellwig and Paul Pfleiderer write the relation like this [@admati2010, p. 10]:

$$ \text{ROE} = r_A + \frac{D}{E}\,(r_A - r_D) $$

Here $r_A$ is what the assets earn before interest, $r_D$ is the cost of debt after tax, $D$ is debt and $E$ is equity. The formula says something the multiplication was hiding: debt helps the owner only while the assets earn **more** than the debt costs. If $r_A$ falls below $r_D$, the same $D/E$ that was helping starts to push ROE down.

::: demonstracao Where the formula comes from
Profit is what the assets earn minus interest: $L = r_A A - r_D D$. Since $A = D + E$, we have $L = r_A E + r_A D - r_D D = r_A E + D\,(r_A - r_D)$. Divide everything by $E$ and you reach the expression above.
:::

The two halves of the lesson's title meet in that line. The **cost of funding** is $r_D$. ROE depends on it with a weight of $D/E$, which in a bank is often close to ten or more. A tenth of a point on the cost of money, with $D/E = 9$, moves ROE by nine tenths of a point.

## The decomposition was born in an explosives company
The idea of breaking a return into parts that multiply comes from industry. Dale Flesher and Gary Previts credit Donaldson Brown, who worked at DuPont, with the expanded form of return on investment, in 1914. It spread through General Motors, Ford and management courses, and became a national standard of performance in the United States in the 1950s [@flesher2013].

Notice what was made for a factory and applied to a bank. In a factory, debt is a way to pay for the machine. In a bank, debt is also the product: the current account a customer uses is, seen from the inside, money she has lent. Changing a factory's leverage is a treasury decision. Changing a bank's leverage changes how many accounts, deposits and payments it offers. The split into parts survived the journey; the reading has to be different.

## Banks adopted ROE late, and there are three rival explanations
People who work in banks tend to think that ROE has always been the house measure. George Pennacchi and João Santos went to the annual reports and found another story. The three large American banks they read used to talk about earnings per share, like any industrial company, and only began to stress ROE in the late 1970s [@pennacchi2018, p. 3-5]. Christophe Moussu recovers a letter from February 1979 in which Bankers Trust explains to a supervisor that the scarce resource is equity, not assets, and that it therefore prefers to compare businesses by return on equity [@moussu2018art, p. 3].

Why did the change happen? Three groups look at the same facts and tell different stories.

| Who | Why banks like ROE | What it implies |
|---|---|---|
| Pennacchi and Santos [@pennacchi2018, p. 1-3] | Competition reduced the value of being a bank. The rational answer was to use less capital, and in that situation ROE looks better than earnings per share | Nobody has to be mistaken: the measure was chosen because it flatters the picture |
| Begenau and Stafford [@begenau2016, p. 3-4] | The market values banks by ROE without allowing for leverage, and that rewards those who borrow | There is a collective pricing mistake, and it has a cost |
| Haldane [@haldane2011, p. 4, 9] | Shareholders are in charge, they gain from risk and their loss is limited; ROE is the measure of that interest | The problem is one of power and contract, and changing the spreadsheet does not solve it |

The three explanations do not exclude one another. They call for different remedies: a correct price for deposit insurance, more careful investors, or other rules on pay and control. Anyone who says "let us stop looking at ROE" should say which of the three they are fighting.

## The "owner" in the formula is a legal figure, and the law does not say to serve only that figure
The letter $E$ in the denominator says whose return it is: that of the shareholders. In a bank with leverage of 10, this group puts in a tenth of the money and chooses who runs the place. Haldane calls this a fault line in the governance of banks. He recalls that it was not always so. Until the second half of the nineteenth century, many British banks had unlimited liability: if the bank failed, the shareholder answered with his own house. When the City of Glasgow Bank failed in 1878, no depositor lost money, and about 80% of the shareholders went bankrupt [@haldane2011, p. 2-3].

Limited liability changed the sum. The shareholder's gain still had no ceiling, and the loss now had one: the value of the shares. From that position, a riskier business can be worth more to the owner without being worth more to the bank. ROE measures the gain side.

Brazilian company law tells directors to pursue the aims and the interest of the company while respecting the public good and the social function of the business [@lei6404, art. 154]. The text does not say how to weigh one against the other, and lawyers debate its reach. For this lesson, what matters is what it does **not** say: nowhere does the article ask for return on equity to be maximised. An ROE target is a board's choice, and choices can be discussed.

## Six neighbours that answer other questions
ROE shares the stage with measures that are close in name and different in question.

| Measure | Sum | Question it answers | What stays hidden |
|---|---|---|---|
| ROA | profit ÷ average assets | How much does each pound put to work earn? | Whether the assets are risky |
| ROE | profit ÷ average equity | How much did the owners' recorded money earn? | Leverage and risk |
| ROTE | profit ÷ equity without goodwill and intangibles | And leaving out what was overpaid when buying companies? | The price of those purchases |
| Return on risk-weighted assets | profit ÷ assets weighted by risk | How much does each unit of risk earn, according to the rule? | The risk the rule does not see |
| Cost of equity, $K_e$ | estimated, not measured | How much do investors demand to run this risk? | The estimate itself is uncertain |
| Residual income | $(\text{ROE} - K_e) \times E$ | Was anything left after paying for the risk? | It depends on the $K_e$ chosen |

**Residual income** deserves attention. Admati and colleagues point out that, unlike ROE, it takes into account the scale and the risk of what was invested, and that a mere change in the funding structure does not alter it, in the ideal case [@admati2010, p. 12]. **Goodwill** is the difference between the price paid for a company and the value of its identified assets. It returns in the part on what goes wrong, because on its own it can cut an ROE in half.

## Cost of funding is four costs with one name
In the first pass, Dario replaced the plain average with the weighted one. The word "cost" still holds four meanings, and whole meetings get lost because each person is using one.

::: definicao Four costs of money
**Average interest cost:** interest paid in the period divided by the average balance of the sources. It looks back.
**Marginal:** what the next pound raised costs. It looks forward.
**All-in:** interest plus the expense of running the accounts, minus the fees they pay, divided by the balance.
**Opportunity:** what the bank would earn by placing that money in the best use with the same term and risk.
:::

The four answer different decisions. The average explains the year's result. The marginal says whether the next loan is worth making. The all-in cost compares channels and sources. The opportunity cost says whether a branch that only gathers deposits creates value. The part with the sums shows the four at Alameda, with four different results: 4.9%, 14%, 7.4% and whatever the market is paying.

A border with the neighbouring lessons: the difference between what the bank charges and what it pays, and how it reaches the bottom line, belongs to [aula:bancomargem]. How much capital the rules require is in [aula:bancocapital]. The risk of the source leaving within 30 days is in [aula:liquidez]. What matters here is the **price** of the source and what it does to the owners' return.

# imagine
## What the two vans show and what they hide
**Where the analogy is right.** Yara and Noemi have the same van and the same trade. The only difference between them is the funding. It is the cleanest way to see that the owner's return mixes business and debt.

**Where it misleads.** Noemi's debt has instalments, a term and a contract. A good part of a bank's debt can be asked for today, from a phone. Noemi fails when she goes without profit for long enough. A bank can be making a profit and fail in two days, if those who lent to it give up at the same time.

**What it hides.** If Noemi does not pay, the one who loses is her lender, who knew the risk and charged for it. In a bank, some of the lenders are covered by a guarantee fund and so do not charge for the risk. Noemi's lever gets dearer as it grows. A bank's can stay too cheap, and someone who is not at the table carries the difference.

# preveja
## Three predictions almost everyone gets wrong
The question in the first pass, about losing 3% of the assets, often gets "3%" as an answer. Intuition follows the size of the shock and forgets the size of the base. The general rule fits on one line: a loss of $x$ per cent of the assets eats $x \times \lambda$ per cent of the equity, before tax. With $\lambda = 20$, a loss of 5% eats all of it.

There are other mistaken predictions with research behind them. Three of them fit into sentences you hear every week.

**"More capital makes the bank dearer to run, because the owner demands more than the depositor."** The sentence adds two truths and draws a false conclusion. Equity does demand a higher return than debt. But the return demanded is not fixed: it falls when leverage falls, because the risk on each of the owner's pounds shrinks. Admati and colleagues show it with round numbers. With 10% equity, owners demand 15% and debt costs 5%; the total cost is 6%. With 20% equity, the owner's risk halves, she now demands 10%, and the total cost is still 6% [@admati2010, p. 12-13]. The result is the theorem of Modigliani and Miller, from 1958, and it depends on there being no tax and no public guarantee. The next part tests how much of it is left in real life.

**"A high ROE is the sign of a well-run bank."** Juliane Begenau and Erik Stafford looked at listed American banks before the 2008 crisis. Market value followed ROE closely, with an $R^2$ of 0.69. When the authors separated the parts, the price hardly responded to what the assets earned and responded strongly to leverage [@begenau2016, p. 23]. Investors saw a high number and paid for it, without asking where it came from. The text is a preliminary version, and the reading that the market is mistaken is the authors'.

**"Money sitting in current accounts is free."** It pays no interest and is expensive to attract. Itamar Drechsler, Alexi Savov and Philipp Schnabl work out that running costs explain a drop of 2 to 3 percentage points between the interest margin and the return on assets of American banks [@drechsler2019, p. 4]. Branches, app, security and support are the price of a source that does not complain about the rate.

::: exemplo The same person errs in both directions
A manager turns down a loan at 8% because "money costs 14%", the rate on the last bond issued. On the same day, she approves another at 9% because "our cost is 4.9%", the average. Both sentences use true numbers. What is missing is an agreement, before the meeting, on which cost serves which decision. The case is fictional.
:::

## A prediction worth making before you open any report
Write down three numbers before you look: the range where you expect ROE to be, the leverage you imagine and the share of the funding that pays no interest. Then compare. The exercise takes two minutes and protects you against a reading that adjusts to whatever it finds. If ROE comes out higher than you predicted, the first hypothesis to test is leverage. The second is a gain that will not repeat. "The bank got better" is the third.

## An ROE of 11.6% can be a loss in disguise
One mistake is still missing, the most common in a country with high interest rates: reading ROE without asking what idle money was earning. The Brazilian banking system had an ROE of 11.6% in 2016 and 13.8% in 2017 [@bcb2018reb, p. 81]. The central bank itself placed next to the return on credit a simulated investment in fixed income, earning the policy rate and net of tax [@bcb2018reb, p. 83]. The comparison teaches what the isolated number hides. A two-digit return, in a year when the policy rate also has two digits, pays little for the risk of owning a bank.

The same care applies between countries. An ROE of 8% where government debt pays 1% earns a premium of seven points. One of 15% where it pays 13% earns two. The report placed Brazil in an **intermediate** position among its international peers that year [@bcb2018reb, p. 82]. Headlines about "the most profitable banks in the world" often add three things together: the policy rate, inflation and the premium for risk. Only the third says anything about the bank.

# rodar
## The committee saw a point; the risk is in the slope
The brochure gave one ROE per bank. A bank, though, does not have one ROE: it has one for each year that might happen. The formula with $r_A$ and $r_D$ draws them all at once, and the drawing is a straight line. Leverage is the slope.

The program below repeats the numerical example from Admati and colleagues, with debt at 5% and no tax [@admati2010, p. 10-11]. Change the cost of debt and see where the columns meet.

```python rodar
rate = 5.0
print("assets earn   10% equity   20% equity")
for earn in (3, 4, 5, 6, 7):
    roe = []
    for equity in (0.10, 0.20):
        debt = 1 - equity
        roe.append((earn - rate * debt) / equity)
    print(f"{earn:>10}% {roe[0]:>11.0f}% {roe[1]:>11.0f}%")
```

The two columns are equal when the assets earn exactly the cost of debt, 5%. Above that, the bank with less capital shows a higher ROE. Below it, a worse one. Someone who reads reports in good years sees only the lower half of the table, where the assets earn more, and concludes that less capital is better.

```svg alt="Two lines of ROE against the return on assets: with 10% equity it runs from −15% to 25%; with 20%, from −5% to 15%; they cross at 5%" legenda="The less equity, the steeper the line. To the right of the yellow dot it looks better. To the left it is the first to sink."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M60 20L60 210" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 130L376 130" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><path d="M60 190L360 30" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M60 150L360 70" fill="none" stroke="#34d399" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M60 190L360 30"/></circle><circle cx="210" cy="110" r="7" fill="#facc15"/><text x="298" y="34" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">10% equity</text><text x="364" y="117" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">20% equity</text><text x="222" y="156" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">tie: 5%</text><text x="54" y="55" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><text x="54" y="135" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><text x="54" y="195" font-size="15" text-anchor="end" fill="#a9b7c6">−15%</text><text x="60" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">3%</text><text x="135" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">4%</text><text x="210" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><text x="285" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">6%</text><text x="360" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">7%</text><text x="210" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">return on assets, before interest</text></svg>
```

Go back to Alameda and Ipê. They have the same ROE because they were photographed at the point where their lines cross. In any other year they would be apart.

## Two banks with an ROE of 15% and very different chances of a loss
The slope becomes a probability once you say how much the earnings vary. Suppose each bank's ROA swings around the value on the sheet, with a standard deviation of 0.5 of a percentage point. The deviation is invented and equal for both, to isolate the effect of the lever.

| | Alameda | Ipê |
|---|---|---|
| Expected ROA | 1.50% | 0.75% |
| Deviation of ROA | 0.50 | 0.50 |
| Leverage | 10 | 20 |
| Expected ROE | 15% | 15% |
| Deviation of ROE | 5 points | 10 points |
| Chance of a year in loss | 0.1% | 6.7% |
| Distance to zero equity | 23 deviations | 11.5 deviations |

The deviation of ROE is that of ROA multiplied by leverage. The chance of a loss uses the normal curve: Alameda is 3 deviations from zero and Ipê is 1.5. The last row is the accounting **z-score**, a common measure in research: add expected ROA and equity over assets, and divide by the deviation of ROA. It says how many deviations of bad luck the bank can take.

$$ z = \frac{\text{ROA} + E/A}{\sigma_{\text{ROA}}} $$

::: limite What the normal curve does not see
Credit losses do not behave like a normal curve. They are small for many years and enormous in a few, because customers fall behind together. The deviation measured in calm years is smaller than the true one, and both z-scores come out optimistic. The comparison between the banks helps; the absolute number is not a chance of failure.
:::

## How much of the effect of leverage owners notice
The theorem of Modigliani and Miller says that the average gain from leverage is paid for exactly by the higher risk, and that the total cost of money stays the same. It is an ideal case. How much of it can be seen in banks?

David Miles, Jing Yang and Gilberto Marcheggiano, at the Bank of England, estimated the relation between the risk of the shares of large British banks and their leverage. With leverage of 30, the return demanded by owners comes out at 14.85%. When it falls to 15, it comes out at 12.6%. The average cost of money rises from 5.33% to 5.51%. If owners noticed nothing, it would rise to 5.66% [@miles2011, p. 17-18].

Redo the sum: the rise observed is 0.18 of a point, against 0.33 in the case where nobody notices. Close to 45% of the effect predicted by the theorem shows up. With another way of estimating, the authors reach 75% [@miles2011, p. 19]. Neither is zero, nor a hundred.

The reading for the meeting table has two sides. Those who say "capital is expensive, full stop" ignore close to half of the effect, in the sum least favourable to the theorem. Those who say "capital costs nothing" ignore the other half. And there is the detail of who pays: part of the difference comes from tax and from the public guarantee, which make debt cheaper. Admati and colleagues insist that this piece is a cost to the bank and not to society, because what the bank saves the Treasury does not receive [@admati2010, p. 15-17].

::: experimento Try it with a public report
Choose two banks with an open annual report. Note net profit, assets and equity at the start and at the end of the year. Work out averages, ROE, ROA and leverage. Then answer without looking at the management's text: which of the two would suffer more from a loss of 2% of its assets? Now read the risk section and see whether the report answers the same question. This is an exercise in reading. It does not say whether the share is dear or cheap, and it is no recommendation.
:::

## What Samuel should ask for beyond the three numbers
In the first pass, the minutes began to carry ROE, ROA and leverage. With what this part has shown, the one-page sheet gains two lines:

1. **Five years, and not one.** The worst ROE of the period says more about risk than the latest. If all five years were good, write that next to the number: the sample has no bad year.
2. **The agreed shock.** "If 2% of the assets turn into losses, what percentage of the equity is left?" It is one multiplication, and it changes the conversation.

A board with little time can read five numbers. What it cannot do is ask about the number nobody showed.

# linhas
## The average for the period is not a detail
Line 2 of the sheet warned that assets and equity in a real report are averages. See how large the mistake is when someone uses the year-end photograph.

A bank starts the year with 80 of equity, receives new capital and ends with 120. It makes 15. On the average, 100, ROE is 15%. On the opening figure, 18.75%. On the closing figure, 12.5%. That is six points of difference with nothing changed in the bank. A two-point average is also crude if the capital came in December: almost the whole year was worked with 80. Those who have the monthly accounts use the average of the thirteen balances.

There is another trap, that of **annualising**. Multiplying one quarter's profit by four assumes the four are equal. The European Central Bank warns that ROE within the year has a strong seasonal effect and misleads when annualised [@ecb2010, p. 22]. Brazil's central bank prefers the running total of twelve months in its profitability charts [@bcb2026out, p. 40-41].

## Five sieves between income and the owner
The ROA of 1.5% is still a closed parcel. The European Central Bank study opens ROE into factors that multiply: how much of the result is left after losses, how much of the income is left after costs, how much income each pound of assets brings in, and leverage [@ecb2010, p. 18]. Tax is added here too, to reach net profit.

This is Alameda's income statement, with invented numbers that agree with the sheet. Amounts in millions.

| Line | Amount | Sum |
|---|---|---|
| Interest received | 130 | |
| Interest paid | −44 | the funding from the first pass |
| Fees and services | 24 | |
| **Income** | **110** | 130 − 44 + 24 |
| Administrative costs | −62 | 56.4% of income |
| **Result before losses** | **48** | |
| Credit losses | −23 | |
| **Result before tax** | **25** | |
| Tax | −10 | 40% |
| **Net profit** | **15** | |

Each sieve lets a fraction through:

$$ \text{ROE} = \underbrace{\frac{15}{25}}_{0.60} \times \underbrace{\frac{25}{48}}_{0.52} \times \underbrace{\frac{48}{110}}_{0.44} \times \underbrace{\frac{110}{1000}}_{0.11} \times \underbrace{\frac{1000}{100}}_{10} = 15\% $$

Read in order: tax lets 60% through; credit losses let 52% through; costs let 44% through; each pound of assets brings in 11 pence of income; and there are ten pounds of assets for each pound of the owner's.

```svg alt="Four bars, each narrower: income 110, after costs 48, after losses 25, after tax 15" legenda="Read from top to bottom, in millions. The width is what is left. The cost sieve is the finest, and the next lesson examines it."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="24" y="16" width="352" height="36" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="40" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">income: 110</text><text x="200" y="72" font-size="15" text-anchor="middle" fill="#a9b7c6">costs take 62</text><rect x="123.2" y="82" width="153.6" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="106" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">48</text><text x="200" y="138" font-size="15" text-anchor="middle" fill="#a9b7c6">credit losses take 23</text><rect x="160" y="148" width="80" height="36" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="172" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">tax takes 10</text><rect x="176" y="214" width="48" height="36" rx="5" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="200" y="238" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="200" y="276" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">15 for owners who put in 100: 15% ROE</text></svg>
```

The table allows questions that the whole ROE does not. If costs fall by 5 million, profit rises by 3 after tax, and ROE goes to 18%. That is the bridge to [aula:eficiencia], which deals with the third sieve. If losses rise from 23 to 48, the profit disappears, with the same efficiency and the same leverage. And if income per pound of assets goes up, the first question is whether the bank has started lending to people more likely not to pay.

::: limite The decomposition puts things in order, it does not accuse
The sieves are not independent. Riskier credit raises income today and losses later. Cutting the collections team improves the third sieve and worsens the second. The European study itself noted that before the crisis the factors moved in different directions and that during it most of them fell together [@ecb2010, p. 18]. A decomposition shows **where** the number changed. The **why** requires a conversation with the people who work there.
:::

## Where the year's change came from
Suppose Alameda goes from an ROA of 1.5% and leverage of 10 to an ROA of 1.4% and leverage of 13. ROE rises from 15% to 18.2%. The presentation says "we improved by 3.2 points". Separate them:

- **Effect of ROA**, at the old leverage: (1.4 − 1.5) × 10 = −1.0 point.
- **Effect of leverage**, at the old ROA: 1.5 × (13 − 10) = +4.5 points.
- **Joint effect**: (−0.1) × 3 = −0.3 of a point.

Total: +3.2. The business got worse and debt more than made up for it. There is more than one way to share out the joint effect. With logarithms it disappears: leverage accounts for 136% of the rise and ROA for −36%. Choose one method, write down which it was, and do not change it in the quarter when the other looks prettier.

## The equity in the sum is an accounting choice too
The denominator of ROE looks like a fact and is a set of rules. David Norman, of Australia's central bank, tells a clean case. In 2008, two Australian banks merged. Before that, their average ROE was 20% before tax. The accounting rule required 1.5 billion Australian dollars of goodwill to be recorded, almost half of the equity of the combined company. ROE halved at once [@norman2017, p. 55]. The branches, the people and the loans were the same.

The reasoning works the other way round. A bank that grew on its own built a brand and a customer base, and accounting does not let it record that as an asset. Its equity stays small on paper and its ROE, large. Comparing the ROE of the one that bought with the ROE of the one that built is comparing two recording rules. Norman shows that, without goodwill, the two listed regional banks had an ROE similar to that of one of the four large ones [@norman2017, p. 56].

That is why analysts use ROTE. It solves the comparison and creates another blind spot: it erases the money the owners really spent on the purchase. A board that overpaid for a bank ends up with a splendid ROTE and a poor ROE. Both are true. The first speaks of the operation; the second, of the decision to buy.

## Is an ROE of 15% good? The cost of equity is missing
The answer depends on what investors demand to run that risk, $K_e$. Above it, the bank creates value; below it, it consumes value. Brazil's central bank draws this comparison: in the ROE chart of its Financial Stability Report there is a band with its internal estimate of the institutions' cost of equity [@bcb2026out, p. 40]. It is a **band**, and not a line. That choice is honest, because nobody can observe this cost.

Norman gives two reasons for not using ROE in place of $K_e$: one uses the book value of equity and the other, the market value; and ROE looks at past profit, while $K_e$ depends on what is expected [@norman2017, p. 53]. In a bank that does not grow, the ratio between the two is the share price over book value:

$$ \frac{\text{ROE}}{K_e} = \frac{P}{B} \quad \text{when growth is zero} $$

Go back to the co-operative. In the first pass, Ipê was 20% cheaper than its equity. If the ROE of 15% were to last and the bank did not grow, a price of 0.8 would mean that the market demands 15% ÷ 0.8 = 18.75% to own Ipê. For Alameda, sold at book value, it demands 15%. The discount is the difference in risk written in another currency.

Now residual income, with a $K_e$ of 14% for Alameda and 18% for Ipê, invented numbers: (15% − 14%) × 100 = +1 million at Alameda; (15% − 18%) × 60 = −1.8 million at Ipê. The brochure's tie comes apart in opposite directions.

Leandro Bernardelli did something of the kind with Brazilian data, at the Catholic University of Brasília. He followed 67 banks with a commercial portfolio between 2009 and 2019 and set, next to ROE and ROA, a measure of value added that deducts the cost of capital [@bernardelli2021, p. 8]. In the larger panel, of 97 banks, the average quarterly ROE was 0.67% and the measure with the deduction, −2.87% [@bernardelli2021, p. 70]. A positive profit and a negative value fit in the same bank. The author estimated a single cost of capital for the sector, from the listed banks, and the average includes very extreme values. Use the direction, and not the decimal place.

## ROE also says how fast the bank can grow
There is one use of ROE that almost never appears in presentations and is the most solid of all. Equity grows in two ways: owners put money in or the bank keeps its profit. The European study points to retained profit as one of the main drivers of banks' capital [@ecb2010, p. 5].

::: teorema The limit of growth without new capital
If a bank retains the fraction $b$ of its profit, receives no new capital and keeps leverage constant, assets can grow at most by $g = b \times \text{ROE}$, with ROE measured on equity at the start of the period.
:::

::: demonstracao
Closing equity is $E_1 = E_0 + b\,L = E_0\,(1 + b\,L/E_0)$, so it grows at the rate $b \times \text{ROE}$. With constant leverage, $A = \lambda E$, and assets grow at the same rate as equity. If they grow faster, $\lambda$ rises.
:::

A bank with an ROE of 15% that pays out 40% of its profit retains 60% and can grow by 9% a year. If the portfolio grows by 25%, one of three things is happening: the owners are putting money in, leverage is rising, or the type of asset has changed to one the rule weighs less. The question takes a minute and takes many expansion plans apart.

The same sum measures the time to heal. After losing 30% of its equity, a bank that returns to an ROE of 15% and retains everything needs about two and a half years to get back to where it started. With an ROE of 8%, almost five. That is why supervisors, who criticise ROE targets, also worry when it is too low: weak profit is a defence that rebuilds slowly.

## Splitting ROE between units creates a number nobody measured
Sooner or later someone asks for the ROE of the card, the branch or the app. The unit's profit is already an allocation. Its equity is another, and a harder one, because equity is not kept in any unit: it protects the whole bank.

Ralph Kimball, of the Federal Reserve Bank of Boston, showed the size of the problem with a bank assembled from three real companies: cards, mortgages and high-risk credit. Requiring from each one the same safety, standing alone, the equity added up to 10.6 billion dollars. Requiring the same safety from the whole bank, it came to 4.3 billion [@kimball1998, p. 45-46]. The difference exists because the three businesses do not go wrong at the same time.

Who owns the 6.3 billion saved? There is no neutral answer. Sharing it in the same proportion for all favours those who use more capital [@kimball1998, p. 47]. Sharing it by each unit's contribution to the risk of the whole makes one team's mark depend on what the others do. The author concludes, in the article's summary, that banks need to recognise the ambiguity and accept more than one measure, according to the decision [@kimball1998, p. 35].

| Decision | Which equity to use |
|---|---|
| Close or sell the unit | What the bank would no longer need without it |
| Grow the unit | What the bank would need on top |
| Compare with a rival that does only that | What the unit would need on its own |
| Pay the team a bonus | None of the three without a conversation; the team did not choose the method |

The table is this lesson's, based on his discussion. For architecture, the consequence is direct: ROE by unit has to store **which method** produced the equity. Without that field, two presentations in the same month show different numbers, both of them correct.

## The next pound costs more than the average
Dario already knows that Alameda's 900 million cost 4.9% in interest. A loan of 100 million at 11% comes along. On the average, 6.1 points are left over. Where would those 100 come from?

Current accounts do not grow because the bank wants them to. From other banks, money comes at 14%: the loan loses 3 points. And through term deposits? To attract another 100, suppose the rate has to go from 10% to 11% for everyone. Alameda was paying 30 million on 300 and now pays 44 on 400. The new 100 million cost 14 million. The rate on the poster is 11% and the cost of the next pound is 14%.

::: definicao Marginal cost of a source
If $r(Q)$ is the rate needed to raise the volume $Q$, total interest is $r(Q)\,Q$ and the cost of the next pound is $r + Q\,r'(Q)$. The second term is the increase that those who were already in the bank begin to receive.
:::

$$ 10 + 300 \times \frac{1}{100} = 13 \quad \text{and, over the whole jump,} \quad \frac{44 - 30}{100} = 14\% $$

The 13 is the cost of the first extra pound; the 14 is the average over the hundred million. The term $Q\,r'(Q)$ explains a behaviour that looks like ill will: banks are slow to raise deposit rates, because raising them for newcomers costs the increase for everyone already there. It also explains the offers "for new money only".

The bad practice is on record. Joel Grant, in a study for the supervisors' institute of the Bank for International Settlements, surveyed 38 banks in nine countries [@grant2011, p. 3] and found a large majority using the **average** cost to charge internally for money [@grant2011, p. 7]. The average is simpler and can be explained to the business units with less effort. It also lags behind the market, makes long loans look cheap and hinders the discovery of products that lose money [@grant2011, p. 28-29]. The author recommends the marginal cost with a matching term: the money for a five-year loan should cost what it costs to raise five-year money today [@grant2011, p. 30].

The internal price that treasury charges the units is called the **funds transfer price**. For those who design systems, it is master data: a rate by term, currency and date, with history. If each product works out its own, the bank will have as many profits as it has systems.

```svg alt="Four bars: average interest cost 4.9%; all-in average cost 7.4%; the new loan earns 11%; the next pound raised costs 14%" legenda="The dashed line marks what the loan earns. The bars that stop before it say there is a profit. The last one says there is not."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">average, interest only</text><rect x="20" y="35" width="102.9" height="26" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="130.9" y="54" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">4.9%</text><text x="20" y="86" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">average, all in</text><rect x="20" y="93" width="155.4" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="183.4" y="112" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">7.4%</text><text x="20" y="144" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">new loan earns</text><rect x="20" y="151" width="231" height="26" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="259" y="170" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">11%</text><text x="20" y="202" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">next pound raised</text><rect x="20" y="209" width="294" height="26" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="322" y="228" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">14%</text><path d="M251 177L251 250" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">The loan covers the average and not the next pound.</text></svg>
```

## The all-in cost brings back the bill for service
The warning in the first pass was that money without interest is not money without cost. Now for the numbers, invented ones: running the current accounts costs 25 million a year, and they bring in 5 million in fees; term deposits cost 3 million to run; other banks, zero.

| Source | Balance | Interest | Running cost minus fees | All-in cost |
|---|---|---|---|---|
| Current accounts | 500 | 0 | 20 | 4.0% |
| Term deposits | 300 | 30 | 3 | 11.0% |
| Other banks | 100 | 14 | 0 | 14.0% |
| Total | 900 | 44 | 23 | 7.4% |

The cost of money goes from 4.9% to 7.4%. Current accounts are still the cheapest source, and their advantage has shrunk. Peter DeMarzo, Arvind Krishnamurthy and Stefan Nagel did a similar sum for the United States: expenses other than interest, minus deposit fees and whatever belongs to other businesses. They arrived at close to 2% of assets for the median bank, in mid-2021 [@demarzo2024, p. 20-21].

Take care not to count twice. If the running of the accounts went into the cost of funding, it cannot go again into administrative costs when you work out ROE. The 62 million in the income statement already contain these 23. The all-in cost is a lens for comparing sources, and not a new line in the accounts.

## When rates rise, the mix of sources moves with them
The sensitivity of a deposit to the policy rate has a name, **deposit beta**: how much of the rise is passed on. Beta zero, nothing; beta one, all of it. The program tests a rise of 2 points at Alameda. Current accounts pass on nothing, term deposits pass on 90% and other banks, everything.

```python rodar
def bill(sources):
    balance = sum(s[1] for s in sources)
    interest = sum(s[1] * s[2] / 100 for s in sources)
    return balance, interest, 100 * interest / balance


today = [("current", 500, 0.0), ("term", 300, 10.0), ("banks", 100, 14.0)]
rise = [("current", 500, 0.0), ("term", 300, 11.8), ("banks", 100, 16.0)]
flight = [("current", 400, 0.0), ("term", 400, 11.8), ("banks", 100, 16.0)]
base = bill(today)[2]
for name, f in (("today", today), ("rate +2", rise), ("rate +2, flight", flight)):
    b, i, c = bill(f)
    print(f"{name:<15} interest {i:5.1f}  cost {c:.2f}%  up {c - base:.2f}")
```

With the mix standing still, the cost rises by 0.82 of a point, 41% of the increase. The bank seems protected. If 100 million leave current accounts for term deposits, in search of a return, the cost rises by 2.13 points: **more** than the policy rate. No rate went above what the market pays. What changed was the weight of each one.

That is the difference between the beta of a product and the beta of the bank. Those who estimate the second with data from a period when nobody switched accounts are measuring how quiet the period was. The real case in the next part is of a bank that bet on it.

## Each unit of Brazilian interest, opened into five pieces
Brazil's central bank calculates a **Credit Cost Indicator**, known as ICC, which estimates what all the credit still outstanding costs on average, and shares out the value. In 2025, the adjusted average ICC was 20.93%. The cost of funding accounted for 8.32 points, defaults for 4.61, administrative costs for 2.89, taxes and the guarantee fund for 2.59, and the financial margin for 2.52 [@bcb2026mai, p. 62-64].

```svg alt="Bars with each component's share of the cost of credit in 2025: funding 39.75; defaults 22.03; running costs 13.81; taxes and guarantee fund 12.37; margin 12.04" legenda="Banco Central do Brasil data for 2025, as a share of the adjusted average cost. The largest piece pays those who lent the money to the bank."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">of every R$100 of the cost of credit</text><text x="134" y="62" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">funding</text><rect x="142" y="42" width="198.75" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="348.75" y="62" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">39.75</text><text x="134" y="102" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">defaults</text><rect x="142" y="82" width="110.15" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="260.15" y="102" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">22.03</text><text x="134" y="142" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">running costs</text><rect x="142" y="122" width="69.05" height="28" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="219.05" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">13.81</text><text x="134" y="182" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">taxes and fund</text><rect x="142" y="162" width="61.85" height="28" rx="5" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="211.85" y="182" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12.37</text><text x="134" y="222" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">margin</text><rect x="142" y="202" width="60.2" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="210.2" y="222" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12.04</text></svg>
```

Three readings, with their limits alongside. The money the bank pays out is the largest piece, close to 40% [@bcb2026mai, p. 63]. The margin includes the return to owners and also errors and omissions in the estimate [@bcb2026mai, p. 66]; calling it "the bank's profit" is imprecise. And the average hides two worlds: in freely priced credit the cost was 29.30%, and in directed credit, which has rules of its own, 9.59% [@bcb2026mai, p. 64].

The May 2026 report also brings an important asymmetry. When the policy rate rises, the return on credit rises too, and more slowly than the cost of funding, because most of the funding follows the daily rate and has a shorter average term [@bcb2026mai, p. 34]. Compare that with the United States of the earlier studies, where deposits hardly follow the rate. The same shock squeezes the margin in one country and may relieve it in the other. A ready-made conclusion about "what interest rates do to banks" needs to say which system it is talking about.

## Tax enters the choice between debt and equity
In many countries, interest paid is an expense that reduces tax, and a dividend is not. That pushes companies towards debt, and Haldane shows that banks won this deduction early, at the start of the twentieth century, in the United Kingdom [@haldane2011, p. 5-6]. Brazilian law has a piece that hardly exists elsewhere: **interest on own capital**. A company may deduct, within limits, interest paid to its own shareholders, calculated on equity and capped by the long-term interest rate [@lei9249, art. 9º]. Those who receive it pay tax at source, of 17.5% since January 2026 [@lei9249, art. 9º, § 2º].

For this lesson, the effect is one of reading. Two identical banks can have different net profits depending on how they use this option, and part of ROE comes from tax. Rates and limits change by law, and the wording cited was read on 28 December 2026; before using it in a real sum, confirm the year's rule with the tax team.

# quebre
## The bank that met its 20% target until it failed
HBOS was born in 2001 from the union of two British banks. The ROE target in the group's plans was around 20% [@hbos2015, p. 57]. It met the target: it reported 19.6% or 19.7% in almost every year and went above 20% in 2006 [@hbos2015, p. 63]. On 1 October 2008, it was close to being unable to pay what was falling due and asked the Bank of England for help [@hbos2015, p. 14].

The report by the two British supervisors, more than 400 pages long, gives the section on the target a title in the form of a question: a 20% return, but at what cost? What it describes matters to anyone who reads indicators.

- The margin on loans fell with competition. To hold it up, each division began to accept more risk: specialist mortgages in retail, larger and more complex deals with companies [@hbos2015, p. 65].
- Keeping little capital was seen as efficient management, and not as an increase in risk [@hbos2015, p. 67].
- Since its creation, about 11 billion pounds had left in dividends and share buybacks. The last payment was in May 2008 [@hbos2015, p. 68].
- One unit that invested in client companies showed an ROE of 51% and was regarded as a success [@hbos2015, p. 240].

Now the point that troubles this lesson. HBOS's leverage hardly changed: 29 billion of assets for each billion of equity at the start of 2005, 30 at the end of 2007 [@hbos2015, p. 151]. The report says that it did not significantly raise the bank's risk in the period. **ROE, ROA and leverage were stable.** Samuel's minutes, with the three numbers, would not have lit any warning light. What got worse was the quality of the assets, and none of the three measures it.

The missing sum appears when the supervisors redo the past with later rules: another 27 billion pounds of capital would have cut ROE by almost half and forced the group to rethink its business model [@hbos2015, p. 151]. The 20% target only looked possible because risk did not enter the denominator.

::: limite What the case does not prove
HBOS had many causes, among them the general crisis, dependence on markets for funding and supervision that the report itself criticises. Other banks with a similar ROE survived. The target created pressure; it does not explain the failure on its own. This is one case, told after the end by bodies that also answer for the supervision of the time.
:::

## The cheap funding that walked away
Silicon Valley Bank shows the other side of the title. Between 2019 and 2021, the group tripled in size with deposits from technology companies, at a time of very low rates [@svb2023, p. 2]. Most of that money earned no interest [@svb2023, p. 63]. The funding looked excellent.

The bank expected to gain from rising rates, because it assumed that deposit betas would be low. Rates went up, customers withdrew the money that earned nothing, and the bank replaced it with interest-bearing deposits and market borrowing, which cost more. Management went as far as saying that the switch had a good side, because it left room for the cost to fall in future [@svb2023, p. 63-64]. It is the third scenario of the program in the previous part: the cost rises through the mix.

Two details link the case to ROE. When internal limits on interest rate risk were breached, the group changed an assumption in the model, the duration of its deposits, instead of changing the balance sheet [@svb2023, p. 63]. And executives' pay for 2021 remained tied to ROE and to the return on the share, with some adjustments, although they had not met the objective of building the risk management required [@svb2023, p. 74]. The number that paid the bonus could not see the problem.

## Two theories about the value of that funding, and what separates them
The case reopened an academic dispute that anyone in treasury should know.

**First position.** Drechsler, Savov and Schnabl argue that lending long with demand deposits *reduces* the bank's risk. A deposit that pays little and hardly follows the rate behaves like fixed-rate debt. The expense of keeping branches and accounts is the fixed part of the contract, and the gain from the low rate is the variable part. Long assets balance that. The evidence is an interest margin that was stable for six decades in the United States [@drechsler2019, p. 3-5].

**Second position.** DeMarzo, Krishnamurthy and Nagel say there is a mistake in the middle step. A gain that rises along with the rate is equivalent to a floating-rate bond, and its **value** today does not change when the rate goes up. What could give protection is the fixed running cost, and, in their data, the fixed gain on loans is larger than that cost. The result is the opposite: the value of the relationship with customers **fell** with the rise of 2022, by about 2.2% of assets at the median bank [@demarzo2024, p. 3-5].

::: debate Who is right?
**On the year's result**, the first position explains well why the margin moves so little. **On the value of the bank**, the second shows that a stable margin does not guarantee a stable value. The two groups look at the same country and disagree about one assumption: what happens to deposits over time, whether they grow or go away. For those who decide, the practical question is which of the two things the bank wants to protect. SVB protected interest income and left value uncovered [@svb2023, p. 62-64]. As for carrying this over to Brazil, where funding follows the daily rate more closely, the caution is this lesson's: neither study used data from there.
:::

## ROE is a poor thermometer of performance and a good alarm
If ROE misleads about performance, is it any use? It is, and the most interesting research turns it inside out.

The article cited in the first pass, by Moussu and Petit-Romec, found that ROE before the crises of 1998 and 2008 was associated with banks' risk during them. Ben Meiselman, Stefan Nagel and Amiyatosh Purnanandam raised a serious objection to that result. The sample put together 273 banks from 28 countries, of which 75 were Japanese. Japan was coming out of years of low profit for reasons of its own and suffered less from the American crisis. That alone creates a link between low ROE and small losses, without each bank's risk explaining anything [@meiselman2023, p. 6].

They repeated the test inside a single country, the United States, in three crises: that of the savings and loan associations, that of 2007 to 2010 and that of 2023, set off by SVB. The last was added after the first version was finished, which brings it close to an out-of-sample test. One standard deviation more of ROE in the previous year went with returns about 0.30 of a standard deviation worse on the bad days of the crisis [@meiselman2023, p. 3]. Part of it comes from leverage, and an important part remains after allowing for it. The indicators specific to each crisis, such as brokered deposits or income other than interest, worked in the crisis that made them famous and failed in the others [@meiselman2023, p. 4].

The logic is that of a debt security: whoever pays a lot in good times is being paid to run risk in bad times. There is a condition. The rule holds in a competitive market. If the high ROE comes from market power, the alarm rings wrongly, and the authors say so [@meiselman2023, p. 5].

::: debate Does high profit protect or expose?
**It protects.** Those who make a profit have more to lose, and so take fewer risks. Retained profit is the first source of capital. Allen Berger found, in American banks of the 1980s, more capital followed by more profit, mainly because those who lent without insurance charged less interest [@berger1995].

**It exposes.** Natalya Martynova, Lev Ratnovski and Razvan Vlahu build a model in which a profitable core business makes it possible to take on more debt and bet on side activities at a larger scale. They cite very profitable institutions that took large risks before 2008 [@martynova2019, p. 1-2].

**What decides it.** In the same study by Berger, the relation changed sign in the early 1990s, when the risk and the rules were different. Martynova's model says that the second effect weighs more when the limit on debt is loose. The two readings agree on one point: the question "what does the bank do with its profit?" is worth more than "how much did it make?".
:::

## The measure everyone criticises still pays bonuses
After 2008, international bodies asked for pay adjusted to risk. The Bank for International Settlements went to see what had changed, in an article from September 2026. In large American and European banks, the average weight of ROE among performance measures **rose**, from 12% in 2011 to 2013 to 22% in 2022 to 2024. The weight of economic value added, which deducts the cost of risk, went from 3% to zero. That of risk measures stayed between zero and 2% [@gelos2026, p. 37]. One point more of ROE went with about 4% more pay [@gelos2026, p. 38].

There are 60 firms in the table, counting banks and other financial companies, and association is not cause. The same text finds something that helps: deferring payment for more years appears together with less risk, and the tests around the European rule point the same way. On capping bonuses, the evidence is not conclusive [@gelos2026, p. 32]. **When** people are paid seems to matter as much as **what for**.

In Brazil, profit sharing reaches many more people than the executives. Sérgio Nogueira, in a dissertation at the Federal University of Uberlândia, studied banks between 2001 and 2011 and found a positive relation between the amount shared out and ROA [@nogueira2013, p. 141]. He chose ROA, and not ROE, as the measure. The study cannot separate whether profit sharing improves the bank or whether a bank with more profit shares more, and those who use the result to defend a scheme need to say so.

## When not even a loss touches the bonus
The case of Credit Suisse, absorbed by another Swiss bank in 2023, shows the opposite defect. The problem was no longer a bad measure; it was no measure at all. The Swiss supervisor concluded that variable pay followed what competitors were paying, and that the bank's own result played a secondary role. On paper the scheme took risk into account; in practice it hardly weighed [@finma2023, p. 49]. In one of the years of large losses, the total paid was still above 2 billion Swiss francs [@finma2023, p. 50]. The bank met its capital requirements, and that did not prevent the crisis of confidence [@finma2023, p. 7].

Put the three cases side by side. At HBOS, the ROE target worked and pushed towards risk. At SVB, the bonus stayed tied to ROE while risk limits were being breached. At Credit Suisse, the talk was of paying for performance and the money went out regardless. Changing the metric solves the first, helps in the second and does not touch the third. What was missing there was someone to say no.

## Raising expensive money on other people's guarantee
A guarantee fund changes the price of money, and Brazil has a recent case. In November 2025, the central bank put into liquidation the institutions of a small group, with 0.57% of the system's assets [@bcb2026mai, p. 9]. The cover estimated for the deposit guarantee fund, FGC, was 40.4 billion reais, in figures from February 2026 [@bcb2026mai, p. 21]. The fund's liquidity fell to 1.2% of eligible deposits, and member institutions brought forward monthly contributions to rebuild it: sixty in March 2026 alone [@bcb2026mai, p. 23]. The report read for this lesson does not attribute a cause to the failure, and neither does the lesson.

The mechanism, though, is known, and the regulator names it: **moral hazard**. A covered depositor looks at the rate and does not ask about the assets. A bank that wants to grow fast offers more and finds money. The price of risk, which should show up in the cost of funding, ends up on the bill of everyone who contributes to the fund.

Brazilian rules went after this in two stages. Resolution CMN 5,114, of 2023, tied the volume of guaranteed funding to equity. Resolution 5,295 began to look at **where** the money is placed, with a "reference asset" that has to cover the guaranteed funding [@bcb2026out, p. 22]. In the impact study, with about two hundred institutions, ten would have to place money in government bonds. The weight of this funding on assets goes from 8% in the group of the largest banks to 27% in that of the smallest [@bcb2026out, p. 23].

Read the last figure fairly. A small bank depends more on the fund because nobody knows it, and the guarantee is what allows it to compete. If the rule squeezes too hard, it protects the fund and hands the market to the large ones. The balance is political, and does not come out of a formula.

## Who pays for cheap funding
The current account without interest is an advantage for the bank and something given up by the customer. The 2017 article by Drechsler, Savov and Schnabl, cited in the first pass, shows American banks widening that gap when rates rise. The people who leave money idle are often those who have little, those who do not know the alternative or those who need the balance tomorrow. An ROE held up by this source moves income from those with less choice to those with shares. That is this lesson's reading, and a fair question for a board: how much of our result depends on the customer not knowing?

Technology is moving this. Sergey Sarkisyan used the arrival of Pix, the Brazilian instant payment system, as an experiment: where it was used more, deposits became more spread out, with gains for smaller banks, which could now offer payments as convenient as those of the large ones. The smaller banks could then pay **less** interest relative to the large ones [@sarkisyan2025, slide 2]. Stephanie Infante, in a dissertation at Insper, found another movement with investment platforms on phones, from 2016: a relative increase in what is called the deposit spread, the distance between the market rate and the one the bank pays, stronger at small and medium-sized banks [@infante2024]. Her abstract also speaks of lower costs for consumers, and the abstract is all we read. Taken together, the two studies contradict the ready-made sentence that "technology increases competition and improves the rate". It changes **what** banks compete on.

## Not every bank exists to maximise ROE
A credit co-operative that returns surpluses to its members or charges them less will have a lower ROE by design. A public bank that finances the harvest in a year of crop failure carries losses that a private one would avoid: in the first half of 2026, Brazil's central bank linked the fall in the profitability of the public segment to rural and personal credit [@bcb2026out, p. 40]. Saying that these banks are "worse" on ROE is applying another institution's objective to them.

The opposite is also abuse. "We have a social mission" does not explain losses from poor credit analysis. One criterion separates the two: did the institution declare **beforehand** how much it was willing to give up, for whom and within what limit? If it did, the lower ROE is the price of a choice. If the mission appears only after the loss, it is an excuse.

## The same ROE, read by those who were not in the room
Two years after Samuel's sheet, the co-operative bought shares in Banco Alameda. Now it is on the outside, with thousands of other people, waiting for the year's result. On the inside, the day before, four people argue about one sentence. The company is fictional, and the numbers are invented, in millions.

Profit was 19, and average equity 118. ROE comes to **16.1%**. Last year it was 17.5%, and the directors had spoken of 18%. Inside the profit there are 4 that came from selling a building. Without them, 15 over 118 gives **12.7%**. (The sum ignores tax on the sale.) On top of that, the replacement of the accounts system is nine months late.

Valdir, the finance director, brings the text ready: "Resilient ROE of 16.1%, in a year of strong investment in technology". Each word can be defended.

| Who | What they want | What they fear |
|---|---|---|
| Valdir | To get through the day without a shock | That 12.7% becomes the only headline |
| Renata, who talks to investors | To be believed next quarter | Having to explain in May what she did not say in February |
| Iara, the principal, who owns the replacement schedule | That the delay appears as it is, and not as the team's fault | That "strong investment in technology" becomes the name of the delay |
| Helena, a board member of the co-operative, on the outside | To know whether the members' savings are well kept | Finding out late |

### Each reader looks for something else on the same page
| Who reads | The question | Where they look |
|---|---|---|
| Whoever controls | Am I still in charge, and do I get a dividend? | Profit, equity, distribution policy |
| Whoever holds a little for a long time | Does the business alone earn more than it costs? | The result without what will not be repeated, five years side by side |
| Whoever buys and sells within weeks | Did it come above or below what was expected? | The quarter's number, against the forecast |
| Whoever lent to the bank | Will I be paid? | Capital, arrears, cash available |
| Whoever works there | What does this mean for us? | The sentence about "efficiency" |

The table is this lesson's. It has a consequence for whoever writes: **there is no such person as "the investor"**. Valdir's text was made for the third row. Helena is in the second, and she will find the 4 million in the explanatory note, at 11 pm, alone. From then on she reads all the rest with suspicion.

### The rule asks for more than the sentence gives
Brazilian texts read on 30 December 2026. Deciding what is mandatory in each case belongs to the legal and investor relations teams.

- Information must be true, complete and consistent, may not mislead, and has to be written in clear language. It reaches the whole market at the same time [@cvm80, art. 15 to 17]. Telling a friendly fund about the 12.7% by phone is forbidden, however kind it may seem.
- Whoever uses a measure of their own, such as an "adjusted profit", shows the value, reconciles it with the audited statements and explains why it helps [@cvm80, Annex C, item 2.5]. [aula:saas] shows how such a measure misleads.
- Whoever published a projection later compares what was forecast with what happened and gives the reasons for the difference [@cvm80, Annex C, item 3.2]. The 18% comes back, whether Valdir likes it or not.
- Risks are described without generic statements [@cvm80, Annex C, item 4.1 and note 70]. "We may suffer delays in projects" is generic. "The replacement of the accounts system is nine months late" is a risk.
- A fact that could change the decision to buy or sell is announced at once. If disclosure would endanger a legitimate interest of the company, there is a way to keep the secret for a time [@lei6404, art. 157, § 4 and 5].

### Why honest people write "resilient"
John Graham, Campbell Harvey and Shiva Rajgopal heard 401 finance executives. For the sake of smooth earnings, 78% would give up economic value. And 55% would avoid starting a very good project if it made them miss the quarter's target [@graham2005]. These are answers to a questionnaire in the United States, from twenty years ago. They help us to read Valdir without bad faith: he fears a reaction he has already seen.

On the other side, some try to hear the lie in the voice. David Larcker and Anastasia Zakolyukina trained models on the words used in conversations with analysts, separating the companies that later had to correct their accounts. The models did 6% to 16% better than a random guess. In the speech linked to problems there was more extreme positive emotion and more reference to what "everybody knows" [@larcker2012]. We read the abstract. **The gain is far too small to accuse anyone over an adjective.** It serves the other way round: before publishing, count the adjectives in your own text and put a number in place of each one.

### What Iara takes into the room
| Path | In favour | What you pay |
|---|---|---|
| Leave Valdir's sentence | Nothing changes today | In May the delay shows up in the costs, and two pieces of bad news arrive together |
| Publish both numbers and the delay, with cause, cost and date | A reader such as Helena can do the sum | The share may fall on the day, and Iara becomes a topic |
| Put it all in note 27 | It is true, and it is there | A hidden truth costs almost as much as an omission, once someone finds it |

Iara does not decide what is published. She can bring three lines nobody else has: what is late, how much it costs next year (3 million) and which sign, in June, will tell whether the new date holds. She asks for one thing in return: that the sentence not say "investment" where the fact is "delay". The rule from [aula:doisdesenhos] applies: the short sheet carries no statement that does not exist in the source document. The 4 million, in turn, is the case in [aula:join] with the sign reversed: a total that pleases is the one people check least.

The text that goes out: *"Profit of 19 million, of which 4 from the sale of a property. ROE of 16.1%; without the sale, 12.7%. We had projected 18%. The difference comes from a lower margin and from the nine-month delay in replacing the accounts system, which will cost a further 3 million next year. In June we will report whether the new date still holds."*

The share fell 6% that day. In May there was no second piece of news. The case is invented, and it does not always end this way: there are years in which candour costs and nobody gives it back.

**One step up.** A principal knows that "technology risk" in the public report is a paragraph of hers, and writes it before someone writes it for her. A director looks at last year's 18% and at who promised it. A number said in public becomes an internal target the next day, with the effects shown in the part on HBOS. Before the next projection, the question is: are we ready to come back here and explain the miss?

## Six ways to raise ROE without improving anything
A list for those who read other people's reports, or their own:

1. Pay out equity or buy back shares. Profit falls a little; the denominator falls a lot.
2. Sell a building and book the gain. Look for "non-recurring items".
3. Reduce the provision for losses. Today's profit goes up; the loss comes later. The topic is in [aula:perdaesperada].
4. Swap a low-risk asset for a high-risk one with the same weight in the rule.
5. Write off the goodwill from a bad purchase. The loss stains one year and improves all those that follow, because equity has shrunk.
6. Cut what is only missed later: training, system maintenance, controls.

The fifth item is the most curious. Admitting a large mistake **improves** the future indicator. Those who take over a bank often clean up the balance sheet in the first year, and the ROE of the following years is grateful. The list is this lesson's, put together from the mechanisms discussed above.

# agora
## Exercises, from division to decision
::: exercicio 1. December's new capital
A fictional bank has 200 million of equity from January to November and receives 100 million on 1 December. The year's profit is 30 million. Work out ROE on the average of opening and closing figures and on the average of the twelve months. Which would you put in the report?
:::

::: solucao
On the average of opening and closing: (200 + 300) ÷ 2 = 250, and 30 ÷ 250 = 12.0%. On the monthly average: (11 × 200 + 300) ÷ 12 = 208.3, and 30 ÷ 208.3 = 14.4%. The second describes the year better, because the new money worked for one month. The report should carry the monthly average, say so in a note and warn that next year starts with 300: to repeat 14.4%, profit will have to reach 43.2 million. The sentence about the future is the one the board needs to hear.
:::

::: exercicio 2. The day debt stops helping
A bank earns 5.2% on its assets before interest, after tax. It has 8% equity and pays 4.5% on its debt, also after tax. Work out ROE. Then do it again with a cost of debt of 5.5%. What changed in the role of leverage?
:::

::: solucao
$D/E = 92/8 = 11.5$. In the first case, ROE $= 5.2 + 11.5 \times (5.2 - 4.5) = 13.25\%$. In the second, $5.2 + 11.5 \times (5.2 - 5.5) = 1.75\%$. One point more on the cost of money took 11.5 points off ROE. With the cost at 4.5%, each extra pound of debt helped the owners. At 5.5%, it gets in the way: the same bank without any debt would earn 5.2%. Leverage is neither good nor bad. It enlarges the difference it finds, with whatever sign that difference has.
:::

::: exercicio 3. Take the celebration apart
A bank's ROE went from 12% to 14%. ROA went from 1.0% to 0.9%. Find the two leverages and split the change into effect of ROA, effect of leverage and joint effect. Write the honest headline.
:::

::: solucao
Leverages: 12 ÷ 1.0 = 12 and 14 ÷ 0.9 = 15.56. Effect of ROA: −0.1 × 12 = −1.2. Effect of leverage: 1.0 × 3.56 = +3.56. Joint: −0.1 × 3.56 = −0.36. Total: +2.0. Headline: "We earned less per pound put to work and used more borrowed money; the owners' return rose by two points, and so did their risk". It is still necessary to find out why ROA fell: margin, costs, losses or a change in the mix of assets.
:::

::: exercicio 4. The price of a new deposit
A bank has 600 million in term deposits, at 9%. To raise another 150, it has to pay 9.5% to everyone. The interbank market offers the same 150 at 11%. Which source is cheaper? What changes if the bank can pay 9.5% on new money only?
:::

::: solucao
Today the bank pays 54 million. With 750 at 9.5%, it pays 71.25. The new money costs 17.25 ÷ 150 = 11.5%. The interbank market, at 11%, is cheaper in interest. If only the new money receives 9.5%, the cost falls to 9.5% and the deposit wins.

Two considerations outside the sum. A customer's deposit tends to stay longer than an interbank loan, and that has a value, as [aula:liquidez] shows. And the "new money only" offer punishes the faithful; old customers find out, take their money and come back as new ones. The exclusive 9.5% lasts until the first family conversation.
:::

::: exercicio 5. The fee that changes the cost
A digital account has 2 million customers, an average balance of 300 pounds and no interest. Keeping each account costs 36 pounds a year and brings in 12 pounds in fees. What is the all-in cost of this funding? At what average balance does it break even with a bond at 10%?
:::

::: solucao
The net cost per account is 36 − 12 = 24 pounds. Divided by 300, that is 8.0%. The total balance is 600 million. To match 10%, the average balance would be 24 ÷ 0.10 = 240 pounds. With an average balance of 200, it would cost 12% and the bond would be cheaper.

The hasty conclusion would be to close the accounts with small balances. The sum shows the **average** cost per customer. The cost that disappears when one person leaves is much smaller, because most of the expense is fixed. And there are customers who have 50 pounds today and will be paid their wages there tomorrow. Deciding by balance excludes first those who have less.
:::

## A qualifying case: two banks, one target and a divided board
::: exercicio 6. Alameda's ROE target
The board of Alameda, a fictional bank, is about to vote on an ROE target of 18% and a bonus tied to it. You have ten days to write a two-page opinion. Figures, all invented, in millions:

| | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Net profit | 15 | 17 | 20 |
| Average assets | 1,000 | 1,250 | 1,600 |
| Average equity | 100 | 106 | 114 |
| Credit losses on loans | 3.0% | 2.4% | 1.9% |
| Current accounts in total funding | 56% | 47% | 36% |
| Property loans to builders | 8% of the portfolio | 17% | 29% |

Other facts. Competitors of the same size report 17% to 19%. Management says losses fell "because the new credit model is better". The risk director disagrees, and says that new contracts have not had time to fall behind yet. A shareholder with 30% is asking for the target. The union wants to know whether the target implies job cuts. The regulator has asked, in a letter, how pay takes risk into account.

Deal with these points: (1) what happened to ROE and why; (2) what explains the fall in losses; (3) what the funding is saying; (4) do you recommend the target? On what conditions?
:::

::: solucao One defensible answer, with comments
**(1) ROE.** 15.0%, 16.0% and 17.5%. ROA fell: 1.50%, 1.36% and 1.25%. Leverage rose: 10.0, 11.8 and 14.0. The owners' return improved while the business earned less per pound. Of the 2.5 points gained in two years, ROA took away 2.5 and leverage added 6.1, with a joint effect of −1.0. The 18% requested is half a point away, and the shortest path to it is more leverage.

**(2) Losses.** Both explanations fit the data. A portfolio growing by 25% to 28% a year always has many new contracts, and the denominator grows before the losses. That brings the rate down without anything having improved. The test is to look at each **vintage**: of the contracts made in year 1, how many had fallen behind by the twelfth month, and how that compares with those of year 2 at the same age. Without that figure, "the model is better" is a hypothesis. The concentration in builders, from 8% to 29%, points to risk that has not yet shown itself, and recalls the path of HBOS.

**(3) Funding.** The source without interest loses ground every year. The bank is growing on money that charges the daily rate. The lower ROA may come from there. If rates rise, the margin tightens. The growth is being bought, and the buyer is the balance sheet itself.

**(4) Recommendation.** Do not approve the target as it stands. Propose a set: ROE above a cost of equity estimated as a band and reviewed every year; an ROA that does not fall; limits on leverage and on concentration in builders; losses measured by vintage. A bonus with part deferred for years and open to reduction if the vintages get worse. **Price of the choice:** slower growth and an unhappy shareholder, who may sell. **Review:** in six months, with the vintage data. If they show that the model improved, management's argument gains strength, and the target can come back to the table.

**Another answer also holds up:** approve 18% with a leverage cap of 14 and limited concentration. It forces management to win through ROA, which would have to reach 1.29%. It takes less effort to negotiate with the shareholder and is riskier, because a target with a cap invites people to look for risk where the cap is not looking.

**Weak answer:** compare 17.5% with the competitors' 17% to 19% and conclude that the bank is average.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Decomposition | Says ROE went up | Separates ROA and leverage | Quantifies each effect and links it to the target |
| Losses | Accepts the improvement | Raises the director's doubt | Asks for data by vintage and says what would change the conclusion |
| Funding | Does not mention it | Notes the fall in current accounts | Links the source to ROA and to interest rate risk |
| People | Ignores the union | Mentions job cuts | Shows that the target can be met by cutting what protects the bank |
| Decision | "It depends" | Recommends with a condition | Gives a price, a review and a defensible alternative |

## From the sheet to the microphone
::: exercicio 7. The three questions on the call
You are Iara, and you have been called into the conversation with analysts. Answer, in up to three sentences each: (a) "is the delay the technology area's fault?"; (b) "is the new date guaranteed?"; (c) an analyst writes to you alone: "off the record, will it go past ten months?". Then rewrite without adjectives: "we continue the robust execution of our innovative digital journey".
:::

::: solucao A defensible answer, with comments
**(a)** "We underestimated the number of rules in the old system, and the decision to go ahead with that deadline was the directors'. We have changed how we measure: we now count tested rules, and not finished screens." No name, no area handed over.

**(b)** "No. It is our best estimate, with 60% of the rules tested. In June you will have the number again, and what we will do if it is below 85%."

**(c)** "I do not discuss that separately. What we have to say was published for everyone today." And tell Renata about the message the same day. Answering "no, do not worry" would already be giving information to him alone.

**The sentence.** "We have completed 3 of the 5 stages of replacing the accounts system. The fourth is nine months late."

**Marking criteria (10 points).** Takes responsibility without pointing at a culprit (3). Gives an estimate with what supports it and what would bring it down (3). Declines to give reserved information and tells whoever looks after it (3). Swaps each adjective for a fact (1).
:::

## A research project that fits into one term
**Question.** In Brazil, does a bank's ROE before a period of stress help to predict its fall during the stress, after allowing for leverage?

**Why it is worth doing.** The result of Meiselman and colleagues is for the United States. Brazil has higher rates, funding that follows the daily rate and a strong presence of public banks and co-operatives.

**Data.** The quarterly statements that the central bank publishes by institution, on the IF.data portal. Periods of stress defined before the analysis: for example, 2015 and 2016, 2020 and 2025.

**Method.** For each period, average ROE of the four previous quarters, ROA, leverage, size and type of control. Outcome: change in ROA and increase in provisions during the stress. A regression within each period, with and without leverage. Register the plan before opening the data.

**Threats to validity.** Banks that failed or were bought drop out of the database, and they are the ones that matter most: include them up to the last date. Changes in accounting rules, such as that of 2025 for expected losses, break the series. Few episodes of stress limit the conclusion, however large the number of banks.

**What would make you change your mind.** If the effect disappears when you control for the type of institution, ROE is marking a business model, and not risk.

# lembrar
## What is in dispute
**Should ROE leave the table?** Haldane proposed replacing the ROE target with one for ROA, which covers the whole balance sheet and is not inflated by debt [@haldane2011, p. 13]. The European Central Bank study preferred to keep ROE in the company of other measures and described it as a tool for communicating with the market, more than as a benchmark of performance [@ecb2010, p. 6]. The same study shows the limit of ROA: at investment banks it had been rising since 2003 and did not warn of the crisis either [@ecb2010, p. 19]. HBOS agrees with the second side. No ratio between profit and balance sheet measures the quality of what is inside the balance sheet.

**How much of a bank's profit is skill?** High profit can be good management, market power, risk not yet charged or public protection. The number carries no label. Separating them requires several years, including a bad one.

**Will cheap funding go on existing?** Instant payments and transfers by phone have reduced the work of changing banks. If customers begin to move their balance every week, the source without interest shrinks, and with it a part of ROE. The studies on Pix and on the platforms show different movements, and neither closes the question.

## Three open questions and how to investigate each one
::: aberto How do you pay those who run a bank without rewarding risk?
**Why it is open:** the 2026 survey found evidence in favour of deferral, inconclusive evidence on capping bonuses and almost no use of measures adjusted to risk [@gelos2026, p. 32, 37].
**Method:** compare banks forced to change the payment horizon with banks that already met the rule, before and after.
**Data:** published pay contracts and measures of risk that do not depend on the bank itself.
**Threat:** banks can swap bonus for fixed salary, and risk changes by another route.
**What would change the conclusion:** if the effect exists only where supervision is strong, the merit belongs to supervision.
:::

::: aberto How much is the relationship with depositors worth?
**Why it is open:** two respected teams reach opposite signs for the effect of rates on that value [@drechsler2019; @demarzo2024, p. 3-5].
**Method:** follow, by account and not by bank, how much of the balance leaves at each rise in rates, separating those who have an alternative on their phone.
**Data:** account data with protected identities, with authorisation and a declared purpose.
**Threat:** customers who left before the study began do not appear.
**What would change the conclusion:** if deposits shrink permanently after a rise, the second team's assumption of growth loses strength.
:::

::: aberto Does ROE warn of crises in systems with little competition?
**Why it is open:** those who defend ROE as an alarm say the method suits competitive markets better [@meiselman2023, p. 5].
**Method:** repeat the test in countries with different degrees of concentration, always comparing banks from the same country.
**Data:** public statements and share returns on bad days.
**Threat:** few listed banks in each country.
**What would change the conclusion:** if the signal disappears where concentration is high, the ROE of a large Brazilian bank says less about risk than that of an average American one.
:::

## Take this into Monday
When someone shows you an ROE, ask five questions, in this order:

1. On which equity: average, year-end, with or without goodwill?
2. What changed, ROA or leverage? How much of each?
3. What was the worst of the last ten years?
4. Where does the money come from, what does the **next** pound cost and how much of the cheap source could leave?
5. Who earns a bonus on this number, and when do they receive it?

For those who look after data, each question is a requirement: monthly average balances and not only the closing one, goodwill in its own field, a history that is not rewritten, a dated curve of marginal cost, and the definition of ROE stored next to the number.

**When not to use it.** ROE does not serve to assess a team, a small product or a channel: it requires splitting equity, and the split decides the result before the analysis. It does not serve to compare a co-operative with a commercial bank. And it does not serve to decide where to put anyone's savings: this lesson teaches how to read an indicator, and choosing an investment calls for a qualified person who knows the case.
