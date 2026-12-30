# ideia
## Volume is the first number people say and the last one that decides
Ask someone to describe a lakehouse and the answer begins with "it is 500 terabytes". The number is true, impressive and quick to find on the supplier's dashboard. It is also the one that helps least with a decision. It does not say how many files there are, how long anyone waits, who is working to keep the thing standing or where the money goes.

This lesson deals only with the sums: volume, files, read time and spending. The design for thirty domains, with rules, owners and autonomy, is in [aula:sdlake]. Here, the Raízes cooperative has already chosen. What remains is to show that the numbers add up, and to say which of them the interviewer can knock down.

::: definicao A lakehouse's sheet of figures
It is a short list of quantities, each with four things beside it: the **value**, the **unit**, the **origin** (given, measured or assumed) and the **decision that changes** if it is wrong by a factor of two.
:::

The definition belongs to this lesson. The fourth column is what separates a sheet of figures from a collection of numbers. If a value can double and nothing changes in the design, it does not deserve your minutes. The volume at Raízes usually falls into that group.

## Four quantities, and each is born from another
The sums look independent because they appear on different dashboards. They form a chain.

| Quantity | Where it comes from | Grows with | Who decides |
|---|---|---|---|
| volume | what arrives, times how long it is kept, times the copies | time | whoever sets retention |
| files | tables, times loads per day, times writers | the hurry to publish | whoever promised the delay |
| read time | bytes scanned, size of each piece, how many requests at once | use and table layout | whoever designs the table |
| spending | bytes, machine seconds and people's hours | the three above | almost always nobody, alone |

Look at the second row: **volume is not in it**. A ten-gigabyte table published every minute creates more files than a ten-terabyte table published once a day. That is the first surprise worth taking into the room.

```svg alt="A chain of four boxes. A volume of 500 TB leads to 548 GB a day. The loads lead to 345,600 files a day. The average size of 1.6 MB leads to reading 8 times slower. Reading and people lead to spending of 600 thousand a month" legenda="Read from top to bottom. To the right of each box is the choice that moves it. The hurry to publish enters in the middle of the chain, not at its start."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="10" y="10" width="224" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="122" y="32" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">volume</text><text x="122" y="52" font-size="15" text-anchor="middle" fill="#e6edf3">500 TB, +548 GB a day</text><path d="M262 36L244 36" stroke="#94a3b8" stroke-width="2"/><polygon points="236,36 245,31 245,41" fill="#94a3b8"/><text x="268" y="32" font-size="15" text-anchor="start" fill="#a9b7c6">how long</text><text x="268" y="52" font-size="15" text-anchor="start" fill="#a9b7c6">to keep</text><path d="M122 62L122 78" stroke="#94a3b8" stroke-width="2"/><polygon points="122,86 117,77 127,77" fill="#94a3b8"/><rect x="10" y="86" width="224" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="122" y="108" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">files</text><text x="122" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">345,600 a day, 1.6 MB</text><path d="M262 112L244 112" stroke="#94a3b8" stroke-width="2"/><polygon points="236,112 245,107 245,117" fill="#94a3b8"/><text x="268" y="108" font-size="15" text-anchor="start" fill="#a9b7c6">how often</text><text x="268" y="128" font-size="15" text-anchor="start" fill="#a9b7c6">to publish</text><path d="M122 138L122 154" stroke="#94a3b8" stroke-width="2"/><polygon points="122,162 117,153 127,153" fill="#94a3b8"/><rect x="10" y="162" width="224" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="122" y="184" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">reading</text><text x="122" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">up to 8 times slower</text><path d="M262 188L244 188" stroke="#94a3b8" stroke-width="2"/><polygon points="236,188 245,183 245,193" fill="#94a3b8"/><text x="268" y="184" font-size="15" text-anchor="start" fill="#a9b7c6">how to lay out</text><text x="268" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">the table</text><path d="M122 214L122 230" stroke="#94a3b8" stroke-width="2"/><polygon points="122,238 117,229 127,229" fill="#94a3b8"/><rect x="10" y="238" width="224" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="122" y="260" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">spending</text><text x="122" y="280" font-size="15" text-anchor="middle" fill="#e6edf3">600 thousand a month</text><path d="M262 264L244 264" stroke="#94a3b8" stroke-width="2"/><polygon points="236,264 245,259 245,269" fill="#94a3b8"/><text x="268" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">machines on</text><text x="268" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">and people</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M122 62V238"/></circle></svg>
```

The chain also shows where a question pays off. Asking "how many terabytes?" informs the first box. Asking "how often does this have to be up to date?" informs the three below it.

## What the 2021 paper promised about money
The text that gave the idea its name lists four problems with the earlier architecture, a lake and a warehouse side by side: unreliable data, stale data, little support for advanced analytics and total cost. On the last one, the argument is precise. The company pays for the continuous load between the two and pays twice to store whatever was copied [@armbrust2021, section 1].

Read carefully what is written there. The announced gain comes from **removing a copy and the load that maintains it**. Nothing in the argument promises cheaper machines, shorter queries or a smaller team. Anyone who says "a lakehouse reduces cost" in an interview has to say which copy ceased to exist. If the answer is "none", the gain did not happen.

A German case study shows the same trade from the side of those who operate it. Jan Schneider and colleagues interviewed an architect and an engineer at a large manufacturer that had been using a lakehouse for months. Two decisions were justified by price. Tables were repeated on purpose, because storing costs less than processing. And the streaming jobs were not left on: they ran at intervals, for example once a day, because nobody needed the data sooner [@schneider2024, p. 4 and 5]. These are two accounts from a single department, so they serve as an example and not as a measurement. The direction agrees with that of Raízes: **spend disk to save machines, and spend delay to save machines**.

## The average of 1.7 TB per product describes no product at all
Divide 500 TB by 300 products and you get 1.7 TB. The number is right and is no use for sizing anything.

Alexander van Renen and colleagues published the distribution of table sizes across the whole Amazon Redshift fleet. Adding the first six bands of their table, about 76% of the non-empty tables have up to a million rows. Only 1.8% go above a billion [@vanrenen2024, p. 3701]. Over the same month, 87% of the tables neither gained nor lost a single row [@vanrenen2024, p. 3702].

The fleet belongs to a single supplier, and the paper was written by people who work or worked there. Even so, the shape of the distribution teaches two questions for the Raízes case, where the average hides both answers:

- **Which ten tables make up most of the 500 TB?** Those are where layout and compression are worth the effort.
- **How many tables change every day?** Those are where files are born.

The two lists are almost never the same. Lumping them together as "three hundred products" makes the team treat a table of municipalities, which changes once a year, with the same ritual as the table of trips.

## What stays with the neighbouring lessons
- How to partition a table, and why 8 to 16 MiB is a good request, are in [aula:particao]. The columnar format is in [aula:colunar].
- The cost of a single dataset, with the ideal refresh interval and its proof, is in [aula:custodados]. Storage classes are in [aula:classearmaz].
- Showing or charging each area's spending is in [aula:showback]. What to do with saved hours is in [aula:casodados].
- How to give an estimate an error range is in [aula:ordemgrandeza].
- How to divide the forty-five minutes is in [aula:metodosd], and the opening is in [aula:abrircaso].

What is left, and none of them does, is **the full sum for a platform, said out loud, by someone who is going to be interrupted**.

# imagine
## What the piles from the trip teach and what they hide
The picture is exactly right on the main point: before arguing about the scissors, look at the height of the pile. It also shows why the wrong idea turns up first. The snacks are the expense everybody saw happen. The tickets were paid for with one click, months earlier.

It misleads in three places. On the trip, the piles are separate: eating less does not make the hotel dearer. In a lakehouse, the piles talk to each other. Cutting disk can raise machines, and cutting people can raise both.

The trip is also over. Its bill is a photograph, and the lakehouse's is a film: today's piles grow at different speeds, and the smallest may be the largest some years from now. Further on we work out in how many.

And there is one question the picture does not even hint at. On the trip, everyone knows who ate. In the lakehouse, almost a third of the machine bill has no name beside it.

# preveja
## The percentage speaks louder than the money
Wagner did not get the sum wrong. He chose the action by its 30%. That stumble has a literature of its own, and it is not unanimous.

In 1981, Amos Tversky and Daniel Kahneman showed that the same decision changes when the same problem is presented in another way [@tversky1981]. In 1994, Dhruv Grewal and Howard Marmorstein tested why people search so little for a better price on expensive goods. The explanation supported by the data recalls an old law of perception: saving a fixed amount seems to be worth less the more expensive the item is [@grewal1994]. In plain words, the mind weighs the saving **relative to** the price, even when what goes into the pocket is the absolute value.

Ofer Azar took the idea to a real snack counter. The topping for the bread always cost 20 cents; the price of the bread varied between 5 and 30. If people thought in proportions, they would buy more topping when the bread was expensive. They did not. The difference went the other way and was not statistically significant. When he repeated the same situation as a hypothetical question, the effect came back [@azar2011].

::: debate Does the bias vanish when the money is real?
**The optimistic reading** is Azar's own: with real money, reasoning in proportions may weaken.

**The cautious reading** notes that a budget meeting looks more like the hypothetical question than like the counter. Wagner does not pay the 55 thousand and does not receive the 15. He is responding to a scenario.

All three results were read in the abstract. The bridge between a snack counter and a platform budget belongs to this lesson.
:::

The practical defence does not depend on who is right: **never state a percentage cut without stating, in the same sentence, the pile and the amount**. "Thirty per cent of fifty thousand, fifteen thousand a month."

## "If data grows by 40%, the bill grows by 40%"
Before reading on, take a guess: the data at Raízes grows by 40% in a year and the rest does not change. How much does the bill grow?

Storage goes from 50 to 70 thousand. The total goes from 600 to 620 thousand. That is **3.3%**. The sentence from the meeting overestimated the effect twelve times, because it applied one pile's rate to the total of all three.

The opposite misleads too. If the hurry to publish triples, the volume hardly moves, and the machine pile may rise a lot. The growth that matters is almost never the one in the terabyte chart.

## "In five years, about 1,500 terabytes"
Ask for a quick guess at the Raízes volume in five years, at 40% a year. Many people add 200 TB a year and land near 1,500. The sum gives 2,689.

Victor Stango and Jonathan Zinman give this mistake a name: treating a curve that multiplies as if it were a straight line. Among the families they studied, those who err most in this direction save less and borrow more [@stango2009]. Lorenzo Ciccione and colleagues asked 521 people to continue graphs. Straight lines were continued with precision. Noisy exponential curves were consistently underestimated, and the error shrank with a logarithmic scale and with more knowledge of mathematics [@ciccione2022]. Both were read in the abstract.

Put this prediction beside the previous one and an odd pair appears. The same person who exaggerates the effect of growth **on today's bill** underestimates its size **five years from now**. The remedy works for both: say in how many years the volume doubles. At 40% a year, it is a little over two. "It doubles every two years" is something anyone in the room can continue alone.

## "A small file is expensive because you pay per request"
This is a common explanation, and it confuses the price with the damage. We will work it out in the next part: writing 345,600 files a day costs 73 dollars a month in requests. Reading once the 126 million files of a year costs 71. On a platform this size, that disappears.

The small file charges elsewhere: in the machine that stays on waiting, in the query plan that has to load millions of names and in the person who spends an afternoon investigating. **The invoice line that carries the problem's name is rarely the line that pays for it.**

## "The typical query is the one I should speed up"
In the Redshift fleet, half of the queries take up to 0.1 second [@vanrenen2024, p. 3699]. Those that take more than a minute are less than 1% of the total and consume about 77% of all the run time added together [@vanrenen2024, p. 3696]. The adding of the bands is ours.

The prediction that fails is that experience and spending live in the same query. The person who opens the dashboard lives at the median. The invoice lives in the tail. They are two work lists, with different targets, and the interview gets clearer when you say which one you are talking about.

# rodar
## From 500 terabytes to 126 million files, in four lines
Lúcia accepted the order of the piles. Now she wants to see inside the machine: "how many files does that make?". Wagner has the volume and the growth from the previous lesson, and needs three more numbers. He assumes them out loud: three tables per product, a load every fifteen minutes and four writers in parallel. All invented, and all stated as assumptions.

```python rodar
TB_TODAY, GROWTH = 500, 0.40
TABLES, LOADS, WRITERS = 300 * 3, 96, 4
PER_1000_PUT, PER_1000_WATCHED = 0.007, 0.025  # dollars, Brazil

gb_day = TB_TODAY * 1000 * GROWTH / 365
files_day = TABLES * LOADS * WRITERS
print(f"{gb_day:.0f} GB arrive each day")
print(f"{files_day:,} files are born each day")
print(f"average size: {gb_day * 1000 / files_day:.1f} MB")

in_year = files_day * 365
merged = TB_TODAY * GROWTH * 1e6 / 512
print(f"in a year: {in_year / 1e6:.0f} million files")
print(f"the same data in 512 MB files: {merged:,.0f}")

write = files_day * 30 / 1000 * PER_1000_PUT
watch = in_year / 1000 * PER_1000_WATCHED
print(f"writing: {write:.0f} dollars a month")
print(f"watching the year's files: {watch:,.0f} dollars a month")
```

Walk along the chain. Growth of 40% a year becomes 200 TB, or 548 GB a day. The loads create 345,600 files a day, of 1.6 MB each. In a year, 126 million. The same 200 TB in files of 512 MB would be 390,625. The difference is 323 times, and **not one extra byte was stored**.

Two caveats go into the same sentence, so that nobody finds them for you. The growth is net: if the platform also deletes or rewrites data, daily writing is greater than 548 GB. And the sum supposes that all nine hundred tables receive loads all day long, which the Redshift fleet suggests is rare. If only 13% change, there are 46 thousand files a day, each of 12 MB. The wrong assumption changed the size of the problem. That is why it has to be visible.

The prices come from Amazon's public list for São Paulo, read on 30 December 2026: 0.007 dollars per thousand writes and, in a managed table service, 0.025 dollars a month to watch each thousand objects [@awsprecos2026]. Look at the contrast: the requests add up to 73 dollars, and watching a year of loose files goes above three thousand a month. Merging the files in that same service would cost about 114 dollars a month, at 0.005 dollars per GB and 0.0028 per thousand objects. The bill for merging is a fraction of the bill for not merging.

## The same data, read in three ways
How much time is lost? Use the model measured by Dominik Durner, Viktor Leis and Thomas Neumann on S3: each request waits about 30 ms and then takes 20 ms per MiB [@durner2023, section 2.8]. A query needs 100 GB and makes 200 requests at once.

```python rodar
WAIT, PER_MIB, AT_ONCE = 30, 20, 200  # ms, ms, requests


def seconds(gb, mb_per_request):
    requests = gb * 1000 / mb_per_request
    mib = mb_per_request * 1e6 / 2**20
    return requests * (WAIT + PER_MIB * mib) / AT_ONCE / 1000


large = seconds(100, 16)
for name, mb in (
    ("pieces of 16 MB", 16),
    ("1.6 MB files, read whole", 1.6),
    ("1.6 MB, one eighth of the columns", 0.2),
):
    s = seconds(100, mb)
    print(f"{name}: {s:.0f} s, {s / large:.1f} times")
```

```svg alt="Three bars with the time to read the same 100 GB: 10 seconds in pieces of 16 MB, 19 seconds in 1.6 MB files read whole and 85 seconds when the query uses one eighth of the columns of the small files" legenda="Shorter bars are better. The last one is the surprise: choosing few columns, which ought to help, leaves each request tiny. Model with 30 ms of waiting and 20 ms per MiB, 200 requests at once."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Time to read the same 100 GB</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">pieces of 16 MB</text><rect x="14" y="68" width="37" height="22" rx="4" fill="#34d399"/><text x="59" y="85" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">10 s</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#a9b7c6">1.6 MB files, read whole</text><rect x="14" y="126" width="70" height="22" rx="4" fill="#facc15"/><text x="92" y="143" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">19 s</text><text x="14" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">1.6 MB, one eighth of the columns</text><rect x="14" y="184" width="314" height="22" rx="4" fill="#fb8b8b"/><text x="336" y="201" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">85 s</text></svg>
```

The second line disappoints anyone who expected 323 times: reading whole files of 1.6 MB takes 1.8 times longer. The third is the one that hurts. In a columnar format, the query asks only for the columns it uses. If they are one eighth of the file, each request brings 0.2 MB and nearly all the time is waiting. That is **8.1 times**.

The columnar format was chosen in order to read less. With small files, the same feature multiplies the requests and undoes part of its own gain. Take that sentence into the interview: it shows that you know where two good ideas fight.

::: limite What this model leaves out
It does not count reading the footer of each file, which adds at least one request, nor the query plan, nor unusually slow requests. It also supposes that the machine can keep 200 requests in the air and process what arrives. The storage can take it: the worst case makes 5.9 thousand requests a second, and Amazon's documentation speaks of at least 11 thousand reads a second for each prefix partition [@awss32026]. The latency numbers were measured in 2022, in one region in Europe. The model serves to compare ways of storing, not to promise seconds.
:::

## Three seconds, divided before you begin
A promise about a screen is usually short. The Redshift team reports that customers with live dashboards often ask for 95% of responses in under three seconds [@vanrenen2024, p. 3695]. The way to defend such a promise is to share out the time before designing.

| Part | Time | How much fits in it |
|---|---|---|
| queue | 0.5 s | if the machine is already on |
| query plan | 0.5 s | if there is little metadata or it is already in memory |
| reading | 1.0 s | about 10 GB in pieces of 16 MB; a little over 1 GB in pieces of 0.2 MB |
| calculation and screen | 1.0 s | depends on the query |

The division is a proposal of this lesson. The third row came from the program: 100 GB in 10.5 seconds gives 9.5 GB a second, and in 85 seconds it gives 1.2.

This table answers the question about volume better than any chart. **The 500 TB do not get in the way of the three seconds; what gets in the way is a query that cannot discard 499.99 of them.** Reading everything, on a machine that receives 10 GB a second, would take fourteen hours. Nobody needs that on a screen, and a design that depends on it is wrong before the first sum.

## Twelve minutes of defence, interruptions included
This is an invented conversation, from the in-depth stretch of an interview. Notice what accompanies each number as it arrives.

**Wagner:** "I have four sums: volume, files, time and spending. I start with spending, because that is what the board asked about. It is 600 thousand a month: 330 for people, 220 for machines, 50 for disk. You gave me all three; whatever I assume, I will say so."

**Lúcia:** "Why didn't you start with volume?"

**Wagner:** "Because if the 500 TB were 1,000, the bill would go up by 50 thousand and the design would be the same. If the machines doubled, it would go up by 220."

**Lúcia:** "And the files?"

**Wagner:** "Volume does not help here. Assuming three tables per product, a load every fifteen minutes and four writers, 345 thousand files are born each day, of 1.6 megabytes. The most fragile assumption is that all of them change. Do you know how many do?"

**Lúcia:** "About a hundred and twenty."

**Wagner:** "Then it is 46 thousand files a day, of around 12 megabytes. The problem became more than seven times smaller. I would still merge the files of the most-read tables, once a night, and leave the others alone."

**Lúcia:** "Not all of them?"

**Wagner:** "No. Merging spends machine time, which is the pile of 220. It pays only where somebody reads a lot."

**Lúcia:** "How long does the board's query take?"

**Wagner:** "I don't know, and I won't make it up. I know how long it can take: to fit in three seconds, reading has to stay near one second, about ten gigabytes. If it scans more than that today, the repair is in the layout, not in a bigger machine."

**Lúcia:** "And if I cut the team by half?"

**Wagner:** "The bill falls by 165 on paper. I would ask who will check the exceptions of the thirty domains. If nobody answers, the spending has moved somewhere else."

What Wagner did four times: he stated the value, said where it came from, said which assumption would knock it down and asked for the data. When Lúcia gave him the data, he **redid the sum in front of her** and changed his recommendation. That was the strongest moment of the conversation, and it existed only because the assumption had been stated.

## The sheet left on the table
| Number | Value | Origin | If it is wrong by two |
|---|---|---|---|
| people | 330 thousand | given | changes the priority of everything |
| machines | 220 thousand | given | changes the size of the first cut |
| disk | 50 thousand | given | nothing changes this year |
| tables that change | 900, then 120 | assumed, then given | changes whether merging files is worth it |
| files per day | 345 thousand, then 46 thousand | calculated | changes the nightly routine |
| reading that fits in 1 s | 10 GB | public model | changes the table layout |
| machines with no owner | 70 thousand | given | changes whether you can charge |

Seven rows. They fit in a corner of the board and answer almost everything that comes next. The interviewer carries this sheet away in memory, and not the terabytes.

# linhas
## Line 1: fifty thousand of disk hides three multiplications
"It is 500 TB" can mean three things: the data as the company understands it, the data compressed in one copy or everything taking up space today. The invoice charges for the third.

$$ \text{occupied} = \underbrace{D}_{\text{raw data}} \times \underbrace{\frac{1}{c}}_{\text{compression}} \times \underbrace{k}_{\text{copies across layers}} \times \underbrace{(1 + w\,p)}_{\text{old versions}} $$

Here $w$ is the fraction of the table rewritten per day and $p$ is how long, in days, old versions are kept. The last factor is a surprise. A table that rewrites 10% of itself each day, with thirty days of history, occupies four times its own size, if the technology rewrites the whole file at each change. The ability to go back in time, from [aula:viagem], has a price, and this is it.

Check the order of magnitude with a public price. In São Paulo, 500 TB in Amazon's standard class costs about 20 thousand dollars a month. In Virginia, 11 thousand [@awsprecos2026]. The first price step is 76% higher in Brazil. The Raízes pile of 50 thousand is invented and has no currency, so do not compare it with these values. Use them for your own case, and write the region beside the price.

Before closing the line, check the unit. Three stumbles cost credibility:

- **A terabyte of a thousand or of 1,024.** Amazon's price per "GB" uses blocks of 1,024: the steps in the list change at 51,200 GB, which is 50 times 1,024. At 500 TB, confusing the two systems all the way up the scale is off by 10%.
- **Bit or byte.** A network of 10 Gbit a second delivers 1.25 GB a second. Anyone who forgets the eight promises a screen eight times faster.
- **Stock or flow.** 500 TB is how much exists. 548 GB a day is how much arrives. Disk charges for the first, and the loading machines work for the second.

## Line 2: 25% idle machines, out of how many hours?
"Switching off what is idle cuts 25% of computing." Lúcia may ask whether that is possible. The check takes a minute.

People who work ten hours a day, five days a week, use the machine for 50 of the 168 hours. If half of the 220 thousand is query machines left on all the time, that is 110 thousand, and the ceiling for the cut is $110 \times 118/168 = 77$ thousand. Wagner promised 55, or 71% of the ceiling. It is ambitious and possible. If the query part were a quarter of the total, the ceiling would be 39 thousand, and the promise would be impossible. **The 25% depends on a number that is not on the sheet: what part of the machines waits for people.** Ask.

There is public measurement pointing the same way. In 14 days of Snowflake operation, with about 70 million queries, average processor use was near 51%, and memory use near 19% [@vuppalapati2020, section 1 and 3]. The text was published in 2020, by people from the company and from universities, and the average mixes very different customers.

The finer question remains: **how long to wait before switching off?** Switching off at once saves the gap and forces a restart. Waiting too long pays for nothing.

::: teorema With no pattern in the gaps, a middle limit is never the best
Suppose the interval between one query and the next is exponential with mean $m$, that is, the time already waited says nothing about the time left. The machine costs $a$ per minute while on, and restarting costs $r$, counting money and waiting. Switching off after $\tau$ idle minutes, the expected cost per gap is
$$ C(\tau) = a m + (r - a m)\, e^{-\tau/m} $$
If $r < a m$, the best is to switch off at once. If $r > a m$, the best is never to switch off.
:::

::: demonstracao
The time paid for in a gap $G$ is $\min(G, \tau)$. Its mean is $\int_0^\tau \Pr[G > t]\,dt = \int_0^\tau e^{-t/m}\,dt = m(1 - e^{-\tau/m})$. The chance of restarting is $\Pr[G > \tau] = e^{-\tau/m}$. So $C(\tau) = a m (1 - e^{-\tau/m}) + r e^{-\tau/m}$, which is the expression in the statement. The factor $e^{-\tau/m}$ only decreases with $\tau$. If $r - am$ is negative, $C$ is lowest at $\tau = 0$; if it is positive, as $\tau \to \infty$.
:::

```python rodar
from math import exp
from random import Random

MEAN = 10  # minutes between the end of one query and the next


def simulate(limit, draws=20_000):
    draw = Random(7)
    paid = restarted = 0
    for _ in range(draws):
        gap = draw.expovariate(1 / MEAN)
        paid += min(gap, limit)
        restarted += gap > limit
    return paid / draws / MEAN, restarted / draws


for limit in (1, 5, 10, 30):
    formula = 1 - exp(-limit / MEAN)
    paid, restarted = simulate(limit)
    print(
        f"off after {limit:>2} min: pays {formula:.0%} of the gap"
        f" (simulated {paid:.0%}), restarts {restarted:.0%}"
    )
```

The result seems to contradict practice, where almost every product offers an intermediate limit. The contradiction is in the assumption. Real gaps have a pattern: short between two questions from the same person and long when that person leaves. Whoever has already waited ten minutes has learnt something. That learning is what makes the middle limit useful, and an exercise at the end of the lesson shows the case.

The team behind Microsoft's serverless database measured real pauses. Half of the gaps last a few hours at most, and only a negligible share of the databases follows a strict daily or weekly pattern [@poppe2022, p. 1279]. Waiting a little before taking the resources away avoided up to half of the useless pauses [@poppe2022, p. 1280]. When nobody knows the future, there is also a rule with a worst-case guarantee, explained in [aula:classearmaz].

## Doubling the machines hardly changes the bill, up to the point where it does
"If it is slow, I add more machines." In a service charged by the second, that answer is better than it looks, and it has a limit.

::: teorema The price of hurry
A query has a part $s$ that cannot be divided, such as the plan and the final merge, and a part $p$ that is divided among $N$ machines. The time is $T(N) = s + p/N$ and the spending, in machine seconds, is $N\,T(N) = p + N s$. Doubling the machines adds $N s$ to the spending, and nothing else.
:::

::: demonstracao
$N(s + p/N) = Ns + p$. With $2N$, the spending is $2Ns + p$. The difference is $Ns$.
:::

Do the sum with $s = 1$ and $p = 100$ seconds. One machine takes 101 seconds and spends 101. Ten take 11 and spend 110: nine times faster for 9% more. A hundred take 2 and spend 200. The first jump is almost free. The second nearly doubles the bill to save nine seconds.

Leis and Kuschewski put the same idea into their model. If 90% of the work can be divided, the largest gain is ten times, however many machines are added; at 95%, spending already rises visibly as the group grows [@leis2021, section 4.4].

In the interview, this changes the order of the conversation. **First reduce what cannot be divided**, and the plan with millions of files lives there. Then choose how many machines. Whoever does the opposite pays $N$ times for the part that does not move.

## Line 3: 330 thousand of people, and the trap of 2 thousand per product
Six hundred thousand for three hundred products gives 2 thousand per product. Lúcia will ask: "so if I remove a hundred products, I save 200 thousand?".

No. Two thousand is the **average** cost. What disappears with a product is the **marginal** cost: its disk, the machines for its loads and not one person. If disk and machines were shared equally, it would be 900 per product. Since 87% of the tables in that fleet were still, the hundred least-used products will most likely save much less than that. People cost in steps: eleven for three hundred products, and eleven for two hundred, until someone changes jobs.

The average becomes useful again in another question, the long-term one: can the platform grow in products without growing in people? If in a year there are four hundred products with the same team, the cost per product falls from 2,000 to 1,725, even with a third more disk and machines. The difference between average and margin is in [aula:unitario] and [aula:margemunit].

## Line 4: what does compressing cost, after all?
The short answer "rewriting 500 TB may be expensive" deserves a sum, because intuition exaggerates here.

The saving is 15 thousand a month, 180 thousand in a year. The whole platform spends 220 thousand a month on machines, or 7.3 thousand a day. For the rewrite to eat a year of savings, it would have to occupy the equivalent of **twenty-five days of the whole cooperative's machines**. That is a lot for going over each byte once. In Amazon's managed service in São Paulo, processing 500 TB to merge files comes to 2.6 thousand dollars, at 0.005 dollars per GB [@awsprecos2026]. Recompressing harder costs more than merging, and how much more only a test can say.

There is one instalment that almost everyone forgets. During the history period, the old copy and the new one live side by side. With seven days, that is 350 TB extra for a week: about 8 thousand, once, at Raízes prices.

So why is compression not the first action? Because it brings in 15 and the other brings in 55, because strong compression can make reading slower, and reading lives in the pile of 220, and because a test on a sample of each large table answers in a day what the meeting would discuss for a month. It is an action **postponed for a reason**, not a bad one. The limits of compression are in [aula:custodados].

## Line 5: no action is worth more than the pile it lives in
There is a ceiling that needs no technical detail.

::: teorema The ceiling of a cut
If a pile is the fraction $f$ of total spending, an action that works only on it, however good, reduces the total by at most $f$. An action that cuts the fraction $q$ of the pile reduces the total by $f q$.
:::

::: demonstracao
The total is $T = fT + (1-f)T$. After the cut, it is $fT(1-q) + (1-f)T = T(1 - fq)$. Since $q \le 1$, the reduction $fq$ does not exceed $f$.
:::

It is close to self-evident, and it changes meetings. Disk is 8.3% of spending at Raízes. A magic technology that brought storage to zero would save less than switching off the idle machines. Faced with any proposal, ask this first: **if it works perfectly, how much is it worth?** If the ceiling is below the cut you need, the proposal leaves the table without anyone having to argue about whether it works.

The ceiling supposes that the piles do not talk to each other. When an action touches two, add both effects before comparing.

## Which number to ask about first
You have time for one or two questions about the sheet. Choose by the damage each mistake would do.

| If this number is 30% wrong | The bill changes by | Does the order of the actions change? |
|---|---|---|
| disk | 15 thousand | no |
| machines | 66 thousand | no: switching off stays ahead of compressing |
| people | 99 thousand | no: that action is still worth hours |
| share of machines that can be switched off | 16.5 thousand | not alone; if it falls from 25% to below 7%, yes |

The last column brings the good news: the **recommendation** is firmer than the **total**. With the machine bill 30% too high, switching off yields 38 thousand and still beats 15. Say so. "The total may be out by a hundred thousand; the first action stays the same." Few sentences show so much confidence with so much doubt in view.

The 7% limit comes from a division: 15 thousand over 220. Below it, compressing would take the lead. It is the question worth asking, and we already knew that by another route: what part of the machines waits for people? How to combine several errors into a single range is in [aula:ordemgrandeza].

## In which year the order of the actions flips
Today's small pile grows by 40% a year. At some point Wagner will be right.

```python rodar
STORE, MACHINE, PEOPLE = 50, 220, 330  # thousand a month
GROWTH = 1.40

print("year  storage  share of total  compress  switch off")
for year in range(5):
    s = STORE * GROWTH**year
    share = s / (s + MACHINE + PEOPLE)
    print(f"{year:>4}  {s:7.0f}  {share:14.0%}  {0.30 * s:8.0f}  {0.25 * MACHINE:10.0f}")
```

With machines and people standing still, storage reaches 20% of spending in the third year. That is the review trigger the decision in the first pass already carried, and now it has a date. In the fourth year, compressing yields 58 thousand and moves ahead of switching off. The volume, by then, will be close to 1,900 TB.

The assumption that machines and people stand still favours compression. If machines grow too, the flip takes longer. That makes the sentence safe: "not before four years, unless growth speeds up". A decision turned down with a reopening date sounds very different from a decision turned down.

## The publishing boundary, measured in minutes
The story of the two tables in different versions also has a sum. How long, each day, can someone see the mixture?

::: teorema Mixed window
During a load of duration $W$, each of $k$ tables changes version at a uniform and independent moment. The average time in which some have changed and others have not is
$$ E = W\,\frac{k-1}{k+1} $$
:::

::: demonstracao
Take $W = 1$. The mixture runs from the first change, the minimum, to the last, the maximum. The maximum of $k$ uniforms has $\Pr[M \le x] = x^k$, so $E[M] = \int_0^1 (1 - x^k)\,dx = 1 - \frac{1}{k+1} = \frac{k}{k+1}$. By symmetry, the minimum has mean $\frac{1}{k+1}$. The difference is $\frac{k-1}{k+1}$, and the scale $W$ multiplies everything.
:::

```svg alt="Timeline of a 60-minute load with three tables. Each table changes from version 1 to version 2 at a different moment: at 15, 30 and 45 minutes. Between 15 and 45, readers see the mixture. With joint publishing, the change happens once, at 45" legenda="The red stretch is the time in which the numbers do not add up. The last row shows the price of the repair: the first table waits 30 minutes for the last."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="14" y="22" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">each when it likes</text><rect x="165.0" y="34" width="138.0" height="106" fill="#3f2529" stroke="#fb8b8b" stroke-dasharray="5 4"/><text x="88" y="58" font-size="15" text-anchor="end" fill="#a9b7c6">harvest</text><rect x="96.0" y="42" width="69" height="22" fill="#2b3f5c"/><rect x="165" y="42" width="207" height="22" fill="#34d399"/><text x="130" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="268" y="58" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="88" y="90" font-size="15" text-anchor="end" fill="#a9b7c6">trips</text><rect x="96.0" y="74" width="138" height="22" fill="#2b3f5c"/><rect x="234" y="74" width="138" height="22" fill="#34d399"/><text x="165" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="303" y="90" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="88" y="122" font-size="15" text-anchor="end" fill="#a9b7c6">weighing</text><rect x="96.0" y="106" width="207" height="22" fill="#2b3f5c"/><rect x="303" y="106" width="69" height="22" fill="#34d399"/><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="338" y="122" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="234.0" y="160" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mixed: 30 min</text><text x="14" y="190" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">all three at once</text><text x="88" y="218" font-size="15" text-anchor="end" fill="#a9b7c6">together</text><rect x="96.0" y="202" width="207" height="22" fill="#2b3f5c"/><rect x="303" y="202" width="69" height="22" fill="#34d399"/><text x="200" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="338" y="218" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="96.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="165.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="234.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="303.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">45</text><text x="372.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="234.0" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">min</text></svg>
```

With three tables and an hour of loading, that is thirty minutes of mixture a day. It looks small divided by 24 hours: 2%. But nobody opens the dashboard at random. If the load runs from eight to nine and the board opens it at half past eight, the chance is not 2%. **Count readers in the window, not minutes in the day.**

```python rodar
from random import Random

WINDOW = 60  # minutes from the start to the end of the load


def mixed_window(tables, draws=20_000):
    draw = Random(3)
    total = 0
    for _ in range(draws):
        t = [draw.uniform(0, WINDOW) for _ in range(tables)]
        total += max(t) - min(t)
    return total / draws


for k in (2, 3, 6, 12):
    formula = WINDOW * (k - 1) / (k + 1)
    print(
        f"{k:>2} tables: {mixed_window(k):.0f} min mixed,"
        f" formula {formula:.0f}; all ready with 2% failures:"
        f" {0.98**k:.0%}"
    )
```

## The right size for the boundary
The last column of the program brings the other side. Publishing together means that one failure holds everyone back. With 2% failures in each table, two publish together on 96% of days; twelve, on 78%. More than six days a month with yesterday's number.

A boundary that is too small mixes versions. One that is too large delays everybody. The criterion we propose is this: draw a point for each table and a line between two tables **when there is a sum, on the same screen, that has to match between them**. Each connected group is a boundary. The harvest summary and the trips are connected, because the tonnes have to agree. The table of municipalities is not, because no total depends on it on the same screen.

The method has a practical consequence. If twelve tables ended up in the same group, look for the line that holds the union together. Often it is a single indicator, and publishing it already calculated, together with its source table, splits the group in two.

## Seventy thousand with no owner: what you can still claim
"Who spends the most?" The honest answer, with 32% untagged, is a range.

```python rodar
TAGGED = {"harvest": 80, "freight": 50, "members": 20}
UNTAGGED, TOTAL = 70, 220

for name, value in TAGGED.items():
    low, high = value / TOTAL, (value + UNTAGGED) / TOTAL
    print(f"{name}: between {low:.0%} and {high:.0%}")

order = sorted(TAGGED.values(), reverse=True)
lead = order[0] - order[1]
print(f"first place is certain only with untagged below {lead}")
```

::: teorema When first place is certain
Let $x_1 \ge x_2 \ge \dots$ be the tagged amounts and $U$ the untagged amount, which could belong to anyone. The first on the list is certainly the largest if, and only if, $U < x_1 - x_2$.
:::

::: demonstracao
The worst case for the first is that all of $U$ belongs to the second. If $x_2 + U < x_1$, not even then is it caught, and the others start from further down. If $x_2 + U \ge x_1$, there is a division in which the second draws level or passes.
:::

```svg alt="Three horizontal ranges. Harvest goes from 36% to 68% of machine spending, freight from 23% to 55% and members from 9% to 41%. The ranges overlap" legenda="The solid part is the tagged spending; the hollow part is what could be theirs and nobody knows. While the ranges cross, no order is certain."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">share of machine spending</text><text x="96" y="60" font-size="15" text-anchor="end" fill="#e6edf3">harvest</text><rect x="104" y="40" width="144" height="28" fill="#6aaeff"/><rect x="248" y="40" width="128" height="28" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><text x="176.0" y="60" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">36%</text><text x="312.0" y="60" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">68%</text><text x="96" y="106" font-size="15" text-anchor="end" fill="#e6edf3">freight</text><rect x="104" y="86" width="92" height="28" fill="#facc15"/><rect x="196" y="86" width="128" height="28" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="150.0" y="106" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">23%</text><text x="260.0" y="106" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">55%</text><text x="96" y="152" font-size="15" text-anchor="end" fill="#e6edf3">members</text><rect x="104" y="132" width="36" height="28" fill="#c084fc"/><rect x="140" y="132" width="128" height="28" fill="none" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/><text x="122.0" y="152" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">9%</text><text x="204.0" y="152" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">41%</text><rect x="104" y="184" width="16" height="14" fill="#94a3b8"/><text x="126" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">tagged</text><rect x="236" y="184" width="16" height="14" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="258" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">could be theirs</text></svg>
```

At Raízes, harvest leads by 30 thousand and there are 70 thousand loose. Saying "harvest spends the most" is a reasonable guess, not a fact. To become a fact, the untagged amount would have to fall below 30 thousand, which is 14% of the total.

This gives meaning to the 20% limit agreed in the first pass. It is an agreement within the team, not a law. The rule that comes out of the theorem is specific to each bill: **keep tagging until no conclusion you want to draw can be undone by what is missing**. If the conversation is about who is largest, 14%. If it is about charging to the last penny, zero, and perhaps it is not worth the work.

# quebre
## "Have 30 tonnes gone missing?" is a defect with an old name
The Raízes dashboard showed 130 on one side and 100 on the other, and each table was right. Martin Kleppmann describes the same anomaly with a banking example: a person looks at both accounts in the middle of a transfer and sees a hundred dollars less in the total. The name is *read skew*, and he warns that the passing case bothers little, but backups and long analytical queries cannot live with it [@kleppmann2017, p. 237 and 238].

Databases solve the problem with a single snapshot of all the tables. The open formats were born with a snapshot **per table**. The lakehouse paper acknowledged the limit in 2021 [@armbrust2021, section 3.2], and a comparison in 2023 confirmed it in the three most used formats [@jain2023, section 2.1].

The picture has changed, and this is where many interview answers go stale. Tobias Götz, Daniel Ritter and Jana Giceva proposed in 2025 a layer that gives transactions across tables without altering the format, with about 2% more write time and 2.5% more read time in their tests [@gotz2025, abstract]. The Databricks documentation of December 2026 already offers transactions with several tables. There are conditions: the tables written to have to be managed by the product's catalogue and have a specific commit mode switched on [@databrickstx2026].

The answer that does not go stale has three parts. State the **requirement**: these two tables change together. State the **mechanism that exists today** in the product you use, with the date on which you checked. And state the **plan if it does not exist**: write the new versions alongside and switch a single reading door. The price of the door is still the one from the first pass: anyone who reads the table directly still sees the mixture.

## Merging files helps, hinders or changes nothing
Two recent studies measured the same maintenance and seem to disagree.

Anja Gruenheid and colleagues ran a standard 1 TB test on a group of 16 machines. Changing about 3% of the data made the queries 1.53 times slower. Merging the files brought the original time back [@gruenheid2025, section 2].

Jannic Cutura and Subash Prakash merged the files of 52 much smaller tables and took 104 measurements. The median was 0.97: the typical query became slightly **slower**. Counting rows improved by 1.19 times. Summing the whole table dropped to 0.46 of its earlier speed, because three hundred files became one and the engine, which shares out work by file, lost its parallelism [@cutura2026, section III-H].

::: debate Who is right?
**Both, under different conditions.** In the first, the new files were added to a large table, with many pieces left to share among the machines. In the second, the tables added up to about 15 GB before merging, and some ended up in a single file.

**The first group also found the bad case.** In another test in the same paper, the best configuration was to merge nothing, because rewriting tables with no partitions cost more than it gave back [@gruenheid2025, section 6.3].

This lesson's reading: merging files trades requests for parallelism. It pays where waiting dominates and there are still enough pieces for every machine. The second study is a simulation with artificial data, and we have not yet seen it repeated by another group.
:::

For the interview, this becomes a short sentence: "I would merge the most-read tables with many small files, and measure before and after; I would not switch it on for all of them".

## What happened when a company did it for real
LinkedIn had 21 thousand tables under one central control. Before regular maintenance, 83% of the files were smaller than 128 MB. Choosing by hand which tables to merge brought that to 62% [@gruenheid2025, section 7]. Merging everything, always, was costed and turned down: the three thousand raw data tables alone already consumed, on average, 150 terabyte-hours of memory a day [@gruenheid2025, section 2].

The team built a program that ranks tables by files removed and machine cost. Handling ten times fewer tables than the manual choice, it removed 7.44 million files, against 6.59 million [@gruenheid2025, section 7]. That is 12% more, by the authors' count. **Choosing well yielded more than doing a lot.**

Two details of the account are worth as much as the result. The forecast was wrong: in one task, the real cost was 19% above the estimate, and the drop in files had been overestimated by 28%. And when a table left the list, the small files came back, in a sawtooth chart. The clean-up is not a project. It is a monthly expense, and it has to appear in the machine pile.

The people telling the story built the tool, the charts are normalised and the storage was the company's own, not a cloud provider's. The principle travels well. The numbers do not.

## When the list of files weighs more than the files
Before reading, the engine has to know what to read. With millions of files, that list becomes a data problem in itself.

Paras Jain and colleagues stored the same table in 1,000 and in up to 200 thousand files of 10 MB. In queries that needed very few files, the plan became the bottleneck for the large tables. Spreading the plan over several machines was 7 to 12 times better with 200 thousand files, and doing it all on one machine was better for the small tables [@jain2023, section 3.4]. The tests used versions from 2022, and both technologies have changed since then.

The BigQuery team solved it by treating metadata as data: it stores and queries the list with the same distributed engine, and reports use with billions of objects [@edara2021, p. 3083]. And the people who created Delta Lake say where the motivation came from: between 2014 and 2016, about half of the serious calls reaching support had to do with the way data was stored in the cloud, including queries that read tens of thousands of objects. The authors themselves warn that it is a recollection, not a measurement [@armbrust2020, p. 3411].

The 126 million files in the Raízes sum do not break the disk. They break the plan.

## A saving with two numbers in the same text
In April 2026, New Relic published an account of migrating more than a thousand datasets to an open format [@tahir2026]. It is a useful case, told by those who did it, and an excellent reading exercise.

The subtitle speaks of cutting data costs **by over 50%**. At the start of the text, the reduction is **35% to 52%** of annual spending **on the data platform**. Further on, the same 35% to 52% is of annual spending **on the previous supplier**. Three sentences and three different sums. If the new platform also costs money, bringing the old invoice to zero is not bringing spending to zero. And if the old supplier was half of the platform, cutting 52% of it cuts 26% of the whole.

The text gives no amounts, nor the cost of the months with both systems running, nor the team's hours. That does not make it false. It makes it impossible to use as a forecast. Faced with any published saving, ask four questions: per cent **of what**, **against which alternative**, **including people** and **in which month**. Then put the same four to your own slide.

## The price per query and the floor nobody reaches
Viktor Leis and Maximilian Kuschewski worked out the minimum. A machine with a 100 Gbit a second network reads 1 TB in a hundred seconds and costs 0.11 dollars for that time. The service that charges by data read asked 5 dollars for the same reading, almost fifty times more [@leis2021, p. 1606].

The number is impressive and calls for care. The 11 cents belong to a hypothetical engine, which uses the whole machine, with no failure and no queue, and switches off at second one hundred. They do not include whoever writes that engine. The prices are from 2021. The value of the calculation lies elsewhere: it gives a **floor**. If your cost is at five times the floor, there is little to gain with technique. If it is at five hundred, there is waste to look for before negotiating a discount.

Tapan Srivastava and Raul Castro Fernandez arrive from another side: the same query is cheap under one pricing model and dear under the other, and dividing the work between the two cut the cost of some workloads by up to 56% [@srivastava2024, p. 3524]. In the way of the gain stood the fee for taking data out of a provider, which reached 90% of the cost of moving [@srivastava2024, p. 3532].

## The cut that returns the bill in another coin
Switching off idle machines is the best action on the sheet and can also be done badly. A team that schedules the restart for eight, when the first dashboard opens at half past seven, has created a daily wait for those who arrive early: usually those who open the shop, the field crew, the front desk. They are the people with the least voice in the budget meeting.

Making that cost visible is a small sum. Forty people waiting six minutes, on 22 days, is 88 hours a month. It is not money going out, and it is time somebody lost so that the spreadsheet looked tidy. Research on the subject points to a way out that does not involve choosing between the two: switching on a little earlier, based on history. In a 2026 proposal, treating response time as a target and adjusting the machines to it cost, on average, 26% less than the best alternative in each scenario [@markakis2026, abstract]. It is a text without peer review, tested with workloads generated from real records.

Cutting people has the same shape and a larger consequence. Two people fewer meet the target tomorrow. The exceptions start to wait, the domains invent shortcuts and, months later, someone works out the cost of a wrong figure without connecting one thing to the other. **Every cut has a person on the other side of the sum. Say who it is.**

## The sum can also say that you do not need this
Three libraries in a fictional consortium have 2 TB of data, 10% growth a year, three analysts and forty queries an hour. Someone proposes a lakehouse, because that is what people use.

Redo the sheet. A query that uses one eighth of the columns scans 250 GB in the worst case, and a machine that reads 10 GB a second does that in 25 seconds. With the data arranged by date, the common query scans 1% of that and ends in a fraction of a second. A rented machine with 16 processors cost 1.49 dollars an hour in the study by Srivastava and Fernandez [@srivastava2024, p. 3532]. Left on all month, that is about 1,090 dollars. On during working hours, a third of it. There is no platform team in the sum, because nobody would need one.

The study itself supports the possibility: in workloads that read more than they calculate, replacing the service charged by data read with an ordinary machine and an embedded analytical database cut the bill by up to 55%. And it states the limit, because not every query fitted in memory [@srivastava2024, p. 3533]. The distribution of the Redshift fleet points the same way: a table of up to a million rows is the common case.

What would change the answer is not volume. It is having **several engines** reading the same data, **many writers** at the same time, **different permissions** for each person or a query that does not fit on one machine. If none of the four exists, the lakehouse solves problems the consortium does not have and charges for the solution, above all in people. Saying "I would not use one here" is one of the strongest answers a senior person can give, and it convinces only with the sheet in hand.

## When this sheet is no use
- **The platform does not exist yet.** With no use, the machine and file rows are guesses. Prefer a measured pilot to a spreadsheet with decimals.
- **The problem is trust.** If two dashboards show different numbers, the right sum repairs nothing. See [aula:casepainel].
- **The spending is small.** If the whole platform costs less than two people, the time this analysis takes is already part of the problem.
- **The rule says keep it.** Legal retention and the duty to delete do not trade against price. The sum begins after them.

# agora
::: exercicio Warm-up: half the hurry
Raízes agrees to publish every thirty minutes, with one writer per table instead of four. All nine hundred tables receive loads. How many files are born per day and of what size? What did you give up in exchange?
:::
::: solucao
It is $900 \times 48 \times 1 = 43{,}200$ files a day, eight times fewer. The average size is $548{,}000 / 43{,}200 = 12.7$ MB. Two questions to the business, and not one line of code, did what a nightly routine would do.

The price: the data can be fifteen minutes older, and each load takes longer, because one writer does the work of four. If some large table does not fit in thirty minutes with one writer, it keeps its four. The general rule holds for most, and the exceptions have names.
:::

::: exercicio The missing 5 thousand
The board asked for 60 thousand a month. Switching off idle machines gives 55. Show how to get the other 5 without touching people, and say what you would check before promising.
:::
::: solucao
Compressing everything yields 15 thousand. For 5, a third of the volume is enough: about 170 TB. If the ten largest tables add up to that, it is ten jobs, not nine hundred.

Check first: (1) the 30% gain on a sample **of those** tables, because the rate changes with the content; (2) the time of the queries that use them, before and after; (3) the history period, because during it both copies take up space, and in the first month the saving may not appear.

The sentence for the board: "55 in thirty days, and the remaining 5 in sixty, after a one-week test".
:::

::: exercicio Six tables and a punctual board
A load lasts ninety minutes and changes six tables at arbitrary moments. The dashboard that uses them is opened thirty times an hour in that period. (a) How many openings show mixed numbers, on average? (b) With joint publishing and 1% failures per table, on how many days in a month of thirty does the dashboard show the previous day? (c) Which do you choose?
:::
::: solucao
*(a)* The mixture lasts $90 \times 5/7 = 64$ minutes. That is $30 \times 64/60 = 32$ openings a day.

*(b)* All six pass on $0.99^6 = 94\%$ of days. In thirty days, 1.8 days with the earlier number.

*(c)* Thirty-two people a day seeing a sum that does not add up, or fewer than two days a month with an old, dated number. Joint publishing wins if the screen shows the date. Without the date, the second case misleads too. There is a third way out, which is to ask why the load runs at the board's hour.
:::

::: exercicio After the tagging campaign
A month later, the bill of 220 thousand shows harvest 95, freight 70, members 30 and 25 with no owner. Can you now say that harvest spends the most?
:::
::: solucao
The lead is $95 - 70 = 25$, and the untagged amount is 25. The theorem asks for less than the lead, and here it is equal: in the worst case, freight draws level. You can claim that **nobody spends more than harvest**. You cannot claim that it spends more than everybody.

The untagged share fell to 11%, well below the agreed 20%. The agreement allows charging to begin. The conclusion about first place asks for a little more. Each claim has its own limit.
:::

::: exercicio Repair the statement
Rewrite in up to three sentences: "It's a lot of data, around 500 terabytes, growing fast, so we'll need to compress heavily, compact the files and add autoscaling to optimise cost."
:::
::: solucao
One version: "Of the 600 thousand a month, 50 is disk; that is why I do not start with compression, which would yield 15. I start by switching off idle machines: 25% of 220, 55 thousand, if at least half of them wait for people, and that I need to confirm with you. I would merge files in some 120 tables, the ones that change every day, and reopen compression when disk goes above 20% of spending."

What changed: each action gained a pile, an amount and a condition. "A lot", "fast", "heavily" and "optimise" left, because none of the four can be checked. Notice that the new version admits a doubt and sounds more confident.
:::

::: exercicio When the middle limit wins
The machine's gaps are of two kinds: 90% last 1 minute, between two questions from the same person, and 10% last 600, when the person leaves. The machine costs 1 per minute while on, and restarting costs 5. Work out the average cost per gap when switching off at once, when switching off right after 1 minute and when never switching off. Why would this lesson's theorem get it wrong here?
:::
::: solucao
- At once: it always restarts. Cost 5.
- After 1 minute: 90% of gaps cost 1 and do not restart; 10% cost $1 + 5 = 6$. Average $0.9 + 0.6 = 1.5$.
- Never: $0.9 \times 1 + 0.1 \times 600 = 60.9$.

The middle limit is more than three times better than switching off at once. The mean gap is 60.9 minutes. Anyone who looked only at the mean and used the theorem would see $r = 5 < am = 60.9$ and switch off at once, paying 5.

The theorem supposes gaps with no memory. Here, passing one idle minute **reveals** that the person has gone. The lesson goes beyond this sum: the mean of a mixture describes neither of the two groups. Ask for the distribution of the gaps, not the mean.
:::

::: exercicio Generalise the boundary
Show that, for tables that change at uniform and independent moments, going from $k$ to $k+1$ tables increases the average mixed window by $2W/((k+1)(k+2))$. What does that say about adding a table to a group of twelve?
:::
::: solucao
$$ \frac{k}{k+2} - \frac{k-1}{k+1} = \frac{k(k+1) - (k-1)(k+2)}{(k+1)(k+2)} = \frac{2}{(k+1)(k+2)} $$

since $(k-1)(k+2) = k^2 + k - 2$. Multiply by $W$. $\blacksquare$

From two to three tables, a one-hour window gains 10 minutes. From twelve to thirteen, it gains 40 seconds. The damage of the mixture happens with the first tables; from then on, almost the whole load is already mixed. The chance of all being ready, though, falls in the same proportion with every new table. That is why large groups should be **split**, not left without a boundary.
:::

::: exercicio Qualifying level: the saving of 30 that nobody can find
The fictional fish distributor Maré Alta began in March to switch off idle machines and to merge files every night. In April, five people brought papers.

| Who | What the paper says |
|---|---|
| Platform | The machine invoice fell from 180 to 150 thousand. "We saved 30." |
| Sales | The volume processed fell by 10% in April, as every April, after Easter. |
| Finance | The disk invoice rose from 40 to 52 thousand. |
| Analysts | Forty people wait, on average, six minutes for the first query of the day, on 22 days. |
| Quality | On three of the 22 working days, the dashboard showed the previous day, because one of the nine tables failed. |

The director wants one sentence with the amount saved. (a) What is your best estimate? (b) What do the papers not allow you to say? (c) Which decisions do you recommend? Up to one page.
:::
::: solucao
**There is more than one defensible answer.** This is one.

*(a)* If machines follow volume, April would have cost $180 \times 0.9 = 162$ thousand with no change at all. The attributable fall is 12 thousand, not 30. Disk rose by 12. **The best estimate for April's money is close to zero.** On top of that, the analysts spent $40 \times 6 \times 22 / 60 = 88$ hours waiting.

*(b)* We do not know whether machines are proportional to volume: part of them is fixed. If only half varies, April would have cost 171, and the saving would be 21. We do not know why disk rose. The probable cause is the history, which keeps the old files after each merge, and in that case the increase levels off when the period expires. And we do not know how much machine time was spent merging files. All three answers exist in the company's own records.

*(c)* Keep the switching off, which is reversible and probably pays. Restart before the first person arrives, and measure the wait again. Limit merging to the most-read tables and shorten the history period, if no rule forbids it. Find out which of the nine tables failed on the three occasions: three failures in 22 days may share a cause, and splitting the group may solve more than redoing the load.

The sentence: "in April the balance in money was close to zero; we expect between 12 and 21 thousand a month once disk settles, and we will confirm in June".

**Marking criteria.** A good answer (1) constructs what would have happened without the change, instead of comparing before and after; (2) adds the two invoices; (3) separates money from hours; (4) gives a range and says what would narrow it; (5) does not blame the team, which got the invoice right and the question wrong. Marks are lost by those who add the 88 hours to the money without saying so and by those who recommend undoing everything.

**Another defensible answer:** separate the two changes. Together they yielded 12 to 21 thousand of machine time, and merging cost 12 of disk and a part of the machines themselves, which nobody measured. Whoever answers this way recommends suspending the merging until it is measured, and is right if no query improved with it.
:::

## A small study that fits in a semester
**Question.** On a real platform, which simple measures best predict the gain from merging a table's files: number of files, average size or number of reads?

**Design.** Choose sixty tables from an organisation that authorises the study. Measure the three variables. Draw half at random for merging and leave the other half as it is. For two weeks, repeat the same queries on both halves, at alternating times.

**Measures.** Median and 95th percentile of query time; machine time spent on merging; days until the small files come back.

**Analysis.** Difference between the groups, with an interval, and a small regression with the three variables. Publish the tables that got worse too.

**Threats to validity.** The cache hides the effect: clear it or measure the first run separately. The tables of one company resemble each other. Whoever chooses the queries may, without meaning to, choose those that improve. Register the plan before measuring.

## On Monday
One hour, without asking anyone's permission:

1. Write down last month's three piles: disk, machines and people. If you cannot find one, that is the first discovery.
2. List the ten largest tables and, beside them, the ten with the most files. Count how many appear on both lists.
3. Add up the untagged machine spending and compare it with the distance between first and second place.
4. Find a screen with two totals that ought to match. Find out whether the tables publish together.
5. Write, beside each number, whether it was given, measured or assumed.

# lembrar
## What is firm and what is a bet
**Firm**, because it can be proved: the ceiling of a cut is the size of the pile; the number of files does not depend on volume; the mixture of versions has a duration you can calculate; first place is certain only when the untagged amount is smaller than the lead.

**Measured, with known limits:** the wait per request in object storage; the concentration of run time in few queries; the loss of speed with small files in large tables. Almost all of this was measured by suppliers or with artificial workloads.

**A bet:** that 40% growth continues, that people and machines stand still meanwhile, that saved hours become useful work. Say all three out loud. They are the ones the person across the table will prod.

## A debate that continues: merge always or merge when it pays
Suppliers are moving towards automatic maintenance, done without the team deciding. The argument is good: few companies have someone to choose tables by hand, and LinkedIn's manual choice yielded less than the automatic one [@gruenheid2025, section 7].

The counter-argument has data too. If merging can slow down whole-table sums [@cutura2026, section III-H], a routine that does not know the queries optimises the count of files and not people's work. Cutura and Prakash propose using the type of query to decide priority.

This lesson's position: automate the execution and keep the question "for whom did this get better?" human. A falling file counter is a measure of effort.

## Open problems
- **Transactions across tables without tying the company to a catalogue.** The commercial solution requires the supplier's catalogue [@databrickstx2026], and Götz and colleagues argue that this may bring back the dependence that the open format promised to avoid [@gotz2025, section 1]. *How to investigate:* measure both approaches with readers from different engines at the same time. *Threat:* those who test are usually the authors of one of them.
- **Predicting what maintenance costs, and not only what it gains.** LinkedIn's estimator missed the cost by 19% and the drop in files by 28% in one reported task [@gruenheid2025, section 7]. *How to investigate:* publish pairs of forecast and result for many tasks, not one.
- **Lakehouse cost and time measured in Brazil.** We found two nearby theses. Jaqueline Brito, at the University of São Paulo, cut by up to 88% the time of joins that needed few rows, on a group of 21 machines, and showed that scanning everything harms that kind of query [@brito2017]. Juan Ibanez, at the Federal University of Maranhão, proposed a lakehouse for wind and tide data and warns that the evaluation is qualitative and needs to be completed with measures of latency and cost [@ibanez2026, p. 132]. We did not find, in this search, a Brazilian study with the full sum. *How to investigate:* three organisations, a year of invoices, the three piles kept apart.

## What would make this lesson change its advice
- If a study of many companies showed that disk goes above a third of spending on ordinary platforms, volume would return to the start of the conversation.
- If transactions across tables became standard in every engine, the boundary would stop being a drawing and become a line of code. The question "what has to match?" would still be yours.
- If machines came to start and stop in milliseconds, Wagner's second action would disappear, and the people pile would be even more alone at the top.

## For a panel, in four sentences
"The volume is 500 TB and decides nothing this year. The spending is in people and machines, and the first cut is the idle machines, 55 thousand a month, reversible in minutes. These two tables publish together, because the sum has to match. And there are 70 thousand with no owner: until then, I say who spends in ranges, not in order."
