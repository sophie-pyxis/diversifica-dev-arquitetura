# ideia
## A table with three things a database doesn't have
The first pass said that a DataFrame is a table with column names and a label on each row. It didn't say how that differs from a table in a database, and nearly every accident in this lesson comes from the difference.

In 2020, Petersohn and colleagues, from Berkeley, noticed that there were many implementations of the DataFrame and no formal definition. They proposed one [@petersohn2020, p. 4 and 5 of the open version]. In this lesson's words:

::: definicao DataFrame
A quadruple $(A, R, C, D)$: a grid of values $A$ with $m$ rows and $n$ columns; a vector $R$ of $m$ row labels; a vector $C$ of $n$ column labels; and a vector $D$ with the type of each column. A type may be left undeclared, in which case a function $S$ finds it out by looking at the values.
:::

```svg alt="Table of three athletes with four parts marked: labels 0, 1 and 2 on the left, types at the top, values in the middle and a side strip showing the order of the rows" legenda="Each colour is one part of the DataFrame. A database table has the values and the types; the label and the order of the rows are what is new."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="26" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">Labels</text><text x="386" y="26" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">Types</text><rect x="18" y="84" width="68" height="126" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="96" y="40" width="290" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="96" y="84" width="290" height="126" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="52" y="109" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">0</text><text x="108" y="109" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="222" y="109" fill="#e6edf3" font-size="15" text-anchor="start">61.0</text><text x="312" y="109" fill="#e6edf3" font-size="15" text-anchor="start">Tide</text><text x="52" y="151" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">1</text><text x="108" y="151" fill="#e6edf3" font-size="15" text-anchor="start">Bia</text><text x="222" y="151" fill="#e6edf3" font-size="15" text-anchor="start">NaN</text><text x="312" y="151" fill="#e6edf3" font-size="15" text-anchor="start">Hill</text><text x="52" y="193" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">2</text><text x="108" y="193" fill="#e6edf3" font-size="15" text-anchor="start">Caio</text><text x="222" y="193" fill="#e6edf3" font-size="15" text-anchor="start">58.0</text><text x="312" y="193" fill="#e6edf3" font-size="15" text-anchor="start">Tide</text><text x="108" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">str</text><text x="222" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">float64</text><text x="312" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">str</text><path d="M96 126H386M96 168H386" fill="none" stroke="#2b3a4d" stroke-width="1.5"/><path d="M8 88V204" fill="none" stroke="#c084fc" stroke-width="3"/><text x="14" y="236" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">Order of the rows</text><text x="386" y="236" fill="#6aaeff" font-size="15" text-anchor="end" font-weight="700">Values</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" repeatCount="indefinite" path="M8 88V204"/></circle></svg>
```

Compare it with a database table, which the lesson [aula:rel] describes:

| | Database table | DataFrame |
|---|---|---|
| order of the rows | there is none, until you ask with `ORDER BY` | is part of the data |
| name of the row | only if there is a column for it | the label, which travels with the row |
| type of the column | declared beforehand | found out later, from the values |
| rows and columns | different roles | one can be swapped for the other |

The paper gives the full comparison, with matrices too [@petersohn2020, p. 5 of the open version]. The authors conclude that the DataFrame has roots in both worlds and is neither one thing nor the other.

Each difference helps people who explore and charges a price to people who automate. The fixed order lets you compare the table with the file, row by row. The discovered type saves you from declaring what you don't know yet. The label joins rows without being asked. All three kinds of help rely on someone looking at the result. In a program that runs alone in the small hours, nobody looks.

## Where it came from, and a rule that changed along the way
The DataFrame was born in statistics, not in databases. It entered the S language, from Bell Labs, in 1990, and passed to R, its open-source heir [@petersohn2020, p. 4 and 5 of the open version]. Wes McKinney started pandas in April 2008, on nights and weekends, and says he knew little about software engineering at the time [@mckinney2017]. The 2010 paper introduces the library to scientists. The improvement over R that it highlights is **automatic alignment** by label [@mckinney2010, p. 57].

One detail in that paper is worth keeping in mind. The labels lived in a dictionary that took each one to its position, and so they *had* to be unique [@mckinney2010, p. 57]. The current documentation says they need not be [@pandasinternals]. The rule was relaxed, and the operation that depended on it carried on. In "Watch it run" we will see what happens when two equal labels meet.

::: debate Does the label help or get in the way?
McKinney defends alignment with a case: series with different dates or companies. Without a label, you have to check by hand that each value found its partner, and the paper says it is often preferable not to have to think about it [@mckinney2010, p. 57].

Polars, a newer library, has no row label. Its documentation gives the reason: the meaning of a query should not change with the state of the index, nor because of a call to `reset_index` [@polarsmigra].

Both are describing the same property. For McKinney, the label carries information that the position would lose. For Polars, it is hidden data that changes the result without showing up in the code. This lesson's reading is that the answer depends on where the label came from. A date or a code that you chose is information. The 0, 1, 2 that pandas created by itself is a position in a file that may no longer exist.
:::

## Neighbours the DataFrame is confused with
| Neighbour | What is alike | What differs |
|---|---|---|
| Database table | columns with a name and a type | no order of its own; the system looks after transactions and permissions |
| Spreadsheet | labels on both sides, type found out later | mixes formulas, comments and data in the same grid |
| NumPy matrix | a grid in memory, sums over whole columns | a single type, no labels |
| Spark DataFrame | the name and many methods | spread over several machines and evaluated only at the end |

The last row misleads many people. Two objects with the same name can disagree about having an order. The name `DataFrame` tells you the shape, not the rule.

# imagine
## The clipboard gets the checking right and hides what the sheet does by itself
The scene gets the main point right: look at the sheet before you calculate. It misleads in three places.

**A sheet of paper doesn't line itself up.** If the coach puts two sheets side by side, in different orders, she will see that Ana is next to Caio. pandas joins by label before you look. Nearly always, that is a favour. When the label is only the row number on each sheet, the favour pairs Ana with Caio, and does it in silence.

**The blank box doesn't change the others.** On the clipboard, the times of Ana and Caio stay as they were written. In the DataFrame, Bia's missing time changed the type of the whole column.

**The sheet keeps its crossings-out.** Anyone who corrects a time in pen leaves a mark. `times.loc[1, "time"] = 60` leaves none: the old value disappears, and with it who changed it and why. "Break it on purpose" tells what that cost a fictional city.

# preveja
## Four bets that look safe
Before reading the output, answer:
1. Does an invoice number with 16 digits survive being read, if another invoice is blank?
2. If every country is in a group, is the sum of the groups the sum of the table?
3. Do "not less than 60" and "greater than or equal to 60" pick the same rows?
4. What is the sum of a column in which everything is missing? And the mean?

::: experimento Four lines that deserve checking
```python rodar
import io

import pandas as pd

invoices = "invoice,amount\n9007199254740993,5\n,7\n"
t = pd.read_csv(io.StringIO(invoices))
print("1.", int(t["invoice"][0]))
t = pd.read_csv(io.StringIO(invoices), dtype={"invoice": "Int64"})
print("   with Int64:", t["invoice"][0])

countries = "country,boats\nBR,4\nNA,3\nPT,2\n"
t = pd.read_csv(io.StringIO(countries))
print(
    "2.",
    t["boats"].sum(),
    t.groupby("country")["boats"].sum().sum(),
)
t = pd.read_csv(io.StringIO(countries), keep_default_na=False)
print(
    "   without the list:",
    t.groupby("country")["boats"].sum().sum(),
)

times = pd.Series([61, None, 58])
print("3.", (times >= 60).sum(), (~(times < 60)).sum())
print("4.", times[[1]].sum(), times[[1]].mean())
```
:::

**1. The number changed.** The file said `...993`, and the table says `...992`. The blank invoice took the column to `float64`, which has 53 bits for the digits. Above $2^{53}$, not every whole number fits, and the nearest neighbour takes its place. The documentation warns that this is a problem precisely with identifiers [@pandasintna]. A code isn't a quantity: nobody adds up invoice numbers. Ask for `Int64` or `str` when you read.

**2. Three boats vanished.** `NA` is the code for Namibia. The CSV reader has a list of texts that it treats as missing, and `NA` is on it [@pandasio]. After that, `groupby` drops the rows whose key is missing, unless you pass `dropna=False` [@pandasgroupby]. Both defaults are reasonable, and together they erased a country. With `keep_default_na=False`, the sum is 9 again.

**3. One row separates the two questions.** Bia has no time. For `NaN`, every order comparison gives false, and the negation of false is true. So `~(times < 60)` brings Bia in and `times >= 60` doesn't. "Line by line" shows the rule.

**4. Zero and nothing.** The sum of nothing is 0, and its mean is `NaN`. Addition has a neutral element; the mean of no values has nothing to return. SQL answers `NULL` to both. A dashboard that adds up may show 0 sales when the right answer would be "we didn't receive the file".

## What people ask about pandas
Sajib Joy and colleagues sorted into topics the titles of 236,711 questions about pandas asked on a programming site, up to February 2022 [@joy2022, p. 5]. More than half, 53.93%, are about operations on the table: joining, updating, filtering, sorting, grouping. Missing values took 3.69% and index errors 3.90% [@joy2022, p. 7].

Read those numbers with care. People who ask on a site have noticed that something was wrong. The four cases above give no message, and people who suspect nothing don't ask. The study counts doubts, not faults. It also has a slip: the share of the error category appears as 15.01% in the figure and 18.01% in the text [@joy2022, p. 7 and 10]. We use the topics, not that category.

In this search we found no study that asks people to predict the output of pieces of pandas code. It would be a good experiment, and the research plan in "Your turn" shows how to get close to it.

# rodar
## Adding two columns is a join you didn't ask for
Label 2, next to Caio, looked like decoration. It is a key. When two columns meet in a sum, pandas uses it to look for the pairs.

::: experimento The same sum, by label and by position
```python rodar
import pandas as pd

morning = pd.Series({"North": 10, "South": 20, "East": 30})
evening = pd.Series({"East": 1, "North": 2, "West": 3})
print(morning + evening)
sums = morning.to_numpy() + evening.to_numpy()
print("by position:", sums.tolist())
print(morning.add(evening, fill_value=0))
```
:::

```svg alt="Two series with labels in different orders. Lines join North to North and East to East. South and West, with no partner, become NaN" legenda="Follow each dot to the middle: the name decides the pair, not the height in the list. Red is a label left without a partner."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="56" y="24" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">morning</text><text x="344" y="24" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">evening</text><text x="200" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">sum</text><rect x="8" y="38" width="98" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="16" y="62" fill="#e6edf3" font-size="15" text-anchor="start">North</text><text x="98" y="62" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">10</text><rect x="8" y="90" width="98" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="16" y="114" fill="#e6edf3" font-size="15" text-anchor="start">South</text><text x="98" y="114" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">20</text><rect x="8" y="142" width="98" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="16" y="166" fill="#e6edf3" font-size="15" text-anchor="start">East</text><text x="98" y="166" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">30</text><rect x="294" y="38" width="98" height="38" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="302" y="62" fill="#e6edf3" font-size="15" text-anchor="start">East</text><text x="384" y="62" fill="#f472b6" font-size="16" text-anchor="end" font-weight="700">1</text><rect x="294" y="90" width="98" height="38" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="302" y="114" fill="#e6edf3" font-size="15" text-anchor="start">North</text><text x="384" y="114" fill="#f472b6" font-size="16" text-anchor="end" font-weight="700">2</text><rect x="294" y="142" width="98" height="38" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="302" y="166" fill="#e6edf3" font-size="15" text-anchor="start">West</text><text x="384" y="166" fill="#f472b6" font-size="16" text-anchor="end" font-weight="700">3</text><rect x="146" y="38" width="108" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="154" y="61" fill="#e6edf3" font-size="15" text-anchor="start">East</text><text x="247" y="61" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">31</text><rect x="146" y="84" width="108" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="154" y="107" fill="#e6edf3" font-size="15" text-anchor="start">North</text><text x="247" y="107" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">12</text><rect x="146" y="130" width="108" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="154" y="153" fill="#e6edf3" font-size="15" text-anchor="start">West</text><text x="247" y="153" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">NaN</text><rect x="146" y="176" width="108" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="154" y="199" fill="#e6edf3" font-size="15" text-anchor="start">South</text><text x="247" y="199" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">NaN</text><path d="M106 57C126 57 126 102 146 102" fill="none" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" repeatCount="indefinite" path="M106 57C126 57 126 102 146 102"/></circle><path d="M106 109C126 109 126 194 146 194" fill="none" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M106 109C126 109 126 194 146 194"/></circle><path d="M106 161C126 161 126 56 146 56" fill="none" stroke="#6aaeff" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M106 161C126 161 126 56 146 56"/></circle><path d="M294 57C274 57 274 56 254 56" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" repeatCount="indefinite" path="M294 57C274 57 274 56 254 56"/></circle><path d="M294 109C274 109 274 102 254 102" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M294 109C274 109 274 102 254 102"/></circle><path d="M294 161C274 161 274 148 254 148" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M294 161C274 161 274 148 254 148"/></circle></svg>
```

The North of the morning met the North of the evening, although they were on different rows. South and West had no partner and became `NaN`. Adding by position, with `to_numpy()`, gives three numbers without complaint, and the first one mixes North with East. `add` with `fill_value=0` treats what is missing as zero. Use it when missing really does mean zero: a station closed in the evening, yes; a report that didn't arrive, no. The lesson [aula:null] discusses that swap.

If you have read [aula:join], you recognise the operation: it is a full outer join on the label, followed by a sum. That lets you predict the number of rows.

::: teorema Rows in an aligned sum
Let $a(k)$ and $b(k)$ be how many times the label $k$ appears in each column, and suppose that the two lists of labels are different. The result has

$$ \sum_{k} \max(1, a(k)) \cdot \max(1, b(k)) $$

rows, with the sum taken over the labels that appear in at least one of them.
:::
::: demonstracao
The outer join treats each label separately. If $k$ appears on both sides, each of the $a(k)$ rows meets each of the $b(k)$, and $a(k)\,b(k)$ come out. If it appears only in the first, the $a(k)$ rows come out once each, with `NaN` on the other side, and $\max(1, b(k)) = 1$. The opposite case is symmetrical. Different labels never produce a row together, so the parts add up.
:::

The condition "different lists" looks like a formality. See what happens without it.

::: experimento Repeated labels, in the same order and in another
The function checks the formula on 300 random pairs.
```python rodar
import random
from collections import Counter

import pandas as pd


def expected(a, b):
    if a == b:
        return len(a)
    ma, mb = Counter(a), Counter(b)
    return sum(max(ma[k], 1) * max(mb[k], 1) for k in ma | mb)


def check(times):
    draw = random.Random(8)
    errors = 0
    for _ in range(times):
        a = draw.choices("xyz", k=draw.randint(1, 5))
        b = draw.choices("xyzw", k=draw.randint(1, 5))
        total = pd.Series(1, index=a) + pd.Series(1, index=b)
        errors += len(total) != expected(a, b)
    return errors


p = pd.Series([1, 2, 3], index=["x", "x", "y"])
same_order = pd.Series([10, 20, 30], index=["x", "x", "y"])
other_order = pd.Series([10, 30, 20], index=["x", "y", "x"])
print("same order:", (p + same_order).tolist())
print("other order:", (p + other_order).tolist())
print("formula errors in 300 draws:", check(300))
```
:::

The same values and the same labels gave three rows in one case and five in the other. When the two lists of labels are identical, in the same order, pandas skips the join and adds position to position. A single row out of place is enough to make the repeated ones multiply. A program that passed its test with yesterday's file may change size with today's, which has the same rows in another order.

It is the fault from the lesson [aula:joindup], with no `merge` in the code for anyone to look for. The defence is cheap: `table.index.is_unique` before sums between tables, or `set_flags(allows_duplicate_labels=False)`, which makes pandas refuse repeated labels [@pandasduplicates].

## Reading doesn't copy; storing copies once
"Break it on purpose" showed that storing in the result of a filter doesn't change the original. Since pandas 3, the rule holds for everything: any piece taken from a table behaves as a copy [@pandas30]. If it were a real copy at every step, memory wouldn't cope. The trick is called **copy-on-write**.

::: experimento Who shares memory with whom
`_mgr` is an internal part of pandas. It is here for looking, not for use in a program of yours: it may change in any version.
```python rodar
import numpy as np
import pandas as pd


def same_memory(x, y):
    return bool(np.shares_memory(x.to_numpy(), y.to_numpy()))


t = pd.DataFrame({"a": range(5), "b": range(5), "c": [0.5] * 5})
print("blocks:", t._mgr.nblocks)

column = t["a"]
piece = t[1:3]
filtered = t[t["a"] > 1]
print("column:", same_memory(column, t["a"]))
print("slice:", same_memory(piece["a"], t["a"]))
print("filter:", same_memory(filtered["a"], t["a"]))

column.iloc[0] = 99
print("after storing:", same_memory(column, t["a"]))
print("copy:", column[0], " original:", t.loc[0, "a"])
```
:::

```svg alt="On the left, the names t and column point to the same block of memory. On the right, after storing 99, each name points to its own block" legenda="Reading costs no copy. The first time you store costs one, and only for whoever stored."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="96" y="24" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">Before storing</text><text x="304" y="24" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">After storing</text><path d="M200 12V216" fill="none" stroke="#2b3a4d" stroke-width="1.5"/><rect x="10" y="42" width="60" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="64" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">t</text><rect x="92" y="42" width="92" height="34" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="138" y="64" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">column</text><rect x="218" y="42" width="60" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="248" y="64" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">t</text><rect x="300" y="42" width="92" height="34" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="346" y="64" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">column</text><rect x="54" y="140" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="68" y="163" fill="#e6edf3" font-size="15" text-anchor="middle">0</text><rect x="82" y="140" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="96" y="163" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="110" y="140" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="124" y="163" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><path d="M40 76L80 138" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M138 76L112 138" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M40 76L80 138"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M138 76L112 138"/></circle><text x="96" y="200" fill="#a9b7c6" font-size="15" text-anchor="middle">one memory, two names</text><rect x="212" y="116" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="226" y="139" fill="#e6edf3" font-size="15" text-anchor="middle">0</text><rect x="240" y="116" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="254" y="139" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="268" y="116" width="28" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="282" y="139" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><rect x="304" y="156" width="28" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="318" y="179" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">99</text><rect x="332" y="156" width="28" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="346" y="179" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="360" y="156" width="28" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="374" y="179" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><path d="M248 76V114" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M346 76V154" fill="none" stroke="#f472b6" stroke-width="2"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M248 76V114"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M346 76V154"/></circle><text x="304" y="214" fill="#a9b7c6" font-size="15" text-anchor="middle">the copy is born on write</text></svg>
```

Follow the lines of the output. The three columns live in two **blocks**, because pandas keeps columns of the same type together. The column and the slice share memory with the table. The filter doesn't: the chosen rows may be scattered, and they had to be gathered somewhere else. When 99 was stored, the column gained memory of its own, and the original kept its 0.

pandas knows when to copy because each block belongs to a record of the blocks that share the same values. Before storing, it consults the record. If another block is alive, it copies; if not, it stores in place [@pandascow].

::: lema One copy per owner, at most
If a block is shared by $p$ tables and all of them store in it, at most $p - 1$ copies happen because of the sharing.
:::
::: demonstracao
Each time a table stores in a shared block, one copy is made and that table leaves the group. The group starts with $p$ members and loses one per copy. When one is left, it shares with nobody, and it stores in place. That makes $p - 1$ departures. If a table ceases to exist earlier, the group shrinks without a copy, and the number only falls.
:::

The practical consequence is the opposite of what much old code does. Scattering `.copy()` to silence a warning is no longer necessary: the documentation says those defensive copies aren't needed any more [@pandas30].

## How much memory the table asks for
The type decides the size. The measurement counts the bytes per row of two columns with a hundred thousand rows.

::: experimento The price of each type
```python rodar
import numpy as np
import pandas as pd

n = 100_000
numbers = pd.Series(np.arange(n))
areas = pd.Series(np.array(["North", "South", "East"])[np.arange(n) % 3])

for column, kinds in (
    (numbers, ["int64", "int32", "Int64"]),
    (areas, ["object", "str", "category"]),
):
    for kind in kinds:
        total = column.astype(kind).memory_usage(index=False, deep=True)
        print(f"{kind:>9}: {round(total / n):>3} bytes per row")
```
:::

- `Int64` costs one byte more than `int64`. That is the missing marker, kept to one side, and it is what lets the whole number stay whole.
- `object` keeps one Python object for each text. It was the default until pandas 2. The type `str`, the default since version 3 [@pandas30], keeps the texts in sequence and takes about a quarter of that in this example.
- `category` keeps each name once and a small number per row. It pays when there are few different values, and stops paying when almost all of them are unique.

The size of the table is where the sum begins. pandas runs each step completely before the next, and the intermediate results take up memory [@petersohn2020, p. 1 of the open version]. In 2017, McKinney gave as a rule of thumb having 5 to 10 times more memory than the size of the data [@mckinney2017]. That is the author's experience, with texts in `object`, not a measurement of version 3. Use the order of magnitude, and measure your own table with `memory_usage(deep=True)`.

A study from the Indian Institute of Technology Bombay shows the effect. With a data set of 12.6 GB, only 2 of 10 programs finished with pandas; with the authors' system, which delays and reorganises the steps, 9 did [@singh2025, p. 2]. The people who measured are the people who built the alternative, and ten programs are few. The mechanism, though, is what theory predicts: whoever sees the whole program before running it can read only the columns that will be used.

## Who runs the loop: you or pandas
The expression `times["time"] < 60` has no loop in your code. The loop exists, and it runs inside the library, in compiled code. When you use `apply` by row, you bring the loop back into Python. Time varies from machine to machine; the number of calls doesn't.

::: experimento The same function, called a thousand times or once
```python rodar
import pandas as pd

sales = pd.DataFrame({"price": range(1000), "how_many": [2] * 1000})
calls = 0


def total(rows):
    global calls
    calls += 1
    return rows["price"] * rows["how_many"]


by_row = sales.apply(total, axis=1)
print("row by row:", calls, "calls")
calls = 0
all_at_once = total(sales)
print("whole column:", calls, "call")
print("equal:", by_row.equals(all_at_once))
```
:::

The result is the same. The function only does sums between columns, and so it accepts the whole table in place of one row. Stefanos Baziotis and colleagues wrote a program that finds pieces like this and swaps them by itself. In cells from real notebooks, the gain reached 57 times; in whole notebooks, the average was 1.31 [@baziotis2024, p. 3]. The two measurements together tell the story: the slow line gets much faster, and the notebook a little.

"Avoid loops in Python" has its exceptions too. The same authors show a case where splitting texts with an ordinary loop beat the ready-made pandas function of the time [@baziotis2024, p. 5 and 6]. Measure your slow line before rewriting it.

And there is a better reason than haste. Hadley Wickham, describing the *split, apply, combine* pattern, says that the trouble with a loop isn't usually speed. It mixes the intention with the bookkeeping, and the reader has to pull the two apart [@wickham2011, p. 2]. The pandas `groupby` is that pattern. The care it needs is in the lesson [aula:groupby].

# linhas
## Line 5: the type belongs to today's data, not to the file
`read_csv` looked at the values and chose `float64`. Call that choice $S$. For ordinary numbers and texts, it climbs a ladder with three rungs: `int64`, `float64`, `str`. It stays on the lowest rung that accepts all the values, and an empty field demands at least the second.

::: teorema The type of the whole is the highest type among the parts
For two lists of values $u$ and $v$, within the ladder above, $S(u \cup v) = \max(S(u), S(v))$.
:::
::: demonstracao
Each value $x$ has a lowest rung $g(x)$ that accepts it, and each rung accepts everything that the ones below accept. So the lowest rung that accepts a list is its highest $g(x)$: $S(u) = \max_{x \in u} g(x)$. The maximum over the union is the larger of the two maxima.
:::

Two consequences, and the second is a surprise.

**The type only goes up when rows arrive.** A test with ten clean rows proves little: the eleventh may take the column to another rung, and no row brings it back.

**Knowing the types of the parts gives the type of the whole, but reading the parts doesn't give the values of the whole.** If you read a large file in chunks, each one is converted before the next is known.

::: experimento The code that lost its zeros
The function checks the theorem on 100 random draws. Then the same file of four codes is read whole and in two chunks.
```python rodar
import io
import random

import pandas as pd

ORDER = {"int64": 0, "float64": 1, "str": 2}


def read(values):
    text = "v,rest\n" + "".join(f"{v},0\n" for v in values)
    return pd.read_csv(io.StringIO(text))["v"]


def height(values):
    return ORDER[str(read(values).dtype)]


def check(times):
    draw = random.Random(3)
    errors = 0
    for _ in range(times):
        a = draw.choices(["1", "7", "2.5", "", "x"], [6, 6, 1, 1, 1], k=4)
        b = draw.choices(["1", "7", "2.5", "", "x"], [6, 6, 1, 1, 1], k=4)
        errors += height(a + b) != max(height(a), height(b))
    return errors


print("errors in 100 draws:", check(100))
codes = ["007", "012", "B15", "020"]
print("in one go:", read(codes).tolist())
joined = pd.concat([read(codes[:2]), read(codes[2:])])
print("in two chunks:", joined.tolist(), joined.dtype)
```
:::

Read whole, `B15` gave notice that the column is text, and `007` stayed as it was. In chunks, the first two codes looked like numbers, and the zeros were gone before `B15` appeared. The final column has whole numbers and texts mixed together. Searching it for `"007"` finds nothing.

The remedy is the same as for the bets: declare with `dtype` what you already know. The discovered type is for exploring. In a program that runs every day, the type is part of the agreement with whoever sends the file, and the lesson [aula:contrato] shows how to write it. Separators and dates are covered in [aula:duckdb].

## Line 9: one missing value, two logics
The mask from `times["time"] < 60` has `False` for Bia. With the type `Int64`, the same place would have `<NA>`. These are two logics in one library.

| | `float64` with `NaN` | `Int64` with `<NA>` |
|---|---|---|
| missing `< 60` | `False` | `<NA>` |
| the negation of that | `True` | `<NA>` |
| filter with the mask | left out | left out |
| filter with the negation | **comes in** | left out |

In the left column, a filter and its negation split the table in two, and whoever has no value falls on the side of the negation. In the right one, the table splits in three, as in SQL, and the third part shows up only if you ask for it with `isna()`. The documentation calls the rule by its name, Kleene logic, and warns that some cases of `<NA>` may still change in future versions [@pandasmissing]. The lesson [aula:null] proves what that logic guarantees.

The choice between the two matters less than knowing which one you are in. Changing the type of a column changes the result of a negation written a hundred lines further down.

## pandas and SQL disagree about the missing key
Many people learn one of the two tools through the other. The words are the same, and on three points the answer is different.

::: experimento The same tables, in both tools
```python rodar
import duckdb
import pandas as pd

times = pd.DataFrame({"club": ["Tide", None], "time": [61, 58]})
homes = pd.DataFrame({"club": ["Tide", None], "city": ["Leeds", "?"]})

print("join, pandas:", len(times.merge(homes, on="club")))
sql = "SELECT count(*) FROM times JOIN homes USING (club)"
print("join, SQL:", duckdb.sql(sql).fetchall()[0][0])

print(
    "groups, pandas:",
    times.groupby("club")["time"].sum().tolist(),
)
sql = "SELECT sum(time)::INT FROM times GROUP BY club ORDER BY 1"
print("groups, SQL:", [x for (x,) in duckdb.sql(sql).fetchall()])

print("sum of nothing, pandas:", times["time"][:0].sum())
sql = "SELECT sum(time) FROM times WHERE false"
print("sum of nothing, SQL:", duckdb.sql(sql).fetchall()[0][0])
```
:::

| Question | pandas | SQL |
|---|---|---|
| do two missing keys pair up in a join? | yes | no |
| does the missing key become a group? | no, by default | yes |
| sum of no rows | 0 | `NULL` |

Notice that the difference flips. In `merge`, the documentation warns that missing keys meet each other, unlike in SQL [@pandasmerge]. In `groupby`, it is pandas that leaves them out. Anyone translating a query from one side to the other has to check both ends.

The risk grows with repetition. If 200 sales and 300 customer records have no code, a `merge` on that code creates $200 \times 300 = 60,000$ rows, each linking a sale to a customer it has nothing to do with. The lesson's `validate="many_to_one"` catches this case, because a missing key also counts as a repeated one. The test `len(joined) == len(times)` catches it too.

## Line 10: the order is part of the answer
The result of the filter kept Caio with label 2, in the original order. It looks natural, and it has a consequence: operations that can change places in a database can't change places here. Petersohn's example is choosing rows by position [@petersohn2021, p. 31]. `head(2)` before a filter and after it are different questions. Exercise 6 finds the exact condition under which they give the same result.

That limits anyone who wants to speed pandas up. A database rearranges a query freely, because nobody promised an order. A system that imitates pandas has to carry the order along. Petersohn's proposal is to delay: keep the order as information, and sort only what the person will look at, usually the beginning and the end of the table [@petersohn2021, p. 31].

## More than two hundred methods, fourteen operations
Learning pandas by heart is an endless task: the DataFrame had more than 200 operations in 2020. Petersohn and colleagues showed that a core of fourteen covers most of them. Ten come from databases: choosing rows, choosing columns, joining, grouping, sorting and others. Four belong to the DataFrame: swapping rows for columns, applying a function to each row, turning a column into a label and turning the label into a column [@petersohn2020, p. 6 to 8 of the open version]. The authors don't claim that the set is minimal.

The last two are `set_index` and `reset_index`, and they hold what SQL doesn't do: a piece of **data** becomes a **name**. That is how a long table turns into a wide one, with a month in each column, without anyone listing the months first.

::: experimento There and back doesn't return the same table
```python rodar
import pandas as pd

sales = pd.DataFrame(
    {
        "year": [2025, 2025, 2026],
        "month": ["Jan", "Feb", "Jan"],
        "total": [10, 20, 30],
    }
)
wide = sales.set_index(["year", "month"])["total"].unstack()
print(wide)
back = wide.stack().rename("total").reset_index()
print(back)
```
:::

The return trip brought four rows, and the original had three. February 2026 appeared, with a missing total, and because of it the whole numbers became decimals. The wide table needs a cell for every combination of year and month. With $r$ years, $c$ months and $n$ pairs without repetition, it invents $rc - n$ cells: here, $2 \times 2 - 3 = 1$.

Sometimes the new cell is the information that was missing: in February 2026 nobody recorded a sale. Sometimes it is only a month that hasn't happened yet. The wide table shows both cases in the same way, and the reader has to decide. Store the long one, and pivot only to present.

# quebre
## A column attached by label can shuffle the table
The mistake in the lesson lost the value. This one stores the value in the wrong place. Someone sorted the times, numbered the places and brought the column back.

::: experimento Who came first?
```python rodar
import pandas as pd

races = pd.DataFrame({"athlete": ["Ana", "Bia", "Caio"], "time": [61, 60, 58]})
queue = races.sort_values("time").reset_index(drop=True)
queue["place"] = ["1st", "2nd", "3rd"]

races["place"] = queue["place"]
print(races)

key = queue[["athlete", "place"]]
right = races.drop(columns="place").merge(key, on="athlete", how="left", validate="one_to_one")
print(right)
```
:::

The first table gives first place to Ana, the slowest of the three. `reset_index` created new labels, 0, 1 and 2, and the original table also had 0, 1 and 2. The labels matched, and pandas did exactly what it promises. But the 0 of one means "the fastest", and the 0 of the other means "the first row of the file".

There is no warning, no missing value and no extra row. Counting rows doesn't catch the fault. What does is joining on a key that means something, as in the second table, or checking a rule of the subject: first place has to belong to the shortest time.

The general rule of this lesson: **assign a column between tables only when both come from the same one, with no `reset_index` on the way**. Otherwise, use `merge` with `validate`.

## Fourteen rows changed by hand
Storing a value with `.loc` takes seconds. Saying why it changed takes longer, and there is hardly ever anyone who asks. The city, the people and the numbers in this scene are fictional.

A city pays four workshops for repairs to its shared bicycles, at £40 each. On the 5th of every month, Zuleica opens a notebook of code, runs the cells and sends the total. In October, there were 2,310 repairs. Breno, who arrived a month ago, was given the job of making it run by itself at night. He ran the notebook from top to bottom and got 2,367.

The difference was in a cell that no longer ran, with fourteen lines like this one, shown here only for reading:

```python
orders.loc[118, "repairs"] = 8
```

Breno wrote in the team channel: "found the bodge, October's total is wrong by 57". Nilza, who looks after the contract, read that with the payment already authorised. Zuleica didn't reply until the end of the afternoon.

### What each of them knew
Zuleica hadn't made anything up. Nilza would ring, say that a workshop had billed the same repair twice, and ask her to correct it before closing. What Zuleica feared was the reading the message invited: that she tampered with the city's number.

Nilza was also right on the main point. There was double billing. The contract didn't say how to dispute it, and the way she found not to pay twice was the telephone.

Breno was right about the sum and wrong about the word. A program that gives the right result only if someone remembers to run a deleted cell can't be left to run overnight. "Bodge", in everyone's channel, said something else.

Someone was missing from the conversation. Otávio owns one of the workshops. He was being paid for 12 repairs fewer than he had billed, and never knew why.

Breno and Zuleica sat down with the fourteen lines. Nine had an e-mail from Nilza, adding up to 38 repairs. Five, with 19, had no record. And one of those five had hit the wrong workshop. The 118 was the row number in that day's file. In October, the file came in another order, and a correction meant for one workshop took 4 repairs from another.

### Three possible ways to close
| Path | In favour | The price |
|---|---|---|
| Pay 2,367, what the file says | anyone can redo the sum | £2,280 more, part of it for repairs billed twice |
| Pay 2,310, as it stood | the deadline is met and nobody is exposed | five deductions that nobody can explain, one of them on the wrong workshop |
| Apply the nine with a record and pay 2,329; the other five go to be checked | every deduction has a reason, and the workshop can dispute it | up to £760 paid that may not have been owed, and three days' delay |

They chose the third. The delay fell on all four workshops, including those that had nothing to do with the problem. Nilza had to ring Otávio and tell him that she had been deducting without notice, and the conversation went badly. Breno corrected his sentence in the same channel where he had written it: "the total was right for what Zuleica was asked to do; what is missing is a record of the requests".

The corrections became a table. Each one points to the job order, not to the row. It carries the value it expected to find, the new one, who asked and the reason.

::: experimento Correcting with a record
Four orders and two corrections, all invented. The second expected to find 8 repairs, and the order has 6.
```python rodar
import pandas as pd

orders = pd.DataFrame(
    {
        "order": ["A7", "B2", "C9", "D4"],
        "workshop": ["Pedal", "Chain", "Pedal", "Chain"],
        "repairs": [12, 9, 15, 6],
    }
)
corrections = pd.DataFrame(
    {
        "order": ["A7", "D4"],
        "old": [12, 8],
        "new": [8, 5],
        "who": ["Nilza", "Nilza"],
        "reason": ["billed twice", "no record"],
    }
)

t = orders.merge(corrections, on="order", how="left", validate="one_to_one")
valid = t["old"] == t["repairs"]
refused = t["old"].notna() & ~valid
t["final"] = t["repairs"].where(~valid, t["new"]).astype(int)
print(t[["order", "repairs", "final", "reason"]])
print("refused:", t.loc[refused, "order"].tolist())
print("before:", t["repairs"].sum(), " after:", t["final"].sum())
```
:::

`A7` was corrected. `D4` was **refused**: the starting value is no longer the one somebody saw when they asked for the change. The `old` column is the part that protects. Without it, the correction would land on data that has already changed. And the order number stays the same when the file comes in another sequence.

### What research helps us see
Samir Passi and Steven Jackson spent six months in a company, with one of them working in the data team. One of their scenes is similar. A data scientist found it odd that more than 50,000 people with high incomes were applying for a loan meant for people with bad credit, and wanted to clean that out as noise. Two senior managers stopped him: high income and debt go together more than he supposed [@passi2018, p. 14 of the open version]. The person who writes the code sees the odd value. The person who knows the subject knows whether it is a mistake. An honest correction needs both, and a place where the reason is written down.

It is one company, in the United States, and the study doesn't measure how often this happens. Nor does it say that a table of corrections solves it. That part is this lesson's proposal. And it has a limit: the table shows who asked, and doesn't prove that the request was fair.

::: exercicio Write the message Breno should have sent
You have found the fourteen lines. The payment goes out tomorrow. Write, in up to six sentences, what you send, to whom and through which channel.
:::
::: solucao
One version, to Zuleica only: "Hi, Zuleica. I ran October's notebook from the start and got 2,367, and what was sent was 2,310. The difference is fourteen lines adjusted with `.loc`, and I imagine each one has a reason I don't know. Do you have fifteen minutes today to tell me where they came from? I'm asking today because the payment goes out tomorrow, and if any of them has no record, Nilza needs to decide before then. I haven't spoken to anyone else yet."

**Marking, from 0 to 5.** Goes first to the person who did it, in private (1). Gives both numbers and says where the difference is (1). Assumes there is a reason, without claiming that it is right (1). Gives the deadline and says who decides if the doubt remains (1). Doesn't hide the finding to spare someone: if Zuleica doesn't reply in time, the notice to Nilza still goes out (1).
:::

**One step up.** A principal notices that the fourteen lines are a dispute process without a name, and takes it to where it ought to live: a record that the workshop can see too, with a deadline for replying. A director looks at what she asked for. Zuleica was measured on closing by the 5th, and she closed. In two years nobody asked how many lines she changed to manage it, and the silence was read as a sign that all was well.

## Running to the end isn't the same as repeating the number
Zuleica's notebook is no exception. João Felipe Pimentel, from the Universidade Federal Fluminense, in Brazil, and colleagues studied about 1.4 million public notebooks [@pimentel2019, p. 1]. Among those with a clear order of execution, 36.36% had cells run out of the sequence of the page [@pimentel2019, p. 6]. They tried to run 863,878 [@pimentel2019, p. 7].

```svg alt="Three bars: 863,878 notebooks run, 24.11% finished without an error and 4.03% gave the same result" legenda="Compare the second bar with the third. Running to the end is a much weaker proof than repeating the number."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="14" y="28" fill="#e6edf3" font-size="15" text-anchor="start">Notebooks the team tried to run</text><rect x="14" y="38" width="372" height="26" rx="5" fill="#17202c"/><rect x="14" y="38" width="372" height="26" rx="5" fill="#6aaeff"/><text x="300" y="57" fill="#0f1419" font-size="15" text-anchor="start" font-weight="700">863,878</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M14 51H284"/></circle><text x="14" y="94" fill="#e6edf3" font-size="15" text-anchor="start">Finished without an error</text><rect x="14" y="104" width="372" height="26" rx="5" fill="#17202c"/><rect x="14" y="104" width="89.7" height="26" rx="5" fill="#facc15"/><text x="113.7" y="123" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">24.11%</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.7s" repeatCount="indefinite" path="M14 117H103.7"/></circle><text x="14" y="160" fill="#e6edf3" font-size="15" text-anchor="start">Gave the same result</text><rect x="14" y="170" width="372" height="26" rx="5" fill="#17202c"/><rect x="14" y="170" width="15" height="26" rx="5" fill="#34d399"/><text x="39" y="189" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">4.03%</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.0s" repeatCount="indefinite" path="M14 183H29"/></circle></svg>
```

Out of every hundred, 24 finished, and 4 gave the same result [@pimentel2019, p. 8]. The most common failures were a missing dependency, hidden state and a file that existed only on the author's machine.

The number needs caveats. These are public notebooks, and a search for words such as "course" and "lesson" found 21.83% that look like exercises, never meant to last [@pimentel2019, p. 9]. Only 13.72% declared the libraries they needed [@pimentel2019, p. 7]. And the team followed the order in which the cells had been run, not that of the page, which may have caused some of the failures [@pimentel2019, p. 8]. A later study, only of notebooks linked to biomedical papers, reached a similar picture: of 10,388 with their dependencies installed, 1,203 ran without an error, and 879 gave an identical result [@samuel2024, abstract].

Another team, from Bahia and Pernambuco, in Brazil, with a colleague in California, classified faults in projects with notebooks. In the repositories, the most common effect was for the program to run and do the wrong thing: 57.3% of cases [@santana2024, p. 15 of the open version]. On a question site, the same category came to 13.5%. The difference fits what we saw in "Predict": a mistake that gives a warning becomes a question, and one that doesn't waits for somebody to find it.

The test that counts for your notebook fits in one sentence: restart, run everything from top to bottom and compare the number with the one you sent.

## When pandas is the wrong tool
Angelo Mozzillo and colleagues compared pandas with six other libraries on four data sets, using programs taken from highly voted notebooks. Up to about 500,000 rows, the times were similar, and they conclude that changing library may not be worth the work. Above 20 million, they recommend another. None won at everything [@mozzillo2023, p. 11 and 12].

| Sign | Path |
|---|---|
| the data doesn't fit in memory with room to spare | [aula:duckdb], or reading in chunks with care |
| the question is a join and a summary | SQL, close to where the data lives |
| several people store at the same time | a database: [aula:mvcc] |
| the program runs every night and someone depends on it | declared types, tests and a contract, in pandas or not |
| exploration, with a table that fits and steps in Python | pandas |

Changing library has a hidden cost. In a sample of 20 notebooks, 30% stopped running when pandas was replaced by Modin, which presents itself as compatible, and peak memory rose 53 times on average [@baziotis2024, p. 4]. The people who measured had a rival proposal, and the versions have changed since. The lesson that remains is one of method: test the change with *your* program before you promise the gain.

# agora
## Exercises, from basic to qualifying level
::: exercicio 1. Predict the type
Say which type `read_csv` chooses for each column: (a) `3, 5, 8`; (b) `3, empty, 8`; (c) `3, 5.0, 8`; (d) `3, 5, eight`; (e) `empty, empty`.
:::
::: solucao
(a) `int64`. (b) `float64`, because of the missing value. (c) `float64`: one value with a point takes them all. (d) `str`: one text takes them all, and no sum works until you decide what to do with `eight`. (e) `float64`: the missing value alone already demands the second rung, although nobody knows what the column was meant to hold.
:::

::: exercicio 2. Count before you add
One column has the labels `x, x, y`. The other, `x, y, y, z`. How many rows does the sum have, and how many are `NaN`? Suppose that no value is missing.
:::
::: solucao
By the theorem: $x$ gives $2 \times 1 = 2$, $y$ gives $1 \times 2 = 2$ and $z$ gives 1. That is 5 rows. Only the one for $z$ is `NaN`, because it is missing from the left side.
:::

::: exercicio 3. Prove the lesson's `assert`
Show that, if the table on the right doesn't repeat a key, `merge(how="left")` returns exactly the number of rows on the left. Then say what the `assert` on the size doesn't guarantee.
:::
::: solucao
Each row on the left, with key $k$, produces one row per partner found on the right, or one row with missing values if there is no partner: $\max(1, r(k))$ rows, where $r(k)$ is how many times $k$ appears on the right. Without repetition, $r(k) \in \{0, 1\}$, and the maximum is always 1. Adding over the left side gives its size.

The `assert` doesn't guarantee that there was a partner. If all the keys on the right are written differently, with a space at the end, the size is still right and the new column comes back entirely missing. Count the missing values that the join created as well, or use `indicator=True`.
:::

::: exercicio 4. A mean in chunks
The file doesn't fit in memory, and you read it in parts. Why doesn't it work to keep the mean of each part? What should you keep? And for the median?
:::
::: solucao
The parts may have different numbers of values, and the mean of the means gives them all the same weight. Keep the sum and the count.
```python rodar
import io

import pandas as pd

text = "time\n61\n60\n58\n\n59\n64\n"
total = how_many = 0
means = []
chunks = pd.read_csv(io.StringIO(text), chunksize=4, skip_blank_lines=False)
for chunk in chunks:
    total += chunk["time"].sum()
    how_many += chunk["time"].count()
    means.append(chunk["time"].mean())
print("right:", round(total / how_many, 3))
print("mean of the means:", round(sum(means) / len(means), 3))
```
The median has no small summary that can be combined. It needs you to keep the values, to count how many times each one appears, if there are few, or to accept an approximation. The lesson [aula:groupby] explains which summaries can be combined and which can't.
:::

::: exercicio 5. Will it fit?
A table has 10 million rows, six `int64` columns and two of short text, with about 12 bytes per row in `str`. The program creates three intermediate tables of the same size and gives each one a name. Estimate the memory. Then propose two reductions. The texts have fewer than 100 different values.
:::
::: solucao
The whole numbers take $10^7 \times 6 \times 8 = 480$ MB. The texts, $10^7 \times 2 \times 12 = 240$ MB. That is 720 MB per table. With the original and three named intermediates, 2.88 GB, without counting what each operation uses inside.

First reduction: `category` for the texts, which come down to about 1 byte per row. The table falls to around 500 MB. Second: reuse the name, or chain the steps, so that each intermediate is discarded when the next is ready. The peak stays near two tables, about 1 GB. If the steps only add columns, copy-on-write already avoids part of the bill, because the untouched columns are shared.
:::

::: exercicio 6. When can the order be swapped?
Let `head(k)` keep the first $k$ rows, and let $F$ be a filter that looks at one row at a time. Find the condition on the table for filtering and then applying `head(k)` to give the same as the reverse, for *every* $k$. Prove it.
:::
::: solucao
**Condition:** the rows that pass the filter occupy the first positions, with no gap between them.

**If the condition holds.** The first $p$ pass. Either way, the first $\min(k, p)$ rows are left.

**If it doesn't.** There is a row that fails before one that passes. Let $i$ be the position of the first that fails. Before it there are $i - 1$ rows, all of which pass, and after it there is at least one that passes. Take $k = i$. Cutting first and filtering later leaves $i - 1$ rows. Filtering first leaves at least $i$ passing rows, and the cut keeps $i$. The results have different sizes.

With the lesson's times, 61, missing and 58, the filter `< 60` passes only the third. `head(2)` before the filter returns nothing; after it, it returns Caio. The condition holds when the table is sorted by the filter's own column, and that is why sorting before taking the beginning is a well-formed question.
:::

::: exercicio 7. The swap that looks perfect
Qualifying level. An optimiser swaps `s.sort_values().head(5)` for `s.nsmallest(5)`, which doesn't sort everything. The system by Baziotis and colleagues has this rule, and the condition it checks is that `s` is a `Series` [@baziotis2024, p. 8]. In what sense are the two programs equivalent? Give the condition that is missing, or show that none is.
:::
::: solucao
It depends on what you call the result: the values, or the whole `Series`, labels included.

**The values are always equal**, if all of them can be compared and none is missing. The five smallest of a list, with repetition and in ascending order, form a unique sequence. Any correct algorithm reaches it.

**The labels may differ when there is a tie.** If six rows have the smallest value, one is left out, and the two methods may disagree about which. `nsmallest` promises to keep the first ones to appear [@pandasnsmallest]. By default, `sort_values` uses an algorithm that doesn't promise to keep the order of ties; only `mergesort` and `stable` do [@pandassort].

```python rodar
import random

import pandas as pd


def compare(times, kind):
    draw = random.Random(1)
    values = labels = True
    for _ in range(times):
        s = pd.Series(draw.choices(range(6), k=60))
        a = s.sort_values(kind=kind).head(5)
        b = s.nsmallest(5)
        values &= a.tolist() == b.tolist()
        labels &= a.index.tolist() == b.index.tolist()
    return values, labels


print("default: equal values and labels?", compare(100, "quicksort"))
print("stable: equal values and labels?", compare(100, "stable"))
```

With the stable sort, the labels agree as well. The proof: it sorts by the pair (value, position), and `nsmallest` chooses the smallest by the same pair. With no tie between pairs, the order is unique.

The missing condition, then, is one of these: no tie at the boundary, a stable sort, or nobody using the labels afterwards. The last depends on the rest of the program. That is why the label weighs on whoever optimises: data that nobody asked for has to be preserved, because someone *might* look at it. There is a smaller flaw too: for a column of texts, in the version we used, `sort_values` works and `nsmallest` gives a `TypeError`.

**Criteria.** Separating value from label (2). Giving the counterexample of the tie (2). Proving the stable case (3). Noticing that equivalence depends on who is observing (3).
:::

## A research plan that fits in four weeks
**Question.** In public notebooks that use pandas, how often does a sum between two tables depend on labels created by pandas itself, and not by the author?

1. **Week 1, sample.** Draw 200 public notebooks with pandas, with the seed and the date recorded. Keep each one's version and licence. Discard copies of the same notebook.
2. **Week 2, instrument.** Write a program that records each alignment during the run: size of both sides, labels equal or not, repeated or not. Test it on pieces whose answer you know.
3. **Week 3, running.** Run the ones that finish, in an isolated environment, with no network. Count the ones that didn't run and say why.
4. **Week 4, reading.** Two people read, without talking to each other, 50 alignments drawn at random and classify them: intentional, without effect, or suspicious. Measure the agreement before discussing.

**Threats.** Only notebooks that run get in, and Pimentel and colleagues show that they are a minority. They may be the most careful ones, and the fault rate would come out lower than the real one. "Suspicious" is the reader's judgement, not proof of a mistake. A public notebook doesn't represent the program that closes a company's accounts.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | What kind it is | Holds when |
|---|---|---|
| The aligned sum has $\sum \max(1,a)\max(1,b)$ rows | proved, and checked on random draws | the lists of labels are different |
| The type of the whole is the highest type among the parts | proved | ordinary numbers and texts, on the three-rung ladder |
| One missing value takes `int64` to `float64` | documented, and seen in this lesson | default types, pandas 3.1.2 |
| Missing keys pair up in `merge` | documented | pandas; SQL does the opposite |
| 4.03% of notebooks repeated the result | measured | public notebooks [@pimentel2019] |
| Up to 500,000 rows, the library matters little | measured | four data sets, on one server [@mozzillo2023] |
| "Have 5 to 10 times the memory of the data" | the author's experience, in 2017 | order of magnitude [@mckinney2017] |
| A manual correction with a reason and an expected value | this lesson's proposal | when someone answers for the number |

**How far we read.** Of the thirteen authored works cited here, one was read only in the abstract and two in full, the ones by McKinney. Of the other ten we read parts, and the list of sources says which.

## Open problems
::: aberto Order without the price of order
Petersohn lists as a challenge a system that preserves the order the person sees without keeping in order everything the person doesn't see [@petersohn2021, p. 31 and 32]. *How to investigate:* record, in real programs, which intermediate results someone looked at, and work out how much sorting was unnecessary. *Threat:* someone who didn't print the table may have relied on the order further on. *What would change the conclusion:* finding that almost all the sorting is used.
:::

::: aberto Proving that two pandas programs are equal
Swapping one piece for a faster one means guaranteeing that nothing changed. Baziotis and colleagues point out that Python has no formal semantics, and they check conditions while the program runs [@baziotis2024, p. 3]. Exercise 7 shows that even a short rule hides a question: equal for whom? *How to investigate:* generate small tables with ties, missing values and repeated labels, and compare the two sides of each rule. *Threat:* random draws only find differences; they don't prove that there are none.
:::

::: aberto One way of saying "there is no value"
pandas lives with `NaN`, `NaT`, `None` and `<NA>`, and the documentation warns that cases of the last one may still change [@pandasmissing]. *How to investigate:* run the test suites of projects that use pandas with nullable types in place of the default ones, and classify the failures. *Data:* open projects with good test coverage. *Threat:* a well-tested project doesn't represent the notebook with no tests at all.
:::

## How to go on
Read the paper by Petersohn and colleagues as far as section 4: it is the best explanation of what a DataFrame is [@petersohn2020]. Then McKinney's six pages, to see which decisions from 2010 still live in the library [@mckinney2010]. And his text from 2017, a rare case of an author listing what he dislikes in his own work [@mckinney2017].

Before you move on, choose a notebook of yours that produced a number somebody used. Restart it, run everything and compare. If the number is different, look for the lines with `.loc` and a value typed by hand. For each one, write down who asked and why. The one left without an answer is the first conversation to arrange.
