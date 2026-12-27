# ideia
## The definition asks for value, and leaves you to say what value is
The FinOps Foundation defines FinOps as a discipline of cloud financial management and a cultural practice, still evolving, that helps engineering, finance, technology and business teams decide together, with data, so as to get the most value from the spending. The wording dates from November 2021 [@fofdefinicao]. The name joins *Finance* and *DevOps*, the movement that brought the people who write a program closer to those who keep it running.

::: definicao FinOps, for this lesson
A lasting arrangement of **data**, **decision rights** and **routine** through which people who use pay-as-you-go technology can see the cost of their own choices, change them and keep the change in place. The arrangement is good to the extent that it improves decisions, and not to the extent that it lowers the bill.
:::

This wording belongs to the lesson. It exists because the official one leaves three questions open, and those are the ones teams argue about.

**Value for whom?** The same page says the practice is about making money rather than saving it [@fofdefinicao]. That is a position, and not a consequence of the definition. A public hospital, a cooperative and a company that has to survive a bad year give different answers.

**Whose cultural practice?** Calling something culture suggests that goodwill is missing. Much of what this lesson shows is drier: people decide according to what they can see and what it costs them.

**Cloud only?** Not any more. Microsoft's documentation, which follows the same method, already allows in-house data centres, subscription software and even consultancy within its scope [@msfinops]. When a subject grows like that, FinOps starts to compete for ground with older neighbours. They appear at the end of this part.

## Cloud changed who signs for the spending
Buying a computer used to be a ceremony. Someone asked, someone approved, the machine arrived months later and the spending was settled for years. A 2009 report from Berkeley explained what cloud was replacing: you stop buying capacity and start paying for what you use, by the hour. A new property even appears, which the authors call cost associativity: a thousand machines for one hour cost the same as one machine for a thousand hours [@armbrust2009, p. 2].

The same report wrote down the condition under which the switch pays off. With $H_n$ and $H_c$ the hours of use served in the cloud and in the data centre, $r$ the revenue per hour, $c_n$ and $c_c$ the costs per hour and $u$ the average utilisation of the data centre, cloud wins when [@armbrust2009, p. 2]:

$$ H_n\,(r - c_n) \;\ge\; H_c\left(r - \frac{c_c}{u}\right) $$

The term that matters is $c_c/u$. Your own machine, used at 20%, costs five times its nominal price per useful hour. Cloud promises a $u$ close to 1, because you give back what you do not use.

The promise has a hidden condition: **somebody has to give it back**. Anyone who switches a machine on and forgets it rebuilds the badly used data centre, now at a rental price. FinOps grows out of that condition. Spending no longer goes through a door with a guard. It is the sum of thousands of small decisions made by the people who release programs.

There is a sign that these people know it. One study examined 152,735 open repositories containing files that describe infrastructure and found 538 changes and 208 discussions prompted by cost [@feitosa2024]. Read the number both ways. It proves that the concern exists among the people who build. It also proves that it is seldom written down, and the authors warn that open projects may not represent companies.

## The idea is older than cloud
Sharing an expensive computer between departments is a problem from the 1970s. There was a computing centre, there was an internal invoice and there were quarrels. By 1985, Haim Mendelson was treating the question of how much to charge each department as a familiar one, and noted that most of the centres studied until then had to recover 100% of their cost [@mendelson1985, p. 312]. His result, which we will prove in the line-by-line part, goes against that habit: charging enough to cover the bill makes the company use the computer too little.

So what is new?

| | Computing centre, 1980 | Cloud, today |
|---|---|---|
| who supplies it | a department in the building | an outside company |
| what happens when nobody uses it | the machine has already been paid for | the bill stops, if somebody switches it off |
| who decides the spending | a committee, once a year | whoever releases, several times a day |
| what is missing for a decision | capacity | information about your own use |

The second row is the most important. In your own data centre, cutting use gives no money back in the short term. In the cloud, it does. That makes the waste avoidable, and it is what justifies a permanent practice instead of a yearly committee.

## Three phases, and an axis people confuse with them
The foundation describes a journey of three phases that repeat. Different parts of the same company can be in different phases at once [@foffases].

| Phase | Question | What comes out | Without it |
|---|---|---|---|
| inform | whose is it, how much is used, what does it cost? | cost with an owner, and comparison | you cut what is visible |
| optimise | what changes, and who loses by it? | less use, a lower price | the report never becomes a decision |
| operate | how does the gain last? | target, rule, meeting, alert | the gain evaporates |

A phase is about *when*. There is another axis, the **domains**, which says *what the subject is*: understanding use and cost, quantifying value, optimising, managing the practice. Each domain gathers **capabilities**, such as allocation and forecasting [@msfinops]. The confusion is common because "optimise" names both a phase and a domain. One question tells them apart. "Which phase are we in with the tests?" is about work in progress. "Which domain does buying discounts belong to?" is about the nature of the work. How to choose the next capability is the next lesson, [aula:crawl].

## The roles exist because the person who knows is not the person who pays
A list of roles looks like bureaucracy until you ask why there are several. The answer comes from the economics of organisations. Jensen and Meckling gave the name **specific knowledge** to knowledge that is costly to pass on. If it is costly to move, the way forward is to take the decision to where it already is. And once the decision is handed to someone, another problem appears: how to make sure that person uses it in the company's interest [@jensen1995].

Apply this to cloud. Ana, who looks after the shop, knows that the machine idle at 3 pm is full at 8 pm. That knowledge does not fit in a spreadsheet. Finance knows that cash is tight in March. Procurement knows that the contract ends in 60 days. Nobody has all three.

| Role | What only they know | What they decide well | What they cannot see |
|---|---|---|---|
| engineering | why the machine is that size | use, design, switching off | negotiated price, cash |
| product | what the customer's benefit is worth | what to keep, what to close | cost of each order |
| finance | budget, cash, accounting rules | how much fits, and when | the technical reason for slack |
| procurement | contract, dates, alternatives | price terms | whether the use will continue |
| leadership | which goal wins when two collide | priority, level of authority | the detail that changes the answer |
| FinOps team | the whole data set, compared | common rules, central discounts | the reason for each exception |

The first five roles and the central team come from the foundation's description [@fofpapeis]. The three columns on the right are this lesson's reading.

Two consequences follow from the table. The first: the FinOps team **should not be the one that cuts**. It has the compared data and lacks the reason. The second: negotiating a discount is the opposite case. It is general knowledge, which travels in a file, and volume is worth more together than apart. That is why the foundation's principles decentralise use and centralise the buying of discounts [@fofprincipios]. It looks like a contradiction, and it is the same rule applied to two kinds of knowledge.

```svg alt="Two panels. In the left one, usage, arrows leave a central square and reach three people, with the word decentralise. In the right one, discounts, arrows leave three people and reach a square, with the word centralise" legenda="Follow the yellow dot in each panel. On the left, the right to decide travels, because the reason is costly to pass on. On the right, the data travels, because it moves cheaply and volume is worth more together."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="12" y="14" width="180" height="262" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="208" y="14" width="180" height="262" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5" stroke-dasharray="8 5"/><text x="102" y="42" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Usage</text><text x="102" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">costly to explain</text><text x="298" y="42" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">Discounts</text><text x="298" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">fits in a file</text><circle cx="150" cy="150" r="11" fill="#6aaeff"/><circle cx="256" cy="150" r="11" fill="#34d399"/><circle cx="150" cy="186" r="11" fill="#6aaeff"/><circle cx="256" cy="186" r="11" fill="#34d399"/><circle cx="150" cy="222" r="11" fill="#6aaeff"/><circle cx="256" cy="222" r="11" fill="#34d399"/><rect x="30" y="168" width="36" height="36" rx="6" fill="#facc15"/><rect x="334" y="168" width="36" height="36" rx="6" fill="#facc15"/><path d="M68 186L132 150" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M268 150L322 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M128 144l9 6-9 6z" fill="#a9b7c6"/><path d="M68 186L132 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M268 186L322 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M128 180l9 6-9 6z" fill="#a9b7c6"/><path d="M68 186L132 222" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M268 222L322 186" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M128 216l9 6-9 6z" fill="#a9b7c6"/><path d="M322 180l10 6-10 6z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M68 186L132 150"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M268 222L322 186"/></circle><text x="102" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">The decision goes to</text><text x="102" y="116" font-size="15" text-anchor="middle" fill="#e6edf3">those who know why</text><text x="102" y="262" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">decentralise</text><text x="298" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">The data goes to those</text><text x="298" y="116" font-size="15" text-anchor="middle" fill="#e6edf3">who negotiate volume</text><text x="298" y="262" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">centralise</text></svg>
```

## Who decides on the chart and who decides in fact
Handing out roles does not settle who is in charge. Aghion and Tirole separated two things that conversation mixes up. **Formal authority** is the right to decide. **Real authority** is effective control over the decision, and it follows information: whoever holds the right but does not know the subject rubber-stamps the proposal of whoever does [@aghion1997, p. 2-3].

The theory describes the cloud approval committee well. It receives 80 requests a week, approves 80 and believes it is in control. The authors show that an overloaded manager passes real authority downwards, and that urgency does the same [@aghion1997, p. 3]. The committee pays the price of centralisation, in waiting time, without receiving the control.

Really handing over the right has two effects. The person gathers more information, because they know they will not be overruled. And the manager loses control over the choice [@aghion1997, p. 3]. The right design depends on how far the goals diverge. From that comes a practical rule for cloud, which is this lesson's reading:

| Decision | Do goals diverge? | Information sits with | Who decides |
|---|---|---|---|
| the size of a machine | little, if both costs reach them | engineering | the team, without asking |
| switching on an expensive new service | more | split | the team, with notice and a ceiling |
| a three-year commitment | a lot: it ties every area | central team and procurement | the centre, after hearing the teams |
| cutting a safety margin | a lot | engineering and risk | leadership, with the risk in writing |

And should the FinOps team report to technology or to finance? We did not find a study comparing the two. The closest research, on IT governance in general, followed eight firms and concluded that there is no single right arrangement: several forces act at once, and they reinforce, fight or override one another [@sambamurthy1999]. Be wary of anyone offering the ideal organisation chart.

You can compare the three most common designs by what each one loses:

| Design | Gains | Loses | Suits |
|---|---|---|---|
| one central team does everything | a single rule, a quick start | the reason for each margin; it becomes the police | few teams, small spending |
| a centre plus a contact person in each area | the two kinds of knowledge talk | those people's time, which has to come from somewhere | most medium-sized companies |
| each team for itself, with shared data | decisions close to the reason | volume discounts, comparison | mature teams with a good platform |

The frequent mistake in the second design is to name the contact person and take nothing off their plate. It becomes a title with no hours, and real authority goes back to the centre.

The need to assign an owner, on the other hand, has wide support among practitioners. In a master's dissertation at Uninove, in São Paulo, 28 of 30 Brazilian specialists rated defining cost responsibilities as relevant or very relevant when setting up a new company's cloud [@petrili2023, p. 59]. That is the opinion of people who do the work, and not a measure of results.

## Neighbours FinOps is mistaken for
**Cost cutting** has an end date and aims at a total. FinOps may end in spending more, if the spending brings in more than it costs.

**Cost accounting** answers how much it cost, under rules that hold for the balance sheet. FinOps answers what to change tomorrow, with same-day data and less precision. The difference between the two numbers needs to be explained, and not hidden. The accounting treatment is in [aula:capex].

**IT financial management**, known as ITFM or TBM, looks after the area's whole budget, with people, buildings and licences. The authors of a study in Indonesia describe it as designed for stable systems, and see FinOps as the answer to spending that changes quickly [@manurung2026, p. 711]. It is a distinction of origin, and the widening scope is erasing it.

**Reliability engineering** looks after not going down. It is the neighbour FinOps most needs to talk to, because the same idle machine is waste to one and protection to the other. The line-by-line part puts both in the same sum.

# imagine
## The garden has been measured for real
The meter analogy has a real version. A national study in the United States compared blocks of flats that paid for water in two ways. In some, each flat had its own meter and paid for what it used. In others, the building's bill was **shared out** by a formula, based on the number of residents or on floor area.

With individual meters, use was 15.3% lower, with a margin of 9.3 points either way, after statistical adjustments [@mayer2004, p. xxiii]. With sharing by formula, the study found no reduction it could tell apart from chance [@mayer2004, p. xxiv]. In both cases a bill arrived. What changed behaviour was a bill that **responded to the action** of the person receiving it.

Keep that for cloud. An area that receives 12% of the total, by formula, learns that paying is fate. The buildings were not assigned by lot to one method or the other, so part of the difference may come from who chooses to install meters. The direction makes sense; the exact size does not travel.

## What the garden hides
**A leak and a margin look the same on the meter.** The puddle in the story is no use to anyone. In the cloud, an idle machine can be a burst pipe or the water tank kept for a drought.

**The meter costs money too.** Somebody installs it, reads it and discusses it. In a garden with two plots, looking at the ground may be enough.

**Water has no other seller.** You pay the tariff. In the cloud there are discounts, contracts and, with effort, another supplier.

**Nobody is appraised by their plot.** In a company, a team's number can turn into an argument in a conversation about people. That is where a learning practice becomes surveillance, and I come back to it in the part on breaking things.

# preveja
## Three numbers compete for your attention
People who look at the cooperative's bill tend to point at reports. Cost is the number that comes printed. The idle part is a product of two numbers and requires measuring use. There is a third, which almost never appears in the spreadsheet: the chance that the idle part can be removed without hurting anyone.

Put the three together. Let $s$ be the idle amount per month, $p$ the probability that it really can go, $h$ the number of months the gain lasts and $e$ the effort of removing it, in money. The expected value of looking into an item is:

$$ V = h\,p\,s - e $$

With made-up numbers for the cooperative and a one-year horizon:

| Item | Cost | Idle $s$ | Chance $p$ | Effort $e$ | Value over 12 months |
|---|---|---|---|---|---|
| reports | 900 | 180 | 0.5 | 400 | 680 |
| shop | 700 | 175 | 0.2 | 300 | 120 |
| tests | 400 | 360 | 0.9 | 100 | 3,788 |

Ordered by cost, the list is reports, shop, tests. Ordered by value, it starts with tests, and by a wide margin. How wide? Ask how far $p$ can fall before tests lose to reports. Solve $12 \times 360\,p - 100 = 680$ and you reach $p \approx 0.18$. The choice survives an enormous error in the estimate. That is what lets you start with poor data: **not every decision needs precision**, and the sensitivity sum tells you which one does.

The parameter $p$ is what engineering knows and the bill does not. Anyone who cuts without asking is silently assuming $p = 1$.

## What has been measured about idle machines
The hunch that there is a lot of idle capacity has support. Its size depends heavily on what you count.

| Where | What was found | What that does not say |
|---|---|---|
| more than 5,000 servers at Google, six months | most of the time between 10% and 50% of maximum [@barroso2007, p. 34] | that the rest was waste |
| every virtual machine in Azure, three months | 60% of them with average processor use below 20% [@cortez2017] | whether memory was full, or whether there was a peak |
| virtual machines in companies' own data centres, 2015 sample | about 30% with no activity in six months [@koomey2017] | whether the sample represents the market |

Compare the second row with the third. Low use and no use are different things. In the same Azure study, 40% of the machines stayed below 50% even at the 95th percentile of their peaks [@cortez2017]. Turn it round: most went above 50% at some point. An average of 15% with a 70% peak describes a machine of reasonable size for a service that has its hours.

Barroso and Hölzle, who wrote about the Google servers, say that this range is no accident. It results from good practice: a service planned to run close to 100% on average would struggle to meet its response times [@barroso2007, p. 34]. Anyone who reads the chart without the sentence concludes that Google was wasting half its machines.

## The prediction errors that keep coming back
**Taking size for the problem.** The largest cost is the most discussed, the most watched and, often, the best looked after.

**Taking the average for the use.** The average erases the hour that justified the purchase.

**Taking an opinion survey for a measurement.** You will hear that about a third of cloud spending is wasted. A systematic review from 2026 opens with the range of 30% to 35% and attributes it to what organisations *report* [@anjum2026]. A report is the impression of the person answering, about something many of them do not measure. Use the number as a reason to look, and never as a target.

**Taking the first month for the year.** This is the error in the part on breaking things, and the most expensive one.

# rodar
## Before hunting for idle capacity, find out why the bill changed
The meeting started with a request for a cut. Behind a request like that there is often another sentence: "the bill went up". Why did it? Every cloud bill is a product of three numbers: how much you serve, how much you use per unit served and how much each unit of use costs.

$$ C = V \times U \times P $$

A company that grew by 25% and won a 10% discount may see its bill rise by 18% and be better or worse off than before. You can share the change among the three causes with a pencil and a calculator. The numbers are made up.

| | Before | Now | Change |
|---|---|---|---|
| orders in the month | 1,000 | 1,250 | × 1.25 |
| use per order | 2.0 | 2.1 | × 1.05 |
| price per unit | 1.00 | 0.90 | × 0.90 |
| **bill** | **2,000** | **2,362.50** | **× 1.18125** |

The bill rose by 362.50. To share that amount out, use the natural logarithm, the **ln** key on a calculator. It turns multiplication into addition, and sums can be shared without a quarrel.

1. Take the logarithm of each change. Orders: $\ln 1.25 = 0.2231$. Use: $\ln 1.05 = 0.0488$. Price: $\ln 0.90 = -0.1054$.
2. Add the three: 0.1666. That is also the logarithm of 1.18125, as it should be.
3. Divide the rise by that sum: $362.50 \div 0.1666$ gives about 2,176. That is what each unit of logarithm is worth in money.
4. Multiply each logarithm by 2,176.

| Cause | Sum | Effect per month |
|---|---|---|
| orders | 2,176 × 0.2231 | +486 |
| use per order | 2,176 × 0.0488 | +106 |
| price | 2,176 × (−0.1054) | −229 |
| **total** | | **+363** |

Most of the rise is new customers. Price helped. And there is a third, hidden cause: each order now uses 5% more, which costs 106 a month. It is the only line that calls for optimising. Anyone who cuts 10% of the total punishes growth and never touches it.

The method is called the logarithmic mean Divisia index. It comes from energy economics, where it answers the same question about a country's consumption [@ang2005]. Its charm is that it leaves no remainder, and that takes two lines to prove.

::: demonstracao The shares always add up
Let $w = (C_1 - C_0)/\ln(C_1/C_0)$ and give each cause the effect $w\ln(x_1/x_0)$. The sum of the three effects is $w\left[\ln\frac{V_1}{V_0} + \ln\frac{U_1}{U_0} + \ln\frac{P_1}{P_0}\right] = w\ln\frac{V_1U_1P_1}{V_0U_0P_0} = w\ln\frac{C_1}{C_0} = C_1 - C_0$.
If $C_1 = C_0$, use $w = C_0$, which is the limit of the fraction.
:::

The sharing is bookkeeping. It says *how much* each factor weighed and does not say *why* it changed. Use per order may have risen because of a defect, or because the shop now shows better photographs and sells more. Choosing the right unit for $V$ is the lesson [aula:unitario].

## Seeing changes behaviour, less than people promise
The meeting assumes that showing use leads someone to act. How true is that? For cloud, we did not find in this search any experiment with a comparison group. The field that has tested the question most is household electricity. The likeness is good: invisible consumption, a bill that arrives later, decisions spread among many people.

A meta-analysis gathered 156 field trials, from 1975 to 2012. On average, people who received information cut consumption by 7.4%. The effect **shrank as studies became more rigorous** [@delmas2013, p. 729]. The analysis by type of information carries three messages:

- advice tailored to that home was among the strategies that worked best [@delmas2013, p. 735];
- generic saving tips did not reduce consumption [@delmas2013, p. 735];
- telling people how much money they could save, or paying them to save, came with an *increase* in consumption in some of the models [@delmas2013, p. 736].

The third message is uncomfortable, because FinOps talks about money all the time. One explanation the authors offer is that people discover the saving is small and feel entitled to consume [@delmas2013, p. 736]. This lesson's reading: showing "you could save 11 a month" to someone who earns far more than that in an hour teaches them that it is not worth it. The cost has to arrive added up, at the level where it weighs something, with a possible action beside it.

One difference works in cloud's favour. A household saves through repeated effort, such as turning off lights. A team can change a setting once and the gain runs by itself, until somebody changes it again.

## Whoever chooses the size sees only half the sum
Before the meeting, someone chose how much machine to reserve. Let us make that choice again with made-up numbers. The week's need is uncertain, with mean 100 and spread 20. Each unit reserved costs 1. Each unit short costs 20, in lost sales and people woken in the small hours.

The person deciding feels a share $\alpha$ of the bill and a share $\beta$ of the shortage. The company feels both in full. The question is what capacity each person chooses in their own interest, and what that choice costs **the company**.

The sum has three stages. Work through the first row with me.

1. **The risk accepted.** It is worth reserving one more unit while the chance of needing it, times 20, is more than its cost of 1. The stopping point is $1/20 = 5\%$.
2. **The capacity.** On a bell-shaped curve, 5% of cases lie more than 1.645 spreads above the mean. The capacity is $100 + 1.645 \times 20 = 132.9$.
3. **The cost to the company.** The bill is 132.9. Even with that margin, 0.418 units are short in an average week, a figure that comes from the table of the normal curve. The shortage costs $0.418 \times 20 = 8.4$. The total is 141.3.

For the other people, the risk changes. Someone who feels a tenth of the bill and all of the shortage accepts $0.1/20 = 0.5\%$. Someone who feels all of the bill and a quarter of the shortage accepts $1/5 = 20\%$.

| Who decides | Feels of the bill | Feels of the shortage | Risk accepted | Capacity | Bill | Shortage | Total |
|---|---|---|---|---|---|---|---|
| the whole company | all | all | 5.0% | 132.9 | 132.9 | 8.4 | 141.3 |
| hardly sees the bill | 10% | all | 0.5% | 151.5 | 151.5 | 0.6 | 152.1 |
| only the bill counts | all | 25% | 20.0% | 116.8 | 116.8 | 44.7 | 161.5 |
| half of each | 50% | 50% | 5.0% | 132.9 | 132.9 | 8.4 | 141.3 |

Read the total column. Someone who hardly sees the bill reserves 151.5 and costs about 11 more than the best possible. That is the waste FinOps talks about. Now the third row: someone charged for the bill who feels little of the shortage reserves 116.8, and the company loses 20.2. **In this case, half the cure costs almost twice as much as the disease.**

The fourth row is the most useful. Someone who feels half the bill *and* half the shortage chooses exactly what the company would choose. Nobody has to carry the whole weight. The two shares have to be equal. The proof is in the next part.

Redo the first row on paper with a shortage costing 3 instead of 20. The risk accepted rises to $1/3$, which lies 0.431 spreads above the mean, and the capacity falls to $100 + 0.431 \times 20 = 108.6$. The right margin shrinks from 32.9 to 8.6, because running short now costs little. That is the cooperative's test environment.

## What the routine holds on to
The end of the meeting gave the gain an owner. What is that worth? Suppose that 5% of the remaining saving comes undone each month. A review recovers, each month, a fraction of what has been lost. The 5% is made up.

Follow the first two months, starting from 360.

- **With no routine.** In month 1, $360 \times 0.95 = 342$ is left. In month 2, $342 \times 0.95 = 324.9$.
- **With a 10% review.** In month 1, 342 is left as well, because there was nothing to recover yet. In month 2, 17.1 leaks away, and the review brings back a tenth of the 18 lost, or 1.8. That leaves 326.7.

Repeating the same sum month by month, on paper or in a spreadsheet:

| Month | No routine | 10% review | 30% review |
|---|---|---|---|
| 0 | 360 | 360 | 360 |
| 6 | 265 | 285 | 312 |
| 12 | 195 | 257 | 309 |
| 24 | 105 | 242 | 309 |
| 48 | 31 | 240 | 309 |

Where does the fall stop? At the point where what leaks equals what comes back. With erosion $e$, review $r$ and a fraction $x$ of the gain still standing, that is $e\,x = r\,(1-x)$, and so $x = r/(e+r)$.

| Review per month | Sum | Share of the gain that stays |
|---|---|---|
| 10% | 10 ÷ 15 | 67% |
| 30% | 30 ÷ 35 | 86% |
| 45% | 45 ÷ 50 | 90% |

With no routine, half the gain has gone by about the first anniversary. With a routine, the gain stops falling and settles at a plateau. The plateau depends on a race between two speeds, and not on the size of the campaign.

```svg alt="Three curves starting at 360. The green one, with a 30% review, settles near 309. The yellow one, with 10%, near 240. The red one, with no routine, falls to about 31 in 48 months" legenda="Saving left in each month. All three start the same. What separates them is the speed of the review, and each line with a review stops at a plateau."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M56 40H372M56 130H372M56 220H372"/></g><text x="48" y="225.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="48" y="135.0" font-size="15" text-anchor="end" fill="#a9b7c6">180</text><text x="48" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">360</text><text x="56.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="212.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="290.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">36</text><text x="368.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">48</text><text x="214" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">months after the campaign</text><path d="M56 40L62 49L69 58L76 66L82 73L88 81L95 88L102 94L108 101L114 107L121 112L128 118L134 123L140 128L147 132L154 137L160 141L166 145L173 149L180 152L186 155L192 159L199 162L206 165L212 167L218 170L225 173L232 175L238 177L244 179L251 181L258 183L264 185L270 187L277 189L284 190L290 192L296 193L303 194L310 196L316 197L322 198L329 199L336 200L342 201L348 202L355 203L362 204L368 205" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="7 5"/><path d="M56 40L62 49L69 57L76 63L82 69L88 73L95 77L102 81L108 84L114 86L121 88L128 90L134 91L140 93L147 94L154 95L160 96L166 96L173 97L180 97L186 98L192 98L199 98L206 99L212 99L218 99L225 99L232 99L238 99L244 99L251 100L258 100L264 100L270 100L277 100L284 100L290 100L296 100L303 100L310 100L316 100L322 100L329 100L336 100L342 100L348 100L355 100L362 100L368 100" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="3 4"/><path d="M56 40L62 49L69 55L76 59L82 61L88 63L95 64L102 64L108 65L114 65L121 65L128 65L134 66L140 66L147 66L154 66L160 66L166 66L173 66L180 66L186 66L192 66L199 66L206 66L212 66L218 66L225 66L232 66L238 66L244 66L251 66L258 66L264 66L270 66L277 66L284 66L290 66L296 66L303 66L310 66L316 66L322 66L329 66L336 66L342 66L348 66L355 66L362 66L368 66" fill="none" stroke="#34d399" stroke-width="3.5"/><text x="370" y="56" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">30% review</text><text x="370" y="120" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">10% review</text><text x="370" y="186" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">no routine</text></svg>
```

## The erosion has been measured, somewhere else
Commercial buildings go through a tune-up called retrocommissioning: a team reviews controls and schedules, with no major works. It is the closest relative of a FinOps campaign. Eight buildings were followed in California. The electricity saving was about 10.5% in the second year and 8% in the fourth [@bourassa2004, p. 1]. That amounts to losing close to 13% of the gain a year, by this lesson's own sum.

With 234,000 households assigned by lot to receive or not to receive reports on their consumption, the fall was measured too. When the reports stopped, after about two years, the effect fell by 10% to 20% a year. Where they continued, it was 50% to 60% stronger than where they stopped [@allcott2014, p. 3005].

There is a finer finding in the same study. After the *first* report, households cut consumption within days and then slipped back. After four reports, that swing was about five times smaller [@allcott2014, p. 3004]. The authors read this as the building of a stock: a new habit, a new light bulb. For FinOps the suggestion is clear, although by analogy. **The first dashboard causes a fright. Repetition is what builds the capability.** And the frequency can fall once the habit has settled in.

# linhas
## The fifth line does not say what the right use would be
"Tests cost 400, and 10% of that is used." The number only becomes an accusation if we know how much use would be good. A hundred per cent? Queueing theory says no, and Mendelson showed it for the management of computers in 1985.

The idea: when the machine fills up, work waits. Waiting costs somebody something, even if it is not on the bill. The best use balances the price of the machine and the price of the wait.

::: teorema Optimal use with a cost of waiting [@mendelson1985, p. 317]
A machine of capacity $\mu$ receives $\lambda$ jobs per hour, and $\rho = \lambda/\mu$ is its use. Keeping the capacity costs $b\mu$. Each job inside the system costs $v$ per hour of waiting. The value of the service is $k\ln\lambda$. If the average number of jobs present is $L = f(\rho)$, the choice that maximises net value satisfies

$$ \rho\, f'(\rho) = \frac{k}{v} \qquad\text{and}\qquad \mu = \frac{k}{b} $$
:::

::: demonstracao Checked step by step
The net value per hour is $G(\lambda,\mu) = k\ln\lambda - v\,f(\lambda/\mu) - b\mu$.

Differentiate with respect to $\lambda$ and set to zero: $k/\lambda = v f'(\rho)/\mu$. Multiply by $\lambda$: $k = v\,\rho f'(\rho)$. That is the first condition.

Differentiate with respect to $\mu$. The derivative of $\lambda/\mu$ is $-\lambda/\mu^2$, and so $v f'(\rho)\,\lambda/\mu^2 = b$. The left-hand side is $v\,\rho f'(\rho)/\mu$, which by the first condition equals $k/\mu$. Hence $k/\mu = b$ and $\mu = k/b$.

It remains to check that this is a maximum. Write $\rho\mu$ in place of $\lambda$. That gives $G = k\ln\rho - v f(\rho) + k\ln\mu - b\mu$. The function splits in two, one part in $\rho$ and the other in $\mu$. With $f$ convex, each part is strictly concave, and the point found is the only maximum.
:::

The split holds a surprise. **The optimal use does not depend on the price of the machine.** It depends on $k/v$: how much the service is worth compared with how much waiting hurts. A higher price tells you to buy less capacity, at the same use. The result holds for this shape of value, the logarithm; with another, price comes in.

For the most common queue in textbooks, with random arrivals and one server, $f(\rho) = \rho/(1-\rho)$. Then $\rho/(1-\rho)^2 = k/v$, which is a quadratic equation. With $x = k/v$:

$$ \rho^* = \frac{2x + 1 - \sqrt{4x+1}}{2x} $$

| Value of the service over pain of waiting, $x$ | 1 | 4 | 10 | 20 | 50 | 100 |
|---|---|---|---|---|---|---|
| optimal use $\rho^*$ | 38% | 61% | 73% | 80% | 87% | 91% |

```svg alt="Curve of optimal use against the value of the service divided by the pain of waiting. It is 38% at 1, 73% at 10 and 87% at 50, and approaches 100% without reaching it" legenda="Move from left to right. When waiting hurts little, the machine can be kept full. When it hurts a lot, it should stay far from the limit. This is a model of one queue, not a measurement."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M56 40H376M56 130H376M56 220H376"/></g><text x="48" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><text x="48" y="135.0" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="48" y="45" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="59.1" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="133.5" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">25</text><text x="211.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="288.5" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">75</text><text x="366.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><path d="M56.8 189.1L57.5 171.8L58.3 160.0L59.1 151.2L59.9 144.4L60.6 138.7L61.4 134.0L62.2 130.0L63.0 126.5L63.8 123.4L64.5 120.6L65.3 118.2L66.1 115.9L66.8 113.9L67.6 112.0L68.4 110.3L69.2 108.7L70.0 107.2L70.7 105.8L71.5 104.5L77.7 96.4L83.9 90.8L90.1 86.7L96.3 83.5L102.5 80.9L108.7 78.7L114.9 76.8L121.1 75.2L127.3 73.8L133.5 72.6L139.7 71.5L145.9 70.5L152.1 69.6L158.3 68.7L164.5 68.0L170.7 67.3L176.9 66.6L183.1 66.0L189.3 65.4L195.5 64.9L201.7 64.4L207.9 63.9L214.1 63.5L220.3 63.1L226.5 62.7L232.7 62.3L238.9 62.0L245.1 61.6L251.3 61.3L257.5 61.0L263.7 60.7L269.9 60.4L276.1 60.1L282.3 59.9L288.5 59.6L294.7 59.4L300.9 59.1L307.1 58.9L313.3 58.7L319.5 58.5L325.7 58.3L331.9 58.1L338.1 57.9L344.3 57.7L350.5 57.5L356.7 57.4L362.9 57.2" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="59" cy="151" r="6" fill="#facc15"/><circle cx="87" cy="89" r="6" fill="#facc15"/><circle cx="211" cy="64" r="6" fill="#facc15"/><text x="78" y="157" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">38%</text><text x="96" y="108" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">73%</text><text x="212" y="86" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">87%</text><text x="216" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">value of the service over</text><text x="216" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">the pain of waiting (x)</text><text x="230" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">the right use rises</text><text x="230" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">and never reaches 100%</text></svg>
```

Mendelson spells out the conclusion: once users' waiting is taken into account, rates of use that look low are often optimal [@mendelson1985, p. 313]. He adds a second result, against accounting habit. Charging users until 100% of the cost is recovered leads to using the computer too little, and the charge that benefits the company most leaves the centre with a deficit [@mendelson1985, p. 313]. Anyone planning to pass every penny of cloud on to the areas should know this result. Passing it on is the subject of [aula:showback].

And the cooperative's tests? They are at 10%. For that use to be optimal, $x$ would have to be 0.12, so $v$ would have to be about eight times $k$: waiting would have to hurt far more than the service is worth. For a test that runs overnight, with nobody watching, that does not hold up. The fifth line really is an accusation, and now there is an argument behind it.

## The sixth line is a choice about risk
"The shop keeps slack on purpose." How much is on purpose? The model in the part "Watch it unfold" answers, and the proof is short.

::: teorema Aligned choice
Let $D$ be the need, with a continuous, increasing distribution. Each unit reserved costs $c$ and each unit short costs $\ell$, with $c < \ell$. The person deciding feels $\alpha c$ and $\beta\ell$, with $0 < \alpha c < \beta \ell$. That person's choice coincides with the company's if, and only if, $\alpha = \beta$.
:::

::: demonstracao
The company minimises $cq + \ell\,\mathbb{E}[(D-q)^+]$. The derivative in $q$ is $c - \ell\Pr(D>q)$, which increases in $q$. The minimum is where $\Pr(D>q) = c/\ell$.

For the person deciding, the same working gives $\Pr(D>q) = \alpha c/(\beta\ell)$.

Because the distribution is continuous and increasing, each risk corresponds to a single capacity. The choices coincide exactly when $\alpha c/(\beta\ell) = c/\ell$, that is, when $\alpha = \beta$.
:::

The rule $\Pr(D>q) = c/\ell$ is old: it is the problem of someone who sells newspapers and has to decide how many to buy before dawn. Using it to divide responsibility is this lesson's own step. Four warnings follow.

**Whoever sees only the bill cuts too much.** With $\beta$ small, the accepted risk rises. This is a cutting target handed to a team that does not answer for outages.

**Whoever sees only the outage reserves too much.** With $\alpha$ small, the risk falls almost to zero. This is the person who gets woken at night and has never seen the bill. The name for it is incentive, and an awareness talk does not change $\alpha$.

**Equal shares already align, however small they are.** Nobody has to pay for cloud out of their own pocket. They need both numbers to arrive with the same weight. In practice: the dashboard that shows cost also shows response time and failures, on the same page and in the same meeting.

**The model has limits.** It assumes that $\ell$ is known, and in general it is not. It assumes one choice a week, when cloud lets you change in minutes, which reduces the margin needed. And it assumes that people react to what they feel by calculating. It serves to show the direction of the error.

The pattern exists outside computing. In California, residents who pay for their own heating are 16% more likely to turn the temperature down at night than those whose bill is built into the rent [@gillingham2012]. The article itself concludes that correcting this kind of mismatch would bring a small total saving. Keep both halves: the incentive changes the action, and the action does not always change the bill by much.

## How much spending makes a team pay for itself
The second line asks for 200 a month. A person devoted to finding that 200 would cost a great deal more. FinOps has a fixed cost, and the theory in this lesson lets you work out when it pays off.

Let $F$ be the monthly cost of the practice, in people's time and tools. Let $s$ be the fraction of the bill that a good round can remove, and $r/(e+r)$ the part that stays standing, with the erosion $e$ and the review $r$ of the part "Watch it unfold". The practice pays for itself when

$$ G \;\ge\; \frac{F}{s}\cdot\frac{e+r}{r} $$

With made-up numbers: one part-time person and a tool cost 20,000 a month. A round removes 10%. With a weak review 67% of the gain stays, and with a strong one 90%. The minimum spending is 299,000 a month in the first case and 222,000 in the second. With a team costing 60,000, the minimums rise to 896,000 and 667,000.

The sum has three uses. It gives a small company permission **not to have a team**: one person, one hour a month, one alert. It shows that better upkeep is worth as much as finding more cuts. And it makes sure somebody asks the FinOps team itself: does your practice fit within what it saves? What it leaves out is the value of deciding better without spending less, which is often the real argument in growing companies.

## Six principles, read as hypotheses
The foundation published six principles [@fofprincipios]. The version Microsoft documents has newer wording [@msfinops]. Comparing the two shows where the practice has moved.

| Subject | 2022 text | Newer text | What changed |
|---|---|---|---|
| collaborate | teams need to collaborate | the same | nothing |
| owner | everyone owns their *cloud* use | their *technology* use | the scope grew |
| centre | a central team *drives* FinOps | FinOps should be *enabled* centrally | the centre lost the steering wheel |
| data | accessible and timely reports | accessible, timely and *accurate* data | accuracy came in |
| value | the business value *of cloud* guides decisions | business value guides *technology* decisions | the scope grew |
| cost that varies | take advantage of cloud charging by use | the same | nothing |

The third row is the most interesting. In one change of verb it tells what the table of roles explained through theory: the central team does not have the knowledge to drive. The fourth row brings a conflict the text does not resolve. **Fast and accurate pull against each other.** The bill closes after the month ends, with credits and adjustments, and same-day data is an estimate. Whoever demands accuracy before showing anything waits; whoever shows early gets things wrong and loses trust. The usual way out is to state the difference: "same-day estimate, moves by up to 5% at closing", with the number measured in your own organisation.

You can work out which way to err. A resource switched on by mistake costs 400 a day. On the closed bill, it shows up as much as 35 days later, having already taken 14,000. On the same-day estimate, with a 5% error, it shows up in two days, having taken 800. Being 5% out on 400 is being out by 20. **For finding what has run away, fast beats accurate by a wide margin.** For charging an area or closing the books, the order reverses, because there an error becomes a dispute and there is no hurry. These are two uses, with two numbers, and each needs its name written beside it.

Treat each principle as a hypothesis to test, because that is what they are. They were proposed by practitioners and refined by experience, as the page itself says [@fofprincipios]. They are not research findings.

## The seventh line asks for a rule: the case of the Brazilian federal government
"Nobody can say why the tests stay on." In the public sector, that sentence has legal consequences. Portaria SGD/MGI nº 5.950, a ministerial order from 2023, sets the model for contracting cloud services across the Brazilian federal bodies in the SISP network. Item 20 of Annex I deals with managing costs [@portaria5950]. In this lesson's words:

- payment follows the limits of each service order;
- each workload needs planning, a **quota** that limits consumption and an **alert** when spending reaches certain values;
- managing costs is the responsibility of the contracted company, under guidelines from the public body;
- the public body may contract a specialist technical audit, to make sure resources are well used.

Read the third point with the theorem in hand. A company that acts as cloud intermediary is paid, in some arrangements, according to consumption. Giving that party the task of reducing consumption hands the decision to someone whose $\alpha$ is close to zero, or negative. The order seems to notice the risk: it demands a quota, an alert and guidelines from the public body, and opens the door to an audit. The sample responsibility matrix it includes also keeps part of the responsibility for costs with the public body. How each contract is paid is what decides whether the conflict exists.

Read in the official gazette on 26 December 2026, in the text as published. If you work in a public body, check whether it has been amended and speak to the contracting department: this reading is not legal advice.

# quebre
## "We have saved 360 a month" is usually a sentence with no data
The cooperative's report repeats the promise of the first day. It looks like carelessness in a small team. The audit body of the United States Congress found the same thing at the scale of a government. Sixteen federal agencies were examined. Thirteen reported, together, 291 million dollars saved through cloud since 2014. For 411 of the 488 investments analysed, 84%, nobody could present savings data [@gao2019, p. 29-30].

The reasons recorded make a checklist for any company: management systems had nowhere to note savings, each agency calculated in its own way, the rule did not require separating cloud from the rest, and in some cases the migration saved nothing [@gao2019, p. 31]. One agency added that it was hard to keep track because the cost swings with use [@gao2019, p. 27]. That is the problem FinOps promises to solve, stated by those who had not solved it.

What is missing there is a **counterfactual**: what the bill would have been without the change. An honest measure has three fields: what you expected to spend, what you spent, and why the difference is due to the action rather than to the volume of business. How to build that sum is the subject of [aula:antifinops].

## Optimising without seeing: a portrait of six companies
A 2025 study interviewed six people, from six technology companies in Indonesia, with annual cloud spending between 1 and 12.5 million dollars [@manurung2026, p. 712]. It mapped what each company did. The pattern is clear [@manurung2026, p. 715]:

| Practice | Companies, out of 6 |
|---|---|
| switch off machines and adjust their size | 5 |
| use commitment discounts or spare capacity | 4 |
| keep cost centralised, neither showing nor charging the areas | 6 |
| do not link cost to business value | 6 |
| see no cost awareness in engineering | 5 |

The companies optimise and do not allocate. The middle phase exists without the first and without the third. The official text puts inform, optimise and operate in sequence; practice started with whatever gave an immediate result and fitted inside one team.

Mind the size of the evidence. These are six interviews, one per company, with infrastructure people. The person who answered that "engineering does not care about cost" was someone outside it. The maturity score the study calculates has a problem of its own, which the next lesson examines.

## An 80 million cut before signing the contract
Not every saving comes from switching off. In 2023 and 2024, Brazil's federal court of accounts, the TCU, monitored a joint purchase of cloud intermediation services by the court itself, the federal comptroller (CGU) and the National Council of Justice. The amount was over 286 million reais across thirty months. One of the risks raised was a budget that did not reflect real need. The CGU went back over its sums and cut its part from 164 to 84 million [@tcu2024].

The act worth 80 million was asking "how much do you need?" before signing. It belongs to the inform phase, applied to the future. We do not know how much of the amount cut would have been spent, because a budget is a ceiling, and the court's news item does not say. The same caution applies here as to the sentence about the 360.

## Automating the wrong cut
If the problem is lack of time, why not hand everything to a program that adjusts by itself? A 2026 master's dissertation from the Federal University of Pernambuco, in Brazil, shows one flaw in that idea. The usual automatic scaling mechanism looks at the processor and memory of each service. When one service falls ill, those that depend on it slow down and look overloaded. The program buys machines for the ones showing the symptom, and the cause is still there [@silva2026, p. 8].

The author proposes looking for the origin first, following the map of who calls whom. In the experiment, with a demonstration shop of eleven services and five repetitions per scenario, the cost per incident fell by 67%. She also records where the method fails: with little traffic, there is not enough variation to find the cause. It is a small laboratory. The underlying lesson travels better than the number: **automation carries out the optimise phase with the understanding that the inform phase gave it**.

## The trap that swallows the third phase
Why do so many people stop operating? Lack of discipline is the answer managers tend to give. Repenning and Sterman studied the question in more than a dozen cases, in telecommunications, semiconductors, cars and other industries, and reached another one [@repenning2001, p. 65].

The reasoning fits in four steps. The capability to do things well is a **stock**: it fills with time devoted to improving and leaks by itself [@repenning2001, p. 67]. When pressure rises, people swap improvement for delivery. Results go up *straight away*, because the stock takes time to leak. Months later they fall, pressure grows, and more improvement is swapped for delivery. The authors call this the capability trap [@repenning2001, p. 73].

The grace period is the poison. Whoever cancels the monthly cost review sees, that month, more time and the same bill. The lesson learnt is that the review was useless. The article's title sums up the injustice: nobody gets credit for solving the problem that never happened.

Two remedies come out of the model. **Set aside the improvement time before measuring delivery**, and not out of whatever is left. **Show the gain kept**, and not only the new gain. A report that celebrates nothing but cuts rewards those who let things get dirty so as to clean them.

The research on buildings gives modest support to the idea that keeping depends on learning. The four sites that named training as the main benefit had good savings and good persistence. The one that saw no value in the training had the shortest persistence [@bourassa2004, p. 10]. These are eight buildings, not assigned by lot, so this is a clue.

## When the slack you cut was the ability to change
The theorem on optimal use treats slack as protection against queues. There is another kind: the slack in which people experiment. Nohria and Gulati studied 264 departments in two multinationals and proposed an inverted-U curve. Too little slack stifles experiments, and too much loosens the discipline over them [@nohria1996].

Translate with caution, because the study is about departments, and not servers. The environment someone switches on to try an idea appears on the dashboard as idle. If every resource needs justifying in advance, the company saves on the bill and pays in ideas nobody tried. That second amount appears in no report. The reasonable way out is to provide an **experiment budget** with an end date, instead of hunting down each machine.

## Price is not a fact of nature
FinOps teaches you to use less and negotiate better. Both actions take the market as it is. The British competition authority concluded in July 2025 that competition in cloud is not working well. AWS and Microsoft each held 30% to 40% of the infrastructure market in the United Kingdom and the European Economic Area, with returns well above their cost of capital for years. Fewer than 1% of customers switched supplier each year [@cma2025].

That marks the limits of the practice. An excellent FinOps team, in a market like that, optimises within a price it does not control. The larger lever may be an architecture decision that keeps the exit door open, the subject of [aula:lockin], or may lie outside the company, with the regulator.

Some conclude the opposite and recommend leaving the cloud. An investment firm estimated, in 2021, that 50 listed software companies were together losing around 100 billion dollars of market value because of the cost of cloud [@wang2021]. The sum deserves a critical reading. It assumes saving half the spending and multiplies the extra profit by a market ratio from that year. It does not deduct the risk of moving or people's time. It is worth having as a provocation about scale, and not as an estimate for your company. The comparison over whole years, with people and exit, is in [aula:tco].

## Who loses
**Those who receive the task without the time.** "Everyone owns their own use" can mean more autonomy. It can also mean that a job from procurement and finance has landed at the end of a programmer's day. The sign is in the arithmetic: the cost target came into the quarter, and what went out to make room for it?

**Those who work where the bill shows up.** Data, security and platform areas concentrate spending that serves all the others. A ranking of "biggest spenders" puts these people in the dock for providing a shared service.

**Those who pay the cost that left the bill.** Deleting backups, trimming logs and postponing updates all lower the bill. The risk goes to customers, to whoever is on call and to whoever audits later.

**Those measured by name.** Cost data per person exists in almost every cloud. Using it to compare people turns learning into fear, and fear teaches hiding. Keep the smallest unit at *team and service*. The legal limits on using data about workers are in [aula:dadospessoastime].

## What the evidence supports today
| Claim | What there is | Confidence |
|---|---|---|
| there are many idle machines | large measurements, in and out of the cloud | high that they exist, low on how many |
| showing use reduces use | experiments in energy; in cloud, reports | medium, by analogy |
| measuring closely works better than sharing by formula | water in blocks of flats, not assigned by lot | medium, by analogy |
| gains come undone without a routine | an experiment in energy, eight buildings | medium, by analogy |
| companies mature in FinOps make more profit | we did not find a study with a comparison in this search | none |

The last row is the one brochures use most. The 2026 systematic review helps to explain the gap: of 75 academic studies on machine learning applied to cloud cost, 19% reported the result in money [@anjum2026]. People measure how accurate the model is, and forget its effect on the bill.

# agora
## A sheet for Monday
Someone who looks after a service fills this in within an hour, with a user beside them. The example is the cooperative's.

| Field | Filled in | Evidence behind the field |
|---|---|---|
| service and owner | tests, Rui | measuring closely changes more than sharing by formula |
| cost and use | 400 a month, 10% | use measured at the peak hour, as well as the average |
| name of the idle part | waste | low use may be protection or an experiment |
| what happens if it goes off | nothing, from 8 pm to 7 am | the person who knows is the person who uses it |
| what the person responsible feels | the bill and the failures, on the same page | the choice aligns when the two shares are equal |
| action, with a date | switch off at night, from the 12th | a one-off action lasts longer than daily effort |
| expected bill without the action | 400 | without this nobody will know whether it saved |
| next review | first Tuesday of the month | the gain leaks |

**When not to use it.** If the whole bill costs less than the hours of the meeting, look once a quarter and carry on. If the service may go down today, mend it first. If nobody can change anything until the contract ends, work on the contract.

## The same question from five mouths
A 30-minute meeting at the cooperative, with each role saying what only they know. The dialogue is invented.

**Finance, Marta:** "Cash is tight from March to May. I need 200 a month in those three months. After that, it is a different conversation."
**Engineering, Ana:** "I am not touching the shop until the sale. I cut it in February last year and we went down on the Saturday."
**Tests, Rui:** "Mine can sleep from 8 pm to 7 am. Two tasks run overnight, and I will move them."
**Product, Joana:** "The 6 am report is read by three people. I will ask them before Friday."
**Procurement, Davi:** "The contract ends in June. Do not sign anything long before use has come down."

Notice what happened. The target gained a deadline and a reason. The shop gained protection with a date. Rui brought a detail no dashboard shows, the two tasks. Joana found a cut nobody had listed. Davi imposed the order between using less and paying less, the subject of [aula:otimizar].

The job of whoever leads is to ask three questions: what do only you know, what do you lose if we cut, and what do you need so that you can decide by yourself next time. The third is the one that makes the meeting smaller over time.

## Exercises, from basic to qualifying
::: exercicio 1. What is this idle part called?
Classify as waste, protection or experiment, and say which question is missing. (a) A standby database identical to the main one, with no access for a year. (b) Twelve machines at 5% use, created by someone who has left the company. (c) An environment called "new-search-test", running for 20 days.
:::
::: solucao
(a) Protection, until proved otherwise: the standby exists so as not to be used. Ask whether anyone has ever tested taking over with it. A standby never tested may be waste dressed as protection.
(b) Probably waste. Find out whether any other system calls these machines. Switch them off for a week before deleting.
(c) An experiment. It lacks an end date. Without one, it becomes case (b).
:::

::: exercicio 2. How much margin?
The need has mean 200 and spread 40, in a bell shape. Reserving a unit costs 2, and being one short costs 50. What capacity does the company choose? And a team that feels the whole bill and a fifth of the shortage?
:::
::: solucao
Company: accepted risk of $2/50 = 4\%$. The point on the curve that leaves 4% above it is 1.751 spreads. The capacity is $200 + 1.751 \times 40 = 270$.
Team: $2/(50 \times 0.2) = 20\%$ risk. The point is 0.842 spreads, and the capacity is 233.7.
The team reserves 36 units fewer, and weeks of shortage go from one in 25 to one in 5. It acted logically: the design of the responsibility is what is crooked.
:::

::: exercicio 3. How fast does the gain leak?
A saving of 500 a month, measured again two years later, stands at 380. Nobody has reviewed anything. What is the loss per year? What fraction of what has been lost must the review recover each month to keep 85% of the gain?
:::
::: solucao
What remains is $380/500 = 76\%$ after two years. The yearly loss is $1 - \sqrt{0.76} = 12.8\%$, and the monthly one is $1 - 0.76^{1/24} = 1.14\%$.
The plateau is $r/(e+r)$. Set it to 0.85: $r = e \times 0.85/0.15 = 5.67\,e$, or 6.4% a month. That is a light review: find, each month, one in 16 of the items that got dirty again. The same sum with 5% monthly erosion would ask for 28%.
:::

::: exercicio 4. Read the sentence carefully
"A third of cloud spending is waste. So a company spending 9 million can save 3 million with FinOps." Find four problems.
:::
::: solucao
1. The third comes from self-reports, and not from measurement.
2. It is an average of those who answered, and this company may be far from it.
3. The idle part includes protection and experiment. Only some of it can go.
4. The sum forgets the cost of finding, changing and keeping, and assumes the gain does not leak.
A fifth, for those who want it: if part of the discount depends on contracted volume, using less may not lower this year's bill.
:::

::: exercicio 5. Qualifying exam: the Ipê group of clinics
The data is fictional and contradicts itself on purpose. The cloud bill rose from 500,000 to 590,000 a month in one year, 18%. Appointments rose 25%. The finance director asks for a 10% cut within 90 days. Engineering states that 22% of capacity is idle, measured by average processor use. The allocation dashboard covers 61% of the spending. There were two outages in the booking system, both on a Monday morning. The FinOps team reports that it has been saving 40,000 a month since last year; nobody shows the working. The contract ends in 60 days, and the supplier offers a larger discount in exchange for a three-year commitment. Write the recommendation to the board on one page.
:::
::: solucao
**What the numbers say.** The cost per appointment fell: $590/500/1.25 = 0.944$, or 5.6% less. The cut requested is 59,000. Spending with no owner is 230,000, almost four times the cut. The declared idle part is worth 130,000. If half of it is protection, 65,000 is left, a little more than the target and with no margin for error.

**Defensible answer A: accept the target, in sequence.** Thirty days to give an owner to what lacks one and separate the idle part by reason. Cuts in two waves, starting with environments that have no patient at the other end, and nothing in booking before understanding the Mondays. Renew the contract for a short term, because a three-year commitment to use that is about to fall locks the waste in.

**Defensible answer B: dispute the target.** Spending is growing less than the service, and the total is the wrong thing to aim at. Propose a target per appointment, with a cash ceiling for the year, and use the 90 days on allocation and the contract. The finance director may have a real cash squeeze. If so, answer A wins.

**What decides between the two.** One question: did the request come from cash or from discomfort with the chart?

| Criterion | Points |
|---|---|
| separates growth from waste with the sum per appointment | 2 |
| notices that 39% with no owner limits any conclusion | 2 |
| treats the 22% as a ceiling, and not as a saving | 2 |
| links the Monday outages to cutting capacity | 1 |
| treats the 40,000 as an unproved claim | 1 |
| settles the order between reducing use and signing the contract | 1 |
| says what would change their mind | 1 |

Anyone who cuts 10% from every area alike loses points, even with the right total. An answer with another conclusion can earn full marks.
:::

## A research project that fits in one semester
**Question.** Does showing the cost of each service to the team that owns it reduce the cost per order served?

**Method.** Draw lots for the date on which each team receives the dashboard. Measure cost per order before and after, and compare with those still waiting.

**The sum that comes first.** How many teams are needed? Suppose that cost per order, in logarithms, varies between teams with a spread of 0.3, and that the earlier value explains the later one well, with a correlation of 0.8. Both numbers are made up. Measuring beforehand reduces the useful spread to $0.3\sqrt{1-0.8^2} = 0.18$. To see a difference $d$ with an 80% chance and a 5% error, in two groups of $n$ teams:

$$ n = 2\left(\frac{2.8 \times 0.18}{d}\right)^2 $$

If the effect is like the one in energy, 7.4%, then $d \approx 0.077$ and $n = 86$ teams **in each group**. With 12 per group, the smallest visible effect is close to 20%.

**What you learn from that.** Hardly any company has 172 teams. A single case that says "the dashboard cut 7%" has no way of knowing. Pool companies, measure weekly instead of once, or study a closer outcome, such as the number of resources switched off.

**Threats to validity.** Teams talk to one another. The draw may coincide with a price change. The dashboard also changes what gets recorded, and the measurement improves along with the behaviour.

**Ethics.** Agree beforehand that the data is not for appraising people, and write down who will see it.

# lembrar
## The debate: a new discipline or cost management under another name?
::: debate For "it is new"
The decision changed hands and speed. A yearly committee cannot reach thousands of choices a week. The data is different, the pace is different, and the people deciding write code.
:::

::: debate For "it is old"
Owner, use, internal tariff and incentive were in the literature on computing centres in 1985. Calling the old new makes people forget results that were hard won, such as the one that charging the full cost leads to using too little.
:::

This lesson's position: the *problem* is old and the *organisational solution* is new. Those who study only the practice relearn the theory at a loss. Those who study only the theory imagine a central manager who no longer exists.

## What is still not known
::: aberto How long does a cloud saving last?
**Why it is open.** Erosion has been measured in homes and buildings. In cloud, the American audit report shows that not even the initial saving tends to be recorded [@gao2019].
**How to investigate.** Follow each saving action for 24 months, with the expected and the real bill per service, and estimate the rate of loss with survival analysis.
**Threat.** Services are closed or rewritten, and that is not erosion. Record the reason for the ending.
**What would change the conclusion.** If the loss is close to zero, campaigns are worth more than routine, and half of this lesson has to change.
:::

::: aberto What does showing cost to programmers change?
**Why it is open.** The study of repositories found concern with cost in code changes, and calls for interviews and other sources to learn how each team deals with it [@feitosa2024].
**How to investigate.** Staggered entry: every team receives the dashboard, on dates drawn by lot.
**Threat.** Teams talk. The effect leaks to those who have not yet received it, and the difference shrinks.
**What would change the conclusion.** An effect in the first month alone would say that the dashboard is a fright, and not a tool.
:::

::: aberto Are technology and culture the same score?
**Why it is open.** The Indonesian study found companies strong in technical tuning and weak in ownership and rules, and suggests measuring the two separately in future work [@manurung2026, p. 709].
**How to investigate.** Apply the same assessment in dozens of companies and test whether the items form one factor or two.
**Threat.** The person answering is the person who looks after FinOps, and tends to see what they lack.
:::

## Three ideas to take away
**The idle part has three names.** Waste, protection and experiment. The meter shows all three alike, and the question "what happens if I switch it off?" tells them apart.

**The same share on both sides.** Whoever feels the bill needs to feel the shortage, in the same measure. When a meeting discusses only one of the numbers, the decision is already crooked.

**The gain is a stock that leaks.** Ask how fast the review is before celebrating the size of the cut.
