# ideia
## An arrow has four numbers
The first pass gave each arrow in the drawing a volume and a price. Two numbers are still missing before you can decide with it.

::: definicao Data movement, in this lesson
A **movement** is the passage of bytes from one place to another, along a path that someone can charge for. Four numbers describe it: the **volume** per month, the **price** per GB on each leg of the path, the **time** it takes and the **frequency** with which it repeats. The month's cost is the sum, leg by leg, of volume times price.
:::

The word that changes everything is *leg*. A byte that leaves the database, passes through a network gateway, crosses into another zone and goes out to the internet is charged on every stretch that has a tariff. The drawing shows one arrow. The bill shows three lines, under names that do not match the drawing.

The charge for data leaving is called *egress*, and for data arriving, *ingress*. Ingress is generally free. The security of what leaves, which decides **where** data may go, is another subject and is covered in [aula:egress]. Here the question is what it costs to go.

## In 2003 someone had already done the sum
Jim Gray, of Microsoft Research, wrote a six-page text in 2003 on the economics of distributed computing. He put everything in the same currency. In that year one dollar bought about 1 GB sent over the wide area network, or eight hours of processor, or 1 GB of disk [@gray2003, p. 4]. The conclusion became a rule of the trade: **put the computation near the data** [@gray2003, p. 6].

The rule has a condition, which tends to be forgotten. Gray worked out the point at which travel pays. If the task spends ten thousand processor instructions for each byte carried, or close to a minute of calculation per MB, it makes no difference. Above that, it is worth taking the data to the cheap machine [@gray2003, p. 5]. Searching for signs of extraterrestrial life in radio recordings paid off handsomely: half a MB of input for twelve hours of calculation. Copying a large file never did.

Do it again with today's public prices. One dollar pays for 11 GB to the internet from Virginia and nearly 7 GB from São Paulo [@precosrede]. The network became about ten times cheaper in more than twenty years. To know which way the border moved, you need the other side of the sum: how much cheaper processors became in the same time. If it was more than ten times, today it pays to move *less* than in 2003. Gray warned at the end of the text that the whole sum depended on the price of the network, which was falling more slowly than the rest of technology [@gray2003, p. 6].

## The factories' question, ninety years earlier
Almost a century before Gray, the German economist Alfred Weber asked the same question about factories. Where should you put a mill: near the mine or near the buyers? The book is from 1909. He proposed a number, the **material index**: the weight of the raw material that comes from a particular place, divided by the weight of the product.

The rule that comes out of it fits on one line. If the index is no greater than 1, the factory sits with the consumers. If production loses a lot of weight, the factory is pulled towards the mine and the fuel [@weber1909, translator's introduction]. Nobody hauls rock for a thousand kilometres to throw nine tenths of it away at the other end.

Replace weight with bytes. The index of a program is what it reads divided by what it delivers.

| Program | Reads | Delivers | Index | Where it sits best |
|---|---|---|---|---|
| North Garden's report | 100 GB | 0.01 GB | 10,000 | next to the files |
| copying an archive | 100 GB | 100 GB | 1 | no difference for transport |
| generating video from a text | almost nothing | 2 GB | close to zero | next to the viewers |

The comparison is this lesson's own, and it organises the discussion better than the word "gravity". A report is a mill that loses weight: it turns a hundred gigabytes into one page. Taking that work far from the files is hauling ore.

Weber's theory also warns where the comparison stops. To the transport sum he added the cost of labour, which can pull the factory elsewhere, and the advantage of being near other factories. In the cloud, all three exist: the network fee, the price of the machine and the company of the other systems. And there is one that Weber did not have. Ore that is transported leaves the mine. **Data that is transported stays at the source.** The copy that arrives is a second version, which someone will have to keep correct.

## Data has weight, and the weight has a price
Computer scientists at Berkeley describe the same idea with another image. Clouds charge far more for data to leave than to enter, and from this comes a **gravity**: the work goes to where the data is, because bringing the data to the work is expensive. Zhanghao Wu's doctoral thesis places this gravity next to proprietary interfaces as the two causes of being tied to a supplier [@wu2024, p. 1].

The image is good and has one flaw. Gravity is a law of nature. The egress price is a decision. The part on what goes wrong returns to this with numbers. Lock-in as a whole belongs to [aula:lockin].

## Why leaving is charged and entering is not
Those who charge have three explanations, and they are not the same. The United Kingdom's competition authority, the CMA, asked the three largest clouds during its investigation and recorded the answers [@cma2025, p. 342].

- AWS said that the network is built for the busier direction, outbound, and the bill follows that direction.
- Google said that charging on the way in *and* on the way out would be charging twice, and that measuring the way out is more practical.
- Microsoft said that both used to be charged, and that competition brought down the charge for entering, because free entry attracts newcomers.

The CMA observed that both directions use the same equipment. It also concluded that, once the investment is made, each additional transfer costs very little [@cma2025, p. 341-342].

There is a fourth explanation, which no company would give. Economics has long studied the price that buyers do not see at the moment of choosing. Xavier Gabaix and David Laibson called it a shrouded attribute, and their example is printer ink: the machine is cheap, and the cartridge is not. The most uncomfortable result is that the market does not correct this by itself. Even with strong competition, no company makes money by warning another company's customers [@gabaix2006]. Those who learn to avoid the expensive cartridge go on buying the cheap printer.

The parallel is this lesson's own. Free entry and the cheap machine are the printer. Leaving is the ink. The authors write about consumers, and a company has a team to read price lists. Even so, the question from the first pass, "transfer of what?", is the question of someone who discovered the cartridge afterwards.

```svg alt="An entrance marked free and a way out with a turnstile and a price per GB; in the middle, the company's boxes" legenda="The yellow dot enters without paying and stops at the turnstile. The decision to buy is made at the left-hand door; the bill arrives through the right-hand one."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="110" y="40" width="180" height="150" rx="12" fill="#17202c" stroke="#64748b" stroke-width="3"/><text x="200" y="66" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">your cloud</text><rect x="136" y="84" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M136 96h38" stroke="#d8a15c" stroke-width="2"/><rect x="182" y="84" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M182 96h38" stroke="#d8a15c" stroke-width="2"/><rect x="228" y="84" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M228 96h38" stroke="#d8a15c" stroke-width="2"/><rect x="158" y="128" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M158 140h38" stroke="#d8a15c" stroke-width="2"/><rect x="204" y="128" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M204 140h38" stroke="#d8a15c" stroke-width="2"/><rect x="103" y="160" width="14" height="28" fill="#0f1419"/><rect x="283" y="160" width="14" height="28" fill="#0f1419"/><path d="M20 174L93.0 174.0" fill="none" stroke="#34d399" stroke-width="3"/><path d="M104 174L93.0 181.1L93.0 166.9z" fill="#34d399"/><path d="M296 174L373.0 174.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M384 174L373.0 181.1L373.0 166.9z" fill="#fb8b8b"/><path d="M290 156V194M278 174h24" stroke="#fb8b8b" stroke-width="5"/><text x="54" y="150" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">way in</text><text x="54" y="204" font-size="15" text-anchor="middle" fill="#34d399">free</text><text x="346" y="150" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">way out</text><text x="342" y="204" font-size="15" text-anchor="middle" fill="#fb8b8b">per GB</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M20 174H274"/></circle></svg>
```

## Those who sell networks do not charge by distance either
Why does the cloud charge the same per GB to a neighbour and to the other side of the world, when both are "internet"? The question is an old one among network operators. They sell transit in tiers: one price for local traffic, another for distant traffic.

In 2011 Vytautas Valancius and colleagues studied real data from three large networks to find out how many tiers are worth having. More tiers bring the price closer to the cost, and complicate life for seller and buyer. The result in the abstract: **three or four tiers already give near-optimal profit**, as long as they are built by looking at cost *and* demand [@valancius2011]. Separating only by the cost of the route can be worse for the seller.

Read North Garden's table again: between zones, between regions, NAT, internet. Four prices. The coincidence of numbers proves nothing, and the logic helps. The tariff you see was designed to be plain and profitable. It is not a map of the cost. That is why there are expensive legs that are not long, and indirect routes that come out cheaper than the direct one.

## The cost that is not in dollars
Moving also takes time. A hundred terabytes over a link of 1 gigabit per second, full all the time, take more than nine days. A doctoral thesis from the Federal University of Rio de Janeiro, in 2012, treated transfer bottlenecks as one of the unsolved problems of science in the cloud, and noted that sending data from a researcher's machine to the cloud, over the ordinary internet, could make the experiment unworkable [@oliveira2012, p. 7, 25].

And moving costs **freedom**, in a precise sense. If taking the data out costs three months of budget, the threat of leaving frightens nobody at the negotiating table. The value of being able to leave exists even for those who stay. The plan for actually leaving is in [aula:saida].

## Neighbours that share the subject
**Data cost** adds up storing, transforming, reading and moving, and asks which of the four weighs most. It is in [aula:custodados]. This lesson opens only the fourth.

**Storage class** charges for reading from the cold place. It is in [aula:classearmaz]. The two fees add up: a cold file that leaves the region pays for reading and for transport.

**A content delivery network** keeps copies close to the readers. It changes the price and the path of the arrow to the internet, and appears here as one of the possible ways out.

# imagine
## Where the road helps
The image of the two roads is right about the most surprising point: the destination is the same, and the sign decides the bill. It is also right about the fleet. A toll of a few cents is invisible to someone who passes once and dominates the budget of someone who passes thirty times a day.

## Where it misleads
**On the road, you see the toll booth.** In the cloud nobody stops the data and asks for a coin. The toll appears a month later, added up, under another name.

**The toll charges per car.** The cloud charges by weight. Sending the same report compressed changes the price of the journey. No toll booth gives a discount for folding your clothes.

**The road costs the same both ways.** In the cloud, it does not. A real example appears later: the same stretch costs seven times more in one direction.

**The path without a toll is not always the best.** Putting everything on the same block removes the tariff and also puts the risk in one place. People who live next door to work lose their home and their job in the same fire.

# preveja
## The internet takes the blame because it has the biggest number
People who look at North Garden's table bet on the photos. The number 9 is the biggest, and the internet is the only arrow that an outsider can picture. Both signals point to the wrong place.

The question that corrects the bet is about the **order of magnitude of the volume**, not about the price. The prices on the sheet run from 1 to 9: nine times. The volumes run from 400 to 3,000: seven and a half times. In real clouds, the range of prices stays narrow, and the range of volumes runs from megabytes to petabytes. Without the volume you know nothing, however well you know the table.

## A divided price is a forgotten price
There is one more reason for the line to go unnoticed, and it has been tested. Vicki Morwitz, Eric Greenleaf and Eric Johnson compared people who saw a single price with people who saw the same amount divided into a base price and a surcharge. According to the study's abstract, those who saw the divided price recalled a **lower** total and wanted to buy more [@morwitz1998].

A cloud architecture is a price divided into dozens of parts. The proposal says "machine, 70". The network fee, if anyone remembers it, comes in the footnote. North Garden's minutes recorded exactly that.

The experiment is from 1998, with consumers and small purchases. It does not prove that an architecture team goes wrong in the same way. It suggests a cheap remedy: **present the total with the network inside it**, as a single number, and leave the parts for the second line.

## Well-prepared people forgot too
**The space agency.** In 2020 NASA's internal auditors examined the plan to take its Earth observation archive to the cloud. The archive was already open to anyone. In the agency's own data centre, a download cost nothing extra. In the cloud, each download would be charged to the agency. The cost models had been built without real data on use and egress. A single mission could generate about 6 million dollars a year in egress, and the archive, up to 9 million [@nasaoig2020, p. 15-16].

**The auditors.** In February 2025 the inspectorate of the GAO, the body that audits the United States government, audited the GAO itself. The cost estimate for a 9.4 million dollar system did not mention the egress fee, nor did it say that the fee had been left out [@gaooig2025, p. 1-3].

The second case has a twist. The fee for that system was about 480 dollars a year, and the whole body had spent 7,300 in twelve months [@gaooig2025, p. 1, 3]. The money was small. The inspectorate did not complain about the amount: it complained that nobody had **written down** that it was small.

Keep the two together. The same omission cost millions in one place and almost nothing in another. Only those who do the sum know which of the two they are in. And sometimes the sum fits in one sentence: "we estimate egress at 480 a year and will not manage it".

## Estimate the volume before you measure it
"We do not have the volumes" is the answer that ends the conversation in many teams. You can almost always get close enough with three numbers that someone knows by heart.

| Arrow | Back-of-an-envelope sum | Estimate |
|---|---|---|
| photos for customers | 20,000 visits × 40 photos × 500 KB | 400 GB |
| report | 100 GB of files × 30 days | 3,000 GB |
| database and application | 40 requests a second × 20 KB × 2.6 million seconds | 2,080 GB |

The numbers are made up and reproduce the shop's sheet. The second row reveals the secret. The report reads the same 100 GB **every day**. Those who know the size of the archive think of 100. The frequency multiplies it by thirty.

How much precision do you need? Suppose each estimate could be wrong by a factor of two, up or down. The report would cost between 75 and 300. The photos, between 18 and 72. The ranges do not touch: the order is decided, and better measurement would not change it. Database and copy, at 10 to 40 and 9 to 36, overlap. If the decision were between those two, then you would need to measure.

That is what a rough estimate is for. It does not replace measurement. It tells you **which measurement is worth the work**.

## Three predictions that fail
**"It is all in the same region, so it is free."** There is a tariff between zones, and it is charged on both sides of the conversation.

**"It travels compressed, so it does not matter."** It matters less. What is missing is how much less.

**"The service is managed, the network is their problem."** The network between your programs and the service stays on your bill, unless the service's page says otherwise.

# rodar
## The byte that crosses the street ten times
North Garden's conversation found one hidden arrow. There is a type of architecture in which the same message passes through many arrows, and none of them appears in the drawing.

Think of a message queue spread over three zones, to survive the loss of one. It is the usual design of Kafka, a widely used program for this. Each message has one **leader** machine, which receives it, and two machines that keep copies in the other zones. Follow one GB.

1. **The writer** is in some zone, and the leader is in some zone. The chance that the zones differ is 2 in 3. On average, 0.67 GB crosses.
2. **The copies** go to the two other zones. That is 2 GB more.
3. **The reader** is also in some zone. Another 0.67 GB for each reading group.

Add it up, and each GB written becomes 3.33 GB between zones, with one reading group. On the AWS public list, traffic between zones costs 0.01 dollars per GB on each side, or 0.02 per GB that crosses [@precosrede]. The GB of messages pays 0.067 in network. That is almost the price of sending it to the internet, without it having left the neighbourhood.

With two reading groups, the figure goes to 4 GB and to 0.08. With each new dashboard connected to the queue, the network cost rises, and the dashboard project does not find out.

The number agrees with a published measurement. In a two-hour test, with the same load, two Kafka set-ups spent 6 dollars on network between zones. In the set-up with disks, that was a sixth of the total. In the set-up that sends history to cheap storage, it was **half** [@merli2025, p. 11]. Notice: whoever made the disk cheaper discovered the network. The comparison was made by the company that sells the competitor to Kafka, and it chose the load. The structure of the cost is the one you can work out by hand.

```svg alt="Three zones side by side. The writer is in zone A and sends to the leader in zone B; the leader sends copies to A and C; the reader is in zone C. Each border crossing is in red" legenda="Count the arrows that cross the dashed lines. One GB written crosses zones more than three times, on average, before anyone uses it."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="68" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">zone A</text><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">zone B</text><text x="332" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">zone C</text><path d="M134 12V252" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6 6"/><path d="M266 12V252" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6 6"/><rect x="16" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="68.0" y="71.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">writer</text><rect x="148" y="116" width="104" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="145.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">leader</text><rect x="16" y="196" width="104" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="68.0" y="223.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">copy</text><rect x="280" y="196" width="104" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="332.0" y="223.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">copy</text><rect x="280" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="332.0" y="71.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">reader</text><path d="M120 76L143.4 107.2" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M150 116L137.7 111.5L149.1 102.9z" fill="#fb8b8b"/><path d="M148 156L119.4 187.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M112 196L114.1 183.1L124.6 192.6z" fill="#fb8b8b"/><path d="M252 156L282.4 188.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M290 196L277.3 192.9L287.6 183.1z" fill="#fb8b8b"/><path d="M250 116L274.2 91.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M282 84L279.2 96.8L269.2 86.8z" fill="#fb8b8b"/><text x="200" y="82" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">0.67</text><text x="200" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">each end</text><text x="200" y="206" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">1 + 1</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">copies</text><text x="200" y="276" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">1 GB written, 3.33 GB crossed</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M112 66L160 122L110 200"/></circle></svg>
```

There are three degrees of remedy. Reading from the copy in the reader's own zone removes the third item. Making the writer look for a machine in its own zone removes the first. The 2 GB of copies stay: they are the price of surviving.

## The chatty program
The arrow between database and application costs 20 and protects the shop. Can you lower it without losing the protection? Look at what passes through it.

There are 40 requests a second, of 20 KB each. The catalogue screen shows name, price and photo. The database returns fifty fields, with a long description, history and internal notes, and the application throws forty-seven away. If you ask for only the three fields, the reply falls to 2 KB. The volume goes from 2,080 to 208 GB, and the bill, from 20 to 2.

The change does not touch zone, route or contract. It touches one query. And it improves something else: the reply arrives sooner.

Look for the chatterer in three places: queries that ask for every column, lists that fetch each item in a separate call, and health checks that bring back a whole report every second. None of them appears in the drawing, because the drawing shows *that* the parts talk, and not *how much*. The volume on the arrow gives all three away.

## One part at a time, everything gets worse
The first pass refused to take the report to the cheap region, because the files would stay behind. What if everything went together? There seems to be a direct way to test it: change one part at a time and see whether things improve.

The program below does this with five parts. The site stays where it is. The other four can go to the cheap region. Traffic between regions costs 2 cents, as on the sheet. The volumes and machine prices are made up.

```python rodar
from itertools import product

here = {"files": 60, "report": 100, "model": 200, "dashboard": 40, "site": 80}
there = {"files": 55, "report": 70, "model": 190, "dashboard": 40}
gigs = {
    ("files", "report"): 3000,
    ("files", "model"): 1000,
    ("model", "report"): 200,
    ("report", "dashboard"): 50,
    ("files", "site"): 400,
}


def bill(far):
    machine = sum(there[p] if p in far else here[p] for p in here)
    network = sum(g * 2 for (a, b), g in gigs.items() if (a in far) != (b in far)) / 100
    return machine + network


print("all here:", bill(set()))
for part in there:
    print("only", part, "there:", bill({part}))
names = list(there)
options = [
    {n for n, goes in zip(names, choice) if goes} for choice in product([0, 1], repeat=len(names))
]
best = min(options, key=bill)
print("best group:", ", ".join(sorted(best)))
print("bill:", bill(best))
```

Read the output carefully. **Each change on its own increases the bill.** All four together lower it by 37. Anyone testing part by part concludes, with data, that it is best to touch nothing. The error is not in the data. It is in testing one part of a group whose members talk a great deal to each other.

This is the gravity of data in the form of a sum. The group only comes loose whole. And it explains a common scene: three teams do three honest studies, all three conclude "it does not pay", and the sum of the three would be wrong.

The number hides what is missing. The move has a one-off cost: transporting the archive, testing and keeping both sides for a while. At a gain of 37 a month, six months of two structures at 480 would take years to pay off. The cost of maintaining two worlds is in [aula:dualrun].

## The same stretch, two prices
On exercise sheets, the price between two regions is a single one. In real life, it depends on the direction. These are AWS prices, in dollars per GB, as published on 16 December 2026 [@precosrede]:

| From | To | Per GB |
|---|---|---|
| Virginia | São Paulo | 0.02 |
| São Paulo | Virginia | 0.138 |
| Virginia | internet, first band | 0.09 |
| São Paulo | internet, first band | 0.15 |
| Virginia | NAT, per GB processed | 0.045 |
| São Paulo | NAT, per GB processed | 0.093 |
| either | another zone, each side | 0.01 |

The first row and the second use the same path. One costs seven times the other. The two NAT rows come from the EC2 price list, read on the same day [@precosnat].

The effect on design is large. A Brazilian company that keeps everything in São Paulo and sends a backup to Virginia pays 138 per TB. An American company that does the reverse pays 20. The architecture pattern is the same, the guide in English is the same, and the bill is not.

And North Garden's report? Redone at real prices, the 3,000 GB through NAT cost 135 in Virginia and 279 in São Paulo. **The routing mistake is twice as expensive there.**

## How long the journey takes
Price per GB says nothing about hurry. A link of 1 gigabit per second delivers, in practice, about 80% of that, a round number that this lesson adopts. The time to carry a volume is:

| Volume | At 1 gigabit per second | At 10 gigabits per second |
|---|---|---|
| 1 TB | nearly 3 hours | 17 minutes |
| 10 TB | 1 day | nearly 3 hours |
| 100 TB | 11 and a half days | a little over 1 day |

Three decisions change with the table.

**The backup.** If the 10 TB copy is in another region, bringing it back takes a day, even when everything goes well. If the company promised to be back in four hours, the copy exists and the promise is false. The subject continues in [aula:classesdr].

**Moving house.** During the eleven days of transport, the source data goes on changing. The second trip carries what changed during the first. Plan for at least two.

**The emergency exit.** A contract that gives you thirty days to take out 1 PB over a 1 gigabit link asks for the impossible: it would take about four months. The exit period in a contract is checked with this sum, and not with the legal team alone.

## Before you remove it, find out where it comes from
The "data transfer" line is a sum. Separating it follows an order, and each step rules out suspects.

1. **Separate by type of use.** The detailed bill distinguishes internet, region, zone and NAT. Four numbers already change the conversation.
2. **Find the pair.** The network's flow log says who talked to whom and how many bytes. Add up by pair and sort.
3. **Name both sides.** An address has no owner. The work of connecting an address to a system is that of [aula:alocar].
4. **Ask who chose it.** Copy in another region: someone chose it. NAT: hardly ever.
5. **Test for an hour.** If the report's traffic disappears when the report stops, the suspicion has become proof.

Step 5 tends to be skipped. A correlation between two charts convinces a meeting. Switching off for an hour, with notice, convinces the bill.

# linhas
## Lines 1 and 2: the zero price is a choice of place
"Within the same zone, there is no charge." It is the only free line on the sheet, and so it attracts. Putting everything in the same zone brings the tariff between parts to zero. What the tariff buys is independence between failures, and line 6 returns to that.

There is an implementation detail that changes large bills. At AWS, the address you use matters. Two machines in the same zone that call each other by their *public* address can pay as if they were far apart. On the EC2 pricing page, traffic through a public or elastic address is charged at 0.01 per GB in each direction [@ec2precos]. It is the tariff for being in another zone, paid by someone next door.

## Line 3: to the internet, there are three ways to pay less
The photos cost 36. There are three paths, and each has a sum of its own.

**Send fewer bytes.** Let $p$ be the price per GB, $q$ how many times smaller the file becomes and $c$ the cost of processing one GB to shrink it. Compressing pays when

$$ p\left(1 - \frac{1}{q}\right) > c $$

With $p = 0.09$ and $q = 4$, the left side is 0.0675 per GB. A GB of text can be compressed for much less than that. A photo that is already compressed has $q$ close to 1, and the left side goes to zero: compressing again uses processor and saves nothing. For the shop's photos, the gain comes from sending the **right size** for the screen, which is something else.

**Send once and repeat from nearby.** A delivery network keeps copies. If a fraction $h$ of the requests is served by the copy, only $1-h$ goes back to the origin. The gain depends on the price of the delivery network, which also charges per GB delivered. Compare the two prices before counting on $h$.

**Send only what was asked for.** A report that downloads the whole table to add up one column moves a thousand times what is needed. Gray called this taking the filter to the data [@gray2003, p. 6]. It is the largest saving and the cheapest, and it belongs to [aula:custodados].

## Line 4: copy, or read from afar?
The copy in another region exists for safety. The same question appears for another reason: a team far away needs the data. Is it better to keep a copy near them, or let them read from afar?

::: teorema When the copy pays
A dataset of $D$ GB sits in region A. A team in region B reads the whole dataset $r$ times a month. Each month, a fraction $u$ of the dataset changes. Transport from A to B costs $p$ per GB, and storage in B costs $g$ per GB per month. Keeping a copy in B is cheaper than reading from afar if and only if
$$ r > u + \frac{g}{p} $$
:::

::: demonstracao
Reading from afar costs $D\,r\,p$ a month. Keeping the copy costs the update, $D\,u\,p$, plus the storage, $D\,g$. Local reading pays no transport. The copy wins when $u\,p + g < r\,p$. Divide by $p > 0$.
:::

Now the real prices, with storage at 0.023 per GB in Virginia [@s3precos] and the transport prices from the earlier table.

| Direction | $g/p$ | The copy pays when you read, per month, more than |
|---|---|---|
| Dublin to Virginia, at 0.02 | 1.15 | the part that changed, plus 1.15 times |
| São Paulo to Virginia, at 0.138 | 0.17 | the part that changed, plus 0.17 times |

Leaving São Paulo, one full read every six months already pays for the copy. Expensive transport pushes the design towards **more copies**, and more copies bring another cost, that of keeping them the same. Those who decide by the network alone scatter versions of the same data around the company.

Price also rules the **tree** of copies. Send the same file from São Paulo to three regions in the United States: Virginia, Ohio and Oregon.

- Straight to all three: $3 \times 0.138 = 0.414$ per GB.
- To Virginia, and from there to the other two: $0.138 + 0.01 + 0.02 = 0.168$ per GB.

That is 59% less, with the same files in the same places. The rule is to cross the expensive stretch **once**. Researchers at Berkeley turned this into a planner for many regions and clouds, and record differences of up to 23 times between pairs of regions [@wooders2024, p. 283]. With no deadline, finding the cheapest tree with free stopping points is a classic problem and intractable in the general case; in practice there are good approximations [@wooders2024, p. 284].

```svg alt="On the left, three thick arrows leave São Paulo for three regions, adding up to 0.414. On the right, one thick arrow goes from São Paulo to Virginia and two thin ones leave from there, adding up to 0.168" legenda="Thickness is the price per GB. Both drawings deliver the same three copies. The one on the right crosses the expensive stretch once only."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M200 16V262" fill="none" stroke="#334155" stroke-width="2"/><rect x="14" y="18" width="104" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="66.0" y="41.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">São Paulo</text><rect x="270" y="18" width="112" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="326.0" y="41.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">São Paulo</text><rect x="90" y="82" width="96" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="138.0" y="105.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Virginia</text><rect x="90" y="134" width="96" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="138.0" y="157.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Ohio</text><rect x="90" y="186" width="96" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="138.0" y="209.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Oregon</text><path d="M34 54V204" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M34 100L75.0 100.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M90 100L75.0 109.9L75.0 90.1z" fill="#fb8b8b"/><path d="M34 152L75.0 152.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M90 152L75.0 161.9L75.0 142.1z" fill="#fb8b8b"/><path d="M34 204L75.0 204.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M90 204L75.0 213.9L75.0 194.1z" fill="#fb8b8b"/><path d="M326 54L326.0 81.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M326 96L316.1 81.0L335.9 81.0z" fill="#fb8b8b"/><rect x="270" y="96" width="112" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="326.0" y="119.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Virginia</text><path d="M300 132L268.2 175.5" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M262 184L262.7 171.5L273.6 179.5z" fill="#34d399"/><path d="M350 132L350.0 173.5" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M350 184L343.2 173.5L356.8 173.5z" fill="#34d399"/><rect x="212" y="184" width="84" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="254.0" y="207.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Ohio</text><rect x="304" y="184" width="88" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="348.0" y="207.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Oregon</text><text x="100" y="250" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">0.414 per GB</text><text x="300" y="250" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">0.168 per GB</text></svg>
```

The indirect path can also be **faster**. The Skyplane system kept time and price in the same sum and found, between an Azure region in Canada and a Google one in Japan, a detour twice as fast for 1.2 times the price. Another detour was faster still and cost 1.9 times as much [@jain2023, p. 1375-1376]. The same research shows the relative size of things: a machine at 1.50 dollars an hour, sending at 1 gigabit per second to the internet, generates 40.50 dollars of egress in the same hour [@jain2023, p. 1377]. Those who optimise the machine are looking at 4% of the bill.

## Line 5: the toll nobody chose
The report goes through NAT because the route table sends there everything it does not recognise. The mistake belongs to nobody in particular. It is the **default**.

The fix the shop used, the direct route to the file service, has no additional charge and works for only two services, in the same region [@awsgateway]. For other services there is a private endpoint with a price per hour and per GB [@awscomuns]. It pays off above a certain volume. If the endpoint costs $F$ a month and $e$ per GB, and NAT charges $n$ per GB, the endpoint wins when the volume passes $F/(n - e)$. If the NAT can be switched off, add its fixed price to the gain.

The lesson goes beyond AWS. **Every part that sits in the middle of the path and charges per GB needs a written reason.** Security inspection, address translation, a network hub: each does legitimate work and charges for what passes. The report's data was going through without needing any of that work.

## Line 6: what is the right price for the second zone?
"Database and application, in different zones: 2,000 GB." The tariff is 20 a month. Is it worth it?

Write the question as a bet. Let $q$ be the chance of the zone failing in a month, $h$ how many hours the shop would be down without the second zone, and $L$ the loss per hour. The second zone pays when $q\,h\,L$ exceeds its cost. At 20 a month, and supposing one failure of four hours every five years, the shop should do without the zone only if it lost less than 300 an hour:

$$ \frac{4\,L}{60} = 20 \;\Rightarrow\; L = 300 $$

The number is an example, and the shape is useful. It shows that the network tariff is small next to what it protects in most businesses. And it shows when it is not: overnight processing that can be redone loses almost nothing per hour, and can live in one zone.

Notice what is **not** included: the second zone also costs duplicate machines. The network tariff is the part that appears on the wrong line of the bill.

## Where to put each part: a cut through a drawing
The example with five parts was solved by testing all 16 combinations. With 40 parts there would be more than a trillion. Harold Stone showed in 1977 that, for **two** places, there is no need to test everything: the problem is the same as finding the cheapest cut in a network of pipes [@stone1977].

::: teorema Placing parts in two locations is finding a minimum cut
Each part $i$ costs $a_i$ in place A and $b_i$ in place B. If $i$ and $j$ are in different places, the traffic between them costs $w_{ij}$. Build a network with a source $S$, a sink $T$ and the parts in the middle. Connect $S$ to $i$ with capacity $b_i$, connect $i$ to $T$ with capacity $a_i$, and connect $i$ to $j$, in both directions, with capacity $w_{ij}$. The cost of each arrangement equals the capacity of a cut between $S$ and $T$, and the cheapest arrangement is the minimum cut.
:::

::: demonstracao
Match each arrangement with the cut in which the parts in place A stay on the side of $S$.
If $i$ is in A, the pipe from $i$ to $T$ is cut and contributes $a_i$. If it is in B, the pipe from $S$ to $i$ is cut and contributes $b_i$. In each case, that is the cost of the part.
If $i$ and $j$ are on opposite sides, exactly one of the two pipes between them goes from the side of $S$ to the side of $T$, and contributes $w_{ij}$. If they are on the same side, neither contributes.
The sum is the cost of the arrangement. Every cut comes from an arrangement, and every arrangement gives a cut. The smallest of one is the smallest of the other.
:::

Unequal prices fit as well: if the two directions have different prices, as between São Paulo and Virginia, use one capacity in each direction. The proof does not change. A part that cannot leave its place, by law or by contract, gets an infinite cost in the other.

With three places or more, the convenience ends. Dahlhaus and colleagues proved that separating three points with the cheapest cut is already an NP-hard problem, that is, one with no known fast method for the general case [@dahlhaus1994]. It is the real situation of anyone using three regions, or two clouds and a data centre.

The theorem is good for more than calculation. It tells you **what to ask**: the cheap cut runs where the traffic is thin. Before discussing the price of machines, draw the arrows with the thickness of their volume. The natural borders of the system show up to the naked eye.

## The price you save is that of the last band
The tariff to the internet falls with volume. In São Paulo, the first 10 TB of the month cost 0.15 per GB, the next 40 TB 0.138, the next 100 TB 0.126 and the rest 0.114 [@precosrede]. That creates two prices for the same question.

The **average price** is the total divided by the volume. The **marginal price** is that of the last GB. Whoever cuts traffic saves the marginal one. A company that sends 200 TB a month and cuts 20% stops paying 0.114 per GB, not the average. Using the average promises more than the bill will show.

The effect also appears when accounts are added together. If three departments have separate accounts and the tariff is worked out on the sum, the department that grows pushes everyone into a better band. If it is worked out per account, joining the accounts is the first saving, and it does not require touching any system. Check in your contract which of the two applies.

## When the arrow goes to another company
Many arrows leave the company: a partner who downloads reports, an outside service that receives logs, a researcher who asks for a dataset. Who pays?

The default is that whoever stores pays. The opposite option exists. In S3, the owner can configure the bucket so that **the requester pays** for the request and the download. The owner goes on paying for storage. The trade-off is that anonymous access is no longer possible, because someone has to be charged [@s3solicitante].

Go back to NASA with this. Charging those who download would solve the budget and end access without registration. Each arrangement protects someone:

| Who pays | Protects | Leaves out |
|---|---|---|
| the one who stores, without a limit | the readers | the storing party's budget |
| the one who stores, with a ceiling | the budget | those who arrive after the ceiling |
| the one who requests | the budget | those without an account or a card |
| a third party, by agreement | both | those outside the agreement |

Between companies, the table becomes a clause. When you sign a data exchange, write down the expected volume, who pays above it and what happens at the end. A partner who decides to read everything every hour changes your bill without asking.

Services that observe systems are the most common case. Each GB of logs sent to an outside service can pay for NAT, for the internet and for entry to the service. By the shop's sheet, the first two add up to 14 cents per GB, before the supplier charges its own fee. A program in debug mode, forgotten for a month, appears on three bills at the same time.

## The price of the way out, measured in months
There is a short number that describes how tightly the fee holds you: the cost of taking everything away, divided by the monthly storage bill. In São Paulo, 200 TB in the standard class cost 8,100 dollars a month [@s3precos]. Taking them out over the internet, at list price, costs:

$$ 10{,}240 \times 0.15 + 40{,}960 \times 0.138 + 102{,}400 \times 0.126 + 46{,}400 \times 0.114 = 25{,}380 $$

That is a little over **three months** of storage. In Virginia, the same sum gives 13,891 over 4,600, also about three months. The exit number is almost equal in the two places, measured this way, although the price in dollars is nearly double.

Is three months a lot or a little? It depends on the comparison. It is little next to the work of rewriting whatever uses exclusive services. It is a lot for a laboratory with a closed annual budget. Write the number down once a year. If it grows, the archive is growing faster than its use, and it is worth rereading [aula:classearmaz].

## Move once or pay every month
The one-off cost is still to be added. Taking $D$ GB to a region where storage is $\Delta g$ cheaper costs $D\,p$ and pays off in $p/\Delta g$ months.

From São Paulo to Virginia, storage falls from 0.0405 to 0.023, and the difference is 0.0175. Transport costs 0.138. Divide: almost **eight months** to recover the fare alone. In the other direction, the fare is cheap and the stay is expensive, so the move never pays off through storage.

Eight months seem few for a ten-year archive. Before deciding, add what the sum leaves out: the distance to those who use it, the rules on where the data may live, the work of moving. The tariff is the visible part of a decision that is almost always about something else.

# quebre
## The agency that planned to turn off the tap
The NASA case deserves a second reading, because the proposed solution teaches more than the omission.

The audit reports that the team intended to control the cost by limiting access. On reaching a spending ceiling, the service could be switched off until the following month. The report compares it to a mobile phone data plan. And it records the risk: scientific data becoming unavailable to those who use it [@nasaoig2020, p. 15].

Think about who is left outside on the 25th. It is not the team with machines in the same cloud, which reads without generating egress. It is those who download to their own computer: a lecturer at a small university, a group from another country, someone who is learning. The agency's plan was to teach people to process inside the cloud [@nasaoig2020, p. 15]. It is a good technical solution, and it passes the account to those who have an account.

**An egress tariff turns open access into a budget with an end.** Anyone who publishes data needs to decide, beforehand, who pays for the reading and what happens when the money runs out.

What we do not know: how much was really spent. The figure of 9 million was a projection. In this search we did not find a later audit with the actual amount.

## A group that bought its own path
In November 2020 a physics team rented computing power in three clouds at the same time, to simulate a neutrino detector. The task generated 130 TB of egress. At list price, the network would have cost close to 11 thousand dollars. They contracted dedicated links and spent about 5,500, within a total of 31 thousand [@sfiligoi2021, p. 7].

The saving was half. Its price appears in another part of the same text: 21 links, with joint work by those who use the cloud and those who look after the local network, and regions in which there was not enough capacity to contract [@sfiligoi2021, p. 6]. It paid off for a day of 130 TB. For North Garden, it would be a tractor for a flowerpot.

A dedicated link has a price per hour and a lower price per GB. It is the same shape as the cold class: you pay something fixed to make the variable cheaper. The break-even is worked out in the same way.

## When moving paid off, against this lesson's intuition
A lesson about the cost of moving may teach you never to move. Wu's thesis tested that belief and disagrees.

He built a program that chooses the most advantageous cloud for each task, with the egress fee inside the sum. To train an image model with 150 GB stored at AWS, the program preferred to pay 13 dollars of egress and 44 of computing at Google. Staying would have cost 85 [@wu2024, p. 29]. A footnote gives the limit: with four times the data, 600 GB, the decision is reversed.

In a chain of language tasks, spreading the work across three clouds cut the cost by 80% and the time by 62%, compared with staying only on Azure [@wu2024, p. 31]. The thesis records the surprise: for many batch jobs, transport between clouds is less slow and less expensive than the authors expected [@wu2024, p. 39].

The reason lies in Gray's condition. Training a model uses a lot of calculation per byte. The data leaving the first step, in that example, was 1 GB [@wu2024, p. 30]. Transport costing a few cents opened the door to a much cheaper machine.

In another test, with queries on a database stored in another cloud, moving cost 2.80 dollars. With a thousand queries, the advantage of the destination service already paid for the move [@wu2024, p. 35]. **What decides is how many times you use the data after moving it.**

The limits: these are batch tasks, with modest volumes, measured by the team that made the program. A system that talks to the database on every request is not on that list. The rule is not "do not move". It is "divide what you gain there by what you pay to get there".

## The tariff each team sees only half of
Traffic between zones is charged to the sender **and** to the receiver. When the two sides are in different accounts of the same company, each team sees one half. The database team sees 10. The application team sees 10. Neither thinks it is worth a meeting, and together they pay 20.

The same happens with legs in series. The NAT lives in the network team's account. The report lives in the data account. The line of 150 appears in the budget of someone who did not cause the traffic and does not know how to stop it. Breno could see the bill. Omar had the power to change it. The conversation only moved when both sat at the same table.

Two corrections of method avoid the mistake. Always add **both sides** before sorting the arrows. And assign the cost of the part in the middle to those who generate the traffic, in proportion to the bytes. Sharing common cost has rules of its own, in [aula:showback].

## The shortcut that goes round the front desk
The direct route saved 150. It also took the report out of a place where someone might have been watching.

In many companies, outgoing traffic passes through an inspection, and the inspection exists because someone could use the file service **of another account** to take data away. A direct route to the service leads to any account in it, unless a policy says otherwise. The saving of 150 can open a door that nobody meant to open.

Do both things together: create the route and restrict, in the same change, which buckets it reaches. Ask for a review by those who look after security **beforehand**, with the new drawing in hand. The subject is in [aula:egress]. Anyone who presents only the saving, and leaves the risk for security to discover, wins once.

## Putting everything together to zero the line
The most dangerous saving in this lesson is the one you find soonest. The "between zones" line disappears if everything sits in one zone. The savings report comes out that month, and the bill for the decision arrives on the day of the failure.

The first pass refused this option for the shop's database. The mistake tends to come in through a less visible place: nobody decides to "leave the second zone". They decide to **fix the preference** for machines in the same zone. It works for months. One day the preferred zone fills up, or fails, and the system discovers that the other half cannot take the whole load, because nobody was testing it.

If you are going to prefer the same zone, do three things: keep capacity in both, measure the fraction that crosses, and switch one of them off for an hour, on a set date.

## The European rule, and what "free" covers
The European data regulation, the *Data Act*, treats the egress fee as a barrier to changing supplier. The European Commission sums it up like this: from 11 January 2024 to 12 January 2027, the provider may charge for the switch only what it costs them; **from 12 January 2027, it may charge nothing for the switch**, nor for the egress that the switch requires [@comissaodata2026]. Germany's regulatory agency reads it in the same way and points to article 29 [@bnetza2026].

There is a proposed change under way. In November 2025 the Commission presented a package that, among other things, creates exceptions to the switching rules for small companies. On the European Parliament page updated on 13 December 2026, it was still in progress [@parlamento2026]. Read on 28 December 2026. If you read this later, check.

Three hasty readings turn up in every meeting.

**"Egress will be free."** The rule is about **changing** provider. The shop's photos, going out every day to those who buy, are not a switch.

**"It applies to us, the cloud is the same."** The rule is European. Providers have extended part of it. Since March 2024, AWS has offered fee-free egress to customers in any region who take all their data away, or all the data in one service. You have to ask, and outside the European Union the time limit is 180 days [@awssaida]. It is a company programme, on the company's conditions, and it can change.

**"So lock-in is over."** The fee is one of the locks. In the United Kingdom, less than 1% of customers change provider each year [@cma2025, p. 15]. A little over a year after the report, and with free egress programmes available, the same authority wrote that uptake was limited and that customers still met material barriers to moving [@cma2026].

In Brazil, financial institutions have a rule of their own. Resolution CMN 4,893 requires the cloud contract to provide for the transfer of the data to the new supplier, or to the institution, when it ends [@cmn4893, art. 17]. The passage does not say who pays the fare. Read your contract looking for that sentence. This is not legal advice.

## Who benefits from banning the fee?
The answer seems plain: those who pay. A 2026 study from the Toulouse School of Economics built a model and reached something finer.

The model has two providers and two periods. People choose one, needs change, and some would like to switch. Without a rule, providers charge little at the start and a lot later, because the egress fee holds those who came in [@biglaiser2026, p. 8]. With a limit on the fee, users gain and providers lose [@biglaiser2026, p. 13].

What surprises is the welfare of both sides **added together**. It is greatest when the fee equals the real cost of transporting the data, and not when it is zero [@biglaiser2026, p. 11]. With a zero fee, people who switch do not feel a cost that someone pays, and switch too much.

Put numbers into their formulas, with the values the paper itself uses in one of its charts.

| Rule | Fee | Fraction that switches |
|---|---|---|
| no limit | 0.70 | 12.5% |
| limit equal to the cost | 0.20 | 37.5% |
| ban | 0 | 47.5% |
| best for the sum | 0.20 | 37.5% |

The calculation is this lesson's own, using the paper's expressions. The absolute number describes no market. The shape describes the debate: without a rule there is too little switching, and with a ban there may be a little too much.

Two warnings from the same paper are worth more to your work. **Once the fee is limited, the provider may gain by making the move difficult in another way**, with tools and formats of its own [@biglaiser2026, p. 15]. And, if there is a long contract fixing the prices of both periods, the limit on the fee loses its effect, because the price rearranges itself [@biglaiser2026, p. 2].

Read it knowing where it comes from. The text acknowledges the support of Microsoft through a partnership with the school. It also states that egress fees harm users, which is not the conclusion a cloud would order. It is a model, with equal providers and well-behaved users. The CMA looked at documents and prices and found that the fee weighs most on **small** customers and on those who move a large part of what they store [@cma2025, p. 367]. The model has no small customers.

## The price is not the price of energy
A common defence of the fee is environmental: moving data uses energy, and the price teaches people to save. The first half is true. The second deserves a sum.

Joshua Aslan and colleagues reviewed the estimates and proposed 0.06 kWh per GB for fixed networks in 2015, falling by half about every two years since 2000 [@aslan2017]. Take the 2015 value, without the fall, and energy at 0.15 dollars per kWh, an assumed price. That gives less than 1 cent per GB. The list tariff to the internet, in Virginia, is 9.

Energy explains a small part of the price, even with the old figure. The rest is equipment, people, margin and strategy, and no provider publishes the split. If the aim is environmental, one more caution applies: some of the equipment uses almost the same with or without traffic, so that moving less may lower the bill and leave the energy where it was. The authors estimated the **average** per GB, and an average does not say how much is saved on the next GB.

## Why does São Paulo pay more?
This lesson's table shows São Paulo at 1.67 times Virginia to the internet and at 6.9 times between regions. Is there a cost justification? In part, there used to be.

TeleGeography, which tracks network prices, reports that a 10 gigabit port in São Paulo cost six times one in Miami in 2018. At the end of 2023, it cost 1.6 times. Transport between Miami and São Paulo fell by 28% a year between 2020 and 2023 [@telegeography2024]. These are wholesale prices, between operators, published by a company that sells this data.

Compare with the cloud's retail price. The CMA recorded that the list prices for egress at AWS and Microsoft stood still for five years [@cma2025, p. 341]. Wholesale plunged, and the list did not move. This does not prove what it costs the cloud, which has expenses beyond the link. It proves that the list price **does not follow** that of the network market.

For those who decide in Brazil, there is a practical consequence and a political one. The practical one: everything this text says about avoiding the expensive stretch is worth more there. The political one: a country pays more for its data to leave its own region. The tariff weighs on those who export software, research and services. The question of where data should live is larger than this lesson, and the tariff takes part in it uninvited.

## What the evidence supports
| Claim | What exists | Confidence |
|---|---|---|
| volume decides more than price | arithmetic, with volumes that vary far more | high |
| teams forget egress | two public audits; an experiment on divided prices, by analogy | medium |
| avoiding zone crossings cuts up to half the cost of a queue | the vendor's measurement, and the sum by hand agrees | medium |
| the egress fee is far above cost | conclusion of European regulators, summarised in [@biglaiser2026, p. 1], with partly confidential data | medium to high |
| without the fee, people change cloud | free programmes with little uptake up to October 2026 | low, for now |

# agora
## The drawing with numbers on the arrows
Take the drawing of a system you know and fill in one row per arrow. The example is North Garden, before the fix.

| Arrow | GB a month | Legs charged | Per month | Who chose it | If you cut it |
|---|---|---|---|---|---|
| photos, to customers | 400 | internet | 36 | product | the site loses images |
| copy, another region | 900 | between regions | 18 | risk | no recovery from a disaster |
| report, from the files | 3,000 | NAT | 150 | **nobody** | nothing, there is another path |
| database and application | 2,000 | between zones | 20 | architecture | the shop falls with the zone |

The "who chose it" column is the most useful. An expensive arrow that someone chose is a decision to review. An expensive arrow that nobody chose is a defect to fix. Start with the second kind.

**When not to fill it in.** If the whole transfer line costs less than two hours of work a month, do what the GAO report recommended: write in one sentence that it is small, with the amount and the date, and carry on.

## Five questions for the architecture review
Take these questions to every proposal that adds a box to the drawing.

1. Where is the data this box reads, and how many GB a month does it pull?
2. Which parts does the data pass through on the way, and which charge per GB?
3. If use doubles, which arrow doubles with it?
4. Does the proposal's total price include the network, as a single number?
5. If we want to remove this box in two years, what does it cost to take the data away?

The fifth is not there to stop anyone. It is there so that the answer exists in writing on the day the contract is negotiated.

## The same shop, in São Paulo, at real prices
North Garden's sheet used round, made-up prices. Do it again with those of the real São Paulo table, in dollars.

| Arrow | GB | Real price | Per month |
|---|---|---|---|
| report, through NAT | 3,000 | 0.093 | 279 |
| copy, to Virginia | 900 | 0.138 | 124 |
| photos, to the internet | 400 | 0.15 | 60 |
| database and application, two zones | 2,000 | 0.02 | 40 |
| **total** | | | **503** |

The order changed. The backup was the smallest line and became the second. On the sheet, nobody would look at it. In São Paulo, it asks a question: does the copy need to be outside the continent, or does another region meet the same target? And is it incremental, or does it send everything again every month?

The report stays at the top, and the direct route is still the first fix. **The method survived the change of prices. The conclusions did so only in part.** That is the reason to redo the table with the numbers of your region before copying this lesson's conclusion.

## A week to find and fix the first arrow
**Monday.** Download the bill separated by type of use. Add up the transfer and NAT lines. If the total is small, write the sentence and stop here.
**Tuesday.** Switch on the flow log in the network that spends most, for 24 hours. It costs money too, per GB of log: switch it on, measure and switch it off.
**Wednesday.** Sort the pairs by bytes. Name the first ten. Three of them almost always explain most of it.
**Thursday.** Take the three names to their owners, with one question only: "did you know it passes through here?".
**Friday.** Choose a fix that can be undone in minutes. Write down how to go back, give notice and do it in the morning.
**A month later.** Compare the bill with the forecast. If the saving did not appear, it was another arrow, or the traffic found a new path.

The last step is what turns a repair into learning. Traffic is like water: with one hole plugged, it may come out of the next. An alert per arrow, with a limit and an owner, belongs to [aula:operarcusto].

## The same line in four conversations
**With Sueli, the owner.** "We were paying 150 a month for a crooked path. It is fixed. The 38 that remain buy two protections: surviving the loss of a zone and having a copy in another region."
**With Omar, from data.** "The report did not change, only the path. If you start reading files from another region, tell me first: the direct route does not cover that."
**With Breno, from networks.** "Set an alert if NAT passes 500 GB in one day. Normal today is close to zero."
**With whoever is selling the cheap region.** "The machine price is good. Redo the proposal with the whole group, the transport of the archive and the egress in a single number."

## Exercises, from the basics to a qualifying paper
::: exercicio 1. Find the arrow
Prices from North Garden's sheet. A system has: a dashboard for customers, 1,500 GB to the internet; logs sent through NAT to an outside service, 2,500 GB; copy between zones, 9,000 GB. Which costs most? What would you ask first?
:::
::: solucao
Dashboard: $1{,}500 \times 9 = 135$. Logs: they go through NAT *and* out to the internet, $2{,}500 \times (5 + 9) = 350$. Zones: $9{,}000 \times 1 = 90$.
The logs win clearly, because they pay for two legs. The first question: does anyone read those 2,500 GB? The second: are they sent compressed? Anyone who added only one of the legs reached 225 or 125, and in the second case pointed at the wrong arrow.
:::

::: exercicio 2. Is compressing worth it?
Transport costs 0.02 per GB. Compressing costs 0.012 per GB of input, and the files become three times smaller. Is it worth it? And if transport costs 0.138?
:::
::: solucao
Gain: $0.02 \times (1 - 1/3) = 0.0133$. That is more than 0.012, narrowly: on 10 TB, 13 a month. It probably does not pay for the work of maintaining it.
At 0.138: $0.138 \times 2/3 = 0.092$. The net gain is 0.08 per GB, or 800 on 10 TB. The same program is a whim in one direction and a priority in the other.
:::

::: exercicio 3. Copy or read from afar
A dataset of 5 TB changes by 10% a month. A team in another region reads all of it twice a month. Transport at 0.02 and storage at 0.023. Is it worth copying? How much is saved?
:::
::: solucao
The limit is $u + g/p = 0.1 + 1.15 = 1.25$. Two reads exceed the limit: it is worth it.
From afar: $5{,}000 \times 2 \times 0.02 = 200$. With a copy: $5{,}000 \times (0.1 \times 0.02 + 0.023) = 125$. The difference is 75 a month.
What is missing is to ask what happens when the copy is late. If the team sets prices from it, a day's delay may cost more than 75.
:::

::: exercicio 4. Why one at a time fails
Two parts, X and Y, cost 50 each here and 40 each there. The traffic between them costs $w$ if they are apart. For which values of $w$ does each move alone make things worse and both together improve them? Generalise to $n$ equal parts, all connected to all.
:::
::: solucao
Alone: it gains 10 and pays $w$. It gets worse if $w > 10$. Together: they gain 20 and pay zero. They always improve. It holds for every $w > 10$.
With $n$ parts, moving $k$ of them gains $10k$ and pays $w\,k(n-k)$. The balance is $k\,[10 - w(n-k)]$. It is negative while $n - k > 10/w$. The step from $k$ to $k+1$ changes the balance by $10 - w(n - 2k - 1)$: it only helps once almost half have gone. And the total balance only turns positive when fewer than $10/w$ parts remain. Those who advance one step at a time, measuring, give up at the start. The more the parts talk, the further away is the point at which things improve.
:::

::: exercicio 5. Qualifying paper: the Cacto pharmacy chain
A fictional case, with data that conflicts. Everything runs on AWS, in São Paulo. The drawing with volumes says, per month: 40 TB of images and app traffic to customers; 8 TB sent to an artificial intelligence service in another cloud, over the internet; 300 TB between zones, from a message queue; 50 TB through NAT; 20 TB of backup to Virginia. The transfer and NAT bill adds up to 26 thousand dollars. A consultancy proposes taking the queue to a single zone. The technology director prefers to wait: "in January 2027 egress becomes free". The finance director wants to move everything to Virginia, "where it costs a third". The app stores medical prescriptions. Write the recommendation on one page, using the lesson's prices. For the internet, use 0.15 up to 10,240 GB and 0.138 for the rest.
:::
::: solucao
**The sum of the drawing.** Internet: 48 TB in total, $10{,}240 \times 0.15 + 37{,}760 \times 0.138 = 6{,}747$. Zones: $300{,}000 \times 0.02 = 6{,}000$. NAT: $50{,}000 \times 0.093 = 4{,}650$. Copy: $20{,}000 \times 0.138 = 2{,}760$. Total: 20,157.

**What does not add up.** The bill has 5,800 more. Over a fifth of the bill passes through an arrow nobody drew, or through fixed hourly prices. Finding that part comes before any project. The bill separated by type of use gives the answer in a day.

**The queue in a single zone.** It saves up to 6,000 and trades that for stopping when the zone stops. There is a middle way: read from the copy in your own zone and write in your own zone. That preserves the copies. By the lesson's sum, with one reading group, sixty per cent comes from the copies and stays, about 3,600, and about 2,400 can go.

**"In January it becomes free."** The rule is European and is about changing provider. The 40 TB going to customers are not a switch. The 8 TB to the other cloud are daily use of two clouds, and the company is in Brazil. Waiting costs 4,650 a month in NAT, which already has a known fix.

**Virginia.** A third is the price of one line. Internet there: $10{,}240 \times 0.09 + 37{,}760 \times 0.085 = 4{,}131$, or 39% less. The move takes the whole archive at 0.138 per GB and puts the shop far from its buyers. And medical prescriptions are sensitive data: transferring them to another country has rules of its own, and the answer belongs to legal.

**Defensible answer A.** Week 1: find the 5,800. Week 2: a direct route for what NAT carries to the file service, and private endpoints for whatever else pays. Month 2: a queue with local reading. Keep the region.
**Defensible answer B.** Start with the queue, if measurement shows that NAT carries traffic that really needs inspection. The gain falls to 2,400, with less security risk.

| Criterion | Marks |
|---|---|
| adds up the drawing and notes the 5,800 without an owner | 2 |
| charges both ends between zones and separates copying from reading | 2 |
| explains why the European rule does not solve it | 2 |
| recalculates Virginia, rather than accepting "a third" | 1 |
| treats medical prescriptions as a limit, and calls legal | 1 |
| puts order and dates on the actions | 1 |
| says what would change their mind | 1 |

Marks are lost by anyone who starts with the images because the internet has the highest price.
:::

## A feasible research project
**Question.** Does writing volume and price on the arrows of a drawing improve the decision of whoever reads it?

**Method.** Assign 60 people who work with systems at random to two groups. Both receive the same case and three proposals. One sees the ordinary drawing. The other sees the drawing with GB a month and price on each arrow. Each person chooses a proposal and estimates the cost.

**Data.** Whether they pick the cheapest proposal, the error of the estimate and the time taken. Ask them also to mark the most expensive arrow.

**Threats.** A single case may favour one group; use three and vary the order. Those who take part like the subject. Deciding in half an hour, without colleagues, differs from deciding in a company.

**What you learn in any case.** If it helps, there is a cheap habit to adopt. If it does not, perhaps the problem lies in not having the volumes, and the next study is about measuring.

# lembrar
## The debate: is the egress fee a price or a lock?
::: debate It is a price
Networks cost money, and those who use more should pay more. If egress were free, those who hardly move data would pay for those who move a lot, inside the price of the machine. The Toulouse model gives this side partial support: a fee equal to the cost is best for the sum [@biglaiser2026, p. 11].
:::

::: debate It is a lock
Entry and exit use the same equipment, and only one is charged. List prices stood still, and the CMA did not see AWS pass its full efficiency gains on to customers [@cma2025, p. 341, 378]. The CMA concluded that the fee reduces the will and the ability to switch [@cma2025, p. 15]. The same model shows that, without a rule, the fee rises above cost and holds people who would switch [@biglaiser2026, p. 8].
:::

Both sides may be right, because they are talking about different numbers. The useful question is **how much** of the fee is cost. Regulators had access to part of that and published it with passages blacked out. While the number is not public, treat the fee as an item for negotiation, and not as a law of physics.

## What is not yet known
::: aberto Who changes cloud when the fee disappears?
**Why it is open.** Free egress programmes have existed since 2024, and the CMA recorded in October 2026 that uptake was limited [@cma2026]. The European ban begins in January 2027.
**How to investigate.** Compare similar companies on both sides of the rule's border, before and after, measuring partial and total switching.
**Threat.** Providers extend programmes to other countries, and the comparison loses its contrast.
**What would change the conclusion.** A jump in switching among small customers, on whom the fee weighs most.
:::

::: aberto Will providers raise another barrier?
**Why it is open.** It is the Toulouse model's prediction when the fee is limited [@biglaiser2026, p. 15]. It is theory, still without data.
**How to investigate.** Track for three years how many services in each cloud have an open equivalent, and how much work it takes to move a test application.
**Threat.** New services are born without an equivalent because they are new, and that gets confused with strategy.
:::

::: aberto What is the best place for each part, with three or more places?
**Why it is open.** The problem is intractable in the general case [@dahlhaus1994]. Planners such as Berkeley's solve the transport of a file, and not the place of a whole system [@jain2023; @wooders2024].
**How to investigate.** Collect real drawings with volumes and compare approximations with the exact solution in small cases.
**Threat.** Companies do not publish the volumes of their own arrows.
:::

::: aberto How much of the fee is cost?
**Why it is open.** The CMA analysed costs and margins and published the numbers covered by confidentiality [@cma2025, p. 341]. The Toulouse model needs that cost to say what the right fee is, and treats it as a letter [@biglaiser2026, p. 11].
**How to investigate.** Compare the tariff with what smaller providers charge and with the wholesale network price in each city, year by year.
**Threat.** A small provider may sell egress cheaply to attract people and recover it on another line. Its price is not the cost either.
:::

## For those who are starting out
If you can keep only one image, keep that of the drawing with numbers on the arrows. It fits on one sheet, can be made with estimates and gets better every time someone corrects it. The first wrong version, on the wall, is worth more than the perfect version nobody started.

## Four ideas to take with you
**Volume first.** The price per GB varies little. The volume varies by thousands of times.

**Count the legs.** One arrow can pay three times, and the same stretch can have two prices, one in each direction.

**Move the group, or do not move.** Parts that talk a lot go together. Testing one at a time gives the wrong answer with the right data.

**Write down what is small.** A small fee, recorded with its amount and date, stops being a surprise on the day it grows.
