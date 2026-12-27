# ideia
## Three different questions answer to the same name
When the accountant, the economist and the tax team speak of depreciation, each answers a question of their own. The three sums can give distant numbers for the same server, and all three can be right.

| Who is speaking | The question | The typical answer for a server |
|---|---|---|
| accounting | how do we spread the cost over the periods of use? | equal parts over five years |
| economics | how much value did the asset lose this year? | more at the start, less at the end |
| tax | how much can be deducted from this year's profit? | the table in the law, or faster |
| regulated tariff | how much have users of the network already returned to the investor? | the rate set by the regulator |

::: definicao Depreciation, in the standard
Depreciation is the **systematic allocation** of the depreciable amount of an asset over its useful life. The depreciable amount is the cost minus the residual value [@cpc27, item 6]. CPC 27 is the Brazilian standard aligned with IAS 16.
:::

The word that decides is *allocation*. The standard does not promise to measure what the asset is worth. It requires depreciation even when market value is above the value on the balance sheet, and warns that repair and upkeep do not remove the need for the sum [@cpc27, item 52].

::: definicao Depreciation, in economics
It is the fall in value that comes from age: compare, on the same day, an asset that is $a$ years old with an identical one that is $a+1$. The change in price caused by the passing of the calendar, with age held still, is called **revaluation** [@doms2003, p. 5-7].
:::

In computers the two forces separate well. A three-year-old machine is worth less for being three years old, and worth less because today the same money buys something better. The first part is depreciation. The second is the world moving on.

## Before the sum, there was the workshop
Depreciation seems obvious to those who grew up with it. For much of the nineteenth century it was not. Railways kept rails and wagons in good order, charged upkeep to expense and argued that nothing was being lost. Accountants of the time replied that a well-kept asset also walks towards its end, and that repairs do not prove otherwise [@brief1966, notes 12 and 25].

The law took time to follow. Until 1878, British tax accepted deductions for repairs and replacements, within what was usually spent over three years. In that year it began to accept the loss of value through wear [@brief1966, note 46]. The change is large: people stop looking at what was paid in the workshop and start estimating something that nobody paid.

This is the origin of the discomfort the word still causes. Nearly every expense has a receipt. Depreciation has an assumption.

## The sum has also served national projects
Depreciation is usually taught as an office technique. It has been a matter for governments. Andrea Mennicken and Peter Miller recount that, in the United Kingdom of the 1960s, the techniques for judging investment by discounted cash flow spread in connection with debates about tax, depreciation and economic growth [@mennicken2012, p. 14, 17]. The idea underneath was that companies invested too little because they calculated badly.

The movement continues. When a government lets a machine be deducted over two years, it is not describing the machine's wear: it is trying to get more machines bought. The word is the same, and the purpose is different. On hearing "accelerated depreciation", always ask whether someone is measuring an asset or pushing a decision.

## The harshest criticism: nobody can prove it wrong
In the 1960s and 1970s, Arthur Thomas took this discomfort to its limit. If two methods spread the same cost differently and no observation of the world says which one is right, the choice is arbitrary. Worse: it cannot be corrected, because there is nothing to compare it with. John Lane and Roger Willett report that Thomas's position became common opinion, and they disagree with it. Treating depreciation as a statistical estimate, they show that it can have useful properties for describing profit over time [@lane1996].

We did not open Thomas's books; his position appears here through the summary of his critics.

Both readings fit at the same table if each keeps to its place. *After the asset has died*, we can tell whether five years was a good forecast: it lasted four or nine. Useful life is a bet that time checks. *The split between the years in the middle* is never checked. If the server served from the first year to the fifth, nothing in the world says whether the second year consumed 20% or 25% of it. **Argue about useful life with evidence. Accept the method as a convention, and be constant.**

## Neighbours that confuse
**Amortising** is the same spreading for intangibles, such as software [@cpc04, item 97]. In banking talk the word has another sense: paying back the principal of a debt.

**Impairment** is a test, not a spreading. It asks whether what is on the balance sheet can still be recovered through use or sale. Depreciation follows the plan. The test exists for when the plan breaks.

**A reserve to replace the asset** is money put aside. Depreciation puts nothing aside. A company can depreciate an entire data centre, with full rigour, and not have a pound for the next one.

**Useful life and economic life** differ through the company's choice. Useful life is the time for which *this* entity expects to use the asset, and it can be shorter than economic life if the policy is to sell earlier [@cpc27, item 57]. A laptop replaced every three years has a useful life of three, even if someone else uses it for another four.

# imagine
The bicycle gets two points right: the cost that matters is the one in between, from buying to selling, and the clock starts when he can ride it.

It misleads about wear. Rafael sees the bald tyre and feels the chain. In a server, almost nothing wears out in plain sight. It ends its life because the manufacturer stopped supporting it, because the new program does not fit, or because its energy bill has grown larger than that of a new machine. **The end comes from outside, so we have to ask the people who watch the outside.**

It also hides the group. Rafael has one bicycle. A company has four hundred machines, and some die in the second year while others reach the tenth. The life of one and the life of a batch follow different rules, as the part that reads each line shows.

# preveja
## The balance sheet goes down a staircase, and the market falls off a cliff
The first wrong intuition is to read the carrying amount as a price. Mark Doms and colleagues gathered nearly 13 thousand prices of used personal computers, from 1985 to 2002. On average, a machine lost about **half its value with each year** of use [@doms2003, p. 2-3].

```svg alt="Two lines starting at 100. The balance sheet line falls straight to zero in year five. The market line halves every year: 50, 25, 12.5. In year two, 60 against 25" legenda="Solid blue is the five-year plan in equal parts. Dashed red loses half each year, the average measured for personal computers between 1985 and 2002. The yellow stroke is the difference in year two."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M50 40V214H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 54.0L114 86.0L178 118.0L242 150.0L306 182.0L370 214.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M50.0 54.0L62.8 74.7L75.6 92.7L88.4 108.4L101.2 122.1L114.0 134.0L126.8 144.4L139.6 153.4L152.4 161.2L165.2 168.1L178.0 174.0L190.8 179.2L203.6 183.7L216.4 187.6L229.2 191.0L242.0 194.0L254.8 196.6L267.6 198.8L280.4 200.8L293.2 202.5L306.0 204.0L318.8 205.3L331.6 206.4L344.4 207.4L357.2 208.3L370.0 209.0" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M178 118.0V174.0" stroke="#facc15" stroke-width="2.5"/><circle cx="178" cy="118.0" r="6" fill="#6aaeff"/><circle cx="178" cy="174.0" r="6" fill="#fb8b8b"/><text x="192" y="112.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">balance sheet: 60</text><text x="166" y="194.0" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">market: 25</text><text x="50" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="114" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="178" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="242" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="306" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="370" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="42" y="219.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="139.0" font-size="15" fill="#a9b7c6" text-anchor="end">50</text><text x="42" y="59.0" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="217" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">years of use</text><text x="217" y="276" font-size="15" fill="#facc15" text-anchor="middle">the gap is the shock on the day of sale</text></svg>
```

At the end of the second year, a machine of 100 is worth 25 in the market and 60 on the balance sheet of a company that spreads over five years. Nobody made a mistake. The standard spreads cost over use, and the company has used the machine for two years out of five. The error lies with whoever plans on selling it for 60.

The measurement has an age. It describes desktop computers from a time when each generation made the previous one slow for ordinary tasks. The rate should not be carried over to a server of today. What carries over is the shape: when progress is fast, the loss gathers at the beginning, and much of it is not wear. In that study, the arrival of better models weighed more than age, above all in the first years [@doms2003, p. 3].

## The average life misleads anyone who divides by it
Another intuition that fails is using the average when the life is uncertain. Suppose equipment of 100 that lasts three years or seven, with the same chance. The average is five, and the planned expense is 20 a year. But if it lasts three, it will have been 33.3 a year. If it lasts seven, 14.3. The average of the two is 23.8, not 20.

::: teorema Uncertainty about life makes the year dearer
If the useful life $N$ is uncertain and positive, then $E[C/N] \ge C/E[N]$, with equality only when $N$ does not vary.
:::

::: demonstracao
The function $1/n$ is convex for $n>0$. By Jensen's inequality, the average of the function is greater than or equal to the function of the average, and equality requires $N$ to be constant. Multiply by $C$.
:::

A budget made with the average life is born too low, and the error has a known direction. Two measures help: plan with a range instead of a number, and ask for the chance that the end comes early. The technical team can almost always say what would make the asset last three years.

## "It is fully depreciated" does not mean "it is finished"
The second wrong intuition is to treat zero on the balance sheet as the end. Zero is the end of the *plan*.

A dissertation at the University of Brasília measured the size of this in 42 Brazilian electricity distributors. In 18 of them, the fully depreciated assets still in operation exceeded half of the asset base that earns a return. In four, they were larger than that entire base [@silva2013, p. 36]. They are poles, cables and transformers that the plan declared closed and that go on carrying energy.

In technology the same happens with old systems. A program amortised in five years that has run for fifteen appears in reports as almost free. The consequences of that "almost" are in the next part.

## The amount on the balance sheet pulls the decision, even when it should not
The third prediction that fails is about us. Scott Jackson asked managers to decide whether to replace a piece of equipment. The replacement brought more cash, and they were told so. Only the depreciation method of the old equipment varied, and with it the balance that would appear as a loss. Those who saw a larger balance replaced less [@jackson2008].

A later study found the effect on the other side, in selling. Identical assets were sold for less when they had been depreciated faster. The effect held even when the managers received information on market value [@jackson2010].

This pull has a name in psychology: the **sunk cost effect**, the tendency to persist with something because money has already been spent on it. Jijie Wang and Mark Keil combined 20 experiments in a meta-analysis and found a large effect, stronger in those that used information technology projects [@wang2007]. These are laboratory decisions, and the study is from 2007. The finding matches what many people have seen in a committee: systems cancelled late, because the investment "had already been made".

There is a rival reading that deserves space. Persisting can be reasonable when giving up teaches something bad: if every loss is punished, nobody proposes anything; if every early replacement is accepted, nobody plans properly. In that case, the high balance carries true information, that somebody got the forecast wrong. The remedy is to separate the two conversations. *What we do now* looks ahead. *What we learned about the forecast* looks back, on another day and without the replacement as a hostage.

The book balance is the result of a convention about the past. It does not say how much cash comes in or goes out from today. Even so it works as an anchor, and the sentence that gives it away is well known: "we cannot replace it, it has not finished depreciating".

# rodar
## Three calendars, the same money
Let us spread 90, which is a cost of 100 with a sale of 10 at the end, by three methods. Then we work out what the sum of each one's profits is worth today, after charging each profit with the cost of the money locked up in the balance.

The project's cash is 40, 34, 28, 22 and 16, plus the 10 from the sale at the end. Money costs 10% a year. These are the three calendars of expense.

| Year | Equal parts | Sum of the digits | Declining balance |
|---|---|---|---|
| 1 | 18 | 30 | 36.9 |
| 2 | 18 | 24 | 23.3 |
| 3 | 18 | 18 | 14.7 |
| 4 | 18 | 12 | 9.3 |
| 5 | 18 | 6 | 5.8 |
| sum | 90 | 90 | 90 |

In the sum of the digits, 1 + 2 + 3 + 4 + 5 = 15, and the first year takes 5/15 of 90. In the declining balance, each year takes 36.9% of what is still left: 100 becomes 63.1, then 39.8, 25.1, 15.8 and 10.

Now the whole sum, with equal parts. What is left over is the cash minus the expense, minus 10% of the balance at the start of the year. To bring it back to today, divide by 1.1 once per year of waiting.

| Year | Cash | Expense | Balance at the start | Cost of money | Left over | Left over, today |
|---|---|---|---|---|---|---|
| 1 | 40 | 18 | 100 | 10.0 | 12.0 | 10.91 |
| 2 | 34 | 18 | 82 | 8.2 | 7.8 | 6.45 |
| 3 | 28 | 18 | 64 | 6.4 | 3.6 | 2.70 |
| 4 | 22 | 18 | 46 | 4.6 | −0.6 | −0.41 |
| 5 | 16 | 18 | 28 | 2.8 | −4.8 | −2.98 |
| sum | | | | | | 16.67 |

With the sum of the digits, the same steps leave 0, 3.0, 5.4, 7.2 and 8.4. The order is reversed: it starts with nothing and ends well. Brought back to today, 0 + 2.48 + 4.06 + 4.92 + 5.22 add up to 16.67 once more, apart from rounding. With the declining balance, they do too.

What is missing is the direct check, with no depreciation at all. The cash brought back to today is 36.36 + 28.10 + 21.04 + 15.03 + 16.14 = 116.67, with the sale in the last amount. Take off the cost of 100 and 16.67 is left.

The calendars are quite different: in the first year, 18, 30 or 36.9. The value is the same, 16.67, and it matches the net present value taken straight from the cash. This is no coincidence of the numbers.

::: teorema Depreciation does not change the value
A project costs $B_0$ and generates cash $F_1, \dots, F_n$. Choose any sequence of balances $B_1, \dots, B_n$ with $B_n = 0$. Define the year's residual income as $x_t = F_t - (B_{t-1} - B_t) - r B_{t-1}$. Then
$$ \sum_{t=1}^{n} \frac{x_t}{(1+r)^t} = \sum_{t=1}^{n} \frac{F_t}{(1+r)^t} - B_0 $$
:::

::: demonstracao
Rewrite $x_t = F_t + B_t - (1+r) B_{t-1}$. Dividing by $(1+r)^t$ and adding,
$$ \sum \frac{x_t}{(1+r)^t} = \sum \frac{F_t}{(1+r)^t} + \sum_{t=1}^{n} \frac{B_t}{(1+r)^t} - \sum_{t=1}^{n} \frac{B_{t-1}}{(1+r)^{t-1}} $$
The last two sums have the same terms, except at the ends: what remains is $B_n/(1+r)^n - B_0$, and $B_n = 0$.
:::

The result is old. Carlo Alberto Magni presents it as holding for any depreciation and links the origin of the idea to work by Gabriel Preinreich in the 1930s [@magni2009, p. 2, 7]. In the example, the sale of 10 enters the last year's cash, and so does the write-off of the residual balance.

Read the theorem as a double warning. If someone defends a project because its depreciation method is better, the argument is empty, unless tax is involved. And if someone rejects a project over its first-year profit, they are looking at one instalment of a sum that has not changed.

## The old platform that looks brilliant
If the value does not change, what does? The photograph of each year. The next tables compare two ways of depreciating: by the real loss of value and in equal parts. In each year, the profit is divided by the balance at the start of the year.

**Case 1: the asset earns 30 every year.** The rate that makes five receipts of 30 equal to the cost of 100 is 15.2% a year. At the start of year 1, the cash still to come is worth 100. At the end, it is worth 85.2. The real loss of value is 14.8, the profit is 30 − 14.8 = 15.2, and the return is 15.2 ÷ 100. In equal parts, the expense is 20, the profit is 10, and the balance falls by 20 at a time.

| Year | Real loss of value | Return based on it | Profit with equal parts | Balance at the start | Return in the report |
|---|---|---|---|---|---|
| 1 | 14.8 | 15.2% | 10 | 100 | 10.0% |
| 2 | 17.0 | 15.2% | 10 | 80 | 12.5% |
| 3 | 19.6 | 15.2% | 10 | 60 | 16.7% |
| 4 | 22.6 | 15.2% | 10 | 40 | 25.0% |
| 5 | 26.0 | 15.2% | 10 | 20 | 50.0% |

**Case 2: the asset earns less and less**, 40, 34, 28, 22 and 16. The rate over its whole life is 14.7%.

| Year | Real loss of value | Return based on it | Profit with equal parts | Balance at the start | Return in the report |
|---|---|---|---|---|---|
| 1 | 25.3 | 14.7% | 20 | 100 | 20.0% |
| 2 | 23.0 | 14.7% | 14 | 80 | 17.5% |
| 3 | 20.4 | 14.7% | 8 | 60 | 13.3% |
| 4 | 17.4 | 14.7% | 2 | 40 | 5.0% |
| 5 | 13.9 | 14.7% | −4 | 20 | −20.0% |

You can redo the last two columns in your head: profit divided by balance.

::: teorema Constant return
Let $i$ be the project's internal rate and $V_t$ the value, at that rate, of the cash still to come after year $t$. If the year's depreciation is $V_{t-1} - V_t$, the accounting return is $i$ in every year.
:::

::: demonstracao
By definition, $V_{t-1}(1+i) = F_t + V_t$. The profit is $F_t - (V_{t-1} - V_t) = i\,V_{t-1}$. Dividing by the balance $V_{t-1}$ gives $i$.
:::

With equal parts, the photograph lies in a predictable way. In the first case, the asset earns 30 every year. The true return is 15.2%. The report shows 10% in the first year and **50% in the last**. Nothing improved in the equipment. The balance shrank, and the division became generous.

```svg alt="Five bars of accounting return rising from 10% to 50%, and a horizontal line at 15.2%, the true return" legenda="The equipment earns the same every year. The bar grows because the balance in the denominator shrinks. Always compare with the line."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M20 206H384" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="175.0" width="46" height="31.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="57" y="147.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">10%</text><text x="57" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="104" y="167.2" width="46" height="38.8" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="127" y="147.25" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">12.5%</text><text x="127" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="174" y="154.2" width="46" height="51.8" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="197" y="146.23000000000002" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">16.7%</text><text x="197" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="244" y="128.5" width="46" height="77.5" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="267" y="120.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">25%</text><text x="267" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="314" y="51.0" width="46" height="155.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="337" y="43.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">50%</text><text x="337" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M20 158.9H384" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><text x="24" y="30" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">bar: return in the report</text><text x="24" y="52" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">line: true return, 15.2%</text><text x="200" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">year</text><text x="200" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">the equipment earns 30 in every year</text></svg>
```

This is one of the reasons why old systems seem unbeatable in comparisons. The old one divides its benefit by almost zero, and the new one enters at full cost. A leadership team that watches return on assets will put off the replacement until the machine breaks, with the best of intentions. The defence is to compare future cash with future cash.

The second case shows that the error has no fixed direction. When the benefit falls quickly, equal parts exaggerate the return at the start and show a loss at the end. Whoever buys short-lived equipment with that profile celebrates early and is startled late.

## What does it cost to use a server for a year?
Straight-line depreciation answers "20 a year" for a server of 100 and five years. It is the wrong answer for anyone comparing with the price of a service. Economics has another, the **user cost of capital**: what you give up on the money locked in, plus what the asset loses in value over the year [@doms2003, p. 7-8].

$$ u = p\,(i + \delta - \pi) $$

Here $p$ is the price of the asset, $i$ is the cost of money, $\delta$ is depreciation through age and $\pi$ is the change in price of an identical asset. When technology gets cheaper, $\pi$ is negative and *adds* to the cost.

Do the sum with invented numbers: money at 15%, a loss through age of 20%, and the price of equivalent equipment falling 15% a year. The cost of the first year is $100 \times (0.15 + 0.20 + 0.15) = 50$. That is two and a half times the accounting depreciation, before energy and people.

If a supplier offers the same capacity for 45 a year, the comparison with 20 says it is expensive. The comparison with 50 says it is cheap. Taxes come into the full version of the formula, and were left out here. Adding energy, staff and exit is the work of [aula:tco].

## The internal price that plunges and then leaps
Shared platforms often pass their cost on to teams, the subject of [aula:showback]. If the charge follows depreciation, it inherits the same illusion. Take equipment of 100, five years, money at 10%, with no other costs.

| Year | Equal parts plus interest on the balance | Equivalent constant instalment |
|---|---|---|
| 1 | 30 | 26.4 |
| 2 | 28 | 26.4 |
| 3 | 26 | 26.4 |
| 4 | 24 | 26.4 |
| 5 | 22 | 26.4 |
| 6, still in use | 0 | 26.4 |

The two columns have the same present value up to year 5. In the first, the new platform is expensive, the old one is cheap, and the fully depreciated one is free. Teams that obey the price stay on the old platform and crowd precisely the equipment closest to failing. At renewal, the price leaps from 0 to 30, and the platform team hears that it has become expensive.

The second column gives a steady signal. It is of no use for the balance sheet, and does not need to be. **An internal price is a signal for deciding, and whoever designs it can choose the sum that helps people decide well.** Continuing to charge after year 5 builds the money for the next purchase, if someone agrees that it will be kept. The choice of the unit to charge is in [aula:unitario].

## Changing the useful life moves billions without moving a screw
The yearly expense in equal parts is $(C - R)/n$. Going from $n$ to $n+1$ cuts the expense by the fraction $1/(n+1)$: from five to six years, 16.7%. For what was already in use, the review spreads the remaining balance over the time still to come, without redoing the past [@cpc27, item 51]. An asset of 100 halfway through a four-year life has a balance of 50. If its life becomes six, the 50 covers four years: the expense falls from 25 to 12.5.

In companies with millions of servers, this sum appears on the first pages of the results.

| Company | Change | Reported effect |
|---|---|---|
| Microsoft, July 2022 | servers and network: from four to six years | operating income 3.7 billion dollars higher in fiscal year 2023 [@microsoft2023] |
| Amazon, January 2024 | servers: from five to six years | recorded in the accounting policy [@amazon2025, p. 48] |
| Amazon, January 2025 | some of the servers and network: from six to five years | depreciation 1.4 billion higher and net income 1 billion lower in 2025 [@amazon2025, p. 42] |

The page numbers are those of the file we read. At Microsoft, total depreciation expense *fell* from 12.6 to 11 billion in the year of the change, while net property and equipment rose from 74 to 96 billion [@microsoft2023]. Anyone who read only the expense would conclude that the company was investing less.

Both companies gave technical reasons, and they point in opposite directions. Microsoft cited programs that run the equipment better. Amazon cited the pace of artificial intelligence. Both can be true at the same time, for different parts of the fleet. Neither explanation comes with data that would let an outsider check it.

When the next headline announces a change like these, three sums on a napkin are enough to start. Divide the depreciation expense of that family of assets by the new period: it is the order of magnitude of what changes each year. Compare the result with the profit of the period, to know whether it is a detail or a subject. And look at the direction together with investment: lengthening the period while buying a lot hides, for some years, an instalment that is going to grow. The sum does not say whether the change is fair. It says whether it is worth spending an afternoon asking.

## Tax is where the calendar is worth money
The theorem has a way out. Depreciation lowers taxable profit, and paying tax later is worth money. The sum assumes a tax of 34% and an asset of 100, with the first instalment at the time of purchase.

In any calendar, the tax saved adds up to 100 × 34% = 34. What changes is when it arrives. At 20 a year, there are five amounts of 20 × 34% = 6.8. The first is already in today's money. The others wait one, two, three and four years. At 15%, they are worth 6.80 + 5.91 + 5.14 + 4.47 + 3.89 = 26.2.

| How the asset is deducted | Tax saved, today, with money at 5% | With money at 15% |
|---|---|---|
| all in year 1 | 34.0 | 34.0 |
| 50 and 50 | 33.2 | 31.8 |
| 20 a year | 30.9 | 26.2 |

With money at 15% a year, deducting over two years instead of five is worth 31.8 − 26.2 = 5.6 per cent of the price of the asset. With money at 5%, it is worth 2.3. The incentive is strongest exactly where credit is expensive. The conditions of Brazilian law are in the next part.

# linhas
## Reading the standard as someone who runs the equipment
Items 43 to 62 of CPC 27 look as if they were written for accountants. Several of them can only be met with information from the people who operate.

**When it starts.** On the day the asset is available for use: in place and able to work as intended [@cpc27, item 55]. That is not the purchase, nor the delivery, nor the party. A server installed, tested and ready starts to depreciate even if the first user only appears two months later.

**When it stops.** When it is written off or classified as held for sale, whichever comes first [@cpc27, item 55]. Standing idle does not stop the clock, unless the asset is already fully depreciated or the method is based on use. The machine switched off in the corner goes on costing, and that is good news: it shows.

**In how many parts.** Each component with a significant cost is depreciated separately, with a life of its own [@cpc27, items 43 to 47]. Components with the same life and the same method can go together [@cpc27, item 45].

**For how long.** The standard lists what to consider: expected use, physical wear, technical or commercial obsolescence, legal and contract limits [@cpc27, item 56]. For software, CPC 04, aligned with IAS 38, adds the history of rapid change and concludes that the useful life will often be short [@cpc04, item 92].

**In what way.** The method reflects the pattern in which the benefits are consumed [@cpc27, item 60]. The standard names equal parts, declining balances and units of production [@cpc27, item 62]. And it forbids a tempting shortcut: basing depreciation on revenue. Revenue goes up and down with price, inflation and sales, which say nothing about the consumption of the asset [@cpc27, item 62A]. For intangibles, the ban is a presumption that can be set aside in narrow cases [@cpc04, item 98A].

**How often to review.** Useful life, residual value and method, at least once a year [@cpc27, items 51 and 61]. The change applies from then on.

| What the accountants ask | Who knows | Where the evidence is |
|---|---|---|
| the day it was ready | whoever deployed it | the record of the final test |
| the end-of-support date | whoever manages the platform | the manufacturer's page, with the date you looked |
| parts replaced sooner | whoever operates it | the replacement history |
| the replacement plan | architecture | a decision record with a date |
| what a sale would bring | purchasing | recent offers or sales |

## An estimate that changes, or an error that surfaces?
The difference decides whether the past will be rewritten. A **change of estimate** comes from new information and applies from the current period on [@cpc23, items 36 and 38]. An **error** is the failure to use, or the misuse of, reliable information that already existed and could be obtained [@cpc23, item 5]. A material error is corrected backwards, redoing the published numbers [@cpc23, item 42].

The manufacturer announces today that support ends in 2028: a new estimate. The manufacturer announced it two years ago, the team knew, and nobody told the accountants: the conversation starts to resemble an error. The technical fact is the same. The date on which the organisation could have known changes everything.

This is why a short, dated message protects many people. "The end of support has moved to 2028, according to this page, consulted today." Keep the message.

## A server is not one asset
Take equipment of 400, in invented numbers. The chassis and power supplies cost 160 and serve eight years. The disks cost 120 and serve four. The accelerator cards cost 120 and serve three. Treated as one five-year block, the expense is 80 a year. By parts, it is $160/8 + 120/4 + 120/3 = 90$ in the first three years.

The difference in a year is small. It appears at replacement. At the end of year 3, the block view has a balance of 160 and no idea how much of it is cards. When the cards are replaced, someone has to invent a number to write off. In the view by parts, the balance of the cards is zero, and the replacement goes in cleanly.

The criterion for separating is the rhythm of replacement, not the parts catalogue. If two parts always leave together, they are one part.

## When use is in charge: card hours instead of years
The units of production method swaps the calendar for a counter [@cpc27, item 62]. An accelerator card bought for 300, expected to work 30,000 hours, costs 0.01 an hour. If it works 9,000 hours in the first year and 3,000 in the second, the expense is 90 and then 30.

The method appeals to platforms: the expense moves with demand. But look at what it assumes. If the card stops, the expense may be zero [@cpc27, item 55], and idle equipment stops hurting the results. And the card may die of old age, overtaken by another, without having spent half its hours. When the end comes from obsolescence, the calendar describes it better than the counter.

The test is a question: *which runs out first, the hours or the usefulness?* In an engine, the hours. In electronics that improve every year, nearly always the usefulness.

## A batch is not an item
A hundred disks bought on the same day. Each works perfectly until the moment it fails. What is the depreciation of each one? And of the batch?

::: teorema From parts that do not age to a batch that shrinks
If each part still alive has, in every year, the same chance $h$ of going out of service, and if while alive it gives its full service, then the expected service of the batch falls by the constant fraction $h$ each year.
:::

::: demonstracao
The chance that a part reaches year $a$ alive is $(1-h)^a$. The expected service of a batch of $N$ parts is $N(1-h)^a$. The ratio of one year to the one before is $1-h$, a constant.
:::

With $h$ at 10%, of a hundred disks there remain on average 90, 81 and 73. No disk lost any speed. The batch lost ten per cent a year. Brian Sliker, of the United States national accounts agency, studied the general case: a fall in constant proportion for the group can come from quite different individual patterns, combined through the distribution of retirement ages [@sliker2018].

The theorem rests on an assumption, the constant chance, and that assumption has been tested. Bianca Schroeder and Garth Gibson gathered replacement records for about 100 thousand disks in large systems. The rate *grew* with age from early on, when the common belief was that wear would only appear after five years. Replacements ran between 2% and 4% a year in many places, with up to 13% in some. The manufacturers' data sheet suggested 0.88% at most [@schroeder2007, p. 1].

These are disks of an old generation, and replacing a disk does not prove that it failed. The study teaches two things all the same. First: the life promised in the data sheet may be far from life in the field. Second: if the chance of leaving grows with age, the batch holds up well at the start and falls quickly at the end. A plan that copies the experience of the first two years will be too optimistic.

The consequence is practical. A record of when each machine came in and went out, kept for five years, is worth more for estimating useful life than an expert's opinion. That record usually exists in the inventory. It almost never reaches the accountants.

## From history to a number, with ten machines and a pencil
The average age of the machines that left looks like a good estimate, and it misleads. It forgets the ones still working, which are the most durable of all. The right sum makes use of both pieces of information.

Suppose ten servers, with invented numbers. Five left, at 3, 4, 4, 5 and 5 years. Five are still in use, at 2, 4, 5, 6 and 6. The average of those that left is 4.2. Now do it by age: of those that *reached* that age, how many left there?

| Age | Reached it | Left at it | Fraction that passes | Cumulative survival |
|---|---|---|---|---|
| 3 | 9 | 1 | 8/9 | 89% |
| 4 | 8 | 2 | 6/8 | 67% |
| 5 | 5 | 2 | 3/5 | 40% |

The two-year-old server does not count in the line for 3, because it has not got there yet. The one in use at four years counts in the line for 4 and leaves the sum afterwards. Survival falls below half at five years. That is the median life, and it sits almost a year above the naive average.

Ten machines do not authorise certainty. They authorise a better conversation: "about two thirds get past four years, and we do not yet know what happens after six". The last part of the sentence matters. Where there are no data, the estimate should say so.

## Dividing by what: the capacity that exists or the one that was used?
Once the year's expense is known, a platform has to divide it by something to reach the cost of each unit. The choice of divisor changes everything, and the standard does not settle it.

Take 100 of yearly expense and capacity for 1,000 units. The teams use 400. Dividing by use, a unit costs 0.25. Dividing by capacity, it costs 0.10, and 60 of idleness is left with a name of its own. If the price charged is 0.25, a team with an alternative at 0.15 leaves. With 100 fewer units, the price goes to 0.33, and the next team does the same sum. The platform empties by arithmetic, without anyone having decided to close it.

A 2024 dissertation at the Federal University of Ceará built a pricing system for the private cloud of the city of Fortaleza, in Brazil. It treats depreciation as one of the main indirect costs and only reaches the price after surveying the data centre's capacity and distributing it among the services [@alcoforado2024, p. 38, 84-89]. The order matters: whoever starts with capacity can see what is standing still.

Idleness has an owner, and it is almost never the people who use the platform. Whoever bought for five years of growth paid for space on purpose. Show it on a separate line, with the date on which it should be filled. How to share common costs without starting a fight is in [aula:showback].

## The age of the fleet, in one division
There is a measure that any team can take from the register. Divide accumulated depreciation by the cost of the assets. In equal parts, the result is the average fraction of life already gone, weighted by cost. A fleet with a five-year life, bought in equal batches every year and counted at year end, sits at 0.6. If it is at 0.85, renewal has been put off, and a large expense is on its way.

The measure inherits the errors of useful life. If the period is too short, the fleet looks older than it is. If assets already switched off are still in the register, the same. So it opens a conversation and does not close it: before asking for funding on its basis, check a sample of twenty items on the data centre floor.

## In a bank, the method is not a choice
CPC 27 offers several methods. For banks, the rule of Brazil's National Monetary Council is tighter: depreciation of property in use is the depreciable amount divided by the useful life, **in a straight line**, from the moment the asset is available [@cmn4535, art. 6, § 3]. Significant components are separated, and the estimates are reviewed at the end of each financial year or when they change materially [@cmn4535, art. 6, §§ 2 and 4].

People who move from industry to a bank often bring the argument about method with them. There, the conversation that remains is about useful life and parts. Brokers, distributors, consortium managers and payment institutions have their own rule and are outside this resolution.

## Inflation eats the instalment
Depreciation adds up the pounds that left at the purchase. With inflation, five instalments of 20 do not buy back what 100 bought. At 5% a year, the five, taken at the end of each year, are worth 86.6 in money of the day of purchase. And equipment that keeps pace with inflation will cost 127.6 when the time comes to replace it.

Brazil has dealt with this inside the balance sheet before. Inflation adjustment of financial statements was revoked in 1995, and the law came to forbid any system of that kind, including for company law purposes [@lei9249, art. 4]. The cost stays in money of the day of purchase.

Computing equipment often offsets part of the effect, because the price per unit of capacity falls. Buildings, generators and cooling have no such relief. In a ten-year plan for a data centre, budget for replacement at the expected price, item by item, and not at accumulated depreciation. The same limit applies to tax: Doms and colleagues show that deductions fixed in money become too small when inflation rises [@doms2003, p. 3].

## When does the life of software that is never finished begin?
A server arrives in a day. A system receives a new version on Tuesday. Boštjan Kežmah and Tina Beranič, of the University of Maribor, came to this problem while trying to help experts who value software. They found studies on *duration* and almost nothing on the *beginning* [@kezmah2026, p. 1-2].

Their example shows the size of the hole. A management system with a life of ten years is valued in 2026. Counted from its launch in 2015, the remaining life is negative. Counted from the major rework of 2021, it is five years [@kezmah2026, p. 6]. The program is the same, and so is the valuation date.

For published accounts, the standard settles the first point: available for use [@cpc04, item 97]. The second, knowing when an improvement is a new asset, calls for judgement. A working rule, which is the lesson's: if you can describe what the system now does that it did not do before, and if that has a separate cost, treat it as a candidate for a new component, with its own date and life. If the description is "it keeps working", it is maintenance. The recognition criteria are in [aula:ativo].

## How long a program lasts
The same paper gathers what research has measured, and the numbers are larger than accounting policies [@kezmah2026, p. 5].

| What was measured | Result |
|---|---|
| mainframe programs, Japan, 1992 | average life of about 10 years, with a deviation of 6.2 |
| integrated management systems, 2016 | about 14 years in the organisation |
| applications followed in case studies, 2009 | 38% to 57% survived between 4 and 10 years |

On the other side, Microsoft declares three years for programs developed or acquired for its own use [@microsoft2023]. The Brazilian tax authority accepts a minimum of five [@rfb2021, p. 26 of the file].

How can something last ten years and be amortised in three? There is an honest explanation: what lasts ten years is not the program that was paid for. After ten years of versions, little of the first is left, and each version had its own cost. And there is a less honest one: a short period is prudent and nobody asks. The deviation of 6.2 years around an average of 10 also warns that using the average for one specific system is a guess dressed as a calculation.

## The tax table and real life
In Brazil, the tax authority accepts a period of five years for computers and peripherals, at 20% a year, and a minimum of five for software [@rfb2021, p. 26 of the file]. The company may use another rate if it proves that it suits the condition of the asset [@rfb2021, p. 36 of the file]. If accounting depreciation is lower than the accepted one, the difference may be excluded in the tax calculation, without touching the balance sheet [@rfb2021, p. 27 of the file]. The document we read is the 2021 edition of the questions and answers; check the current edition before using it.

There are, then, two sums, and they were made not to mix. Research shows that they do mix. I return to this in the next part.

Accelerated depreciation is a third sum. Law 14,871, of 2024, authorised the Brazilian government to allow, for new machinery and equipment in activities defined by decree, a deduction of up to 50% in the year of installation and up to 50% in the next. The text covered assets acquired until 31 December 2025, with separate rules and longer dates for ships and support vessels [@lei14871, arts. 2 and 2-A]. In December 2026, anyone planning to buy servers should not count on this rule unless the tax team confirms that another is in force.

## Replacing early or late: the same square root, now with carbon
An accounting useful life is a forecast of replacement. But when is it *worth* replacing? The classic answer balances two costs: that of buying, which weighs less the more years it serves, and that of running something that has fallen behind, which grows with age.

::: teorema Replacement interval
If each replacement costs $E$ and running equipment that is $a$ years old costs $k\,a$ a year more than running the newest, the average yearly cost of replacing every $T$ years is $E/T + kT/2$, and the minimum is at $T^* = \sqrt{2E/k}$.
:::

::: demonstracao
The extra accumulated in one cycle is $\int_0^T k\,a\,da = kT^2/2$. Adding $E$ and dividing by $T$ gives the expression. The derivative $-E/T^2 + k/2$ is zero at $\sqrt{2E/k}$, and the second derivative is positive.
:::

Ankur Sharma and colleagues reached the same root counting carbon instead of money. $E$ becomes what is emitted in making the server, and $k$ the yearly gain in efficiency of new models. Their model ignores failures and differences between workloads, and they say so [@sharma2025, p. 1-2]. For one line of servers, they cite estimates of 996, 888 and 794 kilograms of carbon in manufacture, over three generations [@sharma2025, p. 1].

```svg alt="Three curves. The carbon of manufacture falls with the interval; that of running old equipment rises; the total makes a valley with its floor at five years" legenda="The pink curve is the sum. The floor is wide: four or six years nearly tie with five. On the left, the curve climbs fast."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 30V232H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M90.8 46.0L98.4 62.6L106.0 75.4L113.6 85.5L121.2 93.6L128.8 100.1L136.4 105.3L144.0 109.6L151.6 113.1L159.2 115.9L166.8 118.1L174.4 119.9L182.0 121.3L189.6 122.4L197.2 123.1L204.8 123.6L212.4 123.9L220.0 124.0L227.6 123.9L235.2 123.7L242.8 123.3L250.4 122.8L258.0 122.2L265.6 121.5L273.2 120.7L280.8 119.8L288.4 118.9L296.0 117.8L303.6 116.7L311.2 115.6L318.8 114.4L326.4 113.1L334.0 111.8L341.6 110.5L349.2 109.1L356.8 107.7L364.4 106.3L372.0 104.8" fill="none" stroke="#f472b6" stroke-width="4"/><path d="M90.8 63.2L98.4 82.0L106.0 97.0L113.6 109.3L121.2 119.5L128.8 128.2L136.4 135.6L144.0 142.0L151.6 147.6L159.2 152.6L166.8 157.0L174.4 160.9L182.0 164.5L189.6 167.7L197.2 170.6L204.8 173.3L212.4 175.8L220.0 178.0L227.6 180.1L235.2 182.0L242.8 183.8L250.4 185.4L258.0 187.0L265.6 188.5L273.2 189.8L280.8 191.1L288.4 192.3L296.0 193.4L303.6 194.5L311.2 195.5L318.8 196.5L326.4 197.4L334.0 198.2L341.6 199.1L349.2 199.9L356.8 200.6L364.4 201.3L372.0 202.0" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M90.8 214.7L372.0 134.8" stroke="#facc15" stroke-width="2.5" stroke-dasharray="3 5"/><circle cx="220" cy="124.0" r="7" fill="#34d399"/><text x="220" y="108.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">five years</text><text x="106" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="144" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="182" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="220" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="258" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="296" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="334" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="372" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="119.3" y="44" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">total</text><text x="269.4" y="215.26" font-size="15" fill="#6aaeff" text-anchor="start">making it</text><text x="379.59999999999997" y="184.48" font-size="15" fill="#facc15" text-anchor="end">running it</text><text x="217" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">years between replacements</text></svg>
```

The chart uses an $E$ of 1,000 kilograms and a $k$ of 80 kilograms a year, an invented number. The best plan is to replace every five years. Notice the floor of the curve: replacing at four or six costs about 2% more. Replacing at three costs 13%. **Close to the best point, a one-year mistake hardly matters; a large mistake on the short side costs more than the same mistake on the long side.** A dissertation on city buses, with real maintenance data, saw the same asymmetry: bringing the replacement forward cost more than delaying it by the same time [@boudart2011].

The accounting life enters nowhere in this sum. If the best interval is six and the plan said four, correct the plan.

# quebre
## The clock that started early has a sibling: the clock that never started
The mistake in the short part is to begin too soon. The more common one in large projects is the opposite: the system is already in use, and its cost is still in the account for work in progress. While it stays there, nothing is depreciated.

The incentives favour delay. The team still has loose ends and hesitates to declare it ready. The year's profit is grateful. The standard's test is another: is it in place and able to work as intended? A system that has served customers for six months, with twenty improvements in the queue, is ready. The improvements are a matter of their own.

A short list solves much of it: every month, the items in progress for more than ninety days, each with a name and the answer to "is anyone using it yet?". In Brazilian banks there is an outer limit: amounts recorded as assets in progress whose investment does not materialise within three years have to be reclassified [@cmn4535, art. 3].

## The copied useful life
Thaís Alves da Silva and Paloma Quadros followed 50 Brazilian companies with large investments in fixed assets, from 2007 to 2017. The new standard, of 2010, required useful life to be estimated from economic reality and reviewed every year. In 2017, on average 26.1% still seemed to use the tax rates. And in no one-year interval did more than half change any rate [@silvaquadros2020, p. 74, 86].

The authors draw a restrained conclusion: this *may* mean that the review was not done. An equal rate also appears when someone reviews and confirms. The study observes the published rate, not the meeting that decided it. Even so, in ten years of changing technology, confirming the same number every time calls for a good story.

The case in technology is similar and quick to find. Open the asset register and look for "computers: 5 years". Ask where it came from. If the answer is "from the table", the company is using a tax rule as an engineering forecast.

## What companies tell, and what they leave out
Outside readers depend on the notes to the accounts. Joice de Oliveira and Rafael de Souza checked, with a list of 17 items, what 49 companies of Brazil's main stock index disclosed about fixed assets in 2016. None met them all. The best six reached 14, and 18 companies stayed at 10 or fewer [@oliveirasouza2019, p. 70]. Belonging to a higher governance level of the stock exchange did not mean disclosing more [@oliveirasouza2019, p. 71].

The count treats all items as equal, and that is a limit: missing a detail about assets held for sale does not weigh as much as missing the useful life. Even so, the picture explains why public debates about the life of equipment go round in circles. People argue about a number whose origin was not published.

Inside a company, the problem has a cheap solution. Publish to the departments the useful life adopted, the real age at retirement and the date of the last review, one line per equipment family. The people who use the platform become able to ask.

## Who changes the useful life, and when
Scott Keating and Jerold Zimmerman classified changes in depreciation policy on three axes: whether it is a change of method or a revised estimate, whether it raises or lowers profit, and whether it applies to new assets only or to all. Companies that adopted profit-raising changes of method for *all* assets performed worse than those that changed only the new ones [@keating1999].

It is a good test to carry in your pocket. A real technical change tends to start with the assets that changed. A change that covers everything, raises profit and arrives in a difficult year deserves more questions. Deserving a question is not being guilty: the study shows an association, and we read only the abstract.

Do the changes in the server table pass this test? Amazon shortened the life of *part* of the fleet and gave a specific reason, against its own profit. Microsoft lengthened everything at once, in favour of its profit, with a plausible reason. The test does not decide. It says where to ask for data: average retirement age, by generation of equipment.

## A documented case: the lorries that grew younger
Waste Management was, according to the accusation itself, the largest waste services company in the world. In 2002, the securities regulator of the United States sued its main executives. According to the complaint, profit was inflated by 1.7 billion dollars, and one of the techniques was to tamper with depreciation [@sec2002, paragraphs 1 and 2].

The design is instructive. The units that ran the lorries used a life of **eight years and no value at the end**. Head office made an adjustment on top, with other assumptions: in 1993, **twelve years and 30 thousand dollars at the end**. The units were not told [@sec2002, paragraph 40]. In each of the nine years between 1988 and 1996, the useful life or residual value of some category changed, *always* lowering the expense, most often in the last quarter [@sec2002, paragraph 48].

The external auditors asked for a single, full study of the life and value of the equipment. The leadership refused. When the 30 thousand had to be justified, a page-and-a-half memorandum was ordered, with its conclusion set in advance. In 1995, the unit's controller began a real study. The results contradicted head office's numbers. According to the complaint, the research was ordered to stop and the copies to be destroyed [@sec2002, paragraphs 49 to 51].

One paragraph matters to people who make systems. The company amortised its two largest programs over **ten and twenty years**. The auditors repeatedly recommended a shorter period, because of obsolescence. Each year, the leadership refused the adjustment [@sec2002, p. 13 of the file].

What you have read is the prosecution's version. Part of the cases ended in settlement, and a settlement is not the same as a conviction. What the complaint describes, however, gives a list of signals that serves anywhere:

- head office and operations use different lives for the same asset;
- the changes all go in the same direction;
- they arrive at the end of the period;
- the justification is written after the number;
- an uncomfortable study is interrupted.

Compare it with the sheet in the next part. Each of its fields exists so that one of these signals becomes visible.

## Does the method change investment? Three studies, three strengths
| Study | How it was done | Result | What it does not settle |
|---|---|---|---|
| Jackson, 2008 [@jackson2008] | an experiment with managers | a larger balance reduces replacement | a laboratory decision, with nobody's own money |
| Jackson, Liu and Cecchini, 2009 [@jackson2009] | data from companies in the United States | those that depreciate faster invest more; those that move to equal parts invest less afterwards | the choice of method is not drawn by lot |
| Marques and others, 2023 [@marques2023] | 36 companies of Brazil's Novo Mercado, 141 observations, 2010 to 2014 | higher depreciation rates come with more investment | all use equal parts; the rate depends on the type of asset |

The order of the table is that of causal strength. In the experiment, only the method varied. In the second, there is a before and after. In the third, the design itself allows the reverse reading: a company that invests heavily in technology has more short-lived assets and so a higher average rate. Investment would cause the rate. The authors speak of association, and that is how it should be cited [@marques2023, p. 1, 9-10].

Together, the three support a modest sentence: the way a past cost is presented influences decisions about the future, clearly in the laboratory, and in companies in a way compatible with that.

## Why almost everyone uses equal parts
The standard offers three methods and asks for the one that best describes consumption. In the Brazilian sample of the table, **every** company used equal parts [@marques2023, p. 10]. In the United States, Jackson and colleagues saw companies swap faster depreciation for equal parts over two decades [@jackson2009]. It is unlikely that the consumption of factories, networks and computers has the same shape everywhere.

Three explanations compete. The first is practical: a single method that is quick to check is worth what is lost in precision. The second is about interest: equal parts show more profit in an asset's first years than the faster alternative does, and those who decide are often judged in those years. The third comes from the sociology of organisations. When in doubt, companies copy their neighbours and what the auditors already know. Silva and Quadros use this theory to read the persistence of the tax rates, and find no statistical difference between sectors [@silvaquadros2020, p. 87, 89].

All three can be true at the same time, and they call for different answers. If it is practicality, fine, and the effort goes into useful life. If it is interest, a change of method needs someone without a bonus in the room. If it is copying, a single question in the meeting already helps: "what evidence of our own supports this?".

## "It has not finished depreciating"
The sentence confuses two sums. Suppose a machine with a balance of 40 that can be sold today for 5. Keeping it costs 30 a year. A new one costs 60, lasts three years and costs 5 a year to run. The numbers are invented, with no tax or interest.

| Over three years | Keep | Replace |
|---|---|---|
| buy | 0 | 60 |
| run | 90 | 15 |
| sell the old one | 0 | −5 |
| **cash** | **90** | **70** |
| write-off that shows in the results | no | 35, in the year of the replacement |

Replacing saves 20. The balance of 40 appears on no cash line: it was spent years ago. What it does is produce an accounting loss of 35 in the year when somebody had the courage to decide. That is the line that holds the hand back.

There is one true exception. The write-off may affect tax, and tax is cash. Ask the tax team for that number and put it in the table. All the rest is past.

The organisation can help. If the person who proposes the replacement carries the loss in their appraisal, and the one who bought badly has already left, the incentive is to stay silent. Showing the write-off separately, with the date of the original purchase, costs one line and changes the conversation.

## How long do artificial intelligence cards last?
In December 2025, Mihir Kshirsagar, of Princeton University, argued that plans of five to six years for accelerator cards are too long. He cites a fall of about 70% in the hourly rental of one model, from more than 8 dollars to around 2.50. He argues that each generation yields far more per watt, and that, where energy is the limit, the old card loses its place at the socket. He also records the industry's reply: cards that leave the training of large models go to smaller tasks, and the second-hand market would sustain the period [@kshirsagar2025].

Weigh the two positions with what this lesson already has.

*For the criticism*: what was seen with personal computers, and the fact that Amazon shortened the period for part of its fleet citing this reason.

*Against it*: the fall in rental measures price, and accounting depreciation spreads cost over use. An asset can lose 70% of its price and go on serving the company that bought it. Besides, a peak price, in a time of shortage, is a starting point that exaggerates the fall.

*What would decide it*: the distribution of the age at which the cards go out of service, and how much cash they generate in the fourth and fifth years. The companies have these data. They do not publish them.

The Princeton text is an informed opinion piece, without peer review, and the author warns that prices in this market are far from transparent. The lesson for anyone buying cards is not to wait for the debate to end: write down the assumption, the date on which it will be checked and the signal that overturns it.

## Who pays twice, and who goes without
Depreciation also distributes power. In services with a regulated tariff, users of the network pay back the investment over the life of the asset. Brazil's electricity regulator argued in 2011 that consumers should not pay a return on what they have already paid for in full. The same dissertation that measured these assets defends the other side: the company remains responsible for operating them, with risk and no return [@silva2013, p. 31-32].

Both positions are partly right. And the rule produces an incentive that nobody asked for: to replace what still works so that it earns again. The bill reaches the tariff.

Inside companies there is a more discreet relative. A short useful life for personal equipment sends good laptops out early. Where they go is a decision, not a detail: donate, resell with the data erased, reuse in another team. The accounting life has ended. The object's has not. Whoever sets the replacement policy also sets how much electronic waste is produced and who could have used the machine.

## The incentive that shrank under revision
Does accelerated tax depreciation work? Eric Zwick and James Mahon studied two rounds in the United States with data from more than 120 thousand companies. A 2014 version of the work estimated average increases of 17.3% and 29.5% in investment [@zwick2014]. The 2016 version estimates 10.4% and 16.9%, comparing assets that qualified with assets that did not [@zwick2016].

The effect is still large and became about 40% smaller. This is science working, and it is a reason never to cite a discussion paper as if it were the last word. The comparison changed between versions, so the numbers do not measure exactly the same thing.

One piece links tax and accounting. Companies respond when the benefit comes as cash now [@zwick2014]. Jesse Edgerton proposes that they respond *less* than they might because the benefit does not appear in published profit: a tax credit, which appears, had more effect than accelerated depreciation, which does not [@edgerton2011]. The idea fits the rest of this lesson. The money is real in both cases. One of them has a line in the report that everybody watches.

## When the plan breaks, the loss arrives in company
If the asset is worth less than its balance, the impairment test requires the loss to be recognised. Flávio Riberi examined 253 Brazilian companies, from 2008 to 2018. Losses of this kind appeared together, in the same period, with other loss estimates, such as stock and bad debts [@riberi2020].

Two readings live side by side. The economy worsened, and everything worsened together. Or the company chose a bad year to clean the entire house. The study does not separate the two conclusively.

For the technical team, the consequence is direct. If the platform is going to be abandoned, speak up when you *know*, not when it is convenient. A useful life revised in time spreads the effect. A useful life defended until the last day becomes a loss all at once, and the question becomes since when you had known.

# agora
## A useful life sheet that stands up to questions
The example is the Serra Clara co-operative's, which is fictional.

| Field | Completed example |
|---|---|
| asset, and parts with a life of their own | collection server; battery separately |
| ready for use on | 1 October 2026, test signed |
| proposed life | 48 months; battery, 24 |
| evidence 1: support | manufacturer ends it in October 2030, page consulted on 26 September |
| evidence 2: history | of the 12 previous servers, 10 left between 44 and 53 months |
| evidence 3: plan | decision record foresees a new generation in 2030 |
| value at the end | 10, based on three recent sales |
| what would shorten it | a change in the sensors' protocol |
| what would lengthen it | an extended support contract |
| next review, and who calls it | December, technology coordination |

The field that nearly everyone skips is the second piece of evidence. A history of twelve machines is small and is already worth more than an inherited table.

Do not use the sheet for low-value assets bought in quantity. Group them by family and review the family.

## How to talk when the useful life is uncomfortable
A change of period has winners and losers inside the company. Three sentences help.

"The manufacturer's date changed in March. I am bringing it now, to spread the effect over more months." It shows that early notice protects the listener.

"I am not proposing a number for the results. I am telling you how long this will serve." It separates the evidence from the consequence.

"If we decide to keep the period, on what date do we look again, and what fact would change our minds?" It turns a disagreement into a commitment that can be checked.

If someone asks for the evidence to be redone to fit the results, record the request and what you handed over. Go to the integrity channel if they persist. The WorldCom case, in [aula:capex], shows why this matters.

## Six questions for examining a useful life that already exists
Use them in a one-hour meeting, with accounting, operations and architecture in the room.

1. **When was this number decided, and by whom?** If nobody knows, the answer is "it was never reviewed".
2. **Does operations use the same number?** Ask the people who replace the parts how long they last.
3. **In which direction were the last three changes?** A mixture is good news.
4. **What happened to the assets that left before their time?** Count how many there were and how much balance remained.
5. **What fact would make us change the number tomorrow?** If no such fact is possible, the number is not an estimate.
6. **Who gains if the number changes?** Ask without accusing, and write down the answer.

The meeting ends in one of three ways: keep it, with the evidence attached; change it, with the date; or investigate, with someone responsible and a deadline. "We shall see" is not an ending.

## Exercises
::: exercicio 1. A sum with a broken start
A system of 180 becomes available on 1 May, with a life of 36 months and no value at the end. Users come in on 1 July. Give the amortisation of each calendar year.
:::

::: solucao
It is 5 a month, and the clock starts in May, when it becomes available. Year 1: 8 months, 40. Years 2 and 3: 60 each. Year 4: 4 months, 20. Sum: 180. Anyone who started in July charged 30 in the first year and left an extra 10 on the balance sheet.
:::

::: exercicio 2. A review halfway through
A server of 240, with a four-year life and no residual value, has completed two years. The team shows that it will serve for four more. Work out the yearly expense from now on. Then do the same for the case in which it will serve only one more year. Explain why the two changes are not symmetrical.
:::

::: solucao
The balance is $240 - 2 \times 60 = 120$. With four more years, 30 a year. With one more, 120 at once.

The balance is the same, and the divisor changes. Lengthening spreads a fixed amount over more years, and the expense halves. Shortening concentrates the same amount, and it doubles. The expense is proportional to $1/n$, a curve that climbs fast when $n$ approaches zero. That is why late bad news hurts more than late good news pleases.
:::

::: exercicio 3. Prove that delaying saves nothing
Show that, without tax, putting off by $m$ months the start of depreciation of an asset with life $n$ does not change the sum of the expenses, and say what it does change. Use the value theorem to complete the argument.
:::

::: solucao
The sum of the instalments is always cost minus residual value, because the balance starts at the cost and ends at the residual value. The delay shifts the instalments. In the $m$ months, profit is higher by $m(C-R)/n$, and so is the balance. In the final months, profit is lower by the same total.

By the theorem, the sum of the discounted residual incomes equals the present value of the cash minus the cost, for any sequence of balances that ends at zero. The delayed sequence is one of them. The value is the same. What changed was the information: for $m$ months, readers of the report saw intact an asset that was already being used up.
:::

::: exercicio 4. Comparing old and new without illusion
A platform has a balance of 10 and generates 30 a year of net operating benefit. Its depreciation is 10 in this last year. A new one costs 200, serves eight years and generates 65 a year. The old one's accounting return is $(30-10)/10 = 200\%$. The new one's in the first year is $(65-25)/200 = 20\%$. The old one can run for two more years, with the benefit falling to 20 and then 10. What is the right comparison? Assume 10% a year.
:::

::: solucao
The two percentages divide by balances that cannot be compared. The question is: replace now or in two years' time?

Think of what the new one yields each year once its cost has been paid. The factor that turns 200 today into eight equal instalments at the end of each year, at 10%, is 0.1874, which gives 37.5 a year. The new one's yearly gain is $65 - 37.5 = 27.5$. The old one yields 20 next year and 10 the year after, both below 27.5. The replacement is worth making now. If the old one yielded 30 next year and 20 the year after, it would be worth waiting a year.

The rule that comes out: keep the old one while the *next* year's benefit exceeds the new one's yearly gain. The book balance did not come into it.
:::

::: exercicio 5. Two numbers for the same lorry
A vehicle costs 150 thousand. Operations depreciates it over eight years, with no value at the end. Head office adjusts to twelve years, with 30 thousand at the end. (a) Work out the yearly expense in each case and the reduction. (b) Suppose it goes out of service in the eighth year and is sold for 5 thousand. What is the loss in the year it leaves, on head office's sum? (c) What would you ask for in order to decide between the two numbers?
:::

::: solucao
(a) Operations: $150/8 = 18.75$ a year. Head office: $(150-30)/12 = 10$. The expense falls 46.7%.

(b) After eight years, head office's sum has a balance of $150 - 80 = 70$. The sale brings 5. The loss is 65 in a single year. The 8.75 a year that did not show, over eight years, adds up to 70. The gap to 65 is the 5 from the sale, which operations did not expect. The entire cost came back, on the worst day.

(c) The real retirement age of the last vehicles, with the distribution and not only the average. The price of recent sales by age. The maintenance cost by year of use, which says whether keeping them is worthwhile. And the date on which each assumption was written, compared with the date on which the number was used.
:::

::: exercicio 6. Qualifying question: Banco Alameda's fleet
Banco Alameda is fictional, and the amounts are invented. It has 1,000 servers, bought two years ago for 60 million pounds, with a useful life of four years and no residual value. Finance proposes moving to six years, "like the big cloud companies". The data:

- History of the previous fleet: 8% left by the third year, 35% by the fourth, 70% by the fifth and 100% by the sixth.
- The manufacturer ends support at the end of the fifth year. There is a paid extension at 9% of the original price a year.
- New servers use 40% less energy for the same work. Energy for the fleet costs 5 million a year.
- The move to six years would raise the year's profit by 7.5 million. The leadership bonus is calculated on profit.
- The operations team, of six people, says that two of them handle the failures, at night.

Recommend a treatment and defend it. What would you take to the finance team and to the audit committee?
:::

::: solucao
**Check the number.** Current balance: $60 - 2 \times 15 = 30$. With four years remaining, the expense falls from 15 to 7.5, and profit rises by 7.5. It is right.

**What the history says.** The average age at retirement lies between four and five years. Assuming departures in the middle of each interval, with the first group at 1.5 years: $0.08 \times 1.5 + 0.27 \times 3.5 + 0.35 \times 4.5 + 0.30 \times 5.5 = 4.29$. Six years is the age of the *last* machine, not the average one. The cloud companies argument does not hold: they have different software, a different scale and a different replacement policy.

**First defensible answer: five years for all.** It matches the support and falls within the range of the history. The expense becomes $30/3 = 10$ a year. The rise in profit is 5, and the justification is technical.

**Second defensible answer: keep four and separate.** If the policy is to replace in the fourth year, the useful life is that of the policy. If part of the fleet goes to light tasks, that part can have a longer life, with a list of the servers by name.

**If someone insists on six.** You have to add the support extension, 5.4 million a year from the sixth year, the energy that is not saved, up to 2 million a year, and the night work of two people. Some of these costs do not appear on the depreciation line, and the request needs to show them together.

**To the audit committee.** Report that those who benefit from the change are proposing it. This is not an accusation. It is the reason to ask that the history and the decision be reviewed by someone who does not receive the bonus.

**Marking criteria.** The revision sum, 15 points. Use of the history as a distribution and not as a maximum, 25. Separation between replacement policy and physical capacity, 15. Costs outside the depreciation line, 20. Conflict of interest handled with respect and sent to the right place, 15. Review conditions, 10.
:::

## A small, feasible research plan
**Question.** In one organisation, how far is the accounting useful life of servers from the real age at retirement?

**Data.** The equipment inventory, with entry and exit dates, and the accounting register. Ask for authorisation and remove people's names.

**Method.** Estimate the survival curve with the Kaplan and Meier method, which makes use of machines still running instead of discarding them. Compare the median with the accounting life, by equipment family.

**Threats.** Machines leave because a contract ended, not because of wear. The inventory may record the exit months later. One organisation does not represent the others. And the accounting policy may *cause* the replacement: if everyone replaces when the balance reaches zero, the match between the two curves does not validate the useful life. Compare with assets whose period changed halfway.

# lembrar
## What is in dispute now
**How long artificial intelligence equipment lasts.** One of the largest buyers shortened the period for part of its fleet in 2025. Other periods remain long. Outside readers cannot check either, and that is the centre of the problem: what is missing is published data, not theory.

**Whether depreciation informs or only tidies up.** On one side, the tradition of Thomas: an allocation that cannot be verified. On the other, Lane and Willett: an estimate that can be good or bad. This lesson's position lies in the middle. Useful life can be verified after the fact, and hardly anyone goes back to verify it.

**Whether a tax incentive should appear in profit.** If Edgerton is right, a benefit hidden from the results yields less investment per pound of tax given up. It would be a rare case in which accounting changes how well a law works.

**Whose estimate it is.** The standard asks management to estimate. Operations knows. Accounting records. The case of the lorries shows what happens when the three use different numbers and one of them does not say so. There remains a question of organisational design that we did not find studied: does useful life get better when the people who propose it are those who operate, even if they have an interest in replacing early?

## Open problems, and how to investigate them
::: aberto Where does the life of evolving software begin?
Kežmah and Beranič treat the question as open and warn that the empirical basis probably does not exist [@kezmah2026, p. 1-2].
**Method:** take systems with a complete version history and measure how much of the original code and functions survives each year.
**Data:** repositories more than ten years old, preferably with cost recorded by version.
**Threat:** code that survives is not the same as benefit that survives; a small old rule may be worth more than everything that changed.
**What would change the conclusion:** if the survival of source code predicts the system's retirement date, it can serve as a basis for useful life.
:::

::: aberto Does the yearly review really happen?
The Brazilian study sees rates standing still and does not know whether there was a review.
**Method:** interview those who decide, in companies with unchanged rates and with changing ones, and ask for the document of the last review.
**Threat:** those who did not review have a reason not to answer.
**What would change the conclusion:** documents with new technical evidence in companies with unchanged rates would show that stability can be a decision.
:::

::: aberto Does the book balance delay replacements in technology?
The experiments use generic equipment, and the Brazilian data show an association.
**Method:** compare the replacement date of identical servers in units with different accounting lives, after mergers or policy changes that nobody there chose.
**Threat:** a merger changes budget and people at the same time.
**What would change the conclusion:** equal replacement dates with very different balances.
:::

## What to take away
Depreciation spreads a past cost. It does not put money aside, it does not measure price and, without tax, it does not alter the value of a project.

Useful life is a forecast, and forecasts can be checked. An organisation that records when each asset came in and went out knows more than any table.

To decide on a replacement, look ahead: cash, risk, people and carbon. The amount on the balance sheet tells you where you came from.

The accounting and tax treatment of a real case belongs to someone qualified, with the documents in hand.
