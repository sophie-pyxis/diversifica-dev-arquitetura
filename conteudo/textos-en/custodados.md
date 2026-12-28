# ideia
## A dataset has four bills, and each obeys a different cause
A cloud invoice groups spending by service. That hides the question that matters to whoever looks after a table: *how much does this one cost, and why?* To answer it, separate what makes each part grow.

::: definicao The cost of a dataset
In a month, the cost of a dataset is
$$ C = \underbrace{g\,S}_{\text{store}} + \underbrace{n\,c_t}_{\text{transform}} + \underbrace{\sum_{j} r\,L_j}_{\text{read}} + \underbrace{m\,D}_{\text{move}} $$
where $S$ is the size kept, copies included; $n$ is the number of loads and $c_t$ the cost of each; $L_j$ is how much reading $j$ goes through; $D$ is what leaves for another place; and $g$, $r$ and $m$ are prices.
:::

| Part | Grows with | Who decides | Question that shrinks it |
|---|---|---|---|
| store | time and copies | whoever sets the retention period | for how long? |
| transform | how often loads run | whoever promised the freshness | how often? |
| read | use times size gone through | whoever designs the table and the query | what needs to be read? |
| move | distance and exit | whoever designs the architecture | does it need to leave here? |

The third column explains why people argue so much over the data bill. The four decisions usually sit with four people. The one who writes the query did not choose the format. The one who promised "always up to date" does not see the price of the load.

```svg alt="Four bars of one hundred per cent. Visits table: 98% reading. Raw archive: 80% storing and 20% reading. Summary every five minutes: almost 100% transforming. Photos for partners: 91% moving" legenda="Each bar is the bill of one of the museum's datasets, with made-up prices. Look for the largest slice in each. The same advice does not suit any two of them."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="20" y="27" font-size="15" text-anchor="start" fill="#e6edf3">visits table</text><rect x="20" y="34" width="7.2" height="30" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><rect x="27.2" y="34" width="352.8" height="30" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><text x="203.6" y="54" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">read 98%</text><text x="20" y="89" font-size="15" text-anchor="start" fill="#e6edf3">raw archive</text><rect x="20" y="96" width="288" height="30" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><text x="164" y="116" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">store 80%</text><rect x="308" y="96" width="72" height="30" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><text x="344" y="116" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">20%</text><text x="20" y="151" font-size="15" text-anchor="start" fill="#e6edf3">summary every 5 min</text><rect x="20" y="158" width="360" height="30" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="200" y="178" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">transform 100%</text><text x="20" y="213" font-size="15" text-anchor="start" fill="#e6edf3">photos for partners</text><rect x="20" y="220" width="14.4" height="30" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><rect x="34.4" y="220" width="18" height="30" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="52.4" y="220" width="327.6" height="30" fill="#f472b6" stroke="#0f1419" stroke-width="1.5"/><text x="216.2" y="240" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">move 91%</text><rect x="20" y="268" width="14" height="14" fill="#6aaeff"/><text x="40" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">store</text><rect x="96" y="268" width="14" height="14" fill="#c084fc"/><text x="116" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">transform</text><rect x="204" y="268" width="14" height="14" fill="#facc15"/><text x="224" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">read</text><rect x="272" y="268" width="14" height="14" fill="#f472b6"/><text x="292" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">move</text></svg>
```

The prices in the drawing are made up, and its shape is the lesson. **There is no such thing as "the data cost problem".** There is the part that weighs most in each dataset. A general clean-up campaign hits the second and does not touch the other three.

## The price of reading depends on which clock the supplier uses
The museum pays by the data gone through. Other services charge for the time a machine is on. The difference changes the advice.

Srivastava and Fernandez put the two models side by side: 6.25 dollars per TB read in one, 1 dollar an hour in the other. The question that goes through 1.9 TB in half an hour costs 11.88 in the first and 0.50 in the second. The one that goes through 0.5 TB and thinks for five and a half hours costs 3.13 in the first and 5.50 in the second [@srivastava2024, p. 3524]. **A query does not have a cost of its own. It has a cost in each price list.** By splitting the work between the two models, the authors lowered the bill of some sets of queries by up to 56% [@srivastava2024, p. 3524]. That is the best case reported, and part of it came with extra hours of waiting.

The practical consequence, before any building work:

| | Paying by data gone through | Paying by machine time |
|---|---|---|
| reading fewer columns | lowers the bill at once | lowers it if the machine switches off sooner |
| a badly written query that thinks a lot | does not show in the bill | is what weighs most |
| two queries at the same time | pay twice | may share the same machine |
| nobody queries at night | costs zero | costs, if it was left on |

The second row is a common surprise. A team that moves from one model to the other takes the same queries and discovers a different list of culprits.

## The 1987 question that still organises the sum
Keep it close, or fetch it again? In 1987, Jim Gray and Franco Putzolu put a number on that. A 1 KB record read every five minutes should live in memory, because the price of keeping it there equalled the price of going to the disk to fetch it [@appuswamy2019, p. 114]. The reasoning is a **break-even point**: there is an interval between readings at which the two bills are the same.

The number aged and the idea did not. A 2019 review redid the sum with new prices: between memory and hard disk, the five minutes became about four hours [@appuswamy2019, p. 114]. The rule was never "five minutes". It was "divide one price by the other, and redo it when the prices change".

Do the same with the museum. Storing 1 TB costs 20 a month. Reading 1 TB costs 5. Four complete readings a month equal the storage, one every seven and a half days.

::: definicao Break-even interval
It is the time between two complete readings at which reading costs the same as storing: $T^\ast = r/g$, measured in months when $g$ is per month. With $r = 5$ and $g = 20$, $T^\ast = 0.25$ month.
:::

Call this the museum's **rule of the week**. A table read in full more than once a week is a reading problem. One that goes months unread is a storage problem. The sum takes a minute and says where to start with each table, at *your* prices.

## People who looked after paper already told use from value
Deciding how long to keep things is an old profession. Archivists divided records by age long before there were disks. The Brazilian archives act, of 1991, uses three names [@lei8159, art. 8]:

- **current**: in progress, or often consulted;
- **intermediate**: no longer in daily use, waiting for destruction or for permanent keeping;
- **permanent**: they have historical, evidential or informative value, and stay for ever.

Notice what the list does. The first class speaks of **how often** something is used. The third speaks of **value**, and does not mention use at all. A permanent record can go thirty years without being opened. The cloud tool that suggests deleting whatever has had "no access for 90 days" knows only the first criterion.

The same act requires authorisation from the archival institution before a public record is destroyed [@lei8159, art. 9]. Anyone in a public body therefore has a person to consult who does not appear on the cost dashboard. Deleting also takes technique: a dissertation from UFPB on the labour courts in Paraíba deals with disposing of digital case files once the retention schedule ends, and points out that, unlike shredded paper, digital records need a procedure of their own so that they cannot be recovered [@silva2015].

The vocabulary settles a frequent quarrel. "Nobody uses it" answers whether the data are current. It does not answer whether they are permanent. Those are two questions, put to two people.

## What belongs to this lesson and what belongs to its neighbours
The column format is in [aula:colunar] and, from the inside, in [aula:parquet]. Dividing a table into pieces without creating too many files is [aula:particao]. The choice between storage classes, with storage and retrieval prices, is [aula:classearmaz]. The price of crossing a network is [aula:egresscusto]. Each person's role in the bill is [aula:finops], and the order in which to grow is [aula:crawl].

What stays here is the stitching: finding out **which of the four parts** deserves work, how far to cut, and who must be heard before anything is deleted.

## Low cost is not the goal
A table nobody reads has a reading cost of zero. It would top any list of "most efficient datasets". The one that costs most may be the one that supports the most important decision in the house. The measure that helps is the cost per use that matters: per school received, per report read, per fraud avoided. Choosing that unit is the subject of [aula:unitario].

Keep one asymmetry for the rest of the lesson. **Reading too much costs money and can be mended the following week. Deleting wrongly may have no mending.** The two parts appear on the same invoice, and they do not call for the same boldness.

# imagine
## The real shelf has been measured
The library of books nobody opens has a study behind it. In 2008, researchers followed two file servers at a technology company for three months, with 22 TB in use and more than 1,500 people. One served engineering; the other, marketing, sales and finance. **More than 90% of the active storage was not touched** in the period [@leung2008, p. 216].

Read it with two reservations. These are office files from one company, not tables in the cloud. And "not touched in three months" does not mean "can be deleted". The lease on the building also spends years in a drawer.

## Where the encyclopaedia misleads
**Opening the book does not wear out the book.** In a library, the tenth reader costs no more than the first. When reading is charged, each one pays for the whole crossing.

**The book comes with an index.** Someone put the encyclopaedia in order. If the pages were shuffled, knowing that the answer is under "Peru" would not help. An untidy table is like that, and "Watch it unfold" measures what it costs.

**The shelf can be seen.** The museum's copies appear in a list. The readings appear nowhere until someone gathers the query log. What is seen becomes what is discussed.

**A book thrown away can be bought again.** The visits record for 2019 is not on sale.

# preveja
## The wrong answer comes from what is in view
"Delete copies" is the answer of someone looking at the list of files. "Read less" is the answer of someone looking at the query log. Both people are competent. They are in front of different screens. Before discussing the solution, ask which screen each person had open.

What is known about these logs surprises even people who work with them.

## What the measurements show
| Where it was measured | What was found | What it suggests |
|---|---|---|
| the Amazon Redshift fleet | in half the clusters, 80% of the queries repeat an earlier one, word for word [@vanrenen2024, p. 3695] | the same answer is paid for many times |
| the same fleet | about 40% of the queries also write, and they take more time than those that only read [@vanrenen2024, p. 3696] | transforming can weigh more than reading |
| five Microsoft clusters | in all but one, more than 45% of the jobs redo a computation that another job also does [@jindal2018, p. 2] | different teams pay for the same step |
| file servers, 2008 | more than 90% unused in three months [@leung2008, p. 216] | storing without using is the norm |

The first two studies come from the people who sell the service, with data nobody outside could see. Amazon's team published a three-month sample so that others can build more realistic tests [@vanrenen2024, p. 3694]. Take the numbers as a portrait of *one* set of customers.

The second row deserves attention, because it goes against the museum's lesson. There, reading was 98%. In many houses with hourly loads, the largest part is **transforming**. Someone who has memorised "the problem is reading" will optimise the wrong part in their next company. What you take away from the museum is Noemi's gesture: split the bill before giving an opinion.

## A few queries carry the bill
Another prediction fails: imagining the cost spread evenly. In the Redshift fleet, queries that run for more than a minute are under 1% of the total and add up to about 77% of the run time. At the other end, 62% of queries finish within a tenth of a second and, together, do not reach half of one per cent of the time [@vanrenen2024, p. 3696]. The adding up of the bands is this lesson's.

This changes the first step. A talk to three hundred people on "writing economical queries" speaks to those who generate almost nothing. An afternoon with the month's twenty most expensive queries speaks to the bill. First the list, then the training, if it is still needed.

The same study holds a lesson about promises. If 80% of the queries repeat, storing ready answers should hit 80% of the time. The system already did that, and hit about 20% [@vanrenen2024, p. 3700]. Between a question and its repetition, someone writes to the table, and the stored answer stops being valid. **Repetition is a ceiling on the saving, not a forecast of it.**

## Why nobody deletes
If almost everything sits still, why does it not go? British researchers brought together eleven people from a large company in focus groups, all with a strong tendency to accumulate files. Three findings from the abstract [@mckellar2024]:

- people kept things to protect themselves, out of anxiety linked to a **blame culture** and to the need to account for their work;
- they knew the retention rules and the data protection one, and used workarounds to keep things past the deadline;
- the technical limits imposed to reduce data were often counterproductive.

These are eleven people, chosen because they accumulate. The study does not say how many people behave this way. It changes the question, and that already helps. "Why do you still have this?" sounds like an accusation and gets a defence. "What are you protecting yourself from by keeping this?" gets information. Sometimes the answer is a real risk the company has never dealt with.

## Four predictions and what the sum answers
| Prediction | Answer |
|---|---|
| "storage is cheap, keep everything" | cheap per month, and the total grows with the square of time |
| "a ready-made summary always saves money" | only if it is read more often than it is rebuilt |
| "one column less, less to pay" | it depends on the size of *that* column |
| "what changes more should be refreshed more" | not always; there is a theorem against it |

The last row is the least intuitive in the lesson. It comes in "Line by line".

# rodar
## The eighth was an assumption, and it can be measured
Noemi used "one column in eight". The lesson gave a warning: that assumes columns of the same size. They almost never are. The program below creates 100,000 made-up visits, writes a file by columns and measures two things: how much each column takes up, and how much is read to count schools on a single day, with the file in order and shuffled. It really runs, and you can change the columns.

```python rodar
import duckdb

db = duckdb.connect()
db.execute("set threads = 1")
db.execute("""
    create table visits as
    select (i * 365 // 100000)::smallint as day,
           ['river', 'sea', 'rain', 'well', 'ice']
               [(1 + hash(i) % 5)::int] as room,
           hash(i + 200000) % 5 = 0 as school,
           (5 + hash(i + 400000) % 176)::smallint as minutes,
           md5(i::varchar) as comment
    from range(100000) t(i)
""")


def save(name, order):
    db.execute(f"""
        copy (select * from visits order by {order})
        to '{name}' (format parquet, row_group_size 10240)
    """)


def size(name, columns, day=None):
    # given a day, skip any block that cannot contain it
    keep = (
        "true"
        if day is None
        else f"""
        row_group_id in (
            select row_group_id from parquet_metadata('{name}')
            where path_in_schema = 'day'
              and {day} between try_cast(stats_min_value as int)
                  and try_cast(stats_max_value as int))
    """
    )
    return db.execute(f"""
        select sum(total_compressed_size)
        from parquet_metadata('{name}')
        where path_in_schema in {tuple(columns)} and {keep}
    """).fetchone()[0]


save("tidy.parquet", "day, comment")
save("loose.parquet", "hash(comment)")
names = ["day", "room", "school", "minutes", "comment"]
whole = size("tidy.parquet", names)
print("share of each column in the file")
for name in names:
    share = 100 * size("tidy.parquet", [name, ""]) / whole
    print(f"  {name:<11}{share:5.1f}%")

print("read to count schools on day 200")
for label in ("tidy", "loose"):
    read = size(label + ".parquet", ["day", "school"], 200)
    share = 100 * read / whole
    places = 1 if share > 1 else 2  # the rest varies by computer
    print(f"  {label:<7}{round(share, places):5}%")
```

**The comments column is 95% of the file.** If Gil asked for that one alone, "reading one column in five" would save 5%. As he asks for the day and the school mark, he reads less than 1%. The number that counts is the weight of the columns *requested*, not how many there are. Ask for the size per column before promising a saving.

**The order of the rows is worth more than 80 times.** The two files hold the same rows. In the first, day 200 is in a single block, and the other nine are skipped thanks to a note of the minimum and maximum. In the second, every block has visits from every day, and nothing can be skipped. The mechanism is in [aula:parquet].

```svg alt="Two files with ten blocks and five columns. In the file sorted by day, only one block has two coloured columns. In the shuffled file, all ten blocks have the two columns coloured" legenda="Coloured is what the query has to read. Both files hold the same rows. The wide column is the comment, which takes 95% of the space and was not asked for. Not to scale."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="104" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sorted by day</text><rect x="24" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="40" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="40" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="57" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="57" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="74" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="74" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="91" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="91" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="108" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="108" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="125" width="10" height="13" rx="2" fill="#34d399"/><rect x="37" y="125" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="125" width="10" height="13" rx="2" fill="#34d399"/><rect x="63" y="125" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="125" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="142" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="142" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="159" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="159" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="176" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="176" width="96" height="13" rx="2" fill="#2a3441"/><rect x="24" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="37" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="50" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="63" y="193" width="14" height="13" rx="2" fill="#2a3441"/><rect x="80" y="193" width="96" height="13" rx="2" fill="#2a3441"/><text x="304" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">shuffled</text><rect x="224" y="40" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="40" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="40" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="40" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="40" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="57" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="57" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="57" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="57" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="57" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="74" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="74" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="74" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="74" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="74" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="91" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="91" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="91" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="91" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="91" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="108" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="108" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="108" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="108" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="108" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="125" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="125" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="125" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="125" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="125" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="142" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="142" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="142" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="142" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="142" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="159" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="159" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="159" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="159" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="159" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="176" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="176" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="176" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="176" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="176" width="96" height="13" rx="2" fill="#2a3441"/><rect x="224" y="193" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="237" y="193" width="10" height="13" rx="2" fill="#2a3441"/><rect x="250" y="193" width="10" height="13" rx="2" fill="#fb8b8b"/><rect x="263" y="193" width="14" height="13" rx="2" fill="#2a3441"/><rect x="280" y="193" width="96" height="13" rx="2" fill="#2a3441"/><text x="104" y="234" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">reads 0.05%</text><text x="304" y="234" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">reads 4.18%</text></svg>
```

::: limite What the program does not reproduce
The comment is a random code, which hardly compresses; comments from people compress better. The file is tiny, and in a small file the minimum charge per query may matter more than the size. In Athena it is 10 MB [@athenapreco]. The program counts what *would need* to be read. What will be charged depends on the service.
:::

## An afternoon to find the part that weighs
The museum's meeting was as short as it was because Noemi brought the bill already split. You can get yours with four lists, almost always recorded already by the service you use.

1. **Size per table, with copies and old versions.** Multiply by the storage price. Look for what nobody listed: versions the format keeps so that you can go back in time, leftovers from failed loads, test copies.
2. **The month's twenty most expensive queries.** Group by the text, not by the person. A cheap query that runs ten thousand times enters the list through its total.
3. **The loads, with how often each runs and what each run costs.** Beside them, write who reads the result and how often.
4. **What left the region or the cloud.** It usually comes in another part of the invoice, under a network name.

Add each list up by table and write the four parts on one line. Five tables, the most expensive ones, are enough for the first conversation.

Fill it in with the museum, using the numbers from the lesson and the drawing:

| Dataset | Store | Transform | Read | Move | First question |
|---|---|---|---|---|---|
| visits | 240 | 0 | 12,000 | 0 | which columns are requested? |
| raw archive | 800 | 0 | 200 | 0 | for how long? |
| summary | 0 | 21,600 | 20 | 0 | who decides within minutes? |
| photos | 40 | 0 | 50 | 900 | does it need to leave here? |

The largest number in the table belongs to the summary that was created to save money. Nobody would have found it through the list of files, because it takes up almost nothing.

A word on living together. List 2 has the name of whoever ran each query. Take the text of the query and the table to the meeting, and leave the name out. The person who asks a lot may be the one who works most with data, and a ranking teaches everyone to ask less.

## The conversion costs money too, and that is worked out beforehand
Noemi's proposal takes 10,500 off a month and needs three weeks. The work and the reading for the conversion itself still have to go on the other side. Suppose 15,000 in people's work. Reading the 4 TB again costs 20, once. The return comes in $15{,}020 / 10{,}500$, or a month and a half.

Now change one thing: the table is read 30 times a month, not 600. Reading costs 600, the conversion would save 525 a month, and the return would take 29 months. **The same job is urgent in one table and waste in the next.** What decides is how many times it is read, and that is in the query log.

## A ready-made summary: count rebuilds and readings
"Break it on purpose" showed a summary that costs 21,600 to save 1,500. It is worth finding the border. A direct query costs 2.50. Rebuilding the summary costs the same 2.50, and reading it costs almost nothing. So:

| The summary is rebuilt | Times a month | Cost | Against 1,500 |
|---|---|---|---|
| every 5 minutes | 8,640 | 21,600 | loses |
| every hour | 720 | 1,800 | loses narrowly |
| 20 times a day | 600 | 1,500 | ties |
| 4 times a day | 120 | 300 | wins |
| once a day | 30 | 75 | wins |

The rule fits in one sentence: **rebuild less often than you read.** It holds when rebuilding goes through the same data as one query. If several dashboards use the same summary, add up the readings of all of them.

And the rule has a way out. Suppose each refresh reads **only what has arrived**. The museum receives 1 TB a month, an eighth of it in the requested column: 0.125 TB, or 0.63 a month, at *any* frequency. Every five minutes, the 10 MB minimum per query takes over: $8{,}640 \times 10$ MB is 0.086 TB, another 0.43. From 21,600 to about 1. The question "how often?" loses importance, and another comes in: *do we know how to separate what is new, including what arrives late?* That is the difficulty of [aula:incremental].

## Reading less may change which supplier wins
The museum pays 5 per TB read. Suppose another service charges 3,000 a month for a machine that is always on, with no charge for volume. The price is made up. The two bills are equal at 600 TB a month.

| Situation | TB read per month | By volume | By machine | Cheaper |
|---|---|---|---|---|
| today, reading everything | 2,400 | 12,000 | 3,000 | machine |
| after the conversion | 300 | 1,500 | 3,000 | volume |

Someone who compares suppliers *before* tidying the table chooses the machine. Someone who compares *afterwards* chooses volume. If the change of supplier comes first, with a one-year contract, tidying loses its financial sense: the machine is already paid for. It is the same trap of order that appears when a commitment is signed before usage is reduced, in [aula:otimizar].

The way out is to do the sum with the volume you *will* have, and to put the doubt in it. If the conversion runs three months late, the museum pays 12,000 instead of 3,000 for three months. That is 27,000 more, which the monthly difference of 1,500 takes a year and a half to give back.

## How to prove that reading fell
The bill falls from 12,000 to 4,000, not to the 1,500 promised. Did the conversion fail? The invoice cannot tell you. After the work, the museum opened an exhibition, and queries rose from 600 to 1,600 a month. Each reads 0.5 TB: $1{,}600 \times 0.5 \times 5 = 4{,}000$.

The measure that separates the two is **TB per query**. Before, 4. After, 0.5. The work delivered exactly what it promised, and the museum is using its own data more, which is good news that the invoice reports as bad.

Record three numbers before you touch anything: queries per month, volume per query and age of the data. The first measures demand. The second measures the work. The third stops the saving from coming out of quietly making the service worse. The same logic, with more causes, is in the split of a bill in [aula:finops].

## A short retention period takes time to show on the invoice
In the lesson's challenge, keeping three months instead of 24 saves 4,620 in two years. There is a formula for any period. If 1 TB arrives each month and is kept for $H$ months, the total of TB-months after $T$ months, with $T \ge H$, is

$$ A(H,T) = H\,T - \frac{H(H-1)}{2} $$

Check it with $H=3$ and $T=24$: $72 - 3 = 69$, the lesson's number.

| Period | TB-months in 2 years | Cost in 2 years | Kept from then on, every month |
|---|---|---|---|
| 24 months | 300 | 6,000 | 24 TB |
| 12 months | 222 | 4,440 | 12 TB |
| 6 months | 129 | 2,580 | 6 TB |
| 3 months | 69 | 1,380 | 3 TB |

Halving the period, from 24 to 12, saves 26% in the first two years and 50% from then on. In the first year it saves **zero**, because nothing is more than twelve months old. Someone who approves the rule in January and looks for the gain in March concludes that it did not work. Agree the date of the measurement along with the rule.

The same table explains the opposite effect. With no period at all, the monthly cost rises every month by the same amount, and the total grows with the square of time. The small spend nobody discusses today is the first step.

# linhas
## Line 2: how long does a piece of data pay for its own keep?
"Storage costs 20 per TB, every month." The line asks for a decision that almost nobody writes down: *for how many months?* Start with the sum alone, and leave the law for the next step.

Data of age $h$ have some chance of being needed this month. When they are needed, they are worth something. The product of the two is what they yield. In many records, that chance falls with age.

::: teorema The period according to the sum
Let $v(h)$ be the expected value, in a month, of having to hand 1 TB of age $h$, and suppose $v$ never rises with age. Let $g$ be the monthly price of keeping it. If the data cannot be recovered once deleted, the period that maximises the net gain is the last month in which $v(h) \ge g$.
:::

::: demonstracao
Keeping up to age $H$ yields $\sum_{h=1}^{H}(v(h)-g)$. Extending the period from $H-1$ to $H$ adds $v(H)-g$. As $v$ does not rise, these terms may start positive or not, and once they turn negative they never come back. The total is largest when you stop at the last term that is not negative.
:::

With made-up numbers: the chance that someone needs a given TB is 20% in the first month and halves every three months. When they need it, it is worth 300. The expected value is $60 \times 2^{-h/3}$, counting age from zero, and meets 20 when $2^{h/3} = 3$, at 4.8 months.

The theorem is useful for what it demands. Someone has to state the chance and the value, and someone has to accept the assumption "never rises". It fails in important cases. The record of an accident is worth nothing for eleven months and worth everything in the twelfth, when the lawsuit arrives. Data for yearly comparison become valuable again every twelve months. **If the value rises at some future moment, the theorem does not apply, and deleting by recent use is a mistake.**

## The law closes the corridor on both sides
The sum proposes a period. The rules may impose a minimum and a maximum, and the two come from different places.

**Minimum.** Brazil's internet act tells connection providers to keep connection records for **one year**, and commercial application providers to keep access records for **six months**, in confidence [@marcocivil, art. 13, 15]. Other fields have periods of their own.

**Maximum.** Brazil's data protection act ends the processing when the purpose has been achieved or the data are no longer needed [@lgpd, art. 15]. After that, personal data must be deleted, with exceptions: a legal or regulatory obligation, study by a research body, transfer to a third party within the law, and the organisation's own exclusive use, provided the data are anonymised [@lgpd, art. 16].

Put the three pieces together. If $H_c$ is the period from the sum, $H_{\min}$ the duty to keep and $H_{\max}$ the duty to delete:

$$ H = \min\{\,H_{\max},\ \max\{H_{\min},\,H_c\}\,\} $$

```svg alt="Three bands from 0 to 24 months. With no legal duty, the sum asks for 3 months and 3 is adopted. With a duty to keep for 6 months, the sum asks for 3 and the period rises to 6. When the purpose ends in month 8, the sum asks for 14 and the period falls to 8" legenda="The green band is what the rules allow. The circle is what cost asks for. The white mark is the decision: the green point nearest the circle. The periods in the example are made up."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="20" y="34" font-size="15" text-anchor="start" fill="#e6edf3">no legal duty</text><rect x="40" y="44" width="312" height="20" rx="4" fill="#2a3441"/><rect x="40" y="44" width="312" height="20" rx="4" fill="#1f6b52"/><circle cx="79" cy="54" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M79 40V68" stroke="#e6edf3" stroke-width="4"/><text x="20" y="96" font-size="15" text-anchor="start" fill="#e6edf3">duty to keep 6 months</text><rect x="40" y="106" width="312" height="20" rx="4" fill="#2a3441"/><rect x="118" y="106" width="234" height="20" rx="4" fill="#1f6b52"/><circle cx="79" cy="116" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M118 102V130" stroke="#e6edf3" stroke-width="4"/><text x="20" y="158" font-size="15" text-anchor="start" fill="#e6edf3">delete when purpose ends</text><rect x="40" y="168" width="312" height="20" rx="4" fill="#2a3441"/><rect x="40" y="168" width="104" height="20" rx="4" fill="#1f6b52"/><circle cx="222" cy="178" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M144 164V192" stroke="#e6edf3" stroke-width="4"/><text x="40" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="118" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="196" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="274" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><text x="352" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="196" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">months kept</text><circle cx="60" cy="260" r="6" fill="none" stroke="#facc15" stroke-width="3"/><text x="74" y="265" font-size="15" text-anchor="start" fill="#facc15">the sum's answer</text><path d="M222 250v20" stroke="#e6edf3" stroke-width="4"/><text x="234" y="265" font-size="15" text-anchor="start" fill="#e6edf3">the one to adopt</text></svg>
```

The formula has a political reading. **Cost decides only inside the corridor.** "It is cheap to keep" does not stretch the maximum, and "it is dear to keep" does not shrink the minimum. If the minimum passes the maximum, the formula does not settle it: there is a conflict of rules, and it goes to the lawyers.

Two confusions come up a lot. The first: the data protection act does not carry a table of months. It carries a criterion, and it is the organisation that justifies the period. The second: it deals with **personal** data. The temperature of the museum's gallery has no maximum period under it. The record of who visited, with a name, does.

We read both acts in the text published by the Chamber of Deputies, on 28 December 2026. Check the wording in force and the period for your field with a qualified person; other countries have their own rules. This is not legal advice.

## Line 3: how often to refresh
"There are 600 queries a month." Will they be answered with data from what time? Someone who asks for "always up to date" is choosing an interval without saying the price. The sum exists, and has the same shape as a classic stock problem: buy a lot at a time, or a little all the time.

::: teorema The refresh interval
Each refresh costs $c$. Data of age $u$ cause a loss of $a\,u$ per hour, because decisions are taken with them. Refreshing every $T$ hours, the cost per hour is $c/T + aT/2$. The best interval is
$$ T^\ast = \sqrt{\frac{2c}{a}} $$
and getting the interval wrong by a factor $k$ multiplies the cost by $\frac{1}{2}\left(k + \frac{1}{k}\right)$.
:::

::: demonstracao
In a cycle of $T$ hours, $c$ is paid once. Age goes from 0 to $T$, and the cycle's loss is $\int_0^T a\,u\,du = aT^2/2$. Divide the total by $T$.
The function $c/T + aT/2$ has derivative $-c/T^2 + a/2$, zero at $T^\ast$, and second derivative $2c/T^3 > 0$: it is a minimum.
At the optimum, both terms equal $\sqrt{ac/2}$, and the total is $\sqrt{2ac}$. With $T = kT^\ast$, the first term is divided by $k$ and the second multiplied by $k$. The total is $\sqrt{ac/2}\,(1/k + k)$. Divide by $\sqrt{2ac}$.
:::

Yibei Ling and Jie Mi studied the same balance under more general assumptions. They proved that the best interval exists and is unique when news arrives at random and the loss grows with age [@ling2004].

```svg alt="A valley-shaped curve of cost against the interval between refreshes. The bottom is at the best interval. At half or twice the interval, cost rises 25%. At a quarter or four times, it more than doubles" legenda="Walk from the middle outwards. The bottom is wide: being out by a factor of two costs 25%. Being out by eight, like someone who picks minutes instead of hours, costs four times as much."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M46 206H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="211" font-size="15" text-anchor="end" fill="#a9b7c6">1×</text><path d="M46 154H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="159" font-size="15" text-anchor="end" fill="#a9b7c6">2×</text><path d="M46 102H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="107" font-size="15" text-anchor="end" fill="#a9b7c6">3×</text><path d="M84.5 79.2L89.8 93.4L95.0 106.3L100.2 118.1L105.5 128.9L110.8 138.6L116.0 147.5L121.2 155.5L126.5 162.8L131.8 169.4L137.0 175.3L142.2 180.5L147.5 185.2L152.8 189.4L158.0 193.0L163.2 196.1L168.5 198.8L173.8 201.0L179.0 202.8L184.2 204.2L189.5 205.2L194.8 205.8L200.0 206.0L205.2 205.8L210.5 205.2L215.8 204.2L221.0 202.8L226.2 201.0L231.5 198.8L236.8 196.1L242.0 193.0L247.2 189.4L252.5 185.2L257.8 180.5L263.0 175.3L268.2 169.4L273.5 162.8L278.8 155.5L284.0 147.5L289.2 138.6L294.5 128.9L299.8 118.1L305.0 106.3L310.2 93.4L315.5 79.2" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="158" cy="193" r="7" fill="#facc15"/><circle cx="200" cy="206" r="7" fill="#34d399"/><circle cx="242" cy="193" r="7" fill="#facc15"/><text x="200" y="190" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">best</text><text x="128" y="203" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">+25%</text><text x="272" y="203" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">+25%</text><text x="116" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">¼</text><text x="158" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">½</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="242" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="284" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="84" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b">too often</text><text x="316" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b">stale data</text><text x="204" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">interval, as a multiple of the best</text></svg>
```

The wide bottom is good news: nobody needs to know $a$ precisely. Getting the interval wrong by a factor of two costs 25%.

The formula becomes more useful **run backwards**. Anyone who chooses an interval reveals how much they think delay costs: $a = 2c/T^2$. The museum's summary cost 2.50 per refresh.

| Request | Interval | Loss it assumes, per hour of age | Total cost per hour |
|---|---|---|---|
| "always up to date" | 5 minutes | 720 | 60.00 |
| every hour | 1 hour | 5 | 5.00 |
| "yesterday's number will do" | 24 hours | 0.009 | 0.21 |

Take the third column to the meeting. "This dashboard every five minutes is only justified if data an hour old make us lose 720 an hour. Do they?" Gil laughs, and the conversation is over. In a centre that dispatches ambulances, the answer may be yes, and the expense is defended.

## Refreshing more what changes more: the theorem against intuition
With several tables and a budget of refreshes, instinct says share them in proportion to change. The one that changes nine times more gets nine times more. Junghoo Cho and Hector Garcia-Molina proved that this rule is **always worse than, or equal to,** treating them all alike, when the goal is to have the largest fraction of copies up to date [@cho2000, p. 11].

Work it through with two tables. The first changes, on average, 9 times a day, at random; the second, once. There are two refreshes a day to share. If a table changes $\lambda$ times a day and is refreshed $f$ times, the fraction of time in which the copy is up to date is $\frac{f}{\lambda}\left(1-e^{-\lambda/f}\right)$.

| Sharing | Up to date, the busy one | Up to date, the quiet one | Average |
|---|---|---|---|
| in proportion: 1.8 and 0.2 | 20% | 20% | 20% |
| equal: 1 and 1 | 11% | 63% | 37% |
| the best: 0.24 and 1.76 | 3% | 76% | 39% |

The best sharing almost gives up on the busy table. The reason: refreshing it buys a few minutes of an up-to-date copy, because it changes again soon afterwards. The same refresh on the other pays off all day.

The result depends on what was measured. It counts tables up to date, all with the same weight. If the busy one belongs to an emergency department, the weight changes and so does the answer. It also assumes that a copy one minute late is as bad as one a day late. **The theorem does not tell you to abandon what changes a lot. It obliges you to say why it deserves the spend**, since "it changes a lot" is not a reason.

## Lines 1 and 5: what two copies protect
"Kept in three copies." Amaro proposes deleting two, and the lesson agrees. It is worth knowing what is lost, because the word *copy* covers three things.

| Copy | Protects from | Does not protect from |
|---|---|---|
| repetition made by the service itself | a disk that breaks | someone ordering a deletion |
| a backup, separate and dated | human error, a faulty program, an attack | anything, if it has never been restored in a test |
| a duplicate made by a team | lack of trust in the official table | versions that drift apart |

The museum's three were of the third kind. A duplicate is not security: if a faulty program deletes or alters the original and the copies are rebuilt from it, the error travels along.

The arithmetic of independence shows the difference. Suppose each copy has a 1% chance of being lost in a year. If the losses are **independent**, the chance of losing all three is one in a million. If a single cause deletes them all, such as a command with permission over the three, the chance of losing everything is the chance *of that cause*, and the third copy added nothing. Money buys protection when it buys **independence**: another account, another permission, another date.

In Brazil there is a measure of how neglected this part is. The country's federal audit court asked federal public organisations about their backups, and 410 answered, between 2020 and 2021. Almost all of them copied their main database regularly: 99.2% of those that handle databases. But **74.6% had no approved policy** and **52.7% never tested restoring** [@tcubackup2021]. The answers are declared by the organisations themselves, with evidence sent in.

For whoever pays the bill, the second number is harsh. Half of them spend on copies that may not work. A copy that has never been restored has a known cost and an unknown protection. If storage has to be cut, start by asking which copy has been restored this year.

Before deleting the two copies, then, Amaro has a question for the teams that created them: "what was missing from the official one?". The answer is usually a field, a delay or a fear. Unless that is mended, the duplicates are back within a month.

## Line 6: which summaries to keep, if they do not all fit
Noemi can create a summary by day, one by school, one by gallery, and combinations of them. Each speeds up some questions and costs money to maintain. Choosing the best set of $k$ summaries is an NP-complete problem: no fast method is known that guarantees the best answer in every case [@harinarayan1996].

There is an honest rule that is quick to apply: choose the summary that helps most, then the one that helps most *given the first*, and so on. Harinarayan, Rajaraman and Ullman proved that it always obtains at least 63% of the benefit of the best set [@harinarayan1996, p. 214].

::: demonstracao Where the 63% comes from
Let $B$ be the benefit of the best set of $k$ summaries. Suppose you have already chosen some and have benefit $G$. If you added all $k$ from the ideal set, you would reach at least $B$. A new summary helps less, or the same, when others already exist. So the sum of what each of the $k$ would bring on its own, now, is at least $B-G$, and one of them brings at least $(B-G)/k$. The rule picks whatever brings most, so the distance to $B$ shrinks by a factor of at most $1-1/k$ at each step.
After $k$ steps, the distance is at most $B(1-1/k)^k$. That power is always smaller than $1/e \approx 0.37$. What is left is a benefit of at least $0.63\,B$.
:::

The assumption that carries the proof is "a new summary helps less when others already exist". It holds for the benefit. It stops holding if two summaries are only useful together. And the article's sum measures benefit in rows spared, without the cost of keeping each summary up to date. Add that cost before choosing: a summary that helps a lot and has to be rebuilt every hour may lose to a modest one rebuilt once a day.

One measurement suggests not going far. In the Redshift fleet, about 80% of the tables created from queries served **one** query only [@vanrenen2024, p. 3696]. The shared summary, which is where the gain is, is the exception.

## Line 6 again: how far compression can go
"In real life, measure", says the comment on line 6. Before measuring, you can know how far a column *could* shrink. Claude Shannon answered in 1948: a source has an amount of information per symbol, its **entropy**, and no lossless code uses, on average, less than that [@shannon1948, p. 16].

For a column in which each value $i$ appears with frequency $p_i$, at random:

$$ H = -\sum_i p_i \log_2 p_i \quad \text{bits per row} $$

Compare it with the program's file, of 100,000 rows. The floor was worked out with the formula, and the size was read from the file.

| Column | Floor | In the file | What explains the difference |
|---|---|---|---|
| school: yes in 20% | 9.0 KB | 12.8 KB | a whole bit per row, when 0.72 would be the floor |
| room: 5 equal values | 29.0 KB | 38.7 KB | three bits per row, against 2.32 |
| minutes: 176 values | 93.2 KB | 108.0 KB | eight bits per row, against 7.46 |
| comment: 128 random bits | 1,600 KB | 3,209 KB | kept as a text of 32 letters |

The first three are close to the floor. Changing the compression method would earn little on them. The fourth uses twice what it needs, and not through any fault of the compressor: the 128-bit code was written as **text**. Keeping it in the right type would cut close to half of the whole file. **Before changing the compressor, look at the type of the heaviest column.** Identifiers kept as text are the most common find in this exercise.

The formula assumes independent rows. Real data have order and repetition, and so can fall below this floor. The day column shows the effect: in order it takes 3.1 KB; shuffled, 128 KB, more than forty times that, with the same values. Sorting helps twice: it skips blocks and compresses better.

## Reading fewer rows: the approximate answer
Every way out so far gives back the exact number. There is another: read a sample. Gil wants to know what share of the visits comes from schools. Does he need to read them all?

If the true share is $p$ and $n$ visits are drawn at random, the error in 19 out of 20 draws stays below $1.96\sqrt{p(1-p)/n}$. With $p$ near 20%:

| Visits drawn | Error, up or down |
|---|---|
| 1,000 | 2.5 points |
| 10,000 | 0.8 of a point |
| 1,000,000 | 0.08 of a point |

The size of the table does not enter the formula. Ten thousand rows give the same precision in a table of a million and in one of a trillion. The bigger the data, the larger the fraction you can leave unread.

So why does almost nobody use it? Three Microsoft researchers asked that in 2017, after decades of papers on the subject. Their answer: you cannot have at the same time any query, a large saving and an acceptable guarantee of error. They suggest, among other paths, handing control of the precision to whoever is asking [@chaudhuri2017]. The failures are concrete. A sample loses what is rare, such as the only visit from a small school. It does not find maximums or duplicates. Joining two samples of different tables finds almost no pairs. And a badly made draw, which takes the first files, takes the first week.

There is also a detail about charging. Drawing *rows* after going through the whole table saves nothing in a service that charges for what it goes through. You have to draw **blocks** or files, and neighbouring blocks look alike, which makes the error larger than the formula says.

A safe use to start with: exploration. While the question is still being designed, run it on a stored sample, with the proportion written in its name. The final version runs once on the whole data. A good part of the volume gone through by analysts comes from the twenty versions that did not work out.

## Line 4: putting similar questions together
If two questions go through the same table, answering them in one pass costs half. The obstacle is seldom technical. It is teams that do not know about each other. Microsoft's system for reusing computations was born from that observation: ideally people would split their programs into shared parts, but they are spread across teams, roles and places [@jindal2018, p. 2].

Rebeca Schroeder's PhD thesis, at UFPR in Brazil, attacks the same problem from the storage side: it observes which data tend to be requested together and places them close by, to avoid messages between servers [@schroeder2014]. The two ideas say the same thing. **The best format is not in the data. It is in the questions they receive.** A table organised for the questions of 2022 may be expensive today without a single row having changed.

# quebre
## The space agency that forgot the moving part
In 2020, NASA's internal audit office examined the plan to take a huge archive of Earth observations to the cloud. The archive is public: anyone can download from it. In the agency's own centres, one more download cost nothing beyond keeping the house running. In the cloud, the agency would pay **every time** someone took data out [@nasaoig2020, p. 15].

The report's numbers give the scale. The team in charge expected to spend 21.6 million dollars on cloud in 2024 and 29.1 million in 2025, *added* to the 90-odd million for the centres that would stay open [@nasaoig2020, p. 14]. Outbound data for a single mission could cost about 6 million a year, and for the whole archive, up to 9 million [@nasaoig2020, p. 16]. The cost models had been made before there was any operation to measure.

The point worth the lesson is in the planned response. To contain the cost, the team meant to watch the downloads and **limit access**, with the possibility of switching the exit off until the following month when the ceiling was reached. The audit pointed to the risk: scientific data would become unavailable to those who depend on them [@nasaoig2020, p. 15].

It is the museum's third choice, "limit queries to half", on the scale of a planet. The part forgotten in the design becomes rationing in operation, and those who pay are those who were not in the room. The team also planned to teach people to process the data inside the cloud, without downloading them, which attacks the cause.

What the report does not tell us: how much the outbound data really cost. It dates from March 2020 and speaks of projections. Take the case as proof that the part was underestimated in the plan, not that the plan failed.

The moving part also depends on public rules. In the European Union, from 12 January 2027, a supplier may not charge a fee to a customer who is switching clouds, according to the German network agency's glossary [@bnetza]. That applies to *switching*, not to everyday downloads. The detail of each path is [aula:egresscusto].

## The clean-up that took 34 million files
In December 2021, Kyoto University told the users of its supercomputer that a problem in the backup program had deleted about 77 TB, in 34 million files, belonging to 14 research groups. The data of four groups could not be restored [@kyoto2021].

The notice has a detail that hurts. The files affected were those that had not been updated **for more than ten days**. The criterion "untouched for a while" describes rubbish and finished work equally well. A completed research result no longer changes, and it is precisely what you want to keep.

Do the sum that never appears in the request for a clean-up. At the museum's price, 77 TB cost 1,540 a month. Redoing the work of four research groups costs months of people and machines, when it is possible at all. The saving from a clean-up has a known ceiling. The loss from a wrong one does not.

Three locks follow, and none is expensive:

- **quarantine before deletion**: move it, remove access, wait for a full business cycle, including the close of the year;
- **a list before a command**: the program shows what it would delete, a person reads a sample, and only then does it run;
- **a limit on the damage**: if today's list is ten times longer than last week's, the program stops and calls someone.

## The papers nobody consulted
The third case is not about technology. The British government destroyed the landing records of people who had arrived from the colonies decades earlier. When those people's situation began to be questioned, there was no proof that they were there legally. A historical report published by the government itself records the defence given in 2010: the papers were not used as reliable evidence, and utility bills and personal documents served instead. The report observes that the defence only showed something else: the department **kept no record of its own** of who had the right to live in the country [@windrush2024].

Read the defence as someone who manages data. "We don't use it for that" was true for those who worked in the department. For the person recorded, that paper was the only thing linking their name to a date. The use that was measured was the institution's. The value was on the other side of the counter.

The question missing from almost every disposal rule is this: **who is the person described in this record, and what would they need if they had to prove something?** It cuts both ways. The same person may need the data to exist or may need them to *stop* existing. Data protection law takes care of the second half. The first depends on someone remembering.

## Keeping the summary and throwing away the original
A tempting cut: keep the total per day and delete the record of each visit. Volume falls hundreds of times. The price is invisible on the day it is paid.

The museum kept the average minutes per visit for each day. On Saturday, 900 people stayed 40 minutes on average. On Tuesday, 100 people stayed 90. The average of the two days, made from the summaries, is 65. The true average is $(900\times40 + 100\times90)/1{,}000 = 45$. Whoever deleted the original without keeping the **count** lost the right answer for ever.

The rule that avoids this is to keep, in the summary, pieces that can be added: count and sum, instead of the average. Minimum and maximum can be combined too. The median and "different people" cannot: no plain daily summary gives back how many distinct people came in the month. Before deleting the original, write down five questions someone has already asked and try to answer them with the summary alone.

And there is the question nobody has asked yet. The summary by day cannot answer "by gallery". The original could. That is the value of keeping raw data, and the only honest defence of an archive nobody reads. It has one limit, which is the person recorded in it.

## Deleting one person costs more than deleting a year
Disposing by age is cheap when the table is divided by date: the whole piece is thrown out. Deleting **one person** is the opposite. They are scattered.

A frequent visitor has 40 visits in 40 files of 256 MB. A file stored by columns cannot be edited in the middle. To remove 40 rows, about 4 KB, close to 10 GB must be rewritten: more than two million times what you wanted to delete. The numbers are made up, and the disproportion is real. Researchers who build databases describe deletion as a second-class citizen: many systems note the deletion and leave the old data on the disk, without promising when they will go [@sarkar2020].

This sets a double trap. The person who asks is told "deleted", and the data live on in old versions and in backups. The person who pays discovers that every request triggers a rewrite.

Two design choices relieve both ends:

- **separate the identity from the event.** Name, phone number and document go in a small table, with a code. The visits keep the code. Deleting the person is deleting one row of the small table. If the code still allows someone to reach them by another route, the data are still personal;
- **gather the requests.** Rewriting once a week, with all the requests, costs at most one pass through the table. It is the deadline for answering the person that rules the interval, and it comes from the law, not from cost.

Ask the data protection officer what counts as deleted in the backups. It is a legal question with technical consequences, and better settled before the first request.

## Lowering the reading and raising the rest
Every remedy for reading pushes cost to another part. A summary reduces reading and increases transforming. Converting to columns reduces reading and charges for the conversion, and each load then spends more on organising the file. Putting the rows in order reduces reading and demands sorting. Taking a copy close to the readers reduces moving and increases storage.

In the Redshift fleet, reading accounted for 29% of the run time. Loading files took 38%, and creating tables from queries, 16% [@vanrenen2024, p. 3696]. Part of those loads exists so that reading can be cheap. A report that shows only the fall in reading tells half the story. **Measure the four parts before and after, on the same sheet.**

The extreme case is that of small files. Someone who cuts the table into too many pieces, in order to read less, creates thousands of tiny files. The reading goes through little data, and the service spends its time opening files. The right size for a piece is [aula:particao].

## When reading less lowers no bill at all
The team cuts half the reading and the invoice stays the same. It happened because the service charges by the machine hour, and the machine is still on all day to serve the other half. The saving turned into slack. It only becomes money in two cases: the machine shrinks or switches off, or the slack takes on work that is paid for elsewhere today.

If there is also a contract with a minimum amount, the invoice does not change even if you switch off, until the contract ends. That is the subject of [aula:compromisso]. Before promising Selma a saving, Noemi needs to know which clock the museum pays by and whether a floor has been signed.

## Brakes that teach people to go round them
Automatic limits look fair. The focus group study recorded the opposite: technical measures to reduce data were often counterproductive, and people found workarounds [@mckellar2024]. In data work, the familiar version is the spreadsheet. Limit the queries and someone exports the whole table on Monday, "so as not to use up the quota", and works all week on a copy with no owner, no end date and personal data in it.

A cost brake works when it warns **beforehand** and offers a way out: "this query will go through 4 TB and cost 20; with the schools column, 0.20". The person chooses. Cost enters the decision at the only moment when they can still change it. Setting that limit automatically is [aula:operarcusto] and [aula:custocodigo].

## Who loses
**Whoever asks outside the routine.** Summaries and chosen columns speed up the known questions. The new question, from the new person, stays expensive, and is the first to be refused in a tight month.

**Whoever is in the record.** Keeping too much exposes the person to leaks and to uses they did not accept. Deleting without listening may take away their proof. In both cases, they were not at the meeting.

**Whoever maintains what was optimised.** Every summary, sort order and partition is one more piece that breaks at three in the morning. The saving appears in one team's report, and the night duty in another team's diary.

## What the evidence supports
| Claim | What there is | Confidence |
|---|---|---|
| much stored data is never touched | measurement at one company, 2008 | high that it exists, low for its size today |
| queries repeat a great deal | measurement across a fleet, told by the seller | high for those customers |
| transforming can cost more than reading | the same measurement | medium; it varies a lot by house |
| refreshing in proportion to change is worse than equally | proof, under strong assumptions | high within them |
| choosing summaries one by one guarantees 63% of the benefit | proof | high, not counting maintenance |
| a retention policy lowers the total cost | we found no study with a comparison in this search | no measurement; only the sum |

# agora
## One row per table, for Monday
Choose the five most expensive tables and fill this in with whoever looks after each one. The example is the museum's.

| Field | Visits | Who knows |
|---|---|---|
| part that weighs most | reading, 98% | query log |
| complete readings per month | 600, against 4 at break-even | query log |
| columns requested by the ten most expensive queries | day, school | text of the queries |
| weight of those columns in the file | to be measured | the file's own notes |
| delay the decision accepts | one day | whoever decides with the number |
| interval today | at once | whoever maintains the load |
| any personal data? | yes, a name in group visits | data protection officer |
| minimum period and where it comes from | to be confirmed | legal |
| maximum period and where it comes from | end of the purpose | data protection officer |
| can it be rebuilt if deleted? | no: it is the original | data team |
| next action, owner and date | convert, Noemi, the 20th | the meeting |

The last row but one separates two worlds. **What can be rebuilt may be deleted boldly; what is original, with ceremony.** Summaries, copies and test tables can be rebuilt. Records of what happened cannot.

**When not to use it.** If the whole data bill costs less than a day's work a month, set a spending alert and move on. If there is an investigation, a lawsuit or a request from a person about their own data, stop any disposal and call the lawyers.

## Eight questions before deleting
1. Is it the original, or can it be rebuilt? Has anyone really rebuilt it?
2. What decision or outside document depends on this? Look in annual reports and contracts too.
3. Is there a rule that obliges you to keep it? Until when, and counted from what date?
4. Is there an identified person in here? Does the purpose still exist?
5. Is any lawsuit, audit or dispute open?
6. Who is described by these data, and what would they need if they had to prove something?
7. How long is a full business cycle? Does the quarantine last longer than that?
8. Who signs, and where is it recorded what was deleted?

The eighth looks like bureaucracy and protects whoever deletes. The record keeps the description, the rule and the date, not the content.

## A retention rule that fits on a card
A disposal rule usually has forty pages and no readers. This one has nine lines, and each answers a quarrel that has already happened. The example is the museum's, with made-up periods.

| Line | Text |
|---|---|
| what it is | record of a school group visit |
| what it is for | planning staff and answering the education authority |
| original or rebuilt | original |
| personal data | name and phone number of whoever booked |
| with the name, until | 6 months after the visit |
| without the name, until | 5 years, with school, day and number of people |
| suspends the period | a lawsuit, an audit or a request from the person |
| before deleting | 60 days with no access, with notice to the area |
| who signs | head of education |

The trick is in lines five and six. The data split into two parts with different destinies. The part that identifies someone leaves early. The part that serves planning stays. The cost hardly changes, because a name and a phone number take little space. The risk falls a lot. Splitting like this calls for care: school, day and number may point to one person in a small town. The data protection officer decides whether what is left still identifies anyone.

Line seven is the one most often missing from existing rules. An automatic period that does not know how to stop deletes evidence in the middle of a lawsuit.

## The meeting in which delay gets a price
An invented dialogue, in a fictional urgent care centre.

**Lívia, data:** "The bed dashboard refreshes every two minutes and costs 9,000 a month. Every hour, it would cost 300."
**Osvaldo, on duty:** "Every hour, I send an ambulance to a place with no bed."
**Lívia:** "And at night?"
**Osvaldo:** "At night little changes. Every fifteen minutes, I can work with that."
**Lívia:** "From 11 pm to 6 am, then, fifteen minutes. And last month's history, on the same screen?"
**Osvaldo:** "I look at that on Mondays."
**Lívia:** "That one leaves the live dashboard and becomes a daily table. It is the one that reads almost everything."

Two minutes stayed where they save someone. The cost fell because of what was hanging on to them. The question that opened the door was *when*, not *whether*.

## Exercises, from basic to qualifying
::: exercicio 1. Where to start?
The museum's prices: storing 1 TB costs 20 a month, reading 1 TB costs 5. Table A has 10 TB and is read in full once a month. Table B has 0.5 TB and is read in full 200 times a month. Work out the two parts for each and state the first question to ask.
:::
::: solucao
A: storage 200, reading 50. It is below the break-even of four readings a month. The question is the period.
B: storage 10, reading 500. The question is what each reading needs to go through.
The smaller of the two in size costs twice the other. A list sorted by size would put B at the bottom.
:::

::: exercicio 2. The summary and its readers
A direct query costs 0.80. Rebuilding the summary costs 3.20, because it joins four tables. Reading it costs 0.01. It is read 900 times a month, in place of direct queries. How many times a month can it be rebuilt without losing money?
:::
::: solucao
Each reading saves $0.80 - 0.01 = 0.79$. The month's gain is $900 \times 0.79 = 711$. Divided by 3.20, that is 222 times, or about seven a day.
Here the rule "rebuild less often than you read" would be far too loose, because rebuilding costs four times a query. The general form: rebuilds times the cost of rebuilding must stay below readings times what each one saves.
:::

::: exercicio 3. The hidden price of delay
A refresh costs 4, and the team does it every 30 minutes. What loss per hour of age does that choice assume? If the real loss is 2, what is the best interval, and how much extra is spent today?
:::
::: solucao
$a = 2c/T^2 = 8/0.25 = 32$ per hour of age.
With $a = 2$: $T^\ast = \sqrt{8/2} = 2$ hours. The current interval is a quarter of the best one.
The cost at the best is $\sqrt{2ac} = 4$ per hour. Today: $4/0.5 + 2\times0.5/2 = 8.5$. The ratio is 2.125, the same as $(4 + 1/4)/2$.
:::

::: exercicio 4. Prove it
A table receives the same amount of data every month, with no disposal period. Show that the accumulated storage cost grows with the square of the number of months, and that, with a period $H$, it grows in a straight line after month $H$. Say in which month the period starts to save.
:::
::: solucao
With no period, in month $m$ there are $m$ units. The sum up to $T$ is $T(T+1)/2$, which grows like $T^2/2$.
With a period, there are $\min(m,H)$ units. The sum up to $T \ge H$ is $\frac{H(H+1)}{2} + H(T-H) = HT - \frac{H(H-1)}{2}$, a straight line in $T$ with slope $H$.
The difference is $\sum_{m=H+1}^{T}(m-H)$, zero up to month $H$ and positive from month $H+1$. The saving is born after the period, and grows like the square of the time beyond it.
:::

::: exercicio 5. Qualifying exam: the Jacarandá bus company
The data are fictional and contradict each other on purpose. The data bill is 48,000 a month: storage 6, transforming 27, reading 12, moving 3, in thousands. The board asks for a 30% cut, 14,400, in 60 days. The supplier of the cost tool shows that 70% of the stored volume has not been accessed in 90 days and recommends deleting it. The position of the buses, sent every second, is loaded every five minutes, day and night; the control room works from 6 am to 10 pm. The analysis team measured that 45% of the queries repeat another one. The travel card has recorded person, route and time since 2019, with no period. There is a lawsuit about an accident 14 months ago. Write the recommendation on one page.
:::
::: solucao
**What the numbers say.** Transforming is 56% of the bill, and storage 12.5%. Deleting 70% of the volume would save at most 4,200, if all volume costs the same. The supplier's recommendation does not reach a third of the target and is the only irreversible one.

**With no loss to anyone.** Stopping the load from 10 pm to 6 am cuts a third of the runs: 9,000. It is the first action, and it fits in a week. Someone has to confirm whether the garage uses the positions at night, and the first load of the morning will have to fetch the whole night, which gives back part of the gain.

**With work.** The repetitions give a ceiling of 45% of reading, 5,400. As each load writes to the table and invalidates the ready answers, count on half or less: 2,700. The two together come to 11,700, 24% of the bill. **The target is not met in 60 days without deleting.**

**What cannot be deleted now.** Everything related to the accident, until the lawyers release it in writing. That includes positions and, perhaps, the card.

**What should not be kept like this.** Person, route and time since 2019 draw somebody's life. The problem would exist even if it were free. The path goes through the data protection officer: define the purpose, separate what is useful without identifying the person, respect the lawsuit and give the rest a period. Do not promise this gain as a 60-day saving.

**Defensible answer A.** Deliver 24% on time, say that the difference depends on the lawyers, and set a new measurement in 90 days.

**Defensible answer B.** Replace the full load with one that reads only what is new. If it cuts 60% of the cost of transforming, that is 16,200, and the target is met without deleting anything. The risk lies in the schedule and in late data arriving out of order; it needs the night stop as a reserve.

| Criterion | Points |
|---|---|
| starts from the four parts, not from volume | 2 |
| notices that the supplier's recommendation is small and irreversible | 1 |
| treats 45% as a ceiling, and explains why | 2 |
| preserves what the lawsuit may demand | 2 |
| separates the card problem from the cost problem | 2 |
| says the target is not met, or shows how it is met and at what risk | 1 |

Marks are lost by adding up all the ceilings and delivering 30%. An answer with another conclusion can earn full marks.
:::

## A research project that fits in a semester
**Question.** How much of the repetition of queries becomes a real saving, once you take off the writes that invalidate the answer?

**Data.** The public sample from the Redshift fleet: metadata of queries from 200 clusters of each type over three months, with the tables each one read and wrote. It does not carry the text of the queries, but a mark of similarity. The page warns that the mark **overestimates** repetition and that the sample does not represent the fleet [@redset].

**Method.** For each cluster, go through the queries in order of time. Store the answer for each mark and discard it when a table it read is written to. Count the hits. Then allow delay: the answer holds for 5, 60 and 1,440 minutes even if the table changes. Compare the run time saved in each case.

**What you expect to learn.** The curve of the saving against the delay accepted. If almost all of the rise comes within an hour, the conversation about delay is worth more than any building work on the format.

**Threats to validity.** The sample does not authorise sentences about "customers". Use the mark as a ceiling and check it against the field that says whether the answer came ready. The same query with a date function gives a different answer. Run time is not money in every contract. And repetition by automatic programs weighs more than repetition by people: separate the two, if the data allow.

**Ethics.** Do not try to find out who the companies are.

# lembrar
## The debate: keep everything, or keep the minimum?
::: debate In favour of keeping
Nobody knows what question they will ask three years from now. Storage costs little per month, and remaking the past is impossible. Many machine learning models live on history that someone kept without knowing what for.
:::

::: debate In favour of the minimum
The price of the disk is the smallest part. Data that are kept have to be protected, explained, migrated and handed over when a person or a court asks. "It may be useful one day" is not a purpose, and Brazilian law asks for one [@lgpd, art. 15]. The larger the heap, the harder it is to find what matters.
:::

This lesson's position: the two sides are talking about different data. A record of what happened in the world, with no identified person, deserves the benefit of the doubt. A record of people needs a reason and a period from the first day. And data that can be rebuilt deserve no debate at all: keep the recipe and throw out the dish.

## What is not yet known
::: aberto Does a retention policy really lower the total cost?
**Why it is open.** The storage sum is known. In this search we found no study that adds to it the work of classifying, the exceptions and the mistakes.
**How to investigate.** In an organisation with many areas, draw lots for the order in which they enter the policy and follow the four parts, the hours spent and the requests for recovery for two years.
**Threat.** Areas waiting their turn may start cleaning up early.
**What would change the conclusion.** If the hours of classifying exceed the saving, the period is justified by the person protected, not by the money. The argument to use changes with it.
:::

::: aberto How much delay do decisions accept?
**Why it is open.** The model of the best interval asks for the loss per hour of age [@ling2004], and almost nobody has measured it outside machine systems.
**How to investigate.** Delay dashboards for periods drawn by lot, with consent and away from areas of risk, and compare the decisions taken.
**Threat.** People who know about the delay make up for it by ringing someone.
**What would change the conclusion.** If a day's delay changes no decision on most dashboards, "real time" becomes an exception that has to be justified.
:::

::: aberto Are the repetitions waste, or a way of working?
**Why it is open.** The measurement counts identical queries [@vanrenen2024] and does not ask why they are repeated.
**How to investigate.** Join the query log with interviews with those who open the dashboards.
**Threat.** People who know they are being watched open fewer dashboards.
**What would change the conclusion.** If most of it comes from programs, you mend the schedule. If it comes from people checking the same number, the problem is trust, and no summary solves it.
:::

## Four ideas to take away
**Split before you give an opinion.** Storing, transforming, reading and moving have different causes. The remedy for one part usually raises another.

**Divide the prices and find your break-even.** At the museum, one complete reading a week equals the storage. In your service the number is another, and the sum takes a minute.

**Put a price on delay.** Anyone who asks for "at once" is saying what delay costs. Show the figure and ask whether it is true.

**Measured use is not value.** Data standing still may be rubbish, finished work or somebody's only proof. Before deleting what cannot be rebuilt, ask who it describes.
