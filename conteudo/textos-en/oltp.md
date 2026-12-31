# ideia
## A workload is a distribution of accesses, not a list of screens
A **workload** is the set of operations that reach a database over a period. When you choose a layout, an index or a machine, the name of the screen that caused the operation helps little. What decides is how much each operation touches, how many times it arrives and who is waiting for it.

::: definicao Profile of an operation
For an operation $o$, write down five numbers:
- $\lambda_o$, how many times a second it arrives;
- $n_o$, how many rows it touches, counting those read and thrown away;
- $k_o$, how many columns it uses, out of a total of $k$;
- $g_o$, how many rows it writes;
- $d_o$, the deadline within which the answer is still useful.

The **workload profile** is the list of these numbers for every operation.
:::

With this definition, OLTP (online transaction processing) and OLAP (online analytical processing) stop being labels and become regions. In the first, $\lambda$ is high, $n$ is small, $k_o$ stays close to $k$, there are writes and $d$ is short. In the second, $\lambda$ is low, $n$ is large, $k_o$ is a fraction of $k$ and writes arrive in blocks.

Between the two lies a continuum. A statement with 300 rows, a picking queue for orders and a dashboard that refreshes every minute sit in the middle. The border is not a law of nature. It is a choice you make after looking at the profile.

## The 1997 definition already had six criteria, and only one was about size
The most cited contrast is in the overview by Chaudhuri and Dayal. On the operational side, they describe structured, repetitive tasks made of short, atomic, isolated transactions that read or change a few tens of records, nearly always through the primary key. What gets measured there is transaction throughput. On the analytical side, they speak of complex queries, mostly made up on the spot, that can access millions of records with many scans, joins and aggregations [@chaudhuri1997, p. 517].

The authors give three reasons for keeping the databases apart, and they are not of the same kind:
1. **Performance.** Running analytical queries on a database tuned for transactions would take an unacceptable time.
2. **Content.** Decisions need history, and the operational database usually keeps the current state.
3. **Consolidation.** Decisions need to join different sources, with codes and formats to reconcile [@chaudhuri1997, p. 518].

This list deserves attention because the short part of the lesson dealt only with the first. If one day a single database serves both workloads with room to spare, reasons 2 and 3 still stand. The analytical copy also exists to keep the past and to bring different systems into agreement. Whoever proposes "one database only" has to say how it settles all three.

## Stonebraker turned the difference into a market forecast
In 2005, Stonebraker and Çetintemel argued that the idea of one database for everything was over. They recall that relational databases were born for business data processing, with tables stored row by row, B-tree indexes and transactions. When data warehouses appeared, administrators were reluctant to let analysts onto the operational systems, for fear of making responses worse for those online [@stonebraker2005]. It is the same supermarket queue the lesson showed.

Their argument goes further: a single commercial product came to carry two sets of features, held together by a common SQL parser. On one side, B-trees. On the other, bitmap indexes, materialised views and star schemas [@stonebraker2005].

Read it with a caveat. Both authors also sign as part of a stream-processing company, and the article uses that product as an example of a winner. That does not make the argument wrong, but it calls for independent data. The next parts bring some.

## Measuring real systems blurs the border
Three studies with customer telemetry help show where the classic definition is right and where it has aged.

**The operational side reads more than people said.** Krueger and colleagues analysed business management systems at 12 companies. More than 80% of the queries were reads, in the transactional systems too. Writes were about 17% on the transactional side and 7% on the analytical one. The standard benchmark of the field, TPC-C, has 46% writes [@krueger2011, p. 62].

**The analytical side writes more than people said.** In the Amazon Redshift fleet, close to 40% of the statements read and write, and they add up to more running time than the read-only queries [@vanrenen2024, p. 3696].

**The analytical side also has short operations.** In the same fleet, 62% of the queries finish within 100 milliseconds. They add up to 0.4% of the total time. Those that go beyond ten minutes are under 0.1% of the queries and take 41% of the time (sums made by this lesson from table 3 of the article) [@vanrenen2024, p. 3696].

| measure | operational, 12 companies | analytical, 12 companies | Redshift | Snowflake, dashboards only |
|---|---|---|---|---|
| statements that write | about 17% | about 7% | about 40% | 2% on rows, 4% on structure |
| source | [@krueger2011, p. 62] | [@krueger2011, p. 62] | [@vanrenen2024, p. 3696] | [@szlang2025, p. 5127] |

The last two columns seem to contradict each other, and the difference lies in the population. The Snowflake study looked at 667 million queries issued by the most used dashboard tools and left out, on purpose, data loading and preparation [@szlang2025, p. 5127]. The Redshift one counted everything. A data warehouse seen from the dashboard is almost all reading. Seen whole, it is a workshop that writes all the time.

::: debate Does the word "analytical" describe the database or the query?
Chaudhuri and Dayal describe *applications*: the one for orders and the one for decisions [@chaudhuri1997]. Krueger and colleagues show applications that fit on neither side, such as the one that checks whether an order can be promised for a date. It reads many rows, writes a few and has someone waiting [@krueger2011, p. 62].

This lesson's position is to classify the **operation**, not the system. The system inherits a mixture. That lets you say precise things, such as "the orders database gets 0.02% analytical calls, and they do half of the reading".
:::

## Neighbours the distinction gets confused with
- **Reading against writing.** Looking up an order is reading, and it is operational. Loading the warehouse at night is writing, and it is analytical.
- **Fast against slow.** A dashboard that answers in 80 milliseconds because of a ready-made summary is still analytical. The query that built the summary read millions of rows.
- **Normalised against denormalised.** The design of the tables, covered in [aula:normal] and [aula:estrelafloco], usually follows the workload, but it is a separate decision.
- **Row against column.** The layout on disk is a response to the workload. File formats live in [aula:colunar].
- **Batch against stream.** That says when data arrives, not how it is read. See [aula:lote].

# imagine
## What the supermarket shows well and what it hides
The analogy gets the essentials right: the resource is shared, and the people hurt by the stock-take are the ones at the till. It also shows that both jobs are legitimate. Nobody is wrong to count the stock.

It misleads in three places.

**Counting does not spoil the shelf, but a query spoils the memory.** At the supermarket, what is within reach stays within reach after the count. In a database, a long scan can push out of memory the pages the sales were using. The damage goes on after the report ends. The experiment part measures this.

**At the supermarket, counting and selling use the same arrangement.** In a database, there is a way to arrange products by type of information: all the prices in one aisle, all the names in another. It is excellent for adding up prices and terrible for picking up one whole product. The shop has no natural equivalent.

**The shop closes.** Many systems have no empty small hours. The Redshift study shows a customer whose biggest load happens at around 4 in the morning [@vanrenen2024, p. 3698]. "Run it at night" assumes the night is free.

# preveja
## The most common mistake is to measure by counting calls
Anyone who looks at the list of the most frequent queries sees sales, orders and customer records. The conclusion seems safe: this database is operational. Frequency, though, hides the work.

The clearest example is in the very benchmark that became a synonym for OLTP. TPC-C simulates a wholesale supplier with five transactions. The specification says how many rows each one touches and what the minimum share of four of them is [@tpcc2010, clauses 2.4 to 2.8 and 5.2.3]. The fifth, the new order, takes the rest, at most 45%. Multiply one by the other.

::: experimento Who does the work in the OLTP benchmark
Before running, place a bet: which transaction touches the most rows in total? Each order has 10 items on average. The stock query is counted at the ceiling the standard gives.
```python rodar
def rows_per_transaction(items=10, districts=10):
    by_surname = 0.6
    return {
        "New order": 5 + 3 * items,
        "Payment": 4 + 2 * by_surname,
        "Order status": 2 + 2 * by_surname + items,
        "Delivery": districts * (4 + items),
        "Stock level": 1 + 20 * items + 20 * items,
    }


mix = {
    "New order": 45,
    "Payment": 43,
    "Order status": 4,
    "Delivery": 4,
    "Stock level": 4,
}
rows = rows_per_transaction()
total = sum(mix[t] * rows[t] for t in mix)
for t, runs in mix.items():
    share = 100 * runs * rows[t] / total
    print(f"{t:<13}{runs:>3}% of runs{rows[t]:>7.1f} rows{share:>6.1f}% of the total")
```
:::

The stock-level query is 4% of the runs and accounts for 40% of the rows touched. The standard itself describes it as a heavy, read-only transaction, with low frequency and a relaxed deadline [@tpcc2010, clause 2.8]. By the profile in the first part, it is a small analytical query inside the operational benchmark.

```svg alt="Paired bars for five transactions: stock level is 4% of runs and 40% of rows; payment is 43% of runs and 6% of rows" legenda="Blue counts runs, yellow counts rows touched. Frequency hides load: the rare reading transaction touches as many rows as the most common one."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="150" y="24" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">of runs</text><text x="280" y="24" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">of rows</text><text x="8" y="60" fill="#e6edf3" font-size="15" text-anchor="start">New order</text><rect x="150" y="42" width="72.0" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="227.0" y="60" fill="#6aaeff" font-size="15" text-anchor="start">45%</text><rect x="280" y="42" width="62.720000000000006" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="347.72" y="60" fill="#facc15" font-size="15" text-anchor="start">39%</text><text x="8" y="100" fill="#e6edf3" font-size="15" text-anchor="start">Payment</text><rect x="150" y="82" width="68.8" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="223.8" y="100" fill="#6aaeff" font-size="15" text-anchor="start">43%</text><rect x="280" y="82" width="8.959999999999999" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="293.96" y="100" fill="#facc15" font-size="15" text-anchor="start">6%</text><text x="8" y="140" fill="#e6edf3" font-size="15" text-anchor="start">Order status</text><rect x="150" y="122" width="6.4" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="161.4" y="140" fill="#6aaeff" font-size="15" text-anchor="start">4%</text><rect x="280" y="122" width="2.08" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="287.08" y="140" fill="#facc15" font-size="15" text-anchor="start">1%</text><text x="8" y="180" fill="#e6edf3" font-size="15" text-anchor="start">Delivery</text><rect x="150" y="162" width="6.4" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="161.4" y="180" fill="#6aaeff" font-size="15" text-anchor="start">4%</text><rect x="280" y="162" width="22.240000000000002" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="307.24" y="180" fill="#facc15" font-size="15" text-anchor="start">14%</text><text x="8" y="220" fill="#e6edf3" font-size="15" text-anchor="start">Stock level</text><rect x="150" y="202" width="6.4" height="24" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="161.4" y="220" fill="#6aaeff" font-size="15" text-anchor="start">4%</text><rect x="280" y="202" width="63.84" height="24" rx="3" fill="#facc15" stroke="none" opacity="1"/><text x="348.84000000000003" y="220" fill="#facc15" font-size="15" text-anchor="start">40%</text></svg>
```

This is a sum made by this lesson, with two simplifications. Items repeated among the last 20 orders would lower the stock rows, and rows do not all cost the same. The lesson survives both: sort by **calls times rows**, not by calls.

## Three more intuitions that the data corrects
**"An index fixes it."** It does when the question wants few rows. In the Redshift fleet, 21% of table reads have no filter at all [@vanrenen2024, p. 3697]. For those there is nothing to look up. When an index helps is the subject of [aula:indice].

**"The report uses only 1% of the machine, so it does no harm."** Average use does not say how long the other tasks wait. The size of the largest task counts squared, as the next part proves.

**"Column storage is always ten times faster."** Abadi's doctoral thesis gathers published results and finds everything from small differences to one case of 120 times. One cause is that "column store" names quite different designs [@abadi2008tese, p. 19]. When he split the tables of a row database into column pieces, without touching the executor, the gain was 15%. With its own storage and executor, it was three times [@abadi2008tese, p. 20].

# rodar
## The cost of each layout fits in two lines of arithmetic
The example in the lesson counted values. A database reads **blocks**, also called pages: pieces of fixed size, usually a few kilobytes. Let $N$ be the number of rows, $w$ the width of a row in bytes, $P$ the size of the block and $\varphi$ the fraction of the width that the query uses.

| operation | by row | by column |
|---|---|---|
| scan everything | $N w / P$ blocks | $\varphi N w / P$ blocks |
| fetch one row with $k_o$ columns | 1 block | $k_o$ blocks |

The first line of the table gives the rule that Harizopoulos and colleagues derive and test with an engine built for the purpose. When the disk is the bottleneck, the gain from storing by column is the ratio between the total bytes and the bytes selected [@harizopoulos2006, p. 497]. A query that uses 2 of 10 equal columns reads a fifth.

When the bottleneck is the processor, the rule stops holding, and either of the two can win. In their experiment, column storage loses when rows are very narrow, when the query asks for many columns and when the filter lets nearly everything through [@harizopoulos2006, p. 498]. Putting the row back together costs instructions.

## No way of dividing columns wins at both ends
Between "everything together" and "each column alone" there are halfway houses: keeping together the columns that are usually used together. Might there be a division that is good at everything? You can prove there is not.

::: teorema Trade-off between fetching and scanning
A table has $k$ columns of equal width, divided into $g$ groups stored separately, with no copies. Fetching a whole row visits $B = g$ places. Scanning a column chosen at random reads, on average, a fraction $F$ of the table. Then $B \cdot F \ge 1$.
:::
::: demonstracao
Let $s_1, \dots, s_g$ be the sizes of the groups, with $\sum_i s_i = k$. The column drawn falls in group $i$ with probability $s_i / k$, and scanning it forces you to read the whole group, which is the fraction $s_i / k$ of the table. So
$$ F = \sum_{i=1}^{g} \frac{s_i}{k} \cdot \frac{s_i}{k} = \frac{1}{k^2} \sum_{i=1}^{g} s_i^2 $$
By the Cauchy-Schwarz inequality, $\left(\sum_i s_i\right)^2 \le g \sum_i s_i^2$. As the sizes add up to $k$, we have $\sum_i s_i^2 \ge k^2 / g$. Therefore $F \ge 1/g$, and $B \cdot F \ge g \cdot \frac{1}{g} = 1$. Equality holds when all the groups have the same size.
:::

```svg alt="A four-column table in one group, two groups and four groups; places per row rise from 1 to 4 and the scan of one column falls from 100% to 25%" legenda="Each colour is a piece stored apart. The more pieces, the less you scan per column and the more places you visit per row."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">The same table, split in three ways</text><rect x="14" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="14" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="36" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="58" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="80" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><text x="66" y="182" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">1 group</text><text x="66" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">places: 1</text><text x="66" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle">scan: 100%</text><rect x="146" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="146" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="168" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="196" y="46" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="68" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="90" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="112" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="196" y="134" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="46" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="68" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="90" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="112" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="218" y="134" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><text x="198" y="182" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">2 groups</text><text x="198" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">places: 2</text><text x="198" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle">scan: 50%</text><rect x="278" y="46" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="68" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="90" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="112" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="278" y="134" width="19" height="18" rx="2" fill="#6aaeff" stroke="none" opacity="0.85"/><rect x="306" y="46" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="68" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="90" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="112" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="306" y="134" width="19" height="18" rx="2" fill="#facc15" stroke="none" opacity="0.85"/><rect x="334" y="46" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="68" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="90" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="112" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="334" y="134" width="19" height="18" rx="2" fill="#34d399" stroke="none" opacity="0.85"/><rect x="362" y="46" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="68" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="90" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="112" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><rect x="362" y="134" width="19" height="18" rx="2" fill="#f472b6" stroke="none" opacity="0.85"/><text x="330" y="182" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">4 groups</text><text x="330" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">places: 4</text><text x="330" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle">scan: 25%</text></svg>
```

::: experimento The product does not move
The table has 12 columns. Each line of the output uses one group size. Look at the last column.
```python rodar
def costs(columns, group_size):
    groups = columns // group_size
    fetch_row = groups
    fraction_scanned = group_size / columns
    return fetch_row, fraction_scanned


print("group  fetch 1 row  sum 1 column  product")
for size in (12, 6, 4, 3, 2, 1):
    fetch, scan = costs(12, size)
    print(f"{size:>5}{fetch:>6} places{100 * scan:>13.1f}%{fetch * scan:>9.2f}")
```
:::

The theorem and the proof belong to this lesson. They are a small case of a larger idea. Athanassoulis and colleagues propose that every access method balances three costs: reading, updating and memory. Setting a ceiling on two imposes a floor on the third [@athanassoulis2016, p. 461]. They call this a **conjecture**, and the name is exact: the article illustrates it with known methods and asks for someone to prove it.

The conjecture also shows the way out. The theorem assumes *no copies*. Whoever stores the table twice, once by row and once by column, has $B = 1$ and $F = 1/k$ at the same time. They pay with space and with the duty of writing in both places. That is the design the lesson's decision chose, seen through the arithmetic.

## One rare report delays every sale, and the delay can be worked out
The breaking example in the lesson showed a queue that grows without end, because capacity fell below arrivals. The more treacherous case is another one: there is capacity to spare, and everyone waits all the same.

Suppose a database that serves one task at a time. Sales arrive at random, $\lambda$ a second, and each task lasts $S$. **Utilisation** is $\rho = \lambda E[S]$, the fraction of time the database is busy. $E[S^2]$ is the mean of the squares of the durations.

::: teorema Pollaczek-Khinchin formula
If arrivals are random (a Poisson process), durations are independent, the order is first come, first served and $\rho < 1$, the mean wait before being served is
$$ W = \frac{\lambda E[S^2]}{2(1 - \rho)} $$
:::
::: demonstracao
An arrival finds $L$ tasks in the queue and, perhaps, one in progress. It has to wait for both: $W = E[L]\,E[S] + R$, where $R$ is what remains, on average, of the task in progress. This uses the fact that a random arrival sees the system in its average state.

By Little's law, $E[L] = \lambda W$. So $W = \rho W + R$, or $W = R / (1 - \rho)$.

$R$ is still missing. Draw the remaining time of the current task over the day. Each task of duration $S$ forms a triangle of height $S$ and base $S$, with area $S^2/2$. In one second, $\lambda$ tasks start on average. The mean height of the drawing is $R = \lambda E[S^2] / 2$. Substitute.
:::

The argument is that of Bertsekas and Gallager, rewritten here [@bertsekas1992, section 3.5]. Little's law has its own lesson, [aula:little].

The square is what matters. A 1-millisecond sale contributes $10^{-6}$. A 1-second report contributes 1, a million times more, although it lasts only a thousand times longer.

```svg alt="Two timelines: in the first, short tasks spaced out; in the second, one long block and eight short tasks packed after it" legenda="Time runs to the right. The red block takes little of the day, and every yellow sale pays for it."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Sales only: each one finds the database free</text><path d="M14 74h372" stroke="#475569" stroke-width="2"/><rect x="20" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="44" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="68" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="92" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="116" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="140" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="164" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="188" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="212" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="236" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="260" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="284" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="308" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="332" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="356" y="40" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="14" y="110" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">One long report gets in the middle</text><path d="M14 158h372" stroke="#475569" stroke-width="2"/><rect x="20" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="44" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="60" y="124" width="170" height="30" rx="3" fill="#fb8b8b" stroke="none" opacity="1"/><rect x="233" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="244" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="255" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="266" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="277" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="288" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="299" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="310" y="124" width="9" height="30" rx="3" fill="#facc15" stroke="none" opacity="1"/><rect x="332" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><rect x="356" y="124" width="9" height="30" rx="3" fill="#6aaeff" stroke="none" opacity="1"/><text x="145" y="145" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">report</text><text x="276" y="186" fill="#facc15" font-size="15" text-anchor="middle">sales that waited</text></svg>
```

::: experimento One per cent of use, twenty times more waiting
There are 500 sales a second, of 1 millisecond each. In the second case, a 1-second report comes in every 100 seconds. In the third, the same work arrives chopped into ten pieces.
```python rodar
import random


def mean_wait(arrive, lasts, reports, report_lasts, sales):
    rng = random.Random(7)
    prob_report = reports / (arrive + reports)
    now = free = total = 0.0
    counted = 0
    while counted < sales:
        now += rng.expovariate(arrive + reports)
        start = max(now, free)
        if rng.random() < prob_report:
            free = start + report_lasts
        else:
            free = start + lasts
            total += start - now
            counted += 1
    return 1000 * total / counted


def formula(arrive, lasts, reports, report_lasts):
    use = arrive * lasts + reports * report_lasts
    second = arrive * lasts**2 + reports * report_lasts**2
    return use, 1000 * second / (2 * (1 - use))


cases = [("no report", 0, 1), ("1 s every 100 s", 0.01, 1), ("0.1 s every 10 s", 0.1, 0.1)]
for name, rate, report_lasts in cases:
    use, sums = formula(500, 0.001, rate, report_lasts)
    seen = mean_wait(500, 0.001, rate, report_lasts, 2_000_000)
    print(f"{name:<17} use {use:.0%}  formula {sums:5.1f} ms  simulated {seen:5.1f} ms")
```
:::

Utilisation went from 50% to 51%, and the mean wait went from 0.5 to 10.7 milliseconds by the formula. The simulation gives a close number, not an equal one, because 2 million sales leave room for only some 40 report arrivals. The third case is the useful part: **the same total work, in pieces ten times smaller, brings the wait down to 1.5 milliseconds**. Paging the report, limiting the time per query and processing in parts all have this sum behind them.

The model is made of paper. A real database serves many tasks at once, on several cores, and shares the processor among them. That softens the effect. The wait in the rare cases, which the mean hides, is in [aula:cauda].

## The report also carries off the memory
Databases keep recently used pages in memory. The best-known rule throws out the page unused for longest (LRU, *least recently used*). It assumes that recent use predicts the next use. A scan breaks that assumption: it brings in thousands of pages nobody will ask for again.

::: experimento The scan that empties the memory
Sales use 800 hot pages, and memory has 1,000 slots. The report reads 4 cold pages for each sales page. In the third case, it may occupy only a ring of 32 slots.
```python rodar
import random
from collections import OrderedDict


def hits(report, protected):
    rng = random.Random(3)
    cache, ring = OrderedDict(), OrderedDict()
    found = sales = 0
    upcoming = 0

    def read(page, where, size):
        hit = page in where
        where[page] = True
        where.move_to_end(page)
        if len(where) > size:
            where.popitem(last=False)
        return hit

    for step in range(60_000):
        hot = ("hot", rng.randrange(800))
        hit = read(hot, cache, 1000)
        if step >= 20_000:
            sales += 1
            found += hit
            for _ in range(4 if report else 0):
                cold = ("cold", upcoming)
                upcoming += 1
                if protected:
                    read(cold, ring, 32)
                else:
                    read(cold, cache, 1000)
    return 100 * found / sales


print(f"Sales only:           {hits(False, False):.1f}%")
print(f"With the report:      {hits(True, False):.1f}%")
print(f"Report with a ring:   {hits(True, True):.1f}%")
```
:::

You can check the 23% with a sum. A hot page survives if it is asked for again before 1,000 different pages pass through memory. In $T$ sales, $4T$ cold pages go by and about $800(1 - e^{-T/800})$ hot ones. The total reaches 1,000 when $T$ is close to 205. The chance that the page is asked for in that interval is $1 - e^{-205/800} \approx 0.23$.

```svg alt="Two memory grids: in the first almost everything is report pages; in the second only one is" legenda="The memory is the same. On the left, the report pushed out the sales pages. On the right, it recycles one small corner."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="100" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">report, no limit</text><text x="300" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">report with a ring</text><rect x="20" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="52" y="38" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M57 57l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="84" y="38" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 57l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="148" y="38" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 57l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M25 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="52" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="84" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="66" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 85l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M25 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="52" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="84" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="94" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 113l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="52" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M57 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="84" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="122" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 141l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="20" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="52" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M57 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="84" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M89 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="116" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M121 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="148" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M153 169l18-14" stroke="#e6edf3" stroke-width="2"/><rect x="220" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="38" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="66" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="94" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="122" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="220" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="252" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="284" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="316" y="150" width="28" height="24" rx="3" fill="#34d399" stroke="none" opacity="1"/><rect x="348" y="150" width="28" height="24" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M353 169l18-14" stroke="#e6edf3" stroke-width="2"/><text x="100" y="202" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">23% hits</text><text x="300" y="202" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">100% hits</text><rect x="60" y="216" width="18" height="16" rx="3" fill="#34d399" stroke="none" opacity="1"/><text x="84" y="230" fill="#e6edf3" font-size="15" text-anchor="start">hot page</text><rect x="200" y="216" width="18" height="16" rx="3" fill="#475569" stroke="none" opacity="1"/><path d="M203 229l12-10" stroke="#e6edf3" stroke-width="2"/><text x="224" y="230" fill="#e6edf3" font-size="15" text-anchor="start">report page</text></svg>
```

This defence exists in a product. PostgreSQL's design notes explain that a large scan uses a small ring of memory, requested at 256 kB or more, instead of emptying the whole memory [@postgresbuffer]. It is a partial defence: it protects the database's memory, but not the disk, the processor or the operating system's memory.

# linhas
## Inside the operational database, nearly everything is protection
A small write looks cheap: find a row and change a value. Harizopoulos and colleagues measured where the instructions go. They took an open-source database, with all the data in memory, and ran two TPC-C transactions. Then they removed one part at a time, always with the system working.

Four parts took between about 10% and 35% of the instructions each: the recovery log, the logical locks, the short latches that protect memory structures and the page buffer manager. The work the transaction really asked for was around 1/60 of the total [@harizopoulos2008, sections 1.2 and 1.3]. The full system ran about 640 transactions a second, and the final skeleton 12,700.

Two readings follow. The first is that the cost of a sale lies in the guarantee, not in the volume. That is why the operational database specialises in many short transactions at the same time, and how reading and writing live together deserves its own lesson, [aula:mvcc]. The second is a limit of the study: it was a single research engine, on a 2008 desktop machine, with no contention between tasks. The exact proportion does not travel. The order of magnitude helps you think.

## Inside the analytical database, nearly everything is moving bytes
At the other end, the transaction almost vanishes, and the cost is in fetching and filtering values. At Snowflake, table reads with filters are 48% of processor time, although they are only 10% of the operators [@szlang2025, p. 5128].

The study by Abadi, Madden and Hachem did for this side what the previous one did for the other: it switched off one technique at a time. The test had a central table with 60 million rows. The gain of the column store breaks down like this [@abadi2008, section 7]:

| technique | what it does | measured gain |
|---|---|---|
| late materialisation | joins columns into rows only at the end | about 3 times |
| compression | stores and processes encoded values | 2 times on average, 10 times on sorted data |
| invisible join | swaps joins for filters on the central table | about 50% |

The most cited result is the negative one. Imitating columns inside a row database, with two-column tables or with indexes only, did not perform well. The row becomes expensive to rebuild, and every little piece carries its own header [@abadi2008, section 7]. The layout on disk is half of the story. The other half is an executor that works on blocks of values.

This is where a third tradition comes in. Żukowski built an executor that passes vectors of values between operators, instead of one row at a time, and combined it with column storage and light compression [@zukowski2009]. DuckDB, used in this course, comes from the same institute and was born for analysis inside the user's own program [@raasveldt2019]. It has its own lesson, [aula:duckdb].

## Between the two: by column on disk, by row on arrival
One layout changes the question. PAX keeps in each block the same rows as ever, but inside the block it groups the values by column. Fetching a row still costs one block. Scanning a column still reads every block from disk, but brings into the processor's fast memory only what matters. The authors measured TPC-H queries with disk access at 11% to 48% faster than in the row layout [@ailamaki2001, p. 169].

This does not refute the theorem in the previous part. The theorem says no arrangement wins at both ends *within one layer of memory*. PAX picks one side on disk and the other in the processor.

Writing into a column layout uses another trick: not writing there. New rows go into a small area that is good for writing, called the **delta**. From time to time, a merge rewrites the main area with what has arrived. Krueger and colleagues measured the naive version: merging one month's 750 thousand rows into a table of 33 million rows and 230 columns took 12 minutes. For the whole system, that would be some 20 hours of merging a month [@krueger2011, p. 63]. The algorithm they propose cuts this about 30 times.

When should you merge? It can be modelled.

::: teorema Best interval between merges
$u$ rows arrive a second. A merge costs $M$ seconds of processor time, whatever the size of the delta. Each query pays $c$ seconds per row it finds in the delta, and $q$ queries arrive a second. The cost per second is lowest when the interval between merges is $T^* = \sqrt{2M / (q\,c\,u)}$.
:::
::: demonstracao
With interval $T$, merging costs $M/T$ a second. The delta grows from 0 to $uT$ rows, with mean $uT/2$, and queries pay $q\,c\,uT/2$ a second. The total cost is $C(T) = M/T + q\,c\,u\,T/2$. The derivative is $-M/T^2 + q\,c\,u/2$, which is zero at $T^* = \sqrt{2M/(q\,c\,u)}$. The second derivative, $2M/T^3$, is positive, so it is a minimum.
:::

The model and the proof belong to this lesson, and they ignore that the merge grows with the delta. They serve for a qualitative conclusion: whoever writes four times more should merge twice as often, not four times as often. The same sum comes back in the small files problem, in [aula:particao].

## The copy has three prices, and only one is on the invoice
The lesson's decision was to keep two copies. The visible price is the extra machine. The other two are about correctness.

**Delay.** This is the time between the sale being committed and its appearing in the copy. The survey by Zhang and colleagues calls it freshness and weighs it against **isolation**, the ability of one workload not to make the other worse. They compare two published cases. TiDB, with separate instances, lost 5% to 10% of performance and took, according to the survey, up to 1,000 milliseconds to apply the changes to the replica. The original paper shows more: on the larger database, some of the changes took over 1 second, as the lesson [aula:htap] explains. HyPer, with everything in one memory, created a fresh snapshot in microseconds but lost up to 40% of performance [@zhang2024, section 2.2].

**Divergence.** The copy can be wrong without having stopped: a deletion that never came, a conversion that flipped the sign, a load run twice. Only reconciliation finds it.

**Meaning.** The state of an order changes inside a transaction. The copy may show the order without its items if the tables arrive at different moments.

Which techniques carry the change from one side to the other, and when a hybrid system is worth it, are the subjects of [aula:cdc] and [aula:htap].

## Splitting also throws away shared slack
There is an argument against splitting that almost never comes up in the conversation. Two machines have to be bought for two peaks. If the peaks fall at different hours, one machine would cope with less.

The inequality is immediate. For loads $a_t$ and $b_t$ through the day, $\max_t (a_t + b_t) \le \max_t a_t + \max_t b_t$. Equality happens only when the two peaks coincide.

::: experimento What idleness costs
The numbers are invented, one every two hours, starting at midnight. Change the hour of the reports' peak and watch the advantage of joining disappear.
```python rodar
sales = [5, 4, 4, 6, 20, 45, 60, 70, 65, 72, 50, 20]
reports = [55, 60, 40, 10, 5, 10, 15, 10, 10, 15, 20, 30]


def idle(ceiling, load):
    return 100 * (1 - sum(load) / (ceiling * len(load)))


joint = [s + r for s, r in zip(sales, reports)]
apart = max(sales) + max(reports)
print(
    f"Two databases: {max(sales)} + {max(reports)}"
    f" = {apart} of capacity, "
    f"{idle(apart, joint):.0f}% idle"
)
print(f"One database:  {max(joint)} of capacity, {idle(max(joint), joint):.0f}% idle")
hour = joint.index(max(joint)) * 2
print(f"Joint peak at {hour}:00: {reports[hour // 2]} come from the reports")
```
:::

On this day, joining would need a third less capacity. That is money. Splitting buys something else, the guarantee that the report does not invade the sales hours, and the difference between the two capacities is the **price of that guarantee**. Written this way, you can take it to the person who pays.

Clouds that separate storage from processing offer a middle way: one copy of the data and several groups of machines that switch on and off. The contention for processor and memory goes away, and the single copy still serves everyone. What remains is that there is one layout in storage, with the trade-off the theorem describes. That path continues in [aula:lakehouse].

## A ready-made summary is the smallest copy there is
Between running on the main database and keeping a whole separate one, there is a step: storing the aggregated result. The dashboard that adds up 30 days of sales on every query rereads the same closed days.

::: experimento The same dashboard, with and without a summary
There are 400 thousand sales a day, and the dashboard shows 30 days, hour by hour. The summary has one row per hour and is built once a day.
```python rodar
def rows_read(sales_day, days, dashboards_day, hours=24):
    direct = dashboards_day * sales_day * days
    build = sales_day
    read_summary = dashboards_day * days * hours
    return direct, build + read_summary


def thousands(n):
    return f"{n:,}"


print("dashboards   rows direct   rows with summary")
for dashboards in (1, 24, 240):
    direct, summary = rows_read(400_000, 30, dashboards)
    print(f"{dashboards:>10}{thousands(direct):>14}{thousands(summary):>20}")
```
:::

Even with one dashboard view a day the summary reads less, because only the new day is processed. The saving grows with repetition, and repetition is the rule: in half of the Redshift clusters, 80% of the queries are exact copies of earlier ones [@vanrenen2024, p. 3695].

The summary is a copy, and it inherits the three prices: it lags, it can diverge and it changes the meaning. Its row no longer stands for a sale but for an hour. What is lost on that climb is the subject of [aula:grao]. When you serve a summary on a dashboard, see [aula:cachepainel].

# quebre
## Isolation does not end when you buy a second database
Santos followed a financial institution that worked out its management results in a relational database, at weekends, with about 30 hours of processing. In the prototype, with column-family storage and distributed processing, the complete daily cycle took 2 hours and 28 minutes on average [@santos2019, p. 35].

One detail teaches more than the total. On the first two days, one of the stages took 243% and 1,269% longer than the average. The cause was neither volume nor code. The user running the process had been placed in a low-priority group, and all the other tasks in the cluster went ahead of it [@santos2019, p. 35-36]. The contention that used to exist between sale and report came back between reports.

Read the gain with care. The study changed the database, the machine, the degree of parallelism and the period all at once: the old process closed a month, and the new one a day. The number shows that the daily cycle became viable. It does not measure how much of that is due to column storage.

## Where the measurements do not generalise
**An analysis benchmark does not measure living together.** Ferreira compared six cloud products, three aimed at analysis and three hybrids, across 24 scenarios. The hybrids tended to have a lower mean time than the analytical ones [@ferreira2024, p. 98]. The workload was analytical queries only, and the thesis itself lists as a threat its use of mean time as the main measure, which does not capture concurrent users [@ferreira2024, p. 74]. The result does not say what happens to sales while the report runs.

The same work brings a useful number for the decision to repeat data in the copy. The single table, with no joins, took 2.8 to 6.6 times the space of the star schema. It sped up two of the three hybrids and slowed down two of the three analytical products [@ferreira2024, p. 96-97]. "Denormalise for analysis" depends on the engine.

**A standard benchmark is not your workload.** Besides the gap in writes seen earlier, the queries in TPC-H and TPC-DS last about as long as one another, while the real workload has a long tail [@vanrenen2024, p. 3697]. Boncz, Neumann and Erling defend the other side: a benchmark is valuable because it contains well-chosen technical challenges, even if it imitates nobody. They count 28 of them in TPC-H [@boncz2014]. The two positions can live together. Use a standard benchmark to compare engines and your own profile to decide.

**Fleet studies come from the sellers.** The authors of the Redshift and Snowflake studies work, or worked, at the companies. They could not read the customers' queries, in the first case, or did not publish the data, in the second [@vanrenen2024, p. 3695; @szlang2025, p. 5127]. The population already consists of those who chose a separate warehouse. These studies do not say how many companies would live well with one database.

::: limite An inconsistency worth knowing
The text of the Redshift study says that queries over an hour long are under 0.1% and use about 25% of the resources. Table 3 of the same article adds up to close to 16% of the time in that band and 25% in the band before it, from ten minutes to an hour [@vanrenen2024, p. 3696-3697]. That is why this lesson uses the sum from the table, with the cut at ten minutes. The qualitative conclusion does not change.
:::

## Five wrong decisions that look prudent
| decision | why it looks good | what happens |
|---|---|---|
| higher priority for sales | the sale goes ahead in the queue | it does not interrupt the report already under way |
| replica for reports, with no limit | takes reading off the primary | the long report holds old versions or delays the replica |
| one more index per report | each report improves | each sale writes to every index |
| copy without reconciliation | it worked in the first month | the error shows up at the close, with no start date |
| two databases from day one | "we are going to grow" | the team runs a copy nobody needed |

The first line tends to surprise, and the qualifying exercise does the sum. The second is the subject of [aula:mvcc] and [aula:replica].

## When not to split
Splitting pays off only if the contention exists or if the other two reasons of Chaudhuri and Dayal, history and consolidation, carry weight. Before creating the copy, try in this order: measure the profile, limit the time of each query, split the report into pieces, store a ready-made summary. Each step costs less and can be undone in a day.

Three signs tell you the moment to split: sales waits rise together with the report, the report needs data that the operational database deletes, or the same question crosses different systems.

## The five o'clock close
The list above looks technical. In practice, every step on it takes something from someone. The wholesale flower market, the people and the numbers in this scene are fictional.

Sales run from four to seven in the morning, with a peak at five. Zulmira looks after payments: at six, 140 growers have to be paid for what they sold the day before, because by seven they are buying fertiliser and fuel. Her closing report runs at five. Edmar coordinates the sales floor. When the report comes in, the sales screen freezes, and the buyer goes to the next stall, which writes things down on paper. Lígia maintains the database they both use.

Edmar asked: "get that report out of here". Zulmira replied: "then you tell the growers there is no payment today". Both were speaking for the whole market, and each saw in the other a private interest.

Lígia brought a sum, using the formula you have already proved. There are 50 sales a second, of 4 milliseconds each, and 20 seconds of report every ten minutes, whole or in pieces of half a second:

```python rodar
def wait_ms(tasks):
    usage = sum(rate * takes for rate, takes in tasks)
    second = sum(rate * takes**2 for rate, takes in tasks)
    return usage, 1000 * second / (2 * (1 - usage))


sale = (50, 0.004)
for name, tasks in [
    ("no report", [sale]),
    ("whole", [sale, (1 / 600, 20)]),
    ("in 40 pieces", [sale, (40 / 600, 0.5)]),
]:
    usage, wait = wait_ms(tasks)
    print(f"{name:<14} usage {usage:.0%}  wait {wait:6.1f} ms")
```

The work is the same in the last two lines. The average wait for sales falls from 435 to 11 milliseconds. It is a single-queue model, with random arrivals, and the real database does better than it. The order of magnitude was enough to change the conversation: the question was no longer "report or sales?".

### Four ways out, four bills
| Way out | Who is better off | Who pays |
|---|---|---|
| Close at three in the morning | the sales floor | the growers who deliver between three and four, paid a day late |
| A replica for the report | both | £2,400 a month, and Lígia, who now looks after two databases |
| Split it into pieces | the sales floor, from tomorrow | Zulmira: the close comes out at 5.50, and not at 5.20 |
| Leave it as it is | nobody | the sales floor, every morning |

They did the third, with an agreement about the second. Zulmira was left with ten minutes to check 140 payments, instead of forty. She accepted on one condition, and it was a fair one: if on any day the close is not out by 5.50, the sales floor waits, and she is the one who decides it at 5.45, by telephone, without having to persuade Edmar. A tight deadline without that right would put all the risk on one desk.

The replica would come back to the agenda in ninety days, with three measures: the wait at peak, how many times the telephone rang and how many payments went out wrong because of the rush. Lígia also wrote down what would make her recommend the replica sooner: two calls in the same month. That is what happened, in May, in the week of Brazil's Mother's Day. The cheap way out had bought time, and had not solved the problem. It had been said from the start, and nobody had to feign surprise.

### Each department thinks it is defending the company
Aukje Nauta and Karin Sanders surveyed 120 people from manufacturing, planning and marketing in 11 manufacturing companies. Each department believed that it pursued the goals that matter to the organisation **more** than the others did. The larger that perceived difference, the more frequent and serious the conflicts between departments. Some of those differences were smaller in companies that aimed at low cost and good customer service at once [@nauta2001]. We read the abstract.

It is an association, measured in manufacturing. Nobody knows whether the perception breeds the quarrel or the quarrel breeds the perception. The scene uses the part that can be applied: Edmar and Zulmira did not disagree about what the market needs. Showing each one the other's deadline, six o'clock and five o'clock, did more than explaining what an analytical database is.

There is the other side. Sometimes the goals really are different, and no conversation brings them together. If the market could save only one of the two times, that would be neither Lígia's decision nor an agreement between colleagues. Someone with authority over both departments would have to choose and sign.

::: exercicio Propose without taking sides
A group of clinics books appointments in one database. At 8 am, the busiest hour for calls, the quality department runs a report of 90 seconds that the health inspectorate requires by 10 am. Reception wants the report gone. Write the proposal to both departments, in up to eight lines.
:::
::: solucao
One version: "You both need the same database at nearby times: reception between 8 and 9, quality by 10. I propose running the report at 9.15, in short pieces, due to finish at 9.40. That leaves quality 20 minutes to check it, instead of two hours, and that is the price. If it has not finished by 9.45, quality rings me and it goes to the front. For 30 days we measure the wait for bookings and the delays. With two delays, I ask the directors for the money for a separate copy, and I already have the figure worked out."

**Marking, from 0 to 5.** States each department's real deadline (1). Changes the time or shape of the report before asking for a machine (1). Writes down what one of the departments loses (1). Says what happens when it fails, and who decides (1). Sets the measure and the point at which the solution stops serving (1).
:::

**One step up.** A principal records the profile of both loads and the agreed signal, so that the next department to ask for a report at five finds the rule ready. A director does the sum that was left out of the meeting: £2,400 a month against the sales that went to the next stall for a year. And asks why that sum only reached her in May.

# agora
## Exercises, from the counter to the qualifying exam
::: exercicio Reading a profile
The log below was invented for the lesson. Each line has the name, the calls a day, the rows read per call, the columns used and the columns in the table. Work out each operation's share of the calls and of the rows read. What would you take out of this database first?
:::
::: solucao
```python rodar
log = [
    ("record sale", 900_000, 4, 9, 9),
    ("look up order", 80_000, 12, 7, 9),
    ("customer statement", 9_000, 300, 5, 9),
    ("hourly dashboard", 240, 400_000, 3, 9),
    ("month-end close", 1, 90_000_000, 2, 9),
]
calls = sum(r[1] for r in log)
work = sum(r[1] * r[2] for r in log)
print("query                   calls     rows read  columns")
for name, runs, rows, uses, has in log:
    print(
        f"{name:<20}{100 * runs / calls:>8.3f}%{100 * runs * rows / work:>13.1f}%{uses:>6} of {has}"
    )
```
The hourly dashboard and the close are 0.02% of the calls and 96% of the rows read. The first to leave is the dashboard: it reads half of the rows, runs all day and competes with sales at the peak. The close happens once, at a chosen hour. Before creating a copy, an hourly summary would already swap 400 thousand rows for a few dozen.
:::

::: exercicio How many fetches balance one scan
A table has 10 million rows of 200 bytes, with 10 equal columns, in blocks of 8,192 bytes. One report adds up one column. The other operations fetch one whole row. How many fetches per report make the two layouts read the same total of blocks? Is the balance point a good criterion?
:::
::: solucao
By row, scanning reads $10^7 \cdot 200 / 8192 \approx 244{,}141$ blocks. By column, a tenth: 24,414. The saving is 219,727 blocks per report. Each fetch costs 1 block by row and 10 by column, a loss of 9. The balance is at $219{,}727 / 9 \approx 24{,}414$ fetches per report.

As a criterion, the balance is weak. It adds up blocks that belong to different people. The sale has a deadline of milliseconds, and the report of minutes. Ten times more reads on each sale may be unacceptable even when the total falls. Compare each operation with its own deadline.
:::

::: exercicio Chopping up the report
Use the numbers from the queue experiment: 500 sales a second of 1 millisecond and a 1-second report every 100 seconds. Into how many equal pieces must the report be divided for the mean wait to be at most 1 millisecond? Assume the pieces arrive at random.
:::
::: solucao
With $m$ pieces, $0.01\,m$ arrive a second, each of $1/m$ of a second. Utilisation stays at 0.51. The sum $\lambda E[S^2]$ is $500 \cdot 10^{-6} + 0.01\,m \cdot (1/m)^2 = 0.0005 + 0.01/m$.

The wait in seconds is $(0.0005 + 0.01/m) / 0.98$. For it to be at most $0.001$, we need $0.01/m \le 0.00048$, or $m \ge 20.8$. That is 21 pieces, of some 48 milliseconds. If the pieces come in sequence, and not at random, the sum is only an approximation.
:::

::: exercicio Merging the delta
The merge costs 10 seconds of processor time. 1,000 rows and 2 queries arrive a second, and each query spends 1 microsecond per row in the delta. Find the best interval and the cost. What happens to someone who merges every second?
:::
::: solucao
$T^* = \sqrt{2 \cdot 10 / (2 \cdot 10^{-6} \cdot 1000)} = \sqrt{10{,}000} = 100$ seconds. The cost is $10/100 + 2 \cdot 10^{-6} \cdot 1000 \cdot 100/2 = 0.1 + 0.1 = 0.2$ of a processor. The two parts are equal at the optimum, which serves as a check.

Merging every second, the merge alone asks for 10 seconds of work a second: it needs ten processors. It is the mistake of someone who seeks maximum freshness without looking at the price.
:::

::: exercicio Qualifying level: does priority solve it?
Two classes of task arrive at random at a single server: sales, with utilisation $\rho_1$, and reports, with utilisation $\rho_2$. A sale goes ahead of any waiting report but does not interrupt what has already started.
1. Show that the mean wait of a sale is $W_1 = R / (1 - \rho_1)$, with $R = \frac{1}{2}\left(\lambda_1 E[S_1^2] + \lambda_2 E[S_2^2]\right)$.
2. Apply it to the numbers of the experiment and compare with the queue without priority.
3. Say what changes if a sale can interrupt the report.
:::
::: solucao
**1.** An arriving sale waits for what remains of the task in progress, of either class, and for the sales already in the queue. The mean remainder is $R$, by the triangle argument added over the two classes. Waiting reports do not count, because the sale goes ahead of them. By Little's law applied only to waiting sales, $E[L_1] = \lambda_1 W_1$. So $W_1 = R + \lambda_1 W_1 E[S_1] = R + \rho_1 W_1$, and $W_1 = R/(1-\rho_1)$.

**2.** $R = \frac{1}{2}(0.0005 + 0.01) = 0.00525$ seconds. With $\rho_1 = 0.5$, the wait is $0.0105$ seconds, or 10.5 milliseconds. Without priority it was 10.7. Priority hardly helped.

The reason is in the shape of the sum. The damage comes from the report **in progress**, which is in $R$, and priority does not touch $R$. With reports that filled the machine, it would be worth more, because the factor would no longer be $1/(1-\rho_1-\rho_2)$.

**3.** If the sale interrupts, it no longer sees the report: the sales-only queue applies, with 0.5 milliseconds. The price is saving and resuming the state of the report. Chopping up the task, as in the fourth exercise, is an interruption made by hand.
:::

## A research plan that fits in four weeks
**Question.** In a system you can observe, how much of the transactions' waiting is explained by the presence of long queries?

**Data.** PostgreSQL's `pg_stat_statements` extension keeps, per statement, the number of calls, the total time, the rows and the blocks read from memory and from disk [@postgresstat]. Collect the difference every minute, for two weeks. Ask for authorisation: the text of the statements may reveal personal data.

**Method.** First, build the profile from the first part and sort by blocks. Then compare the transactions' waits in the minutes with and without a long query, at the same time and day of the week. Finally, intervene: limit the time or chop up a query on days drawn at random.

**Threats to validity.** A long query and a sales peak may share a cause, such as the end of the month. Only drawing the days at random separates the two. The mean per minute hides the worst waits, so keep the percentiles too.

**A result that would change your mind.** If the wait does not move when the long query leaves, the contention is somewhere else, perhaps in locks between the sales themselves.

# lembrar
## What is proved, what was measured and what is a choice
- **Proved, within the model.** With no copies, dividing columns into groups trades fetching for scanning. The wait in a simple queue grows with the square of the duration of the tasks.
- **Measured, in specific contexts.** Operational systems at 12 companies read more than 80% of the time. A cloud warehouse writes in about 40% of its statements. The gain from column storage depends on the executor.
- **Conjectured.** Reading, updating and memory cannot all be optimal together [@athanassoulis2016].
- **Chosen.** Where the line between OLTP and OLAP falls, how much delay is accepted and whether a copy is worth keeping.

::: debate One database or two?
**Two**, say Stonebraker and Çetintemel: specialised engines win by too wide a margin for one to serve everybody [@stonebraker2005]. Time has proved them partly right. The market did split into different engines.

**One**, say Krueger and colleagues: if 80% of the operational workload is reading, a read-optimised database, with a write area, can serve both, and splitting imposes delay and narrows what can be asked [@krueger2011, p. 62-63]. Li and colleagues attack the same cost from another side: a transaction database that already keeps cold data in an open column format, so that exporting stops being a conversion [@li2020].

Each side is right under one condition. Where the sale's deadline is strict and the reports are unpredictable, physical separation gives a guarantee that fine tuning does not. Where the decision happens inside the transaction, such as promising a delivery date, the delayed copy will not do. The 2024 survey treats the balance between freshness and isolation as a challenge still open [@zhang2024].
:::

## Open problems and how to attack them
::: aberto A benchmark that looks like the real workload
The authors of the Redshift study conclude that today's benchmarks leave out writes, repetition, variation over time and long tails, and they published data from 200 instances of each type for anyone who wants to build others [@vanrenen2024].

**Question:** which properties of the workload must a benchmark imitate to rank products in the same order as production does? **Method:** vary one property at a time and see when the order changes. **Threat:** the data come from one supplier and do not include the text of the queries. **It would change the conclusion:** if the order of the products stayed stable, simple benchmarks would be enough for comparing.
:::
::: aberto Freshness with isolation in the cloud
The survey by Zhang and colleagues points to data organisation and to scheduling resources between the workloads as research directions [@zhang2024]. **Question:** given a limit on delay, what is the smallest loss of transaction throughput? **Data:** a public mixed workload, such as the one that joins TPC-C and TPC-H over the same tables [@cole2011]. **Threat:** synthetic mixed workloads inherit the defects of both source benchmarks.
:::
::: aberto Proving the three-overhead conjecture
Athanassoulis and colleagues say that the proof calls for a theoretical model of the overheads [@athanassoulis2016, p. 462]. The theorem in this lesson covers a tiny case: no copies, no compression and two operations. **Question:** how far does the inequality go when you allow extra memory $m$? **A result that would change the conclusion:** a structure with a constant ceiling on all three costs.
:::

## How to keep studying
Read in this order: the overview by Chaudhuri and Dayal, for the vocabulary; the study by Abadi, Madden and Hachem, for the method of switching off one part at a time; and the Redshift one, to unlearn the standard benchmarks. Redo the TPC-C sum with your own company's numbers. It usually fits in a spreadsheet and changes the conversation.
