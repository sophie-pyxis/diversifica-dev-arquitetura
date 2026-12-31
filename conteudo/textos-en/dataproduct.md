# ideia
## Five definitions, and each protects a different person
Ask five specialists to define "data product". The answers do not contradict each other head-on. Each was written to relieve somebody's pain, and leaves out the neighbour's.

| Where it comes from | What a data product is | Whom it serves | What it forgets |
|---|---|---|---|
| The team behind a Norwegian public platform | A dataset plus its documentation [@vestues2022, p. 9] | Those who need to get started | Who answers when it fails |
| Dehghani, 2020 | The smallest piece that is published alone: program, data with its description and infrastructure, together [@dehghani2020] | Those who build | Whether anyone wants it |
| Hasan and Legner, 2023 | A managed artefact that meets a **recurring** need and packages data for consumption [@hasan2023; @blohm2024, p. 644] | Those who use it | How to switch it off |
| The business view, summed up by Blohm and others | Something with a value proposition, somebody to promote its use and, at times, a price [@blohm2024, p. 646] | Those who pay | Who is described in the data |
| An open standard for contracts | A file with schema, quality, price, team, roles and service level [@odcs2026] | The machine that checks | The conversation that decides |

The second row uses an expression from architecture, *quantum*, to say that a table without the program that rebuilds it does not walk alone. Anyone who has inherited a "finished" table whose program has vanished knows what is missing. The third brings the word that best separates a product from a favour: **recurring**. An analysis for Tuesday's meeting may be excellent and is not a product. The longer history of the idea, which goes back to the 1990s, is in [aula:podados].

::: definicao Data product, in this lesson
A set of data published for a need **that recurs**, with five things written down: **who answers** for it, **what it promises** and how that is measured, **what it is not for**, **what happens** when the promise fails and **how it ends**. If any of the five has no answer, what you have is a published table, and it is best to call it that.
:::

The third and the fifth are the rare ones. You will see numbers on that in "Predict".

## The label exists because the user cannot see the factory
Why write all this down? Economics has an explanation that serves better than "good practice". Whoever published the table of slots knows it fails on Mondays. Whoever uses it does not. One side has information the other lacks, and the side without it has to decide all the same.

Markets deal with this through labels, grades and badges, and there is a whole literature on when they work. David Dranove and Ginger Jin organised the research in a 2010 review. They start from a beautiful piece of reasoning and ask why it fails [@dranove2010]. It is worth redoing, because it says something surprising about your tables.

::: teorema If the label is free and truthful, silence tells everything
Suppose there are products of different quality levels, whose publishers know their own level and can show it at no cost and without lying. Users trust an unlabelled product according to the average quality of those without a label. Then, in equilibrium, only the worst level can stay silent.
:::

::: demonstracao
Suppose two or more levels go without a label. The trust they receive is their average. The best in the group is above that average and gains by showing what it is. It leaves the group. The average falls, and the second best is now above it. Repeat. The process stops only when a single level is left without a label, and it is the worst, because the one who leaves is always the best of the group.
:::

Read the conclusion with your catalogue in mind: **a table without a promise ought to be read as the worst table**. In real life nobody does that. And the defect lies in the assumptions, one by one.

| Assumption | In the organisation |
|---|---|
| Labelling is free | It costs hours of an owner who is already behind |
| The publisher knows the quality | Often they have never measured it |
| Lying is impossible | Nobody checks "updated daily" |
| The user notices the silence | People assume all is well |

Each row is a task for architecture. Make the label cheaper. Measure on the owner's behalf. Check from outside. And teach users to find the absence strange: a "no promise" strip on the page is worth more than ten memos.

## The product's place in the chain changes what it can promise
Neal Ford and others distinguish three kinds of product in a mesh: the one next to the source, the one that aggregates several sources and the one made to measure for a use [@ford2021, p. 391-392]. The classification was written for designing systems. Here it serves another purpose: predicting which promise fits each one. The reading is this lesson's.

| Kind | At Bem-te-vi | Promises well | Promises badly |
|---|---|---|---|
| **Next to the source** | Slots per day | Time, completeness, faithfulness to the system | That the data will answer any question |
| **Aggregate** | Occupancy of the network by week | A single definition, a total that adds up | A time better than its slowest source |
| **Made to measure** | List of last-minute slots for reception | Serving **this** decision | Staying the same when the decision changes |

Many a quarrel is born of demanding from one kind the promise of another. Renata cannot guarantee the occupancy of the network, because it depends on three clinics. And the list of last-minute slots, made for one use, has no reason to last ten years.

The middle kind deserves extra care. An aggregate joins the work of several owners and tends to be born with none. If nobody answers for it, the board decides with an orphan number. Give it a name **before** putting it on the dashboard.

## A table does not become a product by gaining columns
The temptation is to treat "product" as the top of a staircase that every table should climb. Most should not. The question that separates them is whether someone **from outside** makes repeated decisions with it.

```svg alt="Three bands. Internal step: only the team uses it, needs a comment. Published table: others look now and then, needs the no-promise notice. Product: outside decisions keep recurring, needs the five items" legenda="Read from bottom to top. Each band asks for a different kind of care, and none is a failure. The mistake is to promise with the care of the band below."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="62" y="10" width="276" height="82" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="36" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">product</text><text x="200" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">outside decisions keep recurring</text><text x="200" y="80" font-size="15" text-anchor="middle" fill="#a9b7c6">needs: the five items</text><rect x="38" y="100" width="324" height="82" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="126" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">published table</text><text x="200" y="149" font-size="15" text-anchor="middle" fill="#e6edf3">others look now and then</text><text x="200" y="170" font-size="15" text-anchor="middle" fill="#a9b7c6">needs: a “no promise” notice</text><rect x="14" y="190" width="372" height="82" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="200" y="216" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">internal step</text><text x="200" y="239" font-size="15" text-anchor="middle" fill="#e6edf3">only the team uses it</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">needs: a comment</text></svg>
```

The middle band is honest and little used. "Published without a promise: it may change or vanish without notice; if you decide anything with it, talk to us" takes up one line. It protects the owner and does something better: it invites the hidden consumer to introduce themselves.

## What belongs to the neighbouring lessons
| Question | Where it is |
|---|---|
| Which five items does a product need, and how are they proved? | This lesson |
| What work goes on the list, and how many consumers do you not know? | [aula:podados] |
| How do you change a column without breaking anyone? | [aula:sdcontrato] |
| Is it worth keeping, changing or retiring? | [aula:revisaodados] |
| Who authorises a new use? | [aula:donosdados3] |
| Which conditions does the organisation need? | [aula:mesh2] |

# imagine
## The yoghurt label also changes the people who make the yoghurt
**Where it is right.** Maker, ingredients, use-by date and phone number answer who, what, until when and whom to complain to. They are almost the lesson's five items. What the pot does not carry is "what it is not for", and the packaging of a medicine does.

**Where it misleads.** The pot leaves the factory and never changes again. The table of slots changes every day, and the label written in March may be lying in May without anyone having lied. A label on data has to be **measured again**, not only printed.

**What it hides.** We think of the label as information for the buyer. A meta-analysis of 60 studies of food labelling, by Shangguan and others, found an effect on both sides. People consumed 6.6% less energy on average. And manufacturers altered their recipes: 8.9% less sodium and 64.3% less artificial trans fat [@shangguan2019].

The last figure comes from three studies and the one for sodium from four. The other ingredients showed no clear change on the makers' side. Even so, it is a good clue for data: **the first effect of writing a promise is often on the person who writes it**. When she filled in "ready by 7 am on 95% of days", Renata discovered she had never counted the days.

# preveja
## "Whoever publishes, documents"
There is an enormous place to test this prediction. Hugging Face is a public repository of datasets for artificial intelligence, and offers a ready-made template for a card. Xinyu Yang, Weixin Liang and James Zou read everything that was there in March 2023: 24,065 datasets [@yang2024, p. 3].

Only 30.9% had a card with any content. Among the hundred most downloaded, 86.0% of the cards had every suggested section. Among the cards of datasets nobody downloaded, 7.9% [@yang2024, p. 3-4].

```svg alt="Bars. Complete cards among the hundred most downloaded: 86 per cent. Among those with no downloads: 7.9 per cent. Share of the text devoted to limits and cautions: 2.1 per cent" legenda="The first two bars count complete cards. The third measures something else: how much of the text of the best cards is about limits. Data from Yang, Liang and Zou, 2024."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="14" y="30" font-size="15" text-anchor="start" fill="#e6edf3">complete cards, top 100 downloads</text><rect x="14" y="40" width="300" height="26" rx="5" fill="#17202c"/><rect x="14" y="40" width="258" height="26" rx="5" fill="#34d399"/><text x="388" y="59" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">86.0%</text><text x="14" y="100" font-size="15" text-anchor="start" fill="#e6edf3">complete cards, no downloads</text><rect x="14" y="110" width="300" height="26" rx="5" fill="#17202c"/><rect x="14" y="110" width="23.7" height="26" rx="5" fill="#fb8b8b"/><text x="388" y="129" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">7.9%</text><text x="14" y="170" font-size="15" text-anchor="start" fill="#e6edf3">of the text is about limits</text><rect x="14" y="180" width="300" height="26" rx="5" fill="#17202c"/><rect x="14" y="180" width="6.3" height="26" rx="5" fill="#facc15"/><text x="388" y="199" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">2.1%</text></svg>
```

The quick reading is "documenting brings use". The study shows the two go together, not which pulls which. Perhaps the popular dataset gets a card because it receives too many questions. For your organisation, both directions give the same advice: start with the tables that already have people around them.

## "The limitations are written down somewhere"
In the hundred most downloaded cards, the part about cautions in use took up 2.1% of the text. Description and structure, together, almost 70% [@yang2024, p. 4]. When the section on limits did exist, though, it was a decent size, around 98 words [@yang2024, p. 5].

It is not ill will. Describing what you have is pleasant. Writing "do not use this to compare neighbourhoods" means admitting a defect with your own name underneath. Marco Rondina and others went finer still and checked, field by field, 100 popular datasets in four repositories. What they found is a portrait of what gets forgotten **after** publishing [@rondina2023, p. 8-9].

| Field | Present in |
|---|---|
| Previous uses of the data | 95% |
| Who maintains it | 84% |
| Contact of whoever answers for it | 30% |
| Uses that are **not** recommended | 2% |
| List of known errors | none |
| What happens to old versions | none |

These are public machine-learning datasets, not company tables. What is alarming is the choice: they were the **most popular** in each place. The gap between "who maintains it", 84%, and "how to talk to that person", 30%, is Ivo's morning ringing three extensions.

## "Eighteen out of twenty proves the product is bad"
The first pass was clear, and is still right: that month's promise was broken. Another question looks the same and is not. **Is Renata's process a 90% one, or a 95% one in an unlucky month?**

Suppose the table really is a 95% one, with each day independent of the others. The chance of a month with 18 good days or fewer is 26%. One month in four, with nothing having changed. Twenty days are enough to say whether the promise held that month. They are not enough to say what kind of product this is.

The difference changes what you do on Monday. The notice to the receptions goes out either way, because they lived through that month. The expensive overhaul waits for more days or a known cause. In the lesson's case there was one: the file did not arrive, and no alert went off. A cause found is worth more than statistics.

## "If the number improved, reception improved"
This one fails with competent people. Renata can reach 95% by changing the promised time, by taking holidays out of the count or by measuring in the most comfortable place. Each change has a defensible reason. All three together produce a green dashboard and a standing queue at 7.10 am. The next section shows three honest measurements of the **same** month that do not agree with one another.

# rodar
## The same month is worth 90%, 98% or 4.75 minutes
Go back to the 20 days at Bem-te-vi and add an invented piece of information: the three receptions see, between them, 120 people a day wanting to book. On day 3, with a 5-minute delay, 3 people went without an answer. On day 13, with 90 minutes, it was 45.

| Question | Sum | Result |
|---|---|---|
| On how many days did the promise hold? | $18/20$ | 90% |
| What share of the people were served with the slots on screen? | $(2{,}400 - 48)/2{,}400$ | 98% |
| What was the average delay? | $(5 + 90)/20$ | 4.75 min |

None of them lies. The middle one is the prettiest and the most dangerous. Diluting 45 people in 2,400 makes day 13 almost disappear. It is also the only one that knows the difference between the two bad days: for the count of days, 3 people and 45 weigh the same.

```svg alt="Three rulers for the same month. Days on time: 90 per cent, below the target of 95. People served: 98 per cent, above. Average delay: 4.75 minutes, with no target" legenda="The same 95% target fails one ruler and passes the other. Choosing the ruler after seeing the result is choosing the result."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="30" y="38" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">days on time</text><path d="M30 66H370" stroke="#3b4a5c" stroke-width="10" stroke-linecap="round"/><path d="M30 66H200" stroke="#fb8b8b" stroke-width="10" stroke-linecap="round"/><circle cx="200" cy="66" r="9" fill="#fb8b8b"/><text x="200" y="96" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">90%</text><text x="30" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">people served</text><path d="M30 150H370" stroke="#3b4a5c" stroke-width="10" stroke-linecap="round"/><path d="M30 150H336" stroke="#34d399" stroke-width="10" stroke-linecap="round"/><circle cx="336" cy="150" r="9" fill="#34d399"/><text x="336" y="180" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">98%</text><path d="M285 24V152" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="285" y="18" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">target 95%</text><text x="30" y="212" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">average delay</text><text x="370" y="212" font-size="17" text-anchor="end" fill="#6aaeff" font-weight="700">4.75 min</text><text x="30" y="236" font-size="15" text-anchor="start" fill="#a9b7c6">no target, and looks excellent</text></svg>
```

The choice has to come from the decision of whoever uses it. If reception **opens** at 7 am and improvises when the screen is empty, the unit is the day: one broken day spoils the shift. If the table fed an app open all day long, the unit would be the request. Write the unit into the promise, before the first month. And put the worst day beside it, because none of the three rulers shows it.

## Twenty minutes' warning is worth more than forty-five of repair
Renata has money for **one** improvement before next quarter. Return to day 13: 90 minutes without the screen, 45 people without an answer, one every two minutes. Compare three proposals, with invented numbers.

| Proposal | What changes on day 13 | People without an answer | Hours to do it |
|---|---|---|---|
| Faster repair | The delay falls from 90 to 45 minutes | 22 | 60 |
| Alert at 5.10 am, when the file does not arrive | Paulo starts earlier; the screen appears at 7.20 am | 10 | 12 |
| Notice to the receptions at 6.50 am, with the paper list already printed | The delay is still 90 minutes | about 5, while the list is on its way to the counter | 6 |

The third proposal does not improve the data at all. The percentage of days on time is still 90%. And it is the one that helps Ivo most, for a tenth of the cost of the first. It works because the table is not the end: the end is somebody booking an appointment.

That does not make the alert unnecessary; it costs little and stops day 13 happening again. What the sum teaches is the order. Ask first what the user can do **without** you. Then, how far ahead they need to know. Only then, how much arriving earlier is worth.

## How long it takes to know whom you are dealing with
The target asks for 95%. Imagine three products: an excellent one, with 99% good days; one on the edge, with 95%; and a weak one, with 90%. Each is judged over a window. The program works out the chance of each **meeting the target** in the window.

```python rodar
from math import ceil, comb


def meets(days, good):
    needs = ceil(days * 95 / 100)
    return sum(comb(days, k) * good**k * (1 - good) ** (days - k) for k in range(needs, days + 1))


print("window    needs   99%   95%   90%")
for days in (20, 60, 120, 250):
    chances = [meets(days, p) for p in (0.99, 0.95, 0.90)]
    text = "  ".join(f"{c:4.0%}" for c in chances)
    print(f"{days:6d}  {ceil(days * 95 / 100):7d}  {text}")
```

With 20 days, the weak product meets the target in 39% of months. Anyone looking at one month at a time will celebrate four or five times a year. With 60 days, a quarter, the chance falls to 14%. With 250, a working year, it is almost zero.

The middle column is uncomfortable. The product that is **exactly** 95% fails in some of the periods, over any window, and over a year it fails almost half the time. Promising 95% means working above 95%. If the operation delivers 95, promise 90 and say why.

| To decide | Window | Why |
|---|---|---|
| Whether to warn the users | The day itself | The person is in the queue now |
| Whether the promise held | The agreed month | It is what was written |
| Whether to change the process or the promise | 60 days, or a known cause | One month confuses bad luck with a defect |
| Whether to give or take away a badge | 60 to 120 days, measured from outside | Going back is expensive |

::: limite Independence is the most fragile assumption
The calculation assumes one bad day does not bring on another. In practice, a file supplier that breaks spoils three days in a row. Failures in blocks make the months more unequal: many perfect and a few dreadful. The short window becomes even less reliable. Look at the sequence of the days, not only at the total.
:::

## A 30-day window sees a third of those who use it each quarter
The section on the table nobody used showed an invisible quarterly report. You can say how invisible.

::: teorema The window sees its own fraction of the cycle
A consumer uses the product every $c$ days, and the day they started is any day, with equal chance. A window covering the last $w$ days contains at least one of their uses with probability $\min(1, w/c)$.
:::

::: demonstracao
Look back from today. The latest use happened $u$ days ago, and $u$ is drawn evenly between 0 and $c$. The window contains it when $u \le w$. If $w \ge c$, that always happens. If $w < c$, it happens in a fraction $w/c$ of cases.
:::

| Cycle of use | 30-day window | 100-day window | 400-day window |
|---|---|---|---|
| Weekly | 100% | 100% | 100% |
| Quarterly, 90 days | 33% | 100% | 100% |
| Yearly, 365 days | 8% | 27% | 100% |

If ten areas use the table once a quarter, the 30-day window finds three of them, on average. The seven missing ones are those closing the books, reporting and asking for funds.

```svg alt="Timeline of a year with four quarterly uses. A 30-day window falls between two uses and finds none. A 100-day window, starting earlier, finds one" legenda="The dots are the uses. Slide the short window with your eyes: in two thirds of positions it is empty, although the consumer never missed a quarter."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M20 100H380" stroke="#a9b7c6" stroke-width="3"/><rect x="246.849" y="62" width="29.589" height="76" rx="6" fill="#fb8b8b" fill-opacity=".25" stroke="#fb8b8b" stroke-width="2.5"/><path d="M177.808 154V162H276.438V154" stroke="#34d399" stroke-width="3" fill="none"/><circle cx="39.726" cy="100" r="9" fill="#facc15"/><circle cx="128.493" cy="100" r="9" fill="#facc15"/><circle cx="217.26" cy="100" r="9" fill="#facc15"/><circle cx="306.027" cy="100" r="9" fill="#facc15"/><text x="261.644" y="48" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">30 days: empty</text><text x="227.123" y="184" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100 days: finds one use</text><text x="84.1096" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">90 days</text><text x="20" y="128" font-size="15" text-anchor="start" fill="#a9b7c6">January</text><text x="380" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">December</text><text x="200" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">each dot is one use of the quarterly report</text></svg>
```

The first pass's rule, twice the cycle plus seven days, comes with a guarantee that can also be proved. Someone who skips **once** and is up to a week late stays silent for at most $2c + 7$ days, because the two uses on either side of the missing one are $2c$ apart. So the rule never casts doubt on anyone who missed only once. It does on those who missed twice. It is generous to the yearly report: 737 days. For long cycles, do not wait for the silence. Phone.

How to estimate the number of hidden consumers, with two lists, is in [aula:podados]. The two sums help each other: that one says **how many** are missing, and this one says **which** the window tends to lose.

# linhas
## A promise has six parts, and the missing one is where you quarrel
"Ready by 7 am on 95% of working days" looks complete. Read it like someone who wants to wriggle out of it.

| Part | In Renata's promise | The quarrel, if it is missing |
|---|---|---|
| **What** | The table of slots for the three clinics | "The one for the North clinic arrived" |
| **Ready means** | Visible on the reception screen | "It left our side at 6.58" |
| **How much** | On 95% of working days | "It is nearly always there" |
| **Over what window** | Per month, and also over the last 60 days | "We are fine for the year" |
| **Who measures** | A program at reception, not the loading one | "Our dashboard is green" |
| **What happens** | Notice to the receptions by 7.10 am, with a name | "Open a ticket" |

The second and the fifth mislead the most. Paulo's clock marks the time the program finished. Ivo's marks the time the screen showed it. Between the two there is a copy, a refresh and, at times, eleven minutes. **Measure at the user's door.** If you can only measure at the exit, write that into the promise and allow for the difference.

The open standard that served as a source in the first pass lists the properties a service level can have. Availability, error rate, frequency and latency are there. So are three that almost nobody promises: **time to detect**, **time to notify** and **time to repair** [@odcs2026]. For Ivo, the middle one is worth more than the arrival time. A late table with a notice at 6.50 am is a nuisance. The same late table in silence is a lost morning.

## The whole sheet fits on one page
::: exemplo Sheet for "slots per day", March version
**What it is for.** Booking appointments at reception, for the same day and the following ones.

**What it is not for.** Measuring the productivity of clinicians; adding up the whole network by month, because reopened slots count twice.

**Who answers.** Renata, from scheduling. In her absence, Wilson. Phone number at the top of the page.

**Promises.** On the screens of the three receptions by 7 am, on 95% of the month's working days. Measured at reception.

**What it depends on.** The rota file, which arrives at 5 am. If that fails, this promise fails.

**If it fails.** Notice by 7.10 am, with the expected time. Reception may book from the previous day's paper list, and nobody will be blamed for the rebookings.

**If it changes.** No column leaves with less than 90 days' notice.

**How it ends.** After a full cycle without use, or when the new diary shows the slots directly. Date, replacement and name in the notice.

**Who is in the data.** Clinicians, with names and times. No patients. Questions to the data protection officer.
:::

Three lines hardly ever appear. **What it is not for** spares Renata a meeting in August, when somebody on the board tries to compare clinicians with it. **What it depends on** stops anyone promising 99% on top of a file that arrives on 96% of days: a promise is no firmer than what holds it up, unless there is a plan B. And **if it fails** gives reception written permission. Front-line people are blamed for both mistakes, waiting and improvising.

The origin of the question "what should this not be used for" deserves a name. In 2018, Timnit Gebru and others proposed that every dataset come with a specification sheet, as electronic components do. The final version has questions on motivation, collection, uses and maintenance, and among those on maintenance is this one: will older versions remain available and, if not, how will users find out? [@gebru2021, p. 1-2 and 10]. Five years after the proposal, Rondina's count found no answer to it at all.

## Five consequences that exist without a fine
"A promise without a consequence is only a wish", said the first pass. Inside an organisation, the consequence is hardly ever money. That does not mean there is none. There are at least five, from the lightest to the heaviest.

1. **A signed notice.** Somebody puts their name to the message by an agreed time.
2. **Permission to improvise.** Users may work without the data that day, and the loss does not fall on them.
3. **Priority.** The cause goes ahead of new requests until the target is met again.
4. **A tag.** The page starts to show "below the promise" until a month closes well.
5. **Review of the promise.** After two months in a row, the promise changes in a meeting, with the users at the table.

The second is the cheapest and the fairest. The fifth is the one that goes missing: without it, the expired promise stays on the wall for years, and everyone learns that the paper is worth nothing. Working out how much error fits before new things stop is the error budget, in [aula:slo].

## The 6.50 am message, line by line
The failure notice is the part of the product people read most. It tends to be written standing up, in a hurry, by the person doing the repair. Write the template on a calm day.

::: exemplo Two notices for the same morning
**What gets sent.** "Please be advised that the slots system is experiencing instability. The team is working on it. Thank you for your understanding."

**What helps.** "The table of slots **will not be on screen at 7 am**. Expected: 8.30 am. Until then, use the paper list, which is in the reception printer. Slots from **last night onwards** may be taken: confirm by phone. Questions: Renata, extension 214. Next news at 7.45 am, even if nothing has changed."
:::

The second message has six pieces: what will be missing, until when, what to do instead, **where** the stand-in data is wrong, who answers and the time of the next news. The fourth is the one people forget. The paper list is from the day before, and anyone who does not know that will book two people into the same time.

The sixth piece calms people more than all the others. "Next news at 7.45 am" takes from Ivo the job of ringing, and from Renata the job of answering. Keep to the time even if the news is "nothing has changed".

## Whoever wants 99% needs to know what it costs
The director of one of the clinics asks: "for us, 99%, and at 6 am". Saying yes out of courtesy is making a promise with Paulo's weekend. Saying no without a number looks like ill will. The good answer is a table with prices, in hours.

| Level | Promise | What it requires | Cost per week, invented |
|---|---|---|---|
| Standard | 7 am, 95% | One person, an alert on the file | 4 hours |
| Reinforced | 7 am, 98% | A reserve source for the rota, a trained deputy | 9 hours |
| Critical | 6 am, 99% | Someone on duty at 5.30 am, a monthly failure rehearsal | 22 hours |

Now it is a different conversation. Does the clinic want the critical level? That is 18 hours a week more, and somebody takes them from somewhere. Often, with the price in view, the need turns out to be different: the clinic opens at 6.30 am only on Mondays. An arrangement for Mondays costs a tenth.

Beware of the **private** promise. If the director obtains 6 am by phone, with no record, there will be two promises for the same product, and only one on the page. When it fails, the clinic that has nobody's number will be the last to know.

## A sheet ages at three speeds
A perfect sheet in March may be wrong in September without anyone having touched it. The parts age at different rates, and a yearly review of everything is late for some and early for others.

| Part | What ages it | Who notices first | When to review |
|---|---|---|---|
| Who answers, phone number | Holidays, a change of post | Whoever rings and gets no reply | Every month, with a test call |
| Promise and measure | A new clinic, new hours | The users | Every quarter, with the history in hand |
| What it is not for | A new use nobody foresaw | Hardly anyone | Whenever a consumer appears |
| What it depends on | The source changes system | The program that fails | When the source gives notice, and once every six months |
| Who is in the data | A new column | Sometimes, the person themselves | Before each column |

The first row holds the cheapest test in this lesson. Ring the number on the sheet at 7.05 am on any Thursday. If nobody answers, you have found the defect on a good day.

## How big should a product be?
The consultancy that popularised the data mesh says it sees two mistakes in a row. One is making a product for each use, so that nobody reuses anything. The other is joining too much, and rebuilding the silo [@thoughtworks2026]. It gives no rule. This one is the lesson's, in three questions.

1. **Does the same person answer for all of it?** If slots and billing have different owners, they are two products, even if they live in the same table.
2. **Does the same promise suit everyone?** If reception needs 7 am and the board looks once a month, one product with two levels may do. If one use requires five years of history and the other only today, separate them.
3. **Does the same notice of change suit everyone?** Whoever can change in a week should not be tied to whoever needs six months.

Three times "yes", one product. Any "no" is a candidate for a cut. Notice that no question speaks of size in rows or columns. The product ends where the **responsibility** changes.

## The fire test: delete it and rebuild it
Dehghani includes the program and the infrastructure in the product, not only the data [@dehghani2020]. It sounds like a builder's detail. There is a test, cheap and slightly cruel, that shows why it matters to whoever makes the promise.

In a rehearsal environment, pretend the table has vanished. Ask **Wilson**, not Paulo, to rebuild it using only what is written down. Time it.

| What Wilson discovers | What the product was missing |
|---|---|
| The program is on Paulo's computer | The code is not part of the product |
| There is a manual step on Thursdays | Thursday's promise depends on one person |
| April's rota file was deleted at the source | The past cannot be rebuilt |
| Nobody knows why 14 rows are thrown away | A rule without an owner inside the program |

The third row changes the sheet. If the past cannot be rebuilt, the table is the **only copy** of something, and needs safekeeping of its own. Who answers for the copy is in [aula:papeldado]. The fourth is usually the most interesting: the 14 rows belong to a clinician who changed her name, and the program has been discarding them since January.

The first rehearsal goes badly almost everywhere. Arrange the second for three months later, and put the time on the sheet: "if it vanishes, it is back in four hours". It is a promise nobody asks for, until they need it.

## The Brazilian statistics office already treated statistics as a product, with a rule for the day of failure
There is a Brazilian text that does almost everything this lesson asks, and does not use the word product. It is the Code of Good Practice for the Statistics of IBGE, the national statistics office, in its 2021 edition. Read some of its rules through Ivo's eyes.

| What the code says | Page | The equivalent for an internal table |
|---|---|---|
| The release calendar is announced in advance; a change of date is notified and justified | [@ibge2021, p. 33] | The promise is public, with a time |
| Each statistic has a day **and an hour**; if it will not come out, notice is given beforehand, with the reason and a **new date** | [@ibge2021, p. 58] | The 6.50 am notice, not silence |
| A missed date counts as a **release error**, next to a wrong number | [@ibge2021, p. 34] | Lateness goes on the same list as defects |
| An error is corrected and published as soon as possible | [@ibge2021, p. 34] | The list of known errors |
| A scheduled revision is **not** an error | [@ibge2021, p. 34] | Saying beforehand that yesterday's number may change |
| An important change of method is announced in advance | [@ibge2021, p. 35] | The 90 days' notice |

The third row is the hardest and the most useful. For the office, promising a date and missing it belongs to the same family as publishing a wrong value. In many organisations, lateness is "an operations thing" and error is "a serious thing". For the person at reception, both produce the same useless screen.

The fifth row avoids a confusion. A statistic that changes because new replies arrived is working as intended. One that changes because somebody made a mistake needs another kind of notice. If your table corrects the past, separate the two cases, or users will distrust them all.

The code is a statement of what the office obliges itself to do. I did not read in it how often each rule has been kept.

## The end has two dates, and the first hurts less
The open standard has two neighbouring properties: **end of support** and **end of life** [@odcs2026]. The difference settles many a quarrel.

At the end of support, the table is still there, and nobody repairs it any more. At the end of life, it disappears. Between one date and the other there is a period in which latecomers can still read, at their own risk. For the old table of slots, the first pass's plan becomes this:

| Date | What happens | What users can expect |
|---|---|---|
| 1 March 2027 | Notice, with a replacement and a name | Everything the same |
| 30 April | End of support | They can read, with no promise of time or repair |
| 30 May | End of life | The table stops answering, with a message saying where to go |

From 1 March to 30 April is 60 days; to 30 May, 90, as in the solution's sum. The message in place of the data costs an hour and saves a week: the forgotten report breaks **loudly**, saying what to do. The worst ending is the table that stays up and stops being refreshed. It answers, looking healthy, with May's number in November. The full stages of a retirement, with a way back from each, are in [aula:revisaodados].

# quebre
## The badge that fell: the United Kingdom's employment survey
If there is one data product a whole country trusts, it is the unemployment rate. In the United Kingdom it comes from a household survey that has existed since the 1970s, run by the statistics office, the ONS. The central bank uses it to think about interest rates. Another body, the regulator of statistics, gives or takes away from each publication a badge: **accredited** official statistics [@osr2024blog].

The survey depends on people agreeing to reply. Each year, fewer did. In 2020 the regulator had already written that the response rate was steadily falling, and asked for action. The pandemic made things worse, and in July 2023 a temporary boost to the sample ended [@osr2024blog]. In the July to September quarter, the survey had about 44 thousand responses, against 84 thousand at the end of 2019 [@ons2026lfs].

What followed is a lesson in how a promise ends.

```svg alt="Timeline. 2020: warning about falling responses. October 2023: publication suspended. November 2023: loses the badge. February 2024: returns, labelled in development. June 2025: a ministry asks to lose its own badge. August 2026: suspension becomes cancellation" legenda="Follow it from top to bottom. Three years passed between the warning and the suspension. The label changed before the data improved, and stayed changed afterwards."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M106 28V288" stroke="#3b4a5c" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M106 28V288"/></circle><circle cx="106" cy="28" r="9" fill="#facc15"/><text x="88" y="33" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2020</text><text x="126" y="33" font-size="15" text-anchor="start" fill="#e6edf3">warning: fewer people reply</text><circle cx="106" cy="80" r="9" fill="#fb8b8b"/><text x="88" y="85" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">Oct 2023</text><text x="126" y="85" font-size="15" text-anchor="start" fill="#e6edf3">publication suspended</text><circle cx="106" cy="132" r="9" fill="#fb8b8b"/><text x="88" y="137" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">Nov 2023</text><text x="126" y="137" font-size="15" text-anchor="start" fill="#e6edf3">the badge goes</text><circle cx="106" cy="184" r="9" fill="#6aaeff"/><text x="88" y="189" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">Feb 2024</text><text x="126" y="189" font-size="15" text-anchor="start" fill="#e6edf3">back, “in development”</text><circle cx="106" cy="236" r="9" fill="#c084fc"/><text x="88" y="241" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">Jun 2025</text><text x="126" y="241" font-size="15" text-anchor="start" fill="#e6edf3">a ministry drops its own badge</text><circle cx="106" cy="288" r="9" fill="#a9b7c6"/><text x="88" y="293" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">Aug 2026</text><text x="126" y="293" font-size="15" text-anchor="start" fill="#e6edf3">suspended becomes cancelled</text></svg>
```

In October 2023, the office **stopped publishing**. In November, the badge went. In February 2024, the numbers came back under another label, that of statistics in development, with advice to use other sources as well [@osr2024blog; @osr2024revisao, p. 2 and 4].

Three details are worth more than the chronology.

**A vague warning is no use.** When it reviewed the return, the regulator complained about the words. Saying the numbers had "volatility" and asking for "caution" did not give users enough information to use them well. It asked the office to point to **where** the uncertainty was [@osr2024revisao, p. 4-5]. Reread your latest failure message and look for "instability".

**Those who depend on it have to move too.** One ministry published estimates of employment in the digital sector made with a survey linked to this one. In June 2025, its chief statistician wrote to the regulator asking for the badge to be taken off the ministry's **own** publication, and said she would cut the breakdowns with small samples [@dsit2025]. Notice the gesture. Nobody forced her that day. Her promise stood on top of another that had given way.

**Recovering the data does not bring back the badge.** With more interviewers and incentives, the survey was back to 81 thousand responses between April and June 2026 [@ons2026lfs]. In August, the office decided not to ask for the badge again and to save the effort for the new survey that will replace it [@ons2026carta]. The regulator changed "suspended" to "cancelled" and made a point of saying the change was not a judgement on quality [@osr2026]. It is a mature and uncomfortable choice: a good product, in use, on its way to retirement, without the medal.

::: limite What this reading does not reach
I read letters, reviews and notes from the two institutions, not what the people inside were thinking. The reading "do as they do" has limits: few internal tables deserve a regulator. What travels is the separation between **who makes it** and **who gives the badge**, and the courage to stop publishing.
:::

## The grade on the restaurant door, and a sixteen-year argument
Do labels work? For a long time, economists' favourite answer came from Los Angeles. In 1998, the county began to require restaurants to show a hygiene grade in the window. Ginger Jin and Phillip Leslie concluded that scores improved, that people began to choose by the grade and that hospitalisations for foodborne illness fell [@jin2003].

In 2019, Daniel Ho, Zoe Ashwood and Cassandra Handan-Nader redid the work with more data. The fall in hospitalisations did not hold up. The largest salmonella outbreak in the state's history had hit the region **before** the grades, and anything looks like an improvement after an outbreak. Worse: neighbouring counties, which had changed nothing, showed the same "effect" [@ho2019].

The authors of the first study replied in the same journal. They kept their conclusion, with a large concession: the fall is strong against the rest of the state and is not significant against the southern neighbours [@jin2019]. Of the three texts, I read the abstracts.

Two lessons for your next presentation. **A number improves by itself after a dreadful month.** If you launch the label right after day 13, April will be better than March with or without a label. Compare it with a product where nothing changed. And **the argument for labelling does not need the prettiest result**. What is left standing is modest: those who are seen tidy up a little.

## Forty-three open data plans, from zero to 100%
In Brazil, each federal body publishes a plan saying what data it will open and when. It is a public promise, with a list and a deadline. Marcela da Silva, in a master's dissertation at the University of Brasília, started from the official monitoring dashboard and listed 43 institutions of the indirect administration, with the share of the plan each had fulfilled [@silva2020, p. 37-38].

Sixteen were at 100%. Six were at zero. Those six had an approved, published plan. **The document existed at both extremes.** The dissertation looked for what separated the cases and highlighted organisational arrangements, such as the involvement of those taking part and a formal channel of communication, and skills with educational support [@silva2020, p. 92-93]. It is a comparison of a few cases, with questionnaire replies, and does not prove cause.

The dashboard measures fulfilment of the plan. It does not say whether anyone used the data. A body at 100% may have opened ten datasets nobody asked for, and another, at 40%, the only one that mattered. Swap "plan" for "catalogue" and the sentence fits your organisation.

## Two "active passengers" and a golden badge
Rota Serena, a fictional coach company, launched a data catalogue in May with a golden star: "reference product". Domitila, principal architect, is the one who awards it. In June this arrived, from Rutênio, the vice-president:

"Domitila, we have two numbers for active passengers. Commercial says 412 thousand, Loyalty says 268 thousand. I need **one** for Friday's investor presentation. Give the star to the right one. Thanks."

She opened the two sheets.

| | Commercial, from Clóvis | Loyalty, from Eulália |
|---|---|---|
| Active means | Bought in the last 12 months | Travelled or opened the app in the last 6 |
| Sheet | Three lines | Impeccable, with examples |
| Promise measured? | 19 of 20 days, by the team itself | Not measured; "usually late on Mondays" |
| The area's bonus | Tied to the number going up | Tied to the number going up |

Both numbers were right. They answered different questions, and how to handle similar questions is in [aula:conflitonumero]. What Rutênio was asking for was something else. A star awarded on Wednesday would decide, on Friday, which area had grown.

There was a detail that only Domitila knew the others knew. The year before, it was Eulália who had defended the catalogue's budget before the board. Without her, there would be no star.

**What each was defending.** Rutênio had a decent reason: he had once been embarrassed in front of an investor who added two slides together. Clóvis thought Loyalty's definition was "an app thing", and half his passengers buy at the counter, in cash. Eulália thought Clóvis's was inflated: someone who bought one ticket in August is not an active customer in June. And both were right to distrust a badge that had appeared a month earlier, with a rule that fitted in one sentence.

**What research offers.** Dranove and Jin's review sets apart a question for certifiers: does the intermediary report without bias? [@dranove2010]. The British case shows an arrangement that helps, because the publisher chooses the modest label and another institution awards the high one. On the other side, Dehghani wrote that certifying "golden" datasets at a centre stops making sense in the mesh: each area guarantees the quality of what it publishes, measured by a common standard [@dehghani2020]. Domitila liked the idea. But the two areas, measuring themselves and earning bonuses on the result, were already doing exactly that.

She thought of three answers. Give the star to Clóvis, the only one who measured: defensible, and Rutênio would have his slide. Give both, with different names: kind, and the star would become decoration. Refuse because it is "not an architecture matter": safe, and on Friday somebody would choose worse.

What she sent, on Wednesday night, copied to both:

"Rutênio, the star goes to neither of them this week. It will come to say one thing only: *this product's promise was measured for 60 days by someone outside the area*. Today nobody meets that, nor had I written it. The mistake was mine, in launching a star without a criterion.

For Friday, I suggest both lines, with names: *412 thousand bought in the last year; 268 thousand travelled or used the app in the last six months*. An investor will understand. If only one fits, the choice is yours, and I ask that the definition go with it, on the slide.

I should also say that Eulália supported the catalogue's budget last year. That is why the measuring will be done by the operations team, not by mine."

Friday was not good. Rutênio used only the 412 thousand, without the definition, and remarked in front of others that he had asked for an answer and been given a thesis. Eulália rang: "I defended you when nobody wanted to pay for this". Domitila had no good reply. She said she knew, that she was grateful, and that this was the reason for the last sentence. They went months without having lunch together.

In August, with 60 days measured by operations, Clóvis's product made 56 out of 60, 93%, below what it promised. Nobody won the star. Clóvis repaired a load and won it in October. Eulália lowered her promise to "Tuesday, 8 am", which she can keep, and wrote on the sheet: "do not use this to compare with sales". It is the most read sentence in the catalogue.

::: exercicio A badge with a name and a rule
Someone with more power than you asks you to declare one of two pieces of data "official". Write: (a) the single sentence your badge states, and what it does **not** state; (b) who measures, who awards and who can ask for it to be withdrawn; (c) the reply to that person, with something they can use within their deadline; (d) an interest of yours in the matter and how you declare it.
:::

::: solucao
(a) "This product kept its written promise for 60 days, measured at the user's end. The badge does not say the definition is the best one, nor that it suits your use." (b) Operations measures; a group of three areas awards it, in writing; anyone can ask for its withdrawal, including the owner. (c) "By Friday you have both numbers with one line of definition each. The badge can only come in August." (d) "One of the areas funded my project. So I do not measure and I do not vote."

**Marking, from 0 to 5.** The badge states one verifiable thing and says what it does not state (1). Separates who makes, who measures and who awards (1). Delivers something useful in time, instead of only refusing (1). Declares the interest before anyone points it out (1). Provides for withdrawal, with who asks for it and what happens next (1).
:::

**One step up.** A principal recognises that she launched a symbol before the rule, and that a symbol without a rule becomes currency in the hands of whoever is in a hurry. The reading for the board is more serious. Rutênio was paying bonuses to two areas for the growth of two numbers he himself mixed up, and asked a third person to settle it with a star. No catalogue repairs that design. As long as raising the number earns money for whoever defines it, the argument over the definition will always be about money, dressed up as rigour.

## Who loses when data gets a label
**Those who do not fit the standard level.** The small clinic, which opens before the others, discovers that the promise was made for the average. Ask who uses it at a different time before you fix yours.

**The owner, when the role comes without hours.** She now has her name at the top of the page and the phone ringing at 7.05 am. The price stated in the decision, half a day a week, has to come off somebody's list.

**Those who are in the data.** The lesson's sheet reminds us that the slots carry clinicians' names. A well-made product is quicker to find and to join with others. A person's data may become more exposed precisely because it got better. What to do about that is in [aula:lgpd] and [aula:anonimo].

**Data with no customer asking for it.** The fault log of an old piece of equipment does not have three receptions on the phone. It may be what prevents an accident. Not everything that matters has a noisy consumer.

## When not to do it
- **The use is a one-off.** Deliver the analysis, with a date, and do not create maintenance.
- **Only your team uses it.** A comment in the program will do.
- **Nobody can answer at 7 am.** Publish it "with no guaranteed time", in large letters. A promise that depends on one person without a deputy is a debt against their sleep.
- **The definition is still being fought over.** Labelling now freezes one side. Give the two things different names and wait.
- **The label is for the audit.** If the sheet exists to be shown once a year, it will lie in the other eleven months.

# agora
## Two weeks to the first real sheet
Start with **one** table, the one that would be missed most tomorrow at 7 am. The times are the lesson's suggestion.

1. **Day 1, one hour.** Write the five items from memory: who answers, what it promises, what it is not for, what happens on failure, how it ends. Leave blank whatever you do not know. The blanks are the day's result.
2. **Day 2, with the users.** Ask two people: "by what time does this need to be there, and what do you do when it is not?" Do not show them your answer beforehand.
3. **Days 3 to 12, by hand.** Note the time the table appears **on their screen**. Ten lines on a sheet of paper.
4. **Day 13, the promise.** Set the target one step below what you measured. Ten days say little: write "provisional, until June".
5. **Day 14, publish.** The sheet goes where the table is, not into a document nobody opens. Send the users a three-line notice, with the phone number.

Step 3 is tedious on purpose. A program would do it better, and would take two weeks to exist. Whoever notes ten mornings finds things the program would not see, such as the person who turns the screen on at 6.40 am and refreshes until it appears.

## Exercises, from the sheet to the opinion
::: exercicio 1. Table, publication or product?
Classify each and say what is missing: (a) a spreadsheet finance sends to four areas on the 5th of every month, with no agreed time; (b) an intermediate table that only the next program reads; (c) the analysis of an accident, requested by the board; (d) a dashboard with an owner, a target of 99% and no access in the last two years.
:::

::: solucao
(a) A product that does not know it is one: the need recurs, and there are outside decisions. Everything that protects those who wait is missing. (b) An internal step. A comment will do. (c) A one-off delivery. It deserves a date and care, not maintenance. (d) It has a sheet and no need. Before retiring it, look at the cycle: two years exceed any common cycle, and a legal obligation may have a five-year one. Ask.

Anyone who called (d) an exemplary product was looking at the sheet. Look at the decision.
:::

::: exercicio 2. The six parts
"Stock data updated in real time, with 99.9% availability." Point out what is missing using the six parts, and rewrite the promise for a shop that orders from its supplier at 2 pm.
:::

::: solucao
It does not say what "updated" means or where you see it; "real time" has no number; 99.9% of what, over what window; who measures; what happens on failure.

One version: "Each shop's stock, on the ordering screen, reflects sales up to 1.30 pm, on 97% of the days in a quarter. The shop measures. If it is not there by 1.45 pm, the shop is notified and may use the morning count; any excess ordered that day does not count against it." The number got smaller, and the promise got stronger. The shop did not need real time. It needed 1.30 pm.
:::

::: exercicio 3. Bad luck or a defect?
A product promises 90% and made 16 out of 20 days. (a) If it really is a 90% product, what is the chance of a month with 16 or fewer? (b) The following month it made 15 out of 20. What now? (c) A colleague says: "two bad months, the process got worse". Which competing explanation would you check first?
:::

::: solucao
(a) It is the sum of the chances from 0 to 16 out of 20, with 0.9 per day: about 13%. It happens in one month in eight. (b) The chance of 15 or fewer is about 4%. Taking the two months together, it was 31 out of 40, and the chance of 31 or fewer out of 40 is close to 1.5%. Pure bad luck has become hard to defend.

(c) Failures in blocks. If the nine failures came from one and the same change of supplier, they are **one** event, not nine, and the sum above does not hold. Look at the dates. Check too whether the measurement changed, because measuring on the screen instead of at the exit brings the rate down without anything having got worse.
:::

::: exercicio 4. The right window
A table has three known uses: daily, monthly and the yearly return, with a 365-day cycle. (a) Which window guarantees seeing all three? (b) You only keep 90 days of logs. What is the chance of the yearly return appearing? (c) Show that, with $n$ independent yearly consumers, the chance of the 90-day window missing **all** of them is $(1 - 90/365)^n$, and work it out for $n = 5$. What do you do with that?
:::

::: solucao
(a) 365 days. (b) $90/365 \approx 25\%$. (c) Each escapes with probability $1 - 90/365$. Being independent, the chances multiply. For five, $0.753^5 \approx 24\%$. In almost one case in four, the log would say nobody uses it yearly, with five people using it.

What to do: ask instead of waiting, and have each consumer register their cycle, as in the first pass. If yearly consumers cluster in April, independence falls apart: you see either all of them or none.
:::

::: exercicio 5. Prove it or knock it down
"If all my sources keep 95%, my product keeps at least 95%." Take the case where it depends on two sources on the same day and has no plan B.
:::

::: solucao
False. The product is good only when both are. If $A$ and $B$ are the bad days of each source, at 5% each, the product fails on $A \cup B$. The chance of $A \cup B$ lies between 5%, when the failures fall on the same days, and 10%, when they never coincide. So the product keeps its promise on between 90% and 95% of days, **before** counting its own failures. In the best of worlds, it ties with the source.

Three ways out: promise less; have a second origin for one of them; or publish without the late source, with the absence marked. The third changes the promise, and has to be on the sheet.
:::

## A qualifying case: the blood centre's stock
::: exercicio 6. Who receives blood at 6 am
A fictional blood centre publishes the **stock by blood type**, used by hospitals in the region. The promise: refreshed every hour, in 95% of hours. Facts, all invented:

1. In the last quarter, 96.2% of hours were met.
2. Failures cluster between 5 am and 7 am, when the source system runs its routine. It is when hospitals plan the day's operations.
3. The largest hospital asked for 99.9% and offered to pay for it. The other eleven were not consulted.
4. A small hospital, 200 km away, has not appeared in the log for 50 days. It checks by phone when the internet goes down.
5. The sheet does not say "what it is not for". A newspaper used the numbers to compare towns and concluded that one of them "gives less". The low stock came from a transfer between units.
6. The old version is still up, not refreshed since February. It gets 40 queries a month.
7. The owner is Marlene, a nurse, with no deputy. She answers from home on Sundays.

Write an opinion of up to two pages: what the 96.2% says; what to do this week; what to answer the large hospital; the new promise, with its six parts; and what you would measure in 90 days.
:::

::: solucao A defensible answer, with comments
**The 96.2%.** The promise was kept, and the product fails at the hour that matters. If a quarter has 90 days, that is 2,160 hours, and 3.8% is about 82 bad hours. The hours from 5 am to 7 am number 180. If almost all the failures fall there, in close to 45% of those hours the hospital plans in the dark. The measurement treated 3 in the afternoon and 6 in the morning as equals.

**This week.** *First*, take the old version down, or replace the data with a message. Forty queries a month are reading February's stock. It is the gravest risk on the list, and the cheapest to settle. *Second*, show the time of the latest data on screen, in large letters. *Third*, a phone line from 5 am to 7 am that is **not** Marlene's.

**Marlene.** One person alone, on Sundays, is a defect of the product. A deputy and hours, before any new target.

**The large hospital.** Its need is probably the one at 6 am, and it is the same for the other eleven. Taking money for a private level creates a queue for those who pay, in a health service. The answer: "the repair from 5 am to 7 am will be for everyone. If you wish to finance it, the agreement is public and so is the benefit". Take it to the legal team and to management before replying.

**The small hospital.** Fifty days of silence do not mean disuse. It uses the service when the internet goes down, which is when it needs it most. The phone is part of the product: write it on the sheet.

**The new promise.** "The stock by type, on the screens of the twelve hospitals and by phone, at most 60 minutes old at 6 am, on 97% of the days in a quarter. Measured by two hospitals, one large and one small. If it is not there by 5.45 am, we ring all twelve with the latest count." And: "not suitable for comparing donation between towns, because stock changes with transfers".

**In 90 days.** Days with good data at 6 am; calls made when it failed; Sundays on which Marlene had no phone; and one case told by a hospital.

**Another answer that stands up:** move the source system's routine to 2 am, before touching the promise. If that is possible, it settles the cause and makes much of the rest unnecessary. The old version and the person working alone still have to be dealt with.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Measurement | Celebrates 96.2% | Notices 5 am to 7 am | Redoes the sum at the hour that matters |
| Risk | Treats everything alike | Sees the old version | Settles the old version first, and says why |
| Fairness | Sells the high level | Refuses | Links the request to everyone's problem |
| Silence | Cuts off the small hospital | Asks | Puts the phone inside the product |
| People | Does not mention Marlene | Asks for a deputy | Makes that a condition for the target |
| Limit | Ignores the newspaper | Writes what it is not for | Explains why the stock misleads |

## A small study that fits in a term
**Question.** Does writing "what it is not for" reduce wrong uses, or only reduce uses?

**Method.** Between 20 and 30 published tables, with similar sheets. By lot, half receive a clear line of uses that are not recommended. Sixteen weeks.

**Data.** New consumers per table; questions received by the owner; and, in short interviews with ten consumers from each group, which decision they made. Two people, unaware of the group, classify each decision as suitable or not.

**Analysis.** The difference between groups, with an interval that respects tables as the unit. The plan is published beforehand.

**Threats.** Whoever writes the limit also starts looking after the table better. Consumers read sheets from both groups. And a wrong use may not be confessed: ask about the decision, not about the mistake.

**Ethics.** If a table without the line is being used in a dangerous way, give warning at once and take it out of the study.

# lembrar
## What is firm and what is a bet
| Statement | Status |
|---|---|
| With a free and truthful label, only the worst stays silent | Proved here; the assumptions hardly ever hold |
| A month of 20 days confuses bad luck with a defect | Calculated, assuming independent days |
| A window of $w$ days sees the fraction $w/c$ of those with cycle $c$ | Proved here |
| Limits and old versions are what gets documented least | Measured in public repositories [@yang2024; @rondina2023] |
| Labelling food changed buyers a little and, for two ingredients, makers | Meta-analysis of 60 studies [@shangguan2019] |
| Hygiene grades reduced hospitalisations | Contested [@ho2019; @jin2019] |
| Treating data as a product improves decisions | I found no measurement, in this search |

The last row is the promise of the whole idea. Hasan, Finkel and Legner show a tool for designing products and its use in a large software company [@hasan2025], which proves it can be used, not how much is gained.

**How far I read.** Six works in this lesson were read only in the abstract: Dranove and Jin, Jin and Leslie (two), Ho and others, and the two pieces by Legner's group on data products, from 2023 and 2025. Their university's repository did not respond on the day of reading. The 2023 definition was taken from the paper by Blohm and others, of which Legner is a co-author.

## Debates that go on
::: debate Does a central badge have a place?
**No**, in the original proposal for the mesh: certifying datasets at a centre is no longer relevant, because each area guarantees what it publishes within a common standard [@dehghani2020].

**Yes**, in the British arrangement: whoever produces does not award themselves the highest badge, and losing it is a public signal [@osr2024blog].

**This lesson's position.** The two are using one word for different things. The **promise** belongs to the area. The **checking** of a few products, those where the error falls on somebody who is not in the room, needs people from outside. If the star covers a hundred tables, it no longer checks any of them.
:::

::: debate Is "product" a good word?
**For.** It brought the customer, the promise and the ending into the room. **Against.** It also brings the wish to grow, and a healthy data product sometimes shrinks: fewer columns, fewer copies, fewer people with access. The person described in the data is not a customer, and the word has no place for them, as [aula:podados] shows.

Use the word with those who need to understand that there is a commitment. Switch to "service" when you notice somebody counting published products as if they were victories.
:::

## Open questions
::: aberto Do users read the sheet?
**Why it is open.** The studies I read measure whether the sheet **exists**, not whether it changes a decision. **How to investigate.** Give the same task to two groups, with and without the sheet, on a table with a hidden limit, and count who chooses wrongly. **Threat.** In a study, people read more attentively than at 7 in the morning. **What would change this lesson.** If nobody reads it, the effort should go into checks that block the wrong use, not into text.
:::

::: aberto What promise do you make to a program that reads by itself?
**Why it is open.** An automatic assistant queries the table at 3 am, does not phone and does not find anything odd. The 2026 stocktaking by Thoughtworks already speaks of products meant for people and for agents [@thoughtworks2026], without saying what changes in the promise. **How to investigate.** Compare the errors that reach the end when the failure is announced by message, by a field in the data or by a refusal to answer. **Threat.** The programs change version during the study. **This lesson's hypothesis.** For them, an explicit refusal is worth more than any notice.
:::

::: aberto When does losing the badge help?
**Why it is open.** The British case shows withdrawal as a signal, and does not measure what it did to users. **How to investigate.** Follow reports that cited the statistic, before and after, and see whether they changed source, added caveats or carried on the same. **Threat.** The data also got worse in the same period. **What would change this lesson.** If nothing changes in use, the label speaks only to specialists.
:::

## What would make this lesson change its advice
- An experiment in which the sheet changed neither those who write it nor those who read it.
- Automatic checking so good that the promise could be calculated rather than written.
- Evidence that sheets drive away the legitimate consumer more than they drive away the wrong use.

## For Monday
1. Which table would be missed tomorrow at 7 am? Write down only one.
2. Ring the number of whoever answers for it. Did they pick up?
3. Ask a user: "when did you last decide something with this?"
4. Write the sentence "it is not for". If nothing comes, ask a user.
5. Find the old version that is still up. There always is one.

## To keep
A data product is a promise with a name, a measure and an ending. Choose the ruler before you see the result, and measure at the user's door. One month judges the promise; a quarter begins to judge the process. The most useful field on the sheet is the one nobody wants to write: what this is **not** for. And when the source that holds it up gives way, be the one to take off your own badge.
