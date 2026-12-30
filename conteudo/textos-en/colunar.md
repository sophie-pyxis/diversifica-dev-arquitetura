# ideia
## A file is a queue, and the table has to fit into it
A table has two dimensions. A file has one: it is a queue of bytes, from first to last. Every way of storing a table answers the same question: in what order do the cells join the queue? Abadi's thesis opens with this observation and names the two obvious paths, row after row or column after column [@abaditese2008, p. 3].

::: definicao Layouts by row, by column and by group
Take a table with $n$ rows and $c$ columns, and let $x_{i,j}$ be the cell in row $i$ and column $j$.

In the **row** layout, $x_{i,j}$ comes before $x_{k,l}$ when $i < k$, or when $i = k$ and $j < l$.

In the **column** layout, $x_{i,j}$ comes before $x_{k,l}$ when $j < l$, or when $j = l$ and $i < k$.

In the **row group** layout, the table is cut into slices of $g$ rows. The slices follow one another, and inside each slice the column layout applies.
:::

The third layout contains the other two. With $g = 1$, each slice is a row, and it becomes the first. With $g = n$, there is a single slice, and it becomes the second. The group size is therefore a dial that runs from one extreme to the other. Parquet uses this middle layout.

```svg alt="Three strips with the same eighteen values. In the first, a, b and c alternate; in the second, each letter forms one block; in the third there are two groups, each with one block per letter" legenda="Each square is a value and each letter is a column. To add up column a, follow the blue squares: scattered in the first strip, together in the second, in two pieces in the third."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="28" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">by row</text><rect x="14.0" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="23.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="34.6" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="43.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="55.2" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="64.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="75.8" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="84.8" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="96.4" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="105.4" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="117.0" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="126.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="137.6" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="146.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="158.2" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="167.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="178.8" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="187.8" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="199.4" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="208.4" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="220.0" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="229.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="240.6" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="249.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="261.2" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="270.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="281.8" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="290.8" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="302.4" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="311.4" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="323.0" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="332.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="343.6" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="352.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="364.2" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="373.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><text x="14" y="106" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">by column</text><rect x="14.0" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="23.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="34.6" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="43.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="55.2" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="64.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="75.8" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="84.8" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="96.4" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="105.4" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="117.0" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="126.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="137.6" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="146.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="158.2" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="167.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="178.8" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="187.8" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="199.4" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="208.4" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="220.0" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="229.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="240.6" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="249.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="261.2" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="270.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="281.8" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="290.8" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="302.4" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="311.4" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="323.0" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="332.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="343.6" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="352.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="364.2" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="373.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><text x="14" y="184" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">by row group</text><rect x="14.0" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="23.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="34.6" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="43.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="55.2" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="64.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="75.8" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="84.8" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="96.4" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="105.4" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="117.0" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="126.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="137.6" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="146.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="158.2" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="167.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="178.8" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="187.8" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="205.4" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="214.4" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="226.0" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="235.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="246.6" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="255.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="267.2" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="276.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="287.8" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="296.8" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="308.4" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="317.4" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="329.0" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="338.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="349.6" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="358.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="370.2" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="379.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><text x="107" y="244" fill="#a9b7c6" font-size="15" text-anchor="middle">group 0</text><text x="298" y="244" fill="#a9b7c6" font-size="15" text-anchor="middle">group 1</text></svg>
```

All three orders hold the same information. No cell vanishes or appears. What changes is the **neighbourhood**: which values sit side by side. Neighbourhood matters for two reasons. Disk, network and memory deliver bytes in continuous pieces, so whatever sits next to the thing you want comes cheaply. And a compressor exploits likeness between neighbours.

## The middle layout was born in memory, not in files
In 1985 a proposal called DSM split the table into one relation per attribute, to avoid reading what the query does not ask for. The cost showed up later: joining the parts of each record back together [@ailamaki2001, p. 169].

In 2001 Ailamaki and colleagues looked at another bottleneck, the path between memory and processor. They kept the same rows on each disk page and rearranged only the inside of the page, with the values of each attribute together. They called the layout **PAX**. Disk reads did not change at all. Even so, selection queries and updates in memory ran 17% to 25% faster, and the time the processor spent waiting for data fell by at least 75% compared with the row page [@ailamaki2001, p. 169].

That result separates two ideas that usually arrive stuck together. Reading less from disk is one gain. Making better use of each piece that reaches the processor is another. PAX delivers the second without the first.

The row group in Parquet and in ORC is PAX on a larger scale [@zeng2023, p. 150]. The page of a few kilobytes became a slice of many megabytes. With pieces that size, each column chunk is already a continuous read, and the layout starts to give both gains.

Zukowski's thesis took the generalisation further: a table can be split into groups of columns, and each group becomes a set of PAX blocks. The column layout and pure PAX are special cases of that family [@zukowski2009, p. 81].

## From column stores to open files
The commercial idea is old. The C-Store paper, from 2005, already mentions Sybase IQ, Addamark and KDB as column products in use [@stonebraker2005, p. 1]. What C-Store and MonetDB/X100 brought was a set of execution techniques: operating on compressed data and processing values in batches.

The file formats came with Hadoop. First there were two row formats, SequenceFile and Avro. In 2011 came RCFile, by column. Two years later came ORC and, a month after it, Parquet, created by Twitter and Cloudera [@zeng2023, p. 149]. Parquet borrowed PAX and the method of Dremel, from Google, for keeping nested lists and objects in columns [@melnik2010].

The two generations differ in purpose. A column store controls the data and the program that reads it. An open format controls only the data, and many programs read it. That is why it changes slowly: a file written with a new encoding is unreadable to an old reader.

## Four decisions that the names hide
"JSON, Avro or Parquet" looks like a choice between three things of the same kind. It is four independent decisions, and each format is one combination of them.

| Decision | JSON by row | Avro | Parquet |
|---|---|---|---|
| How a value is written | text | binary | binary |
| Where the schema lives | nowhere; the names repeat | in the file header | in the file footer |
| Order of the cells | by row | by row | by column, in groups |
| Unit that is compressed | whatever the writer chooses | block of records | page of one column |

Separating the decisions avoids a common misdiagnosis. Someone who swaps JSON for Parquet and sees the file shrink tends to credit the columns. But four things changed at once. The prediction part measures them one at a time.

The separation also explains a 2011 result on Hadoop. Moving from text to a binary format, without changing the order, already gave about three times the performance. The column format came afterwards and added another gain, of an order of magnitude on the jobs studied [@floratou2011, p. 419].

## "Columnar database" means two things
There is a confusion of vocabulary that gets in the way of searches, job adverts and decisions. Systems such as HBase are called columnar NoSQL, or wide-column stores. In them, each value has a coordinate: row key, column family, column and timestamp. The row key is the way in, and the system serves to read and write single rows among billions [@santos2019, p. 9-14].

That is almost the opposite of Parquet, which serves to scan many rows of a few columns. The kinship lies in the name and in the idea of grouping columns, and not in the workload each one serves.

Brazilian research shows both sides. A master's dissertation at the University of Brasília moved a bank's management results calculation to HBase, with three column families, one per source table. The process went from about 30 hours to nearly two and a half [@santos2019, p. 35]. The comparison changes many things at once: database, machines, parallelism and table design. It does not isolate the effect of the layout, and the author does not claim that it does. Another, at the University of São Paulo, adapted a standard analytical benchmark to HBase, precisely because the existing ones had been made for centralised relational databases [@scabora2016].

When someone says "let's use a columnar database", ask: to fetch one row by its key, or to add up a whole column? The answer separates the two meanings.

# imagine
## What the cards and sheets teach, and where they stop
The analogy is right on three points. The sheets work only if they all keep the **same order** of people: the third line of every sheet is the same person. That is how a column format rebuilds the record, by position, without repeating an identifier on each sheet. It is also right about the cost of putting one card together, which means opening every sheet. And it is right about a less visible detail: if a person leaves the club, every sheet has to change in the same place.

It misleads on two points. The first is scale. At the club, opening a sheet costs about the same as opening a card. In a computer, the cost of **going to fetch** and the cost of **carrying back** are separate, and over a network the first can dominate. The run part does that sum.

The second is that the sheets in the analogy do not shrink. A sheet of cities with the word Leeds 900 times has 900 lines. In the file, it becomes one word and one count. That difference, and not the number of sheets, accounts for most of the number that surprised you in the prediction.

The analogy also hides the row group. A club with ten million people would not use a sheet of names ten million lines long. It would use a bundle of sheets for each block of members, with an index on the last page. That bundle is the group, and that index is the footer.

# preveja
## Three predictions that tend to fail
The first bad prediction is proportional: "I read one column out of three, so I read a third". It assumes that the columns weigh the same. In the lesson's example, `amount` has 618 bytes and `id` has 8,425. The fraction read depends on the **weight** of the columns requested, and not on how many there are.

The second gives all the credit to the columns. The third gives all the credit to the binary format. The experiment below changes one decision at a time and leaves both behind.

::: experimento One step at a time, from JSON to Parquet
The same 900 orders are written in five ways. Before you run it, take a guess: does writing the numbers in binary, by row and without names, take more or less space than Parquet without a dictionary?
```python rodar
import json
import struct
import pyarrow as pa
import pyarrow.parquet as pq

n = 900
columns = {
    "id": list(range(n)),
    "city": ["Leeds"] * n,
    "amount": list(range(9)) * 100,
}
table = pa.table(columns)
rows = table.to_pylist()

text = "\n".join(map(json.dumps, rows))
lists = json.dumps(columns)
packed = b"".join(struct.pack("<qI5sq", r["id"], 5, r["city"].encode(), r["amount"]) for r in rows)


def written(name, **options):
    pq.write_table(table, name, compression="none", **options)
    group = pq.ParquetFile(name).metadata.row_group(0)
    return [group.column(i).total_compressed_size for i in range(3)]


plain = written("plain.parquet", use_dictionary=False)
codes = written("codes.parquet")
print("JSON by row, names repeated:  ", len(text))
print("JSON by column, names once:   ", len(lists))
print("binary by row, without names: ", len(packed))
print("Parquet without a dictionary:", sum(plain), plain)
print("Parquet with a dictionary:", sum(codes), codes)
```
:::

Read from top to bottom.

- **The repeated names and punctuation** cost more than half of the JSON. Writing the names once, still as text, goes from 37,689 to 15,220 bytes.
- **Fixed-width binary** takes 22,500 bytes. That is *more* than the text by column. A small number such as 7 takes one character as text and eight bytes as a 64-bit integer.
- **Swapping rows for columns**, with nothing else, barely changes the total: 22,699 against 22,500. The difference is headers.
- **The codes** bring the file down to 9,117 bytes. The codes depend on the columns, because only a whole column has few distinct values.

```svg alt="Four bars with the file size and, in green, what the sum has to read: 37,689, 22,500, 7,275 and 618 bytes" legenda="The grey bar is the file; the green one is what the sum reads. Swapping rows for columns does not shrink the file: it shrinks the green part. The dictionary shrinks both."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="14" y="12" width="14" height="14" rx="3" fill="#475569" stroke="none"/><text x="34" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">whole file</text><rect x="190" y="12" width="14" height="14" rx="3" fill="#34d399" stroke="none"/><text x="210" y="24" fill="#34d399" font-size="15" text-anchor="start">read for the sum</text><text x="14" y="54" fill="#e6edf3" font-size="15" text-anchor="start">JSON by row</text><rect x="14" y="61" width="263.8" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="61" width="263.8" height="16" rx="3" fill="#34d399" stroke="none"/><text x="281.8" y="74" fill="#e6edf3" font-size="15" text-anchor="start">37,689 read</text><text x="14" y="100" fill="#e6edf3" font-size="15" text-anchor="start">binary by row</text><rect x="14" y="107" width="157.5" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="107" width="157.5" height="16" rx="3" fill="#34d399" stroke="none"/><text x="175.5" y="120" fill="#e6edf3" font-size="15" text-anchor="start">22,500 read</text><text x="14" y="146" fill="#e6edf3" font-size="15" text-anchor="start">Parquet, no dictionary</text><rect x="14" y="153" width="158.9" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="153" width="50.9" height="16" rx="3" fill="#34d399" stroke="none"/><text x="176.9" y="166" fill="#e6edf3" font-size="15" text-anchor="start">7,275 read</text><text x="14" y="192" fill="#e6edf3" font-size="15" text-anchor="start">Parquet, dictionary</text><rect x="14" y="199" width="63.8" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="199" width="4.3" height="16" rx="3" fill="#34d399" stroke="none"/><text x="81.8" y="212" fill="#e6edf3" font-size="15" text-anchor="start">618 read</text></svg>
```

The conclusion has two parts. Changing the order of the cells does not compress. It grants two *permissions*: to read one piece of the file, and to apply a code that works only among similar values. The smaller size comes from the code.

## Binary does not mean small
The intuition that a binary format is always smaller also fails outside this example. Viotti and Kinderkhedia compared 13 JSON-compatible binary specifications on real documents from the SchemaStore collection, which holds more than 400. Those that do without a schema, such as BSON and MessagePack, lost to compressed JSON on the median and on the average. Those that use a schema, such as Avro and Protocol Buffers, won. Compressed and in a sequential format, they won in every case tested [@viotti2022, p. 1].

The reason is the same as in the first step. What weighs in a small JSON document is the names and the structure. A binary format without a schema still carries the names. An ordinary compressor already removes much of that repetition. Only the schema, known to both sides, makes it possible not to write the names.

One example from the study gives a sense of scale. For a configuration file of 1,159 bytes in JSON, Avro produced 201 bytes and BSON 1,295 [@viotti2022, p. 92]. It is a single document, with a lot of repetition, and does not stand for an average.

::: limite What this evidence does not say
The study measures **size**, not speed. The documents are configuration files, usually one per file. A file with millions of identical events has different statistics: the compressor sees repetition between records. For that case, measure with your own data.
:::

# rodar
## The largest possible gain is a division, and you can do it beforehand
Call $w_j$ the average width, in bytes, of column $j$ once encoded, and $Q$ the set of columns the query asks for. The width of the row is $W = \sum_j w_j$, and that of the requested columns is $w_Q = \sum_{j \in Q} w_j$. To scan $n$ rows, the row layout reads $nW$ bytes and the column layout reads $n w_Q$. The ratio between them is

$$ \frac{nW}{n\,w_Q} = \frac{W}{w_Q} $$

It does not depend on $n$. If the query asks for a fraction $1/N$ of the bytes, the ceiling on the reading gain is $N$. Harizopoulos and colleagues reached this limit with two engines written from scratch, alike in everything but the order on disk: the advantage of columns tends to 1 when the query asks for every attribute and reaches $N$ when it asks for an $N$th of the row [@harizopoulos2006, p. 488].

This is the first sum to do when choosing a format. For the reports in the architecture part, with 3 of 50 columns of similar weight, the ceiling is $50/3 \approx 16.7$. If the three requested columns are long texts and the other 47 are codes, the ceiling may be 2.

## When the ceiling is out of reach: requests and waiting
Reading $w_Q$ bytes scattered over many pieces does not cost the same as reading them together. Suppose a storage medium with a wait $L$ per request and a bandwidth $B$. Requests are made in series, and the query needs $p$ pieces. Reading the whole row file takes one request.

::: teorema The turning point between rows and columns
With requests in series, the column layout is faster exactly when
$$ n > \frac{(p-1)\,L\,B}{W - w_Q} $$
:::
::: demonstracao
The time by row is $L + nW/B$. The time by column is $pL + n w_Q/B$. Columns win when $pL + n w_Q / B < L + nW/B$. Rearranging, $(p-1)L < n(W - w_Q)/B$. Since $W > w_Q$ whenever some column is left out, dividing by $(W-w_Q)/B$ preserves the inequality and gives the result. The model and the proof belong to this lesson.
:::

An example with made-up numbers: a row of 400 bytes, a query that asks for 24, three columns in eight row groups, so $p = 24$. With $L = 30$ ms and $B = 1000$ MB/s, the turning point is

$$ n = \frac{23 \times 0.03 \times 10^9}{376} \approx 1.8 \text{ million rows} $$

Below that, reading the whole row file would be faster, even though it brings almost 17 times more bytes. The numerator holds the product $LB$, which is how much the medium could have delivered while you waited. On a local disk it is small. On object storage, the subject of [aula:objeto], it reaches tens of megabytes.

::: experimento The same table, two places
A 1,000 MB file with 50 columns of 20 MB. Change the wait, the bandwidth and the number of chunks.
```python rodar
def time_ms(requests, megabytes, wait_ms, mb_per_s):
    return requests * wait_ms + megabytes / mb_per_s * 1000


def compare(wait_ms, mb_per_s, chunks):
    by_row = time_ms(1, 1000, wait_ms, mb_per_s)
    for k in (1, 3, 10, 25, 50):
        in_series = time_ms(k * chunks, k * 20, wait_ms, mb_per_s)
        winner = "column" if in_series < by_row else "row"
        print(f"  {k:2} columns: {in_series:8.0f} ms  {winner}")
    print(f"  file by row: {by_row:.0f} ms")


print("local disk, 0.1 ms and 2000 MB/s, 8 chunks")
compare(0.1, 2000, 8)
print("network, 30 ms and 1000 MB/s, 8 chunks")
compare(30, 1000, 8)
print("network, 30 ms and 1000 MB/s, 1 chunk")
compare(30, 1000, 1)
```
:::

On the local disk, columns win until almost every column is requested. On the network, with eight chunks per column, they already lose at ten columns. With one chunk per column, the turning point moves to about 21. The data and the query are the same.

```svg alt="Chart of time against the number of columns requested. The line for the row file is flat; the one for eight chunks per column crosses it near 4 columns and the one for a single chunk near 21" legenda="Height is the time on the network of the example, with requests in series. The yellow dots mark where columns stop winning: near 4 columns with 8 chunks, near 21 with 1 chunk."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M50 20v190h330" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 92h320" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M50 210L88 31" stroke="#f472b6" stroke-width="3" stroke-dasharray="7 4" fill="none"/><path d="M50 210L255 26" stroke="#34d399" stroke-width="3" fill="none"/><circle cx="75" cy="92" r="6" fill="#facc15"/><circle cx="182" cy="92" r="6" fill="#facc15"/><text x="372" y="83.55" fill="#6aaeff" font-size="15" text-anchor="end">file by row</text><text x="94" y="38" fill="#f472b6" font-size="15" text-anchor="start">8 chunks</text><text x="210" y="150" fill="#34d399" font-size="15" text-anchor="start">1 chunk per column</text><text x="114.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">10</text><text x="178.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">20</text><text x="242.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">30</text><text x="306.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">40</text><text x="370.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">50</text><text x="215" y="252" fill="#a9b7c6" font-size="15" text-anchor="middle">columns requested, out of 50</text></svg>
```

Real readers escape the worst case in two ways: they make many requests at once, and they merge neighbouring ranges into a single request. With perfect parallelism, the wait is paid once, and columns win again. The serial model serves as a warning: anyone reading column by column in a loop, one request at a time, is on the bad side of the chart. The study by Zeng and colleagues observed the effect: on S3, reading a Parquet file takes several trips (the length of the footer, the footer and the chunks), and the reading time remains noticeable even with several threads [@zeng2023, p. 156].

## The processor can be the bottleneck too
So far, time has meant reading only. Harizopoulos's model joins the two sides. The rate of rows per second is the smaller of the disk rate and the processor rate:

$$ R = \min(R_{\text{disk}}, R_{\text{cpu}}) $$

The authors sum up the machine in one number, **cpdb**: how many processor cycles go by in the time the disk takes to deliver one byte. The computer in the study had 18 with three disks, and 54 with a single one [@harizopoulos2006, p. 497]. With a high cpdb, the disk is slow relative to the processor. Reading rules, and columns win in proportion to the bytes. With a low cpdb, the processor rules, and the cost of joining values from several columns shows. In their model, rows can have an advantage only when the row is narrow, under 20 bytes, and the processor is the scarce resource [@harizopoulos2006, p. 488].

The model is almost twenty years old, and its value today lies in the question: which resource is scarce on *your* machine? The answer has changed sides several times. In 2023, with NVMe disks, Zeng and colleagues measured a reading time that was negligible next to the decoding time [@zeng2023, p. 156]. On S3, the answer depends on the wait, on the network bandwidth and on how many machines are reading.

## Storing by column and still thinking by row
If the gain came only from bytes read, one file per column would do the job in any database. Abadi, Madden and Hachem tested that hypothesis in 2008, with a commercial row store and C-Store, on the 13 queries of a sales benchmark with 60 million rows in the fact table [@abadi2008].

The row store took 25.7 seconds on average with the traditional design. With one table per column, it took 79.9. With one index per column, 221.2 [@abadi2008, p. 10]. Imitating columns made it three to almost nine times *slower*.

The main cause is concrete. Each single-column table carried, per row, about 8 bytes of header and 4 of identifier, besides the value. A column of integers took 0.7 to 1.1 GB. In C-Store, 240 MB [@abadi2008, p. 9]. Scanning four of those tables cost as much as scanning the whole table. And, to rebuild the row, the database ran expensive joins, because it did not know that the parts were in the same order.

The second experiment is the most instructive. The authors stored whole rows inside C-Store, with only the columns each query needed. The volume read was minimal in both cases. The average time was 4.0 seconds by column and 25.9 with the rows [@abadi2008, p. 9]. More than six times apart, with similar reading. The rest of the gain is in the **execution**.

To find it, they switched the techniques off one by one.

```svg alt="Five bars with the average C-Store time: 4.0 seconds with everything on, 6.4, 7.5, 14.7 and 41.0 with everything off" legenda="Average time of the 13 queries on the same column system. From top to bottom, execution techniques are removed. The data stays in columns in every bar, and the last one is ten times slower."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="15" text-anchor="start">everything on</text><rect x="14" y="33" width="29.3" height="18" rx="3" fill="#34d399" stroke="none"/><text x="49.3" y="48" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">4.0 s</text><text x="14" y="76" fill="#e6edf3" font-size="15" text-anchor="start">without block processing</text><rect x="14" y="83" width="46.8" height="18" rx="3" fill="#6aaeff" stroke="none"/><text x="66.8" y="98" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">6.4 s</text><text x="14" y="126" fill="#e6edf3" font-size="15" text-anchor="start">without the invisible join (blocks on)</text><rect x="14" y="133" width="54.9" height="18" rx="3" fill="#6aaeff" stroke="none"/><text x="74.9" y="148" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">7.5 s</text><text x="14" y="176" fill="#e6edf3" font-size="15" text-anchor="start">without compression or invisible join</text><rect x="14" y="183" width="107.6" height="18" rx="3" fill="#facc15" stroke="none"/><text x="127.6" y="198" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">14.7 s</text><text x="14" y="226" fill="#e6edf3" font-size="15" text-anchor="start">none of it: rows built at the start</text><rect x="14" y="233" width="300.0" height="18" rx="3" fill="#fb8b8b" stroke="none"/><text x="320.0" y="248" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">41.0 s</text></svg>
```

- **Block processing**: applying the operation to a batch of values, instead of calling a function per value.
- **Compression**: besides reading less, operating directly on the code. It gave almost a factor of two on average, and ten on the queries that used the sorted columns.
- **Invisible join**: turning the filter on the dimension into a filter on the key in the fact table.
- **Late materialisation**: putting off building the row until the end of the plan. It gave almost a factor of three, because filters discard most rows before anyone spends time building them [@abadi2008, p. 12].

The first technique has a history of its own. In 2005, MonetDB/X100 showed that the databases of the time used the processor badly because they interpreted the plan row by row. Processing vectors of values from one column made the engine ten to a hundred times faster than earlier technology, in the authors' own benchmark [@boncz2005, p. 1]. The column layout in memory is what makes that loop short and predictable.

With everything off, C-Store started to behave like a row store, although the disk was still laid out by column.

::: experimento Counting without opening
A sorted column with 150,000 values has only 30 runs. The count can be done on the runs. The numbers in brackets are the result and how many steps the loop took.
```python rodar
from itertools import groupby


def build_days():
    return [d for d in range(1, 31) for _ in range(5000)]


days = build_days()
runs = [(v, len(list(g))) for v, g in groupby(days)]


def count_value_by_value(minimum):
    steps = count = 0
    for day in days:
        steps += 1
        count += day >= minimum
    return count, steps


def count_by_run(minimum):
    steps = count = 0
    for day, length in runs:
        steps += 1
        count += length if day >= minimum else 0
    return count, steps


print("value by value:", count_value_by_value(21))
print("by run:", count_by_run(21))
```
:::

Five thousand times fewer steps, with the same result, and nothing was decompressed. That gain does not exist in a file compressed with gzip: there you have to open everything to look at one value. That is why Abadi's thesis argues for an executor designed for columns, rather than an ordinary database with one file per column [@abaditese2008, p. 3].

::: debate Do columns call for a new database?
**Abadi, Madden and Hachem** conclude that, without deep changes to the engine, a row store does not reach the performance of a column store [@abadi2008]. **Bruno**, at Microsoft, disputed this the following year. He agrees that one table per column fails, and for the same reason: the mandatory identifier prevents compression. But he shows that auxiliary structures, built in an ordinary, unmodified database, reproduce many of the gains. He admits limits on more complex queries and predicts that traditional databases would absorb the technique [@bruno2009, p. 1-2].

Both can be right, because they test different things. The first group rejects the generic imitation, one table per column. The second author builds structures designed for the set of queries, such as materialised views. Those were also the best option for the row store in the 2008 study, at 10.2 seconds. The question left over is one of cost: who maintains the structures when the queries change?
:::

# linhas
## The 618 bytes, opened by hand
Line 12 of the program shows 618 bytes for 900 values of 64 bits, which would take 7,200. The specification of the Parquet encodings lets you redo the sum [@parquetenc].

The column has two parts. The **dictionary page** keeps each distinct value once: nine integers of eight bytes, 72 bytes. The **data page** keeps, in place of each value, its position in the dictionary. Nine positions fit in 4 bits, because $2^3 < 9 \le 2^4$. So 900 codes take 450 bytes. The rest is headers, the marks for values that are present and the rounding that the next experiment covers.

In general, a column with $n$ values and $d$ distinct ones, $w$ bytes wide, takes about

$$ d\,w + \frac{n \lceil \log_2 d \rceil}{8} \text{ bytes} $$

against $n w$ without a dictionary. The trade pays off when $d$ is small next to $n$. That is common: in one collection of real data, more than 80% of the integer columns and 60% of the text ones had fewer than one distinct value per hundred rows [@zeng2023, p. 153].

::: experimento Reading the page without the library
The program writes the `amount` column, takes the raw bytes of the data page and undoes the codes by following the specification. The column here does not accept missing values, which is why it has 615 bytes instead of 618.
```python rodar
import pyarrow as pa
import pyarrow.parquet as pq


def varint(data, i):
    value, shift = 0, 0
    while True:
        byte = data[i]
        value |= (byte & 127) << shift
        i, shift = i + 1, shift + 7
        if byte < 128:
            return value, i


def unpack_codes(data, width, total):
    out, i = [], 0
    while len(out) < total:
        header, i = varint(data, i)
        if header & 1:
            size = (header >> 1) * width
            bits = int.from_bytes(data[i : i + size], "little")
            for k in range((header >> 1) * 8):
                out.append(bits >> (k * width) & (2**width - 1))
        else:
            size = (width + 7) // 8
            code = int.from_bytes(data[i : i + size], "little")
            out += [code] * (header >> 1)
        i += size
    return out[:total]


values = list(range(9)) * 100
pq.write_table(
    pa.table({"amount": values}).cast(pa.schema([pa.field("amount", pa.int64(), nullable=False)])),
    "v.parquet",
    compression="none",
)
chunk = pq.ParquetFile("v.parquet").metadata.row_group(0).column(0)
raw = open("v.parquet", "rb").read()
end = chunk.dictionary_page_offset + chunk.total_compressed_size
pages = raw[chunk.data_page_offset : end]
body = pages[-(1 + 2 + 904 * 4 // 8) :]
print("whole column:", chunk.total_compressed_size, "bytes")
print("code width:", body[0], "bits")
print("run header:", varint(body, 1)[0])
codes = unpack_codes(body[1:], body[0], 900)
print("first codes:", codes[:12])
print("back to the values:", codes == values)
```
:::

The first byte of the body is the code width, 4. Then come **runs**, each with a header. The last bit of the header gives the type. If it is 1, packed codes follow, in groups of eight. If it is 0, a single code follows, repeated as many times as the header says. The 127 means: packed, with 63 groups of eight, or 504 codes. A second run brings the ones that are missing. Since groups hold eight codes, 900 becomes 904, and the four left over are ignored.

The byte holding 127 is a **varint**: it uses seven bits per byte for the value and one bit to say whether the number continues. You will meet it again in Avro.

## The dictionary can get in the way, and it did here
The `id` column took 8,425 bytes. With no compression at all, 900 integers take 7,200. Parquet made it *larger*.

The explanation is in the formula above, with $d = n$. The dictionary keeps all 900 values, 7,200 bytes. Then each row keeps a 10-bit code, another 1,125 bytes. The dictionary saved nothing and charged for the codes. A program writing Parquet tries, by default, the dictionary on every column, whatever its type, and gives up only when it passes a limit, 1 MB in the settings studied [@zeng2023, p. 150]. Nine hundred values come nowhere near the limit.

::: experimento Three encodings for the same identifier
Delta encoding keeps the difference between neighbours. Compare the column in order with the same column shuffled.
```python rodar
import io
import pyarrow as pa
import pyarrow.parquet as pq


def column_bytes(values, **options):
    out = io.BytesIO()
    table = pa.table({"id": values})
    pq.write_table(table, out, compression="none", **options)
    group = pq.ParquetFile(out).metadata.row_group(0)
    return group.column(0).total_compressed_size


def three_ways(label, values):
    default = column_bytes(values)
    plain = column_bytes(values, use_dictionary=False)
    delta = column_bytes(
        values,
        use_dictionary=False,
        column_encoding={"id": "DELTA_BINARY_PACKED"},
    )
    print(f"{label}: default {default}, plain {plain}, delta {delta}")


in_order = list(range(900))
mixed = sorted(in_order, key=lambda i: i * 577 % 900)
three_ways("in order", in_order)
three_ways("mixed", mixed)
print("same numbers:", sorted(mixed) == in_order)
```
:::

In order, the column falls from 8,425 to 99 bytes. Shuffled, to 1,305. The other two encodings see no difference between the two, because neither looks at the neighbour. The information that delta encoding exploits is the **order**, and order appears neither in the schema nor in the count of distinct values.

Who chooses well? Zeng and colleagues defend the dictionary as a default, because real data has little variety, and recognise that a selector is missing for when it fails [@zeng2023, p. 155]. BtrBlocks puts the choice at the centre: it takes a sample of each block and tries the candidate encodings [@kuschewski2023]. The price is slower writing, and a format with more cases for every reader to implement.

## How many runs an order produces
Keeping a value and a count pays when the column has few **runs**, that is, stretches of equal values. Sorting the table creates runs. But a table can be sorted in only one way at a time, and the columns compete for that order.

::: teorema A bound on runs under lexicographic order
Sort a table of $n$ rows by columns $1, 2, \dots, c$, in that priority, and let $N_j$ be the number of distinct values in column $j$. Column $i$ has at most $\min(n,\; N_1 N_2 \cdots N_i)$ runs.
:::
::: demonstracao
Consider the prefixes formed by the first $i$ columns. In lexicographic order, rows with the same prefix stay together, in a single stretch. Within the stretch, column $i$ is constant, because it is part of the prefix. So the number of runs in column $i$ does not exceed the number of distinct prefixes, which is at most $N_1 \cdots N_i$. A run has at least one row, so it does not exceed $n$ either.
:::

Add the bound over the columns and the recommendation appears: put the column with the **fewest distinct values** first. It enters every product, so a large $N_1$ spoils all the columns that follow.

::: experimento Six orders for the same table
Twenty thousand orders, with 3 statuses, 40 cities and 2,000 customers. Count the runs over the three columns added together.
```python rodar
import itertools
import random


def runs(table):
    total = 0
    for column in zip(*table):
        total += 1 + sum(a != b for a, b in zip(column, column[1:]))
    return total


def sort_by(table, key_order):
    return sorted(table, key=lambda p: [p[i] for i in key_order])


rng = random.Random(8)
names = ("status", "city", "customer")
sizes = (3, 40, 2000)
lists = [rng.choices(range(t), k=20000) for t in sizes]
orders = list(zip(*lists))
print("unsorted:", runs(orders))
for key_order in itertools.permutations(range(3)):
    placed = sort_by(orders, key_order)
    label = ", ".join(names[i] for i in key_order)
    print(f"{label}: {runs(placed)}")
```
:::

Status, city, customer gives 19,343, the smallest sum. The bound in the theorem for that order is $3 + 120 + 20{,}000 = 20{,}123$. Starting with the customer gives up to 33,081. All the saving comes from the two columns with few values. The third still has almost one run per row in any order that does not favour it.

The rule is good, and not always optimal. Lemire and Kaser proved that, in uniform tables with many values, sorting by columns in increasing cardinality is asymptotically optimal. They also proved that finding the best order of the rows is NP-hard, and that finding the best order of the columns is too [@lemirekaser2011, p. 1-2]. In practice, people use the rule and measure.

There is a tension with another purpose. The same order decides which stretches a query can skip using minimums and maximums, the subject of [aula:parquet]. The column that compresses best may not be the one the filters use.

## What is lost by separating the columns
Compressing column by column has a cost that is seldom mentioned. If the city determines the county, keeping both apart pays twice for the same information. Shannon's entropy measures how much.

The **entropy** $H(X)$ is the smallest average number of bits per value needed to store a long list of independent values with the distribution of $X$.

::: teorema Separating columns never beats the whole row
For columns $X_1, \dots, X_c$ of a row drawn at random,
$$ H(X_1, \dots, X_c) \le \sum_{j=1}^{c} H(X_j) $$
with equality if, and only if, the columns are independent.
:::
::: demonstracao
Let $p(x)$ be the probability of the row $x = (x_1, \dots, x_c)$ and $q(x) = \prod_j p_j(x_j)$ the product of the probabilities of each column. The difference between the two sides is
$$ \sum_j H(X_j) - H(X_1,\dots,X_c) = \sum_x p(x) \log_2 \frac{p(x)}{q(x)} $$
Since $\ln t \le t - 1$, with equality only at $t = 1$,
$$ -\sum_x p(x) \ln \frac{p(x)}{q(x)} = \sum_x p(x) \ln \frac{q(x)}{p(x)} \le \sum_x p(x)\left(\frac{q(x)}{p(x)} - 1\right) \le 1 - 1 = 0 $$
with the sums taken over rows where $p(x) > 0$. So the difference is greater than or equal to zero. It is zero only if $q(x) = p(x)$ in all of them, which is the definition of independence. The result is classical; the proof is written out here so that it can be checked.
:::

::: experimento Shipping date and arrival date
Shipping falls on one of a thousand days. Arrival comes one to seven days later. Compare keeping the two dates apart, together, or the shipping date and the gap.
```python rodar
import random
from collections import Counter
from math import log2


def entropy(values):
    n = len(values)
    return -sum(c / n * log2(c / n) for c in Counter(values).values())


rng = random.Random(8)
shipped = rng.choices(range(1000), k=200000)
gap = rng.choices(range(1, 8), k=200000)
arrived = list(map(sum, zip(shipped, gap)))
apart = entropy(shipped) + entropy(arrived)
together = entropy(list(zip(shipped, arrived)))
print(f"shipped: {entropy(shipped):.2f} bits per row")
print(f"arrived: {entropy(arrived):.2f} bits per row")
print(f"apart: {apart:.2f}   together: {together:.2f}")
print(f"shipped and gap: {entropy(shipped) + entropy(gap):.2f}")
```
:::

Apart, 19.93 bits per row. Together, 12.75. The theoretical value is $\log_2 1000 + \log_2 7 \approx 12.77$. The difference, 7.2 bits per row, is the price of pretending that the dates do not know each other. Keeping the **gap** instead of the second date recovers almost all of it, and still keeps two columns.

Parquet does not do this between columns. In 2006, Raman and Swart proposed coding related columns together, and proved that their method stays within 4.3 bits per row of the entropy [@raman2006, p. 858]. In 2024, Corra returned to the idea for open formats, with the difference from a reference column, and reported savings of 58.3% on a receipt date in the TPC-H benchmark and of 53.7% on a postcode in real data [@corra2024, p. 1].

There is one more piece of information hidden in the table, and it is usually useless: the order of the rows. A relational table is a set, without order. If the $m$ rows are all different, there are $m!$ possible queues for the same set, and storing one of them in particular spends up to $\log_2 m!$ bits. For 900 rows that is 7,540 bits, or 943 bytes. Raman and Swart use that slack: they sort the coded rows and keep differences [@raman2006, p. 858-860]. It is the same reason why sorting before writing a Parquet file usually shrinks it.

## Avro, byte by byte
A record in Avro is written field after field, in schema order, without names and without separators. Integers use a varint with **zigzag**, which alternates positives and negatives (0, −1, 1, −2 become 0, 1, 2, 3) so that small numbers of either sign stay short. Texts carry their length first [@avrospec].

::: experimento One record in nine bytes
The program follows the specification for three fields. Check the output: `0a` is the length 5 in zigzag, and the next five bytes are the letters of Leeds.
```python rodar
def varint(number):
    zigzag = number * 2 if number >= 0 else -number * 2 - 1
    out = bytearray()
    while zigzag > 127:
        out.append(zigzag & 127 | 128)
        zigzag >>= 7
    return bytes(out + bytes([zigzag]))


def text(word):
    data = word.encode()
    return varint(len(data)) + data


schema = [("id", varint), ("city", text), ("amount", varint)]


def record(row):
    return b"".join(write(row[field]) for field, write in schema)


order = {"id": 300, "city": "Leeds", "amount": 45}
print(
    "300 becomes",
    varint(300).hex(" "),
    "and -1 becomes",
    varint(-1).hex(),
)
print("record:", record(order).hex(" "))
print("bytes:", len(record(order)))
everything = b"".join(record({"id": i, "city": "Leeds", "amount": i % 9}) for i in range(900))
print("900 orders:", len(everything), "bytes")
```
:::

The 900 orders take 8,036 bytes, *less* than the 9,117 of Parquet with a dictionary. If the task is to store or send everything, the row format draws level or wins in this example. Parquet wins when the task is to add up one column: 618 against 8,036.

Notice what is missing from the record: nothing in it says that the second field is a city. Without the writer's schema, the bytes are unreadable. That is why an Avro file carries the schema in its header, followed by a sequence of blocks. Each block states how many records it has, its size and, at the end, a 16-byte mark drawn at random for that file [@avrospec]. The mark lets a reader land in the middle of a large file, look for the next mark and start from there. That is how several machines share a row file.

On reading, two schemas apply: the writer's and the reader's. The specification defines how to match them, field by name, with default values and with promotions such as `int` to `long` [@avrospec]. How to use that without breaking anyone is the subject of [aula:evolucao].

## Lists inside columns
JSON accepts a list inside a record. How do you keep in one column the items of an order, if each order has a different number of them? Keeping only the values loses the boundary between orders.

Dremel's solution, adopted by Parquet, attaches two small numbers to each value. The **repetition level** says in which list of the path the value is a continuation, and zero opens a new record. The **definition level** says how far the path exists, and tells apart a missing list, an empty list and a missing item [@melnik2010, p. 332].

```svg alt="On the left, four orders with lists of items; on the right, six entries of the column, each with repetition level r, definition level d and the value" legenda="Read each line on the right. r=0 opens a new order, r=1 continues the list. d says how far the path exists: 0 no list, 1 empty list, 2 missing item, 3 item present."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="14" y="24" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">orders</text><text x="212" y="24" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">item column</text><rect x="14" y="38" width="160" height="62" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="74.0" fill="#e6edf3" font-size="15" text-anchor="start">[tea, bread]</text><rect x="14" y="108" width="160" height="27" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="126.5" fill="#e6edf3" font-size="15" text-anchor="start">[ ] empty list</text><rect x="14" y="143" width="160" height="27" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="161.5" fill="#e6edf3" font-size="15" text-anchor="start">missing</text><rect x="14" y="178" width="160" height="62" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="214.0" fill="#e6edf3" font-size="15" text-anchor="start">[milk, missing]</text><rect x="212" y="38" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="57" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="57" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=3</text><text x="308" y="57" fill="#e6edf3" font-size="15" text-anchor="start">tea</text><path d="M176 51h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="73" width="174" height="27" rx="5" fill="#17202c" stroke="#475569"/><text x="222" y="92" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">r=1</text><text x="264" y="92" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=3</text><text x="308" y="92" fill="#e6edf3" font-size="15" text-anchor="start">bread</text><path d="M176 86h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="108" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="127" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="127" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=1</text><text x="308" y="127" fill="#a9b7c6" font-size="15" text-anchor="start">empty</text><path d="M176 121h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="143" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="162" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="162" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=0</text><text x="308" y="162" fill="#a9b7c6" font-size="15" text-anchor="start">missing</text><path d="M176 156h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="178" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="197" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="197" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=3</text><text x="308" y="197" fill="#e6edf3" font-size="15" text-anchor="start">milk</text><path d="M176 191h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="213" width="174" height="27" rx="5" fill="#17202c" stroke="#475569"/><text x="222" y="232" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">r=1</text><text x="264" y="232" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=2</text><text x="308" y="232" fill="#a9b7c6" font-size="15" text-anchor="start">missing</text><path d="M176 226h32" stroke="#64748b" stroke-width="2"/><text x="200" y="262" fill="#a9b7c6" font-size="15" text-anchor="middle">r=0 opens a new order</text></svg>
```

::: experimento Taking apart and putting back
Four orders: one with two items, one with an empty list, one without a list and one with a missing item. The last line shows what would be left without the levels.
```python rodar
def take_apart(orders):
    column = []
    for order in orders:
        if order is None:
            column.append((0, 0, None))
        elif not order:
            column.append((0, 1, None))
        for i, item in enumerate(order or []):
            level = 2 if item is None else 3
            column.append((0 if i == 0 else 1, level, item))
    return column


def put_back(column):
    orders = []
    for repeats, defined, item in column:
        if repeats == 0:
            orders.append(None if defined == 0 else [])
        if defined >= 2:
            orders[-1].append(item)
    return orders


orders = [["tea", "bread"], [], None, ["milk", None]]
column = take_apart(orders)
for repeats, defined, item in column:
    print(f"r={repeats} d={defined} {item}")
print("came back the same:", put_back(column) == orders)
print("without levels:", [item for _, _, item in column if item])
```
:::

::: teorema The encoding loses nothing
For an optional list of optional items, `put_back(take_apart(P)) = P` for every sequence $P$ of orders.
:::
::: demonstracao
Each order produces at least one entry, and its first entry, and only that one, has $r = 0$. So the zeros mark exactly the starts of the orders, and it remains to prove the result for one order. There are three cases. A missing order produces only $(0, 0)$, and `put_back` returns missing, because no other case produces $d = 0$. An empty list produces only $(0, 1)$, and `put_back` opens a list and adds nothing, because $d < 2$. A list with $k \ge 1$ items produces $k$ entries in the same order, all with $d \ge 2$. The first opens the list, and each one adds its item, present if $d = 3$ and missing if $d = 2$. In all three cases the order comes back the same.
:::

The Dremel paper states the general result, for any depth, and leaves the proof out for lack of space [@melnik2010, p. 332]. Try to extend it: the induction is on the depth of the path.

ORC keeps something else: for each list, its length, and for each optional field, a presence bit. The trade is clear. With levels, reading a field needs only its own column, but the information about the parents is repeated in every child. With lengths, nothing is repeated, and reading also needs the columns of the parents [@melnik2020, p. 3467-3468].

# quebre
## JSON accepts more than you imagine
The error in the short part, a number in quotes, is the most visible because it raises an exception. Three others pass in silence, and all three are either foreseen by the standard or tolerated by libraries.

::: experimento Three losses without an error message
Read the same integer with and without conversion to binary64, an object with a repeated name and a value that the standard forbids.
```python rodar
import json

original = '{"account": 9007199254740993, "amount": 0.1}'
in_python = json.loads(original)
in_binary64 = json.loads(original, parse_int=float)
print("exact integer:", in_python["account"])
print("as binary64:", int(in_binary64["account"]))
print("loss:", in_python["account"] - int(in_binary64["account"]))

repeated = '{"amount": 30, "amount": 45}'
print("last name wins:", json.loads(repeated))
print(
    "every pair:",
    json.loads(repeated, object_pairs_hook=list),
)
print(
    "outside the standard, and accepted:",
    json.loads('{"amount": NaN}'),
)
```
:::

**Large integers.** RFC 8259 lets each program limit the precision of numbers. It recommends counting only on binary64, the most common floating-point format, in which integers are exact between $-(2^{53}) + 1$ and $2^{53} - 1$ [@rfc8259]. Python reads the exact integer. A language that keeps every number in binary64 returns a different one, one unit lower. If the number identifies an account, it is somebody else's account. The usual remedy is to send long identifiers as text, with the type declared in the contract.

**Repeated names.** The standard says that names *should* be unique. When they are not, behaviour is unpredictable: many programs keep the last, others raise an error, others return them all [@rfc8259]. Two systems that disagree about which `amount` counts are also a security problem, because one may check the first and the other pay the second.

**NaN and infinity.** The grammar does not allow them [@rfc8259], and the Python library accepts them by default. The file you produced without an error may be refused by whoever receives it.

Avro and Parquet close all three doors in the same way: the type is in the schema, and each field appears once. That does not make the data correct. A negative `amount` is still a valid integer.

## Fetching one row from a column file
A frequent design mistake is to serve a detail screen, which shows one record, straight from Parquet files meant for reports.

::: experimento How much you open to read one row
A table of 100,000 rows and eight columns of integers. The program reads, in the header of the first page of each column, how many bytes have to be opened to reach one row.
```python rodar
import io
import pyarrow as pa
import pyarrow.parquet as pq


def page_size(raw, start):
    # The second header field is the size, as a varint.
    i, value, shift = start + 3, 0, 0
    while True:
        value |= (raw[i] & 127) << shift
        if raw[i] < 128:
            return value >> 1
        i, shift = i + 1, shift + 7


def build(n):
    return pa.table({f"c{i}": [(j * 7919 + i) % 99991 for j in range(n)] for i in range(8)})


table = build(100000)
for rows in (20000, 2000, 200):
    out = io.BytesIO()
    pq.write_table(
        table,
        out,
        compression="none",
        use_dictionary=False,
        max_rows_per_page=rows,
        write_batch_size=200,
    )
    raw = out.getvalue()
    group = pq.ParquetFile(out).metadata.row_group(0)
    opened = sum(page_size(raw, group.column(i).data_page_offset) for i in range(8))
    print(f"{rows:5} rows per page: open {opened:7} bytes")
print("the requested row has", 8 * 8, "bytes of data")
```
:::

With 20,000 rows per page, 1.28 million bytes are opened to get 64. The ratio between what is read and what was wanted is called **read amplification**, and here it is 20,000 times. Pages of 200 rows cut it to 200 times. The price is more headers.

For a long time this was treated as a natural weakness of columns. A 2025 study disputes it. By adjusting the page size and other options, the same Parquet became more than 60 times faster at random reads than with the default options, on an NVMe disk [@pace2025, p. 1]. The dictionary was one of the villains: with it on, on random data, performance fell to 2% of the ideal [@pace2025, p. 9]. The authors are the creators of a competing format, Lance, which calls for caution about the part where Lance wins. But the result about Parquet works against their interest, and is more convincing for it.

On object storage the sum is different. The same paper measures that reads smaller than about 100 KB get no faster on S3 [@pace2025, p. 1]. Shrinking the page below that saves bytes and does not save time.

## Writing one row at a time
The column layout exists only once there are several rows to lay out. Writing record by record undoes the format.

::: experimento The cost of the footer
First, 100 rows with more and more columns. Then 1,000 rows of three columns, in smaller and smaller groups.
```python rodar
import io
import pyarrow as pa
import pyarrow.parquet as pq


def measure(columns, rows, per_group):
    table = pa.table({f"c{i:04}": list(range(rows)) for i in range(columns)})
    out = io.BytesIO()
    pq.write_table(
        table,
        out,
        compression="none",
        row_group_size=per_group,
    )
    raw = out.getvalue()
    footer = int.from_bytes(raw[-8:-4], "little")
    return len(raw), footer


for columns in (10, 100, 1000):
    total, footer = measure(columns, 100, 100)
    print(f"{columns:4} columns: footer {footer:7} of {total:7} bytes")
print()
for per_group in (1000, 100, 10, 1):
    total, footer = measure(3, 1000, per_group)
    print(f"{per_group:4} rows per group: {total:7} bytes")
```
:::

With one group per row, the file has 624,000 bytes instead of 29,000, 21 times more. Each group repeats, for each column, address, size, encoding and statistics. With one row per group, the description weighs more than what it describes. It is the row layout at the cost of the column layout.

The usual way out is the one C-Store already proposed: a small area that accepts writes, a large area optimised for reading, and a process that moves the data in batches from one to the other [@stonebraker2005, p. 2]. On a data platform, the first area is often played by a row format, such as Avro, or by a log. The sibling problem, of many small files, is in [aula:particao].

The first half of the output shows another failure. The footer grows with the number of columns, about 200 bytes per column in each group, even if the query asks for one. Zeng and colleagues measured the time to read ten columns from tables with up to ten thousand. The time to interpret the footer grew almost in a straight line with the width of the table, because the footer has to be read from start to finish [@zeng2023, p. 157]. Tables that wide exist: they hold the features used to train models. For them, the phrase "columns read only what you ask for" stops being true of the metadata.

## Whoever writes pays, and whoever reads gains
The process that moves data from one area to the other looks like a detail. In practice it is where two teams tend to quarrel, because the work falls on one and the benefit on the other. The scene is composite and fictional, with made-up numbers.

A company runs 64 wind turbines. The program on each one, maintained by Adauto's team, writes one line of JSON per second. That is 5,529,600 lines a day, close to 1.66 GB. Keiko, who studies how the wind farm performs, uses 3 of the 40 fields. Her monthly report reads 49.8 GB to use a small part of it. In Parquet, the three columns would add up to about 2 GB.

She writes to Adauto: "you need to write Parquet". He answers: "the file is fine, it's your report that is heavy". Three weeks go by.

### What each of them is protecting
Adauto thinks about the small hours. When a turbine stops at 3 am, the person on call opens the file in any editor and reads the last line. If the power fails, one second is lost. With Parquet, the program would have to gather rows in memory before writing. One file per hour risks losing up to an hour, the very one that would explain the stop. One file per minute gives 92,160 files a day, and undoes Keiko's gain.

Keiko thinks about the end of the month. The report takes the whole morning, and she is the one the board chases. She has already asked twice and was told that something else came first.

Neither is wrong about the format: each chose for **their own** reading. And Keiko's sentence has a flaw she doesn't notice. "You need to" describes a gain that is hers alone.

### What is known about one person's work and another's gain
Leysia Palen and Jonathan Grudin studied why shared electronic calendars failed in companies in the 1980s and caught on in the 1990s. The first obstacle was this one: each person worked more to keep the calendar up to date, and the gain went to whoever arranged the meetings [@palen2003, p. 21 of the PDF].

Many people thought that only an order from above would solve it. In the two companies studied, use reached at least 75% without an order. What changed, according to the study, was that the extra work shrank and the program gained features that also served the person filling it in, such as appointment reminders [@palen2003, p. 10, 20 and 21 of the PDF].

These are two technology companies, with interviews and questionnaires answered by those who chose to, and the study itself warns that other tools may not follow the pattern. The bridge between a calendar and a turbine's file is made by this lesson. It suggests two questions before any format: **how does the extra work shrink, and what does the person who writes start to gain?**

### The conversion needs an owner
| Design | Who works more | What is lost |
|---|---|---|
| The turbine writes Parquet | Adauto's team | up to an hour of records in a power cut |
| Everything stays in JSON | Keiko, every month | the morning of the report, and the chance to ask new questions |
| The turbine writes JSON; every hour, a program converts it | whoever looks after the program | two copies, and up to an hour of delay |

The third is the familiar technical route. The question that stalls the meeting comes afterwards: who looks after the program? Adauto says he never asked for any of this. Keiko says she doesn't know how to run a service. Their manager suggests "we'll look at that later", which is how programs with no owner are born.

Keiko changes the proposal. The program stays with her team, since her team is the one that gains. It also sends an alert when a turbine goes ten minutes without a line, something Adauto's team finds out today by opening 64 files. In return she asks for one thing only: two weeks' notice before a field changes its name or its unit.

The cost is in plain view. The JSON is kept for 15 days, about 25 GB, so that a failed conversion loses nothing. That is why nobody is woken when it fails: the report is late until 10 am, and Keiko has accepted that in writing. And her team, three people, now has a service to maintain, which will cost some study she would have liked to do.

::: exercicio Ask for work whose gain is yours
A team that doesn't report to you needs to change what it writes, and you are the one who gains. Write the request in up to seven sentences.
:::
::: solucao
One version: "Hi, Adauto. I read 49.8 GB a month to use three fields, and it takes my morning. The gain from this change is mine, so the conversion stays with my team, and the turbine goes on writing as it does today. I understood that the last readable line at 3 am is what you can't lose; is that right? The program can alert you when a turbine goes silent for ten minutes. What I need from you is two weeks' notice before a field changes. Does that fit, or does it weigh on something I am not seeing?"

**Marking, from 0 to 5.** Says whose gain it is (1). Shows an understanding of what the other person protects, and asks whether it is right (1). Takes on part of the work (1). Offers something that serves the other person, not any old favour (1). Asks for one small, checkable thing, with room for a no (1).
:::

**One step up.** Faced with "the wrong format", a principal asks who reads, who writes and who pays for the passage from one to the other. A director notices that Adauto is measured by stopped turbines and Keiko by delivered reports. Nobody is measured by the data that crosses the two areas, and that is why the conversion went three weeks without an owner.

## Compressing twice does not always help
After the light codes, formats usually apply a general compressor, such as Snappy or Zstd. The habit dates from when the disk was the bottleneck. Three recent studies show that the effect depends on who waits for whom.

| Study | Where | What they measured |
|---|---|---|
| Zeng and others (2023) | processor, several disks | Zstd sped up the scan only on slow disks; on NVMe, it slowed it down |
| Kuschewski and others (2023) | reading from S3 on a 100 Gbit/s network | Parquet with Zstd used 24.8 Gbit/s of the network and cost 1.77 times the scan of the proposed format |
| Luo and others (2026) | graphics card, one to four disks | compressing only when it saves at least 10% helped, but only with four disks |

In the first, the file fell from 34 to 25 MB, and the reading saved did not pay for the work of opening it [@zeng2023, p. 156]. The second explains a measuring trap. Parquet with Zstd opened data at more than 50 GB per second in memory, well above the network's 12.5. It looked as if the network were the limit. But that rate counts bytes **after** they are opened. To fill the network, what matters is the rate in **compressed** bytes, which is the first divided by the compression ratio [@kuschewski2023, p. 11-12]. A format that compresses five times has to open five times faster than the network.

On the graphics card, Zeng and colleagues saw the opposite of what they had seen on the processor: Zstd *improved* the scan, because the transfer dominated [@zeng2023, p. 159]. Luo and colleagues found that the effect depends on the number of disks [@luo2026, p. 3].

The rule that survives all three is conditional: compress more when the transfer is the bottleneck, and less when the processor is. For archiving, where you read little and pay per month stored, the criterion is different, the price of the space.

## Text is slow, but not as slow as people say
"JSON is slow" usually comes without a number. Langdale and Lemire showed a complete parser, which validates the text, processing gigabytes per second on a single core. On a file of messages, it read at 2.2 GB per second, against 0.8 and 1.0 for two competitors known for speed [@langdale2019, p. 17]. Several popular libraries were more than ten times behind [@langdale2019, p. 18].

Two lessons. First, the distance between two JSON libraries can be larger than the distance between JSON and a binary format. Change the library before changing the format, if reading the text is the measured bottleneck. Second, the underlying limit remains: a JSON reader has to go through every byte to find the separators. No reading speed gives it permission to skip a column.

## What to distrust in a format benchmark
- **Uniform synthetic data.** Benchmarks such as TPC-H generate uniform values. Fewer than 5% of the real columns studied were like that [@zeng2023, p. 152-153]. Uniform data hides the gain of the dictionary and of the runs.
- **Format confused with library.** Zeng and colleagues measured one version of the Arrow library in C++. Another library, on the same file, gives another number. Luo and colleagues attribute to configuration what had been said of the format [@luo2026, p. 1].
- **System compared with system.** Abadi and colleagues avoided comparing different databases, and took a single one apart [@abadi2008, p. 8]. Even there, the order in which techniques are switched off affects the credit each one gets. Late materialisation went last, when the others were already gone. The factor of almost three is its effect *in that position*. This caveat belongs to the lesson.
- **Author of the benchmark and of the format.** BtrBlocks and Lance were evaluated by those who created them. That does not invalidate them, and it calls for independent repetition.

# agora
## Exercises, from arithmetic to proof
::: exercicio 1. Count the bytes
A table has 10 million rows and 50 columns of 8 bytes, without compression. A report adds up three of them. How many bytes does each layout read, and what is the ratio?
:::
::: solucao
By row: $10^7 \times 50 \times 8 = 4 \times 10^9$ bytes, 4 GB. By column: $10^7 \times 3 \times 8 = 2.4 \times 10^8$, 240 MB. The ratio is $50/3 \approx 16.7$. The footer and headers were left out, and add little if the groups are large.
:::

::: exercicio 2. Read the runs by hand
The code width is 4 bits. Decode the bytes `10 07` and then `03 10 32 54 76`, in hexadecimal.
:::
::: solucao
`10` is 16 in decimal, binary 10000. The last bit is 0, so it is a repetition, $16/2 = 8$ times. The value is `07`: eight times the code 7.

`03` is binary 11. The last bit is 1, so these are packed codes, with $3 \gg 1 = 1$ group of eight. Each byte holds two codes, the low 4 bits first. `10` gives 0 and 1; `32` gives 2 and 3; `54` gives 4 and 5; `76` gives 6 and 7. The result is 0, 1, 2, 3, 4, 5, 6, 7.
:::

::: exercicio 3. When repeating beats packing
A repeated run costs one byte of header and one of value, with a 4-bit code. Packing costs 4 bits per value. From what length does repetition take less space? Compare with the limit of 8 in Parquet.
:::
::: solucao
The repetition costs 16 bits. Packing $r$ values costs $4r$. Repetition wins when $4r > 16$, that is, $r \ge 5$. Parquet waits for 8 because packed codes come in groups of eight: breaking a group in the middle has a cost. The limit is fixed in the implementations, and Zeng's study criticises it for that: data with repetitions of length 7 gains nothing [@zeng2023, p. 150]. ORC uses 3, compresses more and decodes more slowly on short repetitions.
:::

::: exercicio 4. Choose the writing order
A sales table has 10 million rows, 5 regions, 200 products and 1 million customers. Work out the bound on runs for region, product, customer and for customer, product, region. Then say why someone would choose the second.
:::
::: solucao
Region first: $5 + 1{,}000 + 10^7$, since $5 \times 200 \times 10^6 = 10^9$ exceeds $n$. The first two columns add up to 1,005 runs.

Customer first: $10^6 + \min(10^7, 2 \times 10^8) + 10^7 = 2.1 \times 10^7$. The bound doubles, and region and product barely compress.

The second order serves if the dominant query looks for the purchases of **one customer**. Their rows stay together, and the reader skips the rest. Compressing and skipping are different goals. Decide by the query that weighs most, and measure the size it costs.
:::

::: exercicio 5. Four situations, four formats
Choose and justify: (a) one event at a time between two services; (b) five years of sales for reports; (c) the response of a public API; (d) a screen that shows one order by its number.
:::
::: solucao
(a) Avro, or another binary format with a schema. The record is read whole, it is small, and both sides need to agree on changes. Parquet would be worse: one record per file pays for the whole footer.

(b) Parquet, in large groups. Few columns of many rows.

(c) JSON. The value lies in anyone being able to read it without a tool. Long identifiers go as text.

(d) None of the three, if there are many lookups: it is work for a database with an index, as in [aula:indice]. If lookups are rare, Parquet sorted by the number and with small pages may serve. State what latency is acceptable before deciding.
:::

::: exercicio 6. The worst case of separating columns
Qualifying level. Build a table of $c$ columns in which compressing each column separately spends $c$ times the entropy of the row. Prove that no case is worse. Then explain why, even so, formats separate the columns.
:::
::: solucao
**Construction.** Make all the columns equal: $X_1 = X_2 = \dots = X_c = X$, with $H(X) > 0$. The whole row is determined by $X$, so $H(X_1,\dots,X_c) = H(X)$. The sum of the separate ones is $c\,H(X)$. The ratio is $c$.

**None is worse.** Each column is a function of the row, and a function has no more entropy than its argument: $H(X_j) \le H(X_1, \dots, X_c)$. Adding over $j$ from 1 to $c$, $\sum_j H(X_j) \le c\, H(X_1, \dots, X_c)$. So the ratio never exceeds $c$.

**Why separate.** The entropy sum is about the whole file. A query reads part of it. Coding columns together forces you to read one to get the other. If the query asks only for the city, and it was coded relative to the county, the bytes of both come along. Good design joins columns that are **correlated and requested together**, and leaves the rest alone. Choosing the pairs requires knowing the query workload, and whoever defines an open format does not know it.
:::

## A research plan that fits in a month
**Question.** In Brazilian open data, how often does Parquet's default dictionary *enlarge* a column, and how much would a cheap selection rule save?

**Why it is worth it.** We saw a column of identifiers grow with the dictionary. Zeng and colleagues defend the dictionary as a default, with data mostly from outside Brazil, and ask for a selector for the bad cases.

**Method.**
1. Choose 30 public tables from open data portals, with the selection rule written down before looking at the files. Record the date and the address.
2. For each column, write it with a dictionary, without one and, if it is an integer, with delta. Without general compression, and then with Zstd.
3. Measure the size and the ratio between distinct values and rows. Repeat with the table in its original order and shuffled.
4. Propose a rule that looks only at the first thousand rows. Tune it on 20 tables and test it on the other 10.

**Main result.** The fraction of total bytes the rule saves on the ten test tables, with an interval from resampling *tables*, not columns. Columns of the same table resemble one another.

**Threats.** Open data has already been through an export, which may have changed the order. Size is not time: a smaller encoding may be slower. And the result holds for the version of the library you used, which should be reported.

# lembrar
## What is settled and what is in dispute
It is well established, by measurements from different groups over twenty years, that analyses of few columns gain from the column layout, that the light codes are the most valuable part of the compression, and that the executor needs to know how to operate on them. It is also established that the row layout is better for writing and reading whole records, one by one.

The rest of this part is what recent work treats as open.

::: debate Does Parquet need replacing?
**Yes, say some.** Zeng and colleagues list limits of the design: a footer that is read from start to finish, compression on by default, few points of division for graphics cards [@zeng2023, p. 148-149]. BtrBlocks and Lance are proposals for a new format.

**Not yet, say others.** Luo and colleagues reached up to 125 GB per second on a graphics card with ordinary Parquet files, with nothing but a different configuration, and conclude that the problem attributed to the format was mostly one of badly chosen options [@luo2026, p. 1]. The Lance work itself shows a Parquet more than 60 times better after tuning [@pace2025, p. 1].

**What weighs.** An open format is worth the number of programs that read it. A 20% improvement rarely pays for losing that. A tenfold improvement, on a growing workload, may. Liu and colleagues, comparing Arrow, Parquet and ORC, found no overall winner, and suggest designing the in-memory form and the on-disk form together [@liu2023, p. 3044].
:::

## Four open questions and how to attack them
::: aberto 1. How to store nested data
**Question.** Repetition levels, or lengths with presence: which is better, and for what data? The authors of Dremel, ten years on, call the measurement of that trade-off future work [@melnik2020, p. 3468]. Zeng and colleagues saw a difference only in deep nesting, with synthetic data [@zeng2023, p. 157].

**Method.** A collection of real nested JSON, with varied depth and presence. Both encodings in the **same** library, so as not to measure the library. **Data.** Bytes read and time for one field, two sibling fields and the whole record.

**Threat.** Public collections have few deep schemas. **What would change the conclusion.** A workload in which sibling fields are almost always read together favours lengths.
:::

::: aberto 2. When to use the link between columns
**Question.** Can the pairs of columns worth coding together be found automatically? Corra shows the gain on pairs that are already known [@corra2024, p. 1]. Finding the pairs in a table with a thousand columns is another story: there are almost 500,000 of them.

**Method.** Sample rows, estimate $H(X_i) + H(X_j) - H(X_i, X_j)$ and test only the promising pairs. **Data.** Real saving against predicted saving, and the cost of reading a column nobody asked for. **Threat.** Entropy estimated from a small sample is lower than the real one when there are many distinct values. That creates links that do not exist. **What would change the conclusion.** If queries seldom ask for both columns together, the saving in space becomes a cost in reading.
:::

::: aberto 3. One file for scanning and for lookups
**Question.** Can one file serve both reports and single-row lookups, such as those that feed similarity search systems? Lance claims that it can, on a local disk [@pace2025].

**Method.** Have an independent group repeat the study, on three media: NVMe, network and object storage. Measure latency at the 99th percentile and not only throughput. **Data.** A mixture of scans and lookups in different proportions. **Threat.** The amount of memory that holds indexes changes the result; fix it and report it. **What would change the conclusion.** If the wait per request dominates, no internal layout solves it, and the answer becomes a cache.
:::

::: aberto 4. Who chooses the options
**Question.** Should group size, page size, encoding and compression be fixed by the writer, who does not know who will read? The three compression studies in the previous part give different answers for different media.

**Method.** Record the real reads of a set of tables for a month, rewrite the files with options chosen from them and compare with a control group. **Data.** Total cost: reading, processor and the rewriting itself. **Threat.** Queries change *because* the table became fast. **What would change the conclusion.** If the cost of rewriting exceeds the gain over a year, the fixed default wins.
:::

## What to take from this lesson
Ask first **what will be read**, and how often. Work out $W/w_Q$ before discussing formats. Remember that there are four decisions, and that each has its own effect: text or binary, where the schema lives, the order of the cells and the code of each column. Measure with your own data, in the order in which it arrives, in the place where it will be read.

And keep the difference between the gains in mind. The column order gives **permission** to read less. The code gives the smaller **size**. An executor that understands the code gives the shorter **time**. Without the third, the first two yield much less than they promise.
