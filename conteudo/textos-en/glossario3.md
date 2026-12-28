# ideia
## Word, field and thing: the triangle behind the three tools
The lesson separated three questions about the same field. The separation is older than any database.

In 1892 the German logician Gottlob Frege noticed that a name has at least two relations with the world. One is with the thing it points to, the **denotation**. The other is with the way of presenting it, the **sense**. "The morning star" and "the evening star" point to the same planet, and finding that out was news, because the senses differ [@zalta2026, section 3].

Lend the idea to the school. There is a **sign**, `pupils.att_pct`, which has a form. There is a **sense**, the proportion of lessons attended. And there is the **thing pointed to**: the values kept in a table, on a server, in somebody's care.

| Corner | Question | Who answers | When it is wrong |
|---|---|---|---|
| Sign | What form does it take? | Dictionary | The program refuses, or accepts the wrong value |
| Sense | What does it mean? | Glossary | The decision comes out wrong and nobody is warned |
| Thing | Where is it, whose is it, who uses it? | Catalogue | People do not find it, or find the old copy |

The step from Frege to a database is the lesson's, and it has limits. He was talking about sentences and truth, and not about columns. What we can use is the warning: knowing where a name points does not tell you what it means, and the reverse holds too.

A consequence follows that the first pass only hinted at. The three records **fail in different ways**, and the quietest failure is that of sense. A wrong type stops the program. A wrong address gives "not found". A wrong meaning produces a number with two decimal places.

::: definicao The three records, in this lesson
**Data dictionary**: a set of records in which each one describes a *field* by its form, with type, range, whether it is required and the codes allowed.

**Business glossary**: a set of records in which each one describes a *concept* used by people, with a preferred name, a definition, a context and someone in charge.

**Data catalogue**: a set of records in which each one describes a *resource*, such as a table or a dashboard, with place, owner, origin and use.

The **link** is a fourth record, which states: "this field holds this concept".
:::

What really separates them is the key of each record. The dictionary opens by the name of the field, the glossary by the word, the catalogue by the resource. Anyone who looks under the wrong key gets an empty result, and that is what happened to the new teacher.

## Why the name "dictionary" misleads
People who hear "data dictionary" for the first time expect to find meanings, as in a language dictionary. The confusion has a reason, and it is worth clearing up.

A language dictionary starts from a word and gathers **all** its senses. A technical vocabulary does something else: it defines the term only in relation to the system of concepts it belongs to [@kamikawachi2009]. "Absence", in a language dictionary, has a good many uses, from the pupil's to the lover's. In the school's glossary it has one, next to "presence" and "excused".

The data dictionary does neither. It starts from a **field**, and not from a word. The name stayed out of habit, and the 1980 guide itself admits that the term was no longer appropriate, although it was still widely used [@fips76, p. 5].

| | Starts from | Delivers |
|---|---|---|
| Language dictionary | A word | All the senses in use |
| Glossary | A word, in a context | The sense agreed there |
| Data dictionary | A field | The form and the codes accepted |

In everyday conversation nobody respects this table, and nobody needs to. Faced with a file called "dictionary", look at the first column. If it holds field names, it is a data dictionary, whatever it is called.

## The dictionary was born passive, and wanted to give programs orders
In the commercial programs of the 1970s, the description of the files came embedded in each program [@fips76, p. 6]. Changing the size of a field meant changing the same line in all the programs that read it. The data dictionary appeared in order to keep those descriptions in a single place.

In 1980 the United States government's standards body published a guide for departments that wanted one. The text already calls the content *metadata* and lists what a record should have: type of item, unique name, range of values, **description of the meaning**, where the data are kept and how they relate to the others [@fips76, p. 6]. In other words, the dictionary of 1980 promised to do the work of all three tools alone.

The guide makes a distinction that has aged very well. A **passive** dictionary is consulted by people; the same description also exists inside the programs, and changing one does not change the other. An **active** dictionary is the **only** source of the description, and programs are put together from it [@fips76, p. 6-7].

| | Passive | Active |
|---|---|---|
| Who reads it | People | People and programs |
| When the table changes | The record goes stale, in silence | The record is the change |
| Cost of getting started | Low | High, because everything goes through it |
| Example today | A spreadsheet with the list of fields | The definition of the table in the database itself; a model file that generates the table |

Keep the pair in mind. The form of a field can be active: the database enforces it at every write. No machine can enforce the meaning, and that is why the glossary tends to be passive and to age. The section "Watch it unfold" works out how fast.

The guide itself warned of what a tool would not do. Standardising data, it says, is largely intellectual work. The system cannot tell apart, on its own, two items with the same name and different meanings, and the example is the word *rank*, which serves for a military rank and for a position in a series [@fips76, p. 11].

## The `att_pct` problem is more than forty years old
In 1985, a proposed standard for these systems decided to give each item **two names**. The access name would be short, to save typing. The authors acknowledge the defect: a short name may not convey the meaning, which hinders people who are not technical. So each item would also get a descriptive name. Their example is `SSN` and `Social-Security-Number` [@irds1985, p. 20-21].

It is the fourth line of our sheet, written forty-one years earlier. The proposal also provided for versions of each item, life-cycle phases and standardisation indicators, which said whether an element followed a standard of the program, the organisation or the country [@irds1985, p. 75-80].

Many of these came back to be sold as something new. Others were lost. PostgreSQL's `COMMENT` command, one of the most common ways of documenting a column today, keeps a single sentence per object. A new comment replaces the old one, and the sentence disappears when the object is dropped [@pgcomment]. There is no version and no author.

## The standard that separates the concept from its representation
The ISO/IEC 11179 family of standards deals with metadata registries. Its model does not ask "glossary or dictionary?". It splits the field itself into parts that are registered separately: data elements, data element concepts, conceptual domains and value domains [@iso11179, introduction].

The reading below, applied to the school, is the lesson's:

| Part | At the school | Changes when |
|---|---|---|
| Data element concept | A pupil's attendance in a subject | The school changes its mind about what to measure |
| Conceptual domain | Proportions between nothing and everything | Almost never |
| Value domain | A number from 0 to 100, with two decimal places | The system is replaced |
| Data element | The concept above, written in that domain: `pupils.att_pct` | Either of the two changes |

The advantage shows in Artur's import. The other school writes 0.889. It is the **same concept** with **another value domain**, and so multiplying by 100 is correct. If the other school counted an excused absence as an absence, it would be **another concept** in the same domain, and no multiplication would save the import. The dictionaries on both sides would look identical.

::: exemplo The test of the two changes
Faced with two similar fields, ask: "is there a formula that turns every value of one into the right value of the other, without knowing anything else about the person?"

From 0.889 to 88.9 there is: the form changed. From "excused counts as absent" to "excused is left out of the sum" there is not, because you would need to know how many were excused: the sense changed.
:::

## The web's vocabularies chose similar borders
The consortium that looks after web standards has open recommendations for all three records. They were not designed as a set, and they fit together all the same.

- **Form.** The vocabulary for tabular data describes columns with a name, titles, a type and whether they are required [@csvw, section 5.6]. It has a field that builds the bridge: `propertyUrl` points from the column to the address of a property defined elsewhere.
- **Sense.** SKOS describes concepts. Each concept has at most one preferred name per language, as many alternative names as you like and also hidden names, which help a search find common typing mistakes [@skos, section 5]. It also has notes for definition, scope, example and history [@skos, section 7].
- **Place.** DCAT defines the catalogue as a curated collection of metadata about resources [@dcat3, section 6].

Look at the care SKOS takes. It does not say "one concept, one name". It says one *preferred* name, and gathers in the others. A glossary that forbids synonyms loses the person who types "presence". A good glossary welcomes them and takes them to "Attendance".

## What does not fit in any of the three
- **Relations between concepts that a machine can use to draw conclusions** belong to [aula:ontologia].
- **Where the data have been** is lineage, in [aula:catalogo], which also deals with the catalogue from the inside.
- **The executable formula of a measure** sits in the semantic layer, in [aula:semantica].
- **Deciding which definition holds** and how to write it is [aula:glossario].
- **What someone promises to those who consume the data**, with deadline and quality, appears in [aula:papeldado] and [aula:metricadado].

# imagine
## Where the library helps and where it lies
**Where it is right.** Blurb, technical details and terminal answer different questions, were written by different people and go wrong in different ways. A misleading blurb makes you take the wrong book home. A wrong technical sheet makes the book not fit the shelf. An out-of-date terminal sends you to an empty shelf.

**Where it misleads.** A book has its blurb and its technical details **attached to its body**. Whoever finds the book finds both. A database field arrives naked: `att_pct`, a column of numbers. Nothing in it points to the definition. That is why the school needed the fourth line, and the library did not.

**What it hides.** A printed book does not change once published, and the blurb stays true for a hundred years. Attendance changes its rule the following school year, without changing its name or its column. Imagine that during the night someone swapped the insides of the books and left the covers. That is more or less what happens with a living table.

The library also hides who did the writing. A blurb is written by someone who wants to sell. A glossary is usually written by someone who knows the subject too well, and that excess has a cost, which the next part measures.

# preveja
## Those who know the data mispredict what needs explaining
You predicted which of the three records would answer the teacher. The people who keep the records make a harder prediction: *what will someone from outside need to know?*

Amy Heger and colleagues followed 14 machine learning practitioners at a large technology company. Each documented a dataset they had worked with recently, answering a published list of questions, and was then interviewed. One of the conclusions: people had difficulty putting the needs of those who will use the data first, and providing the information that someone unfamiliar with them would need [@heger2022, p. 1].

The mechanism is not laziness. To Nair, "excused" is so clear that it does not seem to need explaining. A gap in a glossary is invisible precisely to the person best able to fill it.

A cheap remedy, suggested by the lesson: whoever writes the definition cannot be the one who reviews it. Give the text to a newcomer and ask them to solve a case, instead of asking "is that clear?". Almost everyone says yes.

::: limite The reach of this study
It covers 14 people from four teams in a single company, in 2020, documenting data for machine learning. The study describes difficulties. It does not measure how often they happen.
:::

## The prediction that "someone keeps it up to date" tends to fail
Another common bet is that documentation, once written, keeps pace with the system. In this search we did not find a measure of that ageing in company glossaries. There is a good one in a close relative, the documentation of open-source programs.

Wen Siang Tan, Markus Wagner and Christoph Treude looked, in thousands of projects, for passages of documentation that cite a code element which no longer exists. In the most popular projects, 28.9% had at least one out-of-date document at the time of the analysis. The dead references had been like that, on average, for 4.7 years [@tan2023, p. 12]. Looking at the whole history of 800 projects, 82.3% had been out of date at some point [@tan2023, p. 13].

The authors explain the delay in a sentence that could serve as a motto: unlike code, documentation ages **silently**, with no crash and no message [@tan2023, p. 2]. And those figures are a floor. The method sees only names that have vanished. A sentence that cites an existing field and describes last year's rule passes for current.

Emad Aghajani and colleagues reached the same place from another side. They classified 878 records of discussions about documentation. Among the problems of content, 39% were about being up to date [@aghajani2019, p. 6].

## The portrait of one organisation has three speeds
If form, sense and place age and get filled in different ways, an organisation ought to be at different stages in each. There is a Brazilian figure to check this against.

In the research Igor Muniz da Silva did with public security in 26 of Brazil's federal units, four themes describe knowledge of the data, with scores from 1 to 5:

| Theme | Average | What it resembles |
|---|---|---|
| Data modelling | 3.04 | Form |
| Documentation of data assets | 2.92 | Form and place |
| Metadata management | 2.88 | Place |
| Business glossary | 2.38 | Sense |

The figures come from [@silva2026, p. 41]; the third column is ours. The first three themes nearly tie, and the one about meaning is well below. That is what you would expect if people start with what the system already knows. The study is a self-assessment, with no proof required, and compares averages of few units. Take it as a clue, and not as a law.

```svg alt="Four horizontal bars: data modelling 3.04, documentation of data assets 2.92, metadata management 2.88 and business glossary 2.38" legenda="Longer bars mean higher self-assessed maturity. The three in blue are close together; the yellow one, about meaning, trails them. Average of 26 federal units."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">average score, from 1 to 5</text><text x="12" y="54" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">data modelling</text><rect x="12" y="62" width="163" height="20" rx="5" fill="#6aaeff"/><text x="185.2" y="78" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">3.04</text><text x="12" y="104" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">documentation of data assets</text><rect x="12" y="112" width="154" height="20" rx="5" fill="#6aaeff"/><text x="175.6" y="128" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">2.92</text><text x="12" y="154" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">metadata management</text><rect x="12" y="162" width="150" height="20" rx="5" fill="#6aaeff"/><text x="172.39999999999998" y="178" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">2.88</text><text x="12" y="204" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">business glossary</text><rect x="12" y="212" width="110" height="20" rx="5" fill="#facc15"/><text x="132.39999999999998" y="228" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">2.38</text><path d="M12 254H332" stroke="#64748b" stroke-width="2"/><path d="M12 249V259" stroke="#64748b" stroke-width="2"/><text x="16" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M92 249V259" stroke="#64748b" stroke-width="2"/><text x="92" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M172 249V259" stroke="#64748b" stroke-width="2"/><text x="172" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M252 249V259" stroke="#64748b" stroke-width="2"/><text x="252" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M332 249V259" stroke="#64748b" stroke-width="2"/><text x="332" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text></svg>
```

## Before opening the tool, try classifying
Test your prediction on five questions that reach any data team. Cover the second column.

| Question | Record |
|---|---|
| "The field `enr_status` holds 1, 2, 3 and 9. What is 9?" | Dictionary, in the list of codes |
| "Does a pupil who transferred in May count as a dropout?" | Glossary |
| "Is there somewhere with the mark for each subject?" | Catalogue |
| "Can I trust this table for the school census?" | Catalogue, in the usage notice, and then the person in charge |
| "Is this field still being filled in?" | None of the three, in most schools. It is a measurement, which someone has to calculate |

The first catches a lot of people out. The code 9 looks like a matter of meaning. But the question is what an allowed symbol stands for *in that field*, and the dictionary should list that. If the answer is "9 is a pupil in a special situation", then a second question is born, "what is a special situation?", and that one belongs to the glossary.

# rodar
## What the database knows on its own, and what it has no way of knowing
The decision in the lesson advised against spending Nair's afternoon copying the form of the fields. A few lines show why. The database already has an internal dictionary, and it is active in the 1980 sense: it is what created the tables.

::: experimento Getting the dictionary out of the database
The program creates the school's two tables and a third one, `link`, with the only information a person had to type. The query joins the two.

```sql rodar
create table pupils(class text, att_pct decimal(5,2) not null);
create table marks(final_avg decimal(4,2), load_date date);
create table link(tab text, col text, word text);
insert into link values
('pupils', 'att_pct', 'Attendance'),
('marks', 'final_avg', 'Final average');

select c.table_name as tab, c.column_name as field,
  c.data_type as form, c.is_nullable as may_be_empty,
  coalesce(l.word, '(no word)') as word
from information_schema.columns c
left join link l
  on l.tab = c.table_name and l.col = c.column_name
where c.table_name in ('pupils', 'marks')
order by c.table_name desc, c.ordinal_position;
```
:::

The columns `form` and `may_be_empty` came out of the database, without anybody writing them. The column `word` came from the typed table, and shows the gaps: `class` and `load_date` still have no recorded sense. This query is a coverage report, and it can run every night.

There is also something missing that the machine almost showed. The dictionary in the lesson said "from 0 to 100", and `DECIMAL(5,2)` accepts 889.00. The database will know the range only if someone turns it into a rule, with a check constraint. As long as it lives in a sentence, it is a promise with no inspector.

| Information | Can a machine collect it? | Why |
|---|---|---|
| Name, type, whether it accepts empties | Yes | It is in the creation of the table |
| Range and allowed codes | Only if they become a rule | Otherwise you can only observe the values that turned up |
| Who reads the field | Largely | From query logs and lineage |
| Who answers for it | No | It is an agreement between people |
| What the word means | No | The value does not carry the intention |

## There is a ceiling on correct definitions, and it does not depend on how many you write
Suppose the school takes the advice and writes meanings. Nair has one afternoon a week. How many definitions can she keep true?

The model is the lesson's. Each written definition becomes wrong at some point, because the rule changes. Call $\lambda$ the monthly rate of those changes per definition, and suppose that they happen at random over time. Nair reviews $R$ definitions a month, in rotation, and reviewing repairs. There are $n$ definitions in the glossary.

::: teorema The ceiling on correct definitions
In the long run, the expected number of correct definitions is

$$ F(n) \;=\; \frac{R}{\lambda}\left(1 - e^{-\lambda n / R}\right) $$

This quantity grows with $n$ and never reaches $R/\lambda$.
:::
::: demonstracao
In rotation, each definition is reviewed every $T = n/R$ months. A definition reviewed $a$ months ago is still correct if no change has happened since, which has probability $e^{-\lambda a}$. On any given day, the ages $a$ are spread evenly between 0 and $T$. The average probability of being correct is

$$ \frac{1}{T}\int_0^T e^{-\lambda a}\,da \;=\; \frac{1 - e^{-\lambda T}}{\lambda T} $$

Multiply by $n$ and replace $T$ with $n/R$. The function $1 - e^{-\lambda n/R}$ grows with $n$, stays below 1 and tends to 1.
:::

::: experimento How much writing more pays
Made-up figures: 12 reviews a month, and 2 in every 100 definitions change each month.

```python rodar
from math import exp


def correct(n, reviews, change):
    # n definitions; reviews and change are per month
    cycle = n / reviews
    fresh = (1 - exp(-change * cycle)) / (change * cycle)
    return n * fresh, fresh


print("definitions  correct  share correct")
for n in (100, 300, 600, 1200, 3000):
    c, f = correct(n, 12, 0.02)
    print(f"{n:11}  {c:7.0f}  {f:13.0%}")
print("ceiling:", round(12 / 0.02))
```
:::

```svg alt="A curve of correct definitions against definitions written: it rises fast at first and flattens under a ceiling of 600" legenda="The blue curve can approach the red line and never cross it. The yellow percentages are the chance that an entry opened at random is right: it falls while the glossary grows."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M44 40V228H384" fill="none" stroke="#64748b" stroke-width="2"/><text x="48" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">correct definitions</text><path d="M44 60H384" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="384" y="50.99999999999997" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">ceiling: 600</text><path d="M44.0 228.0L54.8 202.2L65.6 180.4L76.4 161.9L87.2 146.3L98.0 133.0L108.8 121.8L119.6 112.3L130.4 104.3L141.2 97.5L152.0 91.7L162.8 86.9L173.6 82.7L184.4 79.2L195.2 76.3L206.0 73.8L216.8 71.7L227.6 69.9L238.4 68.4L249.2 67.1L260.0 66.0L270.8 65.1L281.6 64.3L292.4 63.6L303.2 63.1L314.0 62.6L324.8 62.2L335.6 61.9L346.4 61.6L357.2 61.3L368.0 61.1L378.8 61.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="76" cy="162" r="7" fill="#facc15"/><text x="88.4" y="175.8971508317224" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">79% right</text><text x="76.4" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">300</text><circle cx="174" cy="83" r="7" fill="#facc15"/><text x="183.6" y="106.73632758375092" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">43%</text><text x="173.6" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">1,200</text><circle cx="368" cy="61" r="7" fill="#facc15"/><text x="360.0" y="87.13197509584634" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">20%</text><text x="368.0" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">3,000</text><text x="214" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">definitions written</text></svg>
```

Read the two columns together. From 300 to 3,000 definitions, the work of writing was multiplied by ten, and the number of correct ones went from 236 to 596. But the person who opens an entry at random used to be right 79% of the time and is now right 20%. As they cannot tell which ones are good, they stop trusting all of them.

The model says what the three levers are, and none is "write more":

- **Raise $R$**: more hands, or cheaper reviews, set off by whoever changes the rule instead of by a calendar.
- **Lower $\lambda$**: define stable concepts and take out of the text whatever changes all the time. "Rate in force on the date" ages less than "rate of 12%".
- **Lower $n$**: retire entries. It is the most neglected of the three, and the only free one.

::: limite The assumptions that weigh most
Changes at random and at the same rate for all: in practice, they come in batches, at the start of the school year or after a law. Review that always repairs: reviewers sometimes rubber-stamp. And the model treats all entries as equal, when their use is very uneven. The next step corrects that part.
:::

## Thirty definitions can be worth more than three hundred
Some fields turn up in every meeting. Most are never opened. If you can count the use, you can measure coverage another way: instead of the fraction of *fields* defined, the fraction of *look-ups* that find a definition.

::: teorema The best order when the cost is equal
If defining any field costs the same, and field $i$ is used $u_i$ times, then, for every $k$, defining the $k$ most used fields covers the largest use possible with $k$ definitions.
:::
::: demonstracao
Take any choice of $k$ fields that is not the most used ones. Then it contains a field $a$ and leaves out a field $b$ with $u_b > u_a$. Swapping $a$ for $b$ keeps the cost and raises the use covered. Repeat. Each swap raises the total, there is a finite number of choices, and the process stops only when no swap is possible, that is, at the choice of the most used.
:::

::: experimento The gain depends on use being concentrated
There are 3,000 fields. In the first scenario, use falls fast: the second most used field has half the use of the first, the third has a third, and so on. In the second, the fall is gentle. Both are made up.

```python rodar
def curve(fields, exponent):
    uses = [1 / k**exponent for k in range(1, fields + 1)]
    total = sum(uses)
    acc, out = 0, {}
    for k, u in enumerate(uses, 1):
        acc += u
        out[k] = acc / total
    return out


steep, flat = curve(3000, 1.0), curve(3000, 0.5)
print("defined  concentrated use  spread-out use  fields")
for k in (30, 100, 300, 1000):
    print(f"{k:7}  {steep[k]:16.0%}  {flat[k]:14.0%}  {k / 30:5.0f}%")
```
:::

With concentrated use, 1% of the fields account for 47% of the use, and 10% for 73%. A report showing "coverage: 10%" would be right and would give the wrong impression. With spread-out use, the same 10% cover 31%, and the strategy yields less.

Measure before assuming. The database's query logs tell you which of the two scenarios is yours. And correct the measure in one respect: use counts visits, and not consequences. A field opened once a year, to decide who loses a scholarship, deserves to move up the queue even with tiny use. The theorem accepts that without a change: replace $u_i$ with use times damage.

## When writing the definition is cheaper than answering in the corridor
One sum is missing, the one that convinces whoever controls Nair's diary. Today, without a glossary, the information already circulates: somebody asks, and somebody answers.

Call $c$ the time spent on each corridor question, adding up the person who asks and the one who answers. Call $w$ the time to write and review the definition, $r$ the monthly time to maintain it and $s$ the time to look it up. If $m$ questions arrive a month, over $H$ months the definition pays for itself when

$$ m\,H\,(c - s) \;>\; w + r\,H $$

With made-up figures: a question interrupts two people for 10 minutes each, so $c = 20$. Looking up takes $s = 2$. Writing with an example and a difficult case takes $w = 180$ minutes, and maintaining, $r = 5$ a month. Over a year, the definition pays for itself with $m > (180 + 60)/(12 \times 18) \approx 1.1$ questions a month.

The threshold is low, and even so the sum errs on the low side. It counts only those who asked. Anyone who did not ask and got it wrong, like the new teacher, does not appear in $m$. The questions that arrive are the visible part, and a wrong decision in silence tends to cost more than twenty minutes.

It also errs on the high side in one case. If the person asking does not find the glossary's answer, or does not trust it, they pay $s$ **and then** $c$. A bad definition adds both costs.

## The school's morning, redone with the numbers
Put the pieces together. The school has, say, 200 fields. Nair can review 12 a month. If she defines all 200, the ceiling does not pinch: with $\lambda = 0.02$, some 170 are correct, 85%. If the whole municipal network asks her to look after 3,000, you get the 20%.

The size of the glossary is therefore a decision about **maintenance capacity**. The question "how many terms can we write by June?" has an encouraging and irrelevant answer. The one that matters is "how many can we keep true in June next year?".

## One afternoon a week, with set times
The script below fits in Nair's four hours. The order follows the results of this section, and the times are the lesson's suggestion.

1. **20 minutes: read the list of changes.** Which rules, screens or calculations changed this week? Each may have aged a definition. It is the cheapest form of review, because it goes straight to what changed.
2. **20 minutes: read the searches with no result.** New words become candidates; old words become alternative names.
3. **100 minutes: three definitions.** The most used one still without a word, the one that raised most questions and one chosen for the damage it could do. With a person who decides with the number, alongside.
4. **40 minutes: confirm links.** The machine brings the candidates, the technical team says what the program does, Nair says whether that is it.
5. **30 minutes: retire.** One entry nobody has looked up for months, or about a system that has been switched off.
6. **30 minutes: show.** A short message with what changed, for those who use those fields.

Three definitions a week look like few. That is 12 a month, and in one term they cover the fields of the class review, which is where the decision hurt.

# linhas
## One field, three complete records
The sheet in the lesson had one line for each place. Here are the records as they might really exist, for the same field. Compare the key of each, which appears in the first row.

| Dictionary | |
|---|---|
| **Field** | `pupils.att_pct` |
| Type | decimal, 5 digits, 2 after the point |
| Range | 0 to 100 |
| Empty | not accepted; a pupil with no lessons given gets 100 |
| Unit | per cent, and not a fraction |
| Updated | every night |

| Glossary | |
|---|---|
| **Word** | Attendance |
| Also called | presence, turnout |
| Definition | lessons attended divided by lessons given, leaving out those with an excused absence |
| Example | 20 given, 2 excused, 16 attended: 16 ÷ 18 = 88.9% |
| Not to be confused with | punctuality |
| Who answers for it | Nair |
| In force since | the start of the school year |

| Catalogue | |
|---|---|
| **Resource** | table `pupils`, marks system |
| Origin | class register |
| Owner | Nair |
| Used in | 4 dashboards, among them that of the class review |
| Who may see it | the class's teachers and the coordinators |
| Notice | personal data of minors |

One line in the dictionary deserves a pause: "a pupil with no lessons given gets 100". Is that form or sense? The number is a technical value, chosen to avoid dividing by zero. But it tells the review meeting that a newly arrived pupil has perfect attendance. The dictionary records what the system does. The glossary has to say that, in that case, attendance **does not exist**. It is common for a decision about meaning to hide inside a filling-in rule, without anyone having taken it on purpose.

The last line of the catalogue is no decoration either. The list of who may see the data and their personal nature concern the resource, and not the word or the type. The inventories required by law are in [aula:catalogos].

## A sentence in the dictionary, a rule in the database
"From 0 to 100" can live in a text or in a constraint that the database enforces. The difference shows when an absurd value arrives.

```sql rodar falha
create table pupils(
  att_pct decimal(6,3) check (att_pct between 0 and 100)
);
insert into pupils values (889);
```

The 889 was stopped at the door. The sentence became a rule, and nobody had to remember it. Now look at what the same rule lets through.

::: experimento The right range does not recognise the wrong scale
Two of the school's pupils have attendance as a percentage. The two who came from the other school have it as a fraction.

```sql rodar
create table pupils(
  name text,
  att_pct decimal(6,3) check (att_pct between 0 and 100)
);
insert into pupils values
('Ivo', 88.9), ('Lia', 94.4), ('Rui', 0.889), ('Eva', 0.944);

select count(*) as records,
  count(*) filter (att_pct <= 1) as up_to_one,
  round(avg(att_pct), 1) as mean
from pupils;
```
:::

All four values are between 0 and 100, and the database accepts them all. The class average falls to 46.3 and means nothing. The second column gives the clue: half the records have a value of at most 1, a rare thing in real attendance.

There are therefore three levels of protection. The **constraint** stops the impossible. The **plausibility measure** is suspicious of the unlikely, and needs a limit chosen by someone. The **meaning** says whether a possible and plausible value is the right one, and no program answers that without a definition at its side. The dictionary feeds the first level, and begins to help the second only when it records what is usual, besides what is allowed.

## Emptiness has a sense too, and nearly always more than one
"Never empty" looks like a detail of form. It is the line in which most meanings hide. A missing attendance figure may mean that the pupil has only now arrived, that the teacher has not entered it, that the subject does not track attendance or that the data were lost in loading.

The biomedical repository in the next section took this seriously. The closed list for the sex of a sample does not end at "male" and "female". It includes values for a mixed group, neuter, hermaphrodite and intersex, and also separates four absences: not determined, missing, not applicable and not collected [@goncalves2019].

The separation has a practical use. "Not applicable" leaves the denominator. "Not collected" is a request to correct the process. "Missing" may hide a bias, if more is missing in one group than in another. A dictionary that offers a single kind of empty merges all four situations, and no later analysis can separate them.

## The link is a statement, and it can be false
Linking a field to a word looks like filing work. It is stronger than that: whoever writes "`pupils.att_pct` holds Attendance" is stating that the program which fills in the field **obeys** the definition.

There are at least four different links, and a single kind of arrow hides the difference:

| Relation | Example | Risk if recorded as "is" |
|---|---|---|
| Holds exactly | `att_pct` and Attendance | None |
| Holds a narrower version | `att_maths`, maths lessons only | Adding up what is not the total |
| Holds something similar | `app_presence`, who opened the app | Taking a sign for a fact |
| Goes into the calculation | `lessons_given` | Thinking it is already the measure |

SKOS arrived at the same need between vocabularies. It distinguishes the exact match, the close one, the broader and the narrower [@skos, section 10]. The table above adapts the idea to fields, and that adaptation is the lesson's.

Who keeps the link? If it falls to the technical team, the meaning will be missing. If it falls to the owner of the word, what the program does will be missing. The link is the only one of the four records that **needs two signatures**, and perhaps that is why it tends to be absent.

```svg alt="The field and the word joined by an arrow; below, the technical team and Nair both sign the arrow" legenda="The yellow arrow is the record that tends to be missing. It states two things at once, and each signature vouches for one of them."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="12" y="20" width="150" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="87.0" y="46" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">pupils.att_pct</text><text x="87.0" y="68" font-size="15" text-anchor="middle" fill="#a9b7c6">the field</text><rect x="238" y="20" width="150" height="62" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="313.0" y="46" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Attendance</text><text x="313.0" y="68" font-size="15" text-anchor="middle" fill="#a9b7c6">the word</text><path d="M162 51H226" stroke="#facc15" stroke-width="3.5"/><path d="M236 51l-13 -7v14z" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.6s" repeatCount="indefinite" path="M162 51H230"/></circle><text x="200" y="112" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">“this field holds this word”</text><path d="M87 158V128H313V158" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><rect x="12" y="160" width="170" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="97.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Technical team</text><text x="97.0" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">what the code does</text><rect x="218" y="160" width="170" height="66" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="303.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Nair</text><text x="303.0" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">what the word means</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">one arrow, two signatures</text></svg>
```

## What links the records cannot be the name
The sheet in the lesson linked the field to the word "Attendance". Suppose that in March the school decides to call the same thing "Presence". If the link was written with the text, all the arrows break on the day of the change. If someone fixes it by search and replace, they will also change "Attendance at meetings".

The remedy is to give the concept an identifier that nobody reads and that never changes, and let the name be only a label. SKOS works that way: the concept has an address, the preferred name is one of its properties, and codes can be added [@skos, sections 2 and 6]. The 1985 proposal had a related idea, with a version number attached to the name [@irds1985, p. 20].

| Situation | What changes | What stays |
|---|---|---|
| The word changes, the concept does not | The preferred name; the old one becomes an alternative | Identifier, links |
| The rule changes | Definition and version | The identifier, or a new one, if comparison with the past breaks |
| The field is renamed | The link of that field | The concept, with its other links |
| The concept splits in two | Two identifiers are born | The old one, retired, pointing to both |

The second row has no single answer. Does replacing 90 with 120 days keep the concept or create another? The criterion the lesson proposes is that of use: if a chart that joins the two periods misleads the reader, there are two. The sum that separates the two parts of such a jump is in [aula:glossario].

## Finding the right door: preferred, alternative and hidden names
The new teacher looked up `pupils.att_pct` in the glossary and left with nothing. The lesson's repair was the link. A tiny search shows the size of the difference.

::: experimento Four searches, with and without the links
The glossary has two words. The first search looks only at the name; the second also looks at the other names and the linked fields.

```python rodar
glossary = {
    "Attendance": {
        "also": ["presence", "turnout"],
        "field": ["pupils.att_pct"],
    },
    "Final average": {
        "also": ["final mark"],
        "field": ["marks.final_avg"],
    },
}


def search(text, use):
    target = text.lower()
    return [
        name
        for name, r in glossary.items()
        if target in [name.lower()] + [n for u in use for n in r[u]]
    ]


for t in ("attendance", "presence", "pupils.att_pct", "absence"):
    print(t)
    print("  name only: ", search(t, []))
    print("  with links:", search(t, ["also", "field"]))
```
:::

Without links, one of the four searches finds something. With them, three. The last one, "absence", is still empty, and it is the most useful of all: it shows a word that people use and the glossary does not know. **Keep the searches with no result.** They are the list of requests that nobody had to fill in.

One caution when gathering synonyms: adding "absence" as another name for "Attendance" would make the search work and would teach something wrong. Absence is the opposite of presence, and has its own rule for the excused ones. An alternative name is for the same concept. For neighbouring concepts, use "see also".

## A page for people in a hurry
Separating the records is good for those who maintain them. Those who look things up want a single answer. The field's page brings the four together, in the order in which people ask, and not in the order in which the systems store.

::: exemplo The page for `pupils.att_pct`
**Attendance** (also: presence, turnout)

Lessons attended divided by lessons given. A lesson with an excused absence is left out of the sum. Example: 20 given, 2 excused, 16 attended, 88.9%.

**Take care.** A pupil who has had no lessons yet appears with 100. Do not read it as perfect attendance.

**Questions:** Nair. **Definition reviewed on:** 3 February.

**Form:** 0 to 100, two decimal places. **Updated:** every night. **Origin:** class register. **Appears in:** 4 dashboards.
:::

The sense comes first, because it is what people ask most and what hurts most when it is missing. The warning comes before the name of the person in charge, because hardly anyone scrolls. The review date is in plain sight: it tells the reader how much to trust, and the ceiling theorem showed why that information matters. The form is at the end. Those who need it know how to look.

## How often a machine is right when it links fields and words
Linking 3,000 fields by hand is a lot of work, and there is research on automating it. Elita Lobo and colleagues, in a laboratory at IBM, used a sample database with 26 tables and 688 columns, with deliberately cryptic names, and a financial glossary of 9,137 terms. The program saw only the name of the column and those of its neighbours, without the values [@lobo2023, p. 9].

| Method | Right first time | Right one among the top five |
|---|---|---|
| Comparing the name with the descriptions, by text similarity | 45.8% | 74.1% |
| The best result in each column, with a language model | 57.6% | 81.6% |

The values come from table 1 in the article, and the two best ones belong to different methods [@lobo2023, p. 10]. The authors call them preliminary.

For the school, the reading is a practical one. A machine that shows five candidates and lets Nair choose turns a search into a multiple-choice question. A machine that saves the first suggestion on its own is wrong more than 4 times in 10.

Now the detail that changes how you use it. Of the 688 columns, 488 had a suitable term. The other 200 **had no word at all** in the glossary, and were left out of the evaluation [@lobo2023, p. 9]. That is 29% of the columns. In the test, the question was "which of these?". In life, the first question is "any of these?", and the study does not measure how the program does on it. A system that always returns five suggestions will suggest five words for `load_date` too.

::: exemplo What it costs to accept the first suggestion
Suppose 1,000 columns, in the study's proportion: 709 have a term and 291 do not. The best method gets 57.6% of the 709 right, that is, 408. If it never says "none", the other 592 links come out wrong. The glossary would end up with **more false links than true ones**, all looking the same.

The sum is the lesson's, and assumes that the performance would repeat outside the test database.
:::

## Where machine-written text helps, and where it invents with elegance
Describing fields is another task people try to automate, and here there are studies with human evaluation.

Niklas Wretblad and colleagues classified 798 columns from public databases by how difficult they are to describe. In 47%, the name said it all. In 23%, you had to look at the data. In 27% there was ambiguity. In 2%, nobody would describe them without knowing the subject or having an outside document [@wretblad2024, p. 5]. People scored the descriptions generated. In the best of the six models, the average fell from 3.83, on the self-evident columns, to 1.93, on those that depend on the subject [@wretblad2024, p. 6].

Their proposal is to divide the work: the machine describes what it can and **says when it does not know**, and people take the rest [@wretblad2024, p. 6]. Two caveats apply. The reference counted as correct was produced with the help of the same model that won, which the authors declare [@wretblad2024, p. 7]. And public test databases have better names than many companies.

In real use, a group at Fidelity reported that data stewards accepted 87% to 88% of the generated descriptions as they were or with a minor edit [@singh2025, p. 1 and 9]. Read the table with care. The sample described has 892 columns and 31 tables, and the totals by category suggest that the labels "column" and "table" were swapped in publication [@singh2025, p. 8-9]. The number also measures acceptance, and not truth. A fluent and plausible text is precisely what gets accepted quickly.

There is a better reason to automate: scale. A 2026 article about one company's catalogue speaks of 3.4 million columns in 98,000 tables. At one minute per column, that would be some 30 years of one person's work, and the catalogue would change first [@glyph2026, p. 1]. So the authors look for the description in the **code that produces the column**, instead of guessing it from the name.

That choice is the most instructive of the three. The code knows what the calculation *does*. It can say that an excused absence leaves the denominator. It cannot say whether it *should*, nor who decided. A description taken from the code documents behaviour, errors included. If there is a defect, the generated definition will describe it clearly, as if it were the rule.

| Piece | Who starts | Who finishes |
|---|---|---|
| Type, empties, codes seen | Machine | Machine, with a sample checked |
| What the calculation does | Machine, reading the code | Technical person |
| What the word means | The person who decides with it | The same person, with an outside review |
| Which word goes with which field | Machine, with five candidates and the option "none" | The two signatures |
| Who answers for it | Person | Person |

## More metadata does not always give a better answer
A new reason to look after the three records is that language programs now read them to answer questions. Two recent studies help you choose what to give them.

Daniel Su and colleagues varied, separately, the structure shown to the model and the clarity of the names, in 397 questions about databases. They found a one-way exchange: names with meaning make up for a poor structure, and a rich structure does not recover performance when the names are opaque [@su2026, p. 1]. In the school's terms: knowing types and keys does not save anyone who does not know what `att_pct` is.

Clemencia Siro and Laura Hollink studied another domain, the description of museum pieces from their records. Giving the model more fields increased what it covered and also increased the **unsupported** statements about fields it had not been given [@siro2026, p. 9]. The type of field mattered more than the quantity.

The two results together fit into one rule: give the program the meaning of the fields it is going to use, and not the complete record of all of them. And show what is missing as missing. "No definition recorded" is information. A blank space is an invitation to fill it in.

# quebre
## The dictionary was right, and the probe was lost
Some people conclude from the teacher's story that better documentation solves the problem. The most expensive case of correct documentation shows what is still missing.

On 23 September 1999, the Mars Climate Orbiter probe reached the atmosphere of Mars too low and was lost. NASA's investigation board named the root cause: a program on the ground wrote the thruster data in English units, pound-force times seconds, instead of newtons times seconds [@mco1999, p. 6 and 16].

The point that matters here is in the interface document, the dictionary of that file. **It existed, it defined the format and the units, and it was right.** The board records that it was not followed. Those receiving the numbers assumed that they obeyed the document, and worked out the trajectory with an effect 4.45 times smaller than the real one [@mco1999, p. 6 and 16].

```svg alt="The interface document asks for newton-seconds, the file brings pound-seconds, and the real path of the probe drops into the planet instead of passing over it" legenda="The document on top was right. The dotted yellow line marks the check that was missing. The paths are an illustration, not to scale."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="390" cy="150" r="104" fill="#7c3a20"/><circle cx="352" cy="118" r="10" fill="#5f2b17"/><circle cx="366" cy="186" r="14" fill="#5f2b17"/><rect x="12" y="16" width="176" height="60" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="100" y="41" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The document</text><text x="100" y="63" font-size="15" text-anchor="middle" fill="#34d399">newton-seconds</text><rect x="12" y="104" width="176" height="60" rx="10" fill="#3a1b22" stroke="#fb8b8b" stroke-width="2.5"/><text x="100" y="129" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The file</text><text x="100" y="151" font-size="15" text-anchor="middle" fill="#fb8b8b">pound-seconds</text><path d="M100 78V102" stroke="#facc15" stroke-width="3" stroke-dasharray="4 4"/><text x="112" y="95" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">nobody compared</text><path d="M20 222C200 226 266 190 278 40" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M20 230C150 236 240 226 300 182" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M293 180l14 -9l-3 16z" fill="#fb8b8b"/><text x="270" y="30" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">planned</text><text x="196" y="252" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">real path</text></svg>
```

Translate that to the school. The dictionary says "from 0 to 100". Artur receives 0.889. The database accepts it, because 0.889 lies between 0 and 100. No error appears. The pupil now has less than 1% attendance, with the dictionary in perfect order.

A record of form describes an agreement. It protects only when something **compares the data with it**, on the way in, every time. That is the difference between passive and active from the first section. The board recommended exactly that for the next mission: auditing the software for compliance with the specification in all the data transferred [@mco1999, p. 16].

An accident has many causes, and the board lists eight other contributions, from communication between teams to training [@mco1999, p. 7]. The case does not prove that a unit check would have saved the mission. It proves that the document, alone, did not.

## 452 names in the dictionary, 18,198 invented
The second case shows a dictionary that people go around. Biomedical researchers deposit the description of their samples in a public repository in the United States, BioSample. It offers a dictionary of 452 attribute names. Submitters may also create free names.

Rafael Gonçalves and Mark Musen analysed the records, with more than 82 million name and value pairs. They found 18,198 names created by submitters, which appeared in 35% of the records. Some were variations on a name that already existed, such as `Altitude (m)` in place of `altitude` [@goncalves2019]. Most people chose the generic form, which requires nothing.

The study contains a comparison that is precious to anyone who designs fields: the proportion of values that comply with the specification, by type.

| Type of field | Values that comply |
|---|---|
| Choice from a closed list | 92% |
| Whole number | 74% |
| Date | 74% |
| Term from an outside vocabulary | 32% |
| Yes or no | 27% |

The last is the most surprising. A yes-or-no field about smoking had values such as "ex-smoker", "never", "Y" and "--" [@goncalves2019]. People were not being careless. The field asked "yes or no" about something that, for them, had at least three answers. **The dictionary was badly matched to the concept**, and reality leaked through the only opening available.

That leaves a useful diagnosis. When many values disobey the form, there are two hypotheses: a control is missing, or a word is missing. You investigate the second by reading the wrong values as if they were a message. "Ex-smoker" is a request for a term the glossary did not have.

## The vocabulary that lost its purpose
The Brazilian federal government kept a vocabulary for classifying information and services, meant to help citizens find what they were looking for. João Primo Righi evaluated two versions of it in a dissertation at the Federal University of Santa Catarina.

The vocabulary began broad and shrank a great deal. The presentation as a thesaurus, with the relations between terms, was dropped [@righi2015, abstract]. In a sample from the area of farming, the newer version fully met 5 of 10 criteria, partly met 3 and failed 2 [@righi2015, abstract]. Among the problems, the definitions of subcategories were neither consistent nor clear, and left doubts about what the term meant [@righi2015, p. 129].

The author's conclusion goes beyond the quality of the entries. Different purposes had been assigned to the vocabulary since its creation, and first of all it would be necessary to establish, or re-establish, what it is for [@righi2015, p. 134]. The minutes quoted in the dissertation have scenes familiar from any committee: a meeting without a quorum and a lack of people to extend the work [@righi2015, p. 91].

Connect that to the ceiling theorem. A small group, with few reviews a month, sustains few correct definitions. Shrinking may have been the sensible decision. The mistake was to shrink without saying which question the vocabulary would now answer.

## Merging the three into a single box
Many tools offer a box called "description". It receives everything: "Percentage of attendance, decimal(5,2), comes from the register, talk to Nair". It looks economical. See what breaks.

::: experimento One comment erases the other
The first sentence explains the meaning. Days later, someone documents the form in the same place.

```sql rodar
create table pupils(att_pct decimal(5,2));
comment on column pupils.att_pct is
  'Lessons attended / lessons given. Excused ones left out.';
comment on column pupils.att_pct is 'percentage, 0 to 100';

select column_name as field, comment
from duckdb_columns()
where table_name = 'pupils';
```
:::

The rule about excused absences is gone, with no warning and no history. The database did what it promises, the same as PostgreSQL documents for its own command: one comment per object, and the new one replaces the old [@pgcomment].

The single box has three defects, and erasure is only the most visible.

1. **It mixes who may change what.** The type belongs to the technical team, the sense to Nair, and the contact number changes with the holidays. One permission does not suit all three.
2. **It repeats the sense in every field.** If Attendance appears in 14 tables, the rule is written 14 times. Next year, 9 of them will be updated.
3. **It prevents counting.** "80% of the fields have a description" may mean that 80% repeat their own name. "att_pct: attendance percentage" is filled in, and the teacher still does not know about the excused absence.

The opposite defect exists too. Three separate tools, with three searches and three passwords, make people give up at the first. The way out is to **separate the records and join the screen**: each piece with its owner, and a single page for the field that shows all four.

## Buying the dictionary has failed before, and has also worked
The hope of solving it with a tool has forty years of history. The MIT study that examined large companies in 1985 cites an author of the time according to whom many efforts to put data in order by means of a dictionary had failed. It concludes that no single approach, whether technical, organisational or based on planning, was sufficient [@goodhue1986, p. 6].

The same study describes two cases in which it worked. In one, a Canadian subsidiary built an integrated database whose cornerstone was an **active** dictionary. The system used it to calculate derived data, and people used it to look up definitions. In the other, a financial information system had its definitions controlled by master tables in a dictionary, and that helped to give the data integrity [@goodhue1986, p. 13].

What the two have in common is not the brand of the product. In both, the dictionary stood **in the path of the work**: if the definition was wrong, the calculation would come out wrong, and someone would complain the same day. In the failures, it stood to one side. The cases are few and were told by the companies, which considered themselves successful. The explanation by the path of the work is ours.

You can use this as a test before buying anything. Ask the vendor, and then yourself: "what stops working if this record is wrong?". If the answer is "nothing", the record is going to age.

## An excellent standard does not fill in the fields
Be wary too of the opposite hope, that an international standard will settle it. The United States National Cancer Institute built a common vocabulary of data elements on ISO/IEC 11179, so that research centres could exchange information. Prakash Nadkarni and Cynthia Brandt evaluated its content with automated checks. They found inconsistencies, elements with insufficient definitions and redundancy, besides limits in the structure itself, which did not record relations between terms as would be needed. They recognise several positive points and recommend that diverse experts from the community review what already exists [@nadkarni2006].

The evaluation dates from 2006, and the repository has changed since. The lesson outlives the years: the standard arranges the drawers. What goes inside them is still the work of people who understand the subject.

## Who does the writing, and what they gain by it
Why does this work get left for later? R. Stuart Geiger and colleagues studied, with interviews and observation, the people who document open-source data analysis libraries. Most interviewees do not report great enjoyment in documenting, compared with programming. Motivation depends, among other things, on the credit they receive [@geiger2018, p. 1]. The authors treat documentation as infrastructure: work that is noticed only when it is missing.

In companies, the imbalance is greater. Whoever writes the definition of "Attendance" already knows what it is, and gains nothing by reading it. The one who gains is the new teacher, who has not been hired yet. Cost on one side, benefit on the other, and the two sides do not talk.

Three arrangements shorten the distance, and they are the lesson's suggestions:

- **Put the writing in the path of whoever needs it.** A new field enters the dashboard only with a word and a person in charge. The cost falls on whoever wants to publish, at the moment they want to.
- **Pay in time, and in plain view.** An afternoon a week in Nair's diary, agreed with her manager, is worth more than the title of "guardian" with no hours.
- **Show the author the use.** "The definition of Attendance was opened 212 times this month" is a form of credit, and costs one query.

There is an ethical limit to the last one. Show how many times, and not who opened it. A list of who looked up "final average" can soon turn into a list of who did not know.

The first idea has some laboratory support. Avinash Bhat and colleagues examined public cards describing machine learning models and found a wide gap between what the card proposes and what gets filled in. They then built a tool that reminds people of the sections, inside the environment where they already program, and links each section to the matching stretch of code. Those who used it gave more attention to the parts that tend to be missing, such as context and ethical questions [@bhat2022, p. 1 and 12]. The study is small, in a controlled situation, with short tasks [@bhat2022, p. 14]. It does not say whether the effect lasts six months.

## Those who produce the data have something to record too
So far, the glossary has been written by those who decide and read by those who consume. Somebody is missing from the room: the person who does the typing. At the school, it is the teacher who marks attendance in the register, at 7.10 in the morning, with the class still arriving.

Milagros Miceli and colleagues spent two and a half years with people who collect and label data at two companies, one in Buenos Aires and one in Sofia. There were 33 interviews and five workshops. What those people asked of documentation differed from what the ready-made models offered: a record that **went both ways**, bringing them information about the task, the team and the pay, and carrying back what they notice in the work [@miceli2022, p. 1-2]. The authors argue for changing the question: instead of documenting the dataset, document how it is produced.

At the school, that reveals things Nair does not know. A teacher who arrives late marks everyone present and corrects it later, when he remembers. A pupil who arrives at 7.25 is absent in one class and present in another. Neither rule is written down, and both change Attendance. The dictionary says that the value is valid. The glossary says what it ought to be. Only the person typing knows what it is.

The lesson's suggestion is to add one line to the record, "how it is filled in in practice", written with those who fill it in and with nobody's name on it. It will be true only if it is not used to punish. The first time such a confession turns into a warning letter, the line will go back to saying what the rule demands, and the class review will go back to deciding in the dark.

::: limite When not to build all three
A team of four people, with six tables and no dashboard for outsiders, probably needs a text file next to the code, with the meaning of ten fields. The full structure is justified when readers can no longer ask those who wrote.
:::

# agora
## Exercises from the basics to qualifying level
All the data are made up for the lesson.

::: exercicio Which record?
Say where each piece of information should live, and why.

(a) "The field `sex` accepts F, M and I."

(b) "I stands for ignored, and not for intersex."

(c) "This table is a copy; the original is in the school office system."

(d) "A pupil is a person with an active enrolment, including during a leave of absence."

(e) "The field is empty when the teacher has not entered the mark."
:::
::: solucao
(a) Dictionary: a list of allowed values.

(b) Dictionary, in the description of the code. And it is a design warning: a code that can be read as the name of a group of people will hurt someone and spoil the count. Ask for the code to be changed, besides documenting it.

(c) Catalogue: origin of the resource.

(d) Glossary. The phrase "including during a leave of absence" is the difficult case already settled.

(e) Both. The dictionary says that empty is accepted and what it stands for. The glossary entry for "Final average" has to say whether a subject with no mark entered goes into the average. They are different questions, and the second is often forgotten.
:::

::: exercicio Did the form change or did the sense?
The school receives data from three others. In each case, is there a formula that converts without extra information?

(a) Attendance from 0 to 1, with the same rule on excused absences.

(b) Attendance in grades: A for 90 or more, B from 75 to 89, C below 75.

(c) Attendance from 0 to 100, with the excused absence counted as presence.
:::
::: solucao
(a) There is: multiply by 100. The form changed.

(b) There is none to get back to the number. From 88.9 you can go to B; from B you cannot return. The concept measured is the same, and the representation has lost information. Record it as "holds a coarser version".

(c) There is none. If a pupil has 20 lessons, 2 excused and attended 16, the other school records $18/20 = 90\%$, and ours, $16/18 = 88.9\%$. Only with the totals could you redo it. The sense changed, although type and range are identical to ours. It is the most dangerous of the three, because the import works.
:::

::: exercicio Coverage that tells the truth
A team has these fields, with the number of look-ups last month and the state of the definition:

| Field | Look-ups | Defined? |
|---|---|---|
| `monthly_fee` | 500 | no |
| `class` | 300 | yes |
| `load_date` | 10 | yes |
| `aux_cd1` | 0 | yes |
| `aux_cd2` | 0 | yes |
| `att_pct` | 190 | no |

Work out the coverage by fields and by use. Which field should be defined first, and how much does each measure gain from it?
:::
::: solucao
By fields: 4 of 6, or 66.7%. By use: the total is $500 + 300 + 10 + 190 = 1{,}000$ look-ups, and those covered are $300 + 10 = 310$, or 31%.

Defining `monthly_fee` takes coverage by fields to 83.3% and by use to 81%. The team seemed to have two thirds of the work done and had less than a third.

Look at how the handsome number was born. Somebody defined `aux_cd1` and `aux_cd2`, which nobody opens, perhaps because they were the least trouble. A target for "documented fields" pays for exactly that behaviour.
:::

::: exercicio The size that fits
A pair can review 20 definitions a month. From last year's experience, 4 in every 100 definitions change each month. Management wants at least 80% of the entries to be correct. What is the largest glossary the pair can sustain? How many correct ones would it have? And how many reviews a month would 1,000 entries need for the same quality?
:::
::: solucao
The share correct is $(1 - e^{-x})/x$, with $x = \lambda n / R$. Look for the $x$ at which it equals 0.80.

With $x = 0.46$: $(1 - e^{-0.46})/0.46 = 0.3687/0.46 \approx 0.80$. So $n = xR/\lambda = 0.46 \times 20/0.04 \approx 232$ entries, with the more precise $x$ of 0.464. Correct: some 186. The absolute ceiling would be $R/\lambda = 500$.

For 1,000 entries: $R = \lambda n / x = 0.04 \times 1{,}000/0.464 \approx 86$ reviews a month, more than four times today's capacity.

The answer for management has three options with a price: keep 230 entries; find more people; or lower $\lambda$, by replacing texts that quote values with texts that quote the rule.
:::

::: exercicio Review more or rewrite better
A glossary has 100 stable definitions, which change at a rate of 1% a month, and 100 unstable ones, at 20% a month, because they quote values and names of systems. There are 10 reviews a month. Today they are split in half.

(a) How many correct definitions are there in each group?

(b) How much better is it to give 3 reviews to the stable ones and 7 to the unstable ones?

(c) What if, instead, the unstable ones are rewritten to quote the rule and not the value, bringing the rate down to 5%?
:::
::: solucao
Use $F(n) = \frac{R}{\lambda}(1 - e^{-\lambda n/R})$ in each group.

(a) Stable, with $R = 5$: $500 \times (1 - e^{-0.2}) \approx 90.6$. Unstable, with $R = 5$: $25 \times (1 - e^{-4}) \approx 24.5$. Total: 115.

(b) Stable, with $R = 3$: $300 \times (1 - e^{-1/3}) \approx 85.0$. Unstable, with $R = 7$: $35 \times (1 - e^{-2.857}) \approx 33.0$. Total: 118. Three more. Moving effort around hardly helps, because what one group gains the other loses.

(c) Unstable, with $R = 5$ and a rate of 5%: $100 \times (1 - e^{-1}) \approx 63.2$. Adding the stable ones, 154. That is 39 more, without a single extra review a month.

The lesson: before discussing who reviews what, rewrite whatever ages quickly. "12% discount in the Alfa system" changes twice a year. "Discount set in the price list in force" may last a decade. The cost is the rewriting, once, and today's value goes to live in the place where it is used.
:::

::: exercicio Accept the machine?
A program suggests the word for each field. In a test with 200 fields chosen at random, 140 have a suitable word and 60 do not. The program always suggests one. It gets 98 of the 140 right. It also gives a confidence score. Among the suggestions with a high score, there are 80, of which 72 are right. Compare two policies: save them all, or save only the high-scoring ones and send the rest to a person.
:::
::: solucao
Saving them all: 200 links, 98 right and 102 wrong. Precision is 49%. Worse than heads or tails, and with the look of finished work.

Saving only the high-scoring ones: 80 links, 72 right and 8 wrong, a precision of 90%. That leaves 120 fields for the person. Among them there are $98 - 72 = 26$ right suggestions that only need confirming.

The second policy still saves 8 errors. It is worth marking those links as "suggested, not reviewed", so that the teacher's screen shows the difference. And it is worth asking which fields fell among the 8: if one of them decides a scholarship, it should not go through without a person, high score or not.

What the test lacks: it has 200 fields. With 80 suggestions accepted and 72 right, the true precision may lie, with 95% confidence, between about 81% and 95%. Before applying it to 3,000, repeat it with another sample.
:::

::: exercicio Qualifying level: three tools or none
A network of 12 community clinics has 900 fields in five systems. You arrive as the person in charge of data and find these facts:

1. There is a catalogue bought two years ago, with 100% of the fields loaded automatically and 6% with a description.
2. There is a glossary in a spreadsheet, with 140 terms, made by a consultancy. A third of them mention a system that has been switched off.
3. The doctors complain that "consultation held" gives 8,200 on one dashboard and 7,450 on another.
4. The director of patient services says that the glossary "has already been done".
5. The catalogue vendor offers a module that "generates all the descriptions with artificial intelligence in one day", for 60,000 reais.
6. You have one half-time person and a budget of 60,000 reais.
7. The query logs show that 35 fields account for 70% of the look-ups.

Write a plan for the next three months. Say what you refuse, what you accept, on what evidence, and how you will know that it has gone wrong.
:::
::: solucao
**Diagnosis.** Form and place are nearly settled: the automatic load did its part. What is missing is the sense, the link and the upkeep. The phrase "has already been done" treats the glossary as a building, and it is a garden.

**What the numbers say.** The 35 fields are under 4% of the 900. By the theorem on order, starting with them is the best use of the time, if the cost per field is similar. The 140 inherited terms include some 47 dead ones. Deleting them is an afternoon's work and improves trust.

**First two weeks.** Settle "consultation held", because it hurts and has an interested owner. The difference is 750. Do not presume which one is right: ask for both lists and both rules. The way to do it is in [aula:conflitonumero], and how to write the definition, in [aula:glossario].

**From the first to the third month.** (1) Define the concepts behind the 35 fields, probably well under 35 of them, with an example and a difficult case. (2) Record the link for each field, with two signatures. (3) Retire the dead terms. (4) Show word and definition next to the number on the dashboards opened most. (5) Agree a pace of review that fits in half a working week and work out the ceiling with it.

**The vendor's offer.** Refuse the package and propose a test. The generator works with name, type and perhaps code: it describes the form, which already exists, and guesses the sense. On columns that depend on the subject, the quality measured in research fell by half [@wretblad2024, p. 6]. Health care is full of them. The test: 60 fields drawn at random, 20 of them among the 35 most used; two people from the field judge without knowing where the text came from; you count how many descriptions are wrong, and not only how many "look good". Acceptable, perhaps, for drafts of the technical fields, marked as drafts.

**Use of the money.** Hours of doctors and receptionists to define and review. That is the resource in short supply. Keep part of it back: spending everything in the first quarter repeats the consultancy.

**Health data.** Before opening the catalogue to more people, check whether the descriptions and examples contain patient data, and who may see each resource. Call the person in charge of data protection.

**How to know it has gone wrong.** If in three months the question "what is a consultation held?" still arrives by message; if the searches with no result do not fall; if no definition has changed, a sign that nobody is reading.

**Marking criteria.** Excellent: separates the records and notes that the problem is sense and link; uses the concentration of use; retires terms; answers the offer with a test that measures error; deals with sensitive data; defines a sign of failure. Sufficient: puts fields in order and refuses the purchase with a reason. Insufficient: proposes documenting all 900, buys another tool, or promises a "single definition" without listening to both areas. Accepting the module for drafts, with a test and a mark, can also earn full marks.
:::

## A research script that fits in a month
**Question.** Does showing the definition next to the number reduce the misuse of a field?

**Method.** Choose a field that is often misread in a way you can check, such as attendance with excused absences. Prepare a case with a question whose answer is known. Draw participants into three groups: the number only; the number with a link to the glossary; the number with a one-line definition next to it. Measure accuracy, time and whether the person opened the link.

**Data.** With 25 people per group, only large differences will show. Decide beforehand which difference would change your screen, and work out the sample size from it.

**Threats.** Participants know they are being observed and read with more attention. Long-serving people get it right by all three routes: record length of service and draw at random within each band. And the case chosen has to be real, because an invented field does not bring the habits that cause the error.

**What would change the lesson's conclusion.** If the link works as well as the definition alongside, the single screen loses much of its value, and separate records with a stable address would be enough.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | What kind of support it has |
|---|---|
| There is a ceiling on correct definitions for each review capacity | Proof, within the assumptions of the lesson's model |
| Starting with the most used is the best order when the cost is equal | Proof, in this lesson |
| Documentation ages without warning | Measured in open-source projects [@tan2023], by a method that sees only part of the problem |
| Closed-list fields are filled in better than free ones | Measured in a biomedical repository [@goncalves2019] |
| Machine description gets worse where the subject matters | Measured with human judges, on test databases [@wretblad2024] |
| Linking field to word by name is right first time a little over half the time | Measured on a sample database [@lobo2023] |
| A correct document does not prevent wrong data | One case, well investigated [@mco1999] |
| Form gets ahead of meaning | Self-assessment by 26 units [@silva2026]; a clue |
| How many tools to buy | A choice, depending on who needs to read |

::: debate One integrated record or three specialised ones?
**Integrate.** Nils Jahnke and Boris Otto analysed 51 catalogue offerings and the literature. They argue that a catalogue delivers its highest value only when it is integrated with the sources and with the other data management tools, and that companies struggle with that integration [@jahnke2023]. Sander Tomson, in a dissertation at Tallinn University of Technology, proposed for a financial company a glossary linked to the data models, the business rules and the governance structures [@tomson2019].

**Separate.** The 1980 guide already warned that no single approach suits every organisation [@fips76, p. 5]. Records with different owners change at different paces, and a central system becomes a queue.

**The lesson's reading.** The two sides are talking about different things. Integrating *access* nearly always helps. Integrating *editing* helps only when the same person can answer for everything. What has to be common is the identifier that links the records.
:::

## Open problems
::: aberto Saying "no word will do"
The IBM study left columns without a suitable term out of its evaluation [@lobo2023, p. 9]. In real use, they are the beginning of the problem.

*How to investigate.* Put together a sample with columns of both types and measure how often the method is right to refuse. Compare the cost of a false link with that of an undue refusal, in the opinion of those who use it. *Threat:* "there is no term" depends on the glossary; the same column changes its answer when the glossary grows.
:::

::: aberto Measuring the age of a meaning
Dead references can be detected by a program [@tan2023]. A definition that cites living fields and describes an old rule goes unnoticed.

*How to investigate.* Compare the text of the definition with the code that calculates the field, at each change of code, and ask a person whether the sentence still holds. That gives a real estimate of $\lambda$. *Threat:* not every change of code changes the sense, and not every change of sense goes through the code.
:::

::: aberto How much definition should a question-answering program get?
One study shows that descriptions longer than people thought necessary helped models to write queries [@wretblad2024, p. 1]. Another shows that more fields brought more unsupported statements [@siro2026, p. 9]. The tasks are different, and the balance point has not been established.

*How to investigate.* Fix a set of questions from your organisation and vary only the quantity and type of metadata. Measure accuracy and invention separately. *Threat:* questions written by people who know the fields favour the program.
:::

## Questions for Monday
1. Of the ten most looked-up fields, how many have a linked word?
2. Who opens the definition today, and from which screen?
3. Which part of the dictionary does the database check on its own, and which part is only a sentence?
4. How many entries were corrected in the last three months? Zero is bad news.
5. What did people search for and not find?
6. Which terms can be retired by Friday?
7. If your Nair goes on holiday, who signs a change?

The first question can be answered in an afternoon, with a query like the one in this lesson. Start with it, and leave the choice of tool for later.
