# ideia
## Thirty domains are a problem of decisions per month, and not of terabytes
Olívia ended the first pass by saying that the case was about who waits for whom. What she counted deserves a name.

::: definicao Decision surface, in this lesson
The **decision surface** of a platform is the list of choices someone has to make each month for data to move. Each choice has four fields:

1. **What**: publishing, changing a column, classifying, granting access, opening an exception, retiring.
2. **Who decides**: domain, centre or machine.
3. **On what evidence**: what the person, or the rule, needs to look at.
4. **What happens while nobody decides**: it waits, it stays as it was, or it is refused.
:::

The name belongs to this lesson. It changes the first sum in a case. "Five hundred terabytes" sizes storage, a service you buy. "Six hundred changes a month" sizes people, whom you hire, train and lose. With 30 domains, the second sum pinches first, and the lesson [aula:numlake] deals with the first.

The fourth field tends to be left blank, and it is where a panel asks. If the check goes down, what happens to those who were about to publish? And to those who were about to **read**? Further on you will see that the first pass answered the first question well and left the second half done.

## Standardising and integrating are two questions, and Raízes answers each one differently
"Centralise or decentralise?" mixes two questions. Jeanne Ross, Peter Weill and David Robertson separate them when they help a company choose its operating model. The first: does one area's work depend on another's data? The second: does the company gain if everyone works the same way? The answers form four combinations [@ross2006, p. 27-30].

Apply that to the cooperative. The members' register serves harvest, freight, credit and technical assistance: the first answer is **yes**. Freight books lorries; harvest measures rain and yield. Forcing the two to work alike brings nothing: the second answer is **no**.

| | They work the same way | Each works its own way |
|---|---|---|
| **They depend on one another's data** | One process, one set of data | **Raízes**: shared data, free process |
| **They hardly depend on one another** | Same recipe, separate data | Each on its own, with shared services |

That cell dictates the design. The centre looks after what **crosses** domains: the member's identifier, the classification, the contract, the catalogue. It does not look after how harvest calculates productivity. Those who start from the tools tend to standardise the opposite: everyone with the same pipeline template, and each with its own member code.

Zhamak Dehghani reaches the same cut by another route. The domain's model stays with those who know it. How to identify someone who appears in several domains is a decision for everybody [@dehghani2020]. The theory behind sharing out decisions, with the cases in which centralising won, is in [aula:federar].

## What stays at the centre changes from author to author
"Federated governance" appears in almost every design, and authors do not agree on what is left in the middle.

**Dehghani** wants a group made of representatives of the domains and the platform. It writes a few global rules, and the platform carries them out. Certifying data sets at a central point stops making sense [@dehghani2020].

**Arif Wider and colleagues**, who built such a platform at the consultancy where Dehghani worked, keep a central function with the power to prohibit: those responsible for data protection define the levels and the policies, and the domain team labels its data and decides each request [@wider2023, p. 5-6].

**Oliver Angélil and Jan Migon**, in a 2026 text, defend a strong centre at the start. For them, most failures come from assuming that decentralising is enough, and responsibility should move gradually, from 80% at the centre to 25% [@angelil2026, p. 2, 6-7]. The percentages are a proposal, with no measurement.

**Gaston Besanson**, an economist, builds a model in which nobody acts in bad faith and the data that serves everyone is still missing, because whoever prepares it pays alone [@besanson2026, p. 9-10]. His sum appears in "Predict".

The four positions fit into one question for the panel: **does the centre write, carry out, teach or produce?** At Raízes, the centre writes and carries out the rules, teaches newcomers and produces one set of data only, the shared register. Say the four verbs, and the word "federated" no longer has to carry the design by itself.

## The same conversation already happened with services
None of this began with data. When companies split systems into services, in the early 2000s, the same questions came up: who may publish, who decides the format, who gives notice of a change. Abel Goedegebuure and colleagues found the two stories so alike that they used the reference architectures of services to organise what 114 practitioner texts said about data mesh [@goedegebuure2024, p. 1].

One lesson from that time is a warning. The central bus, created to bring order, became the place everything went through and where everything waited. [aula:soa] tells that part. In an interview, the comparison yields a sentence: "I do not want the check to become the data bus; so it only looks at the contract, and never transforms the content".

One difference weighs against data. A service that changes breaks its callers **at once**, with an error. A table that changes its unit keeps answering, and the wrong number shows up weeks later, in another area's report. The data contract needs to be more suspicious than the service one.

## What the lakehouse solves by itself, and what it does not
Michael Armbrust and colleagues proposed the lakehouse in 2021 as storage in an open format, with table management and warehouse performance on top [@armbrust2021, p. 1]. This solves one piece of the case: 30 domains and several engines read the **same** files, without a copy for each area. The comparison with the warehouse and the data lake is in [aula:lakehouse].

The open format brings a governance problem that the old database did not have. In the database, a table opened only through the database's door. In the lakehouse, the files are at an address, and whoever has access to the address reads without going through the catalogue. The Databricks team that described its own governance catalogue names this bypass as one of the project's central problems. Their answer has two parts: each address belongs to at most one item in the catalogue, and nobody gets direct access to storage, only a temporary credential, issued after the check [@chandra2025, p. 2].

These are authors describing their own product, and the principle holds for any tool: **if there is a path to the files that does not go through the rule, the rule is a request**. It is the first thing to draw, before the 30 little boxes for the domains.

## What stays with the neighbouring lessons
- The four principles of data mesh, and whether the organisation is ready for them: [aula:mesh2].
- Spending, the boundary of publication and who pays: [aula:numlake].
- Writing a policy and testing it: [aula:politicaacesso]. The roles of those who look after data: [aula:donosdados3].
- Catalogue and lineage on the inside: [aula:catalogo]. Contract: [aula:contrato]. Permissions in the product: [aula:uc] and [aula:mascara].
- Comparing routes for evolving a platform that already exists: [aula:sdmigra].

# imagine
## The market gets the division right and hides what goes on under the stalls
**Where it works.** The shared rule is short and can be checked from outside: the scales are certified or they are not. What is hard to check, such as the quality of the fruit, stays with those who understand it.

**Where it misleads.** Market stalls compete, and hardly depend on one another. Data domains feed one another: one's fruit becomes another's juice. If the first stall swaps oranges for tangerines without warning, nobody else at the market notices. At Raízes, the credit report stops.

**What it hides.**

- **Who carries crates before dawn.** The stall's autonomy costs the stall work. Decentralising does not remove the hours; it changes who does them.
- **The back entrance.** If there is a gate with no inspector, certified scales at the front prove nothing.
- **The empty stall.** The market accepts that a trader may be away. A domain that disappears leaves the others without data.

# preveja
## "I automated 90%, so the wait fell by 90%"
Try to predict. With 10% of changes going to a person, the wait is short. With 20%, does it double? With 30%, does it triple?

The queue does not rise in a straight line. It hardly shows until the team fills up, and then it shoots up. The sum is in the next part. For now, keep your guess: between 20% and 30% of exceptions, how many times does the wait grow?

## "The domains will publish what the others need"
A design with 30 domains assumes that each one prepares data with the rest in mind. Why would they?

Interviews with fifteen professionals in data mesh implementations give the everyday answer. For data product owners, serving another area was extra work, competing with everything else on the list. Domains rarely received anything in return [@bode2024, p. 11].

Besanson turns the complaint into a sum. Each domain chooses how much work to put into making the data **general**: with shared names, documentation, a stable format. The cost is its own. The gain spreads over the others. Each stops at the point where its own gain pays its own cost, and the distance to the company's ideal grows with the number of domains [@besanson2026, p. 9-10].

An example from this lesson, with made-up numbers. Standardising the register of plots costs harvest 40 hours and saves 3 hours for each of the other 29 domains. For the cooperative, that is 87 hours for 40. For harvest, it is 40 hours for nothing. Harvest is not being selfish. It has a crop to deliver.

```svg alt="Harvest spends 40 hours and gains zero; the other 29 domains together gain 87 hours" legenda="Compare the colours. It is worth it for the cooperative, and not for whoever does the work."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">one table of plots, in hours</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#fb8b8b">harvest spends</text><rect x="14" y="66" width="120" height="26" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="142" y="85" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">40</text><text x="14" y="122" font-size="15" text-anchor="start" fill="#a9b7c6">harvest gains</text><path d="M14 130v26" stroke="#a9b7c6" stroke-width="4"/><text x="26" y="149" font-size="17" text-anchor="start" fill="#a9b7c6" font-weight="700">0</text><text x="14" y="186" font-size="15" text-anchor="start" fill="#34d399">the other 29 gain</text><rect x="14" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="23" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="32" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="41" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="50" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="59" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="68" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="77" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="86" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="95" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="104" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="113" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="122" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="131" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="140" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="149" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="158" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="167" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="176" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="185" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="194" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="203" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="212" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="221" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="230" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="239" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="248" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="257" y="194" width="7" height="26" rx="2" fill="#34d399"/><rect x="266" y="194" width="7" height="26" rx="2" fill="#34d399"/><text x="283" y="213" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">87</text></svg>
```

Besanson's model comes from a single author, it is a working paper, and he himself warns that the money figures are not measured. The direction helps the panel see that **the rule "every product has a contract" does not create the missing product**. Someone has to pay for the 40 hours. The usual ways out: the centre produces the few sets of data everyone uses; the board commissions it and takes it off the domain's target; or whoever needs it sends a person to help.

## "Doubling the domains doubles the work"
The number of publications doubles. The number of **pairs** that may depend on each other grows faster: with $N$ domains, there are $N(N-1)$ possible links, counting direction. With 5, there are 20. With 30, 870. Not all of them will exist. The point is that nobody can follow them in a meeting.

So the second rule a panel expects to hear, after "who the owner is", is about the link: whoever consumes is **registered**. Without the register, a change in harvest is a shot in the dark for up to 29 areas.

## "If everyone labels, we will know what is personal"
The automatic check verifies that the label exists and is on the list. It does not know whether it is **true**. A file of notes from technical assistance, marked "internal", may contain a producer's name, debt and family quarrel in the middle of the text. The field passes every rule. Predict how many products like that exist among the 300. Anyone who answers "none" has not looked yet.

# rodar
## The wait stays hidden until the team fills up
The first pass compared hours: 180 against 560. The comparison says whether it fits. It does not say how long people wait, because requests do not arrive like clockwork. The program uses the classic formula for a queue with four people, irregular arrivals and service of varying length. The numbers are Olívia's.

```python rodar
from math import factorial

PEOPLE, MONTH_HOURS, CASE_HOURS = 4, 140, 3
CHANGES = 600


def wait(share, rush=1.0):
    arrive = CHANGES * share * rush / MONTH_HOURS
    load = arrive * CASE_HOURS
    use = load / PEOPLE
    if use >= 1:
        return use, None
    free = sum(load**k / factorial(k) for k in range(PEOPLE))
    top = load**PEOPLE / factorial(PEOPLE) / (1 - use)
    chance = top / (free + top)
    slack = PEOPLE / CASE_HOURS - arrive
    return use, chance / slack


for name, rush in (("ordinary month", 1), ("peak week", 1.8)):
    print(name)
    for share in (0.10, 0.15, 0.20, 0.25, 0.30, 0.40):
        use, hours = wait(share, rush)
        end = "no end" if hours is None else f"{hours:.1f} h"
        print(f"  {share:.0%} exceptions: use {use:.0%}, wait {end}")
```

In an ordinary month, 20% of exceptions cost forty minutes of waiting. With 25%, 2.3 hours. With 30%, 19.4 working hours, more than three days. Between 20% and 30%, exceptions grew by half and the wait grew almost **thirty times**.

```svg alt="Columns of average wait: 0.1 hours at 10% exceptions, 0.2 at 15%, 0.7 at 20%, 2.3 at 25%, 19.4 at 30% and no end at 40%" legenda="The jump lies between 25% and 30%. Up to 20%, the problem hardly shows."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">average wait, in working hours</text><rect x="20" y="205" width="46" height="3" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="43" y="197" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.1</text><text x="43" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">10%</text><rect x="82" y="205" width="46" height="3" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="105" y="197" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.2</text><text x="105" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">15%</text><rect x="144" y="203" width="46" height="5" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="167" y="195.38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.7</text><text x="167" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">20%</text><rect x="206" y="193" width="46" height="15" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="229" y="184.82" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2.3</text><text x="229" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><rect x="268" y="80" width="46" height="128" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="291" y="71.96" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">19.4</text><text x="291" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">30%</text><rect x="330" y="58" width="46" height="150" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="353" y="50" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">no end</text><text x="353" y="228" font-size="15" text-anchor="middle" fill="#e6edf3">40%</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">share of changes that goes to a person</text></svg>
```

Now look at the peak week, when changes arrive 80% faster. The end of the harvest, the year-end close, a new law. The limit falls below 20%. The warning sign of the first pass, "review if it goes above 20% for two months", protects the ordinary month and arrives late for the peak. A better version watches the wait: *review when one request in ten waits more than a day*.

The model assumes equilibrium and four people equally able to handle any case. In life, only one understands contracts and another only personal data, and the real queue is worse. The formula's conditions are in [aula:little].

## Switching on all 30 domains at once does not finish sooner
Olívia drew the final state. An experienced panel asks: **and in the first month?** A new domain makes more mistakes, and someone has to sit beside it.

The program assumes, with made-up numbers, that each domain joining needs 60 hours from the centre and that 60% of its changes become exceptions in the month it joins, then 40%, 20% and 10%.

```python rodar
def join(per_month, months=18, domains=30, capacity=560):
    # share of exceptions in months 1, 2, 3 and after
    curve = [0.60, 0.40, 0.20, 0.10]
    ages, queue, worst, end = [], 0.0, 0.0, None
    for month in range(1, months + 1):
        new = min(per_month, domains - len(ages))
        ages = [i + 1 for i in ages] + [0] * new
        exceptions = sum(20 * curve[min(i, 3)] for i in ages)
        work = exceptions * 3 + new * 60
        queue = max(0.0, queue + work - capacity)
        worst = max(worst, queue)
        if end is None and len(ages) == domains:
            if queue == 0 and min(ages) >= 3:
                end = month
    return worst, end


for pace in (30, 15, 10, 6, 5, 4, 3):
    worst, end = join(pace)
    print(f"{pace:>2} a month: largest backlog {worst:>5.0f} h, all at normal pace in month {end}")
```

Read the two columns together. Switching on all 30 at once piles up 2,480 hours of backlog, more than four months of work for the whole team. And the end comes in month 9. Switching on five a month also finishes in month 9, with a quarter of the backlog. **The rush did not buy a single month.** Four a month delays almost nobody and finishes in month 11.

```svg alt="Domains joining: 30 a month pile up 2,480 hours and finish in month 9; 10 a month, 1,800 and month 9; 5 a month, 620 and month 9; 4 a month, 120 and month 11; 3 a month, zero and month 13" legenda="The bar is the largest backlog. On the right, the month when everyone is at normal pace. The first three rows finish together."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">largest backlog, in hours</text><text x="14" y="64" font-size="15" text-anchor="start" fill="#e6edf3">30 a month</text><rect x="112" y="47" width="150" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="270" y="65" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">2,480</text><text x="388" y="64" font-size="15" text-anchor="end" fill="#a9b7c6">month 9</text><text x="14" y="106" font-size="15" text-anchor="start" fill="#e6edf3">10 a month</text><rect x="112" y="89" width="109" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="228.871" y="107" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1,800</text><text x="388" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">month 9</text><text x="14" y="148" font-size="15" text-anchor="start" fill="#e6edf3">5 a month</text><rect x="112" y="131" width="38" height="24" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="157.5" y="149" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">620</text><text x="388" y="148" font-size="15" text-anchor="end" fill="#a9b7c6">month 9</text><text x="14" y="190" font-size="15" text-anchor="start" fill="#e6edf3">4 a month</text><rect x="112" y="173" width="7" height="24" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="127.258" y="191" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">120</text><text x="388" y="190" font-size="15" text-anchor="end" fill="#a9b7c6">month 11</text><text x="14" y="232" font-size="15" text-anchor="start" fill="#e6edf3">3 a month</text><rect x="112" y="215" width="4" height="24" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="124" y="233" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">0</text><text x="388" y="232" font-size="15" text-anchor="end" fill="#a9b7c6">month 13</text><text x="388" y="270" font-size="15" text-anchor="end" fill="#a9b7c6">all at normal pace by...</text></svg>
```

The reason is fixed capacity. The 60 hours per domain and the exceptions add up to the same total at any pace; what changes is how much of it sits waiting. Switching everything on together only swaps planned work for a queue, and a queue has an irritated customer at the other end. Those who live through it conclude that "governance does not work", in the second month, when it has not even begun.

Out loud: "four join each month, starting with the members' register, because almost everyone needs it. In month 11, all are at the normal pace. If the board wants it sooner, what buys time is people to support the joining, and not more servers".

## "About 10 products each" is almost never true
The sheet gives the average. Thirty real areas are not equal. Suppose six of them make 60 changes a month and the other 24 make ten. The sum is still 600 and the average is still 20. **No domain is average.**

The difference changes three things in the design. The order of joining: with the six largest first, within two months 60% of the changes already go through the automatic check. The kind of help: the six need a good path through code, because they publish three times a working day; the 24 need a form that makes sense without training, because between one publication and the next they have forgotten how it is done. And the relative cost: 18 hours a month are nothing for a team of eight and a lot for someone who looks after data on Fridays.

In the conversation, one question settles it: "is the volume similar across areas, or do a few concentrate it?". A few almost always do, and the answer gives you the first wave for free.

## The hours do not disappear: they move house
The sum from 1,800 to 180 hours sounds like a 90% saving. What is missing is where the rest went. Part became an automatic rule. Part went to the domain.

| Work | Before, at the centre | After, at the centre | After, in each domain |
|---|---|---|---|
| Reviewing changes | 1,800 h/month | 180 h/month | 10 h/month |
| Writing the contracts for the 10 products | | | 40 h, once |
| Answering those who consume | scattered | | 8 h/month |
| Maintaining rules and platform | | 200 h/month | |

The values are made up, and the shape is what matters. Each domain gained about 18 hours a month, plus a week of work on joining. Adding up all 30, that is 540 hours a month nobody asked the board for. In the interviews by Jan Bode and colleagues, this bill appears in two of the six challenges reported: the shift of responsibility and the lack of resources [@bode2024, p. 11].

Say the total in the interview. "The centre saves 1,420 hours, the domains receive 540, and the difference comes from automation." Whoever shows only the first part will be corrected by the first domain manager who reads the proposal. In a domain with three data people, 18 hours are 4% of the month. In one with **half** a person, they are a quarter of her.

## One publication, from the click to the reading
The drawing in bands shows who is who. The panel asks for the path. Here it is, for a change to the deliveries table: the column `weight` goes from tonnes to kilograms.

1. **Proposal.** Freight changes the contract in a repository. The change has not touched any data yet.
2. **Check.** Three rules run in seconds. Owner: exists and is active. Classification: is on the list. Contract: the unit changed, and that breaks those who read.
3. **Answer.** Refused, with the reason and the way out: "changing the unit breaks 4 readers; publish `weight_kg` alongside and mark `weight` to go in 60 days".
4. **New proposal.** Freight adds the column. Now nothing breaks. Approved with nobody from the centre.
5. **Publication.** Data and catalogue change together. Those who consume are told about the column that is going.
6. **Reading.** The credit dashboard asks the catalogue for the table. The catalogue checks who is asking, and hands over a short credential for those files.
7. **Record.** Who read, what and when is written down. Sixty days later, this is how Freight finds out that nobody uses the old column any more.

Step 3 decides whether the domains will like the system. "Invalid contract" sends the person to the centre's queue. A refusal that brings the way out settles the case in ten minutes.

Step 5 hides a difficulty. Updating several tables at once, without anyone reading half old and half new, does not come free in open formats: the guarantee is per table [@sheng2026, p. 2]. The boundary of publication is the subject of [aula:numlake].

# linhas
## The floor is an intersection, so the domain can only tighten
"The domain may be stricter, never looser." The sentence in the challenge looks like a promise of good behaviour. It can be built so that the opposite is impossible.

Write each policy as the set of requests it **allows**. The centre's is $C$. The domain's is $D$. The platform's rule is: only what both allow gets through.

::: teorema The domain never loosens
If the effective permission is $E = C \cap D$, then, whatever $D$ is:

1. $E \subseteq C$: nothing the centre prohibits gets through;
2. if the domain replaces $D$ with $D' \subseteq D$, the effective set only shrinks;
3. if the centre replaces $C$ with $C' \subseteq C$, every domain is inside the new floor at the same instant.
:::

::: demonstracao
(1) Every element of $C \cap D$ is in $C$. (2) If $x \in C \cap D'$, then $x \in C$ and $x \in D' \subseteq D$, so $x \in C \cap D$. (3) By part 1 applied to $C'$, $C' \cap D \subseteq C'$, for each $D$.
:::

The third line is the most valuable in a lakehouse with 30 domains. The centre tightens a rule **once**. It needs neither 30 meetings nor the hope that 30 copies will be updated.

```svg alt="Two overlapping circles: what the centre allows and what the domain allows. Only what lies in both passes" legenda="The domain can shrink or move the dashed circle. The green part stays inside the blue one."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><circle cx="150" cy="120" r="92" fill="#6aaeff" fill-opacity="0.16" stroke="#6aaeff" stroke-width="3"/><circle cx="250" cy="120" r="92" fill="#facc15" fill-opacity="0.14" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="104" y="104" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">the centre</text><text x="104" y="124" font-size="15" text-anchor="middle" fill="#6aaeff">allows</text><text x="292" y="104" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the domain</text><text x="292" y="124" font-size="15" text-anchor="middle" fill="#facc15">allows</text><text x="200" y="112" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">passes</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#34d399">only here</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">the domain moves only its own circle;</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">what passes stays inside the blue</text></svg>
```

Compare this with the design by Wider and colleagues. In their example, the global rule denies everything, and a rule from the marketing domain opens that domain's own products, prevailing over the global one [@wider2023, p. 6-7]. That is useful too, and it is **something else**. A rule the domain may override is a *default*. One it may not is a *floor*. Almost every platform needs both:

| | Default | Floor |
|---|---|---|
| Applies when | The domain said nothing | Always |
| The domain may | Replace it | Tighten it |
| Example at Raízes | Nobody from outside reads | Tax and phone numbers hidden |
| If the centre gets it wrong | The domain corrects it | Everyone stops |

Write down which kind each rule is. Confusing the two produces the two classic accidents: a floor that someone treats as a suggestion, and a default that blocks 30 teams because nobody knew they could change it. Cedar, Amazon's policy language, has a construct for the floor: a prohibition always beats a permission, and without explicit permission the answer is no [@cutler2024, p. 5].

One caveat the proof hides: it assumes that **every** request goes through the intersection. The direct path to the files, from the part "The idea", lies outside $E$.

## The classification has to flow downstream
Harvest and freight publish correctly. Someone joins the two tables in a report and marks it "internal". The tax number came from members, went through deliveries and reached the report with the wrong label. Nobody lied: whoever joined them did not know.

The way out was described by Dorothy Denning in 1976, for another problem. She modelled security classes as a lattice, and derived from it the conditions for a secure flow of information [@denning1976]. A lattice is an ordering in which any two classes have a lowest class above them both. Join "internal" and "personal", and the result is "personal". Wider and colleagues apply the idea to data products: the sensitivity label passes, by default, from the source product to everything derived from it [@wider2023, p. 6].

```python rodar
ORDER = ["public", "internal", "personal"]
PRODUCTS = {
    "weather": ("public", []),
    "members": ("personal", []),
    "harvest": ("internal", ["weather"]),
    "deliveries": ("internal", ["harvest", "members"]),
    "regional_panel": ("public", ["deliveries"]),
}


def highest(labels):
    return max(labels, key=ORDER.index)


def inherited(name):
    own, sources = PRODUCTS[name]
    return highest([own] + [inherited(s) for s in sources])


for name, (says, sources) in PRODUCTS.items():
    holds = inherited(name)
    note = "" if holds == says else "  <- ask for a review"
    print(f"{name}: says {says}, holds {holds}{note}")
```

::: teorema Inheritance leaves no hole
In a set of products with no cycles, give each one the highest class among its own and those of its sources. Then no product sits below any product it derives from, directly or indirectly.
:::

::: demonstracao
Since there are no cycles, order the products so that sources come first. Prove it in order. A product with no sources satisfies the claim. Suppose all the earlier ones do, and take $p$ with sources $q_1, \dots, q_m$. The class of $p$ is at least that of each $q_i$. Any ancestor of $p$ is some $q_i$ or an ancestor of some $q_i$, and the class of $q_i$ is at least that ancestor's, by hypothesis. So the class of $p$ is too.
:::

The rule has an honest defect: it only goes up. A report with totals by municipality exposes nobody, and stays marked as personal because it came from members. If nothing can come down, within a year everything will be "personal", and the label will lose its meaning.

So someone must be able to lower it, and there lies the economy. Wider and colleagues propose: raising the sensitivity is approved automatically; lowering it goes to a person at the centre [@wider2023, p. 6]. **That is the exception that deserves a person.** Instead of "10% of the changes", the panel hears a criterion: what loosens something goes to people. The machine settles the rest.

Whoever lowers it needs a reason that can be checked. "Added up by municipality, with at least ten people in each group" is one. "I removed the name" is almost never enough, because tax number, plot and date identify without a name.

## Say what you accept, and test with what you do not
The first pass replaced "refuse if it is blank" with "accept only three values". See both rules in front of the same six products.

```sql rodar
create table products (name text, class text);
insert into products values
  ('harvest', 'internal'), ('members', 'to be decided'),
  ('freight', 'intrenal'), ('credit', null),
  ('weather', 'public'), ('visits', 'internal');

select name, coalesce(class, '(empty)') as class,
  case when class is null then 'refuse'
       else 'publish' end as old_rule,
  case when class in ('public', 'internal', 'personal')
       then 'publish' else 'refuse' end as new_rule
from products order by name;
```

The old one lets two mistakes through. The new one catches all three. And both publish `visits`, the table of notes with producers' names and debts, marked "internal" by mistake. **The closed list guarantees the form. The truth needs something else.**

What works for the truth is looking at a sample. Draw 150 columns marked "internal" or "public" and open the data. If 2% of the labels are wrong, the chance that the sample brings at least one error is $1 - 0.98^{150} = 95\%$. It is about two mornings' work a quarter. If you find none, you can say something with a number: probably less than 2%. A program that looks for tax number patterns helps choose where to look first, and is wrong on both sides. The sum for that error is the one in [aula:taxabase].

## Olívia's three rule fields, read with suspicion
"Has an owner, has a classification, has a contract." Each can be met without being any use.

**Has an owner.** The field accepts `data@raizes`. A better rule: the owner is an active person in the staff register, and another person is the deputy. When the first one leaves, the product does not vanish: it goes on a list with a 30-day deadline. Why name and power are separate things is in [aula:donos].

**Has a classification.** As seen: closed list, inheritance and sample.

**Has a contract.** The file exists and says "text" for every column. A better rule: the contract is compared with the real data at each load, and with the previous version at each change.

| Change to the contract | Does it break readers? | What the check does |
|---|---|---|
| Adding an optional column | No | Approves |
| Making mandatory what was optional | Not for readers | Approves |
| Making optional what was mandatory | Yes: blanks appear | Refuses, suggests an agreed value |
| Deleting or renaming a column | Yes | Refuses, suggests 60 days side by side |
| Changing unit or meaning, with the same type | Yes, and **in silence** | Caught only if the unit is in the contract |

The last row is the worst. Tonnes and kilograms are both numbers. No tool notices if the contract has no field for the unit. If you are allowed only one extra field, ask for that one.

It is instructive to see what practitioners write. Tom van Eijk and colleagues analysed 43 practitioner texts on self-serve platforms and interviewed six experts. The data catalogue appeared in 28 sources. Policy as code, in 13. **Enforcing the contract**, in 5 [@vaneijk2024, p. 5]. The texts are from blogs and companies, and counting mentions does not measure use. Even so, it is a good map of what everybody remembers to draw and what hardly anyone mentions.

## Those who consume also write part of the contract
The contract Freight publishes says what Freight promises. Credit depends on something else: that every delivery has a member, and that the load is never more than a day late. If Credit never says so, the break comes from a place nobody promised.

Wider and colleagues propose that whoever consumes should send their expectations as a **test**, and that the test should run on the producer's side, against the real data, with an alert when it fails [@wider2023, p. 3]. The idea comes from services, where it is called a consumer-driven contract.

Two effects show up in the conversation with the domain. Freight learns who depends on what, and stops guessing. And Credit discovers the price of what it asks for: a test demanding hourly updates has to be negotiated, because somebody will be woken up by it.

Power needs some care here. If 29 domains can block Freight's publication with their tests, autonomy has ended by another route. The Raízes rule: the consumer's test **warns** and does not block. Only the contract, signed by both, blocks. A request that becomes part of the contract goes through a conversation.

## The number that joins everything should not be the tax number
To cross harvest, freight and credit, everyone has to recognise the same person. The short route is to use the tax number as the key. It already exists, everyone has one, and nobody has to agree on anything. Within a year it is in 200 tables, and each of them has become a place it can leak from.

The Raízes design creates an **internal number** for each member, with no meaning outside the cooperative. The table that links the number to the tax number stays in the shared catalogue, with access for few. The domains join on the internal number and never ask for the tax number, because they do not need it to work.

What changes:

- A leak in freight shows deliveries for member 48213, and not for a person with an official number.
- Masking the tax number is no longer a rule in 200 tables and now protects one.
- Correcting a mistyped tax number touches one row.

What does **not** change: the internal number is still personal data as long as someone can link it to a person. Brazilian law calls the swap *pseudonymisation*, and defines it by the additional information kept separately, in a controlled and secure environment [@lgpd, art. 13, § 4]. The "personal" label stays. Whoever removes it because "there is no tax number any more" has made the mistake from the section on inheritance.

The cost appears at the start. Two records of the same person, with names spelt differently, get two numbers, and merging them later is hard work. Solving that is the task that justifies the centre producing **one** set of data. The difficulties of recognising the same person are in [aula:medallion].

## Three places to put the door
The rule has to be applied at some point between the person and the file. Wider and colleagues compare three, and each fails in its own way [@wider2023, p. 7-8].

| Where | How it works | Good for | Where it pinches |
|---|---|---|---|
| **Reception** | Every query goes through a server, which checks and answers | Dashboards and SQL queries; hiding columns | Very large volumes: everything uses the same door |
| **Short pass** | The server checks and hands over a temporary credential; reading is direct | Heavy loads, several engines, files | A rule by column depends on the engine cooperating |
| **Safe** | The files are encrypted; the check is on who receives the key | Very sensitive data, copies included | The cost of encrypting and decrypting; few ready-made tools |

Look at the last column of the second row. With the credential in hand, the engine reads the whole file, and the engine is what has to hide the tax number. That is why the Databricks team speaks of a "trusted" engine: it hands row and column rules only to those that guarantee to apply them [@chandra2025, p. 5]. A notebook with any old library is not on that list.

For Raízes: the short pass as the normal route, reception for those who use spreadsheets and dashboards, and the safe only for the full members' register. A panel that hears "it depends on the engine that reads" realises you have already thought about who will get round the mask without meaning to.

## Three hundred permissions or one rule
Who may read what? Written out in full, the answer grows quickly. Thirty domains, four roles and three environments make 360 groups. Each new product needs a line for each group that reads it. Within a year nobody knows why line 4,112 exists.

The alternative uses the label that already exists: *anyone without the "register" function sees every column marked as personal masked*. It is one sentence, and it holds for the 300 products and for those yet to be born. The Databricks team describes this design with the example of a mask applied to every column labelled as personal, defined once at the top of the tree [@chandra2025, p. 5].

The price has moved to the label. Before, a permission error exposed one table. Now, a label error exposes the column to everyone, in silence. That is why inheritance and the sample come **before** the rule by label in the order of building. Whoever reverses the order automates a wrong register. The differences between role and attribute, with examples, are in [aula:politicaacesso].

## One house per domain, and a shared door
How should the names be organised? The proposal for Raízes has three levels, and each answers a question.

- **Catalogue**: whose it is and in which environment. `freight_prod`, `freight_test`. The domain's administration lives here.
- **Schema**: who it is for. `public` holds the products with a contract; `internal`, the domain's own work, which nobody from outside can see.
- **Table**: what it is.

Besides the 30, there is the `shared` catalogue, with the members' register and the list of municipalities. The centre owns it, and it is the only data the centre produces.

The separation between `public` and `internal` is worth more than it looks. It gives the domain a place to make mistakes. Without it, every draft is visible to everyone, somebody builds a report on top, and the domain loses the freedom to change its own draft.

A University of São Paulo review of metadata in data mesh warns that practical guidance on this is still limited [@suguimoto2025]. Treat the proposal as a starting point, and not as a recipe.

The size is not frightening: in the figures Databricks published, the service managed more than 100 million tables in 200 thousand catalogues, and the most common case was a catalogue with about 30 tables [@chandra2025, p. 10]. The rule for environments and owners, with alternatives, is in [aula:metastore].

## If the check goes down, nobody publishes; if the catalogue goes down, nobody reads
"What if the check goes down?" Olívia answered: nothing new is published, and the last version stays available. The answer is right for the **check**. An attentive panel goes on: "and if the catalogue goes down?".

In the design of step 6, every reading asks the catalogue where the files are and receives the credential from it. In the operation Databricks describes, 98.2% of the requests to the catalogue are reads [@chandra2025, p. 10]. If it stops, the data stays intact in storage and nobody can open it. The last version exists and is not **available**.

These are two parts, with opposite demands:

| | Publication check | Catalogue in use |
|---|---|---|
| When it works | At each change | At each query |
| If it goes down | Publication waits | Reading stops |
| Right behaviour | Close: when in doubt, do not publish | Carry on with what was already authorised, for a short time |
| Reasonable target | Back within hours | Back within minutes |

So the check runs **outside** the catalogue, on the delivery path, and can be simple and cheap. The catalogue deserves redundancy, and short credentials already give some breathing space: whoever received theirs ten minutes ago goes on reading. That breathing space has a security cost, because a permission withdrawn still holds until the credential expires. Choose the period knowing both sides. With fifteen minutes, someone dismissed reads for fifteen more, and a short outage goes unnoticed.

This is the lesson's most useful correction for anyone defending the design: the first pass spoke of one component, and there are two.

## Five numbers for the dashboard, and how each one deceives
The review by Goedegebuure and colleagues gathers what practitioners suggest measuring: time to change a product, number of consumers, quality, compliance [@goedegebuure2024, p. 11]. The selection below is this lesson's, with the deception alongside.

| Number | What it shows | How it deceives |
|---|---|---|
| Time from proposal to publication, in the worst tenth | Whether governance has become a queue | Vanishes when domains give up proposing |
| Share that goes to a person | Whether the rule fits | Falls if someone marks everything as simple |
| Exceptions approved | Whether the person still decides anything | Also rises when domains learn to ask well |
| Products read by another domain | Whether data circulates | An automated dashboard counts as a reader |
| Wrong labels in the sample | Whether the protection is true | Depends on who draws the sample |

The first and the fourth need to go together. An empty platform has an excellent publication time. The last exercise in this lesson has a network in that situation.

## How many domains justify a platform?
The first pass says that, with 3 or 4 domains, the central team usually copes. Where does the limit come from?

Each domain generates 20 changes a month, or 60 hours of review. The team has 560. If nobody wants to operate above 80% of use, $0.8 \times 560 / 60 \approx 7$ domains fit. **Up to seven, reviewing everything by hand is still possible in this sum**, and the platform may not pay for itself.

The number seven is not general. It falls if each domain publishes more, and rises if the review is shorter. The shape of the argument is what works: the switching point is *useful capacity divided by work per domain*. There are legitimate uses of the lakehouse without many areas competing over decisions. A 2026 dissertation from the Federal University of Maranhão proposes one to bring together wind and tide measurements from very different instruments [@ibanez2026]. We read the abstract, and the problem it describes is the variety and volume of the data. Lakehouse and federated governance are two decisions, and many presentations sell the two as one.

If Raízes had six domains, the right answer to the same prompt would be to **build none** of this, and to spend the money on a fifth person. Whoever says that sentence in an interview shows that the design came from the sum.

# quebre
## The platform was secure, and each customer could leave the door open
In 2024 a criminal group got into customers' accounts at Snowflake, a cloud data platform, and took data to extort the companies. Mandiant, part of Google, investigated together with Snowflake itself and notified about 165 organisations that were possibly exposed [@mandiant2024].

The investigation found no break-in to the platform. The group used genuine passwords, stolen earlier by malicious programs on the computers of staff and contractors. Three things were missing from the accounts affected: a second authentication factor, the changing of old passwords, some of them stolen years before, and a list of networks from which one could enter [@mandiant2024].

Translate that into the lesson. The feature existed. Switching it on was each customer's decision. In a company with 30 domains, the equivalent design is the intranet page that says "we recommend the second factor". Twenty-eight domains switch it on. The intruder needs the other two.

**A floor that depends on someone switching it on is a recommendation.** Test each rule in your design with this question: if a new domain joins today and does nothing, is it born inside or outside the rule?

The case has a limit as evidence. The teller is the company that investigated, with the platform taking part, and both have an interest in how the blame is shared. The three facts about the accounts affected can be verified; the reading about floors belongs to this lesson.

## They changed the name of the warehouse
One of the people interviewed by Bode and colleagues sums up the most common failure: the impression that yesterday's warehouse is now called a mesh, as today's meeting is called a sync. Others tell of companies that started calling every data set a "product" [@bode2024, p. 11].

Angélil and Migon give a criterion for recognising it: if the central team still builds and maintains the areas' pipelines, because they have nobody to do it, the responsibility has not changed hands [@angelil2026, p. 1].

You can measure it in an afternoon. Take the last 50 changes published. Count how many were written by someone from the domain. If it is 5, Raízes has a central team with 30 nicknames. That answer may be acceptable for a year, while the domains hire. What will not do is to draw 30 autonomous boxes on the board and find out, at the next question, that all of them are run by the same four people.

## Thirty domains, seven customer tables
Autonomy has an effect the automatic check does not see. Credit needs a members' register with income. The shared one has no income. Credit copies it, adds the column and publishes. Technical assistance does the same, with the area planted. Within two years there are seven registers, all with owner, classification and contract in order. **Each one passed the three rules. The whole failed.**

Finding these copies with a program is less simple than it looks. A dissertation from the Federal University of Pernambuco tackled the problem: it represented tables as graphs and looked for identical structures across domains. In the most complex scenario it tested, with synthetic data adapted from a standard industry benchmark, the best technique was right 12.8% of the time [@oliveira2025, p. 101]. The author points out the underlying limitation: two tables may have the same shape and different roles in the business, and only a person knows [@oliveira2025, p. 105].

So the defence comes earlier, and it is cheap. When a new product is published, the platform shows the three most similar ones in the catalogue and asks: "why does none of these serve?". The answer is recorded. Whoever reads the answers once a quarter discovers what is missing from the shared register. If five areas wrote "it has no income", the centre's next piece of work is decided.

Repeating can also be right. A copy that protects the credit dashboard from harvest's changes buys independence. What to avoid is the copy nobody knows exists.

## The exception that became a rule, and the rule nobody reviewed
In the first pass, when you had to decide, half of the exceptions came from a contract with 12 fields, of which four were used. How does that happen with competent people? A field goes in because there was a problem. Nobody earns points for removing a field. In three years, there are 12.

Treat the centre's rule as a product, with the same demands it makes of others: an owner, a review date and a usage figure. For each rule, measure every quarter:

- **How often it refused.** Zero in a year may be success or decoration.
- **How many refusals became approved exceptions.** A high number has two explanations, and the next section separates them.
- **How many problems slipped past it.** An incident that went through every rule points to the one that is missing.

With the second number above half for two quarters, the rule goes under review. Agree this **beforehand**, when nobody is defending their own rule. How an exception becomes the normal path, with cases, is in [aula:politicaacesso].

## Nine in ten approved: a bad rule or a rare danger?
Hospitals have known this problem for decades. Prescribing programs warn about medicines that do not go together. A review of 17 studies found that doctors override the warning in **49% to 96%** of cases. The authors add two things: ignoring the warning is often justified, and the warning's own low precision is among the causes [@sijs2006].

Do the sum for Raízes. Suppose 2% of the changes are truly dangerous: 12 in 600. The check stops all 12, and wrongly stops 8% of the others: 47. That sends 59 exceptions to the centre. The person approves the 47 and refuses the 12. That is **80% approved**, with a rule that let nothing slip.

So the approval rate alone does not condemn a rule. What decides is the price: 59 cases at 3 hours are 177 hours, or almost 15 hours of people's time for each dangerous change stopped. If the dangerous change exposes the tax numbers of ten thousand people, that is cheap. If it breaks a dashboard that can be mended in an hour, it is expensive.

The true alarm signal is another: **the approved exceptions that should have been refused**. It does not appear in any report. Draw twenty a quarter and ask another person to judge them without seeing the decision. When the second person would refuse three of the twenty, fatigue has already arrived. The hospital teaches what comes next: whoever approves all day stops reading, and case number 12 goes through with the rest.

Two measures reduce the noise without loosening the floor. Replace the refusal with a warning when the mistake can be undone. And give the person deciding what the machine did not have: how many readers, which columns, who has already slipped there.

## The platform may become the new queue
The central team stopped approving changes and started maintaining the platform. Now every domain asks it for a new feature: a connector, a quality rule, a format. That is 30 customers and four people. The queue has changed its subject.

The signs are the same as for manual approval, and the same sum of use works. Three brakes help. First, the platform accepts contributions: a domain may write a connector, and the centre only reviews it. Second, there is always a slow path open, in which the domain does what is missing outside, as long as it passes the floor. Third, a public list of what will **not** be done, with the reason. What to measure to know whether the platform helps anyone is in [aula:plataformatime].

The panel's question is direct: "your team of four builds a platform for 30 areas?". With the lesson's table of hours, 180 hours a month are left beyond exceptions and maintenance. That is little more than one person. The honest answer: "I buy the catalogue and the execution, build only the three rules and the publication page, and turn down the rest in the first year".

## Who loses with this design
Every governance design moves power, and a good candidate can say from whom to whom.

**The domain analyst** gains autonomy and 18 hours of work a month. If her post and her pay do not change, she has gained only the hours.

**The central team** loses the power to say no. To Greice, who reviewed everything, the three rules may sound like distrust of her work. They are the opposite: they are her judgement, written down. Ask her to write them.

**The small domain** pays proportionally more. The rules are the same size for credit, with eight people, and for beekeeping, with half of one.

**Iracema, the member**, is not in the room. The data about her crosses all 30 domains. The floor exists because of her, and no indicator on the dashboard represents her. One that would: *in how many days do we answer a member who asks who has seen her tax number?*. If the design cannot answer that, it governs tables, and does not protect people. The rights and deadlines are in [aula:dadospessoastime] and [aula:lgpd].

## When not to use this design
- **Few domains.** By this lesson's sum, up to about seven. A close central team costs less.
- **Domains that hardly cross.** Without shared data, the common platform yields little. Go back to the table in "The idea".
- **Nobody working on data in the areas.** Handing responsibility to those with no people only changes the name of the queue. [aula:mesh2] brings the entry criterion.
- **A legal deadline in three months.** An urgent obligation calls for a team and a list, and not for a change of organisation. Do it by hand, and keep what you learned for the first rule.

# agora
## Five drawings for a 45-minute conversation
In a governance case, the temptation is to draw the platform and stay there. The proposal below spends the board on the decisions. The general division of time is in [aula:metodosd].

1. **The table of two questions** (minute 5). What the areas share, and whether they work alike. What the centre keeps comes out of it.
2. **The sum of changes** (minute 10). 600 a month, 1,800 hours, 560 available. What the machine has to do comes out of it.
3. **The path of one publication** (minute 18). Proposal, check, refusal with a way out, publication, reading, record. It is where panels tend to dig.
4. **Floor and default** (minute 28). Two columns, three examples in each.
5. **How the domains join** (minute 36). Four a month, with the shared register first.

The drawing in bands, with rules on top and the platform below, is for the close. It sums up well and proves little.

::: exemplo Olívia's close
"There are 30 areas, 600 changes a month and four people. The centre writes three rules, which the machine checks, and produces a single set of data, the members' register. The rest belongs to the areas.

A person looks only at what loosens a protection. The domain may tighten the floor, and the platform does not let it loosen it.

If the check goes down, publication waits. If the catalogue goes down, reading stops, so that is where I spend on redundancy.

This costs each area about 18 hours a month. If the board cannot give those hours, I would make fewer domains.

What would make me go back: one request in ten waiting more than a day, or more than half of the exceptions being approved."
:::

## What to ask before drawing
Each question below eliminates a design. The reasoning is in [aula:abrircaso].

| Question | If the answer is... | The design that dies |
|---|---|---|
| How many changes a month does each area make? | two or three | with its own platform |
| Which data appears in almost every area? | none | with a compulsory shared catalogue |
| How many areas have someone working on data? | fewer than half | with autonomy for all from the start |
| Does anyone read files without the catalogue today? | yes | that starts from the label |
| Is there data about people? Who answers for it? | yes, and nobody knows | with no floor |
| What will the board let stop for a day? | no reading at all | with a catalogue without redundancy |

If only two fit, ask the second and the third. They decide what the centre keeps and at what pace the areas join.

## "Who approves a change?", at three heights
1. "The central team, because it is safer." It is Olívia's first answer. There is no sum in it.
2. "An automatic check, with the centre only on exceptions." It solves the queue. It leaves open what an exception is.
3. "The machine approves what breaks nobody and loosens no protection. A person looks at the rest, within one working day. It is about 10% today; above 25% the wait shoots up, and then I change the rule before hiring. The domain signs for the content, and neither can go below the floor." It states the criterion, the limit and what comes next.

The distance between the second and the third is twenty seconds. It lies in "then I change the rule before hiring": the sentence shows that the person has already seen the queue come back.

## The decision record, filled in

| Field | Raízes |
|---|---|
| Decision | Rules at the centre, checked by machine; work in the domains |
| What the centre produces | The members' register and the list of municipalities |
| Floor | Tax and phone numbers hidden; active owner; class from the list; reader registered |
| Default | Nobody from outside reads; 12 months of history; 60 days' notice |
| Goes to a person | Lowering a class; opening the floor for a period; breaking a contract |
| The person's deadline | One working day; with no answer, it stays as it was |
| Cost for each domain | 40 hours on joining and 18 a month |
| Turned down | Central approval: 1,800 hours. Thirty platforms: nobody can say who saw a tax number |
| Review when | 1 in 10 requests waits more than a day; half of the exceptions approved; fewer than 8 domains |

"With no answer, it stays as it was" deserves attention. The centre's silence must not approve a loosening, nor bring down what works.

## Six pushes, and what each one tests
- **"Why not a bigger central team?"** It tests the sum. "To review everything, 13 people, and the wait grows with each new domain. The same people do more inside the areas."
- **"What if a domain refuses?"** It tests power. "It may choose not to publish. It may not publish outside the floor. If others need its data, the decision goes up to the board, with the cost on each side."
- **"Isn't this automated bureaucracy?"** It tests humility. "It becomes that if the rules only grow. So each has a review date, and is revised if more than half of its refusals are forgiven."
- **"Which tool?"** It tests whether you have criteria. Say what it has to do: one door to the files, inherited labels, a prohibition that beats a permission. The name comes after. [aula:apresentarlake] helps.
- **"How do I know it works?"** It tests measurement. "Time from request to publication, the share that goes to a person, products with more than one reader from outside."
- **"Cut the budget in half."** It tests priority. "I keep the single door, the three rules and the shared register. I postpone fine-grained masking, the dashboard and half of the domains."

## Exercises

::: exercicio 1. Floor or default?
Classify each Raízes rule and say what happens if the centre gets it wrong: (a) data about minors never leaves the domain of origin; (b) tables keep 12 months of history; (c) column names in lower case; (d) a product without an active owner for 30 days stops accepting new readers.
:::

::: solucao
(a) Floor: it protects someone outside the room. If the centre is too strict, a legitimate use is blocked, and there must be an exception route with a deadline.
(b) Default: harvest may need ten years. As a floor, the cost rises for everyone without a reason.
(c) Default, or nothing. If it breaks a join between domains, it applies to the **shared** columns. As a floor, it produces refusals without a benefit.
(d) Floor, with a carefully chosen effect: it stops new readers and does not bring down the old ones.

Whoever marked everything as a floor designed a queue.
:::

::: exercicio 2. The twelfth domain
A neighbouring cooperative has 12 domains, 6 products each, 3 changes per product a month, 2 hours per review and three people with 140 hours. Does reviewing everything fit? At how many domains does it stop fitting, using 80% of capacity? What do you recommend?
:::

::: solucao
That is $12 \times 6 \times 3 = 216$ changes and 432 hours, against 420. It does not fit, by a little. Each domain weighs 36 hours. At 80% of use, $0.8 \times 420 / 36 = 9.3$: up to nine.

The tempting answer is to copy Raízes. The better one starts smaller: automate **only** the changes that break nobody, such as adding a column. If they are half, 216 hours are left, or 51% of use, with no new catalogue and no change of roles. It is a week's work against a year.
:::

::: exercicio 3. The label that flows down
`sales` is internal. `members` is personal. `ranking` joins the two and shows the 50 biggest sellers by name. `summary` adds up `ranking` by state. The owner of `summary` wants to publish it as public. Which class does each inherit? What does the person at the centre need to check before lowering it?
:::

::: solucao
`ranking` inherits personal. `summary` inherits personal, although it holds only totals.

Before lowering: how many people are there in each state? With 50 names across several states, some state will have **one**. That state's total is that person's sales. With the other states grouped as "others", in groups of at least ten, it may come down to internal. Public asks another question: can someone outside compare it with a list that already exists? The decision, the criterion and the date go into the record, and hold only for that way of adding up.
:::

::: exercicio 4. Prove it, or find the mistake
"Since the domain can only tighten, if every domain follows the rule, a report joining two domains never shows something the centre prohibits." True?
:::

::: solucao
For each request on its own, yes: $C \cap D_1$ and $C \cap D_2$ are inside $C$. For the **join**, no. $C$ may allow seeing the list of plots with their location, and allow seeing yield per plot. Whoever joins the two discovers a family's income, which nobody meant to release. The theorem deals with requests one by one, and information combines.

The correction: a rule about combinations, for example "location and yield together are personal", checked when the derived product is published. No list of combinations is ever complete, which is why the review sample looks at derived products first.
:::

::: exercicio 5. The missing incentive
Twelve domains need the rain forecast per plot. Harvest could prepare it in 60 hours and gains nothing from it. Each of the others spends 9 hours on its own. Work out the cooperative's gain. Give three ways to make it happen, with the defect of each.
:::

::: solucao
Without the shared data: $12 \times 9 = 108$ hours. With it, 60. A gain of 48 hours, repeated if the preparation is yearly.

**The centre produces it.** Fast. The centre does not understand rain, and each similar new request will land on it.
**The board commissions it from harvest** and takes 60 hours off its target. It solves the incentive. It requires someone with power to care about rain.
**The 12 pay**, with 5 hours each in lent people. It is fair and laborious to arrange, and whoever does not lend uses it for free.

There is no way out without a defect. An answer that only says "harvest should collaborate" has not understood the problem.
:::

::: exercicio 6. Qualifying: Rede Mandacaru
The network of technical schools, which is fictional, has 22 units, each a domain. A consultancy report says: "mature governance: 97% of products with owner, classification and contract". The ombudsman's office shows that three students saw their own marks on another unit's dashboard. The central team, of three people, approves 91% of the exceptions in under an hour. The average wait is 20 minutes. Eighteen units published nothing in the last quarter. The director asks: "are we doing well?". Answer, with the data you would ask for and the first action.
:::

::: solucao A defensible answer, with comments
**The numbers do not contradict one another.** They measure different things.

**97%** measures filling in. The case of the marks shows that at least one label or one join was wrong with every field full.

**91% of exceptions approved in under an hour** is the most worrying figure. Either the rule refuses what it should accept, or nobody is reading. Ask for 20 exceptions drawn at random and the reason for each approval.

**A 20-minute wait** looks excellent, and has a possible explanation: hardly anyone publishes. Eighteen of 22 units standing still form no queue.

**First action, today:** close the dashboard, tell those who need to be told and call the person responsible for data protection. The deadline and the form depend on the law and the risk. **This week:** follow the label of the marks back to its origin and find where it was lost. **This month:** talk to three of the 18 silent units. Do they have nothing to publish, do they have no people, or have they given up?

**Answer to the director:** "our forms are in order. I do not yet know whether we have protection or use. In 30 days I will bring three numbers: wrong labels in the sample, exceptions that should have been refused and units with someone from outside reading their data".

**Marking criteria.** Dealt with the three people first (2 points). Read the 91% as a warning (2). Linked the short wait to the units standing still (2). Separated form from truth in the 97% (2). Answered the director with what is not known and when it will be (2). Anyone who proposed changing the tool loses a point.
:::

## A small study that fits into a semester
**Question.** Does a refusal that explains how to correct reduce the time to publication, compared with one that only points out the mistake?

**Method.** In a class or a company, set up a check with three rules. Draw, for each person, the message: only the mistake, or the mistake with the way out. Each one publishes four products with planted defects.

**Measure.** Time from the first refusal to approval, and how many people ask for help.

**Threats.** Those who receive the way out ready-made may learn less: include a fifth product, with no message, and compare. Colleagues talk: randomise by team, if you can. With few people, publish the cases one by one, without pretending to be precise.

# lembrar
## What is firm and what is a bet
**Firm, because it is a sum or a proof.** The wait shoots up near full occupation. A permission that is an intersection never loosens. An inherited label leaves no hole in a set without cycles. Reviewing everything by hand does not fit with the numbers at Raízes.

**Reported by those who did it, in interviews and practitioner texts.** Federated governance is the hardest point. The extra work weighs on the domains. There is more talk about catalogues than about keeping contracts.

**A model, waiting for data.** That domains invest little in what serves the others, and that the shortfall grows with their number.

**Not found in this search.** A comparison, with measurements before and after and a similar group, showing that this design delivers more than a good central team. The review of 114 texts cited in the first pass also gathers accounts. Defend the design by the sum in your case, and not by "everyone is doing it".

## The debates that go on
::: debate Should the centre produce data?
Dehghani takes away from the centre the task of certifying and preparing data. Besanson's model puts central preparation in second place, behind perfect incentives for the domains, which he himself considers hard to apply [@besanson2026, p. 15-16]. This lesson's position is in the middle: the centre produces what **everyone** uses and nobody wants to maintain, and publishes that list. If it goes beyond half a dozen tables, the centre has become the warehouse again.
:::

::: debate Start with a strong centre or distribute at once?
Angélil and Migon want the centre first, with responsibility leaving it gradually. The risk is that the leaving never happens, because it depends on the centre letting go. Those who prefer to distribute straight away bet that areas only learn with the problem in their hands. Neither side brings measurements. This lesson's simulation gives a criterion: distribute at the pace the centre can support, and put a **date** on each domain's handover.
:::

## Open problems
::: aberto Finding copies by meaning, and not by shape
The Pernambuco dissertation proposes, as a next step, adding vocabularies and metadata about meaning to the comparison of structures [@oliveira2025, p. 108]. **How to investigate:** take an organisation's catalogue, ask three people to mark pairs that are really repeated, measure the agreement between them and only then compare programs. Threat: if the people do not agree, the program has nothing to get right.
:::

::: aberto How far distributed ownership changes the data
Besanson lists predictions that could fail, such as the link between the number of domains and the cost of integration, and the data that would test them [@besanson2026, p. 16]. **How to investigate:** follow a company that distributes ownership in waves, like the four a month in this lesson, and compare the areas that have joined with those still waiting. Threat: the first to join are usually the best prepared.
:::

## For Monday
1. Count last month's changes and who approved each one. That is your decision surface.
2. Try to read a file in storage without going through the catalogue. If you can, report it before anything else.
3. Take three rules in force and write next to each: floor or default?
4. Draw 20 approved exceptions and read the reason.
5. Ask a domain how many hours a month it spends serving the others.

## What would make this lesson change its mind
A study following similar organisations, some with a central team and others with distributed ownership, that showed the same delivery time and the same quality. In that case, the platform would be a cost with no return, and the recommendation would become a good central team with fewer rules.

It would also change if checking the **truth** of a label became cheap and reliable by program. The person who today decides what loosens could step out of the way in more cases, and the limit of seven domains would rise.
