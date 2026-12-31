# ideia
## Each question needs a different witness
The short part asked six questions and gave each one a sum. Five of the sums read the table. The sixth needed a telephone call. That difference is worth more than the names of the dimensions.

For each one, ask **who could prove the number wrong**:

| Dimension | What could prove it wrong | Where it is |
|---|---|---|
| Completeness of a column | the empty cell | in the row |
| Validity | the rule | outside the data, written by someone |
| Consistency | another value | in the same row or in another table |
| Uniqueness | another row | in the same table |
| Timeliness | the clock, and whoever is waiting for the data | outside |
| Completeness of the whole table | the list of who should be there | outside |
| Accuracy | the world | outside |

```svg alt="Above, four witnesses that live in the data or in the rule. Below, three that live outside: the list of who should be there, the user and the world" legenda="Read each box as who could prove the score wrong. The ones above fit in a query. The ones below need another person."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">can be measured without leaving</text><rect x="12" y="36" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="104" y="57" fill="#e6edf3" font-size="15" text-anchor="middle">the row</text><text x="104" y="77" fill="#34d399" font-size="15" text-anchor="middle">completeness</text><rect x="204" y="36" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="296" y="57" fill="#e6edf3" font-size="15" text-anchor="middle">the rule</text><text x="296" y="77" fill="#34d399" font-size="15" text-anchor="middle">validity</text><rect x="12" y="94" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="104" y="115" fill="#e6edf3" font-size="15" text-anchor="middle">another row</text><text x="104" y="135" fill="#34d399" font-size="15" text-anchor="middle">uniqueness</text><rect x="204" y="94" width="184" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="296" y="115" fill="#e6edf3" font-size="15" text-anchor="middle">another table</text><text x="296" y="135" fill="#34d399" font-size="15" text-anchor="middle">consistency</text><path d="M12 164H388" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="6 5"/><text x="200" y="190" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">someone has to be asked</text><rect x="8" y="202" width="124" height="84" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="70" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">list of who</text><text x="70" y="246" fill="#e6edf3" font-size="15" text-anchor="middle">should be there</text><text x="70" y="274" fill="#facc15" font-size="15" text-anchor="middle">who is missing</text><rect x="138" y="202" width="124" height="84" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="200" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">the user,</text><text x="200" y="246" fill="#e6edf3" font-size="15" text-anchor="middle">with a clock</text><text x="200" y="274" fill="#facc15" font-size="15" text-anchor="middle">timeliness</text><rect x="268" y="202" width="124" height="84" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="330" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">the world:</text><text x="330" y="246" fill="#e6edf3" font-size="15" text-anchor="middle">the real person</text><text x="330" y="274" fill="#facc15" font-size="15" text-anchor="middle">accuracy</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 152V198"/></circle></svg>
```

A table on its own can answer the top half. For the bottom half, somebody has to leave the room. That is why dashboards tend to show the first ones very well and stay silent about the last.

## Two tables are enough to define everything, and one of them is imaginary
Razniewski and Nutt work with an idea that comes from Motro and Halevy: a database can only be incomplete in relation to another one, assumed to be complete. They call the two the available database and the **ideal** database, and they assume that the available one contains only true things [@razniewski2011, p. 750]. Motro's work, from 1989, allows for both defects: true things missing and false things present [@motro1989].

::: definicao Complete, correct and valid
Let $T$ be the table that exists and $D$ the ideal table, with one right row for each thing in the world that matters. Let $R$ be the set of rules.
- **Completeness** of $T$: the fraction of $D$ that is in $T$.
- **Correctness** of $T$: the fraction of $T$ that is in $D$.
- **Validity** of $T$: the fraction of the rows of $T$ that obeys $R$.
:::

The first two look at the same intersection and divide by different things. Anyone who knows classifiers will recognise recall and precision. Both depend on $D$, which nobody has. The third depends only on $T$ and $R$, which are on your machine. **Validity is what you can measure without leaving the room, and correctness is what you wanted to know.**

If the rules are good, they are true in $D$. So every row that breaks a rule is wrong. The converse does not hold, and person 7 in the short part proves it: that row obeys everything and is wrong.

## Four defects drawn from one picture, and an argument that is still going
The list of six has a history of choices. In 1996, Yair Wand and Richard Wang counted the dimensions that appeared in the literature. Accuracy came first, with 25 citations, followed by reliability, timeliness, relevance and completeness [@wand1996, p. 92]. They complained that people used the word "accurate" without a definition, or defined it as "correct", which does not help [@wand1996, p. 87].

Their proposal was to start from a picture. The world has states. The system has states. A good system takes each state of the world to a state of its own, and lets you come back. What can go wrong?

| What fails in the link | Their example, or ours | The data becomes |
|---|---|---|
| a state of the world has no place in the system | the register only accepts addresses in its own country | incomplete |
| two states of the world land in the same place | one telephone field, without saying whether it is home or work | ambiguous |
| the system accepts a state that corresponds to nothing | age 250 (ours) | meaningless |
| the person records the wrong state | 52 instead of 25 (ours) | incorrect |

The first two examples are from the article [@wand1996, p. 91]. Notice what is **not** on the list. Consistency does not appear as a dimension of its own: for them it is the symptom of one of the four defects [@wand1996, p. 93]. And their completeness is not about an empty cell. It is about a form in which a real person does not fit. Keep that version. It comes back in "Break it on purpose".

Almost thirty years later, Anders Haug challenged parts of that model and proposed three dimensions, accuracy, completeness and conciseness, tied to six defects of value [@haug2024]. We read the abstract. The dispute shows that "the six dimensions" are a working agreement, and not a discovery like that of the chemical elements.

## The same word measures different things in each house
If the list is an agreement, it helps to know which one. Compare four public sources:

| Word | British guide, from DAMA UK [@govuk2021] | Electronic health records, review of 95 articles [@weiskopf2013] | Amazon's tool [@schelter2018, p. 1782-1783] |
|---|---|---|---|
| Range of accepted values | validity | plausibility, in part | **consistency** |
| Repeated row | uniqueness | does not appear as a dimension | **consistency** |
| Value equal to the one in the world | accuracy | correctness | semantic accuracy |
| Value that exists in the allowed list | validity | plausibility, in part | **syntactic** accuracy |

In Amazon's tool, `isUnique` and `isInRange` are consistency constraints. In the British guide they would belong to uniqueness and validity. In the review of health records, "validity" was one of the names found for plausibility, and "accuracy" appears in more than one column of the table of synonyms.

In Brazil, Cláudia Lima and others read 78 studies of health information systems and adopted nine dimensions. The most assessed one is not among the six: **reliability**, the agreement between two measurements made under similar conditions, with 43 of 128 assessments. Consistency had 3, and non-duplication, 4 [@lima2009, p. 2097-2099].

Veiga and others, in Brazil and abroad, draw a rule from this for records of species: there is no agreement on a good set of dimensions, and any well-defined measure that is useful for the use can be one. What cannot be missing is the **context**: completeness of what, and of a single record or of the whole set [@veigaplos2017, section on dimensions].

The consequence is practical. When two areas say "our consistency is 97%", ask for the queries before you compare. **The name opens the conversation. The sum closes it.**

## What belongs to the neighbouring lessons
Linking quality to a decision, adding scores and putting a price on lateness are in [aula:metricadado]. The alerts for age, quantity and format are in [aula:frescor]. Joining records of the same person written in two ways is in [aula:mestreerp]. What to do when the rule fires is in [aula:gate]. The question here comes first: **what can each number prove, and what does it let through?**

# imagine
## The crate of mangoes teaches you to separate, and hides three things
**Where it is right.** Counting, comparing the weight and tasting are different gestures, with different prices. Counting the mangoes costs a minute. Tasting one costs the mango.

**Where it misleads.** Tasting destroys the fruit, and that is why Célia tastes only one. Checking a piece of data does not destroy it. What limits you is something else: the time of the person who answers the telephone, and their patience with the third call of the month. The small sample from a table is a choice about cost, and it can grow.

**What it hides.** First, the invoice makes mistakes too. If the weight does not match, the scales may be right and the invoice wrong, or the other way round. Second, a green mango is excellent for someone making pickles and poor for someone eating today: "good" depends on the buyer. Third, Célia knows that she ordered forty mangoes. Many tables arrive without anyone knowing how many rows should be there. Without the order, counting checks nothing.

# preveja
## Four high scores do not say how many rows are clean
The scores in the short part were 80, 90, 90 and 90, leaving accuracy out. Before you run it, take a guess: in how many of the ten rows does no rule fail?

```sql rodar
WITH readers(line, id, email, age, borrowed, returned) AS (
  VALUES (1, 1, 'ana@ex.org', 34, 1, 5),
         (2, 2, 'davi@ex.org', 250, 1, 4),
         (3, 3, NULL, 19, 2, 6), (4, 4, NULL, 61, 2, 7),
         (5, 5, 'iara@ex.org', 45, 3, 2),
         (6, 6, 'noa@ex.org', 28, 3, 8),
         (7, 7, 'rui@ex.org', 52, 4, 8),
         (8, 8, 'zilda@ex.org', 70, 4, 9),
         (9, 9, 'caio@ex.org', 12, 5, 9),
         (10, 9, 'caio@ex.org', 12, 5, 9)),
failures AS (
  SELECT line, id,
    (email IS NULL)::INT + (age NOT BETWEEN 0 AND 120)::INT
    + (returned < borrowed)::INT
    + (row_number() OVER (PARTITION BY id ORDER BY line) > 1)::INT
      AS n
  FROM readers)
SELECT count(*) AS lines,
       count(*) FILTER (WHERE n = 0) AS no_failure,
       list(id ORDER BY line) FILTER (WHERE n = 0) AS which
FROM failures;
```

Five. The scores were 80 and 90, and half the table has some problem. The defects fell on different rows, so they added up: 20 + 10 + 10 + 10 = 50. Had they fallen on the same two rows, eight would be clean. The four scores fit any number between five and eight, and whoever reads the dashboard cannot tell which. The limit that explains both extremes is proved in [aula:metricadado], for deadlines in series. Show both things: the score of each dimension and the share of rows with **no failure at all**.

And read the list again. Person 7 is among the clean ones, with the wrong age.

## "If it passed every rule, what is left must be right"
Person 7's 52 is a 25 with the digits swapped. How many swaps like that does the rule "between 0 and 120" catch? Do the sum: any age from 10 to 99, with its digits swapped, becomes a number from 1 to 99. It is always in the range. The rule catches **zero** per cent of that error, and it will go on catching zero if you run it every hour.

The problem is not that the rule is weak. It does another job well. Each rule has a set of errors it can see, and its score speaks only about that set. Document numbers take another route: they carry one more digit, worked out from the others, so that swapping two neighbours breaks the sum. The proof is in [aula:nfe]. The lesson is general. **To see an error, someone must have kept extra information**: a digit, a second field, a second person.

## "One hundred per cent filled in"
A completeness figure has a denominator, and it hardly ever shows it. In a music school with 200 students, the office holds 180 records, and 171 have a telephone number.

| Denominator | Sum | Result |
|---|---|---|
| Records | 171 of 180 | 95% |
| Students | 171 of 200 | 85.5% |
| Students under 18, 120 of them, with a guardian's number in 90 | 90 of 120 | 75% |

The first is what the database works out on its own. The third is what matters on the day a child falls ill. The twenty with no record show up in no query at all, because **a row that does not exist is not left blank**.

# rodar
## Plant known errors and see who finds them
In a real table, nobody knows how many errors there are, so nobody knows how many the rules miss. In a made-up table, you can know. The program creates six thousand correct records, plants six kinds of error and applies four rules: field filled in, age from 0 to 120, district that matches the postcode, and `id` with no repeats.

```python rodar
import random

random.seed(8)
districts = {"57010": "Farol", "57020": "Poço", "57030": "Jaó"}


def plant(n):
    table = []
    for i in range(n):
        postcode = random.choice(list(districts))
        age = random.randint(18, 79)
        kind = "no error"
        district = districts[postcode]
        s = random.random()
        if s < 0.02:
            kind, age = "empty field", None
        elif s < 0.04:
            kind, age = "extra keystroke", age * 10
        elif s < 0.06:
            kind = "wrong district"
            others = [b for b in districts.values() if b != district]
            district = random.choice(others)
        elif s < 0.08 and age % 11:
            kind = "swapped digits"
            age = age % 10 * 10 + age // 10
        elif s < 0.10:
            kind = "missing person"
        if kind != "missing person":
            table.append((i, age, postcode, district, kind))
        if 0.10 <= s < 0.12:
            table.append((i, age, postcode, district, "repeated row"))
    return table


def check(table):
    seen, errors, found = set(), {}, {}
    for i, age, postcode, district, kind in table:
        alarm = age is None or not 0 <= age <= 120 or districts[postcode] != district or i in seen
        seen.add(i)
        errors[kind] = errors.get(kind, 0) + 1
        found[kind] = found.get(kind, 0) + alarm
    return len(seen), errors, found


people, errors, found = check(plant(6000))
missing = 6000 - people
del errors["no error"]
for kind in sorted(errors):
    a, b = errors[kind], found[kind]
    print(f"{kind:20} {a:4} errors, {b:4} found")
print(f"{'missing person':20} {missing:4} errors,    0 found")
```

```svg alt="Six kinds of planted error. Four were found in full: 134, 111, 125 and 122. Two were not found at all: 112 swapped digits and 134 missing people" legenda="Each bar is a kind of error. Solid green was found; dashed red got past every rule. No bar is half and half."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="160" y="35" fill="#e6edf3" font-size="15" text-anchor="end">empty field</text><rect x="170" y="14" width="154" height="28" rx="4" fill="#34d399"/><text x="332.1" y="35" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">134</text><text x="160" y="72" fill="#e6edf3" font-size="15" text-anchor="end">extra keystroke</text><rect x="170" y="51" width="128" height="28" rx="4" fill="#34d399"/><text x="305.65" y="72" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">111</text><text x="160" y="109" fill="#e6edf3" font-size="15" text-anchor="end">wrong district</text><rect x="170" y="88" width="144" height="28" rx="4" fill="#34d399"/><text x="321.75" y="109" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">125</text><text x="160" y="146" fill="#e6edf3" font-size="15" text-anchor="end">repeated row</text><rect x="170" y="125" width="140" height="28" rx="4" fill="#34d399"/><text x="318.29999999999995" y="146" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">122</text><text x="160" y="199" fill="#e6edf3" font-size="15" text-anchor="end">swapped digits</text><rect x="170" y="178" width="129" height="28" rx="4" fill="#2a1518" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="306.79999999999995" y="199" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">112</text><text x="160" y="236" fill="#e6edf3" font-size="15" text-anchor="end">missing person</text><rect x="170" y="215" width="154" height="28" rx="4" fill="#2a1518" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="332.1" y="236" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">134</text><path d="M12 168H388" stroke="#a9b7c6" stroke-width="2" fill="none" stroke-dasharray="6 5"/><text x="110" y="268" fill="#34d399" font-size="15" text-anchor="middle">■ the rules see it</text><text x="290" y="268" fill="#fb8b8b" font-size="15" text-anchor="middle">□ nobody sees it</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M170 28H324"/></circle></svg>
```

The four rules found 492 of 738 errors, two in every three. The final number is made up, because we chose the mixture. What is not made up is the shape: **the rules find all of the kinds they can see and none of the others.** There is no middle ground that improves with more servers. Whoever wants to see swapped digits needs another witness. Whoever wants to see the missing person needs a list from outside.

The experiment is generous. Real errors do not come in separate boxes, and real rules also accuse rows that are right.

## The same test, with real data
Abedjan and others did this sum in 2016, with five datasets whose right values were known and a group of detection tools. They pooled everything the tools flagged [@abedjan2016, p. 999 and 1002]:

| Dataset | Errors found by all the tools together | Of what they flagged, how much was an error |
|---|---|---|
| Suppliers of a university | 92% | 24% |
| Internal system of a drug company | 85% | 33% |
| Animals captured in field research | 57% | 13% |
| Bibliographic references | 85% | 47% |
| Addresses, with planted errors | 99% | 39% |

Three readings. The last row has artificial errors, like ours, and it is the easiest; the authors ask researchers to stop using synthetic faults [@abedjan2016, p. 1000]. The middle one is the most like person 7: there, most errors had a valid value, from the right domain, and a false one [@abedjan2016, p. 1000]. And the third column has a price. At 24%, three in every four alarms are somebody's time spent checking a cell that was right.

::: limite What this study measures
There are five datasets, chosen because a right answer existed, and tools set up by the researchers. What was left unfound was examined by hand. The number does not apply to your table. The size of the surprise does.
:::

The picture of the tools on sale fits. Ehrlinger and Wöß started from 667 programs and examined 13 in depth. **Only one** had an accuracy metric, and it asked the person to point to a reference table. None had a ready-made metric for consistency or for timeliness [@ehrlinger2022, p. 22-23]. Some suppliers explained that general metrics of that kind are not feasible and that customers do not ask for them [@ehrlinger2022, p. 27].

## The way of typing decides more than the way of checking
If swapped digits are invisible afterwards, perhaps the place to see them is before. Garza and others, in a preprint, gathered 93 papers on clinical research, published from 1978 to 2008, and pooled the error rates by method [@garza2023]:

```svg alt="Error rates by method: typed twice 14, typed once 29, optical scanning 74 and abstracted from medical records 657, per ten thousand fields" legenda="Compare the lengths. The first three copy what is written; the last one calls for interpretation. 95% ranges: 8 to 20, 24 to 35, 21 to 160 and 551 to 772."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">errors per 10,000 fields</text><text x="160" y="63" fill="#e6edf3" font-size="15" text-anchor="end">typed twice</text><rect x="170" y="42" width="4" height="28" rx="3" fill="#34d399"/><text x="182" y="63" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">14</text><text x="160" y="107" fill="#e6edf3" font-size="15" text-anchor="end">typed once</text><rect x="170" y="86" width="8" height="28" rx="3" fill="#6aaeff"/><text x="185.83" y="107" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">29</text><text x="160" y="151" fill="#e6edf3" font-size="15" text-anchor="end">optical scan</text><rect x="170" y="130" width="20" height="28" rx="3" fill="#c084fc"/><text x="197.98" y="151" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">74</text><text x="160" y="195" fill="#e6edf3" font-size="15" text-anchor="end">taken from records</text><rect x="170" y="174" width="177" height="28" rx="3" fill="#fb8b8b"/><text x="355.39" y="195" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">657</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M170 188H347"/></circle></svg>
```

Typing twice and comparing gave half the error of typing once. The large distance is another one: **reading a medical record and choosing what to transcribe** got 6.57% of the fields wrong, more than twenty times plain typing. The authors warn that almost all the studies look at a single method, with no comparison. The difference between the bars may come from different studies, and not only from the methods.

The lesson's reading is modest. When the data is born of an interpretation, "what is the main diagnosis?", the second person is worth more than the tenth rule. When it is born of a copy, avoid the copy.

## How much of each dimension, for which use
The minimums in the short part were chosen "by the use". You can see that the use changes even **which** dimensions matter. Mohammed and others dirtied datasets little by little and measured 19 machine learning algorithms. Repeating rows had a low effect on all three tasks studied. Deleting values and getting the attributes wrong had a high effect. Getting the training answer wrong had a high effect on classification and regression, and a low one on clustering [@mohammed2022, p. 41 of the arXiv version].

Compare that with the payroll:

| Defect | Training a model | Paying wages |
|---|---|---|
| Repeated row | hardly changes the result | someone is paid twice |
| One empty value in a thousand | the model usually copes | one person goes without wages |
| Yesterday's data | makes no difference | makes no difference, except on pay day |

The comparison is the lesson's own. The same table, with the same scores, serves one use and fails another. That is why the score does not belong to the table. It belongs to the pair **table and use**. The authors studied artificial dirt, one dimension at a time. They themselves recommend keeping quality high where an error hurts, even if the model's average does not move [@mohammed2022, p. 40 of the arXiv version].

# linhas
## Line 1: complete for what?
An empty cell can mean four things: it does not apply, the person has none, the person has one and did not say, or nobody asked. `count(email)` puts all four in the same bag. The article on Amazon's tool gives the example of shoe size in a catalogue of notebooks: there the blank is right, and the authors measure completeness only where the field applies [@schelter2018, p. 1782].

The next step is to tie the gap to the question. Razniewski and Nutt describe the case that prompted their work: the province of Bolzano, in Italy, keeps a school database that each school fills in for itself and that is always incomplete. Out of it come the statistics for opening and closing classes [@razniewski2011, p. 749]. Nobody is going to complete everything. The useful question is: **which part needs to be complete for this statistic to be right?**

::: experimento The same gap, two questions
The library has three branches. The North branch has not yet sent its loans for March. Compare what the table says with what happened.
```sql rodar
WITH ideal(branch, genre, loans) AS (
  VALUES ('Centre', 'poetry', 40), ('Centre', 'children', 90),
         ('South', 'poetry', 15), ('South', 'children', 60),
         ('North', 'children', 75)),
arrived AS (SELECT * FROM ideal WHERE branch <> 'North')
SELECT 'children, whole network' AS question,
       (SELECT sum(loans) FROM arrived
        WHERE genre = 'children') AS in_table,
       (SELECT sum(loans) FROM ideal
        WHERE genre = 'children') AS in_world
UNION ALL
SELECT 'poetry, whole network',
       (SELECT sum(loans) FROM arrived
        WHERE genre = 'poetry'),
       (SELECT sum(loans) FROM ideal
        WHERE genre = 'poetry')
ORDER BY question;
```
:::

Poetry is right, although a whole branch is missing, because North has no poetry books. The children's total lost a third. The person who knows that North does not lend poetry is the collection coordinator, and not the database. Write that sentence next to the table: "complete for Centre and South up to March; for North, no poetry". The two authors call statements like this **table completeness**, and study when they guarantee the **completeness of the query** [@razniewski2011, p. 750-751]. A sentence like that is worth more than "83% complete".

## Line 2: three uniqueness sums for the same table
Person 9 appears twice. The short part worked out 90%. Another honest person would work out something else.

```sql rodar
WITH readers(id) AS (
  VALUES (1), (2), (3), (4), (5), (6), (7), (8), (9), (9)),
by_id AS (SELECT id, count(*) AS n FROM readers GROUP BY id)
SELECT round(100.0 * count(*) / sum(n), 1) AS ids_per_row,
       round(100.0 * count(*) FILTER (WHERE n = 1) / sum(n), 1)
         AS rows_without_twin,
       round(100.0 * count(*) FILTER (WHERE n = 1) / count(*), 1)
         AS ids_without_twin
FROM by_id;
```

They are 90%, 80% and 88.9%. The first counts how many rows would be left after the clean-up. The second, how many rows can be used without looking. The third, how many people have no problem. With one `id` repeated a hundred times, the first collapses and the third hardly moves. **Write the query next to the percentage**, because the word does not tell the three apart.

All three have the same blind spot: they compare `id`. If Caio was registered again under another number, they all say 100%. Finding the same person under two codes means comparing names, dates and addresses, in pairs. With $n$ records there are $n(n-1)/2$ pairs: ten thousand records give almost 50 million. Even if only one pair in every million matches by chance, that is 50 false matches. That is why the honest answer has three values, and not two: it is the same person, it is not, and **there is no way to tell**. The method, and where the three come from, are in [aula:mestreerp].

One warning about fairness remains. Harron and others point out that links between records fail more in some groups than in others, and that the rates can be lower in vulnerable populations [@harron2017]. Someone who changes surname, or whose name is written in three ways, appears more often, or vanishes. A uniqueness of 99% may hide the fact that the 1% has an address.

## Lines 3 and 4: a broken rule accuses a group, and not a culprit
Row 5 says that Iara returned before borrowing. Which of the two dates is wrong? The rule does not know.

::: teorema The rule narrows it down to the set it compares
Take a rule that compares the fields $c_1, \dots, c_k$ of a row, and a row that breaks it. Then at least one of the $k$ values is wrong. If each field, changed on its own, can make the rule pass, the rule does not let you say which one it is.
:::

::: demonstracao
The rule is true in the world. If all $k$ values were right, the row would be the one in the world and would obey. So at least one is wrong. For the second part, take the field $c_i$ and the value that makes the rule pass. There is a world that fits the rule in which only $c_i$ is wrong and the others are right. That holds for each $i$. The $k$ worlds produce the same stored row, and someone who sees only the row cannot tell them apart.
:::

Three honest ways out: ask whoever recorded it; bring in a third field, such as the system's time; or answer only what does not depend on the doubt. The last one has a theory. In 1999, Arenas, Bertossi and Chomicki gave the name **consistent answer** to the one that comes out the same in every possible repair of the database [@arenas1999]. We read the abstract. See the idea at a small size. Rui's record has two districts:

```sql rodar
WITH records(id, name, district, city) AS (
  VALUES (7, 'Rui', 'Farol', 'Maceió'), (7, 'Rui', 'Poço', 'Maceió'),
         (8, 'Zilda', 'Poço', 'Maceió'))
SELECT id,
       CASE WHEN count(DISTINCT district) = 1 THEN min(district) END
         AS sure_district,
       CASE WHEN count(DISTINCT city) = 1 THEN min(city) END
         AS sure_city
FROM records GROUP BY id ORDER BY id;
```

We do not know Rui's district, and we do know the city. The two possible repairs agree on it. Someone who needs to count readers by city can work today. Someone who has to post a letter cannot. The usual alternative, "keep the latest", picks a district without telling anyone.

## The rules can be wrong too
Some rules hold for only part of the data. In the example by Fan and others, the postcode determines the street, but only for customers in the United Kingdom [@fan2008, p. 2]. They call this a **conditional functional dependency**, and report that violations of this kind turned up in telecommunications companies as services provided and not billed, or repairs delayed [@fan2008, p. 3].

The novelty brought a risk. With conditional rules, a set can contradict itself, and then **no row can obey all of them**. Deciding whether such a set is contradictory is an NP-complete problem in the general case [@fan2008, p. 8]. In small cases, test every combination:

```sql rodar
WITH possible AS (
  SELECT * FROM (VALUES ('student'), ('adult')) AS p(kind),
                (VALUES (0), (5)) AS t(fee),
                (VALUES (true), (false)) AS r(has_guardian))
SELECT count(*) AS combinations,
       count(*) FILTER (
         WHERE (kind <> 'student' OR fee = 0)
           AND (kind <> 'student' OR has_guardian)
           AND (NOT has_guardian OR fee = 5)) AS pass,
       count(*) FILTER (
         WHERE kind = 'student' AND fee = 0
           AND has_guardian
           AND (NOT has_guardian OR fee = 5)) AS students_pass
FROM possible;
```

Three rules, each one reasonable: students pay no fee; students have a guardian; whoever has a guardian pays 5. No student record passes. The dashboard will show consistency falling every time someone enrols a student, and the blame will seem to lie with the front desk. **Before you run the rules on the data, run them against each other.**

## Line 5: the timeliness sum has no ceiling
`date_diff` returns days, and not a percentage. That is a virtue. Turning days into a score means choosing when the data "expires", and that choice belongs to the user. Wand and Wang's article separates three things that the word mixes up: how fast the system records the change, how fast the world changes, and when someone uses the data. Only the first depends on whoever designs the system [@wand1996, p. 93]. The measure for the first is in [aula:frescor].

They notice a link that almost every dashboard misses. If two parts of the system are updated at different times, each may be right and the two together may show a state that never existed [@wand1996, p. 92]. **Uneven delay shows up as inconsistency.** Before you raise a ticket about data that does not match, compare the time on each piece.

## Lines 7 and 8: the sample also has a checker who makes mistakes
Three hits in four give 75%. We already know that four cases say little; the range around a small proportion is in [aula:metricadado]. There is another doubt, less often remembered: **who said the telephone call is right?** The person may round their age, or the one who answered may be their brother.

::: teorema The imperfect checker
The table is right in a fraction $A$ of cases. The checker is right a fraction $s$ of the time, with $s > 1/2$, unrelated to whether the table is right. Let $o$ be the fraction in which the two agree. Then
$$ \frac{o - (1 - s)}{2s - 1} \;\le\; A \;\le\; \frac{o}{s} $$
:::

::: demonstracao
The two agree when both are right, which happens in $As$, or when both are wrong in the same way. The second part is $(1 - A)(1 - s)c$, where $c$ lies between 0 and 1 and says how often two errors coincide. So $o = As + (1 - A)(1 - s)c$.

With $c \ge 0$, $o \ge As$, which gives the upper limit. With $c \le 1$, $o \le As + (1 - A)(1 - s) = (1 - s) + A(2s - 1)$, which gives the lower one, because $2s - 1$ is positive.
:::

```python rodar
def observed(exact, skill):
    return exact * skill


for exact in (0.98, 0.90):
    for skill in (1.0, 0.95, 0.80):
        agree = observed(exact, skill)
        blame = (1 - exact) / (1 - agree)
        print(
            f"table {exact:.0%}, checker {skill:.0%}:",
            f"they agree in {agree:.1%};",
            f"table wrong in {blame:.0%} of the differences",
        )
```

A table that is 98% right, checked by someone who is right 95% of the time, agrees in 93.1% of cases. If the errors of the two never coincide, only 29% of the differences are the table's fault. **The other seven in every ten are mistakes in the checking.** Whoever "corrects" the table with the telephone call, without a third look, spoils more than they repair.

Medicine has known this for a long time. Rogan and Gladen showed, in 1978, that the fraction of positive tests is a poor estimate of how common a disease is, and gave the correction [@rogan1978]. The practical rule: a difference is not an error. A difference is a case for someone to look at again, with both values in hand.

# quebre
## Improving one score can spoil another
The manager who took the average, in the short part, at least left the scores in view. There is a quieter mistake: touching the data so that the score goes up. Three common repairs, applied to the library's ten rows:

| Repair | Goes up | Goes down, unseen |
|---|---|---|
| Delete the records with no email | completeness, from 80 to 100 | two people vanish from the library |
| Fill in with "none@none.org" | completeness, to 100 | two false emails go in as if they were true |
| Change the age 250 to 25 | validity, to 100 | someone made up an age, perhaps a right one |

None of them brought new information. Completeness rose in the first two, and what is known about the readers went down. The test is a single question: **after the repair, do we know more than before about any person?** If not, what improved was the dashboard.

## The blank dressed up as an answer
Ronald Pearson gave this a name in 2006: **disguised missing data**, when a "don't know" is recorded as a valid value. He says the consequences can be serious, and that the first step towards finding it is to admit that it may exist [@pearson2006].

Where does it come from? Often, from the form. Belgacem and others studied required fields that no longer made sense for some of the people. Whoever fills in the form cannot go on without writing something, and writes "@" or "n/a". On a public platform for biomedical data, more than half of the people filling it in had put meaningless values in required fields [@belgacem2023, p. 2 of the arXiv version].

Hua and Pei worked on the hard case, in which the disguise is an ordinary value, and proposed a method that does not depend on knowing the subject [@hua2007]. We read the abstracts of the two works that came before Belgacem's. To begin with, count the most repeated values in a column that ought to vary:

```sql rodar
WITH register AS (
  SELECT i AS id,
         CASE WHEN i % 100 < 71 THEN '82 9' || (10000000 + i * 7919)
              WHEN i % 100 < 77 THEN '82 8' || (10000000 + i * 104)
              WHEN i % 100 < 90 THEN '82 33330000'
              WHEN i % 100 < 97 THEN '00 000000000'
              ELSE '82 999999999' END AS phone
  FROM range(1, 8401) AS t(i))
SELECT phone, count(*) AS records,
       round(100.0 * count(*) / 8400, 1) AS share
FROM register GROUP BY phone
HAVING count(*) > 5 ORDER BY records DESC;
```

Three telephone numbers, 23% of the records. The first on the list is a real number. The next section says whose.

## The library's telephone
The library network of Vila Aroeira, the people and the numbers are fictional.

Nádia looks after the quality report. In March, 71% of the 8,400 records had a telephone number, and overdue reminders were not reaching a good many people. She asked for the field to become required. By June, completeness was 100%. Selma, the director, took the figure to the city's culture department.

In July, Nádia ran the query above. The winner, with 1,092 records, was the telephone of the front desk at the Centre branch itself.

She went there with the printout. Onofre, who coordinates the service, did not even deny it: "I told them to. The half past five queue goes out of the door. A lady arrives with no telephone, the system won't save, and she leaves without the book? I put ours in." Nádia replied that he had spoilt three months of data. He asked whether anyone had warned them that the field was going to lock. Nobody had.

**What each of them was protecting.** Onofre was protecting the loan, which is the reason a library exists. Nádia wanted to warn people before the fine, and those who pay most fines are those who do not get the warning. Selma needed a result to defend the year's budget. All three wanted the same reader with the book in her hand.

The rule had not been useless either. Of the 2,436 records that used to be blank, 504 gained real telephone numbers, because the question began to be asked. **The field gained six points, and the dashboard showed twenty-nine.**

```svg alt="Three bars. March: 71 real and 29 empty. June: 77 real and 23 false. September: 78 real and 22 empty with a reason" legenda="The blue height is what can be used to reach someone. From March to June it rose six points; the panel rose twenty-nine."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="78" y="20" fill="#facc15" font-size="15" text-anchor="middle">panel: 71%</text><rect x="36" y="79" width="84" height="121" fill="#6aaeff"/><rect x="36" y="30" width="84" height="49" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="78" y="140" fill="#0f1419" font-size="18" text-anchor="middle" font-weight="700">71</text><text x="78" y="60.65" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">29</text><text x="78" y="220" fill="#e6edf3" font-size="15" text-anchor="middle">March</text><text x="202" y="20" fill="#facc15" font-size="15" text-anchor="middle">panel: 100%</text><rect x="160" y="69" width="84" height="131" fill="#6aaeff"/><rect x="160" y="30" width="84" height="39" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="202" y="140" fill="#0f1419" font-size="18" text-anchor="middle" font-weight="700">77</text><text x="202" y="55.55" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">23</text><text x="202" y="220" fill="#e6edf3" font-size="15" text-anchor="middle">June</text><text x="326" y="20" fill="#facc15" font-size="15" text-anchor="middle">panel: 78%</text><rect x="284" y="67" width="84" height="133" fill="#6aaeff"/><rect x="284" y="30" width="84" height="37" fill="#123a2e" stroke="#34d399" stroke-width="2"/><text x="326" y="140" fill="#0f1419" font-size="18" text-anchor="middle" font-weight="700">78</text><text x="326" y="54.7" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">22</text><text x="326" y="220" fill="#e6edf3" font-size="15" text-anchor="middle">September</text><text x="20" y="248" fill="#6aaeff" font-size="15" text-anchor="start">■ real phone</text><text x="210" y="248" fill="#fb8b8b" font-size="15" text-anchor="start">■ false number</text><text x="20" y="272" fill="#a9b7c6" font-size="15" text-anchor="start">□ empty, no reason</text><text x="210" y="272" fill="#34d399" font-size="15" text-anchor="start">■ empty, explained</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 86C130 60 130 60 156 70"/></circle></svg>
```

Nádia took three ways forward to the meeting:

| Way forward | What it gains | Who pays |
|---|---|---|
| Refuse the known false numbers | The dashboard falls to the truth within a week | The desk, which will find another number; the reader with no telephone |
| Make it optional again | The queue moves | Whoever is late and is not warned; the question stops being asked |
| Four accepted answers: the number, "has none", "prefers not to say", "ask later" | Each blank now says what it is | Selma, who has to correct the 100% in public; ten more seconds per new record |

They chose the third. By September, 78% had a number, 9% had no telephone, 5% preferred not to say and 8% were still to be asked. For the 14% in the middle, the reminder began to go out on paper, at the previous return.

The price fell on Selma. She wrote to the department that June's 100% was in fact 77%. The reply was curt, and copied to more people than necessary. Onofre gave ground as well: two members of his staff began to click "ask later" for everything, and he was the one who had to talk to them. And Nádia was told, in front of everyone, that her rule had created the false data. It was true. She had not gone to the desk before asking for the lock.

### What research shows on both sides
Zaheri, Famelis and Syriani asked 15 people to fill in forms with data that did not fit them. In 920 such situations, only 2.3% were left without an attempt: **almost always, someone finds a way**. Some ways kept the information, such as explaining it in a comment field. Others lost it: faced with "pasta with meat" and a menu that did not offer it, some people ticked "vegetarian pasta" [@zaheri2025, p. 8 and 11]. Most of the participants were postgraduate students, in an experiment, with no queue at the door.

There is another side. In a hospital, Avidan and Weissman created fields that become required only when the clinical situation calls for them. In a year, 99.6% of 12,290 anaesthesia records came out complete, and the values matched the patient's age in more than 98% of cases [@avidan2012]. We read the abstract, and the authors themselves warn that there was no comparison with another design. The result does not clear Nádia's lock. It points to what the lock was missing: the obligation needed to know **for whom** the question makes sense.

Go back to Wand and Wang's version: an incomplete system is one in which a real situation has no place. A reader with no telephone is a real situation. The form in March was one field short, and not one answer short.

::: exercicio The field nobody can skip
A bicycle lending point requires an email address. In 40 days completeness reached 100%, and 31% of the emails are `x@x.com`. The management wants to punish whoever typed them. Write the message to them, in up to eight sentences, with a proposal and what they are going to lose.
:::

::: solucao
One version: "The 31% shows a problem with the form, and the desk staff got round it so as not to turn people away. Before talking about punishment, I spent two hours there: those with no email are mostly older people and teenagers. I propose accepting three answers: the email, 'has none' and 'prefers not to give it'. For the last two, the return reminder goes out on paper. The completeness figure will fall from 100% to about 70%, and you will have to explain the fall; I will write the note. In exchange, we shall know how many people an email reminder will never reach. I ask that the staff receive a request for help in clearing out the false ones, and not a warning. In 30 days I will show how often each answer comes up."

**Marking, from 0 to 5.** Treats the false value as an effect of the design, without denying that it is false (1). Shows that the desk was heard (1). Proposes a place for each real situation (1). Says that the number will fall and who will have to explain it (1). Swaps punishment for a concrete request and measures afterwards (1).
:::

**One step up.** A specialist reads 100% as a request for an investigation: which real situation no longer fits here? Whoever runs the place looks at what they rewarded. Selma celebrated the 100% within a week and took three months to ask whether the reminders had increased. The staff understood the message before she did: the number was the job. A director who asks first "how many people received the reminder?" makes the desk's telephone number useless to anyone who wants to please.

## Millions of people alive at over a hundred
A real case shows that a repair is not always worth it, and that serious people disagree about that in public.

The United States social security register records who has a number, and the date of death when it is reported. In 2015, the audit office found about 6.5 million people aged 112 or over with no date of death. In the whole world, 35 living people of that age were known [@ssa2015, p. 1 of the report]. In 2023, with the cut at age 100, there were 18.9 million, against an estimated 86 thousand centenarians in the country [@ssa2023, p. 1-2].

Read it through the dimensions. Each date of birth may be right. The death field accepts a blank, because most people are alive: the rule passes. The gap shows only when the column is set against **the world**, where nobody lives to 130. It was a lack of completeness passing itself off as validity.

This does not mean that the government was paying pensions to all of them. The audit says the opposite: 98% received nothing from the agency and had had no income reported in the previous 50 years [@ssa2023, p. 4].

**The auditors wanted the repair.** The list of deaths that the agency shares helps banks and other bodies to stop fraud, and it left out more than one in every ten dead people. Between 2016 and 2020, 139,211 of those numbers were used to report about 8.5 billion dollars of income [@ssa2023, p. 5-6].

**The agency refused.** It worked out a cost of between 5.5 and 9.7 million dollars, with little benefit to its own programmes. And it pointed to a risk: recording presumed deaths may store wrong information and expose the data of living people [@ssa2023, p. 5 and 7]. The auditors replied that the risk is small for those born in the nineteenth century [@ssa2023, p. 7].

Both have an argument about dimensions. For paying benefits, the register serves. For those who use it as a list of the dead, a tenth is missing. And the one who would pay for the repair is the owner who does not need it. **When two uses part ways, "is the data good?" stops being a technical question: it becomes a question about who pays for the quality that someone else needs.** That reading is the lesson's own. We read the audit reports, which are one of the parties, and the agency's reasons as they appear in them.

## Who loses when the score is in charge
**Whoever does not fit the field.** The person with no telephone, no fixed address or a single name. They become a validation error, and the error seems to be theirs.

**Whoever types.** They get the blame for the false data and the demand for the full field. Those are two targets that contradict each other on the same screen.

**Whoever is in a small group.** An accuracy of 98% on average may be 80% in one district. Open the score by group before celebrating, taking care not to expose anyone: [aula:anonimo].

**The person the data is about, lastly.** Asking for one more field to "improve completeness" has a cost for whoever hands over the information. The question "for which decision?" comes first. The reading of the law is in [aula:lgpd].

# agora
## A morning with a table of your own
Choose a table that someone uses every week. The times are the lesson's suggestion.

1. **Twenty minutes: the user's sentence.** "I use this to decide ___, and the error that hurts me most is ___." Without the sentence, stop here.
2. **Thirty minutes: three queries.** The dimension the sentence asks for, the share of rows with no failure at all, and the ten most repeated values in each column that ought to vary.
3. **Forty minutes: ten cases by hand.** Draw ten rows and check them with whoever recorded them. Note it as well when the mistake is in the checking.
4. **Ten minutes: what was left out.** Write down who should be in the table and is not, and who would have the list.
5. **Ten minutes: the record sheet.** One line per dimension, with the query, the denominator and the minimum, signed by whoever uses it.

Step 3 usually changes the conversation. Ten cases measure nothing with precision. They show **what kind** of error exists, and that decides the next rule.

## Exercises, from the name to the proof
::: exercicio 1. Who is the witness?
Give the dimension, and what would be needed to prove each sentence wrong: (a) "every invoice has a company number"; (b) "every company number has 14 positions"; (c) "the company number is that of the firm that made the sale"; (d) "all the month's invoices are here"; (e) "the invoice total is the sum of its items".
:::

::: solucao
(a) Completeness of the column: an empty cell, in the table itself. (b) Validity: the rule. (c) Accuracy: the document, or the company. (d) Completeness of the table: a list from outside, such as the numbering of the invoice book or the count kept by the issuer. (e) Consistency: the items, in another table. Notice that you can settle (a), (b) and (e) today, on your own. (c) and (d) need another person.
:::

::: exercicio 2. The worst case behind a green dashboard
Four dimensions stand at 95%. (a) Between which values is the share of rows with no failure at all? (b) With ten thousand rows, how many may have a problem? (c) Which query ends the doubt?
:::

::: solucao
(a) At best, the failures fall on the same rows: 95%. At worst, they never coincide: 100 − 4 × 5 = 80%. (b) From 500 to 2,000. (c) The one that marks each row with the number of rules broken and counts those with zero, as in "Predict".
:::

::: exercicio 3. The average that approves a disaster
An overall score is the average of six dimensions with equal weights, and the pass mark is 80. (a) Show that one dimension can be worth **zero** and the table still pass. (b) With any weights $w_1, \dots, w_n$, positive and adding up to 1, find the exact condition for dimension $i$ to be zero without failing the table, with a pass mark $t$ between 0 and 1. (c) Propose a rule that does not have this defect.
:::

::: solucao
(a) Five scores of 100 and one of 0 give $500/6 \approx 83$. Passed. The zero dimension could be the uniqueness of the key.

(b) The highest possible average with dimension $i$ at zero puts all the others at 1, and is worth $1 - w_i$. So it can be zero without failing if, and only if, $1 - w_i \ge t$, that is, $w_i \le 1 - t$. With a pass mark of 0.8, any dimension with a weight of up to 0.2 can disappear.

(c) One minimum per dimension, joined by "and", as in the repair in the short part. Whoever needs a single number can show **how many minimums failed**. Raising the weight does not solve it: for none of them to be able to vanish, each weight would have to exceed $1 - t$, and with six dimensions that would require $6(1 - t) < 1$, or a pass mark above 83%.
:::

::: exercicio 4. Repair without inventing
A table has `birth` and `age`, and in 40 records the two do not match. A colleague proposes working out the age again from the date of birth. (a) What is he assuming? (b) What third piece of information would help? (c) Which question can be answered without repairing anything?
:::

::: solucao
(a) That the error is always in the age. The rule accuses only the pair. The date may have been typed with the day in place of the month, and the age may have been said aloud and be right. (b) The date of registration, because an age grows old and a date of birth does not: an age that was right in 2023 disagrees with a sum done today. There may be no error at all. (c) The ones that come out the same under both repairs. If both versions say "over 18", the question "is this an adult?" already has an answer.

The deeper repair is not to store the age. Store the date of birth and work it out.
:::

::: exercicio 5. Who was wrong, the table or the telephone?
In 400 checks by telephone, 360 agreed with the table. Repeating the calls showed that the telephone is right 94% of the time. (a) Give the range for the accuracy of the table. (b) The management wants to correct the 40 differences with the telephone's value. What do you answer?
:::

::: solucao
(a) $o = 0.90$ and $s = 0.94$. The lower limit is $(0.90 - 0.06)/0.88 \approx 95.5\%$. The upper one, $0.90/0.94 \approx 95.7\%$. The table is a good deal better than the 90% suggests. You still have to add the uncertainty of having seen only 400 cases, which is larger than that range: about three points either way.

(b) If the table is wrong in about 4.5%, that is some 18 cases in 400. The other 22 differences, more or less, belong to the telephone. Changing all 40 repairs 18 and spoils 22. Ring the 40 again, with another person and with both values in hand.
:::

## A qualifying case: the wells in the valley
::: exercicio 6. Twelve hundred points on the map
A fictional committee for the valley of the river Pirá keeps a register of 1,200 wells. Two uses: **relief in a drought**, when a tanker drives to the well, and **charging** for the water taken, once a year. Made-up facts:

1. The coordinates are filled in on 100% of the records, and all fall inside the valley.
2. 214 wells have exactly the same coordinate, that of the committee's head office.
3. The depth is valid in 96%, by the rule of 1 to 500. A member of staff recalls that the old forms used hand spans.
4. Technicians visited 60 wells and found 51 in the right place. They visited those that were near the road.
5. A residents' association says there are some 300 wells not on the register. Their owners are afraid of the charge.
6. The committee is about to publish a seal: "register with 98% quality", the average of completeness and validity.

Write an opinion of up to two pages: what each number proves; what serves each use; what to do in 30 days; what to say about the seal; and what would change your mind.
:::

::: solucao A defensible answer, with comments
**What the numbers prove.** The 100% proves that the screen demanded a point. The 214 are disguised missing data: 17.8% of the records have no known place, and honest completeness is 82.2%. The 96% on depth does not tell 30 metres from 30 hand spans, because both fit in the range. The 51 in 60 give 85%, on wells that were convenient to visit. For the distant ones it is probably worse, and nobody has measured it.

**Two uses.** For relief, a wrong point sends the tanker to the wrong place: the 214 are no use, and the rest need checking. For the yearly charge, what weighs is knowing who the owner is and how much they take. The coordinate can wait.

**The 300.** This is the gap that no query shows. The association is the only witness, and the cause is the charge. Putting both uses on the same record drives away from relief those who need it most. One defensible answer is to separate them: an emergency register, with a written promise that it will not be used for charging. The promise needs someone able to keep it, and the lawyers need to say whether it can be made.

**Thirty days.** Mark the 214 as "no location" today. Ask the association to point out the places, starting with the wells that supply most homes. Separate the records by the period of the form and check ten of each, to find the hand spans. Draw 40 wells far from the road.

**The seal.** Do not publish it. The average of two dimensions that the screen guarantees says nothing about whether the tanker arrives. In its place: "986 of the 1,200 wells have a recorded location; on visits to 60, near the road, 51 were right; there are wells outside the register". It is 986 because 1,200 − 214 = 986.

**A change of mind** would come if the distant visits gave a similar result, or if the committee could not, by law, separate the uses.

**Another answer that stands up:** suspend the charge for a year and make a single register. It deals with the fear and costs the revenue. It has to say who covers that.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| The 214 | Accepts the 100% | Reworks it to 82.2% | Calls it absence and explains where it came from |
| The 60 | Uses 85% for all | Notices the bias of the road | Proposes a draw where it is missing |
| The 300 | Ignores them | Mentions them | Links the gap to the fear of the charge |
| The uses | One score for everything | Separates the two | Shows that one use spoils the other |
| The seal | Publishes | Refuses | Writes the sentence that replaces it |

## A study that fits in one semester
**Question.** Does replacing "required field" with "required answer, with 'has none' and 'prefers not to say'" reduce false values without reducing the true ones?

**Method.** An organisation with several service points. Draw half of them for the new screen, for ten weeks. The other half keeps the lock.

**Data.** Share of values repeated too often; share of contacts that work, in a sample of a hundred per group; time per record; and short interviews with those who serve the public.

**Analysis.** Compare service points, and not records, because each person at a desk leaves their own mark on all of theirs.

**Threats.** The groups talk to each other. "Prefers not to say" may become the new shortcut. And the novelty of the screen may improve the first few weeks.

**Ethics.** Nobody should lose the service because of the draw. The result per member of staff does not go to the management.

# lembrar
## What is proof, what was measured and what is agreement
| Statement | What kind it is |
|---|---|
| A broken rule says there is an error in the group of fields, and not in which one | proved in this lesson |
| The range for accuracy when the checker makes mistakes too | proved, if the errors of the two are unrelated |
| An average approves a dimension at zero if its weight is small | proved in exercise 3 |
| Tools together miss part of the real errors, from 1% to 43% in the five cases | measured [@abedjan2016, p. 1002] |
| Interpreting a medical record goes wrong far more than typing | meta-analysis of studies almost all without a comparison [@garza2023] |
| Repeating rows weighs little when training models | measured, with artificial dirt [@mohammed2022, p. 41 of the arXiv version] |
| There are six dimensions | a working agreement; other sources use three, five or nine |

**How far we read.** Of the 25 works in this lesson, eight were read only in the abstract: Motro, Haug, Arenas and others, Rogan and Gladen, Pearson, Hua and Pei, Avidan and Weissman, and Veiga's thesis. The text says of them only what the abstract says. Of the rest, we read the parts given in the note on each one.

::: debate Do the dimensions belong to the data or to the user?
**To the data**, for Wand and Wang: four defects can be defined without knowing the use, and that makes it possible to design a system before knowing every use [@wand1996, p. 88].

**To the user**, replies Allan Veiga's thesis, at the University of São Paulo, on records of biodiversity: quality cannot be assessed without establishing what it means from the user's standpoint, and the work formalises that statement before any measure [@veiga2017]. The article that came out of it separates the **measure** from the **criterion** that says whether it serves a use [@veigaplos2017, section on criteria].

**What brings them together.** Wand and Wang start from requirements that already represent the user's intention [@wand1996, p. 89]. The difference lies in when the conversation happens. The lesson's position follows that separation: the **defect** belongs to the data, and the **acceptable minimum** belongs to the use. Keep the two in separate columns.
:::

## Open questions
::: aberto Can accuracy be estimated without leaving the room?
The authors of the study of the tools end by asking for new ways to find the errors that a person notices and the programs do not [@abedjan2016, p. 994]. **How to investigate:** tables with known right values, language models as detectors, and the same count of what escapes. **Threat:** the model may have seen the public table during training. **What would change this lesson:** a detector that found valid swaps in data it had never seen.
:::

::: aberto A measure that both the tools and the research accept
Ehrlinger and Wöß found measures accepted in research and almost absent from the products [@ehrlinger2022, p. 1 and 27]. It is not known whether the problem is the measure, awkward to use, or the demand. **How to investigate:** follow teams that receive the query ready-made and count which decisions change. **Threat:** teams that volunteer already care about the subject.
:::

::: aberto How many blanks are in disguise?
The methods we read find suspicious values in known tables [@hua2007]. In this search we did not find an estimate of how often it happens in company registers. **How to investigate:** count values repeated too often in required and in optional columns of the same tables. **Threat:** a repeated telephone number may belong to a family.
:::

## What would make this lesson change its advice
- An experiment in which the plain lock produced more true contacts than the four answers.
- Evidence that a single score improves decisions more than a list of minimums.
- Checking against the world becoming so cheap that it could be done for every row.

## For Monday
1. What is the most repeated value in each required field?
2. Which real situation does not fit this form?
3. What is the denominator of this percentage?
4. Who could tell me that a **valid** row is wrong?
5. Who would pay for the repair, and who benefits from it?

The sentence to keep: a table can prove that it is wrong, and can never prove on its own that it is right. For that there are people, on the outside, with a real telephone.
