# ideia
## A class is a contract with several prices
The first pass showed two prices: keeping and reading. The full definition has five parts, and each provider's page scatters them across different tabs.

::: definicao Storage class, in this lesson
A **class** is a set of charging rules and promises applied to each stored object. There are five rules: storage price per GB per month, read price per GB, price per operation, minimum time charged and minimum size charged. The promise has two parts: how long the data takes to come back and how often it is available.
:::

The definition is this lesson's own. Google describes a class in a drier and more revealing way: a piece of metadata that every object carries and that affects its availability and pricing model [@gcpclasses]. Notice what that means. Changing class may not move the file anywhere. It changes the label that says how the file will be charged.

The three largest providers use the same shape with different numbers. I read the pages on 28 December 2026.

| Rule | AWS | Azure | Google |
|---|---|---|---|
| minimum time in the cold classes | 30, 90 and 180 days | 30, 90 and 180 days | 30, 90 and 365 days |
| minimum size charged | 128 KB in three classes | the tiers page mentions none | none |
| the coldest one responds | in hours | in up to 15 hours | with low latency |
| reading the cold class | charged per GB | charged per GB | charged per GB |

The sources are the AWS price list and documentation [@s3precos; @s3ciclo], the Azure tiers overview [@azurecamadas] and Google's classes page [@gcpclasses]. Three similar names hide three contracts. Google's coldest class responds without a wait and ties you in for a year. Azure's coldest ties you in for half a year and may take 15 hours to return the file. A rule copied from one cloud to another changes meaning on the way.

## The price per gigabyte is a choice made by the seller
Why does a cheap class exist? There are two answers, and both are partly true.

**The engineering answer: it costs less to run.** Keeping data that nobody reads needs disk, and needs almost no disk arm, network or processor. Research shows two ways to use that.

The first is to **repeat less**. Facebook kept each photo in the equivalent of 3.6 copies: three replicas, each with an extra protection of 1.2. For content that had already cooled, the team built another system. It splits the data into ten blocks, adds four for protection and combines different data centres. Usage fell to 2.8 and then to 2.1 equivalent copies, while still surviving the loss of a data centre [@muralidhar2014, p. 383-384, 387]. Check it: $3.6 = 3 \times 1.2$, and $2.1 = 14/10 \times 1.5$. That is 42% less disk for the same photo.

The second is to **switch on less**. Microsoft Research built a rack of 1,152 disks in which only 8% can spin at the same time. Power, cooling and network were sized for that [@balakrishnan2014, p. 351]. The rack is cheaper because it *cannot* serve many people at once.

```svg alt="Two rows of disks to keep one photo: above, 3.6 disks for hot content; below, 2.1 disks for content that has cooled" legenda="Each full square is one whole disk used for one disk of photos. The lower design survives the same failures and supports fewer reads."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="24" y="30" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">hot: many reads</text><rect x="24" y="42" width="54.0" height="54" rx="4" fill="#fb8b8b"/><rect x="24" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="86" y="42" width="54.0" height="54" rx="4" fill="#fb8b8b"/><rect x="86" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="148" y="42" width="54.0" height="54" rx="4" fill="#fb8b8b"/><rect x="148" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="210" y="42" width="32.4" height="54" rx="4" fill="#fb8b8b"/><rect x="210" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="290" y="66" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">3.6 disks</text><text x="290" y="88" font-size="15" text-anchor="start" fill="#a9b7c6">for 1 of data</text><text x="24" y="142" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">cooled: few reads</text><rect x="24" y="154" width="54.0" height="54" rx="4" fill="#6aaeff"/><rect x="24" y="154" width="54" height="54" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="86" y="154" width="54.0" height="54" rx="4" fill="#6aaeff"/><rect x="86" y="154" width="54" height="54" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="148" y="154" width="5.4" height="54" rx="4" fill="#6aaeff"/><rect x="148" y="154" width="54" height="54" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="290" y="178" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">2.1 disks</text><text x="290" y="200" font-size="15" text-anchor="start" fill="#a9b7c6">for 1 of data</text></svg>
```

The read price, in this answer, is the shadow of a physical limit. The cold class has few arms, and the fee keeps away those who would need many.

**The economics answer: it separates customers.** A seller does not know who reads a lot and who reads a little. A single price either loses the archive customers or leaves money on the table with the others. An old way out is to publish a menu and let customers sort themselves. Deneckere and McAfee studied the extreme case: manufacturers that damage part of their output on purpose, in order to sell it cheaper to those who pay less. According to the paper's abstract, this is common, and it can end better for everyone [@deneckere1996].

An example with made-up numbers shows the mechanism. There are two customers, each with a thousand GB. The archive reads 100 GB a month and will pay up to 60. The studio reads 2,000 GB and will pay up to 110.

| What the provider offers | The archive pays | The studio pays | Revenue |
|---|---|---|---|
| one price, 110 | nothing, it leaves | 110 | 110 |
| one price, 60 | 60 | 60 | 120 |
| standard at 100, or cold at 50 plus 0.04 per GB read | 54, in cold | 100, in standard | 154 |

The menu earns more and still serves both. Remove the read fee and it falls apart: the studio would move to the class at 50. **The read fee is the fence that keeps each customer in their class.** It can exist even if reading costs the seller nothing extra.

Is the cold class a product damaged on purpose? Public documentation does not let us know. There is a clue in each direction. Google states that all its classes have the same durability and the same fast response [@gcpclasses], which suggests that the difference lies more in the tariff than in the machine. The 8% rack shows that different machines do exist. This reading is the lesson's own, and no provider publishes its internal cost.

The question has a practical use. If the read fee covers a physical limit, it will tend to stay. If it separates customers, it may be **negotiable** in a large contract. It is worth asking.

## The idea was born with a clock, in 1987
Ashtree's sum has a famous ancestor. In 1987 Jim Gray and Franco Putzolu asked when it pays to keep a page of data in memory, which is expensive, rather than fetch it from disk, which is cheap and slow. The answer became a motto: five minutes. Ten years later, Gray and Goetz Graefe redid the sum in a one-line formula [@gray1997, p. 2]:

$$ T = \frac{\text{pages per MB}}{\text{reads per second per disk}} \times \frac{\text{price of the disk}}{\text{price of a MB of memory}} $$

With the 1997 numbers, 128 pages per MB, 64 reads per second, 2,000 dollars for the disk and 15 for a MB of memory, $T = 2 \times 133 = 266$ seconds. Data read again sooner than that deserves memory. After that, disk.

Read the formula slowly, because it explains this lesson. The first factor is technology, and the second is price. In ten years both changed tenfold, in opposite directions, and the result hardly moved [@gray1997, p. 3]. The number became famous, and the useful part is the method: **the border between two tiers is an interval between reads, and it is worked out again when prices change**.

Turn Ashtree's sum inside out and it has the same shape. Breaking even at 1.25 reads a month is the same as one read every 24 days. Ashtree has its own 24-day rule. With AWS public prices in Virginia, dated 14 December 2026, the border between the standard class and the infrequent access class is at 29 days. In São Paulo, with other prices, it is at 16 [@s3precos].

A team from memory companies and Stanford redid Gray's sum for today's artificial intelligence machines and warns that the interval between memory and flash has fallen from minutes to a few seconds [@zhang2025, p. 1]. The famous rule has aged, and the sum still stands.

## Moving cold files is a forty-year-old job
In 1981 Alan Jay Smith published a study with 13 months of real file use on disk. He wanted to know which files to send to tape. The conclusion in the abstract fits inside your lifecycle rule: criteria that combine **the size of the file and the time since last use** work well. One of them is acceptable and needs hardly any arithmetic: multiply the two and move the largest product [@smith1981].

Notice what today's rules tend to forget. They ask about age and leave size out. Smith already knew that moving one large, idle file earns more than moving a thousand small ones.

In 1993 Ethan Miller and Randy Katz looked at two years of a climate research centre in the United States, with more than 900,000 files. Half of them were never read in that period, and another 25% were read only once. And 44% had been written once and never read [@miller1993, p. 429]. The study has a sentence worth keeping: reads swung far more than writes, because readers are people and writers are machines [@miller1993, p. 421].

Thirty years later, Microsoft's archive repeated the portrait on another scale: for every MB read, 47 were written [@silica2023, p. 3]. Humanity keeps far more than it rereads. What the cloud adds is that the price of this surplus appears every month.

## Paper records already had three classes
People who look after records have known this for longer than computing has existed. In 1940 Philip Brooks proposed looking at a record as something that has a life, at a meeting of archivists in Washington [@costafilho2016, p. 43]. From there came the practice of taking less used paper to remote, cheap stores, and deciding later whether to destroy it or keep it for ever.

Brazil's archives law fixed three names. A **current** record is in progress or is consulted often. An **intermediate** one is no longer in current use and awaits disposal or transfer. A **permanent** one has historical, evidential or informational value and must be preserved [@lei8159, art. 8]. The definition of current uses the same measure as this lesson: how often the record is consulted.

The resemblance is strong, and the difference teaches more.

| | Class in the cloud | Age of the record |
|---|---|---|
| what defines it | price of keeping and reading | use and value |
| who decides | whoever pays the bill | a committee, with a written rule |
| what it asks | how many times will it be read? | what is it for, and for whom? |
| how it ends | it does not say | disposal or permanent keeping |

The last row is the gap the cloud leaves open. A class rule says where the file goes at 60 days. It does not say whether the file should exist at 60 years.

And archivists have already criticised their own model. Cássio Costa Filho, in a master's dissertation at the University of Brasília, concludes that the life cycle is a real foundation of the field and that it is too narrow for digital records: the phases are too sharply marked, and the path is linear [@costafilho2016, p. 8]. A digital record can be current for one person and historical for another on the same afternoon. The Australian school answers with a continuous model, with no doors between phases. Keep the criticism in mind: it returns when we ask **cold for whom**.

## Libraries did the same sum with books
University libraries also ran out of shelves, and also built a remote store. Paul Courant and Matthew Nielsen worked out what it costs to keep a book for ever, at today's value, in both places [@courant2010, p. 91]:

| In 2009 dollars, per book | Open stacks | High-density store |
|---|---|---|
| building, maintenance, cleaning, power and staff | 137.31 | 19.32 |
| circulation | 4.58 | 9.45 |
| total | 141.89 | 28.77 |

The first row is storage and the second is reading. The structure is that of the cold class: keeping falls to a seventh, and fetching costs more. It costs more than the table shows, because the two places have different use. The authors assume that 13% of the books on open stacks and 2% of those in the store circulate each year [@courant2010, p. 95]. Per loan, the store costs about 13 times as much.

You can find the break-even, which the text does not work out. One loan a year, for ever, costs $4.58/0.13 = 35$ in the stacks and $9.45/0.02 = 473$ in the store. Storage saves 118. Divide 118 by 438 and you reach 0.27: one loan every four years, more or less. Books read less often than that cost less in the store.

The book teaches something that the digital file hides. When the University of Chicago discussed its store, a committee of academics argued for keeping it **on** campus, so that research would have immediate access to integrated collections [@courant2010, p. 25]. The cost per book did not change its formula. What changed was who sat at the table when it was used.

## Four neighbours that are not the same thing
**Backup** protects against loss. A cold class is not a copy: once deleted, it is gone in either.

**Retention** says how long to keep. The class says how to charge while you keep. How long data should live belongs to [aula:custodados].

**Cache** makes a second copy near the reader, and the original stays where it was. The class changes the original.

**Compression** reduces the gigabytes, and the bill of any class falls with them. It usually comes before a change of class, because it helps with storage *and* with reading.

# imagine
## What the storage unit gets right
The storage unit gets the main point right: rent and visits are separate charges, and the person deciding needs both. It is also right about the minimum month, which punishes those who move in and leave quickly.

And it is right about something the first pass did not say. The unit is far away **because someone chose to rent cheaply**. The remote land is what makes the price possible. Distance is a cost, and it is the cause of the discount.

## What it hides
**At the storage unit, you see the box before you travel.** In the cloud, a program reads for you. A search, an antivirus or a new report can open the whole archive in one night, and nobody feels the journey.

**A visit to the unit has a price per trip.** Reading in the cloud is charged by weight. Bringing the whole archive back costs the whole archive, even with one click.

**The unit charges for space, and a small box is cheap.** In a cold class with a minimum size, a thousand envelopes pay like a thousand boxes.

**The person who pays for the trip is the person who stored it.** In a company, whoever chooses the class is hardly ever the one who needs to read. In the story, Fábio moves, and Inês thinks twice. The cupboard picture has one person in it, and the real problem has two.

# preveja
## Two opposite mistakes live in the same team
People who see Ashtree's table tend to bet on the cold class, because they compare the only number printed in bold. It is an error of attention: the storage price is a number on the page, and the volume read has to be looked up at home.

The opposite mistake exists too, and it has been measured outside computing. Stefano DellaVigna and Ulrike Malmendier followed 7,752 people at three gyms in the United States for three years. You could pay by the month, with free use, or by the visit. Those who chose a monthly fee of over 70 dollars went 4.3 times a month on average and paid more than 17 dollars per visit. The multi-visit pass worked out at 10 [@dellavigna2006, p. 694]. Eight in ten monthly members would have spent less paying by the visit [@dellavigna2006, p. 695].

The explanation the authors prefer is overconfidence. People signing up predicted 9.5 visits a month and made 4.2 [@dellavigna2006, p. 695].

The standard class is the monthly fee: you pay more in order not to pay per use. The cold class is the visit pass. The translation to the cloud is this lesson's own, and the mechanism matches what is said in meetings: "leave it in standard, we will need it". Needing it is a prediction, and predictions about one's own future use tend to come out high.

| Mistake | Typical phrase | What is missing | Who pays |
|---|---|---|---|
| looking only at storage | "half the price, move everything" | the volume read | whoever reads |
| overestimating use | "leave it, we will need it" | the date of the last read | whoever pays the bill |

Both are corrected with the same data, the access log. That is why the fifth line on the sheet decides.

## Why hardly anyone suggests deleting
In Ashtree's conversation, the three options were to move everything, to move part, and to leave it alone. The fourth was missing. Nobody asked whether the recordings of a client who left in 2021 should exist.

Psychology has been studying this silence. Nick Neave, Pam Briggs, Kerry McKellar and Elizabeth Sillence created a questionnaire on digital accumulation at work and gave it to 424 people and then to another 203. Accumulating was common in both samples. Two factors appeared: difficulty deleting, linked to feeling, and accumulation, seen as the practical option that takes least effort [@neave2019, p. 16].

The finding that matters most here is another one. People with **data protection responsibilities** kept more. They also agreed more strongly with two statements: I am worried I might accidentally delete something important, and I feel a professional responsibility for these files [@neave2019, p. 14]. Those who should delete are those with the most to lose from deleting wrongly.

These are questionnaire answers, from people recruited by a research company, and the study shows association, not cause. This lesson's reading: the cold class is attractive **because** it postpones the hard decision. It turns "should we have this?" into "what does it cost to keep this?", and the second question puts nobody at risk. A good policy takes the weight off the person: a written period, a data owner who signs, and a time during which what was deleted can still come back.

## What a wrong prediction costs
Suppose you get it wrong. You think a dataset will be read 0.5 times a month, send it to the cold class, and it is read 1.5 times. How serious is that?

::: teorema The price of a wrong class
Take two classes with storage prices $g_q > g_f$, free reading in the first and $\ell$ per GB in the second, and let $r^* = (g_q - g_f)/\ell$ be the break-even. If the dataset is read $r$ times a month and sits in the wrong class, the loss per GB per month is exactly $\ell\,\lvert r - r^*\rvert$.
:::

::: demonstracao
The cost in hot is $g_q$ and in cold is $g_f + \ell r$. The difference is $g_f + \ell r - g_q = \ell r - \ell r^* = \ell\,(r - r^*)$. If $r > r^*$, cold is the wrong one and costs $\ell(r - r^*)$ more. If $r < r^*$, hot is the wrong one, and the excess is $\ell(r^* - r)$.
:::

In the example, the loss is $0.04 \times (1.5 - 1.25) = 0.01$ per GB. On a thousand GB, 10 a month. The prediction was out by a factor of three, and the damage was 10 in 100.

The formula tells you where to spend effort. **Close to the break-even, being wrong costs almost nothing.** Far from it, being wrong costs a lot and is hard to do, because the difference stands out. Anyone who asks for an expensive model to settle the doubtful cases is buying precision exactly where it is worth least.

An experiment reaches the same place. Andrzej Jackowski, in a doctoral thesis at the University of Warsaw, built a backup system that chooses between hot and cold storage for each piece of data, from the expected frequency of reading. Then he spoiled the prediction on purpose, ten times too high and ten times too low. The cost stayed close to that of the perfect prediction [@jackowski2023, p. 76]. On average across his tests, using only the hot class cost 61% more than mixing, and only the cold class, 30% more [@jackowski2023, p. 76]. These are synthetic backup workloads. The direction of the result is that of the theorem: separating matters a lot, and getting the decimal right, a little.

# rodar
## With three classes, the best price is a broken line
Ashtree's conversation compared two classes. Providers sell five or more. The rule generalises without losing its shape: each class is a straight line, and you always want to be on the lowest one.

Add a third, made-up class, **frozen**: 0.01 to keep and 0.12 per GB read. The bill for a thousand GB, by how much is read:

| Reads of the archive a month | Standard | Cold | Frozen | Best |
|---|---|---|---|---|
| 0 | 100 | 50 | 10 | frozen |
| 0.25 | 100 | 60 | 40 | frozen |
| 0.5 | 100 | 70 | 70 | tie |
| 0.75 | 100 | 80 | 100 | cold |
| 1.25 | 100 | 100 | 160 | tie |
| 2 | 100 | 130 | 250 | standard |

```svg alt="Three straight lines: standard, flat at 100; cold, rising from 50; frozen, rising more steeply from 10. A thick line always follows the lowest one and switches at 0.5 and 1.25 reads" legenda="Follow the thick line from left to right. It switches twice. Each class is only worth having on the stretch where it is the lowest."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M56 24V236H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M56 136L384 136" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 186L384 104" fill="none" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 226L312 34" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 226L136 166" fill="none" stroke="#34d399" stroke-width="6"/><path d="M136 166L256 136" fill="none" stroke="#c084fc" stroke-width="6"/><path d="M256 136L384 136" fill="none" stroke="#6aaeff" stroke-width="6"/><circle cx="136" cy="166" r="8" fill="#facc15"/><circle cx="256" cy="136" r="8" fill="#facc15"/><text x="140.0" y="194.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">0.5</text><text x="256.0" y="166.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">1.25</text><text x="350" y="158.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">standard</text><text x="362" y="98.0" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">cold</text><text x="219.2" y="86.0" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">frozen</text><text x="56" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="216" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="376" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="48" y="191.0" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><text x="48" y="141.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><text x="48" y="91.0" font-size="15" text-anchor="end" fill="#a9b7c6">150</text><text x="220" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">reads of the archive a month</text></svg>
```

The program below makes the same choice. Change the prices to those of your own cloud and see where the switches happen.

```python rodar
classes = {
    "standard": (0.10, 0.00),
    "cold": (0.05, 0.04),
    "frozen": (0.01, 0.12),
}


def bill(tier, reads):
    keep, read = classes[tier]
    return keep + read * reads


for reads in [0, 0.25, 0.4, 0.75, 1.2, 2]:
    best = min(classes, key=lambda c: bill(c, reads))
    value = bill(best, reads) * 1000
    print(f"{reads:5.2f} reads: {best:8} {value:6.1f}")
```

The thick line has a property that decides a good deal, and it deserves a proof.

::: teorema The best bill is concave
Let $m(r)$ be the lowest cost, among all the classes, of keeping a GB read $r$ times a month. If each class $i$ costs $g_i + \ell_i r$, then $m$ is concave: for $0 \le \alpha \le 1$,
$$ m(\alpha r_1 + (1-\alpha) r_2) \ge \alpha\, m(r_1) + (1-\alpha)\, m(r_2) $$
:::

::: demonstracao
Let $i$ be the cheapest class at the middle point $\alpha r_1 + (1-\alpha) r_2$. Because its cost is a straight line, the cost of $i$ there is $\alpha(g_i + \ell_i r_1) + (1-\alpha)(g_i + \ell_i r_2)$. Each bracket is the cost of one class at $r_1$ or at $r_2$, and so is at least $m(r_1)$ or $m(r_2)$. Substitute, and the inequality appears.
:::

Translate it. $m$ at the middle point is what you pay when you treat two datasets as one, with the average reading. The sum on the right is what you pay when you separate them. **Separating datasets that are read differently never makes the storage and reading bill worse.** It can tie, when both would fall into the same class.

That is why Ashtree's second option won. The average for the archive is 2 reads, and the right class for 2 is standard: 100. Separated, the old recordings have 0.5 reads and the new ones have 4.25. The bill falls to 82. The 18 is the value of knowing the difference between the two.

The real distribution of reads is very uneven. In a large corporate archive, the Adobe team saw a few datasets concentrate the accesses and most receive almost none [@mukherjee2023, p. 1]. The more uneven it is, the more separating is worth. The average is the worst possible summary of an archive like that.

## The menu weighs more than the prediction
The same Adobe team published a table that deserves to be read line by line. For one account with about 700 TB in 760 datasets, it compared ways of choosing the class. The number is the saving compared with leaving everything in hot [@mukherjee2023, p. 6].

| How the class is chosen | Months | Saving |
|---|---|---|
| hot, if read in the last two months | 4 | 2.7% |
| hot, if read in the last month | 4 | 3.3% |
| repeat last month's best class | 2 | 5.1% |
| two classes, reads **predicted** by a model | 4 | 13.58% |
| two classes, reads **known** in advance | 4 | 13.62% |
| two classes, reads known | 6 | 15.4% |
| three classes, including archive, reads known | 6 | 43.8% |

Three messages. **It was read recently** is a weak clue: the rule every tool offers earns a fifth of what the model earns. **Guessing better helps no further**: between predicting and knowing the future there is 0.04 of a point. **One more class** almost triples the gain. Anyone debating which model to use, with two classes on the table, is in the wrong conversation.

The limits. It is one account, at one company, and the six-month numbers are projections. The plain rule loses in part because it looks at the last read and forgets size. And the archive class takes hours, which not every dataset can accept.

In Brazil, Flávio Motta's doctoral thesis, defended in January 2026 at the Federal University of Viçosa, compared 13 algorithms on real Dropbox traces. The abstract reports savings of up to 37% with two classes and up to 40% with three [@motta2026]. There, the third class added little. The two studies use different prices, data and baselines, and so the percentages cannot be compared. What you can take away is the question: how much of the gain comes from prediction, and how much from the menu?

## How much to separate: the label has a price too
If separating never makes things worse, why not decide file by file? Because the theorem covers only storage and reading. Watching each object costs money.

AWS and Google sell this service ready made. The program watches the last read of each object and moves it between tiers by itself. The published price is the same in both: 0.0025 dollars a month per thousand objects [@s3precos; @gcpprecos]. In exchange, reading from the automatic tiers with fast response carries no fee per GB at AWS.

When does it pay? In Virginia, dropping from the frequent tier to the infrequent one saves 0.0105 per GB. Watching costs 0.0000025 per object. Divide: the object needs at least 238 KB for the watching to pay for itself, when idle, on that first drop. On the next tier the saving rises to 0.019, and the limit falls to 132 KB. This is the lesson's own sum, and it helps to explain why both providers leave objects under 128 KB out of the watching, and out of the fee.

This service has a well-known relative: **insurance**. You pay a small, certain amount in order not to have to predict. It is worth it when nobody knows how the data will be read. It loses when the answer is plain: a record that the law requires you to keep and nobody opens needs no watching.

## The bad month has an unknown date and a known size
Ashtree's winning option costs 82 in an ordinary month. The sheet warns that a month with a full reread goes over 100. How much does that weigh?

The old part costs 30 for storage and 12 for reading. Rereading the 600 GB adds 24. Suppose, with a made-up number, that each month there is a 5% chance of someone asking for the whole archive. The expected average cost rises by $0.05 \times 24 = 1.2$ a month. That is next to nothing, and the decision stays the same.

A budget, though, does not live on averages. The chance of **at least one** bad month in twelve is $1 - 0.95^{12} = 46\%$. Almost heads or tails. If nobody gave warning, that month becomes a meeting about "the cold class mistake", and someone moves everything back to standard.

From this comes a rule for living together: the **choice** uses the average, and the **warning** uses the worst month. Write both numbers on the same line. "It costs 82, and in a year there is almost an even chance of one month at 106."

## Not knowing the future costs twice as much at most
The most common case is still missing. The file has been idle for ten days in the hot class. It will be read tomorrow, or never again. Do you move it now or wait?

The problem is famous in the theory of algorithms under the name of **ski rental**. Someone on holiday in the snow does not know how many days they will ski. Renting costs a little a day, and buying costs a lot at once. The known rule is to rent until the spending equals the purchase price, and then buy. It never spends more than twice what someone who guesses the future would spend, and no fixed rule does better [@kumar2018, p. 2].

At Ashtree, each idle month in the hot class wastes $\delta = 0.05$ per GB. Moving to cold and then needing to read once costs $K = 0.04$. The rule says to wait $K/\delta = 0.8$ of a month, or 24 idle days.

::: teorema Wait as long as a mistake would cost
A file stays idle for a time $X$ that nobody knows. Waiting in the hot class costs $\delta$ a month. Moving costs $K$, once. The rule "move after $T = K/\delta$ without a read" spends at most twice what someone who knew $X$ would spend.
:::

::: demonstracao
Someone who knows $X$ spends the smaller of $\delta X$, by always waiting, and $K$, by moving at once. Two cases.
If $X \le T$, the rule never moves and spends $\delta X$. Since $\delta X \le \delta T = K$, that is the best possible.
If $X > T$, the rule waits and moves: it spends $\delta T + K = 2K$. The best possible is $K$, because $\delta X > K$. The ratio is 2.
:::

The same sum judges any other wait. If the rule is to move at 60 days, and the file is never read again, it spends $0.05 \times 2 + 0.04 = 0.14$, against 0.04 for someone who knew: 3.5 times. This seems to condemn Ashtree's 60 days, and it does not. The theorem protects against the worst case, for someone who **knows nothing**. Ashtree knows something: it looked at the logs and saw reading fall at that age.

And there is a middle ground between knowing nothing and trusting the prediction. Ravi Kumar, Manish Purohit and Zoya Svitkina showed how to use a prediction in ski rental without becoming its hostage. A dial $\lambda$, between 0 and 1, sets the trust. If the prediction is right, spending stays within $1 + \lambda$ times the ideal. If it is terrible, spending does not pass $1 + 1/\lambda$ [@kumar2018, p. 2]. With $\lambda = 0.5$, the good case is 1.5 and the bad case is 3. Trust has a price, and here it is written down.

For users' files, Mingyu Liu, Li Pan and Shijun Liu proposed a randomised rule, with a calculated guarantee, and tested it in a simulation with real video access traces [@liu2021]. Randomness helps because it stops the worst case from always being the same one.

# linhas
## Line 2: "reading is not charged" holds up to the door
The standard class on the sheet does not charge for reading. In real clouds, it does not charge for *retrieval* per GB. There is still the price per request and, if the data leaves the region or the cloud, the price of transport. Both come on top in any class. Transport is the subject of [aula:egresscusto], the next lesson in this block.

The request charge is almost always small, with one exception that sinks projects: many tiny files. In a commercial archive service at Microsoft, 58.7% of reads were for files of up to 4 MB, and together they made up 1.2% of the bytes read [@silica2023, p. 3]. A price per GB hardly sees those reads. A price per operation sees nothing else.

## Line 3: the second price shifts with the region
A Brazilian company reads a guide written in the United States and copies the rule. The table shows what it is copying. Prices from the AWS public list of 14 December 2026, first band, in dollars per GB [@s3precos].

| S3 class | Virginia, storage | São Paulo, storage | Reading, in both |
|---|---|---|---|
| Standard | 0.0230 | 0.0405 | 0 |
| Standard-IA | 0.0125 | 0.0221 | 0.01 |
| Glacier Instant Retrieval | 0.0040 | 0.0083 | 0.03 |

Storage costs 76% to 108% more in São Paulo. Reading costs the same. That pushes the break-evens to the right:

| Border | Virginia | São Paulo |
|---|---|---|
| Standard and Standard-IA | 1.05 reads a month | 1.84 |
| Standard-IA and Glacier Instant | 0.43 | 0.69 |

Check the first: $(0.0405 - 0.0221) \div 0.01 = 1.84$. A dataset read 1.5 times a month belongs in the standard class in Virginia and in the infrequent one in São Paulo. **In an expensive region, cooling pays sooner.** The copied rule leaves money on the table, and the rule is not to blame: the fault lies with carrying the number over without the sum behind it.

## Line 4: the minimum size has a break-even of its own
"Minimum time and minimum size charges apply." The second half has a short formula. If the cold class charges at least $s_{min}$ per file, a file of size $s$ costs less in cold when $g_f\,s_{min} < g_q\,s$, that is, when

$$ s > s_{min}\,\frac{g_f}{g_q} $$

At Ashtree, $128 \times 0.05/0.10 = 64$ KB. A file of 100 KB pays like one of 128 and is still cheaper in cold. The minimum size is not the break-even; the break-even is the minimum multiplied by the ratio of the prices.

With the real prices in Virginia, the break-even is 70 KB for Standard-IA and 22 KB for Glacier Instant Retrieval. The second matches what the design company Canva published about its own archive: at around 20 KB, the standard class wins again [@canva2023]. The text gives that point for both cold classes, and by the price table it only fits the cheaper one.

Classes that respond in hours charge differently. Each archived object gains 32 KB of index, at the cold class price, and 8 KB of name and metadata, at the standard class price [@s3ciclo]. A million small photos bring 40 GB of paperwork with them.

## The minimum time costs more when you do not know when you will delete
The first pass found the 15-day break-even for a file with a **known** life. Temporary files rarely have an appointed hour of death. What changes?

Let $m$ be the minimum time charged and $L$ the life of the file, which varies. In the hot class the average cost is $g_q\,\mathbb{E}[L]$. In cold, each file pays the larger of its life and the minimum: $g_f\,\mathbb{E}[\max(L, m)]$. Since the larger of two numbers is never smaller than either, $\mathbb{E}[\max(L,m)] \ge \max(\mathbb{E}[L], m)$. Uncertainty can only make cold dearer.

Two batches show the effect, with Ashtree's table and a one-month minimum. In the first, every file lives exactly one month. In the second, half live one day and half live 59 days. The average is the same, 30 days.

| Batch of a thousand GB | Standard | Cold |
|---|---|---|
| all live 30 days | 100 | 50 |
| half live 1 day, half live 59 | 100 | $500 \times 0.05 \times (1 + 59/30) = 74$ |

Cold still wins, and its advantage has halved. The part that lives one day was charged for thirty. The way out is the usual one: separate. One-day files have a name, a folder or an origin that gives them away, and leaving them in standard lowers the second batch's bill to $1.7 + 49.2 = 51$.

The same charge catches a less visible case: **rewriting**. Replacing the content of an object counts as deleting the old one. In all three clouds, overwriting before the minimum pays the rest of it [@s3precos; @azurecamadas; @gcpprecos]. A table refreshed every night, placed in a 90-day class, pays for 90 versions at once.

## The price of moving decides how many months it takes to pay off
The sheet did not include the moving fee. It is charged **per object**, and the saving comes **per gigabyte**. Let $k$ be the fee per object, $s$ the size in GB and $\Delta$ the difference in storage price per GB per month. The move pays off in

$$ M = \frac{k}{\Delta\, s} \text{ months} $$

Moving objects to Glacier Instant Retrieval costs 0.02 dollars per thousand [@s3precos]. The months to break even, with no reading at all:

| Object size | Coming from Standard | Coming from Standard-IA |
|---|---|---|
| 128 KB | 8.2 | 18.4 |
| 400 KB | 2.6 | 5.9 |
| 1 MB | 1.1 | 2.4 |
| 10 MB | 0.1 | 0.2 |

Canva did this sum before touching 230 petabytes. Moving everything, more than 300 billion objects, would have cost over 6 million dollars. The team first chose the datasets with objects of 400 KB or more, which would pay off within six months [@canva2023]. The last column of the table gives 5.9 for that size. The two sums meet.

## One formula for size, time left and reading
Lines 3 and 4 and the moving fee look like three separate sums. They fit into one. Spread the fee $k$ over the $H$ months the object will go on existing. The cold class wins when monthly reads stay below

$$ r^*(s, H) = \frac{1}{\ell}\left(\Delta - \frac{k}{s\,H}\right) $$

With Virginia's prices, from Standard to Glacier Instant Retrieval, the limit in reads a month is:

| Size | 3 more months of life | 12 more months | 36 more months |
|---|---|---|---|
| 128 KB | never | 0.20 | 0.49 |
| 1 MB | 0.41 | 0.58 | 0.62 |
| 10 MB | 0.61 | 0.63 | 0.63 |

Read the table diagonally. A small object that will die soon should not move, however little it is read. A large object hardly feels the time limit. The 0.63 in the corner is the break-even with no fee, $0.019 \div 0.03$.

The same formula shows the effect of a **negotiated discount**. Suppose 20% off storage and nothing off reading, which is where many negotiations stop. The difference $\Delta$ shrinks by 20% and so does the break-even: from 0.63 to 0.51. Datasets that were right in the cold class are now wrong, without anyone having touched them. Whoever signs the contract needs to tell whoever wrote the rule. How to negotiate belongs to [aula:compromisso].

## Line 5: why age usually works, and when it misleads
"Editing read 2,000 GB." The number mixes yesterday's recordings with those from two years ago. Ashtree separated by age. Is that a guess, or does it have a basis?

It has been measured. The Facebook team followed nine types of content for two weeks, with a sample of one access in a thousand. In all of them, content less than a day old received more than a hundred times the requests of year-old content. In eight of the nine, the rate fell tenfold in less than a week [@muralidhar2014, p. 385]. The team set the move at **one month** for almost everything. Photos waited three months. Profile photos were never moved, because people kept looking at them [@muralidhar2014, p. 386].

One product, one company, and three answers. Age is a witness to reading, and it depends on the kind of thing stored.

You can say precisely what age has to do in order to work as a rule.

::: teorema Age works if reading falls with it
Let $\lambda(t)$ be the expected number of reads a month of a file aged $t$, and $r^*$ the break-even between the two classes. Ignore the moving fee.
(a) If $\lambda$ never rises, the best plan is to stay in hot until the age at which $\lambda(t)$ reaches $r^*$, and then move once only.
(b) If $\lambda$ is constant, age tells you nothing: either the file should be born in cold, or it should never go there.
:::

::: demonstracao
At time $t$, hot costs $g_q$ a month and cold costs $g_f + \ell\lambda(t)$. With no moving fee, the best plan picks the smaller of the two at every moment. Cold is smaller when $\lambda(t) < (g_q - g_f)/\ell = r^*$.
(a) If $\lambda$ never rises, once below $r^*$ it stays below. The choice changes at most once, from hot to cold.
(b) If $\lambda$ is constant, the comparison gives the same answer at every age. There is no age at which to move.
:::

Part (b) is the one most often forgotten. Rules such as "30 days without use, move" are applied to datasets that are read evenly all year round. There, the rule gains nothing: it only delays by 30 days a decision that could already have been made.

```svg alt="Two curves of reads a month against age. The green one falls and crosses the break-even line near two and a half months. The pink one stays flat below the break-even and shoots up near the eleventh month. A dashed line marks the break-even at 1.25" legenda="Where the green curve crosses the dashed line is the right age to move. The pink one rises again every year: there, age misleads, and the rule needs the calendar."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M50 24V220H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 165.0H384" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><path d="M71.6 49.5L77.0 83.6L82.4 106.3L87.8 122.6L93.2 134.8L98.6 144.2L104.0 151.8L109.4 158.0L114.8 163.2L120.2 167.5L125.6 171.3L131.0 174.5L136.4 177.4L141.8 179.9L147.2 182.1L152.6 184.1L158.0 185.9L163.4 187.5L168.8 189.0L174.2 190.3L179.6 191.6L185.0 192.7L190.4 193.8L195.8 194.7L201.2 195.6L206.6 196.5L212.0 197.3L217.4 198.0L222.8 198.7L228.2 199.3L233.6 199.9L239.0 200.5L244.4 201.1L249.8 201.6L255.2 202.1L260.6 202.5L266.0 202.9L271.4 203.4L276.8 203.8L282.2 204.1L287.6 204.5L293.0 204.8L298.4 205.2L303.8 205.5L309.2 205.8L314.6 206.1L320.0 206.4L325.4 206.6L330.8 206.9L336.2 207.1L341.6 207.4L347.0 207.6L352.4 207.8L357.8 208.0L363.2 208.2L368.6 208.4L374.0 208.6" fill="none" stroke="#34d399" stroke-width="4"/><path d="M50.0 200.2L293.0 200.2L320.0 193.6L338.9 61.6L357.8 193.6L374.0 200.2" fill="none" stroke="#f472b6" stroke-width="4"/><circle cx="117" cy="165" r="8" fill="#facc15"/><text x="128" y="58" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">falls with age</text><text x="306" y="42" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">year end</text><text x="200" y="155.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">break-even: 1.25</text><text x="50" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="131" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="212" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="293" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="374" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="216" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">age in months</text><text x="56" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">reads a month</text></svg>
```

And there is the third case, in which $\lambda$ **rises again**. The Adobe team shows datasets with falling, constant and periodic reading, and warns that moving after so many days of inactivity fails when there is year-on-year analysis [@mukherjee2023, p. 1-2]. The annual close rereads January in December. An audit rereads five years in one week. An old film wins a prize.

| Shape of reading | Example | Rule that fits |
|---|---|---|
| falls with age | video, photo, message | move by age |
| even | reference table | decide at birth |
| returns in cycles | annual close, tax return | move by the calendar |
| returns by chance | lawsuit, prize | move, and set money aside for the bad month |

## The day the archive wakes up
The most expensive case of a $\lambda$ that rises again has a new name: someone wants to train a model on the archive. Each training pass reads everything, and there are several.

Take an archive of 1,000 TB in Glacier Instant Retrieval, in Virginia, at first-band prices. It saves 19 thousand dollars a month compared with the standard class. One full read costs 30 thousand. Ten passes straight from the cold class cost 300 thousand, or 16 months of savings.

Reading once, leaving a copy in the standard class and training on it costs 30 thousand plus 23 thousand a month for the copy. Over two months, 76 thousand. The general rule is the one from the start of the lesson, with another clock: **if you expect more than one full read, bring it over once and read it from nearby**. Then delete the copy, on a fixed date, or it becomes the next forgotten line on the bill.

People planning such a project tend to add up machines and staff. The reading line needs to be in the request, because it is the one that shows up first.

## What counts as a read
The number that decides has a trap in its definition. In Azure's automatic service, downloading or writing an object counts as an access and restarts the clock. Looking up properties, metadata or tags does not [@azuresmart]. A security program that opens every file to examine it keeps the whole archive hot, and nobody in the company has read a thing.

Before using the log, separate the reads into three piles: by people, by systems that serve people, and by routines of the infrastructure itself. The third pile can be changed. A scan that reads everything every week can start reading only what is new, and the archive cools without anyone losing access. Sometimes the best change of class starts with switching off a task.

## Waiting is a sixth price
The cheapest classes take hours to respond. The price table puts no value on that. You have to.

Compare two real classes in Virginia for 1,000 GB that nobody should need to read: the one that responds at once, for 4.00 dollars a month, and the one that responds in hours, for 0.99 [@s3precos]. The difference is 3.01 a month. Suppose that one urgent read, with a twelve-hour wait, causes a loss of 500. How many emergencies cancel the saving? $3.01 \div 500 = 0.6\%$ chance a month, or once every 14 years.

A scan requested in the middle of an operation happens more often than that. An accounting record from 2019 may not. That 500 is not on any provider's page. The person who knows its value is the person who waits.

# quebre
## Joining files solves the size and creates three questions
Fábio joined the thumbnails into packages. The bill fell to 4. The package charges somewhere else.

**Who finds it?** Ten million thumbnails became packages per project. Without an index saying which package holds each image, the archive exists and nobody finds anything. The index has to live in the standard class.

**Who opens it?** To see an 8 KB image, you open the package. If it holds 1 GB, the read you pay for may be 1 GB. Formats that allow reading a section avoid this, and the program has to know how to use them.

**Who deletes it?** A customer asks for her own images to be erased. They sit in the middle of a package with those of 900 other people. You have to bring it back, rewrite it and store it again, and the rewrite counts as deleting before the minimum time. Before joining personal data, join it by person or by deletion date.

The Warsaw thesis measured the second problem from the inside. With 1 MB blocks in the cold class, writing alone reached 40% of the bill. The best average size was 16 MB: below that, you pay per operation; above it, rewriting becomes expensive when part of the content dies [@jackowski2023, p. 74]. These are AWS prices from 2023 and backup data. The shape of the answer, a valley in the middle, should survive a change of prices.

## The trap was so common that it became a factory setting
Until September 2024, a lifecycle rule in Amazon S3 could archive tiny objects in the coldest classes without warning. Since then, the default behaviour leaves objects under 128 KB out of any transition. The documentation explains the reason: the fee per object can exceed the saving [@s3ciclo].

Read the small print. Rules created **before** that date keep the old behaviour until someone edits them [@s3ciclo]. A company with rules from 2021 may be paying for a trap that the supplier has already disarmed for everyone else. It is a ten-minute check.

The same page holds another catch: the move to the deepest S3 class goes one way. To come back, you have to restore a temporary copy and write the object again [@s3ciclo]. A wrong rule in that direction is not undone by deleting the rule.

## The fear of reading is also wrong
After so many warnings about reading, someone concludes that a cold class is a trap. Niklas Krumm and Noah Hoffman, from laboratory medicine at the University of Washington, did the sum for genetic tests and reached the opposite view.

Their case: a thousand tests a year, 6 GB each, ten years of storage. Leaving everything in the AWS standard class cost 12.39 dollars per test. Three months in standard and the rest in the coldest class cost 0.88 [@krumm2020]. And the reading? Even when 10% of the cases were reread, it stayed between 1% and 5% of the cost per test. The authors say in so many words that reading, feared as a hidden cost, rarely weighs much in a clinical laboratory [@krumm2020].

Why do Ashtree and the laboratory disagree? Use the break-even. Ashtree reads its archive twice a month. The laboratory rereads a tenth of its own, over years. They are on the two sides of the same border.

Three limits of the study. The prices are from May 2020. The calculation leaves out operations per object and early deletion, as the text itself warns. And it measures the cost of keeping, without measuring what happens to a patient while the file takes hours to come back.

## A success story, read slowly
The Canva case is the most quoted on this subject: 1.6 million dollars to move about 80 billion objects, and 300 thousand dollars saved a month [@canva2023]. Divide, and the move pays off in 5.3 months. The sum agrees with the list price: 80 billion at 0.02 per thousand gives 1.6 million.

Now do a second sum. The text says that 130 petabytes sit in the new class. If all of it had come from Standard-IA, at list price, storage would fall by 1.1 million a month. The text declares 300 thousand. A large difference is left over, and it is not explained. It may be a negotiated discount, which shrinks the saving along with the price. It may be dearer reading. It may be new data, born there. There is no way to know.

This accuses nobody. It shows what to ask of any account like this: what the baseline was, which price was used, whether reading was included and who is telling the story. Here, the teller is the customer, on the supplier's blog.

Two lessons get through the sieve. They looked at the logs **first**: in one of the datasets, the standard class held 10% of the data and received 60% to 70% of the accesses. And they gave up on moving everything.

## A saving of how many per cent, compared with what?
The numbers in this lesson run from 30% to 90%, and almost all of them are true. What changes is the baseline.

| Account | Baseline of the comparison |
|---|---|
| Adobe, 43.8% | everything in the hot class |
| Warsaw, 61% | everything in hot, against the mixture |
| Warsaw, 30% | everything in cold, against the mixture |
| laboratory, 93% | everything in hot for ten years |

The last one is this lesson's sum on 12.39 and 0.88. The baseline "everything in hot" is the most used and the most generous, because almost every company already has some rule. Anyone who moves by age today will not gain 43.8%. They will gain the difference between the rule they have and the one they will have, and in Adobe's table the plain rule was already worth 3%.

Always ask: **is this percentage against what I do today?** If the proposal cannot answer, ask for the current rule and the new one to be run over the same month of logs. It is cheap, and no file has to move.

## Twenty years do not fit in today's price table
A patient record in Brazil must be kept for at least twenty years after the last entry [@lei13787, art. 6]. Work out 1 TB for twenty years, at Virginia's prices, with no reading and no discounting for time:

| Plan | Total over 20 years, in dollars |
|---|---|
| everything in Standard | 5,520 |
| everything in Glacier Instant Retrieval | 960 |
| 2 years in Standard, 18 in Deep Archive | 766 |

The table assumes that today's price lasts twenty years. The habit is to assume the opposite: that storage always gets cheaper. David Rosenthal and colleagues attacked that belief in 2012. The price of disk had fallen at least 30% a year for decades, and the price of the clouds they compared was falling by at most 3% a year [@rosenthal2012, p. 6]. The benefit was not reaching those who rented.

The point can be updated. The first band of the AWS standard class cost 2.3 cents per GB in May 2020 [@krumm2020] and costs 2.3 cents on the December 2026 list [@s3precos]. In more than six years, the list price has not moved. What appeared were new classes. **Cheaper cloud storage now requires a decision from you.** Those who do not change class do not receive the fall.

The same group shows why this matters for long-lived archives. When prices fall fast, the money needed to keep data for a hundred years is small and predictable. When they fall slowly, it grows and becomes very sensitive to the exact rate [@rosenthal2012, p. 5]. A twenty-year plan needs a dated review, not a handsome table.

## Deleting has a ritual too
The fourth option, deleting, is not free of rules. In Brazilian public archives, disposing of records depends on authorisation from the public archive institution for that level of government, and records of permanent value cannot be sold and do not lose their protection over time [@lei8159, arts. 9 and 10]. For patient records, the law requires disposal to protect the patient's privacy and to be recorded, and opens an alternative few remember: returning the record to the person [@lei13787, art. 6].

This changes the design of the automatic rule. A line of configuration that deletes at seven years carries out, alone, a decision that in some cases requires a committee and a record. The prudent path has three beats: the machine **marks** what has expired, a person with authority **approves** the batch, and the machine **deletes** and keeps the receipt. The cold class makes a good waiting room between the first and the third.

This lesson describes Brazilian law and does not replace your legal department. Personal data also has data protection rules, which may require deleting *sooner*.

## Cold does not mean green
It is tempting to say that a cold class uses less energy. Research asks for care. A team from Carnegie Mellon and Microsoft measured that storage accounts for 33% of operational emissions and 61% of manufacturing emissions in Azure's general-purpose cloud [@mcallister2024, p. 1]. The energy these machines use hardly changes with activity: over a week, accesses varied a great deal, and power varied by 3% [@mcallister2024, p. 4]. A disk uses power to spin, with or without reading.

So reading less does not save energy in any visible way. What changes the footprint is the *equipment*: a rack of flash memory carries about ten times as much manufacturing emission per TB as a rack of disks [@mcallister2024, p. 3]. If the cold class lives on disks and the hot one on flash, the move helps. If both live in the same rack, the bill changes and the planet does not notice. None of the three providers says which it is on the page describing the class.

Deleting what nobody needs reduces both for certain. It is the option that the table of classes never shows.

## Cold for whom?
Ashtree's archive has 600 GB "hardly ever opened". Hardly ever, by whom? The measure is a sum, and a sum erases people.

Think of a public archive. The file on a family removed from a neighbourhood in 1978 is read once in twenty years. By frequency, it is the coldest data in the building. For the granddaughter looking for it, it is the only data that matters. Brazilian law guarantees anyone the right to receive information of interest to them held in the records of public bodies, within the legal time limit [@lei8159, art. 4]. A class that responds in hours fits within that limit. A read fee passed on to the person asking may not fit within the right.

The mechanism is the same inside a company. When reading starts to be charged, the bill tends to land in the budget of those who read, and the saving in the budget of those who store. People who research, review or audit learn to read less. Nobody forbade it. **A cold class is also a decision about who will give up asking.**

```svg alt="One decision splits into two boxes: who stores pays 30 less; who reads pays 12 more" legenda="Follow the yellow dot. The saving lands in one budget and the fee in another. The numbers are those of Ashtree's old recordings."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="20" y="70" width="160" height="104" rx="12" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="100" y="98" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">who stores</text><text x="100" y="128" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">30 less</text><text x="100" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">pays less</text><rect x="220" y="70" width="160" height="104" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="300" y="98" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">who reads</text><text x="300" y="128" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">12 more</text><text x="300" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">pays per GB</text><text x="200" y="30" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">one decision, two budgets</text><path d="M200 42V56M100 70V56H300V70" fill="none" stroke="#94a3b8" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 42V56H300V70"/></circle><text x="200" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b">only the right one learns to ask less</text></svg>
```

Rosenthal and colleagues saw the extreme form of the problem in 2012: with each access costing close to a month of storage, an institution could have the money to keep its data and not have the money to open it [@rosenthal2012, p. 4].

Three protections fit into any rule. Ask those who read a little, and not only those who read a lot. Leave the read fee in the budget of whoever chose the class. And keep in the standard class the catalogue that says what exists, because cold data that nobody knows about is already lost.

## What the evidence supports
| Claim | What exists | Confidence |
|---|---|---|
| reading falls with age | measurement at a social network, with nine types of content; a corporate archive | high for user content; does not carry over to reference data |
| separating hot from cold reduces the bill | proof, a thesis with simulation, and accounts | high |
| predicting precisely reduces it much further | one experiment in which a tenfold error hardly changed the cost | low, and against intuition |
| read fees ruin projects | depends on the side of the break-even; in a clinical laboratory, no | depends |
| a cold class emits less | providers do not publish the data | none |

# agora
## One sheet per dataset
The class rule is born from a sheet, and each line on it has an owner. The example is Ashtree's old recordings.

| Field | Filled in | Who knows |
|---|---|---|
| dataset | recordings over 60 days old | Dora |
| volume and number of files | 600 GB, 1,200 files | Fábio |
| typical size | 500 MB; none under 1 MB | Fábio |
| reads a month | 300 GB, or 0.5 of the dataset | access log |
| shape of reading | falls with age, no annual cycle | 13 months of log |
| acceptable wait | none; editing needs it at once | Inês |
| break-even | 1.25 reads a month | sum, with the date of the price |
| worst month | reread everything: 24 more | sum |
| how long to keep | five years after the contract | Dora, with legal |
| who reads little and would be harmed | clients who ask for a copy | Inês |

Notice the "13 months" line. With less than a year of log, an annual cycle is invisible. If you only have three months, write that on the sheet and set the review for after the annual close.

**When not to fill in the sheet.** A 50 GB dataset in Virginia costs a little over a dollar a month in the standard class. An hour's meeting with four people usually costs more than a year of it.

## Three datasets in São Paulo, at real prices
A fictional shop has three datasets in the São Paulo region. The usage is made up, and the prices are from the December 2026 list. Figures in dollars a month, without requests.

| Dataset | Volume | Reads a month | Standard | Standard-IA | Glacier Instant |
|---|---|---|---|---|---|
| system logs, 10 MB files | 2,000 GB | 0.2 | 81.00 | 48.20 | **28.60** |
| product photos, 300 KB files | 500 GB | 6 | **20.25** | 41.05 | 94.15 |
| monthly closes | 100 GB | 1 | 4.05 | **3.21** | 3.83 |

Check one cell: logs in Glacier Instant are $2{,}000 \times (0.0083 + 0.2 \times 0.03) = 28.60$.

The first dataset moves. It has 200,000 files, the move costs 4 dollars and pays off in three days. The second stays. The third has a better class, which saves 84 cents a month, and it **stays** too: the rule would cost more to explain than it earns. The bill falls from 105.30 to 52.90, and almost all the gain comes from one line.

Always look for that line. A classes project that treats thirty datasets with the same care spends twenty-nine cares for nothing.

## Putting the rule into production without a shock
The rule acts by itself, every day, on millions of files. Treat it as a program that changes production.

1. **Write it in one sentence.** "Recordings over 60 days old and over 1 MB go to the cold class; those of a project in progress stay."
2. **Count before moving.** How many files, how many GB, what the move costs, in how many months it pays off.
3. **Tell those who read.** Say what changes: nothing in the speed, and a fee that lands in the technology budget.
4. **Start with one dataset.** A closed project, with an owner who agreed.
5. **Wait for one whole bill.** Storage falls on the first day. Reading appears later.
6. **Compare with what would have been.** What would this month have cost under the old rule? The method is in [aula:antifinops].
7. **Set the review.** One date, and three triggers: the price changed, the usage changed, a new project arrived.

The step most often skipped is the third. An automatic search created by someone who was not told can reread the archive every night, and the fee will show it a month later. A limit that warns early belongs to [aula:operarcusto].

## How to say this at each table
**To finance.** "Storage falls by 30 a month and reading rises by 12. In the month when someone rereads everything, the bill goes above today's. Please keep 24 in reserve."
**To the editors.** "Your new videos stay where they are. The old ones open at the same speed. The fee is ours. Open whatever you need."
**To legal.** "The class does not change how long we keep things. I need you to confirm when each contract allows deletion."
**To the board.** "We save 18 a month now, and more each month as the old archive grows. The price is one rule to look after and one possible bad month."

## Exercises, from the basics to a qualifying paper
::: exercicio 1. The break-even of another table
A cloud charges 0.08 per GB in standard. Cold costs 0.03 and charges 0.10 per GB read. What is the break-even in reads a month, and in days between reads? Where should a dataset go if it is read in full every six weeks?
:::
::: solucao
Break-even: $(0.08 - 0.03) \div 0.10 = 0.5$ reads a month, or one every 60 days.
Six weeks are 42 days, and the reads a month are $30/42 = 0.71$. That is above the break-even: standard class. The difference is $0.10 \times (0.71 - 0.5) = 0.021$ per GB. On 100 GB, that is 2 a month. If changing it is any trouble, leave it as it is.
:::

::: exercicio 2. The 90 KB file
The cold class charges at least 128 KB per file and costs 60% of the standard price. The team proposes the rule "only move files over 128 KB". Is it right?
:::
::: solucao
The storage break-even is $128 \times 0.6 = 76.8$ KB. The 90 KB file is cheaper in cold: it pays as 128, and $128 \times 0.6 = 76.8$ is less than 90.
The team's rule is too cautious if you look only at storage. The moving fee is missing, and it is charged per object. With objects this small, it can take months to pay off. If the fee exists, the 128 KB rule becomes reasonable again, for another reason. The number was right, and the explanation was wrong.
:::

::: exercicio 3. What is separating worth?
An archive has a thousand GB and 1.5 reads a month on average. Use Ashtree's prices. (a) What is the best single class, and what does it cost? (b) You find that half is read 3 times and half not at all. What does separating cost? (c) And if the two halves were read 1.3 and 1.7 times?
:::
::: solucao
(a) $1.5 > 1.25$: standard, 100.
(b) Half in standard, 50. Half in cold, unread, 25. Total 75, and separating is worth 25.
(c) Both are above the break-even. Everything in standard, 100. Separating is worth zero.
The average is the same in all three cases. The value of separating depends on there being data on both sides of the break-even.
:::

::: exercicio 4. Prove the lower limit
Show that no fixed rule of the type "move after $T$ idle months" guarantees less than twice the ideal, with waiting cost $\delta$ and moving cost $K$.
:::
::: solucao
Choose the awkward file: the one that is read again right after the move, that is, $X$ an instant longer than $T$. The rule spends $\delta T + K$. The ideal is the smaller of $\delta T$, in the limit, and $K$.
If $\delta T \le K$, the ratio is $(\delta T + K)/(\delta T) = 1 + K/(\delta T) \ge 2$.
If $\delta T > K$, the ratio is $(\delta T + K)/K = 1 + \delta T/K > 2$.
The minimum of the two is 2, reached at $T = K/\delta$. Only a random draw, or information about the future, escapes this limit.
:::

::: exercicio 5. Qualifying paper: the Buriti clinic network
A fictional case, with data that conflicts. The network keeps medical images: 200 TB, 40 million files, 5 MB on average. Half the files are under 128 KB and add up to 1 TB. Everything is in the standard class, in the São Paulo region. The dashboard says that 92% of the bytes have not been read for more than six months. The access log has only existed for five months. The clinical director says that old scans are compared with new ones at follow-up appointments, "all the time". A consultancy proposes moving everything over 90 days old to the deep archive class and promises a 90% saving. The law requires at least twenty years of storage. A research group wants to reread ten years of mammograms next year. Write the recommendation on one page, using the prices in this lesson's table.
:::
::: solucao
**The data that does not add up.** The log is five months old and the dashboard speaks of six. Either the dashboard uses the creation date, and not the read date, or it is inventing a month. Before deciding, find out what "not read" means.

**Today's bill.** $200{,}000 \times 0.0405 = 8{,}100$ dollars a month, using the first-band price. The real price is a little lower, because the next bands are cheaper.

**The class that responds at once.** Moving the 92%, or 184 TB, to Glacier Instant Retrieval saves $184{,}000 \times (0.0405 - 0.0083) = 5{,}925$ a month, before reading. Each thousand GB reread costs 30. Reading cancels the saving if it passes 197 TB a month, more than one full turn of the archive.

**The small files.** There are 20 million and they add up to 1 TB. In the cold class they would pay as $20 \times 128 = 2{,}560$ GB: $2{,}560 \times 0.0083 = 21$, against 41 today. It looks good. The move costs $20{,}000{,}000 \times 0.02/1{,}000 = 400$, to save 20 a month. It takes twenty months. Leave them out, for now.

**The deep class.** It is cheaper and responds in hours. The clinical director's sentence decides: a follow-up scan does not wait twelve hours. Her "all the time" and the dashboard's 92% can both be true, if the comparisons use few scans. Ask for the list of last month's follow-up appointments and count.

**Defensible answer A.** Move the large scans over six months old to the instant class. Keep the small ones. Review when there are thirteen months of log. Treat the research as a project, with its own budget: rereading 30 TB costs 900.
**Defensible answer B.** Wait eight months to complete a year of log. It costs up to 47 thousand in postponed savings. It wins only if there is serious suspicion that the dashboard is wrong, and a test on a small dataset settles that in weeks.

**What fails.** Accepting the 90% without asking about the wait. Treating twenty years as an argument for the deepest class: the period says how long to keep, and nothing about the hurry of whoever reads.

| Criterion | Marks |
|---|---|
| notes the contradiction between five months of log and six of inactivity | 2 |
| works out the saving and the volume of reading that would cancel it | 2 |
| separates the small files and works out the move | 2 |
| puts the clinical wait into the decision | 2 |
| separates the legal period from the class | 1 |
| gives the research project a budget and a date | 1 |

The records schedule and the rules of the professional council may require more than the law. Legal confirms it, together with the records committee.
:::

## A feasible research project
**Question.** Does charging readers for reading reduce useful reads, or only useless ones?

**Method.** A company with dozens of datasets in a cold class draws half of them at random. For those, the read fee appears on the dashboard of the team that reads. For the others, on the technology dashboard. It lasts six months.

**Data.** Reads per dataset, separated into automatic ones and those made by people. Each month, one short question to those who work with the data: "did you decide not to open something because of the cost? What was it?".

**Threats.** Teams talk to each other, and the treatment leaks from one group to the other. A useful read is a judgement, and it needs two people assessing without knowing the group. Six months do not catch the annual cycle.

**What you learn in any case.** If only the automatic reads fall, charging at the point of use is a good brake. If people's reads fall, there is a cost that no bill shows.

# lembrar
## The debate: a plain rule, automatic watching or prediction?
::: debate For the age rule
It fits in one sentence, and anyone can check it. The fall of reading with age has been measured at large scale [@muralidhar2014]. It fails on datasets with an annual cycle, and those are few and known.
:::

::: debate For automatic watching
It requires no knowledge and corrects itself when use returns. It charges per object and does not reach the classes that take hours by itself. It is insurance, at the price of insurance.
:::

::: debate For prediction by a model
On real data, it earned several times more than the last-read rule [@mukherjee2023, p. 6]. It requires a long log, people to maintain it and an explanation for whoever asks why that file ended up there.
:::

This lesson's position: start with the **menu and the separation**, which give most of the gain. Use age where reading falls with it. Use watching where nobody knows. Leave the model for large archives, in which one percentage point pays for the team.

## What is not yet known
::: aberto Who reads less when reading is charged?
**Why it is open.** The studies in this lesson measure money and response time. In this search we did not find any that measured the questions that stopped being asked.
**How to investigate.** The random draw proposed in the previous part.
**What would change the conclusion.** If human reading does not fall, this lesson's ethical concern loses force inside companies and still holds for public archives.
:::

::: aberto How can we guarantee little regret with many classes?
**Why it is open.** The guarantee of twice the ideal holds for two options. With five classes, minimum times and a fee per object, the Adobe team proves that optimising everything together is an intractable problem in the general case [@mukherjee2023, p. 2]. Liu and colleagues give a guarantee for two tiers and one type of data [@liu2021].
**How to investigate.** Prove a guarantee for a ladder of classes, with adjustable trust in a prediction, and test it on public traces.
**Threat.** Public access traces are few and come from large companies.
:::

::: aberto Does a cold class emit less?
**Why it is open.** The team that measured storage emissions asks for research because data and tools are missing [@mcallister2024]. Providers do not say which equipment each class lives on.
**How to investigate.** Ask for that data by contract, or estimate it by working backwards from the response time.
**Threat.** The provider can change the equipment without changing the name of the class.
:::

## Five questions for Monday
1. How many times a month is this dataset read, and where did that number come from?
2. Does the log cover a whole year?
3. Who waits, if the answer takes hours?
4. Is the person who pays for reading the one who chose the class?
5. Should this data exist?

## Four ideas to take with you
**The break-even is yours.** It comes from your prices, your region and your use. The number in the guide belongs to another company.

**Separate before you predict.** The average of an uneven archive hides almost all of the gain.

**Count the objects.** The saving comes per gigabyte, and the move is charged per file.

**The fifth question comes first.** Deleting what should not exist beats any class.
