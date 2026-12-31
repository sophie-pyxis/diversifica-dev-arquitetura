# ideia
## The database does not keep the fact, it keeps someone stating the fact
The short part treats "the library opens at 9am" as a fact. Look again at the row that was recorded: it also carries "notice on the door" and "10 January". What the database knows, strictly speaking, is not the opening time. It is that **a notice said 9am on 10 January**. The library may have opened at 9.15 that day, and the row is still correct.

::: definicao Recorded fact
A **recorded fact** is a statement with its context: *about* what, *topic*, *value*, *source* (who states it), *valid from* (when it came to be so in the world), *noted on* (when we came to know) and *status* (confirmed, pending, withdrawn). The **current value** is not recorded: it is calculated, by a written rule, from the recorded facts.
:::

The distinction changes what counts as an error. If the library opens at 10am and the row says "notice, 9am", the notice was wrong and the record was right. Deleting the row would destroy the only proof that the notice was wrong. The record is truly wrong only when it attributes to someone a thing that person did not say.

Researchers proposed something similar for science in 2010. Paul Groth, Andrew Gibson and Jan Velterop gave the name **nanopublication** to the smallest unit that gets published: a core statement, with its associated context. The reason is practical. The same statement repeated in many places makes it hard to know whose it is and how much it is worth [@groth2010]. We read the abstract. A table with a source and a date is a nanopublication without the name.

## "Where did it come from" is three questions
Peter Buneman, Sanjeev Khanna and Wang-Chiew Tan separated two of them in 2001, for databases. **Why** is this piece of data here? The answer is the records that influenced its presence. **Where** was it copied from? The answer is the exact place the value left [@buneman2001, p. 1 and 2 of the manuscript]. Their example is a list of people who earn above the average. Every salary explains *why* Maria appears, because changing any of them changes the average. Her telephone number came *from* a single field.

| Question | At the library | What it is for |
|---|---|---|
| Where was it copied from? | from the notice on the door | checking the value |
| Why is it the valid one? | because it is the newest among the confirmed | checking the **rule** |
| Who answers for the record? | Rute, who read the notice and typed it | checking the copy |

The third row is the one most often missing. The W3C provenance standard has a place for it: the description of an origin is itself a thing with an author and a date, and so you can ask for the provenance of the provenance [@provdm, section 2.2.2]. If the notice said 9.30 and the table says 9am, the source is right and the copy is not. Without the name of whoever noted it down, the library takes the blame.

Lineage between tables, with millions of rows and no people, is the subject of [aula:catalogo]. Here each row is a statement somebody could dispute.

## Paper archives already knew that separating from the origin does damage
In 1841, an instruction from the French Ministry of the Interior ordered papers to be kept together **by origin**, and not by subject. It is the principle of *respect des fonds*. Francisco Cougo Junior, of the Federal University of Santa Maria in Brazil, went to read the original text and translated a passage that seems written for table designers. The draft of a letter and the letter do not go in the same group. The draft belongs to whoever wrote it, and the letter to whoever received it [@cougo2018, p. 350]. They are two statements about the same subject, with different owners.

The same instruction already dealt with the paper that matters to two places: keep it in one, and leave a **reference note** in the other [@cougo2018, p. 352]. It is the foreign key, 180 years early.

The idea has its critics. The article records the view that the instruction was little more than a rule to guide untrained officials, later given the air of a theory [@cougo2018, p. 356]. For us, the intention does not matter. What we take from it is the warning: whoever copies the library's telephone number into a list of "useful numbers" gains a better list to consult and loses what allowed it to be judged. Keep the statement next to its origin, and let the list by subject be a query.

## Four rules for when facts disagree
The short part used one rule: among the confirmed, the newest is valid. It is not the only one, and each has a defect with a name.

| Rule | Works when | Fails when |
|---|---|---|
| **The newest** | the world changes and the sources are equally good | the newest item is a rumour |
| **The most trusted source** | one source is responsible for the topic | it is good and it is late |
| **The majority** | the sources are independent | they copy one another |
| **Someone decides** | the case is rare and expensive | there are a thousand cases a day |

This family of problems is called **data fusion**. Jens Bleiholder and Felix Naumann define it as merging several records of the same real-world thing into a single, consistent and clean representation, and observe that most commercial systems of the time stopped before that step [@bleiholder2009]. That, too, is from an abstract. This lesson adds a caveat: the single representation is for **reading**. What gets kept is the statements that disagree.

## What stays with the neighbouring lessons
- Judging whether a source is any good, before noting it: [aula:avaliarfonte].
- Writing in a text what is source, calculation or hypothesis: [aula:tresmarcas].
- Redoing a decision because the source changed: [aula:corrigirfonte].
- Versions of a dimension, for reports: [aula:scd].
- Which **system** is in charge of a piece of data: [aula:fonteverdade].

Here the subject is the table: what it has to keep, which rule calculates the current value, and what that rule does when a source is wrong, gets old or asks to leave.

# imagine
## The two notices on the post get the date right and hide who read them
The comparison with the bus stop is right about the main thing. With a name and a date, the old notice stops being a mistake and becomes an explanation.

It misleads on three points.

**On the post, the day it was put up and the day it takes effect look the same.** A notice put up on 20 March may say "from 2 April". Anyone who notes only one date will be thirteen days out, in one direction or the other.

**The newest notice may be somebody else's.** A tired passenger writes by hand, in May, "not true, it leaves at 8". It is the most recent. It may also be the truest. The date alone does not decide, and neither does the logo.

**The post does not record who stopped looking.** A January notice still there in June may have been confirmed every day or forgotten for months. Both cases look the same.

# preveja
## "I remember who told me"
This is the prediction that makes people skip the source. Marcia Johnson, Shahin Hashtroudi and Stephen Lindsay gathered the research on how memory attributes a recollection to its origin. From the abstract, which is what we read, the origin does not come stamped like a label: people **infer** it from qualities of the recollection, with criteria that vary, and the process goes wrong. The phenomena linked to this include familiarity attributed to the wrong cause and the incorporation of fiction into fact [@johnson1993].

The lesson for a table is modest and strong. The value "10am" you may well remember in June. Who said it, you will reconstruct, and with the same confidence. Note it down when you hear it.

## "If most sources say so, it is right"
Xian Li and colleagues went to check, with data everybody imagined to be clean. They gathered what dozens of pages said about shares and about flights, and compared it with reference values. Place your bet before reading: for what share of the items did the pages give more than one value?

For 70% [@li2012, p. 1 of the PDF]. Among the share-price pages, accuracy ran from 54% to 97%, apart from one that had stopped updating and scored 6%; the average was 86% [@li2012, p. 5 of the PDF]. For flights, the average was 80% [@li2012, p. 6 of the PDF].

And the majority? Only 70% of the correct values were given by more than half of the pages. More than 10% of them did not even have more supporters than the wrong value [@li2012, p. 1 of the PDF]. These are two subjects, in English, measured in 2011, and the reference for shares was itself a vote among five well-known pages. What carries over is the size of the surprise: in public data that mattered and was cheap to check, disagreement was normal.

The reason for the disagreement deserves a bet too. In shares, 46% of the cases examined were a difference of **meaning**: the same field name for different periods. Old data explained 34% [@li2012, p. 4 to 6 of the PDF]. Before deciding who is right, check whether they are talking about the same thing. That is the subject of [aula:semantica].

## "It vanished from the list, so it is over"
Xin Luna Dong, Laure Berti-Equille and Divesh Srivastava followed twelve guides to restaurants in Manhattan, once a week, for eight weeks. In 467 cases, some guide took a restaurant off its list. They rang them all. How many had really closed?

It was 280, or 60% [@dong2009, p. 9 of the PDF]. In four cases out of ten, the restaurant answered the telephone. **Ceasing to say a thing is not saying the opposite.** For the library's table, the page that no longer shows the opening time does not tell you that it closed. If the silence matters, it deserves a row of its own: "website: opening time no longer shown, seen on 3 June".

The same data shows the price of prudence. When the rule came to require that at least two guides took the restaurant off the list, 94% of the conclusions were right, and only 34% of the closed ones were found [@dong2009, table 6]. Asking for confirmation trades error for delay. The next part puts that trade into a sum.

# rodar
## The same question has another answer depending on the day it was known
The lesson's function receives one day. The second is missing. Suppose the manager changed the opening time on 2 April and only said so on the 15th. And that, on 20 May, the porter said that in March the library was already opening at 8am.

::: experimento Two days in every question
The column `known_by` says how far our knowledge went. Predict the four answers before looking.
```sql rodar
CREATE TABLE fact (id INT, val VARCHAR, source VARCHAR,
                   valid_from DATE, noted_on DATE);
INSERT INTO fact VALUES
  (1, '9am',  'notice',  '2026-01-10', '2026-01-10'),
  (2, '10am', 'manager', '2026-04-02', '2026-04-15'),
  (3, '8am',  'porter',  '2026-03-01', '2026-05-20');
CREATE TABLE question (day DATE, known_by DATE);
INSERT INTO question VALUES
  ('2026-04-10', '2026-04-10'), ('2026-04-10', '2026-04-30'),
  ('2026-03-15', '2026-04-30'), ('2026-03-15', '2026-05-31');

SELECT q.day, q.known_by,
       arg_max(f.val, (f.valid_from, f.noted_on)) AS val,
       arg_max(f.source, (f.valid_from, f.noted_on)) AS source
FROM question AS q JOIN fact AS f
  ON f.valid_from <= q.day AND f.noted_on <= q.known_by
GROUP BY q.day, q.known_by ORDER BY q.day, q.known_by;
```
:::

About 10 April, whoever asked on that day heard 9am, and whoever asked at the end of the month heard 10am. Both answers are right. One is what was known, and the other is what came to be known. The lessons [aula:fato] and [aula:sourcing] show this pair with sales and with balances. What matters here is a property they assume: **the first answer has to stay the same for ever.**

```svg alt="Plane with the day it was noted on the horizontal axis and the day being asked about on the vertical. Four questions marked: those about 10 April give 9am and then 10am; those about 15 March give 9am and then 8am" legenda="Choose a row, the day being asked about, and move right, which is knowing more. The value changes although the past did not."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6">asks about</text><rect x="100" y="44" width="80" height="70" fill="#1e3a5f" stroke="#6aaeff" stroke-width="2"/><rect x="180" y="44" width="200" height="70" fill="#123a2e" stroke="#34d399" stroke-width="2"/><rect x="100" y="130" width="180" height="70" fill="#1e3a5f" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="130" width="100" height="70" fill="#3b3413" stroke="#facc15" stroke-width="2"/><g font-size="20" font-weight="700" text-anchor="middle"><text x="140" y="86" fill="#6aaeff">9am</text><text x="280" y="86" fill="#34d399">10am</text><text x="190" y="172" fill="#6aaeff">9am</text><text x="330" y="172" fill="#facc15">8am</text></g><g font-size="15" fill="#e6edf3"><text x="14" y="84">10 Apr</text><text x="14" y="170">15 Mar</text></g><path d="M100 216H384M376 210l8 6-8 6" stroke="#64748b" stroke-width="3" fill="none"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="180" y="240">15 Apr</text><text x="280" y="240">20 May</text><text x="230" y="262">day we came to know</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M110 104H370"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M110 190H370"/></circle></svg>
```

::: teorema The old answer repeats only if nobody writes in the past
Suppose a table in which rows are added and never changed or deleted, and in which `noted_on` is always the day of insertion. Then, for any day $k$ that is over, the answer to "what was valid on day $d$, knowing up to $k$?" is the same today as at the end of day $k$. If, on the contrary, someone can insert a row with `noted_on` earlier than the day of insertion, there is a question whose answer changes.
:::
::: demonstracao
**It repeats.** The answer depends only on the rows with `noted_on` $\le k$. Those that existed at the end of day $k$ are still there, unchanged. Those inserted later have `noted_on` $> k$ and do not come in. The set used is the same, and the rule is the same.

**It changes.** Let $r$ be the valid row for a pair $(d, k)$. Insert today a row with a different value, the same start date as $r$ or a later one that does not go past $d$, and `noted_on` equal to $k$, winning the tie-break. The answer for $(d, k)$ becomes the new one.
:::

Two consequences. `noted_on` has to be filled in **by the system**, and never by whoever is typing. And anyone who wants to record "I already knew this in March" writes it as another statement, with today's date. It is uncomfortable, and it is what separates a record from a convenient version of the past.

## "The newest is valid" goes silent when there is a tie
The lesson's rule uses `max` by date. If two sources speak about the same day, the result depends on which row arrived first.

::: experimento Three notices, six orders of arrival
The manager says 10am and the website says 11am, both for 2 April. The program tests every order of arrival and shows the possible endings.
```python rodar
from itertools import permutations

arrivals = [
    ("10am", "2026-04-02", "manager"),
    ("11am", "2026-04-02", "website"),
    ("9am", "2026-01-10", "notice"),
]


def outcomes(wins):
    finals = set()
    for order in permutations(arrivals):
        current = order[0]
        for new in order[1:]:
            if wins(new, current):
                current = new
        finals.add(current[0])
    return sorted(finals)


weight = {"manager": 2, "website": 1, "notice": 1}
print("date only:       ", outcomes(lambda n, c: n[1] > c[1]))
print("date or equal:   ", outcomes(lambda n, c: n[1] >= c[1]))
print("date and source: ", outcomes(lambda n, c: (n[1], weight[n[2]]) > (c[1], weight[c[2]])))
```
:::

With the date alone, the table may end at 10am or at 11am, with the same three notices. Swapping `>` for `>=` only changes who wins. The fix is a criterion that never ties between different rows: the date, then the weight of the source and, last, the row number. The tie-break does not need to be wise. It needs to be **written**, so that two people reach the same value. When two strong sources tie with different values, the short part is right: show the conflict and ask whoever owns the topic.

## When a worse and newer source should win
The manager gave the opening time five months ago. Yesterday, a reader gave another. Whom do you believe? It depends on three things: how often each is right, how long ago the manager spoke and how frequently this topic changes.

Suppose changes arrive at random, one every $m$ days on average. A value that was right $\Delta$ days ago is still current with probability $q = e^{-\Delta/m}$.

::: teorema The turning day
The old source was right with probability $a$ when it spoke, the new one is right with probability $b$ today, the errors are independent, and the two give different values. Then the new one is more likely to be right if, and only if,
$$ b > a\,e^{-\Delta/m} \quad\Longleftrightarrow\quad \Delta > m \ln\frac{a}{b} $$
:::
::: demonstracao
Call $p = a\,e^{-\Delta/m}$ the chance that the old value is the current one. The values differ, so at most one is right. The chance of only the old one is $p(1-b)$, and of only the new one is $b(1-p)$. The new one wins when $b(1-p) > p(1-b)$. The terms $bp$ cancel, and $b > p$ is left. Taking logarithms gives the second form.
:::

::: experimento The manager against the reader
The old source is right 98% of the time, and the new one 80%. The numbers are made up. The second part draws 40 thousand cases and looks only at those that disagree.
```python rodar
from math import exp, log
import random


def turning_day(old, new, years_between_changes):
    return 365 * years_between_changes * log(old / new)


for years in (0.5, 2, 10):
    days = turning_day(0.98, 0.80, years)
    print(f"changes every {years:>4} years: new one wins after {days:4.0f} days")


def simulate(days, old=0.98, new=0.80, years=2, times=40_000):
    draw = random.Random(3)
    still = exp(-days / (365 * years))
    older = newer = 0
    for _ in range(times):
        a = draw.random() < old * still
        b = draw.random() < new
        older += a and not b
        newer += b and not a
    return older / (older + newer)


print("\nwhen they disagree, the old one is right in:")
for days in (0, 60, 148, 365):
    print(f"  {days:3} days: {simulate(days):.0%}")
```
:::

With an opening time that changes every two years, the manager wins for five months, and then loses. The number in charge is not the quality of the sources. It is the **rhythm of the topic**. A telephone number that changes every ten years lasts two years without confirmation. A duty rota that changes every six months does not last two.

```svg alt="A curve that falls from 98% and crosses a horizontal line at 80% on day 148" legenda="The blue line is the manager getting old; the green one is the reader from yesterday. Before day 148 trust the old one, after it the new one. Confirming again takes the blue line back to the start."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 30V210H388" stroke="#64748b" stroke-width="3" fill="none"/><path d="M50 74H380" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><polyline points="50,43 66,48 83,52 100,57 116,61 132,65 149,69 166,72 182,76 198,80 215,83 232,87 248,90 264,93 281,96 298,100 314,103 330,105 347,108 364,111 380,114" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M172 74V210" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><circle cx="172" cy="74" r="7" fill="#facc15"/><g font-size="15"><text x="66" y="32" fill="#6aaeff">98%</text><text x="300" y="66" fill="#34d399">new, 80%</text><text x="290" y="136" fill="#6aaeff">old</text><text x="172" y="232" fill="#facc15" text-anchor="middle">day 148</text><text x="380" y="232" fill="#a9b7c6" text-anchor="end">day 400</text><text x="50" y="252" fill="#a9b7c6">chance the value is current</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 43 L66 48 L83 52 L100 57 L116 61 L132 65 L149 69 L166 72 L182 76 L198 80 L215 83 L232 87 L248 90 L264 93 L281 96 L298 100 L314 103 L330 105 L347 108 L364 111 L380 114"/></circle></svg>
```

::: limite What the sum does not guarantee
It assumes random change and independent errors. A school timetable changes in September, and not on any day. A rumour and a mistake often have the same cause. And the sum weighs the chance of being right, and not the damage of being wrong: for an allergy in a medical record, the question is never "which is more likely?". Use the formula to decide **when to confirm again**, and not to choose on its own.
:::

Confirming again sets the clock back to zero. So rereading the notice and finding the same 9am is an event, and deserves a row with a date. Whoever notes only changes cannot tell "still the same" from "nobody looked". The interval between rereadings has a sum of its own in [aula:corrigirfonte].

# linhas
## Eight columns, and what each one prevents
| Column | Rule | What it prevents |
|---|---|---|
| about, topic | names from a list, and not free text | "hours" and "opens at" becoming two topics |
| value | as the source put it | silently correcting the source |
| source | mandatory | "somebody said" |
| valid from | from the source; it may be missing, and then you say so | confusing it with the day it was noted |
| noted on | from the system | writing in the past |
| noted by | from the system | a wrong copy becoming the source's error |
| status | confirmed, pending, withdrawn | a rumour becoming true by its date |
| corrects | number of the corrected row | two versions of the same day with no explanation |

The last one deserves an example. The manager announced 10am on 15 April. On the 20th, she said she had been mistaken: it was 10.30, from the same day, the 2nd. **The opening time did not change. What we knew about it did.** Two loose rows would look like a change that never took place.

::: experimento The current value is a query
Row 3 corrects row 2. Row 4 is the street gossip from your challenge.
```sql rodar
CREATE TABLE fact (id INT, topic VARCHAR, val VARCHAR,
  source VARCHAR NOT NULL, status VARCHAR, valid_from DATE,
  noted_on DATE, corrects INT);
INSERT INTO fact VALUES
  (1, 'hours', '9am',  'notice', 'confirmed', '2026-01-10',
      '2026-01-10', NULL),
  (2, 'hours', '10am', 'manager', 'confirmed', '2026-04-02',
      '2026-04-15', NULL),
  (3, 'hours', '10.30am', 'manager', 'confirmed', '2026-04-02',
      '2026-04-20', 2),
  (4, 'hours', 'closed', 'street', 'pending', '2026-06-05',
      '2026-06-05', NULL);
CREATE VIEW valid_today AS
SELECT topic, val, source, valid_from FROM fact AS f
WHERE status = 'confirmed'
  AND NOT EXISTS (SELECT 1 FROM fact AS c WHERE c.corrects = f.id)
QUALIFY row_number() OVER (PARTITION BY topic
        ORDER BY valid_from DESC, noted_on DESC, id DESC) = 1;

SELECT 'valid' AS list, val, source FROM valid_today
UNION ALL
SELECT 'pending', val, source FROM fact
WHERE status = 'pending' ORDER BY list DESC;
```
:::

Notice the `NOT NULL` on the source. A row with no source is refused at the door, before it becomes a number on a dashboard. And notice what the view does **not** answer: it says what is valid today. For a question about April, the correction also has to go through the filter on `noted_on`, because on the 18th nobody knew about it.

## The SQL standard has half of this ready
Since 2011, the SQL standard has provided for tables with periods. Krishna Kulkarni and Jan-Eike Michels describe the two kinds: the **application period**, when the row is held to be true in the world, and the **system period**, when it was recorded in the database [@kulkarni2012, p. 2 of the PDF]. A table may have both, and the query says which day in the world and which day in the database it wants to look at [@kulkarni2012, p. 8 and 9 of the PDF].

Three details prevent surprises.

- The end of the period is **not** included. From 10 January to 2 April means up to 1 April [@kulkarni2012, p. 2 of the PDF].
- In a table with a system period, `DELETE` does not delete: it closes the period, and the row becomes history [@kulkarni2012, p. 7 of the PDF]. Anyone who has to delete for real, by law, needs another route.
- The standard takes care of *when*. **From whom** is not in it. Source and status are still columns of your own.

Products adopt different parts of this. Check the documentation of yours before promising. At the University of São Paulo, Solange Nice Alves de Souza was already proposing in 1998 an object model with four timestamps per attribute, start and end in the world and start and end in the database [@souza1998]. We read the abstract. It is the same cross of two axes, thirteen years before the standard.

## When a source falls, what falls with it
Facts support other facts. "The project is at risk" was concluded from the cost and the deadline. If the cost spreadsheet was wrong, the conclusion falls. And if there is another route to it?

Jon Doyle gave a name to programs that look after this in 1979, in an article on truth maintenance systems [@doyle1979]. We saw only its catalogue record, and what follows is this lesson's own construction. Each statement lists the **routes** that support it. A route holds when everything it asks for holds.

::: experimento Two rumours that quote each other
`rumour_a` rests on `rumour_b`, and the other way round. In addition, `rumour_a` came from the spreadsheet. Predict what is left when the spreadsheet is withdrawn.
```python rodar
supports = {  # each route needs all that is in its braces
    "deadline": [{"minutes"}, {"phone_call"}],
    "cost": [{"spreadsheet"}],
    "risk": [{"cost", "deadline"}],
    "rumour_a": [{"rumour_b"}, {"spreadsheet"}],
    "rumour_b": [{"rumour_a"}],
}


def bottom_up(sources):
    holds = set(sources)
    while True:
        fresh = {
            a
            for a, routes in supports.items()
            if a not in holds and any(r <= holds for r in routes)
        }
        if not fresh:
            return sorted(holds - set(sources))
        holds |= fresh


def only_removing(sources):
    holds = set(supports) | set(sources)
    while True:
        fall = {a for a in holds if a in supports and not any(r <= holds for r in supports[a])}
        if not fall:
            return sorted(holds - set(sources))
        holds -= fall


everything = {"minutes", "phone_call", "spreadsheet"}
print("with everything:  ", bottom_up(everything))
rest = everything - {"spreadsheet"}
print("the spreadsheet fell:")
print("  bottom up:      ", bottom_up(rest))
print("  only removing:  ", only_removing(rest))
```
:::

The first function starts at the sources and climbs. The second starts with everything and removes what has lost its support. They agree about the cost and the risk. They disagree about the rumours: each is still "supported" by the other, and a function that only removes never finds where to begin.

```svg alt="On the left, the deadline linked to the minutes and the phone call, which stand on the ground. On the right, two rumours with arrows to each other and their link to the spreadsheet cut" legenda="Follow the arrows from bottom to top. The deadline still has ground. The rumours only have each other: without the spreadsheet, nothing holds them."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M10 214H390" stroke="#64748b" stroke-width="3"/><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">the ground: the sources</text><rect x="50" y="50" width="100" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100.0" y="73" text-anchor="middle" font-size="15" fill="#e6edf3">deadline</text><rect x="10" y="172" width="70" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="45.0" y="195" text-anchor="middle" font-size="15" fill="#e6edf3">minutes</text><rect x="92" y="172" width="96" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="140.0" y="195" text-anchor="middle" font-size="15" fill="#e6edf3">phone call</text><rect x="222" y="50" width="76" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="260.0" y="73" text-anchor="middle" font-size="15" fill="#e6edf3">rumour A</text><rect x="316" y="50" width="76" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="354.0" y="73" text-anchor="middle" font-size="15" fill="#e6edf3">rumour B</text><rect x="208" y="172" width="104" height="36" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="260.0" y="195" text-anchor="middle" font-size="15" fill="#e6edf3">spreadsheet</text><path d="M247 138L265 156M265 138L247 156" stroke="#fb8b8b" stroke-width="4"/><g fill="none" stroke="#a9b7c6" stroke-width="2.5"><path d="M50 170L84 92M76.300 97L84 92L85 101"/><path d="M136 170L114 92M111 101L114 92L121 98"/><path d="M262 40C272 14 342 14 352 42M344 37L352 42L354 33"/><path d="M352 94C342 122 272 122 262 94M260 103L262 94L270 99"/><path d="M256 168L256 126" stroke="#64748b" stroke-dasharray="4 5"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M262 40C272 14 342 14 352 42V94C342 122 272 122 262 94Z"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M50 170L84 92"/></circle></svg>
```

::: teorema Climbing from the sources never accepts a circle with no ground
Let $S$ be a set of sources and $V$ the set obtained by climbing from them until nothing new appears. (a) Every set that contains $S$ and contains each statement whose supports it contains also contains $V$. (b) If no route of a group $C$ of statements is completed without using some statement of $C$, then none of them is in $V$.
:::
::: demonstracao
**(a)** Let $W$ be such a set. It contains $S$. If it contains everything accepted up to one round, it also contains what the next round accepts, because the supports are in it. By induction, it contains $V$.

**(b)** Suppose some statement of $C$ is in $V$, and look at the first round in which that happened. The statement came in because one of its routes was complete **before** that round. That route uses some statement of $C$, which would already have been accepted. So that was not the first round. Contradiction.
:::

Item (a) says that $V$ is the smallest set consistent with the rules. In deductive databases, that is the usual semantics: the minimum fixpoint, which Abiteboul, Hull and Vianu build with this climb [@abiteboul1995, p. 283 and 284]. Their justification serves your table: take as true only what **can be proved** from what was recorded [@abiteboul1995, p. 282].

In practice, withdrawing a source means climbing again without it. It costs more than deleting rows, and it is the only one of the two ways that notices the circle. Two reports that quote each other, a data sheet that quotes the dashboard and a dashboard that quotes the data sheet: before withdrawing a source, ask of each conclusion "by which route does this still reach the ground?".

# quebre
## A list of the dead in which "verified" means "do not check"
The lesson's `KeyError` shouts. The most expensive defect of a source field is silent: the word is there, and whoever reads it understands something else.

The United States social security agency keeps a national record of deaths, used to end benefits. It receives reports from many people, and the agency's manual, in the version of 22 December 2026, separates them by **who reported** [@poms2026]:

| What arrived | What the staff call it | What the manual says to do |
|---|---|---|
| a certificate or an equivalent document | a *proven* death | accept |
| a report from a relative, a representative or another close person | a *verified* death | **do not verify** |
| a report from a neighbour, another agency or a state service | an *alleged* death | verify before ending a benefit |

The second row is the trap. In that record, "verified" describes trust in whoever spoke, and not a check that was made. For people who receive no benefit, the manual accepts the report without further verification, provided that the person identifies themselves and brings the details. If they refuse to say who they are, the report does not go in [@poms2026].

The choice makes sense. Confirming every death with a visit would be expensive, and the family usually knows. It also has a price. In 2015, the agency's inspectorate told the Senate that about 2.5 million reports arrived each year and repeated the agency's own estimate: fewer than a thousand cases a month in which a living person was included by mistake. The text notes that such a mistake can cut off a benefit and cause severe financial hardship [@oigssa2015]. At worst that is 12 thousand in 2.5 million, less than half of one per cent. For someone who is alive and loses the benefit, it is everything.

Three lessons for a small table:

- **The name of a status should say what was done.** "Report from a relative, not checked" is longer and does not mislead.
- **A rule by type of source can be a good one, and it needs to be written down**, with what happens when it fails.
- **The way back is part of the design.** Whoever is alive needs to be able to correct the row, and whoever received the copy needs to know.

::: limite How far we read this case
Of the manual, we read the whole section on reports of death. Of the 2015 testimony, we read excerpts, through a reading tool. Eleven years separate the two, and the rules may have changed. The rate is the agency's own, and not that of whoever inspects it.
:::

## The copy that became a majority
In the study of flights, the majority rule was right on 86.4% of the items. Then the authors grouped the pages that copied one another and left one from each group. With no new data at all, the majority came to be right on 92.7%. One of the groups had four pages, with the same values, and was right 53% of the time [@li2012, p. 7 of the PDF].

The sum that explains this effect is in [aula:avaliarfonte]. For the table, the consequence is a column: besides who said it, **from whom that source received it**. "Neighbourhood website, which copies the notice" and "notice" are one voice. If the origin of the source is not known, write "we do not know", and do not count it as confirmation.

## The assistant that always believes whoever spoke last
Systems that give memory to language models are reinventing this lesson. Zep, described in 2025 by the company that sells it, keeps facts in a graph with four timestamps: two for when the fact was valid and two for when the system came to know it and stopped accepting it. When a new fact contradicts an old one, a language model notices the conflict, and the old one is closed. The declared rule is always to give priority to new information [@zep2025, p. 3].

The four dates are a good design. The rule is the one from the section on the reader, with $b$ always larger than $a$. If the last to speak was a rumour, the right fact is closed, date and all. The article does not measure that case. The history is still there, and somebody has to be suspicious enough to go and look at it.

Giving the model the whole text does not solve it either. Atahan Özer and Çağatay Yıldız tested questions whose answer changes over the years. On questions the model already answered correctly by itself, receiving the most recent document **brought accuracy down** to between 76% and 78%, depending on the model. Organising the facts into a list with topic and date, before asking, stayed between 90% and 92% [@ozer2025, p. 6]. These are three open models, with encyclopedia pages as the source and other models as markers. The direction agrees with the lesson: a date helps more once it becomes a column than when it sits in the middle of a paragraph.

## Not every format has somewhere to write the origin
Felipe Ivo da Silva, in a master's dissertation at UFSCar, in Brazil, compared three standards for describing research data with the W3C provenance model, term by term. There was a match for about 35% of the elements of Dublin Core, 15% of those of DataCite and a little over 1% of those of DDI Codebook [@silva2025, p. 80, 104 and 145]. The measure is one of vocabulary: a standard may keep the origin in a text field and not show up in the count.

The message is for the moment of exporting. Your table may have source, date and status, and the file that leaves it may have only the value. Check what survives the journey. If the destination lacks the columns, send them in a file alongside and say so on the first line.

## "Never delete" has a limit, and it is in the law
Keeping history is the thesis of this lesson. When the fact is about a person, the Brazilian data protection law, the LGPD, puts two requirements on the table, and they pull in different directions [@lgpd].

**In favour of the source.** Whoever asks what data an organisation holds about them can receive a complete statement, which indicates **the origin of the data** and the criteria used, within 15 days (art. 19, II). A table with no source column cannot comply.

**Against keeping everything.** The person can ask for correction of what is inaccurate or out of date, and for deletion of what is unnecessary or excessive (art. 18, III and IV). "It is history" is not a purpose.

A corrected row preserves the wrong value, with a date and a source. Sometimes that protects the person, because it explains why they were refused something in March. Sometimes it prolongs the harm. The decision is by topic and by period, taken with the data protection officer. The route of the request is in [aula:titular].

## "Postponed to June, according to Breno"
The theatre network, the people and the numbers in this scene are fictional.

Valquíria keeps the **fact book** of Cortina Aberta, five theatres that are about to change their box-office system. Sixty people read it. Every team's calendar is calculated from it, by the rule she wrote herself: *the newest is valid*.

On Thursday, on the telephone, Breno, the operations manager, remarked: "the change will end up being on 13 June, the supplier won't deliver on 14 March". She noted it down, as she notes everything:

`box-office change | 13 June | Breno, telephone | confirmed`

On Friday morning, the calendar of 60 people changed by itself. In the afternoon, Breno rang. "Take my name off and delete that row. Now."

### What a correct row had spoiled
**Breno** was negotiating with the supplier. The contract provides for £3,500 per week of delay, and from 14 March to 13 June there are 13 weeks: £45,500. Two people at the supplier have access to the fact book. At ten in the morning, they learned that the house already took June for granted.

**Ivone**, from the box office of one of the theatres, was about to hire four temporary staff for March, at £2,400 each. She saw the row and cancelled. She saved £9,600, and wrote to say thank you.

**Lourdes**, the director, found out about the delay to her own project by looking at a table.

**Valquíria** had done what the rule asked. Source, date, value. She says, rightly, that if she deletes the row nobody will understand why the calendar changed on Friday, or why Ivone cancelled four contracts.

Nobody lied, and the record was complete. What it lacked was the difference between **hearing** and **being allowed to publish**. Breno told a colleague, and the *source* column turned the sentence into an announcement with his name on it.

### What is known, and how far it goes
Repeating aloud what is about to be recorded is an old custom in aviation. Joan Barenfanger and colleagues tested it in the laboratories of three health organisations: whoever received a critical result by telephone had to repeat it. In 822 calls, this revealed 29 messages misunderstood, or 3.5%, at an average cost of 12.8 seconds per call [@barenfanger2004]. We read the abstract. The study measures errors of **hearing**, and not of publishing without leave. The bridge is ours: the same pause in which the value is checked serves to ask "may I write this, like this, with your job title?".

Some fear that asking makes people go quiet. The fear has grounds. When the United States interest-rate committee learned that its words would be published, the way of speaking changed a great deal. Stephen Hansen, Michael McMahon and Andrea Prat found both effects: more preparation and more conformity. On the whole, preparation seems to have weighed more [@hansen2018]. This is also an abstract, and the full case is in [aula:resumoreuniao]. A source with a name is more careful **and** more silent. The table has to choose how much it wants of each, topic by topic.

### The ways out, and who pays for each
Valquíria took three to Breno and Lourdes.

- **Delete the row.** It protects the negotiation and leaves 60 people with a calendar that changed twice with no explanation. And it teaches that, in the fact book, rank deletes.
- **Leave it as it is.** The record stays intact. Breno never again tells anyone anything before the minutes, and others learn from him.
- **Separate what is known from what is shown.** The row stays, with its status corrected to *in conversation*, visible to four people. The general calendar goes back to 14 March with a warning: "date under review; next word on 5 March; before then, do not hire or cancel".

They chose the third, and the fact book's rule gained a line: **a conversation does not become "confirmed"; it only does so when the source reads the sentence and agrees, or when there is a document.** Friday's history was not deleted. It says who saw it, for how many hours, and who asked for the change.

It cost something. The supplier did not forget what it had read, and the penalty came to less than Breno expected. Ivone had to hire again in a hurry, and lost two of the four people. The warning "under review" told 60 people that there was a problem, and three rang to ask. And, for some months, Breno began his sentences with "this is not for the fact book". Valquíria heard less than before. She thought it was fair, and missed it.

::: exercicio Read the sentence back
In the lift, the coordinator of a health centre says to you: "Saturday's vaccination isn't going to happen, the cold room has broken down, but I'm trying to borrow one". You maintain the page that 300 families consult. Write: (a) the row of the record, with source, dates and status; (b) the sentence you read back to her; (c) what the page shows now.
:::
::: solucao
**(a)** `Saturday vaccination | at risk, cold room faulty | health centre coordination, conversation | learned on 11 May | in conversation | review on 12 May, 10am`. The value is not "cancelled", because she did not say that.

**(b)** "I am going to note it like this: *Saturday vaccination at risk, because of a fault in the cold room; decision by 10am tomorrow*. Only the team sees it. Is that right? And may I tell families that the date is under review?"

**(c)** "Saturday vaccination: **awaiting confirmation**. Answer by midday tomorrow. If you are coming from far away, wait for that answer before setting out."

**Marking, from 0 to 5.** The value recorded is what was said, with nothing filled in (1). The status is not "confirmed" (1). The read-back brings the exact sentence **and** who will see it (1). The page says something useful to families without exposing the conversation (1). There is a time for the next word (1). Take off a mark if the coordinator's name appears on the public page.
:::

**One step up.** A principal notices that the fact book was answering two questions with a single column: who **knows** and who **may announce**. She asks for both to exist before the table has 60 readers. Whoever runs the place asks the question that hurts. Lourdes had announced 14 March on a stage, without asking the supplier, and in the same week praised those who "bring solutions, and not problems". Breno had known about the delay for nine days. He told a colleague, on the telephone, because he found no other door open.

# agora
## Exercises, from reading to the qualifying exam
::: exercicio Which date is this?
Classify each date as *valid from*, *noted on* or neither: (a) the contract signed on 3 May takes effect from 1 June; (b) the file was saved on 9 May; (c) Rute typed the contract into the table on 12 May; (d) the page was seen unchanged on 20 June.
:::
::: solucao
(a) 1 June is *valid from*. 3 May is the date of the **document**, which identifies the source. (b) Neither: saving a file does not say when the contract is valid or when the table came to know. (c) *Noted on*. (d) It is a confirmation: a new row, with the same value, noted on 20 June. *Valid from* is still 1 June.
:::

::: exercicio The turning day
A contact telephone number changes, on average, every 4 years. The official record is right 95% of the time, and messages from customers 70%. (a) After how many days without confirmation does the customer's message become the more likely one? (b) And if the topic is the week's duty rota, which changes every 30 days? (c) What would you do with the answer?
:::
::: solucao
(a) $4 \times 365 \times \ln(0.95/0.70) \approx 1{,}460 \times 0.3054 \approx 446$ days. (b) $30 \times 0.3054 \approx 9$ days. (c) Use the two numbers to schedule the **reconfirmation**: the telephone number once a year, the rota every week. And, when a customer disagrees before the turning day, ring the old number. A call costs less than choosing by probability.
:::

::: exercicio The same table, two answers for the judge
A record says: row 1, address A, valid from 1 February, noted on 1 February. Row 2, address B, valid from 10 March, noted on 25 March. A letter was sent to address A on 18 March. (a) Was the organisation wrong? (b) What would it answer if it kept only *valid from*? (c) And if it kept only *noted on*?
:::
::: solucao
(a) On 18 March, the person lived at B, and the organisation knew only of A. The letter went to the wrong place, and the sending followed what was known. (b) It would see B valid from 10 March and conclude that it had ignored the right address: it would accuse itself without reason. (c) It would see A until 25 March and conclude that the person lived at A on the 18th: it would deny a problem that did exist. With both dates, it can say both things. What the organisation should do about it is another question, and may call for a lawyer.
:::

::: exercicio A tie-break that looks right
A team uses the rule: "the row with the latest date is valid; if there is a tie, the one whose source has more weight". Show three rows for which the result still depends on the order of arrival, and fix it.
:::
::: solucao
Two sources of the same weight, on the same day, with different values: (2 April, weight 1, 10am), (2 April, weight 1, 11am) and any third, older one. The criterion (date, weight) gives the same pair for both. Add the row number at the end. The number is unique, so two different rows never tie, and the largest of a set with a total order does not depend on the order of comparison.

This guarantees that everyone sees the same value. It does not guarantee that it is the right one. When the tie-break gets as far as the row number, raise a warning: it is a real conflict.
:::

::: exercicio The degree of support
With the supports from the experiment, the minutes are withdrawn and the spreadsheet is standing. (a) What changes? (b) Which sources, on their own, bring down "risk" if withdrawn? (c) Write a general rule for finding those sources.
:::
::: solucao
(a) Nothing: the deadline still has the phone call, and the risk stays. (b) Only the spreadsheet. The cost has a single route, and it goes through it. Minutes and phone call stand in for each other. (c) For each source, withdraw it, climb again and see whether the conclusion vanishes. With $n$ sources that is $n$ climbs. The list of those that bring it down on their own is the list of what to recheck first. It does not see pairs: withdrawing minutes **and** phone call also brings the risk down.
:::

::: exercicio Qualifying exam: the civil protection fact book
A fictional council keeps the status of 40 bridges: *open*, *restricted*, *closed*. The sources are the engineers, who inspect every 60 days; the wardens, who report by radio; and residents, through an app. Facts, all made up:

1. The current rule is "the newest is valid". In January, a resident marked as *open* a bridge the engineers had closed two days before. A lorry crossed.
2. Management proposed "only the engineers change the status". In February, a bridge collapsed at 10pm, and the page showed it open until 9am the next day, although 14 residents had reported it.
3. Of the 14 reports, 11 came from the same messaging group.
4. A councillor asked for the removal of the name of the warden who closed the bridge near her shop.
5. The system deletes reports more than 90 days old.

Propose the rule for what is valid, what the page shows, and what to do with items 4 and 5. Say who loses with your proposal.
:::
::: solucao A defensible answer, with comments
**The rule cannot be symmetrical.** Opening and closing have different costs of error. *Closing or restricting* can be done by any of the three sources, at once, provisionally. *Opening* only by the engineers, with an inspection. January's case would not happen, and February's would last minutes. The turning-day formula does not serve here: it weighs chances, and not damage.

**How many are the 14 reports worth?** Eleven are, perhaps, a single voice. That leaves four at most. To close as a precaution, one is sufficient, so the count does not change the decision. It would if it served for opening.

**The page** shows the status, the source by role, the time and, if provisional, by when it will be checked: "closed as a precaution, residents' report at 10.04pm; inspection expected at 7am".

**Item 4.** The public needs the role, "council warden", and not the name. The name stays in the internal record. Taking the name off the page is good design, and should apply to every warden. Taking it out of the record at the request of an interested party is not. The request becomes a row too.

**Item 5.** Ninety days is too little to explain an accident. The status of the bridges and the sequence of reports stay for the period the legal team states. Residents' personal data can leave sooner, replaced by "resident", because the future question is about the bridge.

**Who loses.** The shops, with closures by mistake: someone may close a bridge for a prank. The engineers, who start to be called out at night. Count the false closures for three months and review.

**Marking, from 0 to 10.** Treats opening and closing differently, with the reason (3). Recognises the dependence between the reports (1). Shows provisional status and time on the page (2). Separates name from role and record from display (2). Gives history a period and a purpose (1). Says who loses and how it will measure (1). "The newest is valid, with exceptions" without a written rule gets no more than 4.
:::

## A piece of research that fits in three weeks
**Question.** Of the values your team uses every week, how many have a source and a date that someone else can follow?

1. Draw 40 values at random from documents and dashboards in use. Do not choose.
2. For each one, give someone from outside ten minutes to find who said it and when. Note: found, found something else, did not find.
3. Where it was found, ask them to confirm the value at the origin. Note whether it is still the same.
4. Separate those that changed by topic and estimate how often each topic changes.

**What comes out of it.** The fraction that can be followed, the fraction that is still valid, and a reconfirmation interval per topic, by the turning-day sum.

**Threats to validity.** Forty values give a wide margin, about 15 points either way. Values that are hard to follow may be the most wrong, and step 3 does not reach them. And whoever searches gets better with practice: shuffle the order.

**Before publishing.** Show the list to those who wrote the documents, with no names per row. The aim is to find topics with no owner, and not people with no care.

# lembrar
## What is proof, what was measured and what is choice
| Statement | What kind it is |
|---|---|
| With automatic noting and no deletion, the old answer repeats | proved in this lesson |
| The new source moves ahead after $m \ln(a/b)$ days | proved, with random change and independent errors |
| Climbing from the sources accepts no circle without ground | proved; the construction is that of books on deductive databases [@abiteboul1995] |
| On share and flight pages, 70% of the items had conflicting values | measured in 2011 [@li2012] |
| Of 467 restaurants that vanished from a guide, 280 had closed | measured by telephone, in 2009 [@dong2009] |
| Reading back found an error in 3.5% of calls | measured in three organisations [@barenfanger2004] |
| A conversation does not become "confirmed" without the source agreeing | a choice of this lesson: it gains trust and loses speed |

**How far we read.** Of this lesson's 20 works, six were read only in abstract: the one on nanopublications and those by Bleiholder and Naumann, by Johnson and colleagues, by Souza, by Barenfanger and colleagues and by Hansen and colleagues. Of Doyle's, we saw only the catalogue record. That is a little over a third of the total, and we took from them only what the abstract states. The others were read in the parts each reference states.

::: debate Is the newest valid, or is the best source valid?
**The newest.** It is the rule of the short part and that of recent memory systems for assistants [@zep2025, p. 3]. The world changes, and an excellent source that is late answers about yesterday.

**The best source.** It is the design of the record of deaths: the kind of person reporting decides whether the report goes straight in or waits [@poms2026]. There are topics in which a mistake costs more than a delay.

**This lesson's position.** Both are the same sum with different rhythms. The faster the topic changes, the more newness weighs. The more expensive the error, the less any sum should decide on its own. Write the rule **per topic**, and not one for the whole table.
:::

## Open questions
::: aberto Estimating a topic's rhythm when all you see is the rereading
**Why it is open here.** The turning-day sum asks for $m$, and whoever rereads once a month does not see two changes in the same month. Dong and colleagues model the freshness of sources over time and get good results with weekly history [@dong2009, p. 9 of the PDF]. A small team rarely has that history. **How to investigate.** Reread at random intervals and compare the estimates. **Threat.** Important topics are reread more, and seem to change more. **What would change the conclusion.** If the rhythm varies a great deal within the same topic, a fixed interval per topic is bad advice.
:::

::: aberto Models that respect the date and the source
**Why it is open.** Organising the facts before the question helped, and the tests use texts in which the source is almost always the same [@ozer2025, p. 6]. What is missing is the case where the newest sentence is the least reliable. **How to investigate.** Plant a recent rumour among confirmed facts and measure how often it wins, with and without the status column. **Threat.** The model may recognise the topic and answer from memory. **What would change this lesson.** If running text beat the table, the effort of the columns would lose part of its reason.
:::

::: aberto How much stops being told when the source has a name
**Why it is open.** We did not find, in this search, a study of internal records of decisions that measures what people stop saying. The interest-rate case is that of a public committee. **How to investigate.** Two versions of the same fact book, with the source by name and by role, in teams drawn at random; count statements per week and how many are confirmed. **Threat.** What went unsaid does not appear in the table, and you have to ask in private.
:::

## For Monday
1. Open the spreadsheet your team consults most. Add two columns, *source* and *noted on*, and fill in only the ten most used rows.
2. For each one, ask: how often does this topic change? Schedule the next rereading.
3. Look for a status called "confirmed" or "validated". What was done, exactly, for the row to deserve the word?
4. In the next conversation that becomes a record, read the sentence back, and say who will see it.

## To keep
The database keeps who said it, and today's value is a sum. Two dates tell two true stories. The newest wins when the topic changes fast, and loses when whoever spoke did not know. Before withdrawing a source, see what still reaches the ground without it. And a person who became a source deserves to hear the sentence before the others do. The next step, in [aula:ontologia], is to decide which questions this table needs to be able to answer.
