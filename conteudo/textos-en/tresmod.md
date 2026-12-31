# ideia
## To answer is not to mix up two pasts
The first pass showed three models giving the same number. They stop agreeing when the question changes. To find out **which** questions each one can take, there is no need to argue about preference. There is an exact test.

Think of what reaches the bank as a list: on such a day, such a system said the balance was so much, counting from such a date. That list is the **history**. A model keeps part of it and throws the rest away.

::: definicao What a model can answer
Let $m(h)$ be what the model keeps after history $h$, and $q(h)$ the right answer to a question. The model **answers** $q$ when there is a query $c$ such that $q(h) = c(m(h))$ for every possible history $h$.
:::

::: teorema The test of the two pasts
A model answers a question if, and only if, no two histories are kept in the same way and call for different answers.
:::
::: demonstracao
If the query $c$ exists and two histories have $m(h) = m(h')$, then $q(h) = c(m(h)) = c(m(h')) = q(h')$. No pair gets in the way.

If no pair gets in the way, define $c$ like this: given a kept state, take any history that leads to it and return its answer. Since every history with that state has the same answer, the choice does not matter, and $c$ is well defined.
:::

The theorem depends on no database and no language. Its second half says that some query exists, not that it is short or fast. Comparing schemas by what they can answer is an old theme in database theory, and the version above is a simplification made for this lesson. [aula:medallion] uses the same family of ideas to decide what a layer may throw away.

## Who remembers what, with opinion left out
The test can be run by brute force. The program builds every three-day history in which, each day, a balance of 4 or 5 thousand may arrive from system A or B, counting from that day or an earlier one. Then it looks for pairs that get in the way.

There are four models rather than three, because the star leads two lives. The **photo** is written every night and never touched again. The **rebuilt** one is recalculated when a correction arrives.

::: experimento Four questions against four memories
To fit the page, the last arrival always wins.
```python rodar
from itertools import product


def arrivals(day):
    cases = product((4, 5), "AB", range(1, day + 1))
    return [None] + list(cases)


def upto(history, day):
    return [c for c in history[:day] if c]


def balance(rows, valid_on=9):
    fits = [c for c in rows if c[2] <= valid_on]
    return fits[-1][0] if fits else 0


keeps = {
    "3NF": lambda h: balance(upto(h, 3)),
    "photo": lambda h: tuple(balance(upto(h, d), d) for d in (1, 2, 3)),
    "rebuilt": lambda h: tuple(balance(upto(h, 3), d) for d in (1, 2, 3)),
    "vault": lambda h: h,
}
question = {
    "balance today": lambda h: balance(upto(h, 3)),
    "day 2, as known then": lambda h: balance(upto(h, 2), 2),
    "day 2, as known now": lambda h: balance(upto(h, 3), 2),
    "who said so": lambda h: (upto(h, 3) or "?")[-1][1:2],
}


def answers(model, q, histories):
    seen = {}
    for h in histories:
        r = question[q](h)
        if seen.setdefault(keeps[model](h), r) != r:
            return "no"
    return "yes"


histories = list(product(*(arrivals(d) for d in (1, 2, 3))))
print(len(histories), "possible histories")
print(f"{'':22}" + "".join(f"{m:>9}" for m in keeps))
for q in question:
    row = [answers(m, q, histories) for m in keeps]
    print(f"{q:22}" + "".join(f"{x:>9}" for x in row))
```
:::

```svg alt="Grid of four questions by four models; 3NF answers one, each star answers two, and the vault answers four" legenda="Filled cell: the model answers. Dashed cell: there are two pasts it cannot tell apart. The two stars swap places in the middle rows."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="174" y="26" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">3NF</text><text x="236" y="26" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">photo</text><text x="298" y="26" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">rebuilt</text><text x="360" y="26" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">vault</text><text x="10" y="69" fill="#e6edf3" font-size="15" text-anchor="start">balance today</text><rect x="146" y="44" width="56" height="38" rx="6" fill="#6aaeff"/><text x="174" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><rect x="208" y="44" width="56" height="38" rx="6" fill="#facc15"/><text x="236" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><rect x="270" y="44" width="56" height="38" rx="6" fill="#f472b6"/><text x="298" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><rect x="332" y="44" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="69" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><text x="10" y="115" fill="#e6edf3" font-size="15" text-anchor="start">day 2: knew</text><rect x="146" y="90" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="174" y="115" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="208" y="90" width="56" height="38" rx="6" fill="#facc15"/><text x="236" y="115" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><rect x="270" y="90" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="298" y="115" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="332" y="90" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="115" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><text x="10" y="161" fill="#e6edf3" font-size="15" text-anchor="start">day 2: know</text><rect x="146" y="136" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="174" y="161" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="208" y="136" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="236" y="161" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="270" y="136" width="56" height="38" rx="6" fill="#f472b6"/><text x="298" y="161" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><rect x="332" y="136" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="161" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><text x="10" y="207" fill="#e6edf3" font-size="15" text-anchor="start">who said so</text><rect x="146" y="182" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="174" y="207" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="208" y="182" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="236" y="207" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="270" y="182" width="56" height="38" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="298" y="207" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">no</text><rect x="332" y="182" width="56" height="38" rx="6" fill="#34d399"/><text x="360" y="207" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">yes</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="9s" repeatCount="indefinite" path="M174 36V232H236V36H298V232H360V36"/></circle></svg>
```

Read the middle rows slowly. The photo says what the bank **knew** on day 2, and cannot say what is known today about day 2. The rebuilt one does the opposite. Both are called a star, have the same columns and the same table name, and answer opposite questions. In "Break it on purpose", that difference lands on an auditor's desk.

The last column says "yes" four times for a rather unglamorous reason: the vault in the program keeps everything. What it charges for that is the subject of "Watch it run".

## What the studies compare when they compare the three
Yessad and Labiod study each approach, compare them and recommend [@yessad2016]. Bojičić and colleagues add a fourth model and use criteria such as resistance to change at the source, treatment of time and traceability [@bojicic2016]. We read only the abstracts of both. Notice the type of result: tables of qualities, with no measured time.

Naamane and Jovanovic built both things, a warehouse in Kimball's style and another with a Data Vault and a star on top, using telecoms test data. The title promises the effect on performance. The final table holds words, such as "high" and "complex", and not one query time [@naamane2016, p. 29 to 31]. That does not make the work useless: it shows that the construction is possible. It cannot support the claim that one model is faster than another, and it is sometimes cited for that.

This lesson does not repeat what each model is. The history and the dispute between the routes are in [aula:estrelafloco], and the parts of the vault in [aula:vault]. Whether to have a vault at all is decided in [aula:quandovault]. The question here is another: **with all three standing, how much does each question cost in each one?**

## Neighbours the comparison gets confused with
- **File format.** Storing by row or by column is a separate decision, covered in [aula:colunar]. Further on you will see an experiment in which it weighed more than the model.
- **Layers.** Bronze, silver and gold say how far the data has been treated, and not what shape it has. See [aula:medallion].
- **Semantic layer.** It is where the 90-day rule ought to live, and it serves any model underneath. See [aula:semantica].

# imagine
## The three papers agree because somebody checks them
The journey scene is right about something that arguments over models tend to lose: nobody asks which paper is correct. They ask what it is for.

It misleads in three other ways.

**The papers in the scene were born separately.** Each was made by someone who looked at the city. In a bank, one comes out of another. If the underground map is drawn from the street map, a wrong street becomes a wrong station, and the two agree in their mistake. Two models that match only confirm something that existed before they parted ways.

**The log has an author.** In a vault, each note came from a system, and two systems may write down different times for the same stop. It keeps both. It does not say which one counts.

**An old map looks like a new one.** The paper does not warn you that the bridge closed yesterday. In a table, the time of the last load has to be written next to the number. Without it, comparing two models is comparing two moments.

# preveja
## Three bets about cost
Before the next part, choose an answer to each sentence.

1. "The vault is slow because of the joins."
2. "To fetch one loan, the star is the fastest."
3. "Over 30 days of history, the star wins comfortably in any database."

All three are false in our trial, and the first is the most interesting, because almost everyone repeats it.

## Fewer tables, fewer mistakes by the person asking?
There is a cost that no execution plan shows: the person writing the wrong query. Intuition says that one wide table leads to fewer mistakes. Three research groups measured related things, and the set is better than any one of them.

**1989, people.** Robert Phillips gave six questions to 143 students, in his doctoral thesis at Virginia Tech. Some saw normalised tables, others saw tables already joined, others saw both. On questions that needed a join, those with the ready-made table made fewer errors of reasoning. On questions where the repetition had to be **undone**, it was the other way round. His conclusion: no level dominates unless you say what type of question will be asked [@phillips1989, p. 105 to 108].

**2011, people.** Schuff, Corral and Turetken compared a star with a traditional relational schema and found **no** significant difference in understanding. The result goes against earlier studies, including some by part of the same group [@schuff2011]. We only saw passages of the abstract.

**2025, programs.** Ryosuke Kohita put the same question to eight language models that write SQL. With synthetic data and no examples, the single table scored from 87% to 100%, and third normal form from 30% to 68%. With five examples in the prompt, third normal form went above 90% in seven of the eight. With a real database of scientific papers, the order **flipped**: the normalised schemas won, and on questions of adding and counting the average gap was 0.30 [@kohita2025, p. 4 to 6].

::: debate Single table against star, in Portuguese
Jonas Orso tested the same kind of program with public data from the Brazilian state of Santa Catarina, in Portuguese and in English. The single table beat the star consistently: the best model scored 71.74% on it and 60.00% on the best star case quoted [@orso2025]. We read the abstract.

It looks as if it contradicts Kohita. One difference may explain it: his losing table **repeated** papers, and counting rows gave the wrong answer. A wide table with a single grain does not have that defect. The explanation belongs to this lesson, and neither of them tested it.
:::

Thirty-six years apart, Phillips and Kohita describe the same mechanism. Joining is a mistake the database sometimes reports. Adding the same debt twice is a mistake that **always runs**. The useful question for your case stops being "which model is clearer?" and becomes "in this model, which mistake comes out without a warning?".

One detail in the 1989 thesis deserves a place on the wall of any data team. Those who were given the ready-made tables **and** the normalised ones tended to ignore the ready-made ones, even when they helped [@phillips1989, p. 105]. Publishing the star next to the source tables does not guarantee that anyone will use it.

# rodar
## The cost of a question has four parts
$$ \text{cost} = \underbrace{\text{read}}_{\text{bytes}} + \underbrace{\text{link}}_{\text{joins}} + \underbrace{\text{choose the version}}_{\text{history}} + \underbrace{\text{apply the rule}}_{\text{definition}} $$

3NF pays heavily on the second and the fourth. The star has already paid the last three during the load, and whoever queries only reads. The vault charges all four on the spot. The formula is a checklist made for this lesson, so that no part is forgotten, and not a model with constants.

A fifth is missing, one that does not belong to the query: **upkeep**. It appears further on.

## We measured the three, in two databases
We built the same lending data in all three models: 200 thousand loans, 6 instalments each, 100 thousand customers. The star has 30 daily photos, 6 million rows. The vault has two loads of each instalment and a hash key stored as text. Balances do not change between days, so that the answers can be compared. They are equal in all three, and the program checks that before it measures.

Each number is the median of seven runs, with everything in memory, on a laptop with an Apple M4 processor and 16 GB. PostgreSQL 18.7 stores by row, with indexes on the keys. DuckDB 2.0.1 stores by column, with 4 tasks in parallel. The script does not run on the page, because it needs a server.

| Question | Database | 3NF | Star | Vault |
|---|---|---|---|---|
| overdue per product, today | PostgreSQL | 216 ms | 58 ms | 2,508 ms |
| | DuckDB | 13 ms | 6 ms | 131 ms |
| one loan, today | PostgreSQL | 0.1 ms | 0.1 ms | 0.3 ms |
| | DuckDB | 1.8 ms | 1.6 ms | 17 ms |
| overdue on each of 30 days | PostgreSQL | 552 ms | 668 ms | not measured |
| | DuckDB | 25 ms | 11 ms | not measured |

```svg alt="Time bars: in PostgreSQL, 216, 58 and 2508 milliseconds; in DuckDB, 13, 6 and 131" legenda="The scale is logarithmic: each equal step multiplies the time. The vault in DuckDB is faster than 3NF in PostgreSQL. Engine and model both weigh, and neither explains the time alone."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="12" y="24" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">overdue per product, today</text><text x="12" y="58" fill="#a9b7c6" font-size="15" text-anchor="start">PostgreSQL, by row</text><text x="90" y="81" fill="#6aaeff" font-size="15" text-anchor="end">3NF</text><rect x="96" y="66" width="139" height="18" rx="4" fill="#6aaeff"/><text x="241" y="81" fill="#e6edf3" font-size="15" text-anchor="start">216 ms</text><text x="90" y="105" fill="#facc15" font-size="15" text-anchor="end">star</text><rect x="96" y="90" width="96" height="18" rx="4" fill="#facc15"/><text x="198" y="105" fill="#e6edf3" font-size="15" text-anchor="start">58 ms</text><text x="90" y="129" fill="#34d399" font-size="15" text-anchor="end">vault</text><rect x="96" y="114" width="220" height="18" rx="4" fill="#34d399"/><text x="322" y="129" fill="#e6edf3" font-size="15" text-anchor="start">2,508 ms</text><text x="12" y="164" fill="#a9b7c6" font-size="15" text-anchor="start">DuckDB, by column</text><text x="90" y="187" fill="#6aaeff" font-size="15" text-anchor="end">3NF</text><rect x="96" y="172" width="47" height="18" rx="4" fill="#6aaeff"/><text x="149" y="187" fill="#e6edf3" font-size="15" text-anchor="start">13 ms</text><text x="90" y="211" fill="#facc15" font-size="15" text-anchor="end">star</text><rect x="96" y="196" width="21" height="18" rx="4" fill="#facc15"/><text x="123" y="211" fill="#e6edf3" font-size="15" text-anchor="start">6 ms</text><text x="90" y="235" fill="#34d399" font-size="15" text-anchor="end">vault</text><rect x="96" y="220" width="123" height="18" rx="4" fill="#34d399"/><text x="225" y="235" fill="#e6edf3" font-size="15" text-anchor="start">131 ms</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="4s" repeatCount="indefinite" path="M96 123H314"/></circle></svg>
```

Now the bets.

**"The vault is slow because of the joins."** Only in part. In DuckDB, we replaced the search for the latest version with a table that already held only the current versions, and left every join in place. In that round, the time fell from 90 to 50 ms. Almost half the cost was **choosing the version**, the third part. That is why the helper tables of [aula:vault2] exist.

**"To fetch one loan, the star is the fastest."** In PostgreSQL, all three answer in under half a millisecond. With an index, the small question is cheap in any model. Anyone who picks a star for customer service screens is solving a problem they do not have.

**"Over 30 days, the star wins comfortably."** In PostgreSQL it did not win. The median was worse, and the ranges overlap: from 499 to 697 ms in 3NF, from 462 to 968 in the star. Six million rows is a lot of reading for something that stores by row. In DuckDB, which reads only three columns, it took less than half the time.

::: limite What cannot be concluded from this
One computer, one size, three questions. Between two rounds in DuckDB, the same vault query gave 131 and 90 ms, so small differences mean nothing. 3NF got the 30 days right only because balances in this test do not change: with payments in between, it would have no way to answer, and comparing times would lose its meaning. The 32-letter text key counts against the vault; in binary, it takes half the space.
:::

## A much-cited experiment, redone with its own numbers
[aula:quandovault] cites a master's dissertation from Rostock that compared a star and a vault on 13 queries, on the same server, by row and by column. It publishes the times in an appendix [@schiller2016, p. 76]. The program uses those times, in seconds, rounded.

```python rodar
from math import exp, log

row_star = [62.0, 59.2, 60.7, 48.8, 30.5, 33.6, 56.8, 53.4, 41.2, 40.2, 80.1, 80.8, 51.2]
row_vault = [70.0, 61.4, 62.3, 58.2, 60.3, 47.1, 51.8, 56.7, 42.0, 40.3, 80.2, 133.7, 49.3]
column_star = [1.39, 1.30, 1.32, 1.98, 2.00, 1.98, 1.97, 2.10, 1.98, 1.90, 2.80, 2.90, 2.76]
column_vault = [4.14, 5.08, 5.03, 8.59, 8.97, 8.21, 9.64, 9.27, 8.56, 8.56, 14.80, 13.73, 13.62]


def ratios(vault, star):
    r = sorted(v / e for v, e in zip(vault, star))
    mean = exp(sum(map(log, r)) / len(r))
    return mean, r[0], r[-1]


for name, v, e in (
    ("by row", row_vault, row_star),
    ("by column", column_vault, column_star),
):
    mean, low, high = ratios(v, e)
    print(f"{name:11} vault/star: mean {mean:.1f}, from {low:.1f} to {high:.1f}")
total = sum(row_vault) / sum(column_vault)
print(f"switching the vault from row to column: {total:.0f} times")
```

By row, the vault was 20% slower on average, and in two queries it was slightly faster. By column, it was 4.3 times slower. The last calculation is the one that changes the conversation: within the vault itself, moving storage from row to column gave a 7-fold gain. **The choice of format weighed more than the choice of model.**

Three cautions before taking this to a meeting.

**The machine had 4 GB of memory and a spinning disk** [@schiller2016, p. 59]. A 13 GB vault does not fit there. By row, both models spent most of their time waiting for the disk, which brings anything close to anything.

**Each query was run in a sequence, with memory cleared beforehand** [@schiller2016, p. 61]. We found no repetitions and no measure of variation.

**The appendices do not agree with each other.** In the first table, query Q3.1 on the star takes 56,801.662 ms. In a later table of times, the same query, on the same model, takes 79,801.662. Q3.2 goes from 53,411.981 to 79,411.981 [@schiller2016, p. 76, 84]. The decimal places are the same, so it looks like a transcription error. We do not know which one is right, and the comparison chart depends on it. We used the first table.

The author is frank: he says the test does not allow a complete conclusion, because it used one size only, and that the vault he tested already carried a calculated table to help it [@schiller2016, p. 70]. Anyone who cites only the title misses that part.

## Upkeep costs too, and the sum has a turning point
Having the star ready only pays off if somebody asks often enough.

::: teorema When the copy pays for itself
A question costs $b$ on the base tables and $e < b$ on the star. Rebuilding the star costs $M$ per day. With $n$ questions a day, keeping it takes less work when
$$ n > \frac{M}{b - e} $$
:::
::: demonstracao
Without a star, the day costs $nb$. With it, $M + ne$. The second is smaller when $M < n(b - e)$, and $b - e$ is positive.
:::

With the times from our PostgreSQL, $b - e = 216 - 58 = 158$ ms. If the load takes 60 seconds, the break-even is 380 questions a day. In DuckDB, the difference is 7 ms, and the break-even goes above 8,500. The load time is invented.

The faster the engine, the harder it is to justify the copy **on speed**. That is the third condition on which this lesson's decision holds: the star can become a view, with no copied data. What a view does not do is remember. If the star keeps photos, it has stopped being a copy and become memory, and the sum above does not decide on its own.

# linhas
## Lines 4 and 9: "overdue" fits three different sums
The example in the first pass has one instalment per loan, and that hides a question. The 3NF query adds up late **instalments**. The star query adds up the balance of the **loan** that is late. With a single instalment, it is the same thing. With two, it stops being so.

::: experimento One table, three totals
Ana has two loans, and one instalment 120 days late. Bia is 30 days late.
```sql rodar
CREATE TABLE instalment (customer VARCHAR, loan VARCHAR,
                         balance INTEGER, late INTEGER);
INSERT INTO instalment VALUES
  ('Ana', 'C1', 500, 120), ('Ana', 'C1', 500, 90),
  ('Ana', 'C1', 500, 0),   ('Ana', 'C2', 2000, 0),
  ('Bia', 'C3', 800, 30),  ('Bia', 'C3', 800, 0);
SELECT sum(balance) FILTER (late > 90) AS by_instalment,
       sum(balance) FILTER (worst_loan > 90) AS by_loan,
       sum(balance) FILTER (worst_customer > 90) AS by_customer
FROM (
  SELECT *,
         max(late) OVER (PARTITION BY loan) AS worst_loan,
         max(late) OVER (PARTITION BY customer) AS worst_customer
  FROM instalment
);
```
:::

```svg alt="Three boxes, one inside the other: the late instalment of 500, the loan of 1,500 and the customer with 3,500" legenda="The debt is the same. Each definition of overdue draws a bigger box around the previous one, which is why the sums never change order."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="10" y="14" width="380" height="196" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="24" y="50" width="250" height="146" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="38" y="88" width="104" height="94" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="376" y="38" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">customer Ana</text><text x="262" y="76" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">loan C1</text><text x="90" y="112" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">late</text><rect x="50" y="124" width="80" height="44" rx="6" fill="#6aaeff"/><text x="90" y="152" fill="#10151c" font-size="17" text-anchor="middle" font-weight="700">500</text><rect x="150" y="124" width="50" height="44" rx="6" fill="#facc15"/><text x="175" y="152" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">500</text><rect x="208" y="124" width="50" height="44" rx="6" fill="#facc15"/><text x="233" y="152" fill="#10151c" font-size="15" text-anchor="middle" font-weight="700">500</text><rect x="288" y="124" width="88" height="44" rx="6" fill="#34d399"/><text x="332" y="152" fill="#10151c" font-size="17" text-anchor="middle" font-weight="700">2,000</text><text x="12" y="234" fill="#6aaeff" font-size="15" text-anchor="start">instalment: 500</text><text x="200" y="234" fill="#facc15" font-size="15" text-anchor="middle">loan: 1,500</text><text x="388" y="234" fill="#34d399" font-size="15" text-anchor="end">customer: 3,500</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M90 118H175H233H332"/></circle></svg>
```

500, 1,500 and 3,500. None is wrong, and each serves someone. Whoever collects wants to know what has already fallen due: 500. The Brazilian rule treats as a problem asset the **instrument** more than 90 days late [@cmn4966, art. 3], which leads to the loan: 1,500. And when one instrument falls into the third stage of risk, it orders the same counterparty's other instruments to go with it, with an exception for those of much lower risk [@cmn4966, art. 37, § 5 and 6]: 3,500. Reading the three queries in the light of the rule belongs to this lesson, and it is not accounting advice. What each stage means is in [aula:perdaesperada].

::: teorema The three sums have an order
If balances are not negative, then, for any cut-off,
$$ \text{by instalment} \le \text{by loan} \le \text{by customer} $$
:::
::: demonstracao
If an instalment is past the cut-off, the worst lateness of its loan is past it too, and so is the customer's. The set of rows added in the first sum is inside that of the second, which is inside that of the third. Adding more rows with non-negative balances does not lower the total.
:::

The theorem gives a cheap alarm. If one day the total by loan shows up **smaller** than the total by instalment, some load has a defect, whichever rule was adopted.

## Lines 5 and 12: keep the cause, and not the verdict
The star in the lesson keeps `days_late`. It could keep an `overdue` column, with yes or no. It would take less space and look clearer. It would be an expensive mistake.

::: teorema The number answers every cut-off; the verdict, a single one
With `days_late` stored, the sum of what is more than $t$ days late can be worked out for every $t$. With the verdict "over 90" stored, it cannot be worked out for any other whole $t$, from zero upwards.
:::
::: demonstracao
For the number, the condition $\text{days} > t$ is checked row by row. For the verdict, use the test of the two pasts. If $t < 90$, compare a loan $t$ days late with another $t + 1$ days late: the verdict is "no" on both, and only the second is past $t$. If $t > 90$, compare one at 91 days with another at $t + 1$: the verdict is "yes" on both, and only the second is past $t$.
:::

```sql rodar
CREATE TABLE photo (loan VARCHAR, balance INTEGER, days_late INTEGER);
INSERT INTO photo VALUES ('C1', 8000, 0), ('C2', 5000, 95),
                         ('C3', 12000, 75), ('C4', 3000, 120);
CREATE TABLE cutoff (rule VARCHAR, above INTEGER);
INSERT INTO cutoff VALUES ('management', 60), ('regulation', 90),
                          ('collection', 5);
SELECT c.rule, c.above, sum(f.balance) AS overdue
FROM cutoff AS c JOIN photo AS f ON f.days_late > c.above
GROUP BY ALL
ORDER BY c.above;
```

Three departments, three cut-offs, one table. The cut-off became data, with a name. Compare it with the fix in the first pass, which had a single cut-off: that one works when the company agrees on one definition. When there are three legitimate ones, forcing a single one pushes the other two into spreadsheets.

There is a limit. A rule such as the one by customer, with the exception in the regulation, is not a cut-off on one column. In that case, store the cause **and** the verdict, with the version of the rule that produced it.

## What the daily check proves
The decision in this lesson has the three models compared every day. When the totals match, what do we know?

::: experimento Two equal days and a defect that was already there
The `photo` view adds up by loan. The other sum adds up by instalment.
```sql rodar
CREATE TABLE instalment (loan VARCHAR, balance INTEGER, late INTEGER);
CREATE VIEW photo AS
SELECT loan, sum(balance) AS balance, max(late) AS late
FROM instalment GROUP BY loan;
CREATE VIEW compared AS
SELECT (SELECT sum(balance) FROM instalment WHERE late > 90) AS tnf,
       (SELECT sum(balance) FROM photo WHERE late > 90) AS star;
INSERT INTO instalment VALUES ('C2', 5000, 95), ('C3', 12000, 75);
CREATE TABLE days AS SELECT 1 AS day, * FROM compared;
INSERT INTO instalment VALUES ('C5', 700, 40), ('C5', 700, 10);
INSERT INTO days SELECT 2, * FROM compared;
UPDATE instalment SET late = 91 WHERE loan = 'C5' AND late = 40;
INSERT INTO days SELECT 3, * FROM compared;
SELECT *, star - tnf AS difference FROM days ORDER BY day;
```
:::

On days 1 and 2, everything matches. The two definitions were already different. What was missing was a loan that told them apart. The daily check tests **today's data**, and not whether the rules are equal.

Can equality be proved instead of awaited? In general, no program decides it. For the query language on which the main part of SQL is based, knowing whether one query is always contained in another is an undecidable problem [@abiteboul1995, chap. 6]. And if a program could decide equality, it could decide containment: $A$ is contained in $B$ when $A$ and "$A$ and $B$" are equal.

What can be done is to create the loans that tell the rules apart, before the portfolio creates them. For this question, a short list goes a long way: a loan with two instalments, only one of them late; one at exactly 90 days; a customer with two loans; a loan fully paid; a zero balance; a correction with an old date. Run the models over that make-believe portfolio at every change of code. How to compare the real data, loan by loan, is in [aula:reconciliar].

## The order of loading is also part of the answer
One last cause of difference is in no rule at all. If 3NF is read at 8:02 and the star was loaded at 6:00, the 7 o'clock payments explain the gap. Before investigating, compare all three **up to the same instant**. [aula:htap] proves that the part furthest behind decides which instant is possible.

# quebre
## The star that was corrected
The defect in the first pass, a cut-off written in two places, makes a noise: two different numbers on the same screen. This one does not.

Loan C2 stood at 4,000 from 15 September, according to the core system. On the 28th a correction arrived: from the 15th, the right value was 5,000. What was the balance on the 20th?

```sql rodar
CREATE TABLE arrived (loan VARCHAR, valid_from DATE, loaded DATE,
                      balance INTEGER, source VARCHAR);
INSERT INTO arrived VALUES
  ('C2', '2026-09-01', '2026-09-01', 5000, 'core'),
  ('C2', '2026-09-15', '2026-09-15', 4000, 'core'),
  ('C2', '2026-09-15', '2026-09-28', 5000, 'correction');
SELECT q.question, c.balance, c.source
FROM (VALUES
  (1, 'what the bank knew on the 20th', DATE '2026-09-20'),
  (2, 'what is known today of the 20th', DATE '2026-09-30')
) AS q(n, question, known_by)
JOIN arrived AS c
  ON c.valid_from <= DATE '2026-09-20' AND c.loaded <= q.known_by
QUALIFY row_number() OVER (
  PARTITION BY q.n ORDER BY c.valid_from DESC, c.loaded DESC) = 1
ORDER BY q.n;
```

Both answers are right. Whoever asks "what was the balance on the 20th?" hardly ever says which of the two they want. The difference between the two dates, that of the fact and that of its arrival, is in [aula:fato] and [aula:scd]. What belongs to this lesson: **each model picks a reading without saying so**. The photo that is never rebuilt answers the first. The rebuilt star, the second. 3NF answers about today and does not know there was a question.

A star can change sides in one night. A well-meant reprocessing run, to "fix September", swaps the first reading for the second in every row. The table keeps its name. Whoever used it as proof has lost it.

Two cheap defences: a `rebuilt_on` column in each photo, and a ban on reprocessing a photo that has already been handed to someone outside. Anyone who wants both readings creates two tables.

## Three loans in forty
Alameda Bank, the people and the numbers in this scene are fictional.

In March, the auditor Noêmia asked for the balance of 40 loans "on 20 September". Raul looks after the star. He answered in an afternoon, with a spreadsheet and a chart. Nobody complained.

In October came the second round: for the same 40, which system did each balance come from? The star does not keep that, and the request went to Iolanda, who looks after the vault. She brought the source and, out of habit, the balance. In 37, all equal. In 3, not. Raul had written 5,000 where the bank, on the 20th, knew 4,000.

Iolanda took an hour to understand it and another to decide what to do with it. The star had been rebuilt on 29 September. Raul had not got the query wrong. He had answered "what is known today". Noêmia, judging by the October request, wanted "what was known".

```svg alt="Timeline of September: on the 15th 4,000 arrives, on the 28th a correction of 5,000 arrives that applies from the 15th, and the question is about the 20th" legenda="The correction of the 28th goes back in time and changes the answer about the 20th. On the left, what the bank knew that day. On the right, what it knows now."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><path d="M20 92H384" stroke="#a9b7c6" stroke-width="3"/><circle cx="70" cy="92" r="8" fill="#6aaeff"/><text x="70" y="122" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">15</text><circle cx="188" cy="92" r="8" fill="#facc15"/><text x="188" y="122" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">20</text><circle cx="300" cy="92" r="8" fill="#f472b6"/><text x="300" y="122" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">28</text><text x="70" y="72" fill="#6aaeff" font-size="15" text-anchor="middle">4,000 arrives</text><text x="300" y="72" fill="#f472b6" font-size="15" text-anchor="middle">fix: 5,000</text><text x="188" y="72" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">the question</text><text x="12" y="28" fill="#a9b7c6" font-size="15" text-anchor="start">September</text><path d="M300 54Q188 18 78 54" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5"/><rect x="12" y="142" width="180" height="70" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="102" y="168" fill="#e6edf3" font-size="15" text-anchor="middle">what was known</text><text x="102" y="196" fill="#6aaeff" font-size="18" text-anchor="middle" font-weight="700">4,000</text><rect x="208" y="142" width="180" height="70" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="298" y="168" fill="#e6edf3" font-size="15" text-anchor="middle">what is known</text><text x="298" y="196" fill="#f472b6" font-size="18" text-anchor="middle" font-weight="700">5,000</text><circle class="pulso" r="6" fill="#f472b6"><animateMotion dur="4s" repeatCount="indefinite" path="M300 54Q188 18 78 54"/></circle><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="4s" repeatCount="indefinite" path="M20 92H188"/></circle></svg>
```

She went to Raul first. He was silent, and then said: "the question was ambiguous". It was. He also said: "if you send only the source, without the balance, nobody will notice". That was true as well, and both of them knew it.

Raul had a reason that was not vanity. The year before, a colleague had reported a mistake of his own, and the report turned up in his appraisal as "rework with the auditors". Berenice, who runs the area, was counting on a third year with no findings and had written that into the team's plan. Noêmia, for her part, had already closed a chapter of her report with the March spreadsheet. Reopening it would cost her a week and an awkward conversation with her own manager.

All four stood to lose something from the truth. None of them had done anything wrong.

### A colleague's error is the one most often kept quiet
Anna Gold, Ulfert Gronewold and Steven Salterio tested a similar situation with 198 auditors at a large firm in Germany. Each read a case in which an error is discovered in a working paper that had already been reviewed, and said, from 0 to 10, how likely they were to report it. The error was their own or a colleague's. The office in the case was described as open about errors or as a place where erring has consequences [@gold2010, p. 18 and 19].

When the error was **their own**, the climate did not change the willingness to report: 8.65 in the open office and 8.80 in the other, with no significant difference. When it was **a colleague's**, it did: 8.91 against 7.86 [@gold2010, p. 24]. Where people are punished, they report themselves and shield the other person.

The caveats matter. This is the preliminary version of the study, and the article published in 2014 may bring adjustments. Everyone answered about a case on paper, and a third gave the top mark. Saying you would report is not reporting. The study also dealt with errors, and Raul's was not even an error. The use made of it here is modest: Iolanda's silence, had it come, would not have been a flaw of character. It would have been the predictable effect of what happened to that colleague the year before.

### Three ways forward, none of them free
**Send only the source.** Nobody is exposed today. Noêmia signs a report with three balances that do not answer her question, and the difference sits in the vault, dated, waiting for the next curious person.

**Send the correction as a "technical adjustment".** It goes out quickly. If she asks what changed, the short answer will look like a hiding place.

**Send both readings, saying why the first answer was the other one.** It is the dearest way. It reopens the March chapter and exposes that the star was rebuilt with no record.

They took the third, with a condition from Raul that was fair: the message would be signed by both of them, and would say "reading", and not "error". Iolanda set another: that it went out the same day, before anyone asked Berenice to revise the wording.

"Noêmia, your March question has two readings, and in 3 of the 40 loans they give different numbers. The March spreadsheet shows the balance on the 20th as we know it today. If the question is what the bank knew on that day, the values are those in the new column. The difference comes from corrections that arrived on 28 September. Which of the two readings does your test use? Both can be reproduced, the second only in the vault. The star was recalculated on 29 September and did not record that; from this week, it does."

The price came. Noêmia widened the sample from 40 to 120 loans, and Iolanda and Raul lost nine days. The report carried a finding about the unrecorded reprocessing. Berenice lost her third clean year and spoke to nobody for two days. Then she said the sentence that changed something: that last year's "rework" had been this too, and that she was going to correct that appraisal.

Nobody knows whether it was the best way out. Had Noêmia replied "today's reading is fine for me", the nine days would have been spent on a scruple. They decided without knowing.

::: exercicio The answer that has already gone out
A hospital told the health authority how many beds were occupied on 12 May: 318. The figure came from a table that was later rebuilt. On the day, the dashboard showed 291, because one ward recorded its admissions late. The authority now asks for the "series as it was seen at the time". You find the difference, and whoever answered the first time is on holiday. Write the message to the authority, in up to eight lines, and say whom you speak to before sending it.
:::
::: solucao
**Before:** whoever runs the area and answers for the information, on the same day. The person on holiday need not be interrupted, and their name does not go in the message.

**One version:** "The figure for 12 May has two readings. On the day, the dashboard showed 291. One ward recorded admissions late, and the corrected count is 318, the one we sent in June. Both are right for different questions: 291 is what could be seen, and 318 is what there was. The series follows with both columns and the date of each correction. For the days before April, we did not keep what could be seen, and the column is empty for that reason. If your decision used the June figure as 'what could be seen', we can talk today."

**Marking, from 0 to 5.** Gives both numbers and says what each measures (1). Explains the cause without pointing to a person or ward as guilty (1). Says what cannot be recovered (1). Offers help with the effect of the earlier answer (1). Tells whoever answers for the area first, without using that to delay (1).
:::

**One step up.** A principal reads the case and changes the form: every audit request with a date now carries the question "as it was known, or as it is known?", and the answer carries the name of the table and the day it was rebuilt. Whoever leads reads their own part. "Three years with no findings" was a target that measured silence. While it stood, the safest course for everyone was not to look at the balance.

## What most often breaks with three models
| What you see | What it usually is |
|---|---|
| the star has loans that 3NF does not | a deletion at the source that the load does not capture; see [aula:cdc] |
| the vault has two balances for the same day | two systems disagree, and nobody has chosen which one counts |
| everything matches, except on the first of the month | different time zones or cut-off times |
| the difference is always the same | a fixed row, such as the "unknown" customer, on one side only |
| it matches in total and not per product | a loan changed product, and one of the models keeps the old one |

The last row is the most treacherous. The total hides swaps inside it. Compare at the lowest level that both ends have.

# agora
## Exercises, from reading to qualification
::: exercicio Who can answer?
For each question, say which models answer it: 3NF with current values only, a daily photo never rebuilt, a complete vault. (a) How many loans exist today? (b) On what day did the balance of C2 last change? (c) How many corrections arrived with an old date in September? (d) What was overdue per product on the 12th, as known then?
:::
::: solucao
(a) All three. (b) The photo answers to the nearest day, and only for what it saw: two changes on the same day become one. The vault answers. 3NF does not. (c) Only the vault: the photo keeps each night's balance, and a balance that changes through a correction looks like one that changes through a payment. (d) The photo and the vault. In the vault, the query also needs the 90-day rule.
:::

::: exercicio Two models together
A bank keeps the photo that is never rebuilt **and** the rebuilt one. Of the four questions in the program in "The idea", which ones now have an answer? And does it still need a vault?
:::
::: solucao
Together, they answer everything each one answered: today's balance, day 2 as known then and day 2 as known now. "Who said so" is missing. To see that it really is missing, use the test: two histories with the same balances and dates, one entirely from system A and the other entirely from B, leave both photos the same.

If the audit never asks about the source, the pair solves it with far fewer parts. If it does, a source column in the photo covers the case of one system per loan, and stops covering it when two systems report the same loan on the same day.
:::

::: exercicio When the order breaks
The theorem of the three sums assumes balances that are not negative. Give an example in which the total by loan is smaller than the one by instalment, and say whether it is a defect.
:::
::: solucao
A loan has a late instalment of 500 and a credit of −200, from a payment made twice. By instalment, 500. By loan, 300. It is not a loading defect: it is a missing rule. Somebody has to decide whether the credit reduces the debt. Until they do, the theorem's alarm is still useful, because it takes the question to whoever can answer it.
:::

::: exercicio Does the copy pay for itself?
A dashboard makes 900 queries a day. Each takes 0.8 s on the base tables and 0.1 s on the star. Loading the star takes 12 minutes. (a) Does it pay for itself? (b) The engine is replaced, and the query on the base tables drops to 0.15 s. What now? (c) What reason would make you keep it all the same?
:::
::: solucao
(a) $M/(b-e) = 720/0.7 \approx 1{,}029$ queries. With 900, it does not pay in machine work. It may be worth it for the waiting: 0.8 s is a lot for a screen, and the sum treats time in the small hours and time at midday as if they were equal. (b) $720/0.05 = 14{,}400$. Far off. (c) If it keeps photos that the base tables do not, or if it is the only place where the rule is written and tested. The first reason is memory. The second can be met with a view.
:::

::: exercicio Redo the Rostock experiment
You have the times of 13 queries on two models, one run of each. Write what you would change in the design to be able to claim "the vault is X times slower", and what you still could not claim.
:::
::: solucao
Repeat each query at least ten times, in random order, and publish the range. Use three sizes, one of them larger than memory. Test the vault with and without a table of current versions, because they are separate costs. Give both models the same questions about history, since that is what the vault exists for: measuring only the present judges a tool by what it does not promise. Record version and configuration.

You still could not speak about another database, another proportion between facts and dimensions, or how long a person takes to write each query.
:::

::: exercicio Qualification level: the bank that got smaller
A credit cooperative has all three models. The six sources became two after a merger of systems. The new engine answers the dashboard's questions in 0.2 s straight from 3NF. Over the past three years, the yearly audit asked 4 questions about "what was known" and 31 about current values. The daily check failed 11 times in the year, 9 of them because of loading times. Two people look after everything, and one leaves in June. Recommend.
:::
::: solucao
There are at least two defensible answers.

**Go down to two.** Freeze the vault as it is, readable and backed up. Start keeping the raw data of both sources with its arrival date. Turn the star into a view, except for the daily photos, which are still written and never rebuilt. The audit's 4 questions are answered by the photo, and the source by the raw data, with manual work. This cuts one structure and almost all of the checking.

**Keep the vault and cut the rest.** Two sources still disagree, and the cooperative is regulated. The star becomes a view over the vault with a table of current versions. It costs more to maintain, and the person who leaves in June is precisely the risk.

The 9 timing failures say nothing about any model: they vanish when all three are read up to the same instant. Taking them out changes the impression that "the models diverge".

**Marking, from 0 to 10.** Separates copy from memory and does not throw the photos away (2). Uses the 4 questions, and not the fear of the audit (1). Notices that 9 of the 11 failures have another cause (2). Treats the June departure as part of the decision (1). Says what is lost in the chosen option (2). Says what would bring a change of mind, with a sign that can be measured (1). Makes sure the frozen vault stays readable (1).
:::

## A piece of research that fits into a month
**Question.** In your organisation, how many requests with a past date say which reading they want?

**Method.** Gather the data requests of the last six months that mention a date. Two people, separately, mark each one: "as it was known", "as it is known" or "cannot tell". Work out how often they agree. For ten of the ambiguous ones, answer both ways and see whether the number changes.

**Data.** The share of ambiguous requests and the share of answers that would change.

**Threats.** Whoever does the marking knows the systems and guesses more than they should. Requests made out loud do not appear. Ten cases show that the problem exists, and not how big it is.

# lembrar
## What is proof, what was measured and what is choice
| Claim | What kind it is |
|---|---|
| A model answers if it does not mix up two pasts with different answers | proved in this lesson |
| Keeping the days late serves any cut-off; keeping the verdict, one | proved |
| By instalment, by loan and by customer form a staircase | proved, with non-negative balances |
| Choosing the current version cost almost half the vault's time | measured by us, on one computer |
| By column, the vault took 4.3 times as long as the star | measured in 2016, one run per query [@schiller2016] |
| The type of question decides in which schema people err less | measured with 143 students [@phillips1989] and with eight language models [@kohita2025] |
| One model per role | choice: it depends on how many sources there are and on who asks about the past |

**How far we read.** Of the 11 works in this lesson, four were seen only in the abstract or in passages of it: Yessad, Bojičić, Orso and Schuff. The note on each one says so. No central argument rests on them alone.

::: debate Three models, or one model and several views?
**Several.** Kohita suggests keeping versions of the schema for different types of query, with normalised tables for what demands integrity and wide ones for look-ups [@kohita2025, p. 6]. It is Alameda Bank's decision, defended by another route.

**One only.** Every copy needs a load, an owner and a check, and our trial shows that column engines shorten the star's advantage to a few milliseconds.

**What decides.** Separate the two reasons for having another table. If it is **speed**, measure, and accept that the answer changes with the engine. If it is **memory**, no engine replaces it: what was not kept does not come back.
:::

## Open questions
::: aberto Choosing the model from the question, unaided
Kohita proposes a step that reads the question and chooses the schema before writing the query, and leaves it as future work [@kohita2025, p. 6 and 7]. **What is missing** is whether a wrong choice costs more than having a single schema. **Method:** the same questions, with and without the step, on a database with history. **Threat:** test questions are clearer than real ones.
:::

::: aberto A fair test for all three
We did not find, in this search, a published experiment that measures 3NF, star and vault with the same questions about the present **and** the past, at more than one size and with repetition. **Data:** a generated portfolio, with corrections that carry old dates. **Measure:** time, space and right answers. **What would change the conclusion:** if questions about the past cost the same on the star as on the vault, all the vault has left is the source.
:::

## Where to take this
- In [aula:catalogo], how to find which load a number came from.
- In [aula:contrato], where the phrase "as it was known" becomes part of the agreement.
- In [aula:backfill], how to redo a period without erasing what has already been handed over.

Two questions for Monday. The first, for your star: **"has this photo ever been rebuilt, and where is that written?"**. The second, for the next request with a date: "do you want what was known that day, or what is known today?".
