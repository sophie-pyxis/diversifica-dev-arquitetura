# ideia
## A migration plan only exists when three calendars agree
The first pass chose a set of packages that fitted one budget. There was one sum and one choice. In most organisations, money arrives in pieces, one a year, and each piece has an expiry date. The question changes from "what fits?" to "**what fits in each year, and what happens if the next year does not come?**".

::: definicao Four documents the meeting calls "the plan"
**Roadmap**: the packages and the order the dependencies allow. It is what the previous phase delivers.

**Funded plan**: the roadmap with money, people, dates and names, year by year, and with the rule for what leaves if the money falls.

**Budget**: the authorisation to spend, given by whoever may give it, for a period.

**Contract**: the obligation to pay somebody who delivers.
:::

The definitions belong to this lesson. The roadmap follows the calendar of the **work**. The budget follows the calendar of the **authorisation**. The contract follows the calendar of the **commitment**. The funded plan is where the three meet. When it is missing, each walks alone: the contract promises three years, the budget guarantees one, and the work needs four.

## What the standard says, and how far this lesson read it
Phase F belongs to the ADM, the method in TOGAF, a standard of The Open Group, all rights reserved. We read the public page of the standard, which gives the edition, the parts and the technical correction of May 2025 [@c220]. The ADM chapters asked for registration when we tried to open them on 29 December 2026, and **were not read**. What follows is this lesson's explanation, based on research, law and audits.

The role of the phase, as this course reads it: take packages and intermediate states from [aula:fasee] and return a plan somebody funds, with order, cost, benefit, risk and agreement between departments. Checking whether the works follow the drawing belongs to [aula:faseg].

## Three ways for the money to arrive
| Form | What is approved | What happens to the surplus | What happens if the plan changes |
|---|---|---|---|
| **Annual ceiling** | A limit for the year | It vanishes at the end of the year | You ask again next year |
| **Multi-year envelope** | A total and a period | It passes to the following year | You move things within the total |
| **Instalment by result** | The next stage, once the previous one proves something | It is held until the proof | The next stage may not come |

The three live together in the same company. The common mistake is to write the plan as if it were the second, sign contracts as if it were the second, and live the first.

The choice between paying a standing team and paying a project with an end is another question, and it is in [aula:orcaproduto]. The difference between investment and running costs is in [aula:capex]. What matters here is the **order** of the packages under each form.

## The annual ceiling exists for a good reason
It is tempting to treat the annual ceiling as a defect. It solves a real problem. Whoever authorises the money wants to be able to change their mind, and money promised for five years is a decision taken by people who may no longer be there. In the Brazilian public sector, annual budgeting is a principle written in law [@lei4320, art. 2º], and the budget year matches the calendar year [@lei4320, art. 34]. In a company, the annual cycle makes each department come back to the table and compete again.

The price appears when the work does not fit in a year. The annual ceiling protects the decision makers **against the plan**; the envelope protects the plan **against the decision makers**. The good governance question is how much of each protection this programme deserves. A programme that has already delivered two stops deserves more of the second. One that has delivered only reports deserves more of the first.

## A problem from 1955, still open in the meeting room
James Lorie and Leonard Savage divided the financial management of a company into three tasks: organising the process of requesting and reviewing budgets, forecasting cash flows, and **rationing** capital among projects that compete for the same money. They wrote about the third, in 1955, and opened a whole literature [@lorie1955]. We read the abstract.

Rationing matters because it undoes a rule many people learned: "do everything that is worth more than it costs". With limited money, there are good projects that stay out, and the order among those that get in changes the value of all of them. The choice stops being about each project and becomes one about the calendar.

## Approve it whole or approve it in pieces
There is an old discussion in the United States government that helps any committee. The congressional audit office separates two ways of funding something that lasts more than a year. In **full funding**, you approve at once the whole cost of the asset, or of a stage of it that works on its own. In **incremental funding**, you approve part of the cost, even if it results in nothing usable [@gao2001, p. 2].

The auditors prefer the first, for a reason of honesty: the commitment shows on the day it is made. In the second, the first instalment looks cheap, and the next ones arrive as a fait accompli. They counted civilian projects under way with 76.2 billion dollars still to be approved, a bill that future budgets already owed [@gao2001, p. 2]. They also recorded the fear that approval in pieces rewards whoever estimates low at the start [@gao2001, p. 3].

There is one exception, and it concerns people who work with technology. Very uncertain projects, close to research, can be funded in pieces, because each piece teaches something even if the next does not come [@gao2001, p. 2].

Read the definition again and look for the phrase "a stage that works on its own". It is the **stop** from the previous lesson. The bridge between the two phases fits in one line: **approve whole stops, and never half a stop**.

## What stays with the neighbours
- How to work out the queue when one item unlocks another: [aula:wsjf] and [aula:portfolio].
- When the investment pays back: [aula:payback].
- How much it is worth to be able to give up: [aula:opcoes].
- The set of papers that goes to the board: [aula:projeto18].
- All at once or bit by bit: [aula:bigbang] and [aula:strangler].
- The night of the switch, the waves and what to measure: [aula:corte], [aula:ondas] and [aula:medirmig].
- The rent on both systems: [aula:dualrun].

What remains for this lesson is the calendar of the money.

# imagine
## What the party shows and what it hides
**Where it is right.** The budget is fixed, and the big screen without sound is no use. Buying by the best bargain leaves the committee with objects, and no party.

**Where it misleads.** The party happens in one night, and the money arrives whole before it. A migration crosses several years. Imagine a committee that receives a third of the money each June, with a rule: whatever is not spent by the 30th goes back to the town hall. In the first year, it buys extra bunting, because the money was about to leave. In the second, there is not enough for the sound.

**What it hides.** This year's committee may not be next year's. Whoever hires a stage for three years leaves a commitment to people who were not consulted. And those who dance on half a floor, in the middle of the works, did not vote on the order either.

## The question the image leaves behind
If this party were the last one, would what we bought have been worth it? A committee that can answer "yes" every year has built a good plan, even if the money lasts ten.

# preveja
## Four predictions the calendar contradicts
**"If the money falls a little, the plan is a little late."** Not always in the same proportion. A cut may fall in a year with slack and change nothing, or fall in the year of a piece of work that cannot be divided and bring down everything that came after. The next section has both cases, with the same 30% cut.

**"They approved the first year. The rest will come."** Suppose each renewal has a 90% chance. A five-year programme needs four renewals. The chance of all of them coming through is $0.9^4 = 66\%$. With 80% each, 41%. The sum assumes the decisions are independent, and they are not: whoever loses support in one year often loses it for good. The number serves as a reminder that four "probables" in a row make a "perhaps".

There are measurements for small government projects. Martin Williams gathered more than 14 thousand of them in Ghana, such as schools and latrines, and estimated that a third of those that start never finish. They consume almost a fifth of local government investment [@williams2017]. In Brazil, research at PUC-Rio with more than 75 thousand projects estimated that more than 40% of those started are not completed [@ferreira2020]. We read the abstracts. These are small works, not systems.

**"Starting them all shows commitment to everyone."** It does, and it delays everyone. The section "Line by line" proves that, with a single pot of money, finishing one at a time never leaves anyone later.

**"There was money left at the end of the year, so we are doing well."** It may be the opposite. Money left in December, in a plan that is waiting for money in January, is a sign that the **order** and the **calendar of the budget** do not fit each other.

## Make yours before going on
Águas de Serra Clara is a fictional municipal water company. It looks after water for 90 thousand connections. The billing system is 22 years old. The roadmap arrived with five packages, in thousands of reais, the Brazilian currency. **Made-up numbers.**

| Package | Cost | Duration | Benefit per year, once ready | Waits for |
|---|---|---|---|---|
| A. Single record of connections | 400 | 1 year | 100 | nothing |
| B. Meter reading by phone, with a photo | 500 | 1 year | 300 | A |
| C. New billing | 600 + 600 | 2 years | 600 | A |
| D. Service at the counter and by telephone | 400 | 1 year | 250 | A |
| E. Retirement of the old system | 200 | 1 year | 80 | B and C |

The total is 2,700. The chief executive, Célia, offers 900 a year for three years: exactly 2,700. Moacir, from finance, checks the sum and smiles.

Write down three predictions. In which year is the last package ready? How much money is lost along the way? And which package will the team propose cutting first?

# rodar
## The sum added up, and the plan did not fit
Ivo, from technology, puts the packages on the calendar. In the first year, only A can start, because everyone waits for it. That spends 400. The other 500 of that year have nowhere to go. The company works with an annual ceiling, and **whatever is not used by December goes back to the municipal treasury**.

In the second year, there are 900. B and D fit together: 500 plus 400. The new billing, C, asks for 600 and waits. In the third and fourth, C. In the fifth, the retirement.

| Year | What is done | Spending | Budget | Goes back to the treasury |
|---|---|---|---|---|
| 1 | A | 400 | 900 | 500 |
| 2 | B and D | 900 | 900 | 0 |
| 3 | C, first half | 600 | 900 | 300 |
| 4 | C, second half | 600 | 900 | 300 |
| 5 | E | 200 | 900 | 700 |

Three years of 900 made 2,700 and looked sufficient. The plan needs **five** years of ceiling. By the fourth, 1,100 had gone back to the treasury while the team waited. The problem was never the total.

A program tested every possible order within that ceiling, over a horizon of seven years. The table shows the best one: 5,310 of accumulated benefit.

## The same money, with permission to wait
Tainá, from planning, asks what would change if one year's surplus passed to the next. The amount is the same, 900 a year. The rule changes.

| Year | What is done | Spending | Available, with the surplus | Carried forward |
|---|---|---|---|---|
| 1 | A | 400 | 900 | 500 |
| 2 | B and C, first half | 1,100 | 1,400 | 300 |
| 3 | C, second half, and D | 1,000 | 1,200 | 200 |
| 4 | E | 200 | 1,100 | 900 |

The plan ends a year earlier. The benefit over seven years rises from 5,310 to 5,740.

The team then asks the question the other way round. **How large would the envelope have to be to match the ceiling of 900?** The sums answer 700. With 700 a year and permission to keep it, out come the same calendar and the same benefit as the ceiling of 900 that expires. In this company, the rule on the surplus is worth 200 thousand a year.

```svg alt="Two calendars with five columns of years. In the upper one, annual ceiling: A in year 1, B and D in year 2, C in years 3 and 4, E in year 5. In the lower one, envelope: A in year 1, B and the first half of C in year 2, the second half of C and D in year 3, E in year 4" legenda="The same five packages and the same money a year. Above, the surplus expires. Below, it passes to the next year, and the new billing arrives a year earlier."
<svg viewBox="0 0 400 400" font-family="system-ui"><rect width="400" height="400" fill="#0f1419"/><text x="50.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">year 1</text><text x="124.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">year 2</text><text x="198.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">year 3</text><text x="272.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">year 4</text><text x="346.0" y="24" font-size="15" text-anchor="middle" fill="#b9c5d2">year 5</text><text x="16" y="54" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Annual ceiling: the surplus expires</text><path d="M12 172H388" stroke="#64748b" stroke-width="2"/><rect x="16" y="135.0" width="68" height="36.0" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="50.0" y="159.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><rect x="90" y="125.5" width="68" height="45.5" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="124.0" y="154.25" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><rect x="90" y="87.5" width="68" height="36.0" rx="6" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="124.0" y="111.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">D</text><rect x="164" y="116.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="198.0" y="149.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="238" y="116.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="272.0" y="149.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="312" y="148" width="68" height="23" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="346.0" y="165.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">E</text><text x="50.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">400</text><text x="124.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">900</text><text x="198.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">600</text><text x="272.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">600</text><text x="346.0" y="192" font-size="15" text-anchor="middle" fill="#b9c5d2">200</text><path d="M12 206H388" stroke="#33404f" stroke-width="1.5"/><text x="16" y="234" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Envelope: the surplus carries over</text><path d="M12 352H388" stroke="#64748b" stroke-width="2"/><rect x="16" y="315.0" width="68" height="36.0" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="50.0" y="339.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><rect x="90" y="296.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="124.0" y="329.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="90" y="248.5" width="68" height="45.5" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="124.0" y="277.25" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><rect x="164" y="296.0" width="68" height="55.0" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="198.0" y="329.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><rect x="164" y="258.0" width="68" height="36.0" rx="6" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="198.0" y="282.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">D</text><rect x="238" y="328" width="68" height="23" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="272.0" y="345.5" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">E</text><text x="50.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">400</text><text x="124.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">1,100</text><text x="198.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">1,000</text><text x="272.0" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">200</text><text x="346.0" y="330" font-size="15" text-anchor="middle" fill="#34d399">free</text><text x="200" y="392" font-size="15" text-anchor="middle" fill="#b9c5d2">Spending a year, thousands. Made-up numbers.</text></svg>
```

The result belongs to these numbers. In a plan with equal spending every year, the rule on the surplus would be worth nothing. It is worth something when the work has **steps**: a package that has to come alone at the start and another that cannot be divided in the middle.

## The faster plan digs a deeper hole
Before asking for the envelope, Moacir adds up the balance of each year. The benefit of a package starts in the year after it is delivered.

| Year | Ceiling: spending | Ceiling: benefit | Ceiling: running balance | Envelope: spending | Envelope: benefit | Envelope: running balance |
|---|---|---|---|---|---|---|
| 1 | 400 | 0 | −400 | 400 | 0 | −400 |
| 2 | 900 | 100 | −1,200 | 1,100 | 100 | −1,400 |
| 3 | 600 | 650 | −1,150 | 1,000 | 400 | −2,000 |
| 4 | 600 | 650 | −1,100 | 200 | 1,250 | −950 |
| 5 | 200 | 1,250 | −50 | 0 | 1,330 | 380 |
| 6 | 0 | 1,330 | 1,280 | 0 | 1,330 | 1,710 |
| 7 | 0 | 1,330 | 2,610 | 0 | 1,330 | 3,040 |

The envelope ends with 430 more. And it passes through the third year with **2,000** put in and not yet recovered, against 1,200 at the worst moment of the other. Somebody has to have that money.

There is also the risk of stopping. If the programme were interrupted at the end of the second year, the slow plan would have spent 1,300 and left three packages ready, yielding 650 a year. The fast one would have spent 1,500 and left two, yielding 400, plus half a billing system that serves nobody. A year later the situation is reversed, because the billing is already whole.

This is the trade Phase F has to put on the table: speed against exposure. Whoever shows only the last row hides the third.

```svg alt="Two lines of running balance over seven years. The annual ceiling goes down to minus 1,200 in the second year and ends at 2,610. The envelope goes down to minus 2,000 in the third year and ends at 3,040, crossing the other between the third and the fourth year" legenda="Below the zero line, the company has put in more than it has received. The envelope ends better and passes through a deeper point. Both heights have to appear in the plan."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="56" y="227.0" font-size="15" text-anchor="end" fill="#b9c5d2">−2,000</text><path d="M62 222.0H350" stroke="#33404f" stroke-width="1.5"/><text x="56" y="155.0" font-size="15" text-anchor="end" fill="#b9c5d2">0</text><path d="M62 150.0H350" stroke="#94a3b8" stroke-width="2"/><text x="56" y="83.0" font-size="15" text-anchor="end" fill="#b9c5d2">2,000</text><path d="M62 78.0H350" stroke="#33404f" stroke-width="1.5"/><polyline points="66,164 112,193 158,191 204,190 250,152 296,104 342,56" fill="none" stroke="#6aaeff" stroke-width="4"/><polyline points="66,164 112,200 158,222 204,184 250,136 296,88 342,41" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><circle cx="112" cy="193" r="7" fill="#6aaeff"/><circle cx="158" cy="222" r="7" fill="#facc15"/><text x="244" y="60.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">envelope</text><text x="302" y="182.4" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">annual ceiling</text><text x="66" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="112" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="158" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="204" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="250" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><text x="296" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">6</text><text x="342" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">7</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#b9c5d2">Year. Running balance, thousands, made up.</text></svg>
```

## The 30% cut that did nothing, and the one that did
In the third year, revenue falls. The budget goes from 900 to 630.

**With the annual ceiling**, nothing happens. That year was going to spend 600. The cut took slack that nobody was using. Célia concludes that the plan is resilient. It is luck of the calendar. The same cut in the second year would not let B and D go in together. The best way out would be to do the billing first, and the benefit over seven years would fall to 4,810.

**With the envelope**, the third year was going to spend 1,000. Adding what had arrived until then, 900 + 900 + 630 = 2,430, it is 70 short of the 2,500 planned. D slips to the fourth year. The benefit falls from 5,740 to 5,490, still above the 5,310 of the intact ceiling.

The moral for the minutes: **a cut is not measured as a percentage of the budget. It is measured by the package it moves out of place.**

## Cut by cut, the year matters more than the size
Moacir is not satisfied with one example. He asks for the sums for every cut, one at a time, with the annual ceiling. For each, the program rebuilds the best possible order, assuming the cut is announced before the start. Without a cut, the benefit over seven years is 5,310.

| Cut | Only in year 2 | Only in year 3 | Only in year 4 | In every year from 2 on |
|---|---|---|---|---|
| 10% | 4,810 | 5,310 | 5,310 | 4,560 |
| 30% | 4,810 | 5,310 | 5,310 | 4,560 |
| 50% | 4,330 | 4,630 | 4,430 | 1,850 |

Three readings. Cutting 10% in the second year hurts as much as cutting 30%, because both remove the same thing: the chance to do B and D together. Cutting 30% in the third removes nothing. And a small, **permanent** cut, 10% every year, costs the same as one of 30%. The reduction of "only a tiny bit, for everyone" is the one that passes most smoothly and, in this plan, takes 750 off the benefit.

With 50% every year, the new billing never fits, because each half of it costs 600 and the ceiling is 450. A and D are left. The programme stops being a smaller version of itself and becomes another programme.

Célia keeps the table for the next meeting on cuts. It does not say whether the company should cut. It says in which year a cut comes cheap.

## And if people are short, not money?
The envelope beat the ceiling by a whole year. Rosa is suspicious. "Who is going to do three things at the same time?" Ivo counts the people: A asks for 4; B, 5; C, 6 a year; D, 3; E, 2.

The envelope's calendar puts B and C together in the second year: 11 people. The ceiling's never goes above 8. Tainá redoes the envelope sums with a limit on the team:

| People available | Best benefit with ceiling | Best benefit with envelope |
|---|---|---|
| 7 | 4,560 | 4,560 |
| 8, 9 or 10 | 5,310 | 5,310 |
| 11 | 5,310 | 5,740 |

With up to ten people, **permission to keep money is worth nothing**. The two calendars become the same. Money is no longer what pinches.

That is why the question that opens the budget meeting is not about the budget. It is "what is holding us back: money, people, a contract or a decision?". Asking for an envelope when the pinch is in the team is winning an argument that changes nothing. And hiring three people in January does not create three people who know the 22-year-old system.

## The delay that costs half the gain
Now the case everyone fears. The new billing needs a third year, with another 600. On the ceiling's calendar, C ends in the fifth year, and the retirement in the sixth.

The benefit of C falls from three years to two: 600 less. The benefit of the retirement, from two to one: 80 less. Spending rises by 600. The final balance goes from 2,610 to 1,330, practically half.

Rosa, from customer service, does the missing sum. "In that extra year, the 22-year-old system is still the one that bills people. Who tells me if it cannot cope?" The question becomes a line of the plan: what keeps the old one standing if the new one is late, and how much that costs.

There is a second doubt, on the other side of the sum. What if the benefit comes in lower? Total spending is 2,700 and the benefit 5,310. The plan breaks even when the benefit reaches $2{,}700 / 5{,}310 = 51\%$ of the estimate. That looks like an enormous margin. It forgets two costs, which come in at the section "Line by line", and it assumes that somebody collects the benefit. Further on there is a fund in which four of six finished projects did not reach the savings promised.

## Why the retirement looks like bad business
Look at package E alone. It costs 200 and, on the ceiling's calendar, yields two years of 80: 160. **A loss of 40.** Any spreadsheet that sorts packages by return will propose cutting it.

There are three honest answers. The first: over a horizon longer than seven years, it pays for itself. The second: on the envelope's calendar it arrives in the fourth year, yields 240 and already pays. The value of the retirement depends on its date. The third is outside the spreadsheet: a system without maintenance holds personal data and an open door, and that has a price even if nobody has estimated it.

The dishonest answer is to approve E "for later" without a date. The cost of keeping both is worked out in [aula:dualrun].

# linhas
## The bargain rule fails twice
The sheet in the first pass showed the first failure: buying by value divided by cost can leave out the item that gives meaning to the others. With several years the second appears: the order that looks best item by item may not fit the **boxes** of each year. Whoever works out the queue by value and delay will find the method and its limits in [aula:wsjf]. The subject here is what the calendar of the money adds.

There are three rules. Finish before you start. Put early whatever yields if everything stops. Close each year in a place where you could stay.

## Finish before you start
Imagine four equal projects, of 300 each, and a budget of 300 a year. You can do one a year. You can also put 75 into each one, every year, and please all four departments. The second way, all four finish in the fourth year. The first way, they finish in the first, the second, the third and the fourth. **Nobody is worse off, and three are better off.**

::: teorema One pot, one project at a time
Suppose the budget is the only thing that limits the pace, that each project can receive any part of it and that it only yields once ready. For any way of sharing out the budget there is an order, one project at a time, in which no project finishes later.
:::

::: demonstracao
Take any way of sharing and note the order in which the projects finish: $1, 2, \dots, n$, with costs $c_1, \dots, c_n$. Let $G(t)$ be the total budget released up to moment $t$.

When project $k$ finishes, at moment $t_k$, projects $1$ to $k$ are already paid for. So $G(t_k) \ge c_1 + \dots + c_k$.

Now do the projects in the same order, one at a time, with the whole budget. Project $k$ finishes at the first moment when the budget released reaches $c_1 + \dots + c_k$. As $G(t_k)$ has already reached that value, that moment is no later than $t_k$. This holds for every $k$.
:::

The proof does not choose the order. It says that, given any mixture, there is a queue that beats it or ties with it.

::: limite Where the proof stops holding
People do not add up like money: putting the whole budget into one project does not finish it in a month. When one project's team waits for a report or a purchase, it is worth having another under way. And there may be a legal obligation with a date. The useful rule is the weak version: **whoever wants to start one more has to show what is missing to finish those already started.**
:::

```svg alt="Two grids with four projects and four years. On the left, each project receives a slice a year and all finish in year 4. On the right, one project a year, finishing in years 1, 2, 3 and 4" legenda="Each row is a project, and the flag marks the end. The money per year is the same. Sharing makes the four arrive together, on the last day possible."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="98" y="28" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">A little of each</text><text x="300" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">One at a time</text><path d="M200 14V236" stroke="#33404f" stroke-width="1.5"/><rect x="16" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="48" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="52" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="48" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="88" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="48" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="124" y="48" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="48" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><path d="M164 78V50" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 50l16 7l-16 7z" fill="#fb8b8b"/><path d="M254 78V50" stroke="#34d399" stroke-width="2.5"/><path d="M254 50l16 7l-16 7z" fill="#34d399"/><rect x="16" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="94" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="52" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="94" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="88" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="94" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="124" y="94" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="94" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><path d="M164 124V96" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 96l16 7l-16 7z" fill="#fb8b8b"/><path d="M292 124V96" stroke="#34d399" stroke-width="2.5"/><path d="M292 96l16 7l-16 7z" fill="#34d399"/><rect x="16" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="140" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="52" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="140" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="88" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="140" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="124" y="140" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="140" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><path d="M164 170V142" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 142l16 7l-16 7z" fill="#fb8b8b"/><path d="M330 170V142" stroke="#34d399" stroke-width="2.5"/><path d="M330 142l16 7l-16 7z" fill="#34d399"/><rect x="16" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="216" y="186" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="52" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="254" y="186" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="88" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="292" y="186" width="34" height="30" rx="4" fill="#17202c" stroke="#33404f" stroke-width="2"/><rect x="124" y="186" width="32" height="30" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="330" y="186" width="34" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><path d="M164 216V188" stroke="#fb8b8b" stroke-width="2.5"/><path d="M164 188l16 7l-16 7z" fill="#fb8b8b"/><path d="M368 216V188" stroke="#34d399" stroke-width="2.5"/><path d="M368 188l16 7l-16 7z" fill="#34d399"/><text x="32" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="233" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="68" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="271" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="104" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="309" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="140" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="347" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#b9c5d2">Columns: years. Rows: projects. Flag: finished.</text></svg>
```

## The risk of the programme ending is an interest rate
Go back to the water company. Each year, the management decides again whether the programme goes on. Call the chance of renewal $p$. If it is not renewed, what is ready keeps yielding, and what is half done is lost.

A package that ends in year $t$ only exists if the programme survived $t - 1$ renewals. The spending in year $t$ also only happens in that case. So the expected value of the plan is

$$ V(p) = \sum_{t=1}^{H} p^{\,t-1}\,\bigl(R_t - g_t\bigr) $$

where $g_t$ is the spending in year $t$ and $R_t$ is all the future benefit, up to the horizon $H$, of the packages that finish in $t$.

Whoever knows present value recognises the shape. The $p^{\,t-1}$ takes the place of the discount. **A 90% chance each year weighs like a rate of 11% a year**, because $1/0.9 - 1 \approx 0.11$, and it comes on top of the one finance already uses. Long programmes in unstable organisations face interest nobody wrote down.

Compare three orders, with the numbers from the previous section:

| Plan | $p = 1$ | $p = 0.9$ | $p = 0.8$ | $p = 0.7$ |
|---|---|---|---|---|
| Annual ceiling, B and D before the billing | 2,610 | 2,228 | 1,894 | 1,603 |
| Annual ceiling, billing before B and D | 2,110 | 1,639 | 1,240 | 910 |
| Envelope, the fastest | 3,040 | 2,533 | 2,076 | 1,670 |

Read the first two rows. "Get the hard part done first" loses 500 when everything goes well and loses almost 700 when renewal is doubtful. Read the first against the third. The envelope's advantage falls from 430 to 67 as support grows more fragile. Where the programme may end at any moment, a fast calendar is worth less than it seems.

::: limite What this model does not know
The chance of renewal is not a number from nature. It changes with what is delivered: a package people notice in the second year helps to approve the third. That strengthens the order that yields early. And the model has a political danger. Whoever wants to postpone the hard, invisible part for ever will find an argument in it. The counterweight is to write down what gets worse each year without it.
:::

## Close each year in a place where you could stay
::: definicao A year that closes
A year of the plan **closes** when, on the last day of the budget, everything paid for is in use or serves on its own, and the organisation would accept staying there.
:::

On the ceiling's calendar, years 1, 2, 4 and 5 close. Year 3 does not: there is half a billing system. The plan has to say so in plain words and choose one of three remedies:

1. **Divide** the work until the half serves somebody. For instance, the new billing first for commercial connections.
2. **Approve the two years together**, with the second year's money already committed. It is the funding of a stage that works on its own.
3. **Accept the risk in writing**, with the name of whoever accepts it and the amount that would be lost: here, 600.

A plan that does none of the three has chosen the third without telling anybody.

## The funded plan sheet has nine lines
The sheet is one page per programme. The right-hand column says where each number comes from.

| Line | What it contains | Whose it is |
|---|---|---|
| 1. Packages per year | The calendar, with any unusable half marked | Technology and the owning department |
| 2. Investment | What is paid once | Finance |
| 3. Running the new | What is paid every year, for ever | Whoever will operate it |
| 4. Coexistence | The old working next to it, with a date to end | Operations |
| 5. Benefit | Per package, with the month it starts and the person who answers for it | Owning department |
| 6. Maximum exposure | The deepest year of the running balance | Finance |
| 7. Reserve | How much, for what and who releases it | Sponsor |
| 8. Order of exit | What leaves first if the budget falls 10%, 30% and 50% | Everyone, beforehand |
| 9. People | Who is needed in two packages in the same month | Whoever leads each team |

Lines 3 and 8 are the ones most often missing. The third because the investment request is judged without it. The eighth because it looks like pessimism. It is the opposite: an organisation that agrees the order of exit in a calm month does not improvise it in a bad week.

On the reserve, one rule avoids long discussions. If a single delay costs 600, a reserve of 180, which is a 30% chance times 600, **pays for no delay at all**. The average works for a large set of programmes, which offset one another. A programme on its own needs a reserve that covers the event, or a line 8 that says what leaves when it happens. The size of estimating errors is in [aula:cone] and [aula:estimativa].

## Two forgotten lines move the deepest year
So far the company's sums had investment and benefit. Lines 3 and 4 were missing. Tainá fills them in, on the ceiling's calendar. Once ready, the packages cost, per year, to run: A, 10; B, 40; C, 90; D, 60. And, in years 3 to 5, keeping the old next to the new costs an extra 120 a year.

| Year | Investment | Benefit | Running the new | Coexistence | Balance of the year | Running total |
|---|---|---|---|---|---|---|
| 1 | 400 | 0 | 0 | 0 | −400 | −400 |
| 2 | 900 | 100 | 10 | 0 | −810 | −1,210 |
| 3 | 600 | 650 | 110 | 120 | −180 | −1,390 |
| 4 | 600 | 650 | 110 | 120 | −180 | −1,570 |
| 5 | 200 | 1,250 | 200 | 120 | 730 | −840 |
| 6 | 0 | 1,330 | 200 | 0 | 1,130 | 290 |
| 7 | 0 | 1,330 | 200 | 0 | 1,130 | 1,420 |

The gain over seven years falls from 2,610 to 1,420. That was to be expected. The surprise is in the last column: the deepest point **changed year**. It was 1,200 in the second. Now it is 1,570 in the fourth, right when the new billing is almost ready and the board was already expecting good news. A plan without the two lines would have promised relief in the year of the tightest squeeze.

The slack shrinks too. The plan broke even with 51% of the benefit. With 3,890 of total cost, it needs 73%.

None of this is an order to give up. It is an order to give warning. The moment when most programmes are interrupted out of fright is the one when the balance gets worse without anybody having said that it would. That last sentence is experience of the trade, not the result of a study.

## The yearly review has four questions, and the first is whether it ends
A five-year plan written once is old by the second year. What keeps it useful is a short review, at the same time of year as the organisation decides the budget. Four questions, in this order:

1. **If this programme were proposed today, from where it stands, would we approve it?** What has been spent stays out of the sum. What it costs to leave goes in.
2. **What came into use in the past year, and who confirms it?** The confirmation that counts comes from whoever uses it.
3. **What did we learn about our estimates?** If two packages cost 30% more, the third will too. Correct the remaining ones before asking.
4. **Is the order still this one?** A new law, a supplier that left and a team that changed all alter the arrows.

The first question is uncomfortable, and it is the one that gives value to the others. Without the possibility of a "no", the review becomes a ceremony. For the "no" to be possible, the plan needs years that close. The two rules hold each other up.

Whoever leads the review should not be whoever proposed the programme. Not out of distrust: nobody sees the first question well from inside.

## An agreement that survives the next meeting
The funded plan is an agreement between departments that will receive in different years. Whoever receives in the fourth year supports the second in exchange for a promise. If the promise is only verbal, it is worth little, and everybody knows it. The result shows in the requests: each department tries to put a piece of its own in the first year, and the portfolio fills with beginnings.

There are ways of making the promise firmer. None is perfect.

| Commitment | What it holds back | Where it fails |
|---|---|---|
| Order of exit signed by all the departments | The temptation to change the queue in silence | The management changes, and the signature is somebody else's |
| Money for the whole package set aside at the start | The cut in the middle | It ties up money that could serve something better |
| Public date for users | Postponement without explanation | It exposes whoever promised too early |
| Next package paid from the gain of the previous one | The fight for new money | The gain has to exist and be collected |
| Rule of starting only after finishing | Too many open works | It takes courage to say "not yet" to those in charge |

The list is this lesson's. The research on works in Ghana points the same way: what raised the completion rate was rules that reduce the practical effect of changing choices, and not appeals to goodwill [@williams2017].

## The sentence that changed between the signature and the eve
Go back to the order of exit at Águas de Serra Clara. Five departments signed a sentence that had cost an afternoon: **D does not leave to save B.** Service at the counter would not be sacrificed for meter reading on a phone.

Three weeks later, finance warns that the budget for the second year may fall from 900 to 630 thousand. On the eve of the council meeting, Célia, the chief executive, sends a message to Tainá, from planning, who keeps the plan: "Swap B and D on line 8. I've spoken to Norberto, it makes more sense. No need to get anyone together."

Norberto runs the field teams. He has been there for years, answers the phone at five in the morning and has lunch with Célia on Thursdays. Rosa, from customer service, has lunch with nobody: on Thursdays the counter is packed.

### First the sums, because Norberto may be right
Tainá reworks the plan with the cut, one path at a time. The program looks for the best order left in each.

| In year 2, with 630 thousand | What is left for later | Benefit over seven years |
|---|---|---|
| Do D, the counter | B waits until year 5, or C starts a year late | 4,330 |
| Do B, the reading | The counter waits until year 5 | 4,560 |
| Start C, the billing | B and D, together, in year 4 | 4,810 |

Norberto is right against Rosa: B first yields 230 thousand more. And both lose to a way out that nobody asked for, because it has no patron. Tainá was uncomfortable with both findings. The line they had signed was not the best, and neither was the swap she had been asked for.

The number changes the conversation, and doesn't end it. **Rosa signed a promise. If the promise falls, she needs to hear it from Célia, and not from the minutes.**

### What is known about being close
Markus Glaser, Florencio Lopez-de-Silanes and Zacharias Sautner opened the internal records of a conglomerate: five years of planned and actual budgets in twenty units. Close to 85% of the time, a unit ended up investing less than it had budgeted: there was padding in the request. When unexpected money came in, units run by managers with more power or closer ties to the top raised their investment by about 40% more than the others. In the working version, the authors note that the budgeting stage was long and formal, and that the execution stage was shorter, less formal and left more room for favours [@glaser2013, p. 6 and 7 of the 2011 version]. The published article adds that these units performed worse afterwards.

It is one company, and the case measured is money left **over**. Ours is a cut. The lesson that carries across is where the risk sits: the plan is defended in the meeting and lost after it.

### What Tainá answers at nine in the evening
She can swap the line, which is an order from the person in charge. She can refuse and take the old document, which leaves Célia exposed before the council with a worse plan. She chose to write:

"Célia, I've done the sums. Norberto is right against the line we signed, and there is a third way out better than both. I can't change the text alone, because there are five signatures on it. I suggest 20 minutes tomorrow, at eight, with Rosa and Norberto. If you decide to swap it anyway, the decision is yours, and I'll write on the sheet: changed by Célia on 14 May, the reason, and what the counter loses."

**The price.** Célia arrived annoyed, and the meeting took 45 minutes. Rosa heard that the new counter would move from the second year to the fourth, two years of queues with elderly people on their feet. She asked for four chairs and one more person on Thursdays, and got them. Norberto lost his turn. And Tainá was not invited to the next conversation about money.

::: exercicio Changing a signed agreement
The person who runs your organisation asks you, late at night, to alter a line agreed between five departments. The change may well be good. Write the reply in up to five sentences, and the line that would stay in the document if the change is made.
:::
::: solucao
One version: "I've seen the request. The change saves money, and it takes from the branches what we promised them for July. I can't alter it silently, because there are five signatures. I can get the people who lose together at nine, for twenty minutes. If you prefer to decide now, I'll record it as your decision and tell the branches before the meeting." In the document: "Line 8 changed on 12 August by decision of the chief executive; reason: a cut of 270 thousand; effect: branches postponed to March; told on 12 August."

**Marking, from 0 to 5.** Deals with the merits in numbers, even when they favour the person asking (1). Doesn't change the text silently (1). Recognises the chief executive's right to decide (1). Makes sure those who lose know before the public does (1). Leaves author, reason and effect on the line (1).
:::

**One step up.** A principal writes down, on the day of signing, how the order of exit can be changed: who may ask, who must be heard and how quickly. Whoever is in charge has a less comfortable task. Célia likes to settle things on the move, and that has saved the company in two floods. The same habit taught her managers that a signature holds until the next lunch. If she wants departments to give way in the second year in exchange for the fourth, she has to be the first person the sheet can hold.

## In the public sector, the calendar is law
Everything said so far applies to a company. In a Brazilian public body, part of the sheet is filled in by the Constitution. We read the updated texts published by the Chamber of Deputies on 30 December 2026. **This explains the structure and does not replace the opinion of your body's legal and accounting teams.**

| Rule | What it says, in this lesson's words | What it changes in the plan |
|---|---|---|
| Three laws [@cf1988, art. 165] | A four-year plan, a guidelines law each year and a budget each year | The programme has to appear in all three |
| No start outside the budget [@cf1988, art. 167, I] | A programme or project does not start without being in that year's law | The first package has a deadline: the bill |
| More than one financial year [@cf1988, art. 167, § 1º] | An investment that goes beyond one year has to be in the four-year plan, or in a law authorising its inclusion | Without that, the five-year plan is an intention |
| Long investment in the budget [@lrf, art. 5º, § 5º] | The year's law sets no money aside for it if that provision is missing | The check is repeated every year |
| Forecasts for later years [@cf1988, art. 165, § 14] | The annual budget may carry spending forecasts for future years, with the investments under way | It opens room to show the whole programme |
| Limit in mid-year [@lrf, art. 9º] | If revenue threatens the target, spending commitments are limited within 30 days of the end of the two-month period | The year's money may shrink while the year is running |
| End of a term of office [@lrf, art. 42] | In the last eight months, no obligation is taken on without cash to pay it | The political calendar enters the technical one |

The federal plan in force covers 2024 to 2027, and defines a multi-year investment as one with a start and an end that affects the programme in more than one financial year [@lei14802, arts. 1º and 2º]. The next begins in 2028. A programme born in 2027 crosses two plans.

Three cautions. States and municipalities have laws of their own and follow the same structure. The duty to carry out what is in the budget and the annex that reserves resources for investments under way apply, by the text, only to the federal government [@cf1988, art. 165, § 13]. And a forecast is not money: being in the four-year plan authorises you to ask, and does not guarantee that you will receive.

## The path a payment travels
Spending belongs to the year in which it is **committed** [@lei4320, art. 35]. The commitment, called *empenho*, is the act that creates the obligation to pay [@lei4320, art. 58]. Spending without a prior commitment is forbidden [@lei4320, art. 60]. What was committed and not paid by 31 December becomes *restos a pagar*, amounts **carried over** [@lei4320, art. 36].

```svg alt="Four boxes in line: the year's law, commitment, checked delivery and payment. A vertical line marks 31 December. What crosses it after the commitment goes to a box at the side, carried over. What was not committed goes back to the treasury" legenda="The date cuts the path. If the commitment has been made, the spending crosses the year as an amount carried over. If not, the authorisation ends there."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="14" y="20" width="150" height="52" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="42" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Year's law</text><text x="89" y="62" font-size="15" text-anchor="middle" fill="#b9c5d2">authorises</text><path d="M89 72V95" stroke="#a9bdd3" stroke-width="2.5"/><path d="M89 104l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="104" width="150" height="52" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="89" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Commitment</text><text x="89" y="146" font-size="15" text-anchor="middle" fill="#b9c5d2">creates the duty</text><path d="M89 156V179" stroke="#a9bdd3" stroke-width="2.5"/><path d="M89 188l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="188" width="150" height="52" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="89" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Delivery</text><text x="89" y="230" font-size="15" text-anchor="middle" fill="#b9c5d2">somebody checks</text><path d="M89 240V259" stroke="#a9bdd3" stroke-width="2.5"/><path d="M89 268l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="268" width="150" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="89" y="295" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Payment</text><path d="M208 14V316" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 6"/><text x="216" y="30" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">31 December</text><path d="M164 130H231" stroke="#a9bdd3" stroke-width="2.5"/><path d="M240 130l-11 -6v12z" fill="#a9bdd3"/><rect x="240" y="104" width="146" height="52" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="313" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Carried over</text><text x="313" y="146" font-size="15" text-anchor="middle" fill="#b9c5d2">crosses the year</text><path d="M164 58H232" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><text x="240" y="56" font-size="15" text-anchor="start" fill="#b9c5d2">not committed:</text><text x="240" y="76" font-size="15" text-anchor="start" fill="#b9c5d2">the money ends</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M89 72V130H240"/></circle></svg>
```

Amounts carried over work as a partial permission to wait, similar to the envelope's. Partial, because they ask for the contract to be signed before the turn of the year and because they have a time limit. David Freitas, in a master's dissertation at the University of Brasília, studied that limit in the Ministry of Justice and Public Security. Decrees of 2015 and 2018 created automatic blocking and cancellation and shortened the validity from five to three years. The people interviewed considered three years sufficient for simple spending and insufficient for works, transfers and more complex investments. The effect he highlights: when an amount carried over is cancelled, the spending returns and takes up the current year's budget [@freitas2023, abstract].

Since May 2024, the procurement law protects part of it. Amounts carried over that are tied to multi-year contracts are not cancelled automatically before the end of the contract [@lei14133, art. 105, sole paragraph]. The same law allows contracts of up to five years for continuous services, including the use of computer programs, provided that each year somebody certifies that there is credit and that it is still worthwhile; without credit, the body may end them at no charge on their anniversary [@lei14133, art. 106].

Read the last sentence as a planner. The contract lasts five years, and the guarantee lasts one. The supplier knows this and puts it in the price.

## The rule "finish before you start" is in the law
The theorem has a legal version. The budget law should only include **new projects after those under way have been adequately provided for**, and after covering the cost of conserving what already exists [@lrf, art. 45]. These are the first two questions of the sheet: what is left to finish and how much it costs to maintain.

The difficult word is "adequately". Nobody breaks the law by having many works, if each received something. The next section shows what the Brazilian Federal Court of Accounts found when it tried to measure.

# quebre
## Eighty-four works and money for less than a third
In 2026, the Brazilian Federal Court of Accounts examined the building of federal roads and worked out a number every project portfolio should have. There were 84 active contracts, worth 21 billion reais. To meet the signed deadlines, they asked for 7.95 billion that year. The agency had been investing, on average, 2.21 billion a year in this group. The division gives **3.6** [@tcu2026, p. 74].

The report calls this ratio the portfolio factor, and says that the mismatch tends to scatter resources and stretch deadlines. The other number fits it: more than 40% of the works take more than three times the original period [@tcu2026, p. 74].

```svg alt="Two bars. The upper one, long, shows the 7.95 billion the contracts ask for in 2026. The lower one, short, shows 2.21 billion, the average invested a year. Dashed boxes show that the short one fits 3.6 times into the long one" legenda="The upper bar is what was promised for one year. The lower one is what there usually is. Dividing one by the other, the portfolio asks for 3.6 years of money every year."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="30" font-size="15" text-anchor="start" fill="#b9c5d2">What the contracts ask for in 2026</text><rect x="14" y="42" width="372" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="71" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">R$ 7.95 billion</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#b9c5d2">What is usually invested in a year</text><rect x="14" y="130" width="103.33333333333333" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="65.66666666666666" y="159" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">2.21</text><rect x="117.33333333333333" y="130" width="103.33333333333333" height="44" rx="8" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><rect x="220.66666666666666" y="130" width="103.33333333333333" height="44" rx="8" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><rect x="324.0" y="130" width="61.99999999999999" height="44" rx="8" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="208" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">The upper bar holds 3.6 years of money.</text></svg>
```

It is the theorem from the previous section, with tarmac. And there is a subtlety that prevents the hasty reading. The audit found **adherence** to the logic of the law: the great majority of the new contracts of 2025 continued works already started, and maintenance took 68% of spending on road interventions between 2021 and 2024 [@tcu2026, p. 74]. What was missing was a way to show that the projects under way were adequately provided for. Without the number, each decision looked right on its own.

Another finding serves any programme dashboard. Two indicators recorded delivery **on the date the contract was signed** [@tcu2026, p. 77]. A bridge under contract counted as a bridge repaired. Check yours: on which day does a package turn green?

To take to the committee, the sum fits on one line: add up what the projects under way need to receive next year to meet the promised date and divide it by what the organisation usually releases. Above 1, some date is already false.

The same edition brings the beginning of an answer. The Court, which since 1997 has told Congress which works should not receive money, began to test a method for saying which ones **need** it in order to finish. The matrix has six axes: what prevents resumption; the quality and maturity of the project; its link to planning; its impact; how much has been done and whether finishing is viable; and the interest or capacity of whoever carries it out [@tcu2026, p. 45]. The pilot chose ten road works, which lacked 524.8 million [@tcu2026, p. 47].

The six axes serve a technology portfolio almost without translation. The last is the most forgotten: there are good projects, almost ready and with money, that nobody wants to finish. Money does not solve that one.

## The four-year plan that carries out half
André Oliveira, in a master's dissertation at the University of Brasília, compared what three multi-year plans of the Federal District foresaw for infrastructure with what was carried out. In the plan for 2012 to 2015, 43%. In the one for 2016 to 2019, 31%. In the one for 2020 to 2023, 54% [@oliveira2025, p. 32, 35, 38]. Within the first, a drainage programme with 332 million planned carried out 0.38%, and another, for urban development, 73% [@oliveira2025, p. 32].

The study measures planned against carried out and does not say why. It also covers a single government. Even so, it gives a useful reference against optimism: a multi-year plan is a ceiling of intention. The number that concerns your programme is your own house's record. How much of what the last plan foresaw was done?

## Why a building everybody wanted is abandoned
The pub explanation is corruption. Martin Williams tested that hypothesis in Ghana, with his 14 thousand projects, and it was not the one the data supported, nor was the trading of favours for votes. What matched the patterns was a problem of **collective decision over time**. A group of political leaders decides each year where to put scarce money, and nobody can promise that last year's choice will be kept. Projects start because somebody won that round, and stop because somebody else won the next. Fiscal rules that reduce the practical effect of those changes raise completion [@williams2017].

In Brazil, the PUC-Rio research compared municipalities where the mayoral election was decided by a narrow margin. When the group in power changes, projects inherited at the building stage suffer, and more recent projects improve. The study's reading is that nobody wants to finish the building that will bring credit to somebody else [@ferreira2020].

Swap "election" for "new head of technology". The transfer is this lesson's, and the question serves: **what in your plan would still be worthwhile for somebody who arrived tomorrow and could not sign the beginning?** A package that already serves people survives better than a package that carries the name of whoever proposed it.

## Money to build, and none to maintain
The British national audit body looked at the ageing systems of the ministry for the environment and food. In 2022, it counted about two thousand applications, 30% of them without supplier support [@nao2022, p. 7]. The diagnosis on money has four parts, and they are repeated in companies:

- **It is less difficult to get money to build than to maintain.** Departments deliver digital services without money for maintenance, and often do not even mention it in the request [@nao2022, p. 8].
- **The old system's money is the first to be cut**, sometimes in the middle of the budget cycle [@nao2022, p. 8].
- **Money changes emergency.** What had been approved in 2015 to transform applications was taken for the work of leaving the European Union [@nao2022, p. 8].
- **What is asked for is not what is received.** In 2021, the ministry obtained 58% of what it asked for. It was sufficient for part of the most serious risks, and insufficient for the broad transformation [@nao2022, p. 9].

The same report brings a practice worth copying. In 2022, a board with the leadership and the bodies linked to the ministry chose 109 projects, after six meetings, and began to treat them as a single portfolio, with permission to move money from those who could not spend it [@nao2022, p. 9]. And it brings a warning along with it. Of that year's 132.3 million pounds, 24 million had been spent by September [@nao2022, p. 9]. **Approving is not spending, and spending is not delivering.** They are three dates, and the dashboard needs all three.

A year earlier, the same body had written a recommendation for the whole government that deserves a frame: remove from the approval process the incentive to state with full confidence what is not yet known [@nao2021, p. 7].

## When the condition attached to the money redesigns the project
Another British case shows a risk that is less discussed. To pay farmers under new rules, valid from 2015, the ministry set up a programme. The body that released technology money imposed, as a condition for it, a change in the way of working: agile methods, smaller suppliers, cloud. They may have been good ideas. The team had no people with experience of them, could not hire any, and the support from those who imposed the condition was patchy. A detailed plan accepted by everyone, with dependencies, was also missing [@nao2021, p. 37].

In March 2015, with the legal deadline approaching, the online system was withdrawn, and people went back to paper and email [@nao2021, p. 37].

The lesson for Phase F is narrow: **a funding condition is a package**. It has a cost, takes time and asks for people. Whoever accepts the money with the condition and does not put it on the calendar has accepted work the plan does not show.

## Technology plans nobody follows
Since the 1980s, research has asked why systems plans stay in the drawer. Albert Lederer and Vijay Sethi heard 80 organisations. The two problems considered most serious were getting top management's commitment to carry out the plan and having to do a great deal of further analysis before starting. Their conclusion is hard on the genre itself: the methods may produce satisfactory plans in organisations with no means of following them [@lederer1988].

What helps? Petter Gottschalk received 471 replies from Norwegian organisations, of which 40% had a formal technology strategy, and tested ten characteristics of the document. Two were linked to execution: **saying who answers for it** and **saying how users take part** [@gottschalk1999]. Resources described, technology detailed and clarity of the text did not come out as significant.

Edward Hartono and colleagues, with 105 people experienced in planning, found something similar. Planning for execution during the plan heralds execution. And more analysis of the organisation's needs may **get in the way** [@hartono2003].

These are questionnaires, with the memory and the opinion of whoever answered, from decades other than ours. We read the abstracts. They do not prove cause. But they give an order of priority for the next version of your document: names before pages.

The Federal Court of Accounts asked the Brazilian question in 2025. It examined the technology master plans of seven bodies. It found needs poorly defined and poorly prioritised, generic plans for budget and people, purchases loosely tied to the plan and committees that did not follow intermediate results [@tcu2025]. It is the nine-line sheet, in negative.

Seven months later, another audit by the Court looked at 110 federal universities, institutes and teaching centres. It found 225 data centres of their own, separate purchases of the same products and a **lack of reliable information on what is spent on technology** [@tcu2026b]. The last finding comes before all the others. Whoever does not know how much they spend on maintenance cannot fill in the third line of the sheet, and asks for investment in the dark.

## A fund created to pay for modernisation
In 2017 the United States created a fund to replace the government's old systems. The design looks made for this lesson. The money comes out in instalments, conditional on milestones written into the agreement [@gao2019, p. 12]. The agency returns to the fund what it received, and may use the savings obtained to do so [@gao2019]. It is the third form in our table, with real rules.

The audit of July 2026 lets us look at the result after eight years. The fund invested 1.03 billion dollars in 68 projects. Twenty-four expected to save, in total, 1.06 billion. By June 2025, the savings achieved were 13.5 million, **a little over 1%** [@gao2026].

Before concluding that it failed, read the calendar. The projects that add up to 98% of the promised savings only expected them from 2027 [@gao2026]. The number is small **and** expected. What gives concern is another line. Of the six projects already finished that promised savings, two came close to the target and four did not. The reasons given include functions taken out of scope and a migration more expensive than planned [@gao2026]. Six is a tiny sample, and it is the one there is.

And 37 projects promised no savings at all. They were approved for other reasons, such as reducing security risk [@gao2026]. An honest plan can have packages like that. The mistake is to invent savings for them because the spreadsheet has a column.

## The multi-year envelope fails too
It would be comfortable to conclude that the annual budget is the villain and the multi-year one the solution. The evidence is less obliging.

**For.** Jeffrey Liebman and Neale Mahoney showed that the United States government spends in the last week of the year almost five times the average of the others, and that technology projects started in it receive worse ratings. The only department with permission to keep its technology surplus did not show that fall, although with few projects [@liebman2013, p. 1 to 4]. The case is in [aula:orcaproduto] and [aula:capex].

**Against.** Salvatore Schiavo-Campo assessed the fashion for medium-term expenditure frameworks in developing countries and chose a title with the image of villages that are only a facade. In most cases, he wrote, they produced showy and expensive structures without improving the budget. There were gains, such as looking beyond the urgent. The lack of local ownership and the effort demanded of small teams weighed more. His recommendation is to begin with the modest version, which only forecasts spending [@schiavocampo2009].

Both things fit in the same sentence. The longer period helps where there is **already** somebody who checks, prioritises and finishes. Where there is not, it increases the size of what goes unchecked. A five-year programme with a serious yearly review is better than five years of silence approved in one go.

## The money nobody knows when to expect
The research reactor under construction in Iperó, in the state of São Paulo, should cost about 3 billion reais and will produce material used in medical tests and treatments. The 2026 audit pointed to the insufficiency and the **lack of predictability** of the money as the main risk to its completion, with a possible increase in cost and delay of the benefit [@tcu2026, p. 91].

The case shows that unpredictability is a cost separate from the cut. Whoever knows in January that they will have 60% plans for 60%. Whoever finds out in October has paid nine months of a team for a plan of 100%.

In technology, the effect has been collected from those who do the work. In the American audit on deliveries every six months, used in [aula:fasee], all five departments named the same obstacle: funding insufficient or received later than needed [@gao2014].

## Five ways to spoil a funded plan
**The sum without a calendar.** "It is 2,700, and we have 2,700." That was the beginning at Águas de Serra Clara. Repair: one column per year, and the question "what is lost in December?".

**The equal cut for all.** Cutting 10% from each package keeps the peace and delays all five. Repair: the order of exit, agreed beforehand.

**The first instalment as bait.** You ask for 400 for a programme of 2,700, with the total in an appendix. Repair: the big number on the first line, with the maximum exposure next to it.

**The benefit without a surname.** "Efficiency gain: 600." Repair: the person who answers for it, and what they will stop doing or paying.

**The budget as proof of virtue.** Spending 100% by December is celebrated, and the surplus is punished the following year. Repair: praise in public the first department that returns money early, and do not cut it for that.

## Who pays for the chosen order
Putting early what yields most has a dark side. At Águas de Serra Clara, meter reading by phone yields 300 a year. Part of that is the salary of those who used to read and type. The service at the counter, where people who do not use an application go, yields 250, and a slice of it is an estimate of complaints avoided, more open to challenge in a tight meeting. If the budget falls, which of the two leaves?

The sheet does not decide that, and should not. It forces you to write. Three lines are a start: who receives each benefit, who loses work or service with each package, and who was not heard. A plan that yields more by taking from those who complain least is still somebody's choice, with a name.

## When not to make this plan
If there is a single package, with the money approved, agree a date, a person responsible and a way back. If nobody yet knows whether the idea works, a five-year plan is fiction with columns: ask for money to learn, a little and with a deadline, and use [aula:opcoes]. And if the obligation is legal and has a date, the order is given; the work is to find what may delay it most.

# agora
## The Águas de Serra Clara plan on one page
Fictional company, made-up numbers, in thousands of reais.

| Line | Content |
|---|---|
| Request | 2,700 over five years, with a ceiling of 900 a year. Maximum exposure: 1,570, in the fourth year, with running costs and coexistence already in |
| First approval | Years 1 and 2, packages A, B and D: 1,300. It closes in a place where we could stay |
| Second approval | Years 3 and 4 together, new billing: 1,200. Half a billing system serves nobody |
| Third approval | Year 5, retirement: 200. It goes into the minutes today, so as not to vanish |
| Benefit | 650 a year from the third; 1,250 from the fifth; 1,330 from the sixth |
| Who answers | B: Ivo and the field manager. C: Moacir. D: Rosa. E: Ivo |
| Running and coexistence | 200 a year when everything is ready; an extra 120 in years 3 to 5, with the old one alongside. Support contract with a clause for one more year |
| Reserve | 600, released by Célia, only for the billing |
| Order of exit | A cut of up to 300 in year 3 or 4: nothing leaves. Above that, the billing waits a whole year. D does not leave to save B |
| What we do not know | How much of D's benefit will appear; how many connections have a wrong record |

The "order of exit" line took the longest. The sentence about D cost an afternoon, and nobody will need to discuss it in a week of cuts.

## An afternoon to build yours
1. **20 min.** Write the packages with cost, duration and waits. No calendar yet.
2. **20 min.** Ask finance: what happens to the surplus in December? Who decides next year's budget, and in which month?
3. **30 min.** Put the packages in the boxes of each year. Mark in red each year that ends with half a delivery.
4. **20 min.** Add up spending and benefit per year and circle the deepest point.
5. **30 min.** Simulate three cuts: 10%, 30% and 50%, one year at a time. Write down the **package** that moves out of place.
6. **20 min.** Write names: benefit, reserve, order of exit.
7. **10 min.** Read the first line of the request aloud. Is the big number in it?

Invite somebody who will operate the new system. That is the person who knows line 3.

## Two minutes on your feet
Célia goes to the company's council. This is how she opens:

"I am asking for 2,700 over five years, with up to 900 a year. The worst moment is the fourth year: we will have put in 1,570 more than we have received. It will get worse before it gets better, and that is why I am telling you now. Today I ask for approval of 1,300, for three packages. If we stop after them, we keep a correct record, meter reading with a photo and better service, and the billing system is still old.

"I will be back in two years to ask for the new billing, whole, because half of it serves nobody. If there is a cut, we have already agreed among ourselves what waits. What we do not know is how much of the gain in service will appear. Rosa measures from March and brings the number, good or bad."

Notice what she does. The big number comes first. The debt appears without anybody asking. The doubt has an owner and a date. And the council receives a decision that belongs to it, without being pushed towards the others.

## Five questions for a plan somebody else brought
- In which year is the running balance deepest, and who accepted that number?
- If the programme stops at the end of this year, what is in use?
- How much do the projects under way need to receive next year, divided by what we usually release?
- Who pays for running it once the project is over?
- What leaves first?

## Exercises
::: exercicio 1. The total that fitted
X costs 300 and lasts one year. Y waits for X, costs 700 and lasts two years, 350 in each. The board offers 500 a year for two years, because the sum is 1,000. When does Y finish? Which smaller annual ceiling would give the same calendar?
:::

::: solucao
Year 1: X, 300, and 200 expire. Years 2 and 3: Y, 350 in each. Y finishes in the **third** year, outside the two on offer. With a ceiling of 350, the calendar is identical. The board can give less per year and one more year. Asking for 500 over two years was asking for more and receiving less.
:::

::: exercicio 2. Your portfolio's factor
Three projects need 12, 8 and 10 million to finish. The company releases 15 a year. The three promised dates are a year from now. Work out the factor and propose an order.
:::

::: solucao
The factor is $30/15 = 2$. Sharing in proportion, all three finish in two years. One at a time, from the smallest to the largest: 8 in $0.53$ of a year, 10 in $1.2$ and 12 in $2$. Two gain, and none loses.

Doing the smallest first minimises the sum of the waits when all three are worth the same. If the one of 12 yields far more, the order changes: it is the sum in [aula:wsjf]. It remains to check whether 15 million fit into a single project in one year. Often they do not.
:::

::: exercicio 3. Whole or in parts
A horizon of five years. **Whole:** 100 in year 1 and 100 in year 2; ready at the end of the second and yields 150 a year. **In parts:** 100 in year 1, yielding 60 a year from the second; 100 in year 2, yielding another 60 a year from the third. The chance of renewal at the end of the first year is $p$. When does the whole one win?
:::

::: solucao
Whole: $-100 + p\,(3 \times 150 - 100) = -100 + 350p$. In parts: $(4 \times 60 - 100) + p\,(3 \times 60 - 100) = 140 + 80p$. The whole one wins when $270p > 240$, that is, $p > 0.89$.

With absolute certainty, the whole one yields 250 against 220. You have to trust the renewal a good deal for that advantage of 30 to make up for the risk of ending with nothing.
:::

::: exercicio 4. A proof
Two plans have the same sum of $d_t = R_t - g_t$ over the horizon $H$. The partial sums of the first, year by year, are never smaller than those of the second. Prove that $V_1(p) \ge V_2(p)$ for every $p$ between 0 and 1.
:::

::: solucao
Let $S_t$ be the difference between the partial sums up to year $t$, first minus second. Then $S_t \ge 0$ and $S_H = 0$. The difference in year $t$ is $S_t - S_{t-1}$, with $S_0 = 0$. So

$$ V_1 - V_2 = \sum_{t=1}^{H} p^{\,t-1}(S_t - S_{t-1}) = \sum_{t=1}^{H-1} S_t\,(p^{\,t-1} - p^{\,t}) + S_H\,p^{\,H-1} $$

Each term of the sum has $S_t \ge 0$ and $p^{\,t-1} \ge p^{\,t}$. The last is zero. The difference is not negative.

Reading: between two plans with the same total, the one ahead in every year wins **whatever** the chance of renewal. Nobody needs to estimate $p$. When the curves cross, the estimate matters again.
:::

::: exercicio 5. The reserve for one and the reserve for ten
A programme has a 30% chance of a delay that costs 600. How much should be reserved? And if there are ten equal, independent programmes?
:::

::: solucao
One alone: either nothing, or 600. Reserving 180 solves neither future. Reserve 600, or write down what leaves if the delay comes.

Ten: the average is $10 \times 180 = 1{,}800$. The chance of more than five delays in ten is 4.7%. A shared reserve of 3,000 covers the other 95%, that is, 300 per programme, half of what each would need alone. The saving comes from pooling, and depends on independence. If all ten use the same supplier, they are late together, and the sum goes back to that of a single one.
:::

::: exercicio 6. The programme that crosses the turn of the year
A municipal department in Brazil wants to start a three-year technology programme in October. It has money in the current year for the first package. The term of office ends in December of the following year. What questions do you take to the accounting and legal teams before any date?
:::

::: solucao
Is the programme in the four-year plan, or is a law needed to include it? Is the package in this year's budget with a sufficient amount? Can the money be committed before 31 December, with a signed contract, or does the authorisation end there? How much will be paid in the last eight months of the term, and will there be cash for the instalments left over? Does the multi-year contract say what happens without credit?

And one architecture question: what is the smallest package that serves somebody by the end of the term? It has to be worthwhile for whoever arrives. The answer that proposes signing everything quickly "to be safe" creates the building the next administration will inherit.
:::

::: exercicio 7. The pinch moved
A cooperative asks for another 200 thousand a year to speed up three data packages. Today it spends 70% of its budget. All three packages depend on the same analyst, Joana, who spends half her time answering calls about the old system. What do you recommend?
:::

::: solucao
Money does not pinch: 30% is left over. Another 200 thousand would increase the surplus. The pinch is Joana's time, and half of it goes to the system the programme wants to retire.

One good answer changes the order: first, the smallest package that removes the largest source of calls. Another uses the surplus so that somebody else learns the old system with her, knowing that the first months will be slower. Both recognise that the plan depends on one person, and that this is a risk for her too: nobody should have to postpone a holiday because of a calendar. The weak answer approves the money and writes "hire" on the people line.
:::

## A qualifying question: the teaching hospital
**The case, fictional.** The Tucum Valley Hospital is public and serves 400 thousand people. The programme has five packages, in millions of reais: single patient record (P, 8, two years), appointments (G, 3, one year, waits for the first half of P), connected laboratory (L, 4, one year, waits for P), pharmacy (F, 5, one year, waits for P) and retirement of four systems (T, 2, one year, waits for all). The budget was 6 a year over the last three years, and actual spending was 4.5, 5.8 and 3.9.

**The data do not agree.** The board presents "22 million over four years, fits comfortably within 24". The pharmacy says its system loses support in 18 months. The supplier of the patient record offers 15% off for a five-year contract signed in December. Accounting warns that the money for year three depends on a fund that has not yet been renewed. The laboratory has been refurbished and has already bought the machines.

**The request.** In up to three pages: the calendar, the exposure, the approvals you ask for now, the order of exit and what you do **not** know.

::: solucao
There is more than one answer that can be defended.

**The sum nobody did.** The record is $4.5 + 5.8 + 3.9 = 14.2$ over three years, 4.7 a year, and not 6. At 4.7, the programme asks for five full years. "Fits comfortably" is false before any ordering.

**One answer.** P in years 1 and 2, approved whole, with G in the second, adding up to 7 that year, above the record: either G slips, or that year is requested in writing. F comes before L, because of the support. Support ends before P does, so the plan needs an extension or a bridge for the pharmacy, with a price.

**Another.** Separate F from the patient record, with a small package that links the two systems for a while, and deal with it first. You gain safety and pay for a temporary part.

**The discount.** 15% of 8 is 1.2 million. The five-year contract bets that the hospital will stay with that supplier, in a house that does not know whether it will have year three. The good answer asks what it costs to leave, and seeks the discount for two years.

**Marking, on seven points.** It uses actual spending, not the budget. It shows the deepest year. It approves P whole. It gives the pharmacy a destination within the 18 months. It treats the money for year three as uncertain, with an order of exit. It does not leave T without a date. It says who looks after patients if two systems stop in the same week. Serious failure: accepting the 24 and spreading the packages evenly.
:::

## Research that fits in one term
**Question.** In Brazilian federal bodies, is the portfolio factor of technology contracts related to delay?

**Method.** Choose 10 to 15 bodies with open contract data. For each, add up what the contracts in force ask for in the year and divide by the average paid in the three previous years. Compare with the median delay, measured by amendments to deadlines.

**Data.** Public portals for contracts and for budget execution.

**Threats to validity.** An amendment to a deadline may be a change of scope. A continuous service contract does not "finish" and has to be left out. Bodies with a high factor may have harder works. With 15 cases, the study describes and suggests; it does not prove. Publish the spreadsheet: the factor for each body would already be a contribution.

# lembrar
## What is firm and what is a bet
**Proved.** With a single pot of money, finishing one project at a time never leaves any of them later than sharing does. Between two plans with the same total, the one ahead in every year is worth more for any chance of renewal. These are proofs, within their assumptions.

**Measured.** Small public projects are abandoned in high proportion in Ghana and Brazil [@williams2017; @ferreira2020]. The portfolio of federal roads asked for 3.6 times the money available [@tcu2026, p. 74]. Money that expires concentrates spending in the last week and worsens the technology projects started in it, in the United States government [@liebman2013, p. 1 to 4]. Of six finished modernisation projects that had promised savings to the American fund, four did not reach them [@gao2026].

**Opinion gathered with method.** A named owner and the involvement of users go along with the plan being carried out [@gottschalk1999].

**A reasonable bet.** That these lessons from roads, schools and governments hold for architecture programmes in companies. The mechanism is the same: scarce money, yearly decisions and people who change. In this search we did not find a study that follows architecture migration plans from paper to the end and measures what funded them.

## What is still under discussion
**Approve whole or approve by proof?** The auditors' argument for full funding is transparency [@gao2001, p. 3]. The engineers' argument for instalments is learning. The two agree on a point the dispute hides: the instalment has to be a **stage that serves on its own**. The real conflict appears when the first useful stage is expensive. How do you honestly divide a foundation nobody notices?

**Does more analysis help?** Hartono and colleagues suggest that analysing needs too much may hinder execution [@hartono2003]. The Court of Accounts found plans with poorly defined needs [@tcu2025]. Both may be true: there is too little analysis of what decides, and too much of what decorates. A study counting how many pages of the plan were opened after approval would help.

**Does a long period protect or lull?** The envelope protects the work from senseless cuts. It also protects programmes that ought to end. It remains to be known what kind of yearly review separates one from the other. Research would compare programmes with the same period and different reviews, and would measure how many were ended by decision, and not for lack of money.

## What would make this lesson change its advice
- A study showing that programmes with a written order of exit are cut more than those that hide it, with no gain for the people served.
- Evidence that doing the hard part first raises the chance of renewal so much that yielding late is worthwhile.
- A change in the budget rules. Those cited here were read in December 2026; check the wording of the day.

## If you keep five sentences
1. The sum is not the plan. The plan is each year's column.
2. Finish before you start, and ask for the sums from whoever wants to start.
3. Approve stages that serve on their own; never half a stage.
4. A cut is measured by the package it moves out of place.
5. Write today, calmly, what leaves first.
