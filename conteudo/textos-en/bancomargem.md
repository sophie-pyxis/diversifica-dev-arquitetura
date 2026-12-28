# ideia
## Three words for the margin, and each answers a different question
The first pass took two pence all the way to the bank's result. On the way the word margin appeared, and it tends to cause half of the arguments. There are at least three measures with similar names.

The **spread** is a difference between rates: how much the bank earns per cent, minus how much it pays per cent. **Net interest income** is money: interest received minus interest paid in the year. The **NIM**, net interest margin, is net interest income divided by the assets that earn interest. All three speak of the same activity, and they can only be compared after a sum.

Call $A$ the assets that earn interest, $L$ the debts that pay interest, $r_A$ the rate received and $r_L$ the rate paid.

::: teorema The NIM is the spread plus the value of money that costs no interest
$$ \text{NIM} = (r_A - r_L) + r_L\left(1 - \frac{L}{A}\right) $$
:::

::: demonstracao
Net interest income is $r_A A - r_L L$. Divide by $A$: $\text{NIM} = r_A - r_L \frac{L}{A}$. Add and subtract $r_L$: $\text{NIM} = r_A - r_L + r_L - r_L\frac{L}{A}$. Join the last two terms and the result appears.
:::

The second term is the forgotten part. It measures what the bank earns by funding a slice of its assets with money that pays no interest: shareholders' capital and idle balances in current accounts. At Banco Alameda, fictional, assets are 6,000 and earn 15%; debts are 4,800 and cost 10%. The spread is 5 points. The other term is $10\% \times (1 - 0.8) = 2$ points. The NIM is 7%, as in the first pass.

Now repeat with the higher interest rates of the challenge. The spread falls to 4.4 points. The second term **rises** to 2.2, because money without interest is worth more when rates go up. The NIM ends at 6.6%. The spread fell by 0.6 of a point, and the NIM by 0.4. Anyone who looks only at the spread exaggerates this bank's loss.

The literature calls this second term the **endowment effect**. Shareholders' capital pays no interest, so what it earns falls along with the rate. Something similar happens with deposits: they usually pay less than the market, and that discount shrinks when the rate comes close to zero [@borio2015, p. 6]. It is the algebra of the theorem, with a name and a history.

::: definicao Margin and efficiency, in this lesson
**Margin** is what is left between receiving and paying for money. **Efficiency** is how much the bank spends to make that work. Cost per transaction lives in the second. The result needs both, and a decision about one moves the other. The ratio that puts them in the same fraction is the subject of [aula:eficiencia], and the return on capital that of [aula:roebanco].
:::

## One acronym, two denominators
Even the NIM, which looks standardised, changes from one report to another. The British bank TSB, which returns in the part on what goes wrong, published a NIM of 2.87% for 2018. A footnote says that the margin was divided by average **loans to customers** [@tsb2019]. The Central Bank of Brazil, in its report, uses NIM to speak of the margin **on credit** [@refoutubro2026, p. 40]. This lesson divides by the assets that earn interest, securities included.

::: exemplo The bank that improves in one report and worsens in the other
Fictional numbers. Of Banco Alameda's 6,000, loans are 4,200 and securities 1,800. The margin is 420. Divided by all the assets, it gives 7%. Divided by loans alone, it gives 10%.

The bank sells 600 of securities, uses the money to repay debt, and the margin falls to 400. By the first sum, the NIM **rises**: $400/5{,}400 = 7.4\%$. By the second, it **falls**: $400/4{,}200 = 9.5\%$. Both reports are honest.
:::

The footnote is worth more than the number. Before comparing two NIMs, copy the two definitions onto the same sheet. The first pass asked for this with cost per transaction, and the rule is the same.

## What does a bank produce? Two answers that change the sum
The discussion between Teo and Aiko repeats an old debate in the economics of banking. To measure efficiency, you must say what the bank **produces**. There are two traditions.

The first sees the bank as a **service factory**. It produces payments, withdrawals, opened accounts. Cost per transaction is the natural measure. The second sees the bank as an **intermediary**. It turns some people's money into other people's loans. The product is the balance lent and invested, and deposits come in as raw material.

David Humphrey and colleagues explain the difference when studying payments in Europe. The usual path relates the bank's cost to the **balance** of loans and deposits, assuming that the balance reflects the service provided. They counted transactions, cash machines and branches, and left interest out, in order to see which service costs most [@humphrey2003, p. 2-3].

The choice changes the verdict on the same customer. In the factory, someone who pays many bills and leaves a balance is expensive. In the intermediary, that person is a source of cheap money. Neither view is wrong, and each hides what the other shows. Teo speaks the language of the factory. Aiko speaks that of the intermediary. Lúcia, from finance, acts as translator, and the sheet in the first pass works because it puts both in the same sum.

## Where the margin comes from, according to those who tried to explain it
Why does a bank charge more than it pays? The most cited answer is by Thomas Ho and Anthony Saunders, from 1981, one of this lesson's sources. They see the bank as a dealer standing in the middle: deposits and requests for loans arrive at different times, and the bank carries the risk that rates change in between. The margin pays for that wait [@hosaunders1981].

The idea was tested in Brazil. Fernando Bignotto and Eduardo Rodrigues, in a central bank paper, studied banks between 2001 and 2004 and found three factors that raise the spread: credit risk, interest rate risk and **administrative costs** [@bignotto2006, p. 3]. The third matters to this lesson. It says that operating cost does not vanish at the end of the sum: part of it reaches the borrower. The sample was small for the method used, and the authors say so [@bignotto2006, p. 21].

Lívia Pirtouscheg, in a master's dissertation at the Federal University of Uberlândia, followed the 25 largest banks between 2009 and 2013 and argued that the two explanations need to walk together. The base interest rate sets the floor of the spread, and **competition** the ceiling. Studying one without the other leads to wrong conclusions [@pirtouscheg2014, p. 6, 72]. Tarciso Gouveia da Silva, at the Federal University of Rio de Janeiro, brought a third angle, that of expectations. With 135 banks between 2003 and 2011, he found that the margin responds to the inflation and the interest rates that the market **expects**, and not only to those that have already happened [@silva2012, p. 112-113].

Placed side by side, the three Brazilian studies agree less than they seem to.

| Study | Sample | Default or credit risk |
|---|---|---|
| Bignotto and Rodrigues [@bignotto2006, p. 3] | banks, 2001 to 2004 | more risk, **larger** spread |
| Silva [@silva2012, p. 112] | 135 banks, 2003 to 2011 | provisions help to explain the margin |
| Pirtouscheg [@pirtouscheg2014, p. 72] | 25 banks, 2009 to 2013 | more default, **smaller** spread |

The third result goes against the intuition that good payers pay for bad ones. There are explanations that need nobody to be mistaken, and the ones that follow are this lesson's own. The three measure different things: one looks at the provisions each bank made, another at default among individuals across the country. Silva's margin is the one that was **left over** in the accounts, and Pirtouscheg's starts from the rate **charged** on personal credit. And a frightened bank may turn away the riskiest customers, who would pay more, which lowers the average rate at the very time default is rising.

The practical consequence is humility. If three careful studies, in the same country, differ on the sign of a factor this familiar, a slide that explains the quarter's margin with a single cause deserves questions.

Asli Demirgüç-Kunt and Harry Huizinga, also cited in the first pass, compared banks in 80 countries. Margins and profits varied with the bank's features, with the economy, with taxes and with each place's rules [@demirguc1999]. For that reason, comparing your bank's NIM with that of a foreign bank hardly ever says anything about the management of either.

There are four main candidates for the same difference: risk, cost, market power and expectation. A technology project moves one of them directly. Keep this in mind for the day someone promises that the new platform "improves the margin".

## How much of Brazilian interest is operating cost
The central bank publishes the inside of the sum. The **ICC**, an indicator of the cost of credit, measures how much the country's outstanding loans cost on average. In 2025, it was 20.93% a year. The breakdown is in the May 2026 edition of the Financial Stability Report [@refmaio2026, p. 62].

| Part of the cost of credit in 2025 | Percentage points | Share of the total |
|---|---|---|
| Cost of raising the money | 8.32 | 40% |
| Default | 4.61 | 22% |
| Administrative expenses | 2.89 | 14% |
| Taxes and guarantee fund | 2.59 | 12% |
| Financial margin of the ICC | 2.52 | 12% |

Notice the name in the last row. The "financial margin of the ICC" is what is left for the bank **after** everything, including default and expenses. It is something else, smaller than Banco Alameda's net interest income, which comes **before** those items. The same word, on the same subject, on two different steps of the ladder.

Do the sum that Teo's project invites. If all the system's administrative expenses fell by 17% and the whole saving went to borrowers, the average cost would fall by about half a point: from 20.93% to 20.45%. That is real money on a national scale. Compare it with what the other parts did by themselves in one year: from 2024 to 2025, default added 0.45 of a point, and funding 0.79. An enormous and unlikely cut across every bank would be wiped out by an ordinary year in the rest of the sum. The arithmetic is this lesson's own and assumes that everything else stands still. The same table, seen from the side of raising money, is in [aula:roebanco].

```svg alt="Five bars with the parts of the cost of credit: raising money 8.32, default 4.61, operating 2.89, taxes 2.59 and what is left 2.52" legenda="Compare the lengths, in percentage points a year. The dashed stretch is the effect of cutting 17% of all administrative expenses in the system. Data from the central bank; the dashed stretch is this lesson's arithmetic."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">average cost of credit in 2025: 20.93%</text><text x="150" y="65" font-size="15" text-anchor="end" fill="#e6edf3">raising the money</text><rect x="160" y="44" width="175" height="30" rx="4" fill="#6aaeff"/><text x="342.72" y="65" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">8.32</text><text x="150" y="107" font-size="15" text-anchor="end" fill="#e6edf3">default</text><rect x="160" y="86" width="97" height="30" rx="4" fill="#fb8b8b"/><text x="264.81" y="107" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4.61</text><text x="150" y="149" font-size="15" text-anchor="end" fill="#e6edf3">operating costs</text><rect x="160" y="128" width="61" height="30" rx="4" fill="#facc15"/><text x="228.69" y="149" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2.89</text><text x="150" y="191" font-size="15" text-anchor="end" fill="#e6edf3">taxes and fund</text><rect x="160" y="170" width="54" height="30" rx="4" fill="#94a3b8"/><text x="222.39" y="191" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2.59</text><text x="150" y="233" font-size="15" text-anchor="end" fill="#e6edf3">left for the bank</text><rect x="160" y="212" width="53" height="30" rx="4" fill="#34d399"/><text x="220.92000000000002" y="233" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2.52</text><rect x="211" y="128" width="10" height="30" fill="#0f1419" stroke="#facc15" stroke-width="2" stroke-dasharray="3 3"/><text x="200" y="274" font-size="15" text-anchor="middle" fill="#facc15">dashed: what 17% less would remove</text></svg>
```

## The country's average hides two worlds
The same report separates **free** credit, where the bank negotiates the rate, from **directed** credit, with government rules, such as part of housing and farming. The 2025 numbers are very different [@refmaio2026, p. 64].

| In percentage points | Free | Directed |
|---|---|---|
| Administrative expenses | 4.33 | 0.86 |
| Financial margin of the ICC | 3.89 | 0.27 |
| Total cost of credit | 29.30 | 9.59 |

Operating one unit of free credit costs five times as much. Loans that are smaller, shorter and more numerous ask for more work per unit lent. A bank that changes its mix, moving from directed to free, sees its margin **and** its cost rise without anyone having changed the efficiency of anything.

There is also a warning about method, rare and welcome. The report says that the last line of the breakdown joins the shareholders' return and "other unmapped factors", with errors and omissions in the estimates [@refmaio2026, p. 66]. Whatever is left over from a sum inherits the errors of every part. This holds for the country, and it holds for your project's result, which is usually a remainder too.

## The fixed cost that protects the margin
One is left with the impression that margin belongs to the treasury and cost to technology. A much discussed study connects the two.

Itamar Drechsler, Alexi Savov and Philipp Schnabl noticed something odd in US banks. Since 1955, short-term rates have moved from 0% to 16%. The system's NIM stayed between 2.2% and 3.8% [@drechsler2021, p. 1093]. Banks lend for long periods and borrow for short ones, so they should suffer at every rise. They do not suffer so much because many depositors accept low pay even when rates go up.

That tolerance has a price. The bank buys it with branches, an app, service and technology, a spend of 2% to 3% of assets that changes little from year to year [@drechsler2021, p. 1094]. Read that again with an architect's eyes: **the cost of operating well is what keeps deposits cheap**, and cheap deposits are part of the margin. A cut that makes the service worse may save pence in operations and lose points in funding.

The result is from the United States, with its own deposits and competition. In Brazil, the recent cycle was different. The base rate began to rise again in the second half of 2024, and the credit margin has gradually shrunk since then. The central bank gives two reasons: most funding follows the rate of the day, and its term is shorter than that of credit [@refmaio2026, p. 34]. It is the Banco Alameda of the challenge, on the scale of a country. How much of Brazilian deposits still behaves like American ones is an open question, and it returns at the end of the lesson.

# imagine
## What the pasty teaches and where it misleads
**Where it works.** The profit on each pasty is a thin slice, so a penny more or less changes the slice a great deal. That is why 17% of the cost became 30% of the result.

**Where it misleads.** The stall owner pays for napkins one by one. If she uses fewer, she pays less that same day. At a bank, much of the cost of a transaction is contracts, teams and machines already paid for. Using less does not return the money. Someone has to end the contract, and that is another decision, with a date and a name.

**What it hides.** The stall's customer comes for the pasty. Many of the bank's customers come for an account that works, and leave in it money that the bank uses to lend. Measuring the transaction alone is like measuring only the napkin. Nor does the stall show the competitor on the corner: if she saves the same two pence and lowers her price, the owner lowers hers as well, and the saving goes to whoever eats.

# preveja
## The rule that turns 17% into 30%
The lesson's first question has a general form, useful in any budget meeting. If only the cost $C$ changes, and the result today is $\pi$, then

$$ \frac{\Delta \pi}{\pi} = -\frac{C}{\pi}\cdot\frac{\Delta C}{C} $$

The fraction $C/\pi$ is the amplifier. At Banco Alameda, $180/100 = 1.8$. A fall of 16.7% in cost times 1.8 gives 30%. The **smaller** the result, the larger the amplifier, and that leads to two opposite readings of the same number. For those defending the project, "30% more result". For those who know the balance sheet, "this bank earns little, and anything shakes it".

The amplifier takes no sides. If the operating cost rises by 16.7%, the result falls by 30%. A project presented with only the first sentence leaves out half of the sum.

## Four predictions that tend to fail
**"If volume halves, cost halves."** Mark Anderson, Rajiv Banker and Surya Janakiraman examined 7,629 companies over 20 years. When sales rose by 1%, selling and administrative expenses rose by 0.55%. When sales **fell** by 1%, expenses fell by 0.35% [@anderson2003]. Cost climbs more readily than it comes down. The explanation tested is that someone **decides** what to keep: letting a team go or ending a contract costs money, and managers wait to see whether the fall lasts. The companies were not banks, and we read the abstract. The direction of the effect is reason enough to distrust any plan in which cost follows volume on the way down.

**"More technology, more profit."** Elena Beccalli gathered 737 banks from five European countries, between 1993 and 2000. She found little relationship between total investment in technology and profitability or efficiency [@beccalli2006, p. 20]. The part on what goes wrong discusses why.

**"Higher interest rates help banks."** They help some. Claudio Borio, Leonardo Gambacorta and Boris Hofmann, with 109 international banks between 1995 and 2012, found a positive relationship between rates and profitability, stronger when rates are very low [@borio2015, p. 1]. The balance joins opposing forces: higher rates raised the margin, and they also raised provisions and lowered other income. In that sample, the first force won [@borio2015, p. 4]. The Banco Alameda of the challenge loses with the rise. The two are compatible: the average of all banks does not say how your bank's debts are repriced.

**"Fewer branches, less spending on people."** Rômulo Rondini, in a master's dissertation at FECAP, examined Brazilian banks while the branch network shrank by about 14% in twelve years. Fewer branches came with lower administrative expenses. Staff expenses did not change in any detectable way. The author suggests that the money may have gone on hiring more specialised people, in technology and the back office [@rondini2024]. The suggestion is his hypothesis, and not a measurement. One line of the budget fell, and its neighbour, which everybody expected to fall with it, stayed where it was.

All four have the same shape. Someone observes a relationship at one point in the chain and assumes it runs the whole length. The work of this lesson is to walk along the links.

# rodar
## Four gates between the penny and the result
Teo came to the meeting with two pence and left with 30 million. The path between one number and the other has four gates. Each may let everything through, a part or nothing.

1. **Does the cost exist, and does it belong to this transaction?** Twelve pence is an average. It includes the part that grows with use and a slice of what the bank would pay anyway.
2. **Does the money really leave the books?** Fewer server hours only become a saving if the contract is reduced. Fewer working hours only become a saving if someone is not hired, or if people move on to something the bank would pay to have.
3. **Do volume and service stay the same?** A cheaper and slower platform drives people away. A better one attracts more use, and the total bill may rise while the unit cost falls.
4. **Who keeps the saving?** The bank, if competitors do not follow. The customer, if competition forces it.

```svg alt="Four centred bars that shrink: 30, 20, 12 and 8 million" legenda="From top to bottom, the same saving after each question. The last bar is what enters the first year's result."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#e6edf3">promised</text><rect x="50" y="34" width="300" height="26" rx="5" fill="#6aaeff"/><text x="200" y="53" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">30</text><text x="200" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">contracts that can end</text><rect x="100" y="92" width="200" height="26" rx="5" fill="#c084fc"/><text x="200" y="111" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">20</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">ending this year</text><rect x="140" y="150" width="120" height="26" rx="5" fill="#facc15"/><text x="200" y="169" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">12</text><text x="200" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">less the new cost</text><rect x="160" y="208" width="80" height="26" rx="5" fill="#34d399"/><text x="200" y="227" font-size="17" text-anchor="middle" fill="#14181d" font-weight="700">8</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="4s" repeatCount="indefinite" path="M60 47L104 105L144 163L164 221"/></circle><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">millions a year; fictional numbers</text></svg>
```

::: exemplo The 30 million after the gates
Fictional numbers. Of the 30 million, 12 are contracts that expire this year and will be ended. Another 8 are contracts with two more years to run. The remaining 10 are hours of a team that stays on the payroll.

In the first year, 12 million leaves the books. In the third, 20. The other 10 only turns into money if the freed team does work the bank was going to hire for. The new platform also costs 4 million a year that was left out of the 10 pence.

The first year yields $12 - 4 = 8$ million, and not 30. The result goes from 100 to 108. The project may still be good. What changes is the promise.
:::

The difference between 30 and 8 is nobody's bad faith. Teo divided the bill by the volume, as the definition of unit cost requires, a subject treated in [aula:custotransacao]. The error lies in using the **average** cost to predict what happens when something changes. For that you need the cost that **would cease to exist**, and that list can only be made contract by contract.

## Saving and margin on the same sheet
Aiko asked for both things on the same page. The program makes the page. The rows say how much of the promised saving really leaves the books. The columns say how much the NIM changes, in percentage points. Each number is the year's result, in millions, from the same data as the first pass.

```python rodar
MARGIN, FEES, OTHER, OPERATION = 420, 130, 270, 180
ASSETS = 6000


def result(leaves_the_books, nim_change):
    saving = 30 * leaves_the_books
    margin = MARGIN + ASSETS * nim_change / 100
    return margin + FEES - OTHER - (OPERATION - saving)


changes = (-0.6, -0.3, 0, 0.3)
print("the NIM moves".ljust(18), *(f"{x:6.1f}" for x in changes))
for share in (1.0, 0.6, 0.3):
    row = [result(share, x) for x in changes]
    numbers = " ".join(f"{v:6.0f}" for v in row)
    print(f"{share:.0%} of the saving".ljust(18), numbers)
```

Read the zero column first: with the whole saving, 130; with 30% of it, 109. Then read the first row: if the NIM falls by 0.6 of a point, the result is 94, **less** than the 100 from before the project. The project worked in full, and the year got worse.

The point at which one cancels the other comes from a division. The saving of 30 is equivalent to $30/6{,}000 = 0.5$ of a point of NIM. This is the yardstick the meeting lacked. "The project is worth half a point of margin" tells the directors, in their own language, the size of what is at stake.

::: limite What the table assumes
Rows and columns are treated as independent. We have seen that they are not: worse service may make funding dearer. The table also ignores credit losses, taxes and capital. The effect of capital is in [aula:capitalarq].
:::

## Which way the volume pulled
The following year, the operating bill went from 180 to 210 million. Bento wants to know why. There are two possible causes, the price of each transaction and how many there are, and an equality separates them.

$$ c_1Q_1 - c_0Q_0 = \underbrace{(c_1-c_0)\,Q_0}_{\text{cost effect}} + \underbrace{c_0\,(Q_1-Q_0)}_{\text{volume effect}} + \underbrace{(c_1-c_0)(Q_1-Q_0)}_{\text{both together}} $$

To check it, open the brackets on the right: only the terms on the left remain.

::: exemplo Two years with the same total and opposite stories
**Year A.** Volume stays at 1.5 billion and unit cost goes from 12 to 14 pence. Cost effect: $0.02 \times 1{,}500 = 30$ million. Volume effect: zero. The operation got worse.

**Year B.** Unit cost falls from 12 to 10.5 pence and volume rises to 2 billion. Cost effect: $-0.015 \times 1{,}500 = -22.5$. Volume effect: $0.12 \times 500 = 60$. Both together: $-0.015 \times 500 = -7.5$. Total: 30 million. The operation got better and more used.

Both years show "210 million, up 30" in the budget. The first asks for a repair. The second asks a question about income: did the new use bring customers, balances or fees?
:::

The treasury uses the same equality for the margin, with rate in place of cost and balance in place of volume. Placing the two breakdowns side by side avoids a common confusion, that of celebrating a larger margin that came from lending more, and not from lending better.

The third term is often pushed into one of the other two without notice. Choosing which is a decision, and it changes the name of the person who gets the praise. Show it separately or say where you put it.

## What Bento does with the page
Bento still does not know whether rates will rise. The page changes the question he asks. Before: "is two pence a lot?". After: "if the margin falls by half a point, what will already have left the books?".

The answer depends on the order. If the 12 million in contracts is ended in the first half, the bank reaches the second with some room. If Teo's team starts with the part that only pays in the third year, there will be no room when the margin moves. The technical project is the same. The sequence is a financial decision, and the person who designs the architecture is the one who knows the dependencies that allow it or prevent it.

The case closes with a three-line agreement, which the team repeats every month:

- how much has left the books so far, with the number of the contract ended;
- how much is still to leave, with a date and a responsible person;
- how much the margin moved in the same period, and why.

The third line is not Teo's, and it is there so that nobody credits the project with a gain, or a loss, that came from interest rates.

# linhas
## The interest line hides two speeds
The first pass treated interest received and interest paid as two numbers. Inside, each is a pile of contracts that are repriced on different dates. A home loan may keep its rate for years. A deposit that follows the base rate changes the next day.

Call **beta** the fraction of a change in interest rates that reaches each side within a period. If the base rate rises by 1 point and assets start to earn 0.4 of a point more, the beta of the assets is 0.4. The change in the margin is

$$ \Delta M = (\beta_A A - \beta_L L)\,\Delta r $$

In the challenge of the first pass, $\beta_A = 0.4$ and $\beta_L = 1$. With $A = 6{,}000$, $L = 4{,}800$ and $\Delta r = 1\%$, the sum gives $24 - 48 = -24$ million, as you found.

::: teorema When the margin does not feel interest rates
$\Delta M = 0$ for any $\Delta r$ if, and only if, $\beta_A / \beta_L = L / A$ (with $\beta_L$ and $A$ positive).
:::

::: demonstracao
$\Delta M$ is the product of $(\beta_A A - \beta_L L)$ and $\Delta r$. It is zero for every $\Delta r$ exactly when the first factor is zero, that is, $\beta_A A = \beta_L L$. Divide both sides by $\beta_L A$.
:::

At Banco Alameda, $L/A = 0.8$. To feel nothing, the assets would have to pass on 80% of what the debts pass on. They pass on 40%, and so the bank loses when rates rise and **gains when they fall**. The same bank, the same team, two different years.

In the US data, the two average betas are almost equal: 0.345 for what banks pay and 0.351 for what they receive [@drechsler2021, p. 1095]. Nobody planned that equality in a technology meeting. But it depends on the depositor staying, and the depositor stays because of the service.

The size of what this equality prevents can be seen. US banks' assets took 3.7 years on average to be repriced, and their debts 0.3 of a year. If deposits paid the market rate, a rise of 1 point would take 3.4 points off the margin, added up over the following years, and the market value of the banks would fall by 34%. The fall observed was 4.2% [@drechsler2021, p. 1093]. What separates the two numbers is the depositor who does not leave.

What architecture gives the treasury is the possibility of **knowing** these betas. This requires, for each contract, the date on which the rate changes, the index that moves it, the balance and the chance that the customer leaves early. Banks where those four pieces of data live in different systems work out the risk to the margin with averages, and discover the true beta in the year it hurts.

## Does the app keep the customer or open the door?
The argument above has a pleasant consequence for those who build systems: good service keeps deposits cheap. There is evidence to the contrary, and it deserves the same space.

Moving money to another bank once cost a trip to the branch. Today it costs a tap. Modi and colleagues cite a 2024 paper by Koont, Santos and Zingales for this finding: when the US base rate rises, the banks with **stronger** online operations lose more deposits and come to pay more for funding [@modi2026, p. 6-7]. We read the description given by Modi and colleagues, and not the original study.

The two ideas fit in the same equation. Digital service may lower the cost of operating and, at the same time, **raise** $\beta_L$, the fraction of interest rates that reaches the depositor. The first effect shows on Teo's dashboard. The second shows on Aiko's, and only when rates rise.

::: exemplo When the beta wipes out the saving
Fictional numbers. The platform saves 30 million a year. The ease of moving money takes $\beta_L$ from 0.5 to 0.7. With debts of 4,800, a rise of 1 point in interest rates costs $4{,}800 \times 0.2 \times 1\% = 9.6$ million more than it would have before. A rise of 3 points costs 28.8 and consumes almost the whole saving. If rates fall by 3 points, the same beta gives 28.8 back.
:::

The example is no argument against the app. A bank that does not offer one loses the customer in another way. It shows that the platform changes the bank's **sensitivity** to interest rates, and that this change should be on the approval sheet, signed by the treasury.

## The cost of 12 pence is an average, and an average answers one question only
Twelve pence answers "how much did each of last year's transactions cost, on average?". It does not answer "how much will the next one cost?" or "how much do I save by doing fewer?". Split the bill in two: $F$, which does not change with volume within a period, and $v$, which does.

$$ c(Q) = \frac{F}{Q} + v $$

::: exemplo The same operation, three answers
Suppose that, of the 180 million, 135 is fixed and 45 varies with volume, 3 pence per transaction. Invented numbers.

- **Average cost today:** $135/1{,}500 + 0.03 = 0.12$.
- **Cost of one more transaction:** 3 pence, as long as it fits the capacity.
- **Saving if 10% of transactions move elsewhere:** $150 \times 0.03 = 4.5$ million, and not $150 \times 0.12 = 18$.

And the average cost of those that stayed **rises**, to $135/1{,}350 + 0.03 = 0.13$.
:::

The last line explains a familiar spiral. One department charges the others the average cost. One of them leaves, because it finds it dear. The average cost of those who stayed rises. The next to leave has a better argument. In the end, the platform is closed for being expensive, and it only became expensive because it was being abandoned. The whole bank's bill hardly moved along the way.

Costs that resist the fall, seen in the part on predictions, make the spiral worse. Take that study's coefficients as an order of magnitude, since it does not deal with banks. A plan assumes that 10% less use brings 10% less cost: 18 million. With the resistance measured, 3.5% would come, or 6.3 million. The average cost, instead of staying at 12 pence, would go to $173.7/1{,}350 = 12.9$. Anyone reading the dashboard sees a team that got worse, and the team did nothing different.

The practical rule: use the average to monitor and compare over time. Use the cost that ceases to exist to decide whether to migrate, switch off or outsource. In [aula:unitario] and [aula:margemunit] the same separation appears in other businesses.

## A loss-making transaction may pay for the bank
There is a deeper reason not to judge the transaction alone. A customer who pays bills through the app leaves a balance in the account. That balance funds loans, and costs almost no interest.

::: exemplo Seen from close up and from far away
A small fictional company makes 120 transactions a year. At 12 pence, it costs 14.40. It pays no fee. For the payments team, it is a loss.

It keeps an average of 2,000 idle. If the bank can invest money at 15%, that balance is worth up to 300 a year. Part of it is lost to compulsory deposits at the central bank, liquidity and account costs. Suppose half is left: 150. The company brings in 150 and costs 14.40.

Now the payments team proposes charging 5 pence per transaction to "cover part of the cost". It would earn 6 per customer. If 1 in every 20 customers leaves, the bank loses $150/20 = 7.50$ per customer in the base. The fee that improves the department makes the bank worse.
:::

```svg alt="Two boxes: the top one shows the transaction losing 14.40; the bottom one shows the customer gaining 135.60" legenda="The top box is the payments team's sum. The bottom one adds the balance the account brings. Fictional numbers from the example."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="372" height="96" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="30" y="40" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">close view: the transaction</text><text x="30" y="68" font-size="15" text-anchor="start" fill="#e6edf3">fee: 0</text><text x="30" y="92" font-size="15" text-anchor="start" fill="#e6edf3">cost: 14.40 a year</text><text x="370" y="82" font-size="20" text-anchor="end" fill="#fb8b8b" font-weight="700">−14.40</text><rect x="14" y="128" width="372" height="122" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="30" y="154" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">wide view: the customer</text><text x="30" y="182" font-size="15" text-anchor="start" fill="#e6edf3">idle balance: earns 150</text><text x="30" y="206" font-size="15" text-anchor="start" fill="#e6edf3">transactions: cost 14.40</text><text x="30" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">per year</text><text x="370" y="208" font-size="20" text-anchor="end" fill="#34d399" font-weight="700">+135.60</text><path d="M200 110V120" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 128l-6 -9h12z" fill="#94a3b8"/><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">the same company, in the same year</text></svg>
```

What joins the two views is the **transfer price**: the rate the treasury pays, internally, to the department that brings deposits, and charges the one that lends. Without it, the whole margin appears with those who lend, and those who keep the account working look like nothing but cost.

The instrument is old and often badly made. Joel Grant, of the Australian regulator, analysed answers from 38 large banks in nine countries after the crisis. Many practices were deficient: banks with no written policy, with a single average rate for every term, and some that **attributed no liquidity cost to assets** [@grant2011]. Liquidity itself belongs to [aula:liquidez].

For architecture, there is a concrete consequence. The system that works out cost per transaction and the one that works out margin per customer need the same customer key and the same month. If they lack them, each department defends its own number, and both are right.

## The peak day decides the cost of the year
Why is the fixed cost of a payments operation so high? Because it is built for the worst minute, and pays for it all year.

One and a half billion transactions a year are about 48 a second, on average. Nobody pays bills on average. On the fifth working day, near midday, volume may be many times higher. Call $\kappa$ the ratio between peak and average, and $h$ the cost of keeping, for a year, capacity for one transaction per second. The capacity cost per transaction is

$$ \frac{h \cdot \kappa \cdot \bar{q}}{\bar{q} \cdot T} = \frac{h\,\kappa}{T} $$

where $\bar{q}$ is the average per second and $T$ the number of seconds in the year. Volume **disappears** from the sum. If the peak grows in the same proportion as the average, more volume does not dilute this cost. What lowers it is reducing $\kappa$, the spikiness of demand, or paying for capacity by use.

These are architecture decisions with names: scheduling what need not happen at once, spreading out batch closings, separating enquiries from payments, hiring capacity that grows and shrinks. Each has a cost on the other side. Capacity by use is dearer per hour, and only pays if the peak is short. Delaying a payment that the customer expects at once touches the service, the third gate.

## A saving has a date, and the date is worth money
A project worth 30 million a year looks the same whether it starts in January or two years later. Bring the values to today, at 15% a year, an invented number, over a five-year horizon.

| First year with the saving | Today's value of the five years |
|---|---|
| Year 1 | 101 million |
| Year 2 | 74 million |
| Year 3 | 52 million |

Each year of delay cost about a quarter of the initial value. On large platforms, delay is the common case. This favours delivering in parts: a piece that yields 8 million in the first year may be worth more than the complete project two years later. It also favours an awkward question about the chosen path: what part of the saving only appears when **everything** is ready? The larger that part, the more the project resembles a single bet.

## How much uncertainty fits into two pence
Unit cost looks exact because it comes from a division. Both inputs carry error. The volume depends on what was counted. The cost depends on how the shared bill was split: what part of security, the network and the on-call team belongs to payments?

Suppose each unit cost has an uncertainty of 1 penny up or down, and that the errors before and after are independent. The uncertainty of the **difference** joins the two:

$$ \sigma_{\Delta} = \sqrt{\sigma_0^2 + \sigma_1^2} = \sqrt{1^2 + 1^2} \approx 1.4 \text{ pence} $$

The saving is 2 pence, give or take 1.4. In money, 30 million, give or take 21. The sentence "we saved 30" becomes "we saved something between 9 and 51, and probably close to 30".

There is a remedy, and it is one of method. If the splitting rule is **the same** before and after, the errors stop being independent: whoever split too much split too much in both years, and the difference cancels much of the error. Keeping the old rule for one more year, even knowing it is imperfect, gives a better comparison than switching to a new and correct rule halfway through the project. Improve the rule later, and rework both years with it.

The second remedy is not to depend on the split. The list of ended contracts has almost no error. It is the same answer as always, now for another reason.

## Cheaper may turn into more use
The second gate deals with the cost that does not leave. This part deals with the cost that **comes back**. When an operation becomes cheaper or more convenient, it is used more. If unit cost falls 17% and volume rises 20%, the total hardly changes: $0.833 \times 1.20 = 1.00$.

In the Europe of the 1990s, transactions by means other than cash grew 89% while operating cost per unit of assets fell 24% [@humphrey2003, p. 4]. Cheaper and more used walked together. The study does not say which pulled which.

More use is no bad thing. It may be exactly what the bank wants. The problem appears when the saving was promised to the budget and use consumed it. The promise must say at what volume it was made, and what happens to the bill if volume grows 10%, 20% or 50%.

## The law has already decided part of the price
In Brazil, the fourth gate has a railing. The bank does not freely choose what it charges individuals. The rules below were read on 28 December 2026.

- Certain services are **essential** and cannot carry a fee: a debit card, up to four withdrawals a month, up to two monthly transfers between accounts at the same bank, online enquiries, among others. Digital-only accounts have their electronic services free of charge [@cmn3919, art. 2].
- Sending Pix, the instant payment, to transfer or to buy cannot be charged to an individual or a sole trader. Receiving a transfer cannot either [@bcb19, art. 3].
- Companies may be charged for sending and receiving [@bcb19, art. 4].
- A person who chooses service by staff, when electronic means are available, may be charged in certain cases [@bcb19, art. 3, § 1].

The consequence for Teo's sheet is direct. For the individual who uses Pix, "lowering the price" does not exist: the price is already zero. The saving stays with the bank, or reaches the customer by another path, such as interest, limits and quality of service. For the corporate customer, the price exists and competition acts.

The last rule on the list deserves a second look. It lets the cost of the dear channel fall on whoever chooses it. "Choosing" assumes that the other option works for the person. Someone who cannot see the screen well, has no signal or does not trust the app may be recorded as having chosen.

## Who keeps the two pence
The fourth gate has a theory. When cost falls, how much of the gain goes into the price? It depends on how many compete. Take a simple model, in which $n$ equal banks sell the same service, at cost $c$ per unit, and the price falls in a straight line as total quantity grows: $P = a - bQ$.

::: teorema The pass-through grows with the number of competitors
In this model, $\dfrac{dP}{dc} = \dfrac{n}{n+1}$.
:::

::: demonstracao
Bank $i$ chooses $q_i$ to maximise $(a - bQ - c)\,q_i$. Differentiating and setting to zero: $a - bQ - b q_i - c = 0$. As the banks are equal, $q_i = q$ and $Q = nq$. So $a - c = b(n+1)q$, and $q = \dfrac{a-c}{b(n+1)}$.

The price is $P = a - bnq = a - \dfrac{n(a-c)}{n+1} = \dfrac{a + nc}{n+1}$. Its derivative with respect to $c$ is $\dfrac{n}{n+1}$.
:::

| Banks competing | Share of the saving that goes into the price |
|---|---|
| 1 | 50% |
| 2 | 67% |
| 4 | 80% |
| 9 | 90% |

The model assumes that **all** of them save the same pence. If only Banco Alameda saves, it passes on much less, and keeps the advantage until the others catch up. Hence a strategic reading: technology that any bank can buy improves the customer's life and little of the bank's. Technology that is hard to copy does the opposite, for a while.

The model also ignores what makes banks special: switching bank takes work, the price is a package, and information about the customer is worth money. A Brazilian study shows the power of competition on the credit side. Gustavo Joaquim, Bernardus van Doornik and José Renato Ornelas compared cities exposed and not exposed to mergers of large banks. Where competition fell, the spread rose 5.88 percentage points, 16% of the average, and new credit fell about 17% [@joaquim2019, p. 7]. And the cost savings expected from a merger? The authors found little evidence of them in the case studied [@joaquim2019, p. 9].

## The margin also has to discount those who do not pay
Two portfolios have a NIM of 7%. In the first, 1% a year is lost to those who do not pay. In the second, 5%. The **risk-adjusted** margin is 6% in one and 2% in the other. Growth in margin achieved with riskier customers looks like success until the loss arrives.

The central bank describes this movement in the country. In the first half of 2026, the system's credit margin was stable and under pressure, with funding still dear, and the adjusted margin suffered from higher provisions in almost every group of banks [@refoutubro2026, p. 41]. In the same passage, the report records that competition in payments puts pressure on fee income. These are three forces on the result, and none of them is cost per transaction.

The provision calculation is in [aula:perdaesperada]. For Teo's page, the consequence is one more line: beside the NIM, the NIM after losses. Without it, a year of loose credit would make the platform look unnecessary, and a year of losses would make the project look like a failure.

## From the penny to the ratio, without getting lost
A card stops every presentation from reinventing the sum. This is the model filled in with the lesson's case.

| Field | Example |
|---|---|
| Change | New payments platform, from March |
| Transaction | Completed payment; balance enquiries are left out |
| Average cost | From 12 to 10 pence, at the same volume |
| Cost that ceases to exist | 12 million in year 1; 20 in year 3; list of contracts attached |
| New cost | 4 million a year |
| What does not become money | 10 million in hours; destination: fraud team, vacancy approved |
| Equivalent in NIM | 0.13 of a point in year 1, 0.27 in year 3 |
| Possible effect on the service | Risk of slowness in the first week; agreed limit for going back |
| Who gets it | The result in year 1; fee reviewed if two competitors lower theirs |
| Who confirms | Lúcia, finance; Aiko, treasury |

The row **equivalent in NIM** divides the net gain by the assets: $8/6{,}000$ and $16/6{,}000$. It puts the conversation on the directors' scale. The row **what does not become money** is the most honest on the card. Freed hours have value, and the value appears when you say where they go.

# quebre
## The promised saving was 160 million a year
The deliberate error in the first pass was in the denominator. This case, a real one, has a dearer error: counting the saving before counting the path to it.

TSB was born in 2014, split from another British bank, Lloyds, which went on providing its technology services. In 2015, the Spanish bank Sabadell made an offer to buy it. The offer document estimated a technology saving of about **160 million pounds a year**, in the third full year, by moving TSB to Sabadell's own platform [@tsbfca2022, p. 22]. It is Teo's sentence, at real scale: the operation costs X, and on our platform it will cost less.

The migration took place over a weekend in April 2018. Some customers were left without access to their accounts through the app, by telephone and in the branch. The bank only returned to normal on 10 December. By April 2019 there had been 225,492 complaints, close to 4.3% of the customer base, and 32.7 million pounds in direct redress [@tsbfca2022, p. 2-3].

```svg alt="Three rows of bars: promised saving of 160 a year; 417 spent preparing and 330 repairing; the same total split between Lloyds 318, supplier 153 and TSB 276" legenda="All the bars share one scale, in millions of pounds. The bottom two have the same length: the first says where the money went, and the second whose pocket it came from."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3">saving promised, per year</text><rect x="20" y="40" width="72" height="30" rx="4" fill="#34d399"/><text x="100.0" y="61" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">160</text><text x="20" y="104" font-size="15" text-anchor="start" fill="#e6edf3">what the money was spent on, in 2018</text><rect x="20" y="114" width="188" height="30" fill="#6aaeff"/><rect x="208" y="114" width="149" height="30" fill="#fb8b8b"/><text x="113.60000000000001" y="135" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">prepare 417</text><text x="281.90000000000003" y="135" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">repair 330</text><text x="20" y="178" font-size="15" text-anchor="start" fill="#e6edf3">who paid</text><rect x="20" y="188" width="143" height="30" fill="#c084fc"/><rect x="163" y="188" width="69" height="30" fill="#94a3b8"/><rect x="232" y="188" width="124" height="30" fill="#facc15"/><text x="91.55" y="209" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">Lloyds 318</text><text x="197.66" y="209" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">153</text><text x="294.23" y="209" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">TSB 276</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">153: to recover from the supplier</text></svg>
```

The bank itself published the bill for 2018 [@tsb2019]:

| Item in 2018 | Millions of pounds |
|---|---|
| Preparing the migration | 417.3 |
| Compensating customers and putting things right | 125.2 |
| Resources and advisers to repair systems | 122.4 |
| Fraud and operational losses | 49.1 |
| Income lost, mostly waived fees | 33.5 |
| Expected recovery from the supplier, a Sabadell group company | −153.0 |
| Received from Lloyds, linked to the migration | −318.3 |

The four items after the migration add up to 330.2 million. With the preparation, the change consumed 747.5 million in one year. Who paid is another question, and the last two rows answer it. The result depends on whose pocket you look at.

| Whose bill it is | Millions | Years of the promised saving |
|---|---|---|
| Everything the change consumed | 747.5 | 4.7 |
| The Sabadell group, supplier included | 429.2 | 2.7 |
| TSB alone | 276.2 | 1.7 |

The divisions are this lesson's own. They count neither interest nor the time lost, and they assume that the 160 million would have come in full, which nobody can verify. The recovery of 153 million was provisional. Notice what the table teaches: the sentence "the migration cost 276 million" is correct and hides almost two thirds of the spending. When you hear the cost of a project, ask who else paid. The Lloyds payment, which will not be repeated, also distorts that year's efficiency ratio, as [aula:eficiencia] shows.

The 2018 result was a loss of 105.4 million before tax, against a profit of 162.7 the year before. The net interest margin fell from 3.02% to 2.87% in the same year, and about 80 thousand customers switched bank, against 50 thousand the year before. In the same period, 140 thousand opened an account or came from other banks [@tsb2019]. It would be tempting to link the fall in the margin to the migration. The release we read does not allow it. It says that part of the fall in deposits, from 30.5 to 29.1 billion, was **planned**, with less attractive savings prices early in the year, and that current account balances grew. It also estimates that a quarter of the complaints would have come in any case. These are the bank's statements about itself, and they still oblige us to separate what came from the failure from what was already on its way.

::: limite What this case allows us to say
The regulator writes to justify a fine. The bank writes for shareholders, and had an interest in showing that the worst was over. Both agree on the main facts. The case does not prove that changing platform is bad: TSB could use its former owner's systems only until July 2024 [@tsbfca2022, p. 2], and paid to do so. It shows that the four gates exist, and that the third, the service, may cost more than the whole saving.
:::

The lesson for Teo's sheet fits in a new column: **what we lose if it goes wrong, and how we go back**. Without it, the comparison is between a known cost and a dream. Recovery measures are the subject of [aula:riscooper].

## The paradox: banks spend heavily on technology, and profit does not follow
If technology lowers cost, banks that invest more should earn more. Beccalli looked for that relationship in 4,414 observations of European banks in the 1990s and hardly found it. On separating types of spending, she saw opposite signs: technology services hired from outside went with higher profit, and purchases of equipment and programs with lower profit [@beccalli2006, p. 9, 20].

There are at least four explanations, and they call for different reactions.

- **The saving went to the customer.** All invested, all lowered prices. The investment was needed to stay in the game. The author considers this possibility.
- **The gain takes time.** A system takes years to change the way people work. Beccalli tested a short lag, and the result was similar [@beccalli2006, p. 19]. Long periods were outside the test.
- **The measure does not reach it.** Better service, shorter queues and fewer errors do not show in the year's profit.
- **The money was badly spent.** The one least mentioned in presentations.

Banks in trouble might have bought systems to get out of it, which would reverse the arrow. The author looked for that sign with a test of which came first in time and, except in Spain, did not find it [@beccalli2006, p. 18]. The test helps, and it is not the same as an experiment. And the 1990s are far away. Recent data confirms the size of the spending: in the United States, banks' technology expenses were six times higher in 2021 than in 2001, in the money of the day. The large ones sped up far more than the small after the 2008 crisis [@modi2026, p. 3]. The study points to competition from digital companies and a new form of scale as the drivers. It does not conclude that the spending paid for itself.

The same paper shows an effect that no cost dashboard records. Banks that spend more on technology received more mortgage applications from people with lower incomes, and approved more of them. For people from racial minorities, the improvement did **not** appear [@modi2026, p. 5]. Technology opened one door and left another as it was. Anyone who measures the project in pence alone sees neither.

## Large banks spend less per unit, and that does not settle your case
The sentence "with more volume, the cost dilutes" has support. Anna Kovner, James Vickery and Lily Zhou examined the expenses of US banks. Being 10% larger came with expenses 0.3% to 0.6% lower relative to income or assets, with no sign of the effect ending among the giants. Technology and central administration were where the difference showed most [@kovner2014, p. 2]. Joseph Hughes and Loretta Mester reach large economies of scale by another method, which takes into account how much risk each bank chooses to run [@hughes2011, p. 2].

Compare the strength of the effect with the usual promise. Growing 10% to spend 0.5% less per unit is real and modest. The authors of the first study warn that the relationship is statistical: the quality of management may cause both things, growing and spending little [@kovner2014, p. 2].

Older work, with data from the 1980s, found no gain from scale beyond small banks [@hughes2011, p. 1]. The answer changed with technology and with method. It is a good reason to distrust any definitive sentence about scale, including the one in your plan.

## Digital banks test the thesis in public
If operating cheaply were the secret of the result, the bank without branches should win with room to spare. The October 2026 report allows a glimpse, with data for Brazil's digital banks as a group.

Their efficiency indicator levelled off, after several periods of gains from growth: fixed costs spread over more income [@refoutubro2026, p. 42]. It is the average cost sum in action, and it has an end. When the base stops growing fast, the automatic gain is over.

In the same half-year, this group stood out for **higher provisions**, because it lent more in products that are risky and sensitive to the economy [@refoutubro2026, p. 41]. The cost of serving is low, and the cost of lending to those who do not pay appears on another line.

The report describes the group, and not each bank. There are very different models inside it, and six months is a short time. The reading that holds is modest: a low cost per transaction buys time and reach. What the bank does with that reach, to whom it lends and at what price, decides the result.

## Electronic payments are cheaper, and for whom?
David Humphrey, Magnus Willesson, Göran Bergendahl and Ted Lindblom estimated what twelve European countries gained by swapping paper for electronic payment between 1987 and 1999. The electronic share went from 43% to 79% of transactions. Banks' operating cost would have been 32 billion dollars higher without it, the equivalent of 0.38% of those countries' output [@humphrey2003, p. 1]. In the same period, the number of transactions almost doubled, from 24.6 to 46.5 billion a year [@humphrey2003, p. 4].

The two numbers together bring back the fourth gate. Society saved. The study measures cost, and does not say who kept the difference.

Brazil lived a more radical version with Pix, which is free to individuals for most uses. Natália Barbosa, in a master's dissertation at IDP, measured bank efficiency before and after. There was improvement, above all among the smaller ones, and it was **not** possible to link it to Pix. The gains that banks used to make from services, on the other hand, seem to have been shared with consumers afterwards [@barbosa2023, p. 7, 38]. The author points out the limits: a short period of use and digital companies outside the sample [@barbosa2023, p. 36].

Matheus Sampaio and José Renato Ornelas, in a paper published by the central bank, bring another piece. Using floods as a source of almost random variation, they concluded that Pix **increased** the use of other payment methods, instead of replacing them. In a municipality, 1% more active users came with 0.8% more people opening a first account and 0.45% more people starting a credit relationship [@sampaio2024, p. 8]. The numbers hold for those who adopted Pix because of a flood, when family and friends send help, and other adoptions may yield less. The central bank operates Pix and one of the authors works there; keep that in mind when reading. The mechanism is plausible and speaks to the wide view of the previous part: the transaction stopped earning a fee and brought people in.

::: debate Did the bank lose or gain with free payments?
**It lost:** the transfer fee was almost pure income. The October 2026 report still mentions the pressure of competition in payments on fees [@refoutubro2026, p. 41].

**It gained:** each payment in paper or cash that turned electronic costs less, and an account used more may hold a larger balance. Money also became freer to leave, and [aula:roebanco] discusses who lost deposits because of it.

**Where each is right:** it depends on what the bank was selling. Those that lived on fees lost more; those that live on credit and deposits may have gained. None of the studies we read adds up both columns. It is a gap in this search, and perhaps in the literature. The system's indicators are in [aula:metricapix].
:::

## Two departments, one saving, counted twice
The platform promises 30 million for serving more cheaply. In the same year, the channels department promises 25 million for moving people from the branch to the app. The committee adds up: 55.

Part of the 25 assumes that a transaction in the app costs little, and that low cost **is** the platform's project. Part of the 30 assumes the volume that the channels project will bring. Both sums use the same before, today's operation, and each credits itself with the whole difference.

The way out is to calculate in order. First, the result with no project. Then, with one. Then, with both. The gain from the second is the difference between the last two sums. If the order is swapped, the individual gains change and the total does not. It is the same "both together" term of the breakdown, now between projects.

::: exemplo The sum that does not add up
Fictional numbers. The platform alone saves 30. The channels alone, 25. Both together take the cost from 180 to 138: they save 42. The missing 13 did not vanish; it never existed. If next year's budget is cut by 55, someone will discover the 13 in October.
:::

A single list of contracts and expenses to end solves almost everything: each line can be struck out only once. It is another reason for the sheet's second question to ask for the contract, and not the percentage.

## The country disagrees with itself about competition
The pass-through model gave a central role to the number of competitors. How many banks are there in Brazil, for that purpose?

The central bank's report places the system, in 2025, in the **unconcentrated** market band, with concentration falling in recent years. In the same table, the four largest institutions held 57% of credit [@refmaio2026, p. 66]. The paper by Joaquim and colleagues looks elsewhere: at the **city**. The average was fewer than four banking groups per municipality, and only a little over two private ones [@joaquim2019, p. 16].

There is no contradiction. A market may have many banks in the country and two on the street where a person lives. The digital bank shortens that distance for those with an account, a signal and a history. So the right question for the fourth gate is not "is there competition?". It is "does this customer, for this service, have anywhere to go?". The answer varies within the same base, and with it varies who keeps the saving.

## The cut that undoes the margin
Go back to the finding of Drechsler and colleagues: spending on service sustains cheap deposits. A cost cut has a path to the margin that shows on no technology dashboard.

::: exemplo A cut of 30 million that cost 36
Fictional numbers. The bank closes channels and saves 30 million a year. Deposits of 1,200 million, which cost 4%, drift away. The bank replaces them in the market, at 7%. The difference is $1{,}200 \times 3\% = 36$ million a year.

The cost report shows 30 in favour. The treasury report shows 36 against, two quarters later, explained as "market conditions". Nobody joins the two, because the customer who left is not a line in either.
:::

The test is to follow, for twelve months, the balances and departures of the customers **affected** by the change, next to a similar group that was not. If treasury and technology cannot build those two groups with the same customer codes, that should be the project's first delivery.

## Who pays when the sum adds up
**Those who do not migrate.** Payment at the counter is the most expensive, so it is the first to be switched off. Those who depend on it tend to be older, less connected, disabled or with little trust in a screen. The cost did not vanish: it passed to those people's time and transport, and to the relatives who help them. The bank's spreadsheet records a saving.

**Those who live far away.** Hoai-Luu Nguyen studied branch closings in the United States. New lending to small businesses nearby fell by about 453 thousand dollars a year, from a base of 4.7 million, and stayed low for up to six years. The effect faded within ten kilometres [@nguyen2019]. The branch held local knowledge that did not migrate to the system. We read the abstract. In Brazil, Lucas Mariani, José Renato Ornelas and Bernardo Ricca studied branches closed by force, through robberies with explosives. The stock of credit and deposits at those branches did **not** change, at least in the short run [@mariani2023, p. 7]. Both results may be true: the Brazilian branch would reopen within months, and the American one closed for good. What remains to be measured here is permanent closure.

**Those who operate it.** If staff expenses do not fall when the branch closes, as Rondini found [@rondini2024], that does not mean the same people stayed. The total may hide a swap: tellers leave, specialists arrive. The bank's bill looks still, and the lives of those who left are not. The study does not follow individuals, so this reading is a hypothesis of the lesson. "Freed hours" is an expression that hides people. Telling each team early what will happen, and offering training in time, is the least one can do.

**Those left without a choice.** In cities that lost a bank to a merger, the spread rose [@joaquim2019, p. 7]. If the winner's efficiency does not reach the price, it is a transfer, and not progress.

Three questions for the approval sheet, which are this lesson's proposal: which customers lose a path they used, how many they are and what they will have instead; what happens to each team; and in which situation the saving becomes a lower price.

## The dashboard nobody wants to switch off
The most common error remains, the one in the first pass: changing what is counted. There is a reason why it always returns. Unit cost has two inputs, and increasing the denominator is much quicker than reducing the numerator. Anyone judged by the unit cost finds this out early, with no ill intent. It is the mechanism of [aula:goodhart].

The defence is three numbers published together, always: the **total** cost, the volume by the **old** definition and the unit cost. If the definition changes, publish both series for a year. If the total rises and the unit cost falls, the title of the report must say both things, in that order.

# agora
## Exercises, from the margin sum to a defence before the directors

::: exercicio 1. Spread or NIM?
A bank has assets of 8,000 earning 12% and debts of 6,000 costing 9%. Work out the spread, the net interest income and the NIM. Then check the NIM with the lesson's breakdown. How much of the NIM comes from money that pays no interest?
:::

::: solucao
Spread: $12\% - 9\% = 3$ points. Net interest income: $960 - 540 = 420$. NIM: $420/8{,}000 = 5.25\%$.

By the breakdown: $3\% + 9\% \times (1 - 0.75) = 3\% + 2.25\% = 5.25\%$. The second term is 43% of the NIM. If interest rates fall a great deal, it shrinks, even if the spread stays the same. This is why banks with plenty of free deposits suffer when rates go to almost zero.
:::

::: exercicio 2. The amplifier
A bank's result is 40, and the operation costs 200. A project cuts the cost of the operation by 10%. By what percentage does the result rise? And if the operation goes up by 10% because a contract is repriced? What do you tell the directors?
:::

::: solucao
$C/\pi = 200/40 = 5$. The result rises by $5 \times 10\% = 50\%$, from 40 to 60. With the repricing, it falls by 50%, to 20.

To the directors: "Each point of operating cost is worth 5 points of result, in both directions. The project is worth 20 million. The repricing of the contract that expires in June is worth the same 20, against us. The two need to be handled together". Presenting only the 50% rise would be half of the truth.
:::

::: exercicio 3. To migrate or not to migrate
A platform has a fixed cost of 90 million and a variable cost of 2 pence, with 1 billion transactions. A supplier charges 8 pence per transaction. The current average cost is 11 pence. One department wants to take 200 million transactions to the supplier. What happens to the bank? Under what condition does the migration make sense?
:::

::: solucao
For the department, the sum looks good: 8 against 11. For the bank, the department stops generating $200 \times 0.02 = 4$ million of variable cost and starts generating $200 \times 0.08 = 16$. The bank spends **12 million more**. The average cost of those who stayed goes to $90/800 + 0.02 = 13.25$ pence.

It makes sense if the departure allows the fixed cost to fall by more than 12 million, for example by switching off a data centre. It also makes sense if **all** the transactions migrate and the 90 million can be ended: $1{,}000 \times 0.08 = 80$ against $110$. Partial and total migration have opposite answers, and the decision should be taken for the whole.
:::

::: exercicio 4. Who keeps the saving
Five equal banks cut the cost of a service by 3 pence. By the lesson's model, how much does the price fall? What changes if only one of them achieves the cut? Prove the second case for two banks.
:::

::: solucao
With $n = 5$, the pass-through is $5/6$: the price falls by 2.5 pence.

For two banks with costs $c_1$ and $c_2$, the conditions are $a - 2bq_1 - bq_2 = c_1$ and $a - bq_1 - 2bq_2 = c_2$. Adding them: $2a - 3bQ = c_1 + c_2$, so $Q = \dfrac{2a - c_1 - c_2}{3b}$ and $P = a - bQ = \dfrac{a + c_1 + c_2}{3}$.

If only $c_1$ falls, $dP/dc_1 = 1/3$. The price falls by 1 penny for every 3 saved, against 2 in every 3 when both save. The first bank gets a larger margin per unit and sells more, until the other catches up.
:::

::: exercicio 5. The peak
An operation costs 60 million a year in capacity, sized for a peak 12 times higher than the average. A change spreads out the night batches and lowers the peak to 9 times the average. By the model, how much is saved? Give two reasons for the real saving to be smaller.
:::

::: solucao
The capacity cost is proportional to $\kappa$. With $9/12 = 0.75$, it falls to 45 million: a saving of up to 15.

Reasons: the capacity contract may have a term, and nothing is returned before it ends (second gate). The measured peak may not be what sizes the system, because the reserve for failures or another service sharing the machine may matter more. A third: capacity is bought in steps, and 25% less peak may not cross a whole step.
:::

::: exercicio 6. Cost, volume and the term in the middle
The operation cost 200 million with 2 billion transactions. The following year, it cost 231 with 2.2 billion. Separate the cost effect, the volume effect and the joint term. A manager says that "growth explains everything". Is the manager right?
:::

::: solucao
The unit costs are 10 and 10.5 pence. Cost effect: $0.005 \times 2{,}000 = 10$. Volume effect: $0.10 \times 200 = 20$. Joint: $0.005 \times 200 = 1$. Sum: 31, the difference observed.

The manager explains 20 of the 31. The other 11 come from an operation that became dearer per unit, when the opposite was expected: with fixed cost in the mix, more volume should **lower** the average. The next question is which fixed expense came in this year. If it was the new platform running in parallel with the old one, the rise has an end date. If it was a repriced contract, it does not.
:::

## A qualifying case: approve, split or refuse
::: exercicio 7. The platform of Banco Ipanema do Sul
Fictional bank. Assets that earn interest: 20,000 million. NIM: 5%. Result before tax: 180. The payments operation costs 400, and the current contract expires in 30 months. You receive:

1. **Technology:** a new platform for 210 million, ready in 18 months. It cuts the cost of the operation by 90 million a year.
2. **Finance:** of the 90, 50 depends on the end of the current contract, 25 belongs to a team of 140 people and 15 is variable.
3. **Treasury:** 45% of deposits come from customers who use payments every week. If 3% of those customers leave, replacing the money costs 27 million a year.
4. **Market:** two competitors have announced similar platforms for next year.
5. **Risk:** the change is planned for a single weekend.

Write the recommendation on one page. There is more than one defensible answer.
:::

::: solucao A defensible answer, with comments
**The sums the page must show.** All in millions, without discounting to the present.

| Period | What leaves the books per year |
|---|---|
| Months 0 to 18 | nothing; spends 210 |
| Months 18 to 30 | 15 variable, with both platforms in parallel |
| After month 30 | 65, or 90 if the team's 25 become work the bank would buy |

After month 30, at 65 a year, the investment pays for itself in $210/65 = 3.2$ years, or close to five and a half years from the start, once the 15 from the middle year is taken off. At 90, the original promise, it would be 2.3 years after delivery.

**In points of margin.** 65 over 20,000 is 0.33 of a point of NIM. A departure of 3% of the customers who pay most often costs 0.14. The risk of the single weekend is worth almost half of the gain, every year, for as long as the money does not return.

**The recommendation.** Approve, with three conditions. The migration will be done in waves, starting with a small group, with a tested way back. The calendar will follow the expiry of the contract: there is no reason to be ready long before month 30, except to run in parallel. The destination of the 140 people will be decided and communicated before final approval.

**What the answer admits it does not know.** Whether 3% is a bad scenario or a normal one. Whether the 50 in the contract can be renegotiated earlier. How much of the saving will go into the price when the competitors arrive: with three similar banks, the model would say 75%. In that case the project serves more to **avoid losing** than to gain, and the right comparison is with standing still while the price falls.

**Another defensible answer.** Refuse now and use the coming months to renegotiate the contract, with the project as an argument. If the current supplier comes down by 40 million, the bank gets a good part of the gain without the risk. Whoever chooses this must say how long they will wait.

**Answers that do not pass.** Using 90 a year from month 18. Calling the team's 25 a saving without saying what happens to the people. Ignoring the treasury's paper because "it is not an IT cost". Treating the single-weekend change as a detail of execution.

**Marking criteria (10 points).** Separating what leaves the books and when (2). Translating gain and risk into the same unit (2). Treating competition in the baseline (2). A concrete condition on the migration (2). A decision about the people (1). Saying what would change the recommendation (1).
:::

## A research project that fits in one semester
**Question.** Of the savings promised in technology projects approved three years ago, how much really left the books?

**Method.** List every project approved in one year, and not only the ones people remember. For each, compare the promise with the budget lines and the contracts ended. Classify the difference by the four gates. Two people classify separately, without seeing each other's answers.

**Data.** Approval papers, line-by-line budget, contract end dates. None of this needs customer data.

**A prediction that can fail.** The largest loss is at the second gate, the money that does not leave. If the largest loss is at the third, the service, the bank should spend more on the transition and less on the negotiation.

**Threats to validity.** The budget moves for other reasons, and so does the volume: record both. Cancelled projects vanish from the files, so look for the list in the committee's minutes. Whoever made the promise may classify with too much goodwill. And the sample is one company: it serves to correct that company's next promise.

# lembrar
## What is in dispute today
**Is the bank protected from interest rates?** Drechsler, Savov and Schnabl say that cheap deposits and the fixed spending on service protect the US margin [@drechsler2021, p. 1092]. Borio and colleagues find that interest rates move profitability, above all when they are very low [@borio2015, p. 1]. The samples differ: US banks since 1955 on one side, 109 international banks over 17 years on the other. So do the measures: margin on one side, return on assets on the other, which includes losses and other income. Much of the disagreement may lie there, and this reading is the lesson's own.

**Does technology give an advantage or only keep you in the game?** With data from the 1990s, profit did not follow spending [@beccalli2006, p. 20]. With recent data, large banks invest more and more than small ones [@modi2026, p. 3]. Both fit an uncomfortable hypothesis: the spending has become the price of entry, and entry has become too dear for many.

**Whose saving is it?** The regulator that creates a free payment answers "the public's". The shareholder answers "whoever invested". Competition decides in practice, and it varies from one city to another.

## Four open questions and how to investigate each
::: aberto Are Brazilian deposits as loyal as American ones?
The US result depends on depositors who accept low pay. Here, investments that follow the base rate are one tap away, and the credit margin shrank in the last cycle of rises [@refmaio2026, p. 34]. The number is for the whole system, and does not say which banks manage to escape.

**How to investigate:** estimate, bank by bank, how much of the change in the base rate reaches the cost of funding, as the authors did. **Data:** the central bank's public balance sheets. **Threat:** the type of deposit changes over time, and the 2025 change in accounting rules breaks the series.
:::

::: aberto Does a serious service failure make funding dearer?
The TSB case has a smaller margin and more customers leaving in the same year, together with a planned reduction in deposits. That does not prove the link.

**How to investigate:** gather public failures at several banks and compare balances and the cost of deposits before and after, against similar banks that did not fail. **Threat:** banks that fail may already be worse. The failures made public are the large ones.
:::

::: aberto How much did the end of the fee bring in balances and credit?
One part of the literature measures fees and efficiency [@barbosa2023]; another measures new accounts and use [@sampaio2024, p. 8]. We found nobody who adds up both at the same bank.

**How to investigate:** within one bank, compare similar customers who adopted instant payment early and late. **Threat:** early adopters are different. The way out is to look for a reason to adopt that does not depend on the customer, such as the date on which the app was updated in the region.
:::

::: aberto Did the permanent closing of branches in Brazil reduce local credit?
In the United States, yes, and within a few kilometres [@nguyen2019]. Here, temporary closure did not move the stock of credit [@mariani2023, p. 7]. Brazil has banking agents in shops, cooperatives and digital banks, which may have filled the space, or not.

**How to investigate:** use closings caused by a national merger, which do not depend on the city's economy. **Data:** banking statistics by municipality, which are public. **Threat:** digital lending is recorded at the bank's head office and seems to vanish from the city.
:::

## Take this to work on Monday
Eight questions for the next presentation of a saving, yours or somebody else's:

1. What counts as a transaction, and is the definition the same as last year's?
2. Which contract or expense ceases to exist, on what date, and who ends it?
3. What new cost appears, and is it on the same sheet?
4. Where do the freed hours go? Do the people already know?
5. How many hundredths of a point of NIM is the gain equivalent to?
6. If the service gets worse, who leaves, and how much money leaves with them?
7. Will competitors have the same saving? Then how much stays with us?
8. Who confirmed the numbers outside the department that presented them?

**When not to use this lesson.** If the change is compulsory, by regulation or for safety, the question is which way of complying costs least, and not how much it yields. If the bank is very small, the margin sum may come ready-made from a report, and the effort is worth more on the contract. If the gain is smaller than the error in the sum, say so and decide by another criterion.

**What would change the conclusion.** If your data shows that almost all the cost varies with use, the average becomes a good guide and the second gate opens by itself. If it shows that customers do not leave when the service fails, the third gate weighs less. A bank can take both measurements in one quarter, and few presentations bring them.

The numbers for Banco Alameda and for the exercises are fictional. This lesson is neither investment advice nor accounting guidance. The classification of each item of income and expense follows the sector's rules, and the bank's accounting team answers for it.
