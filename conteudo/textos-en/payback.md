# ideia
## One measure counts time, the other counts proportion, and both keep quiet about the rest
The lesson's two definitions take one sentence each. Written with symbols, they show exactly what information each one throws away.

::: definicao Simple payback and discounted payback
A project requires $I$ today and gives back $F_1, F_2, \dots, F_n$ at the end of each year. Let $S_t = -I + F_1 + \dots + F_t$ be the cumulative balance. The **simple payback** is the first date on which the balance stops being negative. If that happens during year $t$, we assume the gain arrives little by little and add the fraction that was missing:
$$ \mathrm{PB} = (t-1) + \frac{-S_{t-1}}{F_t} $$
The **discounted payback** does the same sum with each gain brought back to today, $F_t/(1+r)^t$.
:::

::: definicao Return on investment of a project
$$ \mathrm{ROI} = \frac{(F_1 + \dots + F_n) - I}{I} $$
:::

Read what is missing on each side. Payback loses everything that comes after the date of return, and it loses size: 10 thousand back in two years and 10 million back in two years get the same score. ROI loses the order of the gains. Shuffle $F_1, \dots, F_n$ any way you like, and the ROI does not move.

There is a deeper difference, and it helps in using both. **Payback is a measure of exposure.** It answers "how long am I out of pocket if everything stops?". **ROI is a measure of proportion.** It answers "how much is left over per pound put in?". Neither of them answers "is it worth it?", which is NPV's question, in [aula:vpl].

## Those who banned interest reinvented payback
Payback is usually presented as a rule of thumb for people without training in finance. One story shows that it is more than that.

In the Soviet Union, charging interest on capital went against doctrine. The engineers who designed factories had a very concrete problem all the same. A factory could be built in a cheap way that spent more every year, or in an expensive way that spent less. Which should they choose? Alexander Rudnicky, in a 1968 dissertation at the University of Ottawa, describes the way out: the **recoupment period** [@rudnicky1968, p. 48-49]. The extra investment was divided by the extra yearly saving:
$$ T = \frac{I_1 - I_2}{C_2 - C_1} $$
If the time fell below the standard for the sector, the expensive version was built.

His example is a textile plant. The mechanised version costs 2.5 million roubles, half a million more than the other, and saves 100 thousand a year. The time is five years. If the sector's standard is five, it passes [@rudnicky1968, p. 50]. Now turn the fraction upside down: 100 thousand over 500 thousand is 20% a year. The forbidden rate had come in through the back door, as Rudnicky himself remarks [@rudnicky1968, p. 50].

Orthodox economists noticed, and protested. After a long controversy the method was allowed: a provisional official instruction in 1956 and a definitive one in 1960. The maximum periods varied by sector and were much longer in heavy industry than in light industry. The official explanation was technical. Rudnicky says they seemed to reflect the priority given to some sectors [@rudnicky1968, p. 51].

Three lessons from this story hold for any investment committee.

**A payback cut-off is an interest rate in disguise.** Whoever writes "up to two years" has chosen a rate, even without knowing which. The part "Watch it unfold" does the translation.

**The cut-off carries politics.** Whoever sets different periods for different areas is handing out money. That may be right, as long as it is said.

**The rule appears where the other piece of information is missing.** There, what was missing was permission to speak of interest. In a small company today, what is missing is someone who can answer "what is our rate?". Payback does not need the answer, and that is its greatest attraction.

## ROI was born to watch over finished factories
ROI has a more precise birth certificate. Donaldson Brown was an electrical engineer who sold explosives at DuPont. In 1914, by then in the treasury and with no training in finance, he created a formula that combined earnings, working capital and investment in plant into a single measure [@hagley2015]. Dale Flesher and Gary Previts report that by the 1950s the technique had become the dominant approach to financial management in industrial companies [@flesher2013].

Brown's formula opens the return into two parts:
$$ \frac{\text{profit}}{\text{investment}} = \frac{\text{profit}}{\text{sales}} \times \frac{\text{sales}}{\text{investment}} $$
The first is the margin. The second is the turnover, that is, how many times the money invested passes through sales in the year. A jeweller earns by margin, and a corner shop by turnover. Both can have the same ROI.

Notice the use. Brown compared **departments that were already running, year by year**. His ROI has one year of profit on top and the capital employed underneath. The ROI of a business case has the gain of several years on top and the initial spending underneath. The two sums share a name and cannot be compared.

| Name on the slide | On top | Underneath | Period | What it is for |
|---|---|---|---|---|
| project ROI | total gain minus cost | total cost | the whole life, which must be stated | describing a project that is over |
| average yearly ROI | the same, divided by the years | total cost | an "average" year | comparing with a rough benchmark |
| accounting ROI, or return on capital | the year's profit | capital on the balance sheet | one real year | following an area that is running |
| multiple | everything that came back | everything that went out | the whole life | funds and long contracts |

A good part of the arguments about ROI is people comparing different rows of this table. What goes into each part of the fraction is the subject of [aula:roiarmadilha].

## "ROI of 100%" can be excellent or mediocre
Without a period, the percentage says nothing. With a period, it still has to be turned into something comparable. There are two ways, and they disagree.

| Total ROI | Period | Divided by the years | Compounded, if everything returns at the end |
|---|---|---|---|
| 50% | 1 year | 50.0% | 50.0% |
| 50% | 6 years | 8.3% | 7.0% |
| 100% | 3 years | 33.3% | 26.0% |
| 100% | 5 years | 20.0% | 14.9% |
| 100% | 10 years | 10.0% | 7.2% |

The first conversion is $\mathrm{ROI}/n$. It exaggerates when the money only comes back at the end, because it ignores interest on interest. The second is $(1+\mathrm{ROI})^{1/n} - 1$. It understates when the money comes back gradually, because it assumes that nothing arrived earlier.

At the Girassol school, the solar panels have an ROI of 100% in five years. The yearly average is 20%, and the compounded rate 14.9%. The rate that respects the dates is the IRR: 24.8%. It is above both because more than half of the cost is already back in the second year. Anyone who wants a yearly rate should work out the IRR, with the care described in [aula:tir], and leave the total ROI in peace.

## The same question, counted in energy and in years of life
The idea of "time until it makes up for itself" does not depend on money. Other fields use it with their own currencies, and that helps us see what it is.

People who study solar power calculate the **energy payback**: how long a system takes to generate the energy spent on making it. The German institute Fraunhofer reports about 1.1 years for systems made in Europe and installed in the north of the continent, and 0.9 years in the south. A system with a life of twenty years would give back twenty times the energy it consumed [@fraunhofer2026, p. 8]. Compare that with the 4 to 10 years of payback in money that you will see further on. It is the same roof. **Each currency has its own payback, and one does not replace the other.**

The question in carbon is identical. Replacing a server with a more economical one emits carbon when the new one is made and avoids emissions during use. If the replacement comes before the saving has made up for the manufacture, the energy bill improves and the climate's gets worse. Anyone proposing the replacement for environmental reasons should show that period, and not only the financial one.

Medicine has the most serious version, in which the currency is people's lives. It appears in the part "Watch it unfold".

## Neighbours that lend out their name
**Operating break-even.** This is the quantity sold that covers the month's costs. A company can break even every month and never recover what it invested at the start.

**Customer acquisition payback.** This is how many months of a customer's margin pay for the cost of winning them. The idea is the same, applied to a person and not to a project. It is in [aula:saas].

**The term of the loan.** Payback is not the date when the debt ends. A project can pay for itself in four years and have instalments for five.

**Price to earnings.** When a share is said to cost "15 times earnings", the number is a relative of payback: how many years of earnings equal to today's would pay the price. Graham and Harvey read it this way [@graham2001, p. 196]. It inherits both defects, because it sees neither growth nor time.

**Time to first value.** This is when someone uses the solution for the first time. It is what product teams usually shorten. It shortens payback when use brings in money.

# imagine
The garden is right to separate two questions that look like one. Cida can think the lettuce is better on the first and the apple tree better on the second, without contradicting herself.

It misleads on three points. A garden takes both plants, side by side. In the school's case, there is money for only one project, and the speed of one does not make up for the absence of the other.

The image also assumes that the apple tree will live. If the land is rented and the contract may end in three years, planting lettuce is not a lack of vision. It is the right answer for someone who may be told to leave. A large part of the serious defence of payback, which you will see further on, is in that sentence.

And it hides who is hungry today. Cida can only wait for the apples if she has something to eat in the meantime. For a family or a company with no reserve, getting the money back early is a condition for continuing to exist. Whoever has a reserve and uses the same rule is paying for a protection they do not need.

# preveja
## Getting back to zero weighs more than it should
Ask someone how an investment is going, and the answer usually starts with "I have got my money back" or "not yet". Zero works like a finishing line.

Richard Thaler and Eric Johnson studied how past results change risky choices. After a loss, options that offer a chance of getting back to the starting point become especially attractive. The authors call this the break-even effect [@thaler1990]. The study is about gambles, and the link to projects is ours: payback measures the date on which that feeling of loss ends. It is the measure that most resembles the way people keep money in their heads.

This explains two frequent errors of prediction.

The first is thinking that the project "has paid for itself, so now it is profit". From year 3 onwards, Girassol's solar panels are still the same investment, and half of their value is still to come. Switching off a system because it has paid for itself throws away the good part.

The second is the opposite: keeping a bad project until it breaks even. The money that went out does not come back through persistence. The decision to continue looks at what is still to be spent and what is still to be received.

## Almost everyone works it out, and few people decide with it alone
Payback appears in the surveys with more than half of the companies saying they use it always or almost always, in the United States, Canada and Brazil. The table of the three studies is in [aula:vpl]. What interests us here is what it does not show: **who** uses it and **in what role**.

In the North American study, with 392 finance directors, it is the most used technique after those that discount the flow. Small companies use it almost as much as NPV, and large ones far less [@graham2001, p. 200]. In Brazil, among the smaller companies in the 2005 sample, payback is the most common technique, ahead of NPV and IRR [@benetti2022, p. 7-8]. Carlos Correia, reviewing surveys from several countries, finds the same pattern: small companies lean on payback and accounting return, large ones on discounted flow, and most use more than one method [@correia2012, p. 28].

The role is the most forgotten point. Glenn Boyle and Graeme Guthrie recall a survey of multinationals in which 5% had payback as their main method and 38% used it as support [@boyle2006, p. 6]. Correia describes the Australian case in a useful way: the most popular method was not the most important one [@correia2012, p. 15]. **Saying "companies use payback" is true and tells you almost nothing.** The better question is whether it approves, whether it vetoes, or whether it only appears on the slide.

## Payback hardly moves when the value changes eightfold
There is a prediction that almost everyone gets wrong: if payback changed little, the project changed little.

Brunna de Sousa studied, in a dissertation at the Federal University of Itajubá, three solar power systems in homes in Fortaleza, in the north-east of Brazil. For one of them, costing 20 thousand reais, bought outright and under the old rules for selling energy back, she varied the yearly rise in the electricity tariff. The central scenario used 11.35% a year. The other two went seven points up and seven points down [@sousa2023, p. 87].

| Yearly rise in the tariff | Payback | NPV over 25 years |
|---|---|---|
| 18.35% | 4 years and 4 months | R\$476,971 |
| 4.35% | 5 years and 6 months | R\$61,009 |

The period changed by 14 months. The value changed almost **eightfold**.

```svg alt="Two pairs of bars. Payback goes from 4.3 to 5.5 years when the yearly rise falls from 18% to 4%. NPV goes from 477 thousand to 61 thousand reais" legenda="Payback sees almost nothing of what changed. Each pair compares the same solar system with a yearly tariff rise of 18% and of 4%. On the left, the time to get the money back. On the right, the value over 25 years. The data are from Brunna de Sousa's dissertation."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="100" y="26" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">payback</text><text x="300" y="26" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">NPV over 25 years</text><path d="M200 40V238" stroke="#a9b7c6" stroke-width="1" stroke-dasharray="4 5"/><path d="M16 206H184M216 206H384" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="102.008" width="54" height="103.992" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="61" y="94.008" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4.3 yrs</text><rect x="114" y="74" width="54" height="132" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="141" y="66" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">5.5 yrs</text><rect x="234" y="62.9" width="54" height="143.1" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="261" y="54.9" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">R$477k</text><rect x="314" y="187.7" width="54" height="18.3" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="341" y="179.7" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">R$61k</text><text x="61" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">18%</text><text x="141" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="261" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">18%</text><text x="341" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="200" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">yearly rise in the electricity tariff</text></svg>
```

The explanation lies in the date. In four or five years, the difference between one tariff rise and another has hardly had time to act. In twenty-five, it dominates. Payback looks only at the first years, which happen to be the most predictable. That is why it seems stable, and the stability is blindness.

Two cautions about the numbers. The study discounts the flows at 5.79% a year, which is a measure of inflation, and a tariff rise of 18% for twenty-five years is an extreme scenario. The NPVs are large because of these choices. The contrast between the two columns does not depend on them.

Keep the practical version: **a short payback with a very uncertain value calls for a discussion of what comes later. Payback will not ask for that discussion on your behalf.**

# rodar
## Translate the cut-off: what rate is it asking for?
"Only projects that pay back in two years get through here." The sentence sounds like prudence. The table shows what rate of return it demands, for projects that earn the same amount every year.

| Payback demanded | Project lasting 5 years | Lasting 10 | Lasting 20 |
|---|---|---|---|
| 1 year | 97% a year | 100% | 100% |
| 2 years | 41% | 49% | 50% |
| 3 years | 20% | 31% | 33% |
| 4 years | 8% | 21% | 25% |

You can redo any cell in a spreadsheet. The function that works out the rate of a series of equal payments is called RATE. It asks for three numbers: how many years it lasts, how much comes in each year, and what it cost, with the sign reversed. For a two-year payback and a ten-year life, use 10, 1 and −2: the spreadsheet gives 49%.

To check it on paper, go the other way. At 49% a year, receiving 1 a year for ten years is worth $(1 - 1.49^{-10})/0.49 = 2.0$ today. That is the cost, two years of gain, and the NPV is zero.

Read the row for 2. For a project that lasts ten years, demanding a two-year payback means demanding **49% a year**. For one that lasts five, 41%. If the company's cost of capital is 12%, it is turning down everything that returns between 12% and 49%, without having discussed that range.

Now compare the last two columns. Doubling the length, from ten to twenty years, hardly changes the rate, and there is a reason.

::: teorema The inverse of payback is a ceiling for the rate
A project costs $I$ and gives back $F$ a year for $n$ years. Let $P = I/F$ be the simple payback and $\rho > 0$ the IRR. Then
$$ \rho = \frac{1}{P}\left(1 - (1+\rho)^{-n}\right) < \frac{1}{P} $$
and $\rho$ tends to $1/P$ as $n$ grows.
:::

::: demonstracao
The IRR makes the cost equal to the present value of the instalments: $I = F\cdot\frac{1-(1+\rho)^{-n}}{\rho}$. Divide by $F$ and multiply by $\rho/P$. The equality appears. The bracket lies between 0 and 1, which gives the inequality. With $P$ fixed, the IRR rises with $n$, so $(1+\rho)^{-n}$ goes to zero and the bracket goes to 1.
:::

Out of this comes a sum you can do in your head: **divide 1 by the payback and you have the highest rate the project can return**. A payback of four years: at most 25% a year. The approximation is good when the project lasts well over twice the payback, and poor when it does not last long. With a payback of four and a life of five, the rate is 8%, not 25%.

## What the factories showed when someone looked
The cut-off companies really apply can be measured without asking them. Soren Anderson and Richard Newell used a United States government programme that sends university teams to small and medium-sized plants, free of charge, to point out energy savings. Months later, the team rings and asks what was done. There are 38,920 projects at 9,034 plants, from 1981 to 2000 [@anderson2004, p. 8, 10].

The average payback of the recommended projects was 1.29 years. **Only 53% were adopted** [@anderson2004, p. 11].

For the 5,264 plants that accepted some and refused others, the authors located the cut-off point. The median was 1.2 years, equivalent to a required rate of about 80% a year. In 79% of them, the cut-off was below two years [@anderson2004, p. 20-21]. It matches what the companies themselves say when asked: 85% find a payback of more than two years unattractive [@anderson2004, p. 22].

Before concluding that the plants are mistaken, read the reasons on record. Among projects with a concrete reason noted down, more than 75% were refused for economic reasons, many of them outside the audit's spreadsheet: the risk of halting production, a change in operations, inconvenience to people. Lack of cash accounted for about 10%, and lack of staff to analyse and carry out the work, for 11% [@anderson2004, p. 22-23].

The authors' conclusion is cautious and useful to us: when a project that looks good on paper is refused, there may be a cost the sum did not see [@anderson2004, p. 23]. The page numbers are from the discussion version of 2002. The data also have a limit: cost and savings are estimates by the audit team, not measurements.

## A world in which the short cut-off is right
Imagine that each year there is a chance of the project stopping and never earning anything again: the contract falls through, the law changes, the technology ages, the sponsor leaves. Let us repeat Girassol's case with that chance, without discounting for time.

First do one row by hand, with a 20% chance of stopping each year. The chance of the project being alive is 0.8 in year 1, 0.64 in year 2, 0.512 in year 3, 0.41 in year 4 and 0.33 in year 5. Multiply each gain by the chance for that year, add up and take off the cost:

- **Enrolment:** $60 \times 0.8 + 60 \times 0.64 + 10 \times 0.512 = 91.5$. Minus 120, that is −28.5.
- **Solar panels:** $24 + 25.6 + 25.6 + 24.6 + 19.7 = 119.4$. Minus 120, that is −0.6.

The other rows come out the same way. The values are the average gain, in thousands of pounds:

| Chance of stopping each year | Enrolment | Solar panels |
|---|---|---|
| 0% | 10.0 | 120.0 |
| 10% | −10.1 | 50.6 |
| 20% | −28.5 | −0.6 |
| 30% | −45.2 | −37.8 |
| 40% | −60.2 | −64.4 |
| 50% | −73.8 | −83.1 |

Without risk, the solar panels win by 120 to 10. With a 20% chance of stopping each year, they still lose less, and both already make a loss on average. Between 30% and 40%, the order flips: online enrolment, which pays back early, moves ahead. **Payback chooses correctly when the future can be cut off all at once.** In those worlds, the gain of year 5 is almost fiction.

The table also shows what payback does not do. With 40% risk, both projects lose money. The rule "the one with the shortest payback" chooses the less bad and does not warn that the right thing is to do neither.

::: teorema The longest acceptable payback, with a risk of interruption
A project costs $I$ and would earn $F$ a year for $n$ years. Each year it survives with probability $1-h$, independently. With a discount rate $k$ for time, the expected NPV is positive if and only if the simple payback $P = I/F$ is less than
$$ P^* = \sum_{t=1}^{n}\left(\frac{1-h}{1+k}\right)^t < \frac{1-h}{k+h} $$
:::

::: demonstracao
The instalment of year $t$ arrives only if the project has survived $t$ years, which has probability $(1-h)^t$. The expected NPV is $-I + F\sum_{t=1}^{n} q^t$, with $q = \frac{1-h}{1+k}$. It is positive if and only if $I/F < \sum q^t$. Since $q<1$, the finite sum is smaller than the infinite one, $\frac{q}{1-q} = \frac{1-h}{(1+k)-(1-h)} = \frac{1-h}{k+h}$.
:::

In statistics, the name for this is survival. The cut-off does not ask "when does it come back?". It asks "how much of what is due to come back will still be alive?".

Now the cut-off stops being an inherited number and becomes a sum. With a rate of 10%, here is the longest payback still worth accepting:

| Chance of stopping per year | 5-year project | 10 years | 20 years |
|---|---|---|---|
| 0% | 3.8 | 6.1 | 8.5 |
| 5% | 3.3 | 4.9 | 6.0 |
| 10% | 2.9 | 3.9 | 4.4 |
| 20% | 2.1 | 2.6 | 2.7 |
| 30% | 1.6 | 1.7 | 1.7 |

```svg alt="Two curves of the longest acceptable payback. For the 20-year project it falls from 8.5 to 1.7; for the 5-year project, from 3.8 to 1.6. A horizontal line marks the 3-year cut-off" legenda="The right cut-off depends on the risk of the project stopping. On the vertical axis, the longest payback still worth accepting, in years, at a rate of 10%. Where the curve is above the dashed line, a 3-year cut-off turns down good projects. Where it is below, it approves bad ones."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M52 24V206H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="44" y="171.8" font-size="15" fill="#a9b7c6" text-anchor="end">2</text><path d="M52 166.8H372" stroke="#2a3644" stroke-width="1"/><text x="44" y="132.6" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><path d="M52 127.6H372" stroke="#2a3644" stroke-width="1"/><text x="44" y="93.4" font-size="15" fill="#a9b7c6" text-anchor="end">6</text><path d="M52 88.4H372" stroke="#2a3644" stroke-width="1"/><text x="44" y="54.2" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><path d="M52 49.2H372" stroke="#2a3644" stroke-width="1"/><path d="M52.0 39.1L57.2 45.2L62.4 51.0L67.6 56.6L72.8 61.8L78.0 66.8L83.2 71.6L88.4 76.1L93.6 80.4L98.8 84.6L104.0 88.5L109.2 92.2L114.4 95.8L119.6 99.2L124.8 102.5L130.0 105.6L135.2 108.6L140.4 111.5L145.6 114.2L150.8 116.9L156.0 119.4L161.2 121.8L166.4 124.1L171.6 126.4L176.8 128.5L182.0 130.6L187.2 132.5L192.4 134.4L197.6 136.3L202.8 138.0L208.0 139.7L213.2 141.4L218.4 143.0L223.6 144.5L228.8 146.0L234.0 147.4L239.2 148.8L244.4 150.1L249.6 151.4L254.8 152.6L260.0 153.8L265.2 155.0L270.4 156.1L275.6 157.2L280.8 158.3L286.0 159.3L291.2 160.3L296.4 161.3L301.6 162.2L306.8 163.1L312.0 164.0L317.2 164.9L322.4 165.7L327.6 166.5L332.8 167.3L338.0 168.1L343.2 168.9L348.4 169.6L353.6 170.3L358.8 171.0L364.0 171.7" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M52.0 131.7L57.2 132.7L62.4 133.8L67.6 134.8L72.8 135.8L78.0 136.8L83.2 137.7L88.4 138.7L93.6 139.6L98.8 140.6L104.0 141.5L109.2 142.4L114.4 143.3L119.6 144.2L124.8 145.1L130.0 146.0L135.2 146.8L140.4 147.7L145.6 148.5L150.8 149.3L156.0 150.1L161.2 150.9L166.4 151.7L171.6 152.5L176.8 153.3L182.0 154.1L187.2 154.8L192.4 155.5L197.6 156.3L202.8 157.0L208.0 157.7L213.2 158.4L218.4 159.1L223.6 159.8L228.8 160.5L234.0 161.2L239.2 161.8L244.4 162.5L249.6 163.1L254.8 163.7L260.0 164.4L265.2 165.0L270.4 165.6L275.6 166.2L280.8 166.8L286.0 167.4L291.2 168.0L296.4 168.5L301.6 169.1L306.8 169.6L312.0 170.2L317.2 170.7L322.4 171.3L327.6 171.8L332.8 172.3L338.0 172.8L343.2 173.3L348.4 173.8L353.6 174.3L358.8 174.8L364.0 175.3" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M52 147.2H372" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 6"/><text x="116" y="58" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">project lasting 20 years</text><text x="60" y="179.2" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">lasts 5 years</text><text x="370" y="139.2" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">3-year cut-off</text><text x="52" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="156" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="260" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="364" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">30%</text><text x="212" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">chance of stopping, per year</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="7s" repeatCount="indefinite" path="M52.0 39.1L57.2 45.2L62.4 51.0L67.6 56.6L72.8 61.8L78.0 66.8L83.2 71.6L88.4 76.1L93.6 80.4L98.8 84.6L104.0 88.5L109.2 92.2L114.4 95.8L119.6 99.2L124.8 102.5L130.0 105.6L135.2 108.6L140.4 111.5L145.6 114.2L150.8 116.9L156.0 119.4L161.2 121.8L166.4 124.1L171.6 126.4L176.8 128.5L182.0 130.6L187.2 132.5L192.4 134.4L197.6 136.3L202.8 138.0L208.0 139.7L213.2 141.4L218.4 143.0L223.6 144.5L228.8 146.0L234.0 147.4L239.2 148.8L244.4 150.1L249.6 151.4L254.8 152.6L260.0 153.8L265.2 155.0L270.4 156.1L275.6 157.2L280.8 158.3L286.0 159.3L291.2 160.3L296.4 161.3L301.6 162.2L306.8 163.1L312.0 164.0L317.2 164.9L322.4 165.7L327.6 166.5L332.8 167.3L338.0 168.1L343.2 168.9L348.4 169.6L353.6 170.3L358.8 171.0L364.0 171.7"/></circle></svg>
```

A rule of two to three years is sensible for someone who loses one in five projects each year. Applied to a payroll system, which will exist for as long as the company does, it turns down a project that would pay back in six years and go on earning for twenty.

The model is this lesson's and has simplifications: equal gains, equal risk every year, total loss when it stops. The direction of the result agrees with what Mikhail Sokolov proves by another route: payback is the proper measure when the main doubt is whether the project will be ended early for outside reasons [@sokolov2024, p. 25].

## Medicine reached the same sum by another road
A test that looks for cancer in people without symptoms charges at once: discomfort, anxiety, complications, unnecessary treatment. The benefit, when it comes, takes years. It is an investment with money going out at the start and coming in at the end.

Sei Lee and colleagues asked how long. They pooled five trials of mammography and four of testing for hidden blood in stools, carried out in the United States, Denmark, the United Kingdom and Sweden. To prevent one death from breast cancer for every thousand women screened, an average of **10.7 years** went by, with a 95% interval from 4.4 to 21.6. For colorectal cancer, 10.3 years, from 6.0 to 16.4 [@lee2012].

The conclusion has exactly the shape of our theorem. Screening is most appropriate for people with a life expectancy above ten years. For a person whose likely life is shorter than the time to benefit, only the immediate risks remain [@lee2012]. Payback is compared with **survival**, and not with a round number chosen in a meeting.

Medicine does three things here that investment committees hardly ever do.

**It shows the interval.** From 4.4 to 21.6 years is an enormous range. A slide with "payback of 2.3 years" hides a similar one.

**It uses the benefit measured in randomised trials**, and not the one promised by whoever sells the test.

**It asks for whom.** The cut-off depends on each patient, and not on the hospital. In a company, the cut-off should depend on the system: how long should *this one* last?

The parallel has a limit that must be stated. A project that is turned down does not suffer. Deciding about a test is a conversation between the person and those who care for them, and no rule about time decides on its own. Nothing here is health advice.

# linhas
## When discounted payback and NPV say the same thing
The first pass showed that the discounted payback of the solar panels is 3.5 years. It remains to say what can be concluded from that. There is a situation in which it decides as well as NPV, and it is good to know the border.

::: teorema Discounted payback within the useful life
Suppose money goes out of the project only at the start: $I > 0$ and $F_t \ge 0$ for every $t \ge 1$. Then the discounted payback exists, and happens by year $n$, if and only if $\mathrm{NPV} \ge 0$.
:::

::: demonstracao
The discounted balance $D_t = -I + \sum_{s\le t} F_s(1+r)^{-s}$ never falls, because every instalment is positive or zero. If it reaches zero in some year up to $n$, it stays at or above zero in $D_n$, which is the NPV. In the other direction, if $D_n = \mathrm{NPV} \ge 0$ and $D_0 = -I < 0$, then the balance passed through zero on the way.
:::

The condition does all the work. Allow one payment at the end, and the conclusion falls. Harold Marshall, in the guide he prepared for the United States standards institute, gives an example that fits on one line: a project costs 1,000 and gives back 800, 500, −100 and −300. The simple payback is 1.4 years and the discounted one 1.7, both excellent. The NPV at 10% is **−140** [@marshall1984, p. 43].

In technology, that negative ending has names: switching off, migrating the data, paying the exit penalty, keeping up an old system nobody wants any more. Whenever there is a large expense after the date of return, the discounted payback gives a false approval.

## A formula for the discounted sum, and a limit that surprises
With an equal gain every year, there is no need to add instalment by instalment.

::: teorema Discounted payback with equal gains
Let $P = I/F$ be the simple payback. If $rP < 1$, the discounted payback is
$$ P_d = \frac{-\ln(1 - rP)}{\ln(1+r)} $$
If $rP \ge 1$, it does not exist: the project never pays for itself, however long it lasts.
:::

::: demonstracao
We want $P_d$ with $F\cdot\frac{1-(1+r)^{-P_d}}{r} = I$. Multiply by $r/F$: $1-(1+r)^{-P_d} = rP$. Then $(1+r)^{-P_d} = 1-rP$, which has a solution only if the right-hand side is positive. Take the logarithm. The formula appears in Marshall's guide [@marshall1984, p. 15-16].
:::

| Simple payback | Discounted at 5% | At 10% | At 15% |
|---|---|---|---|
| 2 years | 2.2 | 2.3 | 2.6 |
| 4 years | 4.6 | 5.4 | 6.6 |
| 6 years | 7.3 | 9.6 | 16.5 |
| 8 years | 10.5 | 16.9 | never |

For short paybacks, discounting changes almost nothing, and arguing about which version to use is a waste of time. For long ones, it changes everything. **A simple payback of eight years, at 15%, is a project that never pays for itself.** The rule of thumb: if payback times the rate gets close to 1, stop and work out the NPV.

The same formula comes back under other names. Mary Katherine de Souza proposed, in a dissertation at the Federal University of Pernambuco, an "investment break-even point" that includes the value of money over time and does away with choosing a maximum period [@souzamk2006]. In one of her examples, with 200 thousand invested, 37.5 thousand a year and a rate of 12%, the point falls at 9.02 years [@souzamk2006, p. 54]. We redid the sum with the formula above and got 9.01. For equal gains, the two are the same number. The difference is in the reading: she insists on looking at the profit left *after* the point, which is the right advice for any payback.

## When did you start counting?
The definition says "today". Proposals rarely say what day today is, and the choice changes the period more than any rate.

An invented case. A system costs 240, paid in twelve instalments of 20 during the implementation. Then it goes live, and adoption takes six months to reach the full gain, of 10 a month. The proposal divides 240 by 10 and announces "24 months".

| Counting from | The money is back in |
|---|---|
| the proposal's sum | month 24 |
| the day the gain became full | month 21 |
| the first day of use | month 27 |
| the first payment | month 39 |

The four rows describe the same project. The last is the one that matters to whoever looks after the cash, because it measures how long the money was away. And it is the one that appears least. Marshall's guide is clear on this point: you count from the date of the initial investment [@marshall1984, p. 10]. If the implementation takes a year, the year goes in.

## Inflation shortens payback without improving anything
A project costs 100 and earns 25 a year, at today's prices. The payback is four years. If prices rise 10% a year and the gain keeps up, the receipts in the money of each year are 27.5, 30.3, 33.3 and 36.6. The sum reaches 100 in **3.2 years**. With inflation of 5%, in 3.6.

The project did not improve. The pounds that came back buy less than the ones that went out. Anyone comparing a payback worked out with price rises against another worked out at today's prices is comparing two currencies. Discounting solves it, as long as the rate is of the same kind as the flow: nominal with nominal, real with real. The rule and the proof are in [aula:vpl].

The effect matters in contracts. A saving that follows inflation, such as wages or energy, shortens the nominal period. A receipt fixed by contract does not. Two projects with the same "25 a year" on the slide can have different periods purely because of the price review clause.

## The right cut-off changes with the project's life
A company usually has one cut-off. Theory asks for several. Anderson and Newell recall the condition under which the payback cut-off and NPV lead to the same decision: constant yearly gains and the same length of life [@anderson2004, p. 14]. Outside it, the cut-off equivalent to NPV moves.

With equal gains, NPV is positive when payback is less than the factor $a(r,n) = \frac{1-(1+r)^{-n}}{r}$, the same as for the annuity in [aula:vpl]. That gives a table of cut-offs:

| Useful life | Cut-off at 8% | At 10% | At 15% |
|---|---|---|---|
| 3 years | 2.6 | 2.5 | 2.3 |
| 5 years | 4.0 | 3.8 | 3.4 |
| 10 years | 6.7 | 6.1 | 5.0 |
| 20 years | 9.8 | 8.5 | 6.3 |

Compare it with a fixed cut-off of three years. It **approves** a project that pays back in 2.8 years and lasts three: at 10%, that destroys value. And it **turns down** one that pays back in five years and lasts twenty, with an NPV of 70% of the cost. The single cut-off errs in both directions, and the error has a known lean: it favours what ages quickly.

For a technology portfolio, the accumulated effect is visible. Projects for screens, reports and quick integrations get through. Infrastructure, data and security, which earn for many years, stay behind. Nobody decided that. The rule decided.

## In a platform, payback is counted in uses
A shared component, an internal library or a platform does not earn per year. It earns **per team that uses it**. Time comes in only afterwards.

The sum has been in the literature on software reuse for thirty years. Suppose that making an ordinary part costs 1. Making it reusable costs $E$, more than 1, because it takes more generalising, documenting and testing. Integrating the finished part into a product costs $b$, less than 1. Without reuse, $N$ products pay $N$. With reuse, they pay $E + Nb$. The investment pays for itself when
$$ E + Nb \le N \quad\Longleftrightarrow\quad N \ge \frac{E}{1-b} $$

William Frakes and Carol Terry brought together, in 1996, the models and the few measurements that existed. In a large air traffic control project, developing for reuse often cost **twice** as much as ordinary development [@frakes1996, p. 419]. Reusing only the programmed part, while redoing analysis, design and tests, has an estimated $b$ of 0.85. Reusing the requirements and the design as well, 0.08 [@frakes1996, p. 418]. Put both into the formula, with $E=2$:

| Cost of integrating, $b$ | Uses until break-even |
|---|---|
| 0.08 | 2.2 |
| 0.50 | 4.0 |
| 0.85 | 13.3 |

A study with real components found the same spread: two reuses for the simplest parts, about five for the middling ones and thirteen for the most complex [@frakes1996, p. 420]. **What decides a platform's payback is the cost to those who adopt it, and not the cost to those who build it.** Bringing $b$ down from 0.85 to 0.50 cuts nine uses from the journey. No saving in the building does that.

To get back to years, divide the uses by the pace of adoption. Four uses, with two teams joining each year, are two years, plus the time to build. If adoption depends on persuading each team, the pace is the most fragile assumption in the case, and it should appear in bold.

The authors' warning deserves repeating: none of the cost and benefit models they reviewed had been derived from data or validated with data [@frakes1996, p. 417]. The numbers are from another era, from projects in Ada. Use the formula, and measure your own $b$.

## Accounting ROI improves on its own as the equipment ages
Donaldson Brown's ROI uses the capital on the balance sheet. The balance sheet takes off depreciation every year. Let us follow a project whose true return is exactly 10% a year, from the first day to the last.

It costs 1,000, lasts five years and gives back 263.8 a year. That is the payment which, at 10%, exactly covers the cost: $263.8 \times 3.791 = 1{,}000$. Depreciation is $1{,}000/5 = 200$ a year, and profit is $263.8 - 200 = 63.8$, the same in every year.

In year 1, the capital on the balance sheet is 1,000. Accounting ROI is $63.8/1{,}000 = 6.4\%$. The capital used costs 10% of 1,000, or 100, and what is left of the profit after that cost is $63.8 - 100 = -36.2$. Repeat the sum with each year's capital:

| Year | Capital on the balance sheet | Profit | Accounting ROI | Profit minus the cost of capital |
|---|---|---|---|---|
| 1 | 1,000 | 63.8 | 6.4% | −36.2 |
| 2 | 800 | 63.8 | 8.0% | −16.2 |
| 3 | 600 | 63.8 | 10.6% | 3.8 |
| 4 | 400 | 63.8 | 15.9% | 23.8 |
| 5 | 200 | 63.8 | 31.9% | 43.8 |

```svg alt="Five bars of accounting ROI: 6.4%, 8.0%, 10.6%, 15.9% and 31.9%. A dashed line marks the true return, 10%" legenda="The equipment ages and accounting ROI improves. Each bar is the year's profit divided by the capital left on the balance sheet. The project returns 10% a year from start to finish, and no bar shows it."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M24 210H384" stroke="#a9b7c6" stroke-width="2"/><rect x="36" y="178" width="48" height="32" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6.4%</text><text x="60" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="106" y="170" width="48" height="40" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="130" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8.0%</text><text x="130" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="176" y="157" width="48" height="53" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="148" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">10.6%</text><text x="200" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="246" y="130.5" width="48" height="79.5" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="270" y="121.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">15.9%</text><text x="270" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="316" y="50.5" width="48" height="159.5" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="340" y="41.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">31.9%</text><text x="340" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M24 160H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 6"/><text x="26" y="128" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">true return</text><text x="26" y="146" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10%</text><text x="204" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">year of use of the equipment</text></svg>
```

The project did not change. The accounting return goes from 6.4% to 31.9%, because profit stands still and capital shrinks. **In no year is the number 10%.**

Now put a person in charge of that area, assessed by ROI. In year 5, she has 31.9%. If she replaces the equipment with an identical new one, she falls to 6.4%. The replacement may be the best decision for the company, and it is terrible news for her. It is one of the reasons why old systems survive: on the balance sheet, they look like the most profitable in the house. The rules of depreciation are in [aula:depreciar].

::: debate Can any conclusion be drawn from accounting ROI?
**No.** Franklin Fisher and John McGowan wrote in 1983 that there is no way to look at accounting rates of return and infer anything about economic profitability. The statement is quoted in the reply they received [@long1983, p. 1].

**Yes, on average.** William Long and David Ravenscraft, economists at a United States competition agency, replied in the same year. They pointed out a calculation error in the examples, said that they do not represent typical cases and that there is evidence that accounting profits say something about companies' performance [@long1983, p. 1-2]. They acknowledged, however, that the corrected sums made the examples range even *more* widely [@long1983, p. 3].

**Where each is right.** For comparing hundreds of companies, errors of age and growth partly cancel out, and the average informs. For judging one area, in one year, there is no average to come to the rescue. Before comparing the ROI of two areas, ask how old the assets of each one are.

We did not open Fisher and McGowan's article. What is here comes from the reply, written by people who disagreed.
:::

## The repair has existed for a long time: charge rent on capital
The last column of the table shows an alternative. **Residual income** is the year's profit minus the cost of the capital used in it. It is negative in the first two years and positive in the last three. Brought back to today, it adds up to zero, $-32.9 - 13.4 + 2.9 + 16.2 + 27.2 = 0$, which is the project's NPV. That is no coincidence.

::: teorema Residual income adds up to NPV, with any depreciation
Let $B_t$ be the capital on the balance sheet at the end of year $t$, with $B_0 = I$ and $B_n = 0$. The year's depreciation is $d_t = B_{t-1}-B_t$. Residual income is $R_t = F_t - d_t - rB_{t-1}$. Then
$$ \sum_{t=1}^{n}\frac{R_t}{(1+r)^t} = \mathrm{NPV} $$
for **any** choice of $B_1, \dots, B_{n-1}$.
:::

::: demonstracao
Substituting $d_t$, $R_t = F_t + B_t - (1+r)B_{t-1}$. Divide by $(1+r)^t$ and add up:
$$ \sum_{t=1}^{n}\frac{F_t}{(1+r)^t} + \sum_{t=1}^{n}\frac{B_t}{(1+r)^t} - \sum_{t=1}^{n}\frac{B_{t-1}}{(1+r)^{t-1}} $$
The last two sums cancel term by term, leaving $\frac{B_n}{(1+r)^n} - B_0 = -I$. The total is the NPV.
:::

The result says that accounting can choose whatever depreciation it likes: the sum does not change. Stefan Reichelstein went further and argued that residual income is the only linear measure, among those made from accounting data, that leads the person deciding to accept every project with a positive NPV, and only those [@reichelstein1997].

Notice that this holds for the sum, and not for each year. In year 1, residual income is −36.2. A manager who will be promoted in two years still has a reason to run away from a good project. The measure corrects the sum. The length of the term in post remains a human problem.

# quebre
## The payback the proposal promises and what the meter shows
Payback looks like a fact. It is a division between a cost that someone budgeted and a saving that someone imagined. When researchers went back to measure, they found surprises in both directions.

Meredith Fowlie, Michael Greenstone and Catherine Wolfram evaluated the largest residential energy efficiency programme in the United States with an experiment, on a sample of about 30 thousand homes in Michigan. The programme improves insulation and heating for low-income families. The saving forecast by the engineering models was **more than three times** the one measured. The cost came to about twice the energy saved. In other words, the work does not pay for itself on the energy bill alone. The authors looked for the most common explanation, that people start to heat their homes more, and found no meaningful rise in temperature [@fowlie2018].

Now the opposite case. A United States federal laboratory followed eight large buildings in California for years, six of offices, one laboratory and one hospital, after a fine tuning of their air and lighting systems. Taken together, the saving measured was **28% greater** than the one promised. The average hides the size of the spread: in one building, half of the forecast; in another, more than four times. And only 48 of the 81 recommendations had been carried out [@bourassa2004].

The second study brings a detail that touches payback directly. The electricity saving was about 10.5% in the second year and had fallen to nearly 8% by the fourth [@bourassa2004]. The adjustments get lost: someone changes a setting, a sensor drifts. Simple payback assumes that the first year's gain repeats itself. If it shrinks, the date of return runs away.

::: exemplo How far the date runs when the gain shrinks
A project costs 300 and promises 100 a year. Payback of 3 years. If the gain falls 15% a year, the instalments are 100, 85, 72, 61 and 52. The return happens in year 3.7. If it falls 35% a year, the sum of all the instalments, for ever, is $100/0{.}35 = 286$. **The project never pays for itself**, although the slide says three years.
:::

Eight buildings represent nothing beyond themselves, and the period includes an energy crisis that made everyone save more in 2001. What remains from the two studies is a habit: ask for the date of the measurement, and not only that of the forecast.

## One project, two ways of paying, two paybacks
Go back to the homes in Fortaleza. The system costing 20 thousand reais, under the old rules, pays for itself in 4 years and 10 months when bought outright. Financed over five years, at 1.61% a month, in **7 years and 5 months** [@sousa2023, p. 76, 81]. The panels are the same, and so is the sun.

Two opposite mistakes are born there. The first is to say that the project got worse. The project is the same; what changed was the second contract, the loan, which is expensive. The second is to ignore the difference, because "it is a good investment either way". For the family, the 31 extra months are real.

Notice who stands in each column. Those who already have 20 thousand reais buy outright. Those who do not, borrow. The same technology, on the same roof, gives the money back later to those who have less. When someone says that a family "does not understand that it pays for itself in five years", it is worth asking which of the two columns they are in.

The study also records the effect of a law. Brazil's Law 14,300, of 2022, began to charge gradually for the use of the grid by those who generate their own energy. With the full charge, the same system bought outright comes to pay for itself in 7 years [@sousa2023, p. 76]. Those who applied for the connection by January 2023 kept the earlier rules for many years [@sousa2023, p. 37]. It is the chance of interruption from the part "Watch it unfold", in a gentle version: the rule changes along the way, and having got in early becomes an asset. The study uses projections, and the regulation goes on changing. Check the current rule with the distributor and with whoever designs the system.

## Who gains from the hurry
If a short payback were only prudence, it would appear where there is risk. Economics offers another explanation, a less comfortable one.

M. P. Narayanan proposed in 1985 that managers know more about the projects than the market does. Projects that pay early show results early, and early results build a reputation. The preference for a quick return would serve the career, and not the company. The argument is summarised in an article by Tailan Chi and Dashan Fan, who also record that other authors have challenged it [@chi1997].

There is evidence that the pressure exists. John Graham, Campbell Harvey and Shiva Rajgopal heard from more than 400 finance executives. More than half, 55.3%, said they would delay the start of a project to meet an earnings target, even at a small loss of value [@graham2005, p. 35]. It is a statement about a hypothetical situation, in a questionnaire, in the United States. The direction is striking because people are admitting something that shows them in a bad light.

In technology, the everyday version has another face. A leader who stays in post for two years on average will not see the return of a four-year project. The two-year cut-off may be, without anyone saying so, the length of the term in post.

The question that separates the two explanations costs little: **"does the two-year cut-off come from the project's risk, from our cash or from our calendar?"** All three answers are possible. Only the first two are good reasons.

## The defence the textbooks left out
For decades, the textbooks treated payback as a mistake. Martin Weingartner, in 1969, was already asking for more curiosity: it is a crude measure of liquidity and of how fast uncertainty is resolved, and whoever wants to replace it has to offer something that solves those problems [@weingartner1969]. More recent work has given formal reasons.

**Waiting has value, and more so in long projects.** Boyle and Guthrie show that, when interest rates are uncertain and the investment cannot be undone, the minimum NPV that justifies investing *now* rises with payback. If rates fall tomorrow, the long project gains the most, and investing today throws that chance away [@boyle2006, p. 3-4]. They do not argue for always choosing the quickest. They argue that the slow one needs a larger NPV to get through [@boyle2006, p. 5].

**The damage can be small.** Ian Dobbs simulated a company that uses a hurdle rate of 25% and a maximum payback of three years, and compared it with the ideal decision. For projects with some growth or with volatile cash flow, the loss of value is modest. The reason is curious: the project turned down grows and gets through the following year [@dobbs2009, p. 19, 24].

**Companies have reasons they can explain.** Australia's central bank gathered four of them in conversations with companies: preserving cash, distrusting the distant future, offsetting the optimism of proposers, and sifting an excess of proposals when the person deciding knows less than the person asking [@rba2015, p. 5]. The period most often mentioned was three years [@rba2015, p. 4].

Now the other side of the same sources. Dobbs shows that the loss comes close to **100%** when the flow is stable and tends to fall [@dobbs2009, p. 18]. And he warns that his model does not hold for now-or-never projects [@dobbs2009, p. 21]. An internal system that saves repetitive work has exactly that stable flow. A regulatory requirement with a date is now or never. The conditions in which the short cut-off is harmless are those of a growing market, and not those of infrastructure.

::: debate Does a short payback cut-off protect or impoverish?
**It protects**, say the companies heard in Australia, because projections arrive inflated and cash is finite [@rba2015, p. 5]. Boyle and Guthrie add that the instinct fits the value of waiting [@boyle2006, p. 7].

**It impoverishes**, says Marshall, who works out the loss case by case and concludes that payback answers only one question well, that of the break-even year [@marshall1984, p. 41, 48].

**Where each is right.** The cut-off protects when the chance of interruption is high, when the project can come back to the table next year or when the numbers come from someone who wants the approval. It impoverishes when the asset lasts a long time, the gain is stable and the window closes. The first list describes a new app. The second, a database.

There is a way of dealing with optimism that does not use the clock: correcting the numbers by the history of similar projects, as [aula:vpl] shows. The short cut-off distrusts everyone equally and punishes most the person who made an honest estimate of a long project.
:::

## The rental that has no payback
Swapping a purchase for a subscription changes payback without changing the service. The table compares the two ways of having the same system, with invented numbers. Buying costs 300 and saves 120 a year. Subscribing costs 60 to set up and, after the monthly fee, leaves 45 a year.

| | Buy | Subscribe |
|---|---|---|
| Balance at the start | −300 | −60 |
| End of year 1 | −180 | −15 |
| End of year 2 | −60 | 30 |
| End of year 3 | 60 | 75 |
| End of year 4 | 180 | 120 |
| End of year 5 | 300 | 165 |
| Payback | 300 ÷ 120 = 2.5 years | 60 ÷ 45 = 1.3 years |
| Largest exposure | 300 | 60 |
| NPV at 10% | 154.9 | 110.6 |

The NPV needs one number only: at 10%, receiving 1 a year for five years is worth 3.791 today. Buying gives $120 \times 3.791 - 300 = 154.9$. Subscribing gives $45 \times 3.791 - 60 = 110.6$.

```svg alt="Two cumulative balances over five years. Buying starts at minus 300 and reaches plus 300; subscribing starts at minus 60 and reaches plus 165" legenda="The lowest point says how much can be lost. Each line is the cumulative balance. Subscribing crosses zero earlier and risks little. Buying risks five times as much and ends with almost twice the gain. Payback only tells you where each line meets zero."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M50 128H376" stroke="#a9b7c6" stroke-width="2"/><path d="M56.0 224.0L118.0 185.6L180.0 147.2L242.0 108.8L304.0 70.4L366.0 32.0" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M56.0 147.2L118.0 132.8L180.0 118.4L242.0 104.0L304.0 89.6L366.0 75.2" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><circle cx="56" cy="224.0" r="7" fill="#6aaeff"/><circle cx="56" cy="147.2" r="7" fill="#facc15"/><text x="70" y="230" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">buy: 300 at the bottom</text><text x="362" y="28" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">+300</text><text x="374" y="101.2" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">+165</text><text x="62" y="117.2" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">subscribe</text><text x="46" y="133" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="46" y="229" font-size="15" fill="#a9b7c6" text-anchor="end">−300</text><text x="46" y="152.2" font-size="15" fill="#a9b7c6" text-anchor="end">−60</text><text x="56" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="118" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="180" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="242" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="304" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="366" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="212" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">years</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M56.0 224.0L118.0 185.6L180.0 147.2L242.0 108.8L304.0 70.4L366.0 32.0"/></circle></svg>
```

The subscription pays for itself in 1.3 years against 2.5, and by that criterion it wins. NPV says the opposite: 110.6 against 154.9, if the system lasts the five years. Both things are useful, and the one that best sums up the difference is another: the **largest exposure**, the lowest point of the balance. Whoever buys can lose up to 300. Whoever subscribes, 60.

Take the question to the right side. The subscription costs 44 of expected value, in exchange for reducing what is at risk from 300 to 60. It is an insurance policy, and now it has a price. If the chance of abandoning the system in the first year is high, the insurance is worth it. If it is low, it came out expensive.

There is an extreme case. A service with no set-up cost has a payback of zero, or none, depending on the spreadsheet. Comparing payback with an option like that is comparing with a void. And there is a version that misleads: slicing a large project into stages so that each one has a short payback. The first slice usually brings the quick gain, and the last one the hard cost. Always ask for the cumulative balance of the whole programme.

Whether the spending appears as investment or as expense is another conversation, that of [aula:capex]. Payback does not change with the accounting name, although the ROI on the balance sheet does.

## Choosing by the period when the budget is short
"We have little money, so let us first do the ones that pay back fastest." The reasoning sounds good: the money comes back and finances the next ones. Marshall shows what happens with four projects and a budget of 1,800, at 10% [@marshall1984, p. 47]. The two with the shortest payback, at 1.2 years each, use the whole budget and create 609 a year. The best pair, with paybacks of 1.3 and 1.2, uses the same budget and creates **884**. The difference between the two choices is a tenth of a year in payback and nearly half as much again in value.

The cause is the useful life. The project preferred by the rule lasts two years. The one left out lasts eight.

But what about the argument that money that comes back early goes round again? It is worth testing it in the world most favourable to it. Suppose the school has no credit at all, that it can repeat the same project as many times as it likes, at any size, and that it puts everything that comes back into it. The question is how many new projects each option can fund each year.

The first two years fit on paper. In year 1, one solar project gives back 30, which pays for $30/120 = 0.25$ of a new project. In year 2, the original project gives back 40, and the quarter of a project gives back $0.25 \times 30 = 7.5$. That is 47.5, or 0.40 of a project. In a spreadsheet, each year is a row that adds up what the projects of the five previous years give back and divides it by 120:

| Year | New projects with enrolment | New projects with solar panels |
|---|---|---|
| 1 | 0.50 | 0.25 |
| 2 | 0.75 | 0.40 |
| 3 | 0.71 | 0.60 |
| 5 | 0.80 | 1.21 |
| 10 | 1.03 | 3.16 |
| 20 | 1.70 | 28.74 |

Online enrolment starts ahead: in the second year, it funds 0.75 of a new project against 0.40. By the fifth, it has lost the lead. In the twentieth, the solar panels fund almost 29 projects a year, and enrolment 1.7. **Even when the money goes round for ever, the payback period does not decide the race.** What decides it is a rate.

::: teorema The speed of the recycling is the IRR
A project costs $I$ and gives back $F_1,\dots,F_n \ge 0$, with more than one year of positive gain, among them $F_1$ and $F_2$. If all the money that comes back is put into copies of the same project, the number $x_t$ of new projects per year grows, in the long run, by the ratio $1+\rho$, where $\rho$ is the IRR.
:::

::: demonstracao
The money that comes back in year $t$ is $\sum_k F_k x_{t-k}$, so $x_t = \sum_{k=1}^{n} \frac{F_k}{I} x_{t-k}$. A solution of the form $x_t = \lambda^t$ requires $\sum_k F_k\lambda^{-k} = I$, which is the IRR equation with $\lambda = 1+\rho$. There is a single positive root, because the left-hand side falls with $\lambda$. For another root $z$, negative or complex, $I = \lvert\sum F_k z^{-k}\rvert \le \sum F_k \lvert z\rvert^{-k}$, so $\lvert z\rvert \le 1+\rho$. Equality would require all the terms $z^{-k}$ with $F_k>0$ to point in the same direction, and that, with $F_1$ and $F_2$ positive, happens only if $z$ is the positive root itself. The root $1+\rho$ dominates the others. Its weight is not zero, because a sequence that is always positive cannot be driven by roots that change sign or rotate. So the ratio $x_{t+1}/x_t$ tends to $1+\rho$.
:::

In the sum taken as far as year 20, the ratio between the last two years is 1.248 for the solar panels, whose IRR is 24.8%, and 1.051 for enrolment, whose IRR is 5.1%.

The theorem's world hardly exists: nobody installs the same solar roof 29 times. It serves to close a door. If payback does not rank the projects even there, "it comes back quickly and finances the next ones" needs other proof. Write down which the next ones are, with what gain and on what date. If they exist, they go into the sum as a whole programme.

## When the payback belongs to the supplier
There is a payback that hardly ever appears on the buyer's table: the seller's.

A supplier offers to set up a system "with no upfront cost". Someone paid for the set-up, and it was the supplier. Suppose it spent 400 and earns a margin of 150 a year. Its payback is 2.7 years. Now read the contract with that number in mind. The minimum term is three years. The penalty for leaving at the end of the second is close to what it has yet to recover: 100, without interest, or 184, with interest of 12% a year. **The lock-in period is the supplier's payback, written in legal language.**

This is not a swindle. It is the same prudence you would show. Knowing it changes the negotiation, because it reveals what the supplier cannot give up, which is letting you leave before the return, and what it can: lowering the penalty month by month, as the investment is repaid. After the date of return, the investment no longer justifies the penalty. If the penalty continues, the reason is another, and it is worth asking which. The clauses are in [aula:clausulas], and what ties you down beyond them, in [aula:lockin].

Brazil's public procurement law follows this reasoning in the open. It includes the **efficiency contract**: the contractor reduces an expense of the public body, such as the electricity bill, and receives a percentage of the saving. The term can go up to 10 years when there is no investment. If the contractor has to build improvements that later belong to the State, the term can reach 35 years [@lei14133, art. 6, LIII, and art. 110]. The legislator recognised that whoever invests needs time for the return, and tied the term to the investment. The law also deals with what happens when the saving does not come, and that is a matter for [aula:roiarmadilha]. This summary does not replace reading the law or legal advice on your case.

## When payback should stay out

| Situation | What happens | Use |
|---|---|---|
| choosing between alternatives | the shortest-lived one wins | NPV, or equivalent annuity |
| deciding the size of a project | the smallest wins | NPV of each size |
| large expense at the end | false approval | NPV with the switch-off included |
| legal obligation | there is no gain to count | lowest cost that meets the rule |
| security, privacy, access | the gain is a harm that does not occur | [aula:risco] |
| assessing people | it teaches them to choose what shows soon | value created, with context |

And when should it come in? In four uses, it is the right tool: measuring how long the cash is exposed; negotiating the first delivery of a long programme; setting a ceiling on projects that may be interrupted; and talking to people who have no discount rate. In all four, it comes in as a **limit**, and not as a score.

# agora
## Exercises, from warm-up to qualifying examination

::: exercicio 1. The three sums by hand
A workshop buys a piece of equipment for 90 and gains 20, 30, 50 and 40 in the following four years. Work out the simple payback to one decimal place, the ROI and the discounted payback at 10%.
:::

::: solucao
The balance goes from −90 to −70, −40 and +10. The return happens in the third year: 40 was missing and 50 came in, so $2 + 40/50 = 2{.}8$ years.

The ROI is $(140-90)/90 = 55{.}6\%$ in four years.

Brought back to today, the gains are 18.2, 24.8, 37.6 and 27.3. After three years, 9.5 is missing. The discounted payback is $3 + 9{.}5/27{.}3 = 3{.}3$ years. The NPV is 17.9.
:::

::: exercicio 2. What the committee is asking for
A committee approves only projects with a payback of up to three years. The area's projects last about ten years, with a stable gain. What rate is it demanding? The cost of capital is 13%. What would you say at the next meeting, in two sentences?
:::

::: solucao
From the lesson's table, 31% a year. The limit you can do in your head, $1/3 = 33\%$, already gave the order of magnitude.

A good way to say it: "Our three-year cut-off amounts to demanding 31% a year from projects that last ten, and our money costs 13%. Does that come from a risk we know about or from a number we inherited?" The question accuses nobody and obliges the answer to appear.
:::

::: exercicio 3. Two ROIs, two periods
Project A has an ROI of 60% in two years. Project B, 90% in four years. Compare them on a yearly basis, assuming everything comes back at the end. Then redo B assuming that the 190 units come back in four equal instalments.
:::

::: solucao
With everything at the end, A returns $1{.}6^{1/2}-1 = 26{.}5\%$ a year and B, $1{.}9^{1/4}-1 = 17{.}4\%$. A looks better.

With instalments of 47.5 a year, B's IRR is 31.7%, and the order flips. B's ROI is 90% in both cases. Without the dates, nobody can tell which of the two worlds is the real one.
:::

::: exercicio 4. The forgotten ending
A system costs 500 and gives back 300, 300 and 100. In the fourth year, switching it off costs 250. Work out payback, ROI and NPV at 10%. Which of the measures lied?
:::

::: solucao
The simple payback is 1.7 years. The ROI is $(450-500)/500 = -10\%$. The NPV is −75.0.

None of them lied. Payback answered when the balance became positive, and that did happen, in the second year. The balance turned negative again later, and it was no longer looking. ROI flagged the problem only because someone put the switch-off on the list.
:::

::: exercicio 5. The cut-off for a contract that may not be renewed
A service depends on a contract with an 85% chance of renewal each year. The rate is 12%. The project costs 400 and earns 150 a year, for up to six years. Find the longest acceptable payback and decide.
:::

::: solucao
With $q = 0{.}85/1{.}12 = 0{.}759$, the ceiling is $\sum_{t=1}^{6} q^t = 2{.}55$ years. The payback is $400/150 = 2{.}67$. Turn it down, narrowly: the expected NPV is −18.

Without the risk, the NPV would be 217. The uncertain contract costs 235. That number says how much it is worth negotiating a penalty for non-renewal or a minimum term of two years. The most useful answer is not "turn it down", but "turn it down on these terms".
:::

::: exercicio 6. The order of the gains
Take $n$ positive gains, with no set order. Show that, for a positive rate, the order from largest to smallest gives the highest NPV and the shortest simple payback, and that the ROI is the same in every order.
:::

::: solucao
**ROI.** It depends only on the sum, which does not change.

**NPV.** Suppose an order with $F_s < F_t$ and $s < t$. Swapping the two changes the NPV by $(F_t - F_s)\left[(1+r)^{-s} - (1+r)^{-t}\right]$, which is positive. Any order that is not decreasing can be improved by a swap. As there is a finite number of orders, the decreasing one is the best.

**Payback.** In decreasing order, the sum of the first $t$ gains is the largest possible, for each $t$. The cumulative balance is at or above that of any other order in every year. With gains arriving evenly within the year, it stays above between one year and the next, because it interpolates larger values. So it reaches zero earlier or at the same time.

Practical consequence: among projects with the same gains in different orders, payback and NPV agree, and ROI is indifferent. The quarrel between payback and NPV comes from what happens after the return, and not from the order.
:::

::: exercicio 7. The average of the fleet
A company has five pieces of equipment like the lesson's, aged 1 to 5, one of each. What is the accounting ROI of the set? Compare it with the true 10% and with that of each piece.
:::

::: solucao
Each one gives an accounting profit of 63.8, for a total of 319. Capital at the start of the year is $1{,}000+800+600+400+200 = 3{,}000$. The ROI of the set is **10.6%**, close to 10%.

The individual returns go from 6.4% to 31.9%. The mixture of ages cancels almost all the error. It is the argument of those who defend accounting ROI in large averages, and the reason why it fails in a small area whose equipment is all the same age.
:::

::: exercicio 8. No upfront cost
A supplier offers a system without charging for the set-up, with a higher monthly fee and a four-year lock-in. You find out that the set-up cost it about 300 and that its yearly margin is 120. What is its payback? What penalty would be reasonable for leaving at the end of the first year, without interest? What is odd about the four years?
:::

::: solucao
The payback is $300/120 = 2{.}5$ years. At the end of the first year, it has recovered 120 and 180 is missing. A penalty close to that, falling to 60 at the end of the second year and to zero halfway through the third, covers the investment.

The lock-in runs a year and a half beyond the date of return. That stretch does not protect the investment; it protects the revenue. It is the point to negotiate. A question that opens the conversation: "what do you invest here, and how long does it take to recover?". The answer may be off for good reasons, such as costs you do not see. The exercise is to propose a penalty that decreases, and not to prove that the other side is lying.
:::

::: exercicio 9. Two proposals, two clocks
Proposal X announces a payback of 20 months "from going live" and takes 10 months to implement, with everything paid at the start. Proposal Y announces 26 months "from the investment". Which gives the money back first? What other question would you ask?
:::

::: solucao
On the same clock, X takes $10 + 20 = 30$ months and Y, 26. Y gives it back first, although the number announced is larger.

It remains to ask whether X's 20 months assume the full gain from the first day. If adoption is slow, the period grows again. And there is the usual question: what does each one deliver after the return?
:::

## A case with more than one defensible answer

::: exercicio 10. The Boa Hora pharmacies and the 24-month rule
The pharmacy chain is fictional, and the amounts, in thousands of pounds, were invented. The house rule is clear: only projects with a payback of up to 24 months get through. Three proposals reach the committee.

| Year | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **A.** Automated customer service | −240 | 160 | 140 | 40 | 0 | 0 |
| **B.** Stock system, bought | −900 | 150 | 300 | 350 | 350 | 350 |
| **C.** The same system, by subscription | −150 | 60 | 150 | 180 | 180 | 180 |

B and C are the same system; only one will be done. What is known:

- The chain has 1,300 in cash and an agreement with the bank never to go below 300.
- Finance uses 10% a year.
- The 24-month rule was created in 2019, when the chain nearly closed. Nobody has reviewed it.
- Of the last ten systems introduced, two were abandoned before completing two years.
- C's contract allows a yearly price rise, and the supplier applied 15% a year to another client in the last two years.
- The manager of one shop says that the automated service will lengthen the queue for people who need to speak to the pharmacist. Nobody has measured it.

Make a recommendation, with numbers, and say what to do about the rule.
:::

::: solucao
**The starting sums.**

| | Payback | ROI in 5 years | NPV at 10% | Largest exposure |
|---|---|---|---|---|
| A | 1.6 years | 42% | 51 | 240 |
| B | 3.3 years | 67% | 204 | 900 |
| C | 1.6 years | 400% | 399 | 150 |

The rule approves A and C and turns down B. C's ROI impresses because of the denominator: the monthly fee is hidden inside the net gain.

**The price rise.** C's fee is the difference between B's gains and C's: 90 in the first year, 150 in the second and 170 after that. With a 15% rise from the second year on, C's gains become 60, 128, 125, 91 and 53. The payback hardly moves, 1.7 years. The NPV falls from 399 to **199**, a little less than B's. The 24-month rule sees none of this.

**Abandonment.** Two in ten before two years is equivalent to about 11% a year. With that chance, A's expected NPV falls to 4, B's goes to −114 and C's, without the price rise, stays at 237. These are only ten systems, and the estimate is fragile. The direction is firm: the option that puts 900 on the table on day one suffers most.

Defensible answers:

1. **C, with a cap on price rises written into the contract**, and A only after a trial in two shops that measures the queue. It uses 150 of cash and stands up to abandonment. You must say that, without the cap, the advantage over B disappears.
2. **B, outside the rule**, if the chain shows that the abandonment of the two systems had causes that will not be repeated. It leaves 400 in cash, above the floor. The cost of this choice is betting 900 on a sample of ten.
3. **C for two years, with an option to buy negotiated now.** It buys time to find out whether the system stays. It requires the price of the option in writing.

**The rule.** It protected the chain in 2019, when cash was short. Today there is 1,000 above the floor. The cut-off should become two: a limit on *exposure*, in pounds, tied to cash; and NPV for choosing among what fits within it. And it should be given a review date.

Not defensible: choosing C because it has an ROI of 400%; turning down B because the rule says so; approving A on payback without answering the shop manager.

**How to mark it.** Two points for each item: notices that B and C are alternatives and cannot be added; redoes C with the price rise; uses the abandonment history and states that the sample is small; separates exposure from value; treats the 2019 rule as an answer to a problem with a date; turns the shop manager's remark into a measurement. Two points are lost for comparing the ROIs of A, B and C without commenting on the denominator.
:::

## For use on Monday: the one-page sheet
It fits on a slide and replaces the sentence "payback is two years".

| Row | Completed example (fictional) | Why it is here |
|---|---|---|
| Largest exposure and date | 300 thousand, in March | it is what is lost if you stop |
| Simple and discounted payback | 2.5 and 3.0 years | a large gap means a long period |
| What happens after the return | another 2.5 years of gain; no exit cost | the part payback does not see |
| ROI, with period and base | 100% in 5 years, on 300 thousand | without these, do not compare |
| NPV, with the rate | 155 thousand at 10% | the choice between alternatives |
| What could interrupt it | contract with the supplier ends in year 2 | it is what justifies a short cut-off |
| Cut-off used and where it came from | 3 years; cash limit, reviewed in January | so that the rule does not turn into tradition |

And four sentences to keep at hand:

1. **"One divided by the payback gives the maximum rate."** For translating on the spot.
2. **"What happens the day after the return?"** For bringing the end of the project out of the shadows.
3. **"Does this cut-off come from risk, from cash or from the calendar?"** For separating prudence from hurry.
4. **"How much do we lose if we stop in the worst month?"** It is usually the question payback was trying to answer.

If you have no discount rate, start with the first and the last. Neither needs one. The lesson teaches the reasoning and does not replace guidance from a qualified professional on your case.

## A small study you can carry out
**Question.** In an organisation, does the payback cut-off change the make-up of the portfolio, with fewer long-lived projects than NPV would lead you to expect?

**Method.** Gather 30 to 60 proposals from recent years, approved and turned down. For each, note cost, gains per year, estimated useful life, payback, decision and the written reason. Work out the NPV with finance's rate at the time.

**Analysis.** Count how many proposals with a positive NPV were turned down and compare their useful life with that of the approved ones. Locate each area's cut-off as Anderson and Newell did: the midpoint between the longest payback accepted and the shortest refused.

**Threats to validity.** The longest proposals may never have been written, because everyone knows the cut-off. That is the most important part, and the one that is not in the archive: interview three or four people and ask what they gave up proposing. Useful life is estimated by whoever proposes. Thirty cases show a pattern and do not prove a cause.

**What the result would change.** If the rejected projects with positive NPV are few and small, the cut-off is working well as a sieve, and Dobbs is right there. If they are long and large, the company is paying dearly for a calendar rule.

# lembrar
## Where the discussion is open

::: aberto How much does the short cut-off cost in practice?
Dobbs calculates small losses in one class of projects and almost total ones in another, with a model [@dobbs2009, p. 18-19]. Anderson and Newell observe very short cut-offs and suspect costs the spreadsheet does not see [@anderson2004, p. 23]. **The measurement in the middle is missing:** how much value companies have really lost. **How to investigate:** find a group that changed the cut-off by decision of its head office, without changing strategy, and compare the units before and after. **Threat:** whoever loosens the cut-off usually has cash to spare. **What would change the conclusion:** units with a longer cut-off that approve more and create the same value.
:::

::: aberto Prudence or calendar?
The career explanation and the value-of-waiting one predict the same preference for quick projects. **How to separate them:** if it is the value of waiting, the preference should grow with uncertainty about interest rates. If it is the career, it should grow near the end of the term in post, with uncertainty standing still. **Data:** decisions with dates and the time in post of whoever signed. **Threat:** terms end more often in uncertain times, and the two effects mix.
:::

::: aberto What is the useful life of a system?
The right cut-off depends on the life and on the chance of interruption, and we hardly ever find either number in technology case studies. We did not find, in this search, a published and open measure of system survival in Brazilian companies. **How to investigate:** build a survival curve from an organisation's inventory: date in, date out, reason. **Threat:** systems abandoned without a formal switch-off stay on the list and make life look long.
:::

## What would make this lesson change its mind
**"Payback is a limit, and not a score."** If the dominant problem is interruption, it can be a score. A country at war, a contract that may fall in any month, a company with no credit: in those cases, ranking by period is an acceptable approximation, and Girassol's table with 40% risk shows it.

**"The short cut-off turns down infrastructure."** This is a deduction from the model and fits the direction of the data. We do not have a count in real technology portfolios.

**"Accounting ROI misleads."** In large averages, it misleads less. If your company compares dozens of units with assets of varied ages, the criticism loses force, as exercise 7 shows.

## If you keep three sentences
1. Every payback cut-off is an interest rate. Divide 1 by it and look at what appeared.
2. Payback measures how long you are exposed; what comes after the return decides whether it was worth it.
3. An ROI with no period, no base and no date is not a number. It is an adjective.

The third sentence is the whole subject of the next lesson. In [aula:roiarmadilha] you see what happens to the percentage when someone chooses what goes on top and what goes underneath.
