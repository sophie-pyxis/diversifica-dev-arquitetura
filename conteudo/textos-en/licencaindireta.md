# ideia
## A licence answers three questions, and the fight is usually about the second
The first pass counted documents. Before the sum, pull apart what the word "licence" bundles together: **who may use** the program, **what is counted** to measure that use, and **how much** each unit costs. They are the right, the metric and the tariff. The three usually live on different papers: contract, schedule of definitions and price list.

::: definicao Indirect use, in this lesson
Someone or something benefits from what the ERP does without entering its screen: another system stands in the middle. The **metric** is the unit the contract counts. Indirect use becomes a licence problem when the metric was written for people in front of a screen, and the work started arriving by another route.
:::

Notice that the definition does not say whether you have to pay. That depends on the contract. The Brazilian software law says that the use of software in the country shall be the object of a licence contract [@lei9609, art. 9], and leaves the metric to the parties. That is why "is indirect access charged for?" has no general answer. "Does **my** contract charge for **this** record?" does.

| Metric | What it counts | What it cannot see |
|---|---|---|
| Named person | who is authorised to use it | how much each person uses |
| Concurrent use | how many connections at once | who is behind each one |
| Document created | records born outside | reading, screens, reports |
| Message volume | what went through the pipe | whether the message was any use |
| Capacity | processors, memory | people and records |
| Size of the company | revenue, employees | whether the program is used |

The right-hand column is our own reading, and it is the most useful one. Every metric is blind to something. **The new project nearly always grows in the blind spot of the old metric.** That is what the Manacá website did to the per-user count.

## The same scanner, four suppliers and four answers
Dirceu asked about the scanner. Imagine putting that question to four suppliers. We read the documents on 30 December 2026. They deal with different products, and they change; the table shows the variety, and does not settle your own bill.

| Source | What it says about a system in the middle |
|---|---|
| SAP, use rights, July 2026 | Under the Digital Access licence, people and devices use the ERP through an outside application without a named licence; you pay per document created in the year [@sur2026, items 4.4 and 4.4.2] |
| Microsoft, Power Platform and Dynamics 365 | Pooling, automating or adding a go-between does not reduce the licences. What is required depends on the tables and on whether the person reads or changes data [@msdataverse] |
| Oracle, technology programs | Under the named user metric, devices with no person also count. If there is a concentrator, you count at the front end. Automated copying from computer to computer is allowed without counting whoever stands before it [@oraclebasics, p. 11 and 12] |
| TOTVS, Protheus REST services | Each call can ask for a licence only while it runs. If no licence is free, the reply is error 503 [@tdnlicenca] |

With one supplier, the scanner turns into documents. With another, it turns into people or devices. With another, it competes for a place with whoever is working, and the symptom does not arrive on an invoice: it arrives as an error on the warehouse screen. **Dirceu's question is the same. The architecture that answers it well changes with the contract.**

The TOTVS row deserves a second look, because it mixes licensing with engineering. The on-demand mode has to be switched on in the configuration. Without it, each server worker holds a licence from the moment it starts. With it, TOTVS itself measures 50 to 80 milliseconds more per call and, in its own laboratory, 20% fewer calls served per second [@tdnlicenca, sections 3 and 8]. Saving licences cost time. Anyone choosing from the purchasing spreadsheet alone does not see that price.

## From the seat to the result: why the document became a unit
Selling software per person worked while the work and the screen went together. Nick Bontis and Honsan Chung already noted, in 2000, that vendors were trying to align price with the activities in which the buyer perceives value, and that no perfect generic model exists [@bontis2000]. When websites, robots and sensors began to work by themselves, the count of seats drifted away from value, and from the vendor's revenue.

SAP presented the per-document model in April 2018 and described it as charging by outcome: nine types of document are counted, on creation, and not on reading, changing or deleting [@sapdaap2019, p. 3 to 5]. The company's training page repeats the rule today and adds a detail that changes projects: a bot that acts **beside** a person counts as that person's direct access; a bot that works **alone** needs the per-document licence [@saplearning2026].

There are two honest readings of that change. In the first, the customer stopped guessing how many people touch the system. In the second, the vendor started taking a share of every sale the website makes. Both fit in the same contract, and the difference between them is a number: your volume three years from now.

## Why the seller prefers to offer both sums
Arun Sundararajan modelled a seller of a digital good who can charge by use or by a fixed fee, and for whom **measuring costs money too**. When that cost exists, offering the fixed fee beside the usage tariff always improves profit. In the model, the fixed fee also raises the gain of consumers and the total gain [@sundararajan2004]. Dan Ma and Abraham Seidmann studied the contest between a service charged per transaction and a purchased package, and they advise the former to cut its price per transaction and also the cost of adapting and integrating it [@ma2015].

These are models, with strong assumptions and without audits or old contracts. Even so, they leave a lesson for the table: two tariffs on offer are neither a kindness nor a trap. They are a way of separating customers. **If the salesperson shows you one, ask for the other.** The aim is not to find the better one in general. It is to know the volume at which they cross, and part 4 works that out.

## What this lesson leaves to its neighbours
Choosing between file, call and event belongs to [aula:sapinterface]. What may be extracted, and by which route, belongs to [aula:sapextrair]. Salesforce call limits, which are a quota and not a licence, are in [aula:sfapis]. Promising a minimum spend in exchange for a discount belongs to [aula:compromisso]. Writing the clauses belongs to [aula:clausulas]. What it costs to leave, to [aula:lockin]. Here the question is: **what will this design make the metric count, and who needs to know before it exists?**

Nothing here is legal advice. Architecture describes what the system does, with numbers. What that means under the contract is for the company's lawyer to say.

# imagine
## Where the laundry room is right, and the resident it does not show
**Where it is right.** Nair did not cheat. She used the key she had for work the rule had not foreseen. The manager's questions, half load, automatic rinse, power cut, are almost the same as those of a software contract: item or cover, document generated in a chain, resending.

**Where it misleads.** A wash uses water, soap and a motor. Creating one more record costs the software vendor very little. The price per document does not replace an expense: it divides up a value. That makes it negotiable in a way the water bill is not.

**What it hides.** In the laundry room everyone can see the pile of sheets. In the ERP nobody can. The 40 rooms come in through the cable, under the name of a technical user. One person is missing from the scene: whoever gave Nair the key, two years earlier, without telling the manager. That person turns up in part 6.

# preveja
## "There is a queue between them, so nobody accesses the ERP"
This is the commonest prediction among people who design integrations. The website talks to a message bus, the bus talks to the ERP in the small hours, and the conclusion feels natural: the website's customer never touched the system.

An English court examined that argument in 2017, in SAP against Diageo, which part 6 tells in full. The judge replied that the timing of the exchange has no bearing on whether there was use or access [@diageo2017, § 81]. And she treated the program in the middle as the route by which the indirect access happened [@diageo2017, § 79]. That was **one** contract, under English law. Today's documents show that the answer varies: SAP writes that an application linked through a connector is still treated as directly integrated [@sur2026, item 4.4.3], and Oracle, in the metric quoted, does not require you to count whoever stands before an automated copy between computers [@oraclebasics, p. 12].

So the queue may change the sum, or it may change nothing. The text decides. **A technical component is not a licensing argument until someone finds the clause in which it appears.**

## "Reading is free"
In SAP's per-document model, viewing does not count [@saplearning2026]. The sentence travels without its first half, "in the per-document model", and becomes a general rule. In Diageo's contract, the judge took "access" to mean acquiring visibility of the system or a connection to it [@diageo2017, § 77]: seeing could already count. In Microsoft's world, it depends on the table, on the route and on whether the person reads or changes [@msdataverse].

The official examples teach more than the rule. An automated flow that copies data into a folder, without anyone setting it off, is not treated as sidestepping. If several people upload files and the flow sends each of them an email back, all of them need a licence, because they set the flow off and get value from it [@mspaflow]. The border is not in the cable. It lies in **who causes and who benefits**.

## "We know roughly how much we use"
Anja Lambrecht and Bernd Skiera analysed tariff choices with three sets of consumer data. Many people preferred the fixed fee even while paying more. The opposite mistake, choosing the usage tariff and spending more than on the fixed one, appeared less often and had one main cause: **underestimating one's own use**. That second mistake also made more customers leave [@lambrecht2006].

Those are people choosing plans, not companies signing an ERP contract. Carrying the result across is our own bet. Even so, it points suspicion in the right direction: in a usage bill, distrust the small number first. Three sources of underestimation keep coming back: the system nobody remembered, the large basket that the average hides, and next year.

::: exemplo Test your prediction before measuring
Write on a piece of paper how many outside systems write to your company's ERP, and which of them creates the most records. Ask someone in operations and someone in purchasing for the same guess. Then count. The gap between the three papers is already a result: it shows where the information is stuck.
:::

# rodar
## The number of documents per purchase is a mean, and means lie when the sample is small
Write Manacá's sum with letters. There are $N$ purchases a year. In purchase $i$, system $j$ creates $n_{ij}$ items, and each one weighs $w_j$. The total of documents is $D$.

::: teorema The expected volume
If the purchase is drawn at random from those of the year, then
$$ \mathbb{E}[D] = N \sum_j w_j\, \mathbb{E}[n_j] $$
whatever the dependence between the systems.
:::

::: demonstracao
$D = \sum_i \sum_j w_j\, n_{ij}$ is a finite sum. The expectation of a sum is the sum of the expectations, with or without independence. Every purchase has the same distribution, so the sum over $i$ becomes the factor $N$. The weights are constants and come out of the expectation.
:::

The theorem says what to look for: **one mean per system**, and nothing else. It also warns about what is not allowed. Suppose the scanner writes one record per **batch**, and one item may leave from several batches. Now $n_{stock}$ is items times batches. It is tempting to multiply the two means. But large purchases empty more shelves, and the two quantities grow together.

With the lesson's five purchases, items 1, 2, 2, 3 and 12, and batches per item 1, 1, 1, 1 and 3, the scanner writes 1, 2, 2, 3 and 36 records. The mean is 8.8. The product of the means gives $4 \times 1.4 = 5.6$. The difference is the covariance, and here it changes the decision:

| Assumption about the scanner | Documents per purchase | Packs in the year | Pounds |
|---|---|---|---|
| one record per item | $4 + 4 \times 0.25 = 5$ | 300 | 45,000 |
| product of the means | $4 + 5.6 \times 0.25 = 5.4$ | 324 | 48,600 |
| correct count, per batch | $4 + 8.8 \times 0.25 = 6.2$ | 372 | 55,800 |

The first two fit the budget of 50,000. The third does not. No multiplication is wrong; the mistake is not having asked Dirceu how the scanner writes.

And how many purchases do you need to look at? The program uses an invented list of 100 purchases that imitates a month: many small ones, two of 30 items. It draws samples of different sizes and shows the yearly bill that 90% of them would reach.

import random

purchases = [1] * 22 + [2] * 30 + [3] * 18 + [4] * 11
purchases += [6] * 8 + [9] * 5 + [14] * 4 + [30] * 2
mean = sum(purchases) / len(purchases)
print(f"whole month: mean {mean:.1f}, most common 2")


def spread(size, times=400):
    draw = random.Random(7)
    bills = sorted(
        sum(draw.choices(purchases, k=size)) / size
        for _ in range(times)
    )
    return bills[times // 20], bills[-times // 20]


for size in [5, 50, 500]:
    low, high = spread(size)
    a, b = low * 11.25, high * 11.25
    print(f"{size:3} purchases: from £{a:.0f}k to £{b:.0f}k")

Five purchases estimate nothing: the bill may come out at 18 or at 94 thousand. With 50, you still do not know whether the budget holds. With 500, the whole range fits within 50 thousand.

```svg alt="Three ranges of the estimated yearly bill: with 5 purchases, from 18 to 94 thousand; with 50, from 32 to 58 thousand; with 500, from 40 to 48 thousand. The budget of 50 thousand cuts through the first two" legenda="Each bar runs from the lowest to the highest value that 90% of the samples reached. The dashed line is the budget. Only with 500 purchases does the whole bar sit on one side of it."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">estimated yearly bill, £ thousand</text><text x="58" y="81" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">5</text><rect x="125.8" y="60" width="235.6" height="32" rx="5" fill="#fb8b8b" opacity=".85"/><text x="133.8" y="82" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">18</text><text x="367.4" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">94</text><text x="58" y="133" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">50</text><rect x="169.2" y="112" width="80.6" height="32" rx="5" fill="#facc15" opacity=".85"/><text x="164.2" y="134" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">32</text><text x="255.8" y="134" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">58</text><text x="58" y="185" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">500</text><rect x="194.0" y="164" width="24.8" height="32" rx="5" fill="#34d399" opacity=".85"/><text x="189.0" y="186" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">40</text><text x="233.0" y="186" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">48</text><path d="M225.0 44V216" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 5"/><text x="225.0" y="236" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">budget: 50</text><text x="12" y="260" font-size="15" fill="#a9b7c6" text-anchor="start">on the left, how many purchases were seen</text></svg>
```

The rule behind the picture is that of the error of a mean, which falls with the square root of the sample size. To stay within 5% of the true value 95% of the time, with this list, you would need some 2,280 purchases, about two weeks of the website. **If the record exists, do not take a sample: count the whole month.** Keep sampling for what has to be seen by eye, such as the scanner's batches.

::: limite The draw assumes a world standing still
The sum treats purchases as independent draws from the same urn. December does not come out of March's urn, and a large customer who arrives in July was not in it. Measuring last month well does not predict the year. It predicts last month.
:::

## Where the two tariffs cross
At Manacá, one purchase costs 5 documents at 15 pence: 75 pence. A customer with a login would cost £60 a year. The sums cross at $60 / 0.75 = 80$ purchases per customer per year, the number the lesson uses as a trigger.

The mean is 25, so documents win. Now look inside the mean. Suppose 200 large customers buy 120 times a year, and the other 2,200 share the remaining 36,000 purchases. If the contract let you choose **customer by customer**, the large ones would cost £12,000 per user, instead of £18,000 per document, and the rest £27,000. Total: 39 thousand, not 45.

$$ \sum_c \min(60,\; 0.75\, f_c) \;\le\; \min\Big(\sum_c 60,\; \sum_c 0.75\, f_c\Big) $$

The inequality always holds: the minimum of each term never exceeds the term. In plain words: whoever can mix never pays more. That is why the contract tends to forbid it, and the ban sits on one line of the metrics schedule. Look for it. Look too for the cost of running two rules, which the formula ignores.

## How many packs to contract when the year is uncertain
A per-document contract is hardly ever a straight line. There is a pack paid in advance and a price for whatever goes over. Lambrecht, Katja Seim and Skiera studied that tariff among internet customers: the more use varies, the higher the expected bill, and this pushes people towards large allowances. In that market, uncertainty lowered the consumer's gain and raised the seller's revenue [@lambrecht2007].

How much to buy is the newsvendor problem, proved in [aula:compromisso]: with a pack at $c$ and overage at $p$, contract until the chance of going over falls to $c/p$. The program applies the rule to six possible volumes, with invented chances and overage charged at four prices.

demands = [240, 270, 300, 330, 360, 420]   # packs in the year
chances = [10, 20, 30, 20, 15, 5]          # in %
PACK = 150


def expected(bought, overage):
    total = 0
    for demand, chance in zip(demands, chances):
        short = max(0, demand - bought)
        cost = bought * PACK + short * overage
        total += cost * chance
    return total / 100


for overage in [180, 225, 450, 900]:
    bills = {q: expected(q, overage) for q in demands}
    best = min(bills, key=bills.get)
    print(f"overage at {overage}: contract {best} "
          f"and expect to pay {bills[best]:.0f}")

The most likely volume is 300. If overage costs only 20% more, it pays to contract **less** than that and settle the difference when it comes. If it costs six times more, contract 360 and accept a surplus. The price of overage, which appears in small print, changes the purchase as much as the price of the pack. In many proposals it is not even written down: it comes as "to be agreed". In that case the sum has no solution, and the whole risk is yours.

There are two things the formula does not see. A company with a budget closed until July suffers more from £5,000 to pay in May than from £5,000 left over in December. And going over the contracted amount tends to open a conversation that brings in the supplier's other business.

## When the metric is "at the same time", the sum is about queues
Suppose now that Manacá used an ERP in which each call holds a licence while it runs, as in the on-demand mode described by TOTVS [@tdnlicenca]. The year's volume stops mattering. The busiest minute matters.

Little's law, proved in [aula:little], gives the mean occupancy: arrivals per second times duration. At the peak, 20 calls a second, each lasting 0.4 seconds, occupy 8 licences on average. Adding 80 milliseconds per call to ask for the licence and give it back, that is $20 \times 0.48 = 9.6$.

Contracting 10 looks like enough, and it is not. Eight or nine is the **mean** at the peak, and arrivals come in fits and starts. If calls arrive at random and whoever finds no licence gets an error at once, Erlang's formula for loss systems applies:

$$ B(c, a) = \frac{a^c / c!}{\sum_{k=0}^{c} a^k / k!} $$

where $a$ is the mean occupancy and $c$ the number of licences. With $a = 9.6$, ten licences refuse 19.6% of the calls at the peak; fourteen refuse 4.7%; eighteen, 0.5%.

Three architecture decisions move that number without talking to the supplier: shortening the call, taking out of the peak whatever can wait, and treating error 503 with a retry spaced out in time. The third has a limit. If everyone tries again at the same moment, the peak grows. And the person who pays for the retry is Dirceu, with the scanner frozen in his hand.

## Resending weighs less than people say, until someone reloads a month
In the lesson, redoing 12,000 orders cost £7,200. What about accidental resending? If 2% of the website's purchases are sent twice without protection, that is $60{,}000 \times 0.02 \times 4 = 4{,}800$ documents, or £720 a year. It is not much. The big damage lies elsewhere: 1,200 duplicate orders, with goods picked and customers annoyed.

Licensing really comes in on two occasions. The first is the **reload**: the integration fails for a month, and someone resends everything to be safe. That is 25,000 documents in one go, £3,750. The second is the **loop**: an order that saves and returns an error, tried again every five minutes from Friday to Sunday, creates 576 copies. How to avoid both is in [aula:sapidoc] and in [aula:casoerpcrm]. Use the licence as one more reason, and not as the main one.

# linhas
## Line 1: the weights are the part of the contract that looks most technical
The lesson's program begins with a dictionary: an order is worth 1, stock is worth 0.25, an invoice is worth 1. The weights are invented. In SAP's document of July 2026 there are nine types, and the table fits in the palm of a hand [@sur2026, items 4.4.2 and 17.5]:

| What is counted per item or record | Weight |
|---|---|
| Sales, purchasing, invoice, manufacturing, quality, service and maintenance, working time | 1 |
| Material movement and financial posting | 0.2 |

A weight is a pricing decision with the face of physics. Whoever proposes it usually has a reason: stock movements are many and each is worth little. That is fair. And it creates an effect that architecture needs to know: **the same fact costs five times more or five times less depending on the type in which you record it.** Goods leaving, recorded as a material movement, weigh 0.2. If the team models it as a service order, it weighs 1.

This does not entitle anyone to choose the type by its price. A posting in the wrong place costs audit, tax and closing. It entitles you to ask, when two designs serve the business equally well, which of them the metric treats better.

## Lines 3 and 4: the list nobody holds in full
Two lines of the program stand for the website and the scanner. In a real company there are ten, twenty. Joana spent an afternoon with Dirceu and with finance, and Manacá's list ended up like this. The numbers are still invented.

| Who writes or reads | What it does in the ERP | Items a year | Documents |
|---|---|---|---|
| Web shop | creates an order | 240,000 | 240,000 |
| Warehouse scanner | creates a stock movement | 240,000 | 60,000 |
| Stock-count adjustment, from an uploaded spreadsheet | creates a movement | 9,600 | 2,400 |
| Bank file | creates a financial posting | 60,000 | 15,000, if the weight is 0.25 |
| Board dashboard | reads | 0 created | 0 |
| Carrier's website | reads and changes the status | 0 created | 0 |

Total: 317,400 documents, or 318 packs: £47,700. It still fits. But the slack of 11% became less than 5%, with two rows nobody had mentioned. The budget did not change, the website did not sell more, and the decision became far more fragile.

```svg alt="Two columns of packs. The first has 240 from the shop and 60 from the scanner, 300 in all. The second gains a thin slice of 17 on top and reaches 318, almost touching the budget line at 333" legenda="The yellow line is what £50,000 buys. The pink slice is two integrations nobody had mentioned. It looks thin; what it eats is the slack."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">packs a year</text><rect x="70" y="113.2" width="104" height="148.8" fill="#6aaeff" stroke="#0f1419" stroke-width="1"/><text x="122" y="192.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">shop</text><rect x="70" y="76.0" width="104" height="37.2" fill="#34d399" stroke="#0f1419" stroke-width="1"/><text x="122" y="99.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">scanner</text><rect x="236" y="113.2" width="104" height="148.8" fill="#6aaeff" stroke="#0f1419" stroke-width="1"/><text x="288" y="192.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">shop</text><rect x="236" y="76.0" width="104" height="37.2" fill="#34d399" stroke="#0f1419" stroke-width="1"/><text x="288" y="99.6" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">scanner</text><rect x="236" y="65.2" width="104" height="10.8" fill="#f472b6" stroke="#0f1419" stroke-width="1"/><text x="122" y="70.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">300</text><path d="M50 55.5H388" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="12" y="60.5" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">333</text><text x="350" y="77.2" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">318</text><text x="122" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">the first list</text><text x="288" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">the whole list</text><text x="200" y="310" font-size="15" fill="#f472b6" text-anchor="middle">pink: stock-count sheet and bank file</text></svg>
```

Three questions find what is missing from that list, and none of them is about licensing. **Who holds a technical password to the ERP?** Security knows. **Which file does someone upload every month?** Finance knows. **What stops if the network goes down at ten in the morning?** The warehouse knows.

The bank row holds an honest doubt: the lesson's invented contract did not give the weight of a financial posting. Joana did not guess. She wrote "if", and the question went to Otávio with a date.

## Lines 5 and 9: "born by itself" is a sentence about who commands the sequence
The invoice does not add up because the ERP creates it from the order. In SAP's text, the exclusion has three conditions: the processing is **automated**, it happens **inside the ERP**, and what results is a document of **another type** [@sur2026, item 4.4.2]. Take one away, and the sum may change.

Now look at a very common architecture decision. The website team wants to control the whole process. Instead of creating the order and letting the ERP carry on, an outside program commands each step: it creates the order, creates the shipment, creates the invoice.

```svg alt="Two flows. In the upper one the outside system asks for the order, and shipment and invoice are born in a chain, dashed. In the lower one it asks for all three, and all three are yellow" legenda="The three records exist in the ERP in both cases. Follow the yellow arrows: they are the commands that came from outside. Under this lesson’s rule, the origin of the command decides what enters the count. Confirm it in your own contract."
<svg viewBox="0 0 400 394" font-family="system-ui"><rect width="400" height="394" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">The ERP carries on by itself</text><rect x="12" y="42" width="376" height="34" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="200" y="65" font-size="15" fill="#f9a8d4" text-anchor="middle" font-weight="700">outside system</text><rect x="12" y="116" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="68" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">order</text><path d="M68 76V106" stroke="#facc15" stroke-width="2.5"/><path d="M61 104h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M68 76V112"/></circle><rect x="144" y="116" width="112" height="40" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">shipment</text><path d="M124 136h9" stroke="#94a3b8" stroke-width="2.5"/><path d="M132 129v14l11-7z" fill="#94a3b8"/><rect x="276" y="116" width="112" height="40" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">invoice</text><path d="M256 136h9" stroke="#94a3b8" stroke-width="2.5"/><path d="M264 129v14l11-7z" fill="#94a3b8"/><text x="200" y="184" font-size="15" fill="#a9b7c6" text-anchor="middle">1 outside command: 1 type counts</text><text x="12" y="222" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">The outside system commands it all</text><rect x="12" y="236" width="376" height="34" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="200" y="259" font-size="15" fill="#f9a8d4" text-anchor="middle" font-weight="700">outside system</text><rect x="12" y="310" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="68" y="336" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">order</text><path d="M68 270V300" stroke="#facc15" stroke-width="2.5"/><path d="M61 298h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M68 270V306"/></circle><rect x="144" y="310" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="336" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">shipment</text><path d="M200 270V300" stroke="#facc15" stroke-width="2.5"/><path d="M193 298h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 270V306"/></circle><rect x="276" y="310" width="112" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="332" y="336" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">invoice</text><path d="M332 270V300" stroke="#facc15" stroke-width="2.5"/><path d="M325 298h14l-7 11z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M332 270V306"/></circle><text x="200" y="378" font-size="15" fill="#a9b7c6" text-anchor="middle">3 outside commands: 3 types may count</text></svg>
```

Under the lesson's rule, the second version writes 240,000 invoice items from outside. That makes 540,000 documents with the scanner, or £81,000 instead of 45. The records in the ERP are the same. **What changed is who gave the order.** This reading is ours, and it is exactly the kind of sentence to confirm in writing before choosing the design: "if our system triggers the creation of the invoice, does it count?".

The choice between letting the ERP chain the steps and orchestrating from outside has better reasons than licensing. Orchestrating outside gives visibility and allows you to stop halfway. Chaining inside uses rules that already exist. The point is that the decision has a price that does not appear in the diagram.

## Line 8: with no origin recorded, the sum belongs to whoever measures
The program's loop goes through three pieces of information: type, origin and quantity. Every ERP has the first and the last. The middle one, the origin, exists only if someone recorded it.

When every integration comes in under the same technical user, the record says "created by INTEGRA01", full stop. Nobody can show that 40,000 items came from a test, or that the dashboard only reads. When the time comes to discuss the number, whoever has no data of their own argues with the other side's data.

The design that solves it is not glamorous: **one technical user per system**, with a name that says what it is; the identifier of the original operation stored in the document; and a monthly query that adds up items created by type and by user. The same measure helps security, because each user gets only the permission it needs, and helps whoever is on call, because it shows where the wrong record came from. Licensing is the third reason.

SAP has a technology that marks the origin across systems, and reports to follow consumption; the name of the report changes with the edition [@saplearning2026]. In 2019, the company itself warned that the measurements were **estimates** and that deciding how many documents to license was the customer's responsibility alone [@sapdaap2019, p. 9]. That is a sentence to read twice: the tool is theirs, and the risk is yours.

## Who counts also decides
The rule says what is counted. Another clause says **who** counts, with what tool and how many times. In Diageo's contract, the customer ran SAP's tools and handed over the result, once a year and at most three times in two years. If it did not, it gave the vendor reasonable access. Each side bore its own costs [@diageo2017, § 22].

Notice what was agreed there and what was left out. There is frequency, tool and cost. There is nothing about what to do when the tool cannot see the use under discussion. That is what happened: the reports were delivered, and the dispute over the two new systems required other information [@diageo2017, § 104].

Read your own clause with four questions. Does the measurement use data that we can see too? How long do we have to check and to object? Is the department that measures the same one that sells? And what leaves the company along with the report? The last one tends to slip by. A usage report may carry people's names, and then security and whoever looks after personal data join the conversation before it is sent.

## Line 12: the year you multiply is not the year that will come
The program multiplies by 60,000. For the conversation with the supplier, three volumes say more than one: today, the one sales expects, and double. Next to each, add **who** is able to change it:

- purchases a year: sales and marketing;
- items per purchase: the website team, when it creates a bundle or a free gift;
- records per item: whoever configures the scanner;
- systems linked: anyone with an approved project.

Only the first row usually appears in the forecast. The other three are internal decisions, taken by people who have never seen the contract. An alert at 80% of the contracted volume helps, as long as it reaches someone who can act, and not a mailbox. Michael Grubb's theory of bill shock is a reminder that an alert affects the price as well: when the surprise earns money, forcing a warning changes the tariff on offer, and the outcome for the customer depends on how far they were already mistaken [@grubb2014]. In your company, do not wait for the warning to come from outside.

## The twelve questions of the counting rule
This sheet is attached to the contract, answered by the supplier. It is a list from this lesson; the lawyers cut and add.

1. What is a document: the cover, the item or the event?
2. Which types count, and with what weight?
3. Does whatever the system generates from another document count? And when the command comes from outside?
4. Do reading, changing, cancelling and deleting count?
5. Do test, training and backup environments count?
6. Do resending, initial load and migration count?
7. Does an item split into batches, instalments or deliveries count once or several times?
8. Are a bot acting with a person beside it and a bot acting alone treated the same?
9. Who measures, with what report, and who else may run it?
10. What happens on going over: price, deadline, and what does **not** happen, such as back-charging?
11. When does the counting year begin? Does a surplus carry over to the next year?
12. If the supplier's public rule changes, does the one at signature apply, or the new one?

The last looks like a detail. SAP's public document is numbered, and the version we read is the seventh of 2026 [@sur2026]. A contract that points to "the current rule" changes without anyone signing again.

# quebre
## SAP against Diageo: what was asked for, what was decided and what the press reported
Diageo, a drinks manufacturer, used SAP's ERP with a licence per named person. Around 2012 it put two new systems live on Salesforce's platform. In one, its sales representatives recorded visits. In the other, bars and distributors placed orders by themselves, instead of phoning the call centre. Both talked to the ERP through an integration program made by SAP itself, for which Diageo was already paying according to message volume [@diageo2017, § 5 to 9 and 50 to 55].

SAP asked for £54.5 million in additional licences and maintenance. It was common ground that, up to November 2015, Diageo had already paid between £50 and £61 million [@diageo2017, § 8 and 37]. The hearing dealt with **liability only, and not with the amount** [@diageo2017, § 10].

| Point | What the parties argued | What the judge decided |
|---|---|---|
| Who may use it | Diageo: the licence for the integrator was the way in. SAP: only a named person | only a named person; the integrator is an extra (§ 45 and 49) |
| Customers ordering on the portal | Diageo: it was the same as phoning | it was not. On the phone, the one using the system was the operator, who had a licence (§ 80) |
| Representatives on visits | SAP: they use the ERP | only when they log in to record a returned keg; not when they read material prepared by colleagues (§ 98) |
| Category | SAP: professional user | no category fitted the customers; the amount to be worked out from SAP's price list (§ 89 to 91) |
| Hiding the use | there was a dispute over the information given | Diageo did not hide the integration, and SAP did not prove that breach (§ 103 to 107) |

The paragraphs are those of the judgment [@diageo2017]. SAP won the main point: those customers and representatives were using the system without authorisation. It did not win everything. And there is no order in that judgment to pay £54.5 million: the amount was left for later. A 2018 news report wrote that the company had been ordered to pay 54.5 million, and in dollars [@register2018]. The judge's text does not say that. **Read the judgment before quoting the case in a meeting.** In this search we found no public decision on the final amount.

```svg alt="A board with four interactions. A bar ordering on the portal and a rep logging a keg: yes, they used the ERP. A rep reading a report and a bar phoning: no. Below, a note that the amount was not decided" legenda="The same person appears on both sides: the rep counts when recording, and does not count when reading material prepared by someone else. The right-hand column sums up the 2017 English decision on that contract, paragraphs 79, 80 and 98."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">the interaction</text><text x="388" y="26" font-size="15" fill="#a9b7c6" text-anchor="end">used the ERP?</text><rect x="12" y="42" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="68" font-size="15" fill="#e6edf3" text-anchor="start">bar orders on the portal</text><rect x="290" y="42" width="98" height="42" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="339" y="68" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">yes</text><rect x="12" y="94" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="120" font-size="15" fill="#e6edf3" text-anchor="start">rep logs a returned keg</text><rect x="290" y="94" width="98" height="42" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="339" y="120" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">yes</text><rect x="12" y="146" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="172" font-size="15" fill="#e6edf3" text-anchor="start">rep reads a report</text><rect x="290" y="146" width="98" height="42" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="339" y="172" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">no</text><rect x="12" y="198" width="266" height="42" rx="8" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="24" y="224" font-size="15" fill="#e6edf3" text-anchor="start">bar phones the call centre</text><rect x="290" y="198" width="98" height="42" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="339" y="224" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">no</text><text x="200" y="274" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">amount to pay: not decided there</text></svg>
```

Three lessons survive the English border, with the warning that another contract and another law may lead to another result:

- **The contract dated from 2004, and the question from 2012.** The judge herself noted that cloud portals were not generally available when the categories were written [@diageo2017, § 84]. Old words judged a new design.
- **The design decided parts of the case.** Representatives who received ready-made reports stayed out; when they recorded something, they were in. The border followed each interaction, one at a time.
- **"It made commercial sense" did not rescue the argument.** Diageo said that licensing everybody would be absurd. The answer was that, where the words are clear, there is no room for that [@diageo2017, § 48].

In Brazil, too, the starting point is the text, with reading rules of its own. The Civil Code says that a transaction should be given the meaning confirmed by the parties' later behaviour, and the one most beneficial to whoever did not draft the clause, if the drafter can be identified. In a standard-form contract, an ambiguous clause is read in favour of the party that adhered to it [@cc2002, art. 113, § 1, and art. 423]. Between companies, the law also presumes that contracts are balanced until concrete evidence shows otherwise [@cc2002, art. 421-A]. How this applies to your case is a question for a lawyer. In this search we found no Brazilian ruling on indirect access to an ERP.

## Six hundred million that nobody judged
In February 2017, SAP started an arbitration against a company in the AB InBev group, over direct and indirect use without proper licences. The claim exceeded 600 million dollars, and the parties settled on 30 June of the same year, without public details [@register2018].

What does that case prove about the clause? Nothing. Arbitration publishes no reasoning, and a settlement does not say who was right. It proves something else: the size of a **claim** is already a fact for the board, even if the amount paid is zero or half. When someone uses those two numbers as if they were "the price of indirect access", separate them: one is a claim without a judgment, the other is a claim with liability recognised and the amount left open.

## The new rule answered one question and opened others
After the two cases came the per-document model. SAP user groups praised the separation between those who sell licences and those who audit, and pressed for a guarantee that nobody would pay more for the same use. They recalled that many customers had connected systems in good faith, sometimes with help from SAP's own staff [@register2018].

Two years later, a survey published in the German magazine E3 found 12% of participants with a per-document contract, and about half with no agreed rule on indirect use at all. The doubt most often mentioned was transparency: they did not know what was counted or how [@e32020]. Read it with three reservations. The authors are founders of companies that sell licensing services. The article does not say how many people answered. And it dates from 2020.

A German law firm went further and wrote that charging for indirect use, in a good part of the cases, runs against that country's copyright law and its rules on standard clauses. The same note reports that the association VOICE took a complaint to the competition authority in 2018 [@noerr2019]. It is one firm's opinion, in 2019, and not a ruling. We did not find the outcome of the complaint in this search.

What do you do with a debate that has not finished? Treat the rule as **negotiable and dated**. Whoever signs today can ask for the text at signature to hold until the end of the term.

## Five savings that turn out expensive
Every metric invites people to work for it. The general subject lives in [aula:goodhart]. Here is what shows up in ERP integration:

| Idea | What it seems to save | What happens |
|---|---|---|
| One technical user for all | "a single licence" | for SAP, Microsoft and Oracle, the middle of the road does not erase whoever stands behind it, with each text's exceptions; and the origin vanishes |
| Merging the day's purchases | 240,000 items become 15,000 | someone has to keep, outside the ERP, what each restaurant bought |
| One generic "sundries" item | each order counts as 1 | stock, cost and invoice lose the product |
| Not recording small movements | fewer documents | the stock no longer matches, and the stock count sends the bill |
| Retyping by hand | nothing created "from outside" | typing errors, and good people doing a machine's work |

The second idea was assessed and turned down in the lesson, with a sum. The other four are usually adopted with no sum at all, in a corridor conversation. The criterion we propose: **a design change made because of the licence is acceptable when the person who uses the data would say yes without knowing about the licence.** Changing the order instead of cancelling and redoing it passes that test. The "sundries" item does not.

## Who pays when the ambiguity stays
A vague clause does not harm everyone equally. In 2020, the authors of the E3 survey observed that answers about indirect use nearly always came in one-to-one conversations with the salesperson, and that these side agreements distort the market and put the small customer at a disadvantage [@e32020]. The opinion comes from people who sell consultancy. The mechanism is plausible all the same: whoever has a lawyer and a large volume gets a letter of clarification, and whoever does not gets "don't worry".

There are three more who are seldom in the room:

- **The supplier of the outside system.** The scanner's manufacturer loses the sale if every reading costs a document, and may never learn why.
- **Those who operate.** If the company decides to save on records, it is in the warehouse that someone goes back to writing on paper.
- **The next team.** It inherits shared users and "sundries" items without the conversation that explained them.

The cheap way out is the same for all four: write it down. An email reply from the salesperson helps to remember what was said. What counts as contract, and who may speak for the supplier, is a question for the lawyers.

## Paying out of fear is a loss too
So far the mistake has been paying too little. Brazil's Federal Court of Accounts looked at the other side in 2018, in an audit of large software manufacturers. It reported ERP licences bought jointly by a state-owned energy group that went unused, because the implementation projects were suspended [@tcu2018, § 161]. And it recorded, in the same audit, that the centralised negotiation had, according to the group itself, brought the value of the licences down from 180 to 35 million reais [@tcu2018, § 357]. The price fell, and part of what was bought cheaply was not used. Both things are true.

In the United States, the audit office of Congress examined six federal agencies and concluded that none had complete guidance for identifying and handling the impact of restrictive licences in the cloud [@gao2024]. A master's dissertation at the Naval Postgraduate School interviewed people from six military and civilian organisations and came close to the same idea by another road: discovery tools help you to see what exists, and on their own they do not solve licence management [@hughes2022]. These are small samples from the public sector. They suggest that the problem is seldom the lack of a program that counts. It is the lack of someone whose job is to ask.

## The scanner was already writing before the contract existed
Joana was closing the list when she asked Renan, from development, for the date the scanner went live. The answer came by message, at 6.40 p.m.: "April 2024. there are 14 devices. all with the user DEPOSITO01. can I call you?"

The contract in force is still the old one, per named person. There is one licence for DEPOSITO01. There are fourteen people using it.

Renan calls. That April, the stock count had gone wrong two weeks running. The manager at the time asked for the scanner working in nine days. Renan asked about the user, heard "use one, we'll see to it later", and later nobody did. He was praised at the all-staff meeting. "If this becomes a problem, the name on it is mine."

Célia, from purchasing, is ten days away from signing the new contract. When Joana tells her, she goes quiet for a while. "Will you do me a favour? Don't send me this by email." It is not bad faith. She has been negotiating for four months, has secured a good price and knows that a supplier with that information on the table changes tone. Otávio, who hears little and asks well, has already requested "the history of volumes from the warehouse".

Joana has three answers in her head, and all of them can be defended.

**Sign first, talk later.** The new contract settles the future, and perhaps nobody will ask about the past. It protects the price. It leaves four people keeping a secret that is recorded, with date and time, in a system the supplier is able to measure. And it leaves Renan alone with it.

**Tell Otávio today.** It is clean and quick. It is also deciding, without a mandate, a matter that belongs to the company. Joana does not know what the old contract says about reporting use. There may be an obligation. There may be a right way of doing it.

**Take it to the lawyers and the board this week, with the size of the exposure in writing.** It costs Célia the idea of signing on the 10th. It costs Renan an uncomfortable meeting. And it takes a decision that is not technical out of the hands of the person who counts documents.

Joana chooses the third and does two things before the meeting. She works it out: thirteen more licences, £1,200 a year each, two years, £31,200. It is an invented number that fits in one sentence, and the fear was far bigger than it. And she calls Renan: "I'm going to present it as 'the company connected the scanner in nine days, with no rule about users'. That is what happened. I want you in the room to explain what to change. If someone asks who decided, is the manager's instruction in the ticket?" It is.

That night Célia writes again: "what if we swapped the users now and cleaned up the history?" Here there are not three answers. Separating the users from now on is good. **Deleting or touching a record after discovering a problem turns a doubt about a contract into something else, much worse.** Joana says so in those words, by phone, and suggests that Célia ask the lawyer before changing any record.

The silence of nearly everyone in this story has been studied. Frances Milliken, Elizabeth Morrison and Patricia Hewlin interviewed 40 employees. Most had at some point not taken a concern to their manager. The reason given most often was the fear of being seen in a negative light and, with that, damaging relationships they valued [@milliken2003]. It is a small sample, based on memory. It describes Renan with uncomfortable precision: he did not keep quiet for money.

There is also the English case. There, the contract required the customer to report use beyond what had been agreed [@diageo2017, § 19]. And the judge accepted that Diageo had not hidden the integration [@diageo2017, § 103]. That did not free it from owing licences, and it helped on another point: SAP was unable to prove that the customer had breached its duty to give information for checking [@diageo2017, § 107]. Transparency is not acquittal. It is one accusation fewer.

::: exercicio Write the paragraph Joana takes along
In up to six lines, for the board and the lawyers: what happened, what is known, what is not known, the size and the decision requested. Do not name anyone on paper. Then write, in two sentences, what you would say to Renan before the meeting.
:::
::: solucao
"Since April 2024, 14 warehouse scanners have been writing to the ERP under a single technical user, created while the stock count was being recovered. The contract in force is per named person. The difference, if each device requires a licence, would be £31,200 over two years. We do not know whether the contract counts devices or people, nor whether there is a duty to report. We ask the lawyers for that reading by Thursday, and the board to let the signature of the new contract wait for it. No record will be changed."

To Renan: "You will be in the room, and the subject is the nine-day deadline, not you. If there is something I don't know that makes this worse, tell me now, and I will bring it along."

**Marking, from 0 to 5.** Separates fact, sum and doubt (2). Asks for a decision with a date (1). Says that nothing will be deleted (1). Does not expose the person on paper and speaks to him first (1). Whoever states that the company "owes" or "does not owe" loses two points: nobody in the room knows that yet.
:::

What Joana loses: for two weeks Célia speaks to her only as much as is strictly necessary, and the end-of-quarter discount does not come back. It is a real price. She pays it in relationship, not in money, and it will take a coffee and some time.

**One step up.** A principal reads the scene and sees a gap in the process: no project at Manacá asks "what does this create in the ERP, and in whose name?" before going live. A director sees further, because the beginning of the story is hers. She praised nine days at an all-staff meeting and did not ask how. Everyone there learnt what earns praise. If she wants to hear about the next problem in nine days, and not in two years, the praise that is missing is for Joana, at the same meeting, with the subject said out loud.

# agora
## The counting sheet, filled in
One page per contract, with an owner and a date. This one is Manacá's. Everything is invented.

| Question | Answer |
|---|---|
| Which metric applies today? | named person, until the signature; document created, afterwards |
| Where is it written? | schedule B, item 3; read on 12 March by Joana and the lawyers |
| Who writes from outside? | shop, scanner, stock-count spreadsheet, bank file |
| Documents per purchase, and where did the number come from? | 5; the whole of February, 5,120 purchases |
| Volume: today, expected, double | 317,000, 365,000, 635,000 |
| Slack up to the budget | 15 packs, less than 5% |
| What multiplies without warning? | batches in the scanner; invoices commanded from outside; reloading |
| Who gets the 80% alert? | Joana, Célia and the owner of the website |
| Open doubts | weight of the financial posting; test environment |
| What is known about the past? | with the lawyers, on a separate paper |

There is a reason for the last row. A working sheet gets passed around. The assessment of a possible debt should not travel with it.

## The decision on record, with what would overturn it
The sheet says how much. It remains to say **why this way**, for whoever arrives in two years. Manacá wrote this in the decision record, in the format of [aula:adr]:

**Decision.** The website creates the order and stops there. Shipment and invoice are created by the ERP, from the order. Changing an order uses the change function, and never a cancellation followed by a creation.

**Reasons, in order.** One: the credit and tax rules are already in the ERP, and repeating them outside would create two versions. Two: the order's history stays whole. Three: under the counting rule as signed, an invoice commanded from outside would cost another £36,000 a year.

**What we lose.** The website cannot hold back the invoice when the customer asks to wait. Sales asked for that and heard no. It is noted, with the name of the department.

**It falls if:** the contract changes metric; sales proves that holding back the invoice is worth more than £36,000; or the ERP offers a standard way of pausing.

The order of the reasons matters. If the licence came first, the decision would die with the contract. As it comes third, the next architect can take out the line and see whether the rest still stands.

## Four weeks, one person, half time
1. **Week 1. Gather the papers.** Contract, amendments, metrics schedule and the public rule in the version quoted. If you cannot find them, ask purchasing, and not the supplier.
2. **Week 1. Ask security for the list of technical users** in the ERP, with date of creation and last use.
3. **Week 2. Follow five operations from start to finish**, sitting beside whoever does them: a sale, a purchase, a return, a stock count, a payment. Write down each record and who created it.
4. **Week 3. Count a whole month** by type and by technical user. Compare it with what you wrote down. Whatever does not match is the best part.
5. **Week 4. Write the sheet and three volumes**, and take them to purchasing and to the lawyers before any conversation with the supplier.

If week 2 turns up a use that the current contract may not cover, stop the plan. Take it to the lawyers, without changing any record, and only then carry on.

## When none of this is worth doing
If the ERP is rented at a price per company, and no schedule mentions documents, technical users or connections, half an hour of reading and one written question will settle it. If the contract is by capacity, the people who need to measure are in infrastructure. And if the company has three integrations and 500 orders a month, the bill probably fits in the smallest pack: spend the time on protection against repeats, which protects the customer.

## A conversation with Otávio, without games
Purchasing leads. Architecture is there so that technical questions get technical answers. A good opening, in one minute:

"We measured the whole of February. It is 5 documents per purchase, made up like this. We have brought twelve questions about the counting rule and we want the answers as a schedule. We have also brought three volumes, and the price that interests us is the overage, because it decides how much we contract. Which report do you use to measure? We want to run the same one."

What that speech does not do: it does not hide a past use, does not announce it without a mandate and does not pretend that the measuring is a courtesy. If Otávio asks about the history, the honest answer is "that part is with our lawyers, and they will talk to you by Friday". It is true, and it has a date.

Otávio has a target, a manager and a quarter too. A supplier who answers the twelve questions in writing is giving up an ambiguity that favoured him. Acknowledge that out loud. It is a good deal for both sides, and the kind of gesture people remember at renewal.

## Exercises
::: exercicio 1. Does it count or not?
Use the lesson's rule: an item created from outside counts; reading, changing, deleting and whatever the ERP creates by itself from another type do not. Say whether it counts, does not count, or what you still need to ask: (a) the website shows the stock balance; (b) the website changes the quantity of an item already ordered; (c) the customer adds a product to the order; (d) a bot opens the ERP screen, with Lúcia's password, while she has lunch, and types in 40 orders; (e) the test environment receives a copy of March's orders.
:::
::: solucao
(a) Does not count: it is reading. (b) Does not count: it is a change. (c) Counts: an item was born. (d) You still need to ask. The record looks as if Lúcia made it, and she was not there; SAP's page, for example, distinguishes a bot with a person beside it from one without [@saplearning2026]. And there is a problem that comes before the licence: her password is inside a program. (e) You still need to ask: it is question 5 on the sheet.

**Marking:** one point per item. In (d), the point goes only to whoever notices the password as well.
:::

::: exercicio 2. The hidden covariance
Four purchases have 1, 1, 2 and 8 items. Per item, the scanner writes 1, 1, 1 and 4 records. The stock weight is 0.25. Work out the documents per purchase in three ways: assuming one record per item, multiplying means and counting correctly. How much does the second sum hide, over 60,000 purchases?
:::
::: solucao
The mean number of items is 3. The mean number of records per item is 1.75. One per item: $3 + 3 \times 0.25 = 3.75$. Product of the means: $3 + 5.25 \times 0.25 = 4.3125$. Correct: records 1, 1, 2 and 32, mean 9, and $3 + 9 \times 0.25 = 5.25$. The second sum hides $0.9375 \times 60{,}000 = 56{,}250$ documents, 57 packs, £8,550. **Marking:** the three sums (3), the difference over the year (1), saying that the reason is that a large purchase leaves from more shelves (1).
:::

::: exercicio 3. Mixing tariffs
At Manacá, 300 customers buy 100 times a year and 2,100 customers share the remaining 30,000 purchases. How much would the company pay by document only, by user only and by mixing? What would make you refuse the mix even though it is cheaper?
:::
::: solucao
Document only: $60{,}000 \times 0.75 = 45{,}000$. User only: $2{,}400 \times 60 = 144{,}000$. Mixing: $300 \times 60 = 18{,}000$ plus $30{,}000 \times 0.75 = 22{,}500$, a total of 40,500. A saving of 4,500 a year. Refusing can be defended: someone has to keep the list of who is large, prove at every measurement that those customers did not enter the document count and review the list each year. One day's work a month costs more than that in many companies. **Marking:** three sums (3), cost of running it (1), asking whether the contract allows it (1).
:::

::: exercicio 4. The price of overage
A pack costs 150. The year's volume may be 280, 320 or 400 packs, with chances of 30%, 50% and 20%. How many should you contract if overage costs 200? And if it costs 1,000? Show it by the rule and check it by the sum.
:::
::: solucao
By the rule, contract the smallest quantity whose chance of being exceeded is no more than $c/p$. At 200, $c/p = 0.75$: the chance of going over 280 is 0.70, so 280 already serves. Sum: $42{,}000 + 0.5 \times 40 \times 200 + 0.2 \times 120 \times 200 = 50{,}800$. With 320, it gives $48{,}000 + 0.2 \times 80 \times 200 = 51{,}200$. At 1,000, $c/p = 0.15$: the chance of going over 320 is 0.20, which is more than that; contract 400, for 60,000. With 320 it would be $48{,}000 + 16{,}000 = 64{,}000$. **Marking:** rule (2), check (2), saying what the sum ignores, such as a closed budget (1).
:::

::: exercicio 5. The claim and the decision
An internal presentation says: "In 2017 a court ordered a company to pay 54.5 million for connecting a CRM to the ERP. Therefore, we need to buy a per-document licence." Point out the errors of fact and the error of reasoning. Rewrite it in three sentences.
:::
::: solucao
Of fact: 54.5 million pounds was the amount **claimed**; the hearing decided liability, and not the amount [@diageo2017, § 8, 10 and 91]. The CRM was not forbidden: what was missing was authorisation for those who used the ERP through it. Of reasoning: it was another contract, and another law; and nothing there tells you which licence to buy.

A possible version: "In 2017, an English court found that customers who placed orders on a portal were using the ERP and needed a licence under that contract. The amount was not decided there. Before buying anything, we need to know what our own contract counts." **Marking:** two facts (2), reasoning (1), a new text with neither alarm nor relief (2).
:::

::: exercicio 6. The nine o'clock peak
A scanner makes calls of 0.5 seconds. At the peak, 12 arrive per second. The contract gives 8 concurrent licences, and whoever finds no licence gets an error at once. What is the mean occupancy? Are eight licences enough? Propose two changes that do not involve buying a licence and say who pays for each.
:::
::: solucao
The mean occupancy is $12 \times 0.5 = 6$. With $a = 6$ and $c = 8$, the formula gives about 12% of refusals at the peak, one reading in eight. For a warehouse, that is a lot. Possible changes: sending the readings in groups of ten, with a larger and rarer call, paid for by whoever programs the scanner and whoever waits for the confirmation; or keeping the reading on the device and sending it in the background, paid for by whoever looks up the balance, which runs a few seconds behind. **Marking:** mean (1), recognising that a mean is not the instant peak (1), the formula or an equivalent argument (1), two changes with who pays (2).
:::

## A qualifying question: the chain of clinics
::: exercicio 7. Aroeira Physiotherapy
A fictional chain with 31 clinics. The ERP is licensed per named person: 120 licences, 96 in use. The board wants an app in which 18,000 patients book sessions. The data in the case disagree, on purpose.

- Each session booked creates a service order with 1 item. On discharge, the physiotherapist records 6 procedures on average.
- The supplier proposes documents: 1 per item, £120 per thousand, overage at £480 per thousand. A minimum of 400 packs a year, a five-year contract.
- Technology estimates 150,000 sessions a year. Finance, working from revenue, arrives at 210,000.
- Today, receptionists type in the bookings. There are 14 of them, and the director of people heard about the app in the corridor.
- A developer suggests that the app should enter the ERP with a receptionist's licence. "It's already paid for."
- A clinical coordinator warns: 1 booking in 5 changes time, and the current system cancels and creates another.
- The record shows a technical user, MIGRA, creating 30,000 items a year. Nobody knows what it is.

Write one page: the recommendation, the sum, the first two actions and what would change your mind.
:::
::: solucao
**The sum.** If only the booking comes from outside, that is 150,000 to 210,000 items. Cancel and create adds 20%: from 180,000 to 252,000. If the procedures also start being entered through the app, that is another 900,000 to 1.26 million, and the case changes size. Who records the discharge is the most expensive question on the sheet. MIGRA may add 30,000.

The minimum is 400,000 documents, £48,000 a year. With bookings alone, the chain would pay for a volume it does not use for five years.

**Path A: documents, with a lower minimum.** Defensible if the supplier accepts about 250 packs, a yearly review and an overage price close to the pack price. It asks for a change of time to become a change, which also improves the patient's history.

**Path B: keep named people and a queue of bookings checked by reception.** Defensible for a year. The bookings stay outside the ERP until someone confirms. The lawyers need to be asked whether that confirmation is enough under the current contract; do not assume so. It preserves the work of the 14 people for now and may be slow.

**Weak answer:** using the receptionist's licence. The English case distinguished the operator who types from the customer who orders alone [@diageo2017, § 80]; and her password would appear on thousands of acts she did not perform.

**First two actions:** find out what MIGRA is, without switching it off; and bring in the director of people before the next meeting, because 14 working days change on any path.

**Marking, from 0 to 10.** Separates booking from procedure (2). Includes cancel and create (1). Treats the gap between 150 and 210 as a range, and does not choose in silence (1). Notices the five-year minimum (1). Refuses the borrowed password for two reasons (2). Investigates MIGRA (1). Deals with the reception staff respectfully and early (1). Says what would change their mind (1). A legal conclusion stated as certain loses two.
:::

## A study that fits in one semester
**Question.** How far off are companies when they estimate, before measuring, the records that outside systems create in the ERP, and where does the error come from?

**Method.** Fifteen medium-sized companies with at least five integrations. First, three separate guesses: architecture, purchasing and operations. Then, a one-month count by type and by technical user.

**Data.** Ratio between guess and count, by person and by system; number of systems forgotten; whether the origin was recorded.

**Analysis.** Distribution of the ratio and a breakdown of the error into three parts: forgotten system, items per operation and volume.

**Threats.** Whoever agrees to take part already worries about the subject. A month is not a year. And the study may find a use that is not covered: agree beforehand, in writing, that the finding belongs to the company, goes to its lawyers and does not appear in the article in a recognisable way.

# lembrar
## What is firm, what is today's rule and what is our choice
**Proved.** The expected volume depends only on the means per system, without requiring independence. Multiplying two means that grow together gives a number below the right one. Whoever can choose the tariff customer by customer never pays more than under the best single tariff, before counting the cost of running it.

**Read at the source, on 30 December 2026.** The rules from SAP, Microsoft, Oracle and TOTVS quoted here. They have a version and a date. Read them again before using them.

**Decided.** In one contract, in England, in 2017: customers of a portal were using the ERP and needed authorisation; the amount was not set in that decision [@diageo2017].

**Observed, with limits.** Consumers who choose the usage tariff and lose by it have usually underestimated their own use [@lambrecht2006]. People keep concerns to themselves for fear of how they will be seen [@milliken2003].

**This lesson's choice.** The test "would the person who uses the data say yes without knowing about the licence?". The sheet of twelve questions. Measuring before negotiating. They seem sensible, and in this search we found no study comparing them with another practice.

**How far we read.** Of the 23 works in this lesson, 6 were read only in the abstract. The English decision and the SAP, TOTVS and Microsoft pages were read in full or in the parts quoted, as the note on each one says.

## What is in dispute
::: debate Is charging per document fairer than charging per person?
**Yes.** Whoever does more business through the system pays more, nobody has to count people, and bots stop being an odd case. That is SAP's own argument [@sapdaap2019, p. 4].

**No.** The buyer has already paid for the program. Paying again for every record created through its own effort would be a toll on integration, and it raises the price of the rival product connected alongside. That is the heart of the criticism gathered by the German law firm [@noerr2019].

**What separates the two.** If the per-document price replaces the previous one, it is a change of ruler. If it is added to it, it is an increase. Ask, in your own case, how much the company would pay under both rules **with today's use**. That was the guarantee the user groups asked for in 2018 [@register2018].
:::

::: debate Should architecture know the contract?
**Yes.** It decides how many records are born, and through which door. Designing without knowing the metric means spending someone else's money without telling them.

**In moderation.** A team that designs for the licence ages along with the contract. The metric changes in five years, and the crooked data model stays.

**How to join them.** The contract enters as a written constraint in the decision, with an expiry date. The data model follows the business.
:::

## Open questions
::: aberto Is an artificial intelligence agent a bot with company or a bot on its own?
Today's distinction separates a bot that acts with a person beside it from a bot that acts alone [@saplearning2026]. An agent receives a request from someone at nine, works until eleven and creates 40 documents, of which the person approves two. Some vendors already charge for the artificial intelligence part by yet another unit, the task performed [@saplearning2026]. **How to investigate:** gather public clauses from ten vendors, with dates, and apply them all to the same script of five cases. **Threat:** the public text is not the signed contract.
:::

::: aberto How far does the metric bend the design of systems?
Everyone has a story about an integration bent out of shape by a licence. We found no measurement. **How to investigate:** compare, in companies that changed metric, the number of integrations, the use of generic items and the shared users, a year before and a year after. **Threat:** a change of metric usually arrives together with a change of system.
:::

## What would make this lesson change its advice
A Brazilian ruling that set a criterion for indirect use: reading the contract would start from there. A public, stable metric, the same across vendors, with measurement open to both sides: the twelve questions would become three. Or a study showing that companies that measured before negotiating did not pay less and did not have fewer disputes: the four weeks of work would lose their main reason.

## If you keep four sentences
1. Ask what the contract counts before asking how much it costs.
2. The forgotten system lives far from the room where the negotiation happens.
3. Whoever gives the command may change the bill, even if the records are the same.
4. If you discover an old use: delete nothing, measure it, and take it to the company's lawyer.
