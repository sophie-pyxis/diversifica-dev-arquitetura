# ideia
## One abbreviation, five questions
CAPEX stands for capital expenditure and OPEX for operating expenditure. In a meeting they sound like names of things. In practice they are answers, and the question changes with the person asking.

| Who is asking | What they call CAPEX | Where the rule comes from |
|---|---|---|
| accounting | cost recognised as an asset | CPC 27, CPC 04 and CPC 06, aligned with IAS 16, IAS 38 and IFRS 16 |
| cash flow | a payment that resulted in a recognised asset | CPC 03, item 16, aligned with IAS 7 |
| internal budget | the pot with its own approval | company policy |
| public budget | capital spending | in Brazil, Law 4,320, art. 12 |
| tax | spending that is not deducted all at once | the tax law of each country |

The same payment can get different answers on each line. A cheap laptop often goes straight to expense under company policy, although it lasts for years. A project approved from the investment pot can become an accounting expense, because the standard found no asset at all. The conversation that goes wrong nearly always mixes two lines of the table without saying so.

::: definicao Recognising an asset
Under CPC 27, the cost of an item of property, plant and equipment is recognised as an asset if, and only if, it is probable that future economic benefits associated with it will flow to the entity and the cost can be measured reliably [@cpc27, item 7]. The item is tangible, held for use, and expected to be used for more than one period [@cpc27, item 6]. For an intangible, there is an extra demand, **control**: the power to obtain the future benefits and to restrict other people's access to them [@ifric2021].
:::

The standard speaks of what an entity *must* do. When the criteria are met, capitalising is not an option; when they are not met, it is not an option either. The apparent choice lives in the judgement that the criteria call for: what is probable, what is reliable, what counts as one item. The standard itself warns that it does not set the unit of measure, and that grouping small items may be appropriate [@cpc27, item 9].

## The border was born on the railways
The distinction became urgent when companies appeared that spent fortunes before selling the first ticket. Britain began to regulate railways in 1840 and reached a law that standardised their accounts in 1911. John Glynn opens his article by asking why that took more than eighty years, counting from the first commercial railway [@glynn1984].

One debate of the time sounds current. Many railways kept the line in good order, charged each replacement as an expense and recorded no depreciation. Richard Brief gathered the reactions of accountants of the period. One of them, in 1885, described the practice as a temptation for directors to manipulate the accounts for their own ends [@brief1966, note 12]. The suspicion that the border between capital and expense serves whoever draws it is therefore at least 140 years old.

Two court cases show the criterion that survived. The **Highland Railway** replaced iron rails with heavier steel ones on a line it had recently absorbed. In 1889 the Scottish court saw an improvement: the line could now carry larger and faster trains. **Rhodesia Railways** relaid 74 miles of worn track. In 1933 the court saw a repair, because the line went back to what it had been and did nothing it had not done before [@hmrc2026].

There is a fine detail in the first case. The company asked to treat as capital only the price of the *additional* weight of the rails, and not the whole job [@hmrc2026]. The line between improvement and repair ran through the middle of a single piece of work. Swap rails for software: updating a library so that everything keeps working resembles Rhodesia. Rewriting a module to serve ten times more people resembles the Highland. Most real projects bring both on the same invoice, and the honest work is to separate them.

These are British tax cases. They help us to think, and they decide nothing for a Brazilian company.

## The law tried to define it, and warned that the definition does not close
British courts worked on this question for more than a century, because tax depends on it. The journey teaches more than the result.

In 1910 a case about a new rubber plantation was decided. Only one seventh of the trees were producing, and the tax authority wanted to treat as capital six sevenths of the spending on weeding and supervision. The judge refused with a comparison: nobody would forbid a dairy farmer to deduct the cow's feed because she was not in milk at that time of year [@hmrc35305]. Looking after what does not yet pay is still looking after. Keep the cow in mind for when the WorldCom case arrives.

The same case produced a first attempt at a rule: capital is what is spent once, and expense is what comes back every year. The very manual that reproduces it says that it is too simplistic and, on its own, of little use [@hmrc35305].

In 1925 came the most quoted formula. Spending made once, *with a view to creating an asset or an enduring advantage* for the business, is in principle capital. And in 1921 a judge had recalled that the separation between fixed and circulating capital comes from Adam Smith: fixed is what earns while it stays with its owner; circulating is what earns by changing hands. Since then, he said, nobody had managed to draw the line much more precisely [@hmrc35010].

The British tax authority's manual closes with a warning that holds for any spreadsheet: it is not possible to make one list of things that are capital and another of things that are expense. What is capital in one person's hands may be expense in another's [@hmrc35010]. The corridor rule "cloud is OPEX" is exactly the list it says does not exist.

On software, the same source looks at function and time. A licence paid for in one go tends to be capital if the program is a tool of the business for several years, and inspectors accept expense when the expected life is under two years [@hmrc35805]. On a website, it uses a good image: building the shop window is capital; changing the display is expense [@hmrc35815]. These are another country's tax rules. The question they ask travels well: *is this the window or what is in it?*

## Three theories for the same sum
Why not charge everything to expense and end the argument? There are three answers, and they disagree where it hurts most, in the cloud.

**Match cost with benefit.** A cost should appear in the periods in which it helps to earn income. If configuring a service will be useful for five years, spread it over five years.

**Portray controlled resources.** The balance sheet is a list of resources. If the company controls nothing after the spending, there is nothing to list, even if the spending helps for years.

**Prudence under uncertainty.** If the return is too uncertain, charge the cost now. Stephen Penman and Xiao-Jun Zhang describe this as the working rule for research, advertising, training and much of software development. They show the side effect: the investment vanishes from the balance sheet, and the accounting return rises later, because the denominator has become small [@penman2015, p. 3-6].

Now the test. A company pays 300 to configure software that it reaches by subscription and does not own. The first theory says to spread the cost. The second says there is no controlled resource and sends it to expense. The IFRS interpretations committee followed the second in 2021: the customer often recognises no asset, because it does not control the software being configured [@ifric2021]. The American rule treats the same case in a way closer to the first. In the official example of the standard as amended in 2025, the company capitalises even the implementation of the cloud features of a hybrid system [@rsm2025, p. 4-5].

Two serious institutions, the same payment, two answers. Keep this for the next time someone says that classification is technical and leaves no room for debate.

## A fourth voice: classification does not describe the company, it organises it
The three theories assume that there is a fact out there and that accounting tries to portray it. The sociology of accounting proposes another reading. Andrea Mennicken and Peter Miller, of the London School of Economics, argue that instruments of calculation create the places where a company can act. A "cost centre" or a "profit centre" was not in the building waiting to be measured: it came to exist as a place of responsibility when someone drew it [@mennicken2012, p. 20].

The two recall an episode that touches this subject. Discounted cash flow, treated today as a neutral technique, spread through the United Kingdom of the 1960s with government support, amid debates about tax, depreciation and the country's growth. It was also a means of influencing companies' investment decisions from a distance [@mennicken2012, p. 14, 17].

Read the CAPEX and OPEX pair through that lens. When an organisation creates two pots, it creates two kinds of request, two committees, two queues and two careers for those who know how to ask. Specialists appear in making spending *look* as if it belongs to the right pot. None of this was in the accounting standard.

The sociological reading has a limit too. It describes well how categories act, and says little about which category to use tomorrow at nine. For that, go back to the criterion of control. The two complete each other in one question: **what became hard to propose here after we split the money in two?**

## In Brazil, the rule for software is recent
Before Brazil converged with the international standards, a dissertation at the University of Brasília asked how the country's software companies treated the cost of producing programs. There was no specific standard. The answers showed domestic companies with no common pattern: most charged everything to expense, and those that capitalised did so in different ways. The multinationals followed foreign rules [@ribeiro2004]. The data collection had a problem that the author reports frankly: 7 completed questionnaires came back, and another 42 companies were reached by telephone [@ribeiro2004, p. 78]. It is a snapshot, not a census.

The adoption of international standards from 2008 brought a common rule for listed companies [@goncalves2017, p. 16]. The disagreement moved elsewhere. A 2015 PhD thesis at the Federal University of Minas Gerais argues that the problem runs deeper: leaving the most important intangibles off the balance sheet would be a crisis in accounting representation itself, and excessive prudence would be part of it [@zanoteli2015]. The thesis builds theory, with a small set of cases, and proposes recognising more.

Notice that Zanoteli and the 2021 decision push in opposite directions. One wants the balance sheet to show what creates value. The other wants it to show what is controlled. The argument about CAPEX in software is a special case of that one.

## Neighbours that are not synonyms
**Fixed or by use** describes how a cost reacts to volume. A minimum cloud subscription is OPEX and is fixed. A machine that wears out with each piece it makes is CAPEX and is consumed variably.

**Run and change** describe the purpose. Some change projects go entirely to expense, and some routine replacements become assets. Sorting by purpose is in [aula:investir].

**With and without cash** describes the money. Depreciation is an expense with no cash leaving in the period. A prepayment is cash leaving with no expense.

**Investing**, in the economic sense, is spending now to benefit later. Training a team is an investment in that sense, and the standard excludes it from the cost of the asset [@cpc27, item 19]. Confusing the two senses leads to a mistake with victims: treating as lesser spending everything that accounting does not allow on the list.

# imagine
The oven gets the main point right: spending and use happen at different times. It is also right to remind us that the oven is still there and can be sold.

It misleads in three places. An oven is visible, and a program is not. Nobody asks whether the oven exists, but "what exactly do we control?" is the hard part when the money went on configuring another company's system.

The oven also arrives finished. A system spends months under construction, and part of the work comes to nothing. The dough that burnt in the trials is not an oven.

And the baker is owner, accountant and cook. Nobody there earns a bonus on the month's profit. In a large organisation, the person choosing between buying and renting may be judged by one of the numbers that the choice moves. The analogy hides that person, and the hardest parts of this lesson are about them.

# preveja
## The most common wrong prediction comes from looking at one measure
The lesson's question holds a trap: "the larger expense" sounds like "the more expensive option". It is worth seeing how many measures move with the same decision. Suppose the network earns 300 a year before this spending, and compare year 1.

| Year 1 | Buy for 600 | Service at 150 | Rent at 150 for five years |
|---|---|---|---|
| cash leaving | 600 | 150 | 150 |
| EBITDA | 300 | 150 | 300 |
| profit before tax | 180 | 150 | 132 |
| asset at year end | 480 | 0 | 480 |
| debt at year end | 0 | 0 | 498 |

EBITDA is earnings before interest, tax, depreciation and amortisation. The third column is a contract in which the network comes to control an identified piece of equipment: the payment is the same as for the service, and the picture is different. The "Watch it unfold" part works out each number.

Each line of the table picks a different winner. On the year's cash, the service wins. On the year's profit, the purchase. On EBITDA, purchase and rental tie. Whoever shows one line has already decided.

## Experienced people give up value to hit the number
It would be comforting to assume that finance professionals see through this. John Graham, Campbell Harvey and Shiva Rajgopal surveyed 401 financial executives and interviewed another 20. For 78%, it was worth giving up economic value in exchange for smoother earnings. And 55% would avoid starting a very worthwhile project if it made the company miss the profit expected for the quarter [@graham2004].

These are stated intentions, gathered in the United States more than twenty years ago, from people who agreed to answer. The study does not measure how much value was lost. It is enough to knock down one assumption: that the way spending is presented has no influence on those who understand the subject.

## Three predictions to test before going on
Answer aloud before you read the answer.

**A company pays up front for three years of cloud. Does the year's EBITDA fall by the full amount?** No. Only the part used in the year becomes an expense. Operating cash, on the other hand, does leave in full.

**A company replaces its own server, already fully depreciated, with a service at 100 a year, and its energy bill falls by 30. Does profit improve?** It worsens by 70. The old machine no longer generated any depreciation expense. The service may be the right decision for reasons of risk, security or staffing. On the year's profit, it will look like a mistake.

**Two teams build the same system. One uses the company's own employees, and the other a consultancy. Can the second be capitalised and the first not?** Both can, if the criteria are met. The standard speaks of what was created and controlled, not of the contract of the person who created it. The opposite belief is common and pushes work outside for a reason that does not exist.

## The direction of the effect changes over time
The second wrong prediction is that capitalising improves profit for ever. It improves profit while spending grows. If the company buys the same amount every year, within a few years the instalments add up to the spending, and the advantage disappears. If spending falls, the old instalments keep arriving, and profit is *worse* than it would be with immediate expense.

Whoever capitalised with enthusiasm during expansion leaves to their successors instalments on projects that may no longer exist. The theorem in the next part shows how large this is.

# rodar
## The rental that is a purchase on credit
The sum below compares three contracts for the same capacity: buying for 600, taking a service at 150 a year, and renting an identified piece of equipment at 150 a year for five years. In all three, the network earns 300 a year before the spending.

First, the rate hidden in the rental. Look for the rate at which five instalments of 150, brought back to today, add up to 600. Bring each instalment back by dividing by 1 plus the rate, once per year of waiting.

| Rate tried | Value today of the five instalments of 150 | What to conclude |
|---|---|---|
| 5% | 649 | above 600: the rate is higher |
| 10% | 569 | below 600: the rate is lower |
| 8% | 599 | close: a little lower |
| 7.93% | 600 | found |

With the rate in hand, the debt moves year by year. Interest is 7.93% of the debt at the start of the year, and the new debt is the old one plus interest minus 150. In year 1: interest of 600 × 7.93% = 47.6 and a debt of 600 + 47.6 − 150 = 497.6.

| Year | Debt at the start | Interest | Debt at the end |
|---|---|---|---|
| 1 | 600.0 | 47.6 | 497.6 |
| 2 | 497.6 | 39.5 | 387.0 |
| 3 | 387.0 | 30.7 | 267.7 |
| 4 | 267.7 | 21.2 | 139.0 |
| 5 | 139.0 | 11.0 | 0 |

Now the three contracts side by side. The EBITDA of the purchase and of the rental is 300 every year; the service's is 300 − 150 = 150. Profit with the purchase is 300 − 120 = 180. With the rental it is 300 − 120 − interest.

| Year | Profit when buying | Profit with the service | Profit with the rental |
|---|---|---|---|
| 1 | 180 | 150 | 132.4 |
| 2 | 180 | 150 | 140.5 |
| 3 | 180 | 150 | 149.3 |
| 4 | 180 | 150 | 158.8 |
| 5 | 180 | 150 | 169.0 |

The rate deserves a pause. Paying 150 for five years is the same as borrowing 600 at 7.93% a year. This is why the leases standard requires an asset and a debt: at the start date, the liability is measured at the present value of the payments still to come [@cpc06, items 22 to 26].

Now look at the rental's profit. It starts below the service's, 132 against 150, and ends above it, 169. The payment is equal in every year, but interest weighs more at the beginning, when the debt is larger. Over the five years, the expense of the two is the same: 750. The rental's EBITDA, on the other hand, is twice the service's in every year, because depreciation and interest stay out of it by definition.

A company that swaps service contracts for equipment rentals, without changing a pound of what it pays, raises its EBITDA. **Anyone who uses EBITDA to compare a purchase with a service is comparing a number that leaves the cost out with a number that includes it.**

## The rate that turns the comparison around
The same 7.93% answers another question: buy or rent? The short part showed that the purchase costs 600 and the service 750. That sum treats a pound five years from now as a pound today. Bring the service payments to the present and the picture changes.

| Cost of money per year | Value today of 150 at the end of each year, for five years | Cheaper |
|---|---|---|
| 5% | 649 | buying |
| 7.93% | 600 | a tie |
| 12% | 541 | the service |
| 15% | 503 | the service |

For a company whose money costs 15% a year, the service at 750 is cheaper than the purchase at 600, even before counting the freedom to stop. For one that borrows at 5%, it is more expensive. **What separates the two is neither accounting nor technology: it is how much each one's money costs.** The sum assumes payment at the end of the year, and paying in advance favours the purchase. The method is in [aula:vpl].

Notice the contrast with year 1's profit. It favours the purchase in all four cases, because depreciation charges nothing for the time the money spent locked up in the equipment.

## A yearly cap charges interest too
The hidden rate explains a behaviour that looks irrational from outside. A department may spend 200 a year and needs equipment of 600. The purchase does not fit. A rental of 200 for five years fits in every year. The department signs.

The total is 1,000 for something that cost 600. The rate that makes the two equivalent is 19.9% a year. With an instalment of 170 it would be 12.9%. With 150, the 7.93% from before. The department did not get the sum wrong: it obeyed the cap. Whoever set the cap without leaving a way out for the purchase started borrowing at almost 20% without knowing it.

::: definicao Shadow price of a cap
It is the most the organisation would pay to have one more pound of limit this year. When a department accepts an expensive rental because the purchase does not fit, the gap between the rental's rate and the rate at which the company can raise money measures that price.
:::

The cap has a reason to exist. It protects cash and limits promises. The mistake is not looking at what it makes people choose. Once a year, ask for the list of multi-year contracts signed because the purchase did not fit, and work out the rate of each. If it is far above the company's cost of money, the budget is more expensive than the bank. The part on what goes wrong brings two governments that did this with buildings and schools.

## What is conserved, and what only seems to change
::: teorema Conservation
Take a total spending $G$, paid on any calendar, with no residual value. If each pound is recognised as an expense exactly once, the sum of the expenses over all periods is $G$, whatever the classification.
:::

::: demonstracao
Capitalising creates a balance $B$ that starts at zero. In each period $t$, $B_t = B_{t-1} + a_t - d_t$, where $a_t$ is what was capitalised and $d_t$ is depreciation. The expense of the period is $e_t = (c_t - a_t) + d_t$, with $c_t$ equal to the spending. Adding from 1 to $n$,
$$ \sum e_t = \sum c_t - \sum (a_t - d_t) = G - B_n $$
and $B_n = 0$ when the asset has reached its end with no residual value.
:::

The sum shows where the difference is kept while the asset lives: in $B$, the amount on the balance sheet. More profit today means a larger balance today, and that balance is future expense. At the end of a quarter, the question "why did profit rise?" has an unavoidable companion: "how much did the balance still to be expensed rise?".

The theorem assumes prices without interest. In a lease, interest is part of $G$. And it says nothing about tax, which can change cash for real: that case belongs to [aula:depreciar].

## Growth makes capitalising look like saving
::: teorema Steady growth
A company spends $I_t = I_0(1+g)^t$ and spreads each amount in $n$ equal instalments, the first in the same year. After $n$ years, the ratio of the year's expense to the year's spending is
$$ \frac{D_t}{I_t} = \frac{1}{n}\sum_{k=0}^{n-1} (1+g)^{-k} $$
It equals 1 if $g = 0$, is below 1 if $g > 0$ and above 1 if $g < 0$.
:::

::: demonstracao
In year $t \ge n-1$, the expense gathers one instalment of each of the last $n$ amounts: $D_t = \frac{1}{n}\sum_{k=0}^{n-1} I_{t-k}$. Dividing by $I_t$ and using $I_{t-k} = I_t(1+g)^{-k}$ gives the formula. With $g=0$, there are $n$ terms equal to 1. With $g>0$, the term $k=0$ is 1 and all the others are below 1, so the mean is below 1. With $-1<g<0$, the others are above 1.
:::

Redo the sum with growth of 30% and five years. The instalment from each earlier year is smaller than today's, divided by 1.3 once more: 1 + 0.77 + 0.59 + 0.46 + 0.35 = 3.17. Divided by 5, that is 0.63. The table repeats the sum for other speeds and periods.

| Yearly growth of spending | Spread over 3 years | Over 5 years | Over 10 years |
|---|---|---|---|
| −20% | 1.27 | 1.64 | 3.33 |
| −10% | 1.12 | 1.25 | 1.68 |
| 0% | 1.00 | 1.00 | 1.00 |
| 10% | 0.91 | 0.83 | 0.68 |
| 30% | 0.79 | 0.63 | 0.40 |

The second table is a company that spends different amounts over twelve years and spreads each over five. The year's expense is the sum of the last five amounts, divided by 5. In year 7, for example: (100 + 120 + 140 + 140 + 140) ÷ 5 = 128. In the first years there are fewer than five amounts to add, but the division is still by 5.

| Year | Spending | Expense when spread over 5 years |
|---|---|---|
| 1 | 60 | 12 |
| 2 | 80 | 28 |
| 3 | 100 | 48 |
| 4 | 120 | 72 |
| 5 | 140 | 100 |
| 6 | 140 | 116 |
| 7 | 140 | 128 |
| 8 | 140 | 136 |
| 9 | 140 | 140 |
| 10 | 100 | 132 |
| 11 | 60 | 116 |
| 12 | 40 | 96 |

A company that grows 30% a year and spreads over five years shows as expense 63 of every 100 it spends. If spending shrinks 20% a year, it shows 164. The second table follows a story: spending that rises, settles and falls. In year 9 the two measures meet. In year 12, spending is 40 and the expense is 96.

```svg alt="Twelve years. Spending rises from 60 to 140, stays level and falls to 40. The expense line lags: below the bars on the way up, level with them in year 9 and above them on the way down" legenda="Compare the line with the top of the bars. A company that capitalises shows a lower expense while spending grows and a higher one when it falls. In year 9, after five equal years, the two meet."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M34 210H388" stroke="#a9b7c6" stroke-width="2"/><rect x="38" y="147.0" width="20" height="63.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="67" y="126.0" width="20" height="84.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="96" y="105.0" width="20" height="105.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="125" y="84.0" width="20" height="126.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="154" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="183" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="212" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="241" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="270" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="299" y="105.0" width="20" height="105.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="328" y="147.0" width="20" height="63.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="357" y="168.0" width="20" height="42.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><polyline points="48,197.4 77,180.6 106,159.6 135,134.4 164,105.0 193,88.2 222,75.6 251,67.2 280,63.0 309,71.4 338,88.2 367,109.2" fill="none" stroke="#facc15" stroke-width="3.5"/><circle cx="48" cy="197.4" r="4" fill="#facc15"/><circle cx="77" cy="180.6" r="4" fill="#facc15"/><circle cx="106" cy="159.6" r="4" fill="#facc15"/><circle cx="135" cy="134.4" r="4" fill="#facc15"/><circle cx="164" cy="105.0" r="4" fill="#facc15"/><circle cx="193" cy="88.2" r="4" fill="#facc15"/><circle cx="222" cy="75.6" r="4" fill="#facc15"/><circle cx="251" cy="67.2" r="4" fill="#facc15"/><circle cx="280" cy="63.0" r="4" fill="#facc15"/><circle cx="309" cy="71.4" r="4" fill="#facc15"/><circle cx="338" cy="88.2" r="4" fill="#facc15"/><circle cx="367" cy="109.2" r="4" fill="#facc15"/><text x="48" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="164" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="280" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="367" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="38" y="24" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">bar: spending in the year</text><text x="38" y="46" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">line: expense in profit</text><text x="110" y="256" font-size="15" fill="#34d399" text-anchor="middle">rising: looks better</text><text x="318" y="256" font-size="15" fill="#fb8b8b" text-anchor="middle">falling: looks worse</text></svg>
```

Penman and Zhang studied the consequence for comparing companies from the opposite side. A company that charges investment to expense shows a lower return while it grows and a higher one when it stops growing. A high return may mean a good business or an investment missing from the balance sheet [@penman2015, p. 3-5]. Two companies with the same software, the same spending and the same customer can show different margins for years, purely because of accounting policy and speed of growth.

## What changes hands is the risk of having too much
If the sum of the years is conserved and profit only shifts, what is economic about choosing between buying and renting? In 2009, a group at Berkeley proposed changing the question. The team acknowledged that the cloud was often sold as turning CAPEX into OPEX, and argued that "pay as you go" describes the gain better: what the buyer hands over is the risk of buying too much or too little, and that is worth something even at a higher price per hour [@armbrust2009, p. 10].

Their example fits in two lines. A service uses 300 servers on average and reaches 500 at the peak. Whoever buys needs 500 all day long, 12,000 server-hours to use 7,200. An hour in the cloud can cost up to 1.67 times an own hour before it loses [@armbrust2009, p. 11].

The version with uncertain demand gives a rule well known in operational research.

::: teorema How much to buy when the rest can be rented
Each owned unit costs $c$, used or not. Each rented unit costs $p > c$ and is paid for only when demand $D$ exceeds the owned capacity $K$. The average cost $cK + p\,E[\max(0, D-K)]$ is lowest at the smallest $K$ for which
$$ \Pr[D > K] \le \frac{c}{p} $$
:::

::: demonstracao
Raising $K$ by one unit costs $c$ for certain. It saves $p$ whenever demand exceeds $K$, which happens with probability $\Pr[D>K]$. It is worth doing while $p\Pr[D>K] > c$. As that probability never rises with $K$, the first time the inequality fails is the minimum.
:::

Here is an example to do by hand. Demand may be 200 units (a 20% chance), 300 (50%) or 500 (30%). An owned unit costs 1, used or not. A rented one costs 1.6 and is paid for only when units run short.

Take the purchase of 300. In the first two scenarios nothing is short. In the third, 200 are missing, with a 30% chance: on average, 200 × 0.3 = 60 rented units, which cost 60 × 1.6 = 96. The total is 300 + 96 = 396. Idle units appear only in the first scenario: 100 × 0.2 = 20 on average.

| Units bought | Cost of what is owned | Average rental | Average total cost | Idle, on average |
|---|---|---|---|---|
| 0 | 0 | 340 × 1.6 = 544 | 544 | 0 |
| 200 | 200 | 140 × 1.6 = 224 | 424 | 0 |
| 300 | 300 | 60 × 1.6 = 96 | 396 | 20 |
| 500 | 500 | 0 | 500 | 160 |

Between these points the cost moves in a straight line, so the lowest value sits at one of them: 300. Build the table in a spreadsheet and change 1.6 to 4. The purchase that pays off rises to 500.

With the cloud at 1.6 times the cost of owning, it pays to buy while the chance of using the unit is above 62.5%. The best plan is to buy 300 and rent whatever goes beyond that. Buying everything costs 500; renting everything, 544; mixing, 396. **The accounting label appears nowhere in the sum.** What appears is the spread of demand and the ratio of the prices. The numbers are invented; the criterion is what you take away. How to cover the stable part with commitment contracts belongs to [aula:compromisso].

## When the label decides the technology
So far the label has changed appearances. There is evidence that it changes real choices, and the best case we found is about the cloud.

In 2008 the United Kingdom created an incentive, the Annual Investment Allowance, which let a company deduct from taxable profit, in the first year, what it invested in plant and machinery, up to a ceiling. Your own server qualified. A cloud subscription did not [@destefano2024, p. 3, 7-8]. The ceiling changed several times, from £50,000 to £100,000, then £25,000, £250,000 and £500,000. Each change made extra investment cheaper for some companies and not for others.

Timothy DeStefano and colleagues used these changes as a natural experiment. They classified each company by what it had invested in 2005 and 2006, before the announcement, and compared those that fell below the ceiling with those above it. It is a difference-in-differences comparison: what changed in one group minus what changed in the other.

Investment by the affected companies rose 61.7% between 2007 and 2013. Cloud adoption fell by **16.5 percentage points**, over a period in which average adoption was 28% [@destefano2024, p. 20-21].

```svg alt="Six estimates with intervals. Cloud overall: 16.5 points lower. Files, databases and customer relations: between 9 and 10 lower. Email and office software cross zero" legenda="The dot is the estimate; the line is the 95% interval, worked out by the lesson from the standard errors in tables 3 and 4 of the study. A hollow dot crosses zero: we cannot say there was an effect."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="14" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Effect of the incentive on adoption</text><path d="M352.0 38V236" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><text x="14" y="61" font-size="15" fill="#e6edf3" text-anchor="start">Cloud, any use</text><path d="M167.0 56H286.2" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="226.6" cy="56" r="6" fill="#fb8b8b"/><text x="14" y="94" font-size="15" fill="#e6edf3" text-anchor="start">File storage</text><path d="M226.1 89H330.4" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="278.3" cy="89" r="6" fill="#fb8b8b"/><text x="14" y="127" font-size="15" fill="#e6edf3" text-anchor="start">Databases</text><path d="M221.0 122H340.1" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="280.6" cy="122" r="6" fill="#fb8b8b"/><text x="14" y="160" font-size="15" fill="#e6edf3" text-anchor="start">Customer relations</text><path d="M227.7 155H338.0" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="282.8" cy="155" r="6" fill="#fb8b8b"/><text x="14" y="193" font-size="15" fill="#e6edf3" text-anchor="start">Email</text><path d="M270.1 188H365.5" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round"/><circle cx="317.8" cy="188" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="3"/><text x="14" y="226" font-size="15" fill="#e6edf3" text-anchor="start">Office software</text><path d="M312.5 221H393.0" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round"/><circle cx="352.8" cy="221" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="3"/><text x="200.0" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">−20</text><text x="276.0" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">−10</text><text x="352.0" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="386" y="276" font-size="15" fill="#a9b7c6" text-anchor="end">percentage points</text></svg>
```

The chart holds the detail that convinces. The fall appears where the cloud replaces a server: storing files, hosting databases. It does not appear in email or office software, for which nobody would buy a machine [@destefano2024, p. 23-24]. And investment in land and buildings, which did not qualify for the incentive, did not change.

Now the limits, which are serious.

- Cloud adoption was only asked about from 2013. The authors assume zero adoption in 2007, so there is no way to check whether the two groups were already moving differently before, as far as the cloud is concerned [@destefano2024, p. 13, 18].
- Companies that invested little are smaller, by construction. When each size band is allowed its own trend, the effect falls to 9 points, with a standard error of 4.3 [@destefano2024, p. 31]. It is still distinguishable from zero, and it is nearly half as large.
- It is a World Bank discussion paper, without journal review as far as we could see.

The prudent reading is: an incentive designed for "capital spending" steered companies away from the cloud in the United Kingdom, by somewhere between 9 and 17 points depending on the controls. The mechanism was tax, not vanity about profit. Even so, the lesson for an organisation is direct: **if two pots have different approval costs, the architecture will flow towards the one that is cheaper to get approved**.

# linhas
## Reading a contract before naming the spending
This part follows the path of the standard, in the order in which the questions appear. It helps you prepare the conversation with the accountants, and does not replace it. The Brazilian texts cited here are aligned with IAS 16, IAS 38 and IFRS 16.

```svg alt="Three questions in sequence. Use of an identified asset leads to a lease. Code or a licence under control leads to the criteria for intangibles. Payment before the service leads to a prepayment. Three negative answers lead to an expense" legenda="Start at the top. Each yes leads to a treatment that goes through the balance sheet. Only three answers of no lead straight to an expense. It is a map for a conversation, not a ruling."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="14" width="200" height="72" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112.0" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">Does the contract</text><text x="112.0" y="54" font-size="15" fill="#e6edf3" text-anchor="middle">hand over the use of</text><text x="112.0" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">an identified asset?</text><path d="M212 41H262" stroke="#34d399" stroke-width="2.5"/><path d="M254 35L262 41L254 47" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="236" y="31" font-size="15" fill="#34d399" text-anchor="middle">yes</text><rect x="264" y="14" width="126" height="54" rx="8" fill="#2a2614" stroke="#facc15" stroke-width="2"/><text x="327.0" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">lease:</text><text x="327.0" y="54" font-size="15" fill="#e6edf3" text-anchor="middle">asset and debt</text><path d="M112 86V118" stroke="#fb8b8b" stroke-width="2.5"/><path d="M106 110L112 118L118 110" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="124" y="107.0" font-size="15" fill="#fb8b8b" text-anchor="start">no</text><rect x="12" y="118" width="200" height="72" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112.0" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">Does the company</text><text x="112.0" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">control code or a licence</text><text x="112.0" y="176" font-size="15" fill="#e6edf3" text-anchor="middle">apart from the service?</text><path d="M212 145H262" stroke="#34d399" stroke-width="2.5"/><path d="M254 139L262 145L254 151" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="236" y="135" font-size="15" fill="#34d399" text-anchor="middle">yes</text><rect x="264" y="118" width="126" height="54" rx="8" fill="#2a2614" stroke="#facc15" stroke-width="2"/><text x="327.0" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">test the criteria</text><text x="327.0" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">for intangibles</text><path d="M112 190V222" stroke="#fb8b8b" stroke-width="2.5"/><path d="M106 214L112 222L118 214" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="124" y="211.0" font-size="15" fill="#fb8b8b" text-anchor="start">no</text><rect x="12" y="222" width="200" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112.0" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">Was it paid for before</text><text x="112.0" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">the service came?</text><path d="M212 249H262" stroke="#34d399" stroke-width="2.5"/><path d="M254 243L262 249L254 255" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="236" y="239" font-size="15" fill="#34d399" text-anchor="middle">yes</text><rect x="264" y="222" width="126" height="54" rx="8" fill="#2a2614" stroke="#facc15" stroke-width="2"/><text x="327.0" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">prepayment</text><path d="M112 276V296" stroke="#fb8b8b" stroke-width="2.5"/><path d="M106 288L112 296L118 288" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="124" y="291.0" font-size="15" fill="#fb8b8b" text-anchor="start">no</text><rect x="12" y="296" width="378" height="28" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="201" y="316" font-size="15" fill="#e6edf3" text-anchor="middle">expense, when the service is received</text></svg>
```

**Is there an identified asset whose use we control?** A contract contains a lease when it conveys the right to control the use of an identified asset, for a period, in exchange for payment [@cpc06, item 9]. Control requires two things: obtaining substantially all the benefits of the use and directing that use [@cpc06, item B9]. The asset stops being identified when the supplier has a substantive right to swap it for another throughout the period, meaning that it can do so in practice and gains from doing so [@cpc06, item B14].

The standard gives an example close to our subject. A physically distinct part, such as a floor of a building, can be an identified asset. A share of the capacity of a fibre-optic cable is not, unless it represents nearly all the capacity [@cpc06, item B20]. A virtual machine in a shared pool resembles the share of the cable. A dedicated physical server, with its serial number in the contract and no right to swap it, resembles the floor. The word "cloud" may be in both.

**Is the lease short or cheap?** The lessee may choose to charge to expense short-term leases and leases of low-value assets [@cpc06, items 5 and 6]. The value is that of the asset when new and is judged in absolute terms, without looking at the size of the company. Personal computers and tablets are given as examples [@cpc06, items B3 to B8].

**Is there an intangible under our control?** Your own code can be one. Access to software that runs at the supplier is not: it is a service received over the contract [@ifric2021]. The criteria for in-house development are in [aula:ativo].

**What goes into the cost of the asset?** Price, non-recoverable taxes, site preparation, delivery, installation, testing and fees directly linked to getting the asset into working condition [@cpc27, items 16 and 17]. Training, advertising, opening new premises and general administrative costs stay out [@cpc27, item 19]. The count stops when the asset is in place and able to operate, even if it still stands idle [@cpc27, item 20].

**And after it goes into use?** Day-to-day maintenance goes to profit or loss [@cpc27, item 12]. Replacing a major part may enter the cost, with the old part written off [@cpc27, item 13]. So may large, regular inspections [@cpc27, item 14]. Writing off the old part is the forgotten step: without it, the balance sheet starts to count two roofs for the same house.

**Did we pay before receiving?** The prepayment is an asset until the service arrives [@cpc04, item 70].

## A migration opened up in twelve lines
The table uses the Ipê network, which is fictional. The last column is what the technical team must hand over, because only that team has it.

| Migration spending | Likely treatment | Evidence the technical team brings |
|---|---|---|
| servers bought | property, plant and equipment | the date they were ready for use |
| their delivery and installation | part of the cost of the servers | an invoice tied to the equipment |
| dedicated physical server, rented for four years | a lease, if there is control | the substitution clause and who decides the use |
| virtual machines on demand | a service, expense | the monthly metering |
| commitment discount, paid up front | a prepayment, then expense with use | the term and rule of the commitment |
| own appointments module | an intangible, if it meets the criteria | code under the network's control and the date feasibility was shown |
| extra code inside the supplier's system | it depends: who controls what was written? | the contract and whether it can be taken away |
| configuration by an independent consultancy | expense when the service is performed | scope separate from the subscription |
| configuration only the supplier can do | expense over the access period, if not distinct | what works without it |
| training | expense | a list of hours |
| two environments running during the transition | expense | the switch-off date of the old one |
| routine repair | expense | a record of what changed in the service |

Lines eight and nine come from the 2021 decision. If the configuration service is distinct from the access, it becomes an expense when the configuration is done. If it is not distinct, it becomes an expense as access is provided. If a separately contracted third party did it, it becomes an expense when the third party performs the service [@ifric2021].

## The same contract under three rules
Take 300 of configuration and five years of access, in invented numbers.

| Situation | Year 1 | Years 2 to 5 |
|---|---|---|
| IFRS and CPC, distinct or third-party service | 300 | 0 |
| IFRS and CPC, non-distinct service from the same supplier | 60 | 60 a year |
| implementation capitalised, as in the American example | 60 | 60 a year |

Between the first line and the second, what changes is who signs the contract and whether the service can be separated. The work is the same, and so are the people. An architect who asks "who will configure it?" is, without meaning to, asking about year 1's profit.

This creates a temptation: put everything into one contract with the supplier in order to spread the expense. The price of that choice is dependence, the subject of [aula:lockin]. If the only advantage of the single contract is the calendar of the expense, the company is paying in freedom to buy an appearance.

## What changes in the cash flow statement without changing the cash
Total cash is a fact. Its place in the statement is not. Under CPC 03, only payments that result in a recognised asset may appear as investing activities [@cpc03, item 16]. So if spending moves from expense to asset, the payment leaves operating cash flow and goes to investing cash flow. Operating cash flow "improves", and the bank balance is the same.

With a lease the change is similar: the principal part of the payment goes to financing cash flow [@cpc06, item 50]. A company that swaps a service for a rental raises its operating cash flow without receiving a pound more.

That is why the phrase "cash does not lie" needs an addition. The total does not lie. The subtotal depends on the classification. To compare a purchase with a service, add operating, investing and financing together.

Investors already do this. The review of the leases standard reports a survey of a large group of them: they often move rental payments back from financing to operations before analysing the company [@iasb2025, p. 5]. The official presentation is their starting point, not their conclusion.

## In banks, the evidence stays on file
Brazilian banks follow rules of the National Monetary Council. Brokers, distributors and payment institutions have a rule of their own. Resolution 4,534 of 2016 makes an internally developed intangible depend on seven characteristics, among them technical feasibility, resources to finish and measurable spending. It adds a demand that every technology team in a bank should know: the documents proving those characteristics stay at the regulator's disposal for at least five years from the date the asset is recorded [@cmn4534, art. 2].

Resolution 4,535, of the same day, covers property and equipment. Spending that increases useful life, efficiency or productivity may go into the cost of the asset. Spending that only keeps it, or brings it back, in normal working order is an expense of the period [@cmn4535, art. 5]. Go back to the two railways: it is the same criterion, written more than a hundred years later.

In practice, the architecture decision record, the test that proved feasibility and the date of entry into use stop being the team's paperwork. They are the evidence. A decision recorded as in [aula:adr] already contains a good part of it.

## When a "significant" test does not tell you the size
Before the leases standard took effect, four researchers in Minas Gerais simulated its effect on 46 Brazilian listed companies, with 2016 data. Average total assets would rise 1.25%. Every indicator tested showed a statistically significant difference [@colares2018, p. 13-16].

The two sentences seem to clash, and the reason teaches us how to read studies on this subject. In a simulation where every company gains an asset and a debt, all of them move in the same direction. A test that compares pairs detects this with certainty, even if the movement is small. It answers "did it change?", and that answer was known in advance. The question that matters is "by how much, and where?".

The answer depends on the sector. In 74 European companies linked to tourism, liabilities rose 31.3% and EBITDA 17.3%, on average [@iasb2025, p. 6-7]. A hotel chain and a power plant can adopt the same rule on the same day, and only one of them needs to renegotiate a loan agreement.

## What takes effect on 1 January 2027
CVM Resolution 237, of 23 December 2025, issued by the Brazilian securities regulator, approved CPC 51, which corresponds to IFRS 18, for financial years starting on or after 1 January 2027 [@cvm237]. Two changes touch this subject.

**Operating profit before depreciation, amortisation and impairment** now has a name in the standard and stays off the list of management's own measures [@cvm237, item 118]. An "adjusted EBITDA", which removes what the company considers unusual, tends to be a management-defined measure. In that case, the notes must say how it is calculated and why it is useful, and reconcile it with the closest subtotal in the standard [@cvm237, items 117 and 123].

Anyone who writes business cases with EBITDA needs to check which of the two they mean. From 2027 the two carry different obligations in a listed company.

## In the public sector, the border is the law
Brazil's Law 4,320, of 1964, divides spending into current and capital. Running costs cover services that already exist, conservation included. Investment includes works, installations, equipment and permanent material [@lei4320, art. 12]. The category decides which authorisation the money comes from, and not only where it shows up.

The effect on technology has been recorded in the United Kingdom, which has a similar split. The national audit body heard managers say that it is easier to obtain capital money to create something than revenue money to maintain it. The result is digital services delivered without maintenance funding, and the move to the cloud increases the need for exactly the money that is most contested [@nao2021, p. 38]. Two years later, the body returned to the subject and linked this difference to the state of the government's old systems [@nao2023, p. 32].

This is evidence from interviews and audit, with no measure of effect. In this search we did not find an equivalent study for the Brazilian government. The question is open, and it is a good one.

# quebre
## WorldCom: the expense that became equipment
The corridor rule goes wrong through carelessness. The best-known case of a deliberate error shows what happens when the border is moved to hit a number.

WorldCom was one of the large telecommunications operators in the United States. Its biggest cost was paying other networks to carry calls to their destination. That is an operating cost of the period. When income stopped growing, the finance leadership began to transfer part of that cost to asset accounts. From the first quarter of 2001 to the first of 2002, the company capitalised about 3.5 billion dollars in this way [@worldcom2003, p. 11]. Adding other adjustments, the internal investigation counted more than 7 billion of improper reductions in those costs between 1999 and 2002 [@worldcom2003, p. 9].

```svg alt="Three WorldCom quarters. Published: pre-tax profit of 159, 401 and 240 million dollars. Without the improper capitalisation: losses of 401, 440 and 578 million" legenda="Each pair is a quarter. The distance between the green and the red bar is the operating cost that ended up on the balance sheet: 560, 841 and 818 million."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><path d="M20 140H388" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="109.8" width="46" height="30.2" rx="3" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="57" y="101.78999999999999" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">159</text><rect x="88" y="140" width="46" height="76.2" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="111" y="235.19" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−401</text><text x="84" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">Q2 2001</text><rect x="156" y="63.8" width="46" height="76.2" rx="3" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="179" y="55.81" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">401</text><rect x="210" y="140" width="46" height="83.6" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="233" y="242.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−440</text><text x="206" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">Q4 2001</text><rect x="278" y="94.4" width="46" height="45.6" rx="3" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="301" y="86.4" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">240</text><rect x="332" y="140" width="46" height="109.8" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="355" y="268.82" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−578</text><text x="328" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">Q1 2002</text><rect x="20" y="16" width="14" height="14" fill="#34d399"/><text x="42" y="29" font-size="15" fill="#34d399" text-anchor="start">published profit, US$ million</text><rect x="20" y="299" width="14" height="14" fill="#fb8b8b"/><text x="42" y="312" font-size="15" fill="#fb8b8b" text-anchor="start">without the improper entries</text></svg>
```

In three of the five quarters, the published profit was really a loss [@worldcom2003, p. 11]. The aim was to hold network cost at about 42% of revenue, when in fact it was above 50% [@worldcom2003, p. 9].

The justification offered later had a business argument: the company had contracted capacity for demand that had not yet come, and the expense should wait for the income. It is the theory of matching cost with benefit, used with no brakes. The committee replied that there was no accounting basis and no calculation, and that the only constant result of the entries was the 42% ratio [@worldcom2003, p. 100-101].

## The signals were on the engineering side
What matters to people who design systems is how the fraud appeared outside accounting. The report lets us put together a list.

- The amounts entered the assets without the spending authorisation that every capital project had to have [@worldcom2003, p. 103].
- In the investment report, a line called "Corporate" added up to 2.3 billion over three quarters. The area that looked after the entire network added up to 2.9 billion [@worldcom2003, p. 118-119].
- The technical area was told to spend 2.4 billion in the year, while the market heard a forecast close to 5 billion [@worldcom2003, p. 120-121].
- A director in operations looked at the entries and, within minutes, found large round amounts that leapt off the page [@worldcom2003, p. 120].
- Salespeople from a supplier complained that they were not receiving their share of an investment that, in the network, did not exist [@worldcom2003, p. 121].

All these signals have the same shape: **there was an asset on paper with no matching thing in the world**. For each amount capitalised, someone in the technical area should be able to point to what it is, where it is and when it went into use. When nobody can, the question has to go up.

Going up was costly there. People who kept the asset records said they had nowhere to complain: internal audit reported in part to the chief financial officer, and their own managers were asking for the entries [@worldcom2003, p. 117]. Some refused to post them. Others posted them for fear of losing their jobs. The fraud was exposed when internal audit persisted, against the wishes of the leadership [@worldcom2003, p. 123]. A channel that does not run through the person ordering the entry is part of the control, not a detail of culture.

The committee did not interview the main people involved and warns that it did not hear their side [@worldcom2003, p. 3, 7].

## The discreet version: legal choices that smooth profit
Fraud is rare. The more useful research question is whether the judgement that the standard allows is used for make-up. The studies do not agree.

| Study | What it measured | What it found | Main limit |
|---|---|---|---|
| Brettschneider, Germany [@brettschneider2019] | capitalised development and change in return | more capitalisation when the return falls, a sign of smoothing | 23 companies, 92 observations, student work published in a journal set up for it |
| Canace, Jackson and Ma, United States [@canace2018] | research, capital and earnings targets | those that narrowly hit the target have unusually high capital expenditure, and the total of the two does not change | we read the abstract |
| Gonçalves, Brazil [@goncalves2017] | relevance of the spending for the share price | the market finds both capitalised and expensed spending informative | of 127 companies in higher technology, 19 capitalised [@goncalves2017, p. 53] |

The second result deserves attention. If the total of research and capital does not change when the company is close to the target, the suggestion is that the work went on as before and changed its label.

The third seems to say the opposite, and does not. Information can be useful to the market on average and be used for smoothing in some cases. Gonçalves concludes that smoothing is unlikely in the sample and, in the same text, warns that it was not tested in detail [@goncalves2017, p. 60]. To decide between the readings, we would need to see, project by project, what was capitalised and what became of it. Published statements do not show that.

## Where the bias has a theorem: companies with a regulated return
In 1962, Harvey Averch and Leland Johnson analysed companies whose regulator allows a return on capital. We did not open the original article; the derivation below is the lesson's, and the idea is the one that later work attributes to them.

::: teorema Bias towards capital
A company chooses capital $K$ and other inputs $L$, with revenue $R(K,L)$, cost of capital $r$ and price $w$ of the other inputs. The regulator limits the return on capital to $s > r$, that is, $R - wL \le sK$. If the limit is active, with multiplier $0 < \lambda < 1$, the company uses more capital per unit of other inputs than would minimise cost.
:::

::: demonstracao
Maximise $R - wL - rK$ with multiplier $\lambda$ on $R - wL - sK \le 0$. The first-order conditions are
$$ (1-\lambda) R_L = (1-\lambda) w, \qquad (1-\lambda) R_K = r - \lambda s $$
So $R_L = w$ and
$$ R_K = \frac{r - \lambda s}{1-\lambda} = r - \frac{\lambda (s-r)}{1-\lambda} < r $$
Dividing, the rate of exchange between the inputs is $R_K / R_L < r/w$. At minimum cost it would equal $r/w$. With diminishing marginal productivity, a smaller ratio means excess capital.
:::

The intuition fits in one sentence: with the limit active, profit is $(s-r)K$, and each extra pound of capital earns $s-r$, while each pound of operation earns nothing.

The theory is clean. The evidence has been disputed for sixty years. In 1976 Derek McKay re-examined three studies that claimed to confirm the effect, criticised the data of each, redid one of them and found no bias [@mckay1976]. Karl Dunkle Werner and Stephen Jarvis came back to the problem with decades of rate decisions in the United States. One extra percentage point of allowed return comes with 2% to 4% more assets, with no clear rise in operating cost. The estimated extra cost to the people paying the bill is 7 billion dollars a year, on average [@dunkle2026, p. 1, 11-12]. It is an association within each company over time; the instruments that would give a stronger causal reading turned out weak, and the paper says so [@dunkle2026, p. 3].

In Brazil, a dissertation at the Federal University of Itajubá on electricity distributors describes a related mechanism. A fully depreciated asset leaves the base on which the company earns its return. It becomes worthwhile to replace it, even if it still works [@mata2022, p. 41]. This describes an incentive drawn from the rule, and does not measure how many replacements took place.

And the remedy? In its 2014 price review, the water regulator in England began to look at total expenditure, to remove the preference for building. A 2025 consultancy paper points out that the earlier bias was never well demonstrated, that there is little evidence that total expenditure has changed behaviour, and that a review of the sector recommended separating them again [@frontier2025, p. 1]. The paper was written to take part in that dispute. Even so, the warning is useful: merging pots does not guarantee the right choice.

## Two governments that paid more because the year looked good
The British experiment with the cloud showed companies moving to the *capital* side. These two cases show the opposite movement, with the same engine. Both come from audit bodies.

**Federal buildings in the United States.** Under the recording rule of the federal budget, buying or building requires the entire cost to be entered in the first year. An operating lease enters the year's instalment plus the cost of cancelling. The lease looks cheap in whichever year you check. In 2008, the audit body of Congress examined seven leases of the agency that looks after buildings. Four would cost more than building, by 83.3 million dollars added up over 30 years. One office in Chicago alone accounted for some 40 million. The agency explained that it had no capital money available at the time [@gao2008].

**Schools and hospitals in the United Kingdom.** For decades, the government contracted companies to build and maintain public buildings in return for payments over 25 or 30 years. Most of that debt did not enter the national accounts. The audit body recorded that this created short-term incentives unrelated to the value obtained, and that the Treasury considered removing them and chose not to [@naopfi2018, p. 5, 11]. For one group of schools, the cumulative cash cost was about 40% higher than with public borrowing [@naopfi2018, p. 16].

One detail completes the lesson. The same debts *did appear* on the departments' balance sheets, prepared under another standard, and were reported to Parliament [@naopfi2018, p. 11-12]. Nobody hid anything. There were two correct portraits, and the decision followed the one that made the number lighter.

The limits: seven chosen leases do not represent them all, and four against three is not unanimity. The 40% belongs to one group of schools. The report also lists possible gains from the private arrangement, such as certainty over construction cost, and complains of the lack of data to assess them [@naopfi2018, p. 5, 8].

Put the three cases together and a rule appears that none of them states alone. The problem was never CAPEX or OPEX. **It was having two doors of different heights for the same spending.** Where the capital door was wider, servers were bought. Where the rental door was wider, buildings were rented.

## The same design, inside the company: the EBITDA bonus
A leadership team judged on EBITDA is in a position similar to that of the regulated company. In the measure, capital is free, and operation costs one for one. The comparison is the lesson's reading. The behaviour, however, has been studied, and two papers reach opposite assessments of the same arrangement.

Oded Rozenbaum examined companies whose leaders highlight EBITDA in their annual earnings announcements. They invest in capital and borrow more than their competitors in the sector, and have weaker operating performance, which the author attributes to higher depreciation [@rozenbaum2019]. It is the mechanism of this lesson at full scale: the expense that the measure hides grows because nobody is held to account for it.

Matthew Bloomfield and colleagues looked at 8,000 yearly pay contracts, between 2006 and 2017, and propose that the omission is deliberate and can be good. People judged on final profit tend to cut investment that only pays off later. Taking that cost out of the bonus corrects the short-sightedness. And depreciation inherited from predecessors is in the past; charging it to someone who has only arrived distorts the next decision. In line with this, the use of EBITDA is higher at the start of a term and falls over time [@bloomfield2020, p. 1-3].

Who is right? The two papers give the condition. The shield helps when the natural tendency is to invest too little, and makes matters worse when it is to invest too much [@bloomfield2020, p. 13]. Neither drew lots to give companies one bonus or the other, so the choice of measure may be a consequence of the type of company. The useful question for a meeting is: **here, is there idle investment or a shortage of it?** If there are servers bought and switched off, a measure that hides capital is on the wrong side.

The IASB's technical staff summarise a nearby case. After leases came onto the balance sheet in the United States, companies cut long contracts and increased purchases. The change was larger in those with more reason to show a high EBITDA [@iasb2025, p. 29]. Another study in the same review saw 80% of the companies stay in the same group of rental intensity [@iasb2025, p. 20]. The two things live together: most companies change nothing, and some change in the direction that the measure rewards.

An annual budget creates a second push. Paul Décaire and Denis Sosyura examined the daily advertising spending of 539 companies. Those that reached the last month with money left raised their spending by 44%, and those advertisements sold less [@decaire2023, p. 2-3]. This is advertising, not technology. The mechanism, money that vanishes if it is not used, exists in any pot with an expiry date.

## The sentence everyone repeats, and where it came from
"The cloud turns CAPEX into OPEX" circulates as if it were a research result. A 2014 PhD thesis at the Federal University of Rio Grande do Norte lets us watch the sentence travel. In gathering the benefits of the cloud described by other texts, it records the swap of investment for expense among the most cited advantages [@medeiros2014, p. 15, 49]. Several of those texts rest on the Berkeley report of 2009. It is the same report that said it preferred another description [@armbrust2009, p. 10].

The thesis adds a caveat that the sentence tends to lose on the way: with a private cloud, a public body may need to invest in infrastructure to adapt what it has [@medeiros2014, p. 60]. The swap depends on the contracting model, not on the word.

The exercise is worth doing with any presentation: follow the sentence to its source. Quite often, whoever stands at the start of the chain said something more careful than whoever stands at the end.

## Who pays the bill that does not show
When one pot is full and the other is thin, someone works in between. Operations teams keep running what the project delivered without continuity funding. The hours of the people who develop start to be sorted in spreadsheets, with pressure for them to fall on the side that can be capitalised. Recording hours can be honest and useful. It stops being so when the person filling in the sheet knows which answer pleases.

Two rules protect everyone. Classification is decided in advance, by a written criterion, and not person by person at the end of the month. And nobody who records technical facts is judged by the percentage that became an asset.

# agora
## A sheet to take to the finance team
The sheet fits on one page and answers what the accountants cannot find out alone. The example is the Ipê network's, with invented amounts in thousands of pounds.

| Field | Completed example |
|---|---|
| what was contracted, in one sentence | dedicated capacity for the appointments system |
| parts of the price | dedicated server 90; support 20; configuration 40 |
| who controls the use, and who can swap the asset | the network decides the use; the supplier only swaps it if it breaks |
| firm term, and options to leave or renew | three firm years, one-year renewal |
| what stays with us at the end | nothing of the server; the configuration scripts, yes |
| who does the configuration, and whether it can be separated | an independent consultancy, under its own contract |
| date it is ready for use | 1 September, with the test that proves it |
| when it is paid for | yearly, in advance |
| cash year by year, everything included | 150, 110, 110 |
| the question we want answered | is the dedicated server a lease? |

Write the doubt as a question, and not as a request for a favourable answer. "Can we capitalise it?" invites people to look for a way. "What do we need to demonstrate?" invites them to check.

Do not use the sheet for small, routine spending. Ask the finance team the amount above which it wants to be told.

## Five questions for reading another company's number
The sheet is for use inside. To assess a supplier, a competitor or a company you may buy, put these questions to the published statements.

1. **Does operating cash minus investing cash grow with profit?** If profit rises and that difference does not, look for what has started to be capitalised.
2. **For how many years has capital expenditure exceeded depreciation?** By the growth theorem, this is expected in a growing company. In one that is not growing, it calls for an explanation.
3. **How much of the development was capitalised, and has that share changed?** A stable share is a policy. A share that jumps in a year with a tight target is a question.
4. **Does the published EBITDA include or exclude rentals?** Compare two companies only after levelling this.
5. **Has the wording of the accounting policies note changed?** A change of criterion often appears there before it appears in conversation.

No answer proves bad faith. Each has honest explanations, and the studies in the previous part show how hard it is to tell the two apart from outside. The questions help you know what to ask.

## When the right pot is empty
The situation is common: the best option is a service, and there is only capital money. Or the reverse. A script that asks nobody to twist the classification:

1. **Write the decision without mentioning pots.** Options, five-year cash with a range, risks, what changes for people.
2. **Ask the finance team to classify each option.** Bring the answer in writing, with a date.
3. **Show the mismatch in one line.** "The recommended option needs 4.2 a year of operating money, and the approved budget has 15 of capital."
4. **Ask for the swap from someone who can grant it.** A transfer between pots with the same overall cap is usually easier to defend than new money.
5. **If the answer is no, record the cost of the no.** "Keeping the pots as they are leads to option B, which costs X more over five years." This informs without accusing.
6. **Set the date on which the request comes back.**

Step 5 is the one that teaches the organisation most. After three similar records, the budget rule becomes the subject, instead of the project.

Do not use the script for small spending or in the middle of an incident. And do not use it to get round a cut that was decided with knowledge of its consequence: in that case, the decision has been made and should be respected.

## Exercises
::: exercicio 1. Classify with a reason
Give the likely treatment and the fact that supports it: (a) replacing burnt-out disks; (b) replacing all the disks with others that triple the capacity; (c) renting twenty tablets for three years; (d) a course so that the team can run the new database; (e) a software subscription paid in January for the whole year, seen on 31 January.
:::

::: solucao
(a) Expense: it is maintenance, and restores what was there. (b) Probably an increase in the cost of the asset, with the old disks written off: it is the Highland Railway, the machine now serves for more. (c) It may go to expense under the low-value exemption, since tablets are an example in the standard itself; it is the company's choice. (d) Expense: training stays out of the cost. (e) One twelfth is January's expense, and eleven twelfths are a prepayment.

A common mistake in (b): forgetting the write-off. The balance sheet would hold two sets of disks, and the machine has one.
:::

::: exercicio 2. Inside a lease
An identified piece of equipment is rented for four years, with a payment of 50 at the end of each year and a rate of 10%. Work out the initial liability, and the interest, depreciation and expense of each year. In which year does the expense fall below the payment?
:::

::: solucao
The initial liability is $50/1.1 + 50/1.1^2 + 50/1.1^3 + 50/1.1^4 = 158.49$. Depreciation in equal parts is 39.62 a year.

| Year | Interest | Depreciation | Expense | Debt at year end |
|---|---|---|---|---|
| 1 | 15.85 | 39.62 | 55.47 | 124.34 |
| 2 | 12.43 | 39.62 | 52.06 | 86.78 |
| 3 | 8.68 | 39.62 | 48.30 | 45.45 |
| 4 | 4.55 | 39.62 | 44.17 | 0 |

The total is 200, equal to the four payments, as the conservation theorem requires. The expense falls below 50 from year 3. Someone who shows only year 1 will say that the lease hurt profit; someone who shows only year 4 will say the opposite.
:::

::: exercicio 3. Two twin companies
Alpha and Beta spend the same on their own software, and that spending has grown 10% a year for many years. Alpha capitalises everything and spreads it over five years. Beta charges everything to expense. This year each spends 100 and earns 50 before that spending. Work out the profit of each. What happens if growth stops and spending stays at 100 for ever?
:::

::: solucao
By the steady growth theorem, with $g=0.1$ and $n=5$, Alpha's expense is 83.4. Alpha's result is $50 - 83.4 = -33.4$, and Beta's is $50 - 100 = -50$. The cash of both is $-50$.

If spending stays at 100, within four years Alpha's expense also reaches 100, and the two show the same result. On the balance sheet they remain different: Alpha keeps a balance of $100 \times (0.8+0.6+0.4+0.2) = 200$. Its return on assets will be lower than Beta's for ever, with the same business.
:::

::: exercicio 4. Prove what the measure lets through
Show that swapping a service with yearly cost $a$ for a lease with the same payments raises each year's EBITDA by exactly $a$, and that the sum of profits over the contract does not change.
:::

::: solucao
With the service, $a$ is an operating expense and lowers EBITDA by $a$. With the lease, the payments add up to $na$ and are recognised as depreciation of the asset, which adds up to $V$, and interest on the debt, which adds up to $na - V$, with $V$ equal to the present value. Both stay out of EBITDA by definition, so it rises by $a$ each year. The sum of the expenses is $V + (na - V) = na$, the same as the service's. Cumulative EBITDA rose by $na$ without a single pound staying in the bank.
:::

::: exercicio 5. The rate of the cap
A city department needs equipment of 900. Its budget allows 260 a year and does not accept a purchase above that. A supplier offers a rental at 260 for five years, paid at the end of each year. The city can raise money at 11% a year. Work out what the cap costs, in today's value, and write the sentence you would take to the meeting. Use $1/1.11 + \dots + 1/1.11^5 = 3.696$.
:::

::: solucao
The rental is worth today $260 \times 3.696 = 961$. The purchase costs 900. The cap costs 61 in today's value, about 7% of the equipment.

The sentence: "The yearly limit leads us to pay 1,300 over five years for something that costs 900. Even after the cost of money, that is 61 more. We ask for permission to buy in one financial year and reduce the next four."

Two caveats show mastery. The rental may include maintenance and replacement, and then the comparison is unfair: separate that amount. And the freedom to return the equipment has a price; if the department can end the contract with no penalty, part of the 61 is insurance, not waste. As public borrowing and purchasing have rules of their own, the legal team comes in before the meeting.
:::

::: exercicio 6. Qualifying question: Banco Alameda's data centre
Banco Alameda is fictional, and the amounts are invented, in millions of pounds. The servers in one of its two data centres are turning five. The departments have brought data that do not fit together.

- **Infrastructure**: renewing everything costs 12, plus 1.5 a year to operate. Of the current servers, 40% are fully depreciated and work with no unusual failures.
- **Cloud**: 4.2 a year, uncertain by 30% either way, and a migration of 3, of which 1.2 is own code. Nothing has been measured with real load.
- **Business**: demand will grow 25% a year. **Technology**: over the last three years it grew 5%.
- **Finance**: 15 is approved in the capital pot. The operating pot is frozen. The leadership bonus depends on EBITDA.
- **Risk**: the team that runs the data centre has four people, and two intend to retire within three years.

Write the recommendation on one page. Say what decides, what does not decide, what still has to be measured and how to deal with the frozen pot.
:::

::: solucao
**The five-year sum.** Renewing: $12 + 5 \times 1.5 = 19.5$. Cloud: $3 + 5 \times 4.2 = 24$, and the range runs from 17.7 to 30.3. The intervals overlap: the difference between the options is smaller than the uncertainty of one of them. Discounting at 10% a year, with the investment today and the other spending at the end of each year, they come to 17.7 and 18.9. The sum does not decide.

**What the measures say.** In year 1, assuming everything is in use from the start, renewal takes 1.5 off EBITDA and the cloud takes 6.0, counting the 1.8 of the migration that does not become an asset. On profit, 3.9 against 6.2. Someone judged on EBITDA will see an abyss where the five-year sum sees a tie. This needs to be written down under its own name: a conflict between the measure and the decision.

**First defensible answer: go in stages.** Keep the 40% that work, replace 60% now for 7.2 and decide the rest in two years. If running the old ones costs 0.6 more a year, the total with no new purchase is 17.7, and with a second purchase of 4.8 it is 22.5. What the difference buys is information: in two years we shall know who was right about demand. It requires a plan for failures of the old servers and for the departure of the two people.

**Second defensible answer: migrate in parts.** Start with the peak loads, where paying for use yields more, and measure. The strong argument here is the small team, not the price. It requires unfreezing part of the operating pot, with the same amount taken from the capital pot.

**Answers that fail.** Choosing renewal because 15 is approved in capital: that is spending the pot, not deciding. Choosing the cloud because "OPEX is better". Using the business's 25% or technology's 5% without saying why. Asking the accountants to capitalise the whole migration so that EBITDA works out.

**Marking criteria.** Cash total with a range, 25 points. Conflict in the measure named and sent to whoever governs the bonus, 20. Demand treated as uncertain, with the data that would settle it, 20. Classification proposed with the doubt handed to the finance team, 15. The people in operations treated as part of the decision, 10. A review date and trigger, 10.
:::

## A small, feasible research plan
**Question.** Did the 2021 decision on configuring cloud software change what Brazilian listed companies capitalise?

**Data.** Statements filed with the Brazilian securities regulator are public. Choose 40 companies in software-intensive sectors. Read the notes on accounting policies and intangibles from 2019 to 2023.

**Method.** Two people code each note without seeing the other's answer: does it mention the decision, did the policy change, was a balance written off, how much. Measure agreement before using the numbers. Describe first; only then compare those that used a lot of third-party software with those that used little.

**Threats.** Companies may write off a balance without citing the decision. The pandemic affected the same years. Those that write better notes appear to change more. Forty companies allow you to describe, not to estimate a small effect.

# lembrar
## What is in dispute now
**The rule for cloud software.** IFRS and the American standard reach different answers for configuration and implementation. In September 2025, the United States abandoned the division of a project into stages and moved to capitalising from the moment funding is committed and completion is probable, with no major development uncertainty [@rsm2025, p. 3-5]. The text we read comes from an audit firm that reproduces passages of the standard. Someone working in a group with its head office there and operations in Brazil may have two numbers for the same project, both correct.

**What to count as performance.** From 2027, in Brazil, management's own measures come with a reconciliation. It remains to be seen whether this reduces the power of EBITDA inside companies, where the standard does not reach.

**Separate or merge the pots.** The case for total expenditure was born to remove a bias. Ten years later, some recommend going back. The evidence on both sides is weak, and that is a result: nobody should import another sector's rule with certainty.

**To measure or to govern.** For those who follow the standard, a good classification is one that portrays well. For those who study accounting as a social practice, it is an instrument that distributes power. The two positions can be tested with the same question: if a company merged its pots tomorrow, would the architecture change? If nothing changed, classification only described. If a lot changed, it governed.

## Open problems, and how to investigate them
::: aberto Does the label change the architecture inside a company?
We have evidence for taxes and for regulated tariffs. In this search we did not find a study that observes the technical choice project by project.
**Method:** follow architecture proposals before and after a company merges its pots, comparing with units that have not changed yet.
**Data:** decision records, funding requests and actual cost over 24 months.
**Threat:** units that change first may be the best managed.
**What would change the conclusion:** the same share of purchase proposals after the merger, with a narrow interval around zero.
:::

::: aberto Does talking more about the cloud inform readers of the accounts?
A 2026 dissertation at the University of South Dakota measured the text of annual reports from 2004 to 2025. Optimistic language about the cloud came with more disagreement among analysts; firmer language, with less [@askar2026].
**Method:** separate the accounting sentence from the promotional one and test each.
**Threat:** companies with a more uncertain future may use a more optimistic tone, and the uncertainty would explain both.
:::

::: aberto Is capitalising a signal or make-up?
Germany and Brazil gave answers that do not fit together, with small samples and different measures.
**Method:** follow capitalised projects until write-off or success, and compare those capitalised close to an earnings target with the rest.
**Data:** it is internal, and requires an agreement with companies or a regulator's access.
**What would change the conclusion:** the same failure rate in both groups would weaken the make-up reading.
:::

## What to take away
Three sentences survive everything read here.

Classification moves expense through time and neither creates nor erases spending. The shift looks like a gain while the company grows and sends its bill when the company shrinks.

Whoever chooses by a subtotal chooses by what the subtotal hides. To compare a purchase with a service, add up all the cash, with a range, and put the leadership's measure beside it, under its own name.

The border follows control, and control is a fact that the technical team knows. Bringing that fact clean, at the right time, is the contribution nobody else can make.

Nothing here is accounting, tax or investment advice. The treatment of a real case belongs to someone qualified, with the contract in hand.
