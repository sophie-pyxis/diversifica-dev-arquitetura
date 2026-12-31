# ideia
## A relation is a set of facts of the same kind
The table in the lesson has rows and columns, like a spreadsheet. The name *relational model* does not come from tables being related to one another. It comes from **relation**, a word from mathematics.

::: definicao Relation, schema and instance
An **attribute** is a column name, and its **domain** is the set of values it can take. A **schema** $R(A_1, \dots, A_n)$ is a name with a list of attributes. An **instance** of $R$ is a finite set of rows, in which each row gives every attribute a value from its domain.
:::

Three consequences follow from the word *set*. There is no repeated row. There is no first row and no last one. And each row is a complete statement: `(1, 20)` in `enrolments` means "person 1 is enrolled on course 20". A row that is not there also tells you something, as long as the table is meant to be complete. SQL relaxes the first two, as [aula:select] shows.

Codd proposed the model in 1970 to separate what the data say from how the machine stores them. He himself separated two words that usage has merged. A *relation* had its columns in a fixed order. A *relationship* had its columns identified by name, and this was the one people should work with [@codd1970, p. 380]. What we now call a table is, in his vocabulary, a relationship.

## A key is a promise about rows that do not exist yet
::: definicao Superkey, candidate key and primary key
A set $X$ of attributes is a **superkey** of $R$ if, in every permitted instance, two different rows never have the same values in $X$. It is a **candidate key** if no attribute can leave $X$ without losing that property. The **primary key** is the candidate chosen to identify the row.
:::

The deciding phrase is *in every permitted instance*. Looking at today's data can prove that a column is **not** a key: two equal rows settle the matter. No amount of data proves that it **is** one. A key is a rule about the world, stated by someone who knows it, which the database then enforces.

The 1970 paper already has the pieces. A relation may have more than one key with nothing superfluous, and one of them is chosen arbitrarily to be the primary key. And a set of columns whose values are primary keys of some relation, perhaps the same one, is called a **foreign key** [@codd1970, p. 380].

"Arbitrarily" means that the theory has no preference. Practice does have one, and the line by line part discusses why.

## Who decides what counts as an entity
In 1976, Chen proposed a step before the tables. The world would have **entities**, things that can be told apart, and **relationships**, associations among them. Both can have attributes: the percentage of time someone gives to a project belongs neither to the person nor to the project, but to the link between the two [@chen1976, p. 10-12]. The `enrolments` table in the lesson is a relationship, and the enrolment date would live there.

A footnote in that paper deserves more attention than it gets. Chen recognises that some people may see a marriage as an entity and others as a relationship. His answer is that the decision belongs to whoever administers the organisation, who should define what suits its environment [@chen1976, p. 10]. The founder of the method says, at the very start, that the design is not written in reality.

::: debate Are entities and relationships different things?
**Not worth separating**, for Codd. He notes that earlier databases split the data into descriptions of entities and relations among them. Once any relation can hold foreign keys, the split is hard to maintain, and it does not seem to bring any advantage to the person using the model [@codd1970, p. 380].

**Worth it**, for Chen. The relational model gains data independence, but it may lose some of the meaning of the real world [@chen1976, p. 9].

**Both stayed tied to the record**, for Kent. He places Chen's model among those that start from records, and lists what does not fit in them: things of the same type with different fields, one thing with several types, one thing with several names [@kent1979, sections 2, 6 and 8].

**The problem is classifying too early**, for Parsons and Wand. Assuming that each thing belongs to a class would be the source of much of the difficulty in merging and changing schemas. They propose keeping things and their properties in one layer, and classes in another [@parsons2000].

This lesson uses Chen's drawing to talk and Codd's tables to store. Kent's criticism remains as a list of signs that a table is being forced.
:::

## Describing or designing?
If the model described the world, two competent people would arrive at the same drawing. Simsion, Milton and Shanks compared the two views using data from almost 500 practitioners on three continents. They concluded that modelling, as it is practised, looks more like design: requirements that are negotiated, a creative process, several solutions that work [@simsion2012]. We saw only passages of the abstract, so we cannot say how they measured it.

The practical consequence is large. If it is design, the sentence "the model is wrong" needs to come with "for answering which question". Keep that idea: the part about the school with two numbers depends on it.

## Neighbours these words are confused with
- **Relation and join.** The relation is the table. The join is an operation that uses keys to rebuild the information, covered in [aula:join].
- **Key and index.** The key is the rule. The index is the structure that makes it cheap to check. See [aula:indice].
- **Foreign key and address.** The reference stores a *value* that appears in the other table, not the position of the row on disk. That is why the row can move.
- **Repeated key and repeated fact.** The number 1 appears twice in `enrolments`, and this is not the repetition that [aula:normal] fights. They are two facts about the same person.

# imagine
## The cloakroom ticket gets identity right and hides who hands it out
The cloakroom shows two things precisely. The number does not describe the coat, so nothing about the coat forces the number to change. And the notebook can be checked: a ticket written in it is on a hanger or it is not.

It misleads in three places.

**The ticket is handed back and used again.** The following night, 27 is someone else's coat. In a database, reusing the number of a person who left makes the old history point at the person who arrived. A guide to identifiers for biology research data, written from the experience of those who maintain them, is direct: an identifier that has been made public may be retired, but never deleted or given to another record [@mcmurry2017, lesson 7].

**In the cloakroom, nobody hands out two numbers for the same coat.** The attendant can see the coat. In a register, the attendant sees a name on a screen, fails to find it, and creates another one. The ticket guarantees that 27 is a single coat. It does not guarantee that the coat has a single ticket.

**The coat is there to settle the doubt.** In the database there are only tickets. When two of them say different things, someone has to leave the room and ask.

# preveja
## "Same name and same date of birth, it must be the same person"
This is the intuition that produces the most bad keys. It seems safe because almost nobody knows two people like that. But a database does not compare you with your acquaintances. It compares everyone with everyone.

Suppose $n$ people share the same full name and their births are spread evenly over $d$ days. There are $n(n-1)/2$ pairs, and each pair coincides with chance $1/d$. The expected number of matching pairs is
$$ E = \frac{n(n-1)}{2d} $$

::: experimento How many pairs of namesakes are born on the same day
Before you run it: in a register with 200 people of the same name and ages spread over 40 years, how many pairs do you expect?
```python rodar
def expected_pairs(namesakes, years):
    pairs = namesakes * (namesakes - 1) / 2
    return pairs / (365 * years)


print("namesakes   born in 1 year   in 40 years")
for namesakes in (23, 50, 200, 1000):
    one = expected_pairs(namesakes, 1)
    forty = expected_pairs(namesakes, 40)
    print(f"{namesakes:>9}{one:>17.2f}{forty:>14.2f}")
```
:::

Growth goes with the square: five times more namesakes, twenty-five times more coincidences. The calculation assumes evenly spread dates, and names go in and out of fashion. With births bunched together, there are more pairs still.

This has already been costly outside the computer. Goel and colleagues studied the national register of voters in the United States for the 2012 election. About three million pairs of votes had the same first name, the same last name and the same date of birth. They estimate that, among votes with that match, **97% were cast by two different people** [@goel2020, p. 456-457].

The detail that turns statistics into politics is this. One state ordered the older registration to be cancelled whenever the three fields matched those of another state. Using data from the states that also shared the last digits of the social security number, the rule would remove more than 300 registrations used for apparently legitimate votes for every double vote prevented [@goel2020, p. 457]. A badly chosen key took a right away from people who had done nothing.

## What learners tend to get wrong
Abdelaziz and colleagues read 200 final exam papers from a university database course and counted the mistaken ideas [@abdelaziz2025, table 1]:

| mistaken idea | papers in which it appeared |
|---|---|
| three two-way relationships are the same as one three-way relationship | 75% |
| getting the cardinality of a three-way relationship wrong | 98% |
| confusing a weak entity with mandatory participation | 55% |
| where to write cardinality and participation in the drawing | 30% |
| going from the drawing to the tables | 20% |

These are papers from a single course, read by the authors of the tool the article proposes. The proportions do not transfer. The order helps: almost everyone gets an entity with its attributes right, and the difficulty lies in the **relationships**.

An earlier experiment, in Spain, points the same way by another route. Of 76 computing students, more than half did not notice the three-way relationship in the texts. Among those who drew it, only 2%, on average, got the cardinalities right. When the relationship was spread over several sentences of the text, almost nobody saw it in an unfamiliar subject: 1% [@castro2003, p. 193-194].

That last number is the most useful. At work, the relationship is **always** spread out, because each department tells one piece of it. The line by line part shows what is lost when it goes unnoticed.

# rodar
## Searching for keys in the data finds coincidences
You were given a table with no declared key. Can you discover which columns identify the row? You can test every combination, taking care to keep only those with nothing superfluous.

::: experimento A random table, and the keys it seems to have
Column 0 is a sequential number. The other six are drawn at random with no rule at all, with 3 to 12 possible values. Any key that does not use column 0 is chance.
```python rodar
import random
from itertools import combinations


def unique(rows, columns):
    seen = {tuple(r[c] for c in columns) for r in rows}
    return len(seen) == len(rows)


def minimal_keys(rows, width):
    found = []
    for size in range(1, width + 1):
        for group in combinations(range(width), size):
            contains = any(set(k) <= set(group) for k in found)
            if not contains and unique(rows, group):
                found.append(group)
    return found


def draw(count):
    rng = random.Random(8)
    ranges = (12, 7, 7, 5, 5, 3)
    return [(n, *(rng.randrange(f) for f in ranges)) for n in range(count)]


print(" rows  minimal keys  without id")
for count in (5, 20, 80, 320, 1280):
    keys = minimal_keys(draw(count), 7)
    print(f"{count:>6}{len(keys):>14}{len(keys) - 1:>12}")
```
:::

With 20 rows, the table seems to have ten keys besides the true one. With 320, every false one had already been contradicted by some row. **A small table contradicts nothing**, and a small table is what a project starts with.

The effect shows up in real data. Köhler, Link and Zhou searched for keys in 130 tables from public biology and health databases. They had to leave two out of the count: one had more than 100 thousand minimal keys and the other more than two thousand, almost all apparently by chance [@kohler2015, p. 1127].

## How many keys a table can have
A table with $n$ columns has $2^n - 1$ sets of columns. How many of them can be candidate keys at the same time?

::: teorema The ceiling on candidate keys
A relation with $n$ attributes has at most $\binom{n}{\lfloor n/2 \rfloor}$ candidate keys.
:::
::: demonstracao
No candidate key contains another, because the larger one would have something superfluous. A group of sets like this is called an antichain, and its ceiling is a result of Sperner, with this proof by counting.

Write down every possible queue of the $n$ attributes: there are $n!$. Say that a queue *starts with* $X$ if its first $|X|$ attributes are exactly those of $X$. There are $|X|!\,(n-|X|)!$ queues that start with $X$.

One queue cannot start with two candidate keys. If it started with $X$ and with $Y$, where $|X| \le |Y|$, then $X$ would lie inside $Y$. So, adding over all the keys,
$$ \sum_X |X|!\,(n-|X|)! \le n! \quad\text{and therefore}\quad \sum_X \frac{1}{\binom{n}{|X|}} \le 1 $$
The largest value of $\binom{n}{k}$ occurs at $k = \lfloor n/2 \rfloor$. Each term is at least $1/\binom{n}{\lfloor n/2 \rfloor}$, so the number of terms does not exceed $\binom{n}{\lfloor n/2 \rfloor}$.
:::

For 7 columns the ceiling is 35. For 94, the width of a table used in the study by Heise and colleagues, the number of combinations to test is $2^{94} - 1$. Finding them all is an NP-hard problem, and the set of answers can also be exponential [@heise2013, p. 301-302]. Their algorithm escapes this in the typical case, by pruning large parts of the search, and not in the worst case.

The lesson for a modeller is not the size of the number. It is that the search returns **candidates for a question**. "I noticed that `(room, time)` never repeats. Is that a rule or luck?" Only a person can answer.

## From the drawing to the tables, in four questions
For each relationship between $A$ and $B$, ask four questions, two from each side: can one row of $A$ have more than one $B$? Can it have none? And the other way round?

| answer | where the reference lives | what the database guarantees |
|---|---|---|
| many courses per teacher, one teacher per course | a column in `courses` | at most one teacher per course |
| the same, and every course needs a teacher | the same column with `NOT NULL` | exactly one |
| one to one | a column with `UNIQUE` on one of the sides | at most one, on both sides |
| many to many | a table of its own, with the pair as key | no repeated pair |
| every teacher gives at least one course | nowhere in the usual definition | nothing: it needs a test |

The last row is a surprise. The foreign key points from *many* to *one*. Saying that every teacher has a course would need a reference in the opposite direction, from `teachers.id` to `courses.teacher_id`, and that column repeats, so it cannot be a target. An ordinary database does not accept it. What remains is a query that runs after the load and expects zero rows:

```sql rodar
CREATE TABLE teachers (id INTEGER PRIMARY KEY, name VARCHAR);
CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    teacher_id INTEGER NOT NULL REFERENCES teachers (id)
);
INSERT INTO teachers VALUES (1, 'Iara'), (2, 'Bento');
INSERT INTO courses VALUES (10, 1), (20, 1);
SELECT t.name AS without_course
FROM teachers AS t
WHERE NOT EXISTS (
    SELECT 1 FROM courses AS c WHERE c.teacher_id = t.id
);
```

Before you turn that into an alarm, go back to the question. Was Bento hired yesterday? Then the rule "every teacher gives a course" was a description of last week, and not a rule.

# linhas
## `REFERENCES` is a sentence about two sets
The line `student_id INTEGER REFERENCES students (id)` states that every non-null value of `enrolments.student_id` is in `students.id`. Theory calls this an **inclusion dependency** and writes $\text{enrolments}[\text{student\_id}] \subseteq \text{students}[\text{id}]$. A foreign key is an inclusion whose right-hand side is a key.

The fact that it is an inclusion, and not a "link", explains when the database has to work. One set stops being contained in another in two ways: the left one gains a value or the right one loses a value. So there are four checks:

| command | on `enrolments` (points) | on `students` (is pointed at) |
|---|---|---|
| insert | look for the student | nothing |
| delete | nothing | look for enrolments still using it |
| change the key | look for the new student | look for whoever used the old value |
| change another column | nothing | nothing |

The check on insert uses the primary key's index, which always exists. The check on delete searches in the opposite direction, in `enrolments.student_id`. DuckDB creates an index for each foreign key [@duckdbrestricoes]. PostgreSQL does not, and its documentation warns that creating one is often a good idea [@postgresrestricoes, section 5.5.5].

The arithmetic shows the size of that warning. Deleting 3 thousand old students with 2 million enrolments, without that index, compares $3{,}000 \times 2{,}000{,}000$ rows: 6 billion. With it, there are 3 thousand lookups. Anyone who has heard that "foreign keys make the database slow" has often heard the story of that index.

The reference accepts `NULL`, which means "there is no link" or "I don't know which one". A reference with several columns and a null in the middle has a trap of its own, explained in [aula:null].

## Deleting is a question about meaning
A student has left the school. What happens to the enrolments? Standard SQL lets you choose when you create the table, and PostgreSQL implements the options [@postgresrestricoes, section 5.5.5]:

| option | what it does to the rows that point | when it suits |
|---|---|---|
| refuse | nothing, and the delete fails | two independent things |
| delete together | they vanish too | the part does not exist without the whole, like an order line |
| set null | they lose the link | the link was optional |

We ran it in DuckDB 2.0.1: it accepts only the first. If you ask it to delete together, the table is not even created.

The middle column is the one that most needs a conversation. "Delete together" on a central table can take away hundreds of rows belonging to departments nobody consulted. And the history of someone who left often has a legal period for being kept or for being removed. Many times the right answer is none of the three: it is a leaving date in the register, and nothing is deleted today.

## If everyone needs one, someone is in a cycle
A table can point to itself. Each person at the school has a godmother, who is also a person at the school. Someone suggests making this mandatory: `godmother_id INTEGER NOT NULL REFERENCES people (id)`.

::: teorema A mandatory reference to the same table forces a cycle
If, in a finite and non-empty table, every row has a non-null reference to a row of the same table, then there is a sequence of rows $p_1 \to p_2 \to \dots \to p_k \to p_1$, with $k \ge 1$.
:::
::: demonstracao
Start at any row and follow the reference. Since it is never null and always finds a row, you can go on for ever. The table has $n$ rows. Among the first $n+1$ visits, some row appears twice, because there are more visits than rows. The stretch between the two appearances is the cycle.
:::

```svg alt="On the left, four people linked in a chain that returns to one of them; on the right, the same chain ends with a person who has no godmother" legenda="With the mandatory reference, the chain has to loop. Accepting a null at the top lets it end. The yellow dot follows the arrows."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="100" y="24" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">godmother required</text><text x="300" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">empty allowed</text><rect x="62" y="44" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="64.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Ana</text><rect x="262" y="44" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300.0" y="64.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Ana</text><path d="M100 74V84" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M94 81l6 11 6-11z" fill="#a9b7c6"/><path d="M300 74V84" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 81l6 11 6-11z" fill="#a9b7c6"/><rect x="62" y="92" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="112.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Lea</text><rect x="262" y="92" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300.0" y="112.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Lea</text><path d="M100 122V132" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M94 129l6 11 6-11z" fill="#a9b7c6"/><path d="M300 122V132" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 129l6 11 6-11z" fill="#a9b7c6"/><rect x="62" y="140" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="160.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Rute</text><rect x="262" y="140" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300.0" y="160.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Rute</text><path d="M100 170V180" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M94 177l6 11 6-11z" fill="#a9b7c6"/><path d="M300 170V180" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 177l6 11 6-11z" fill="#a9b7c6"/><rect x="62" y="188" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="208.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Mia</text><rect x="262" y="188" width="76" height="30" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="300.0" y="208.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Mia</text><path d="M138 203H168V107H146" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M149 101l-11 6 11 6z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M100 59V203H168V107H138"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M300 59V203"/></circle><text x="100" y="242" fill="#fb8b8b" font-size="15" text-anchor="middle">it must loop</text><text x="300" y="242" fill="#34d399" font-size="15" text-anchor="middle">it can end</text></svg>
```

Two practical consequences. A tree, such as one of job roles or categories, **needs** a row with a null, or one that points to itself. And the first person in the table cannot get in alone: there is nobody to point at yet. We ran this in DuckDB, and it refuses even when both people of a pair arrive in the same statement. The standard allows the check to be deferred to the end of the transaction, and PostgreSQL offers this for foreign keys.

Finiteness did some work in the proof, and it is not a whim. Abiteboul, Hull and Vianu show a case in which keys and inclusions, together, force a third rule to hold in every finite table and do not force it if the table could be infinite [@abiteboul1995, p. 197-198]. One of the exercises rebuilds that case.

The mixture goes further. Chandra and Vardi proved that there is no algorithm that decides, in general, whether a set of functional and inclusion dependencies forces another one to hold [@chandra1985]. A functional dependency is the rule "this value determines that one", the subject of [aula:normal]. When every inclusion involves a single column, there is an algorithm again, with cubic time in the case of finite tables [@cosmadakis1990]. A single-column reference is not only shorter to write. It keeps the schema in a region where a tool can reason on your behalf.

## Three two-way relationships do not make a three-way one
The school needs to store who teaches which instrument in which room. Someone proposes three tables of pairs: who teaches what, what fits where, who uses which room. It even looks tidier.

::: experimento A lesson that never existed
There are three real lessons. The three tables of pairs are taken from them, with no mistake at all. Look at the `existed` column.
```sql rodar
CREATE TABLE lessons (
    teacher VARCHAR, instrument VARCHAR, room VARCHAR
);
INSERT INTO lessons VALUES
  ('Iara', 'guitar', 'blue'),
  ('Iara', 'singing', 'green'),
  ('Bento', 'guitar', 'green');
CREATE TABLE teaches AS
SELECT DISTINCT teacher, instrument FROM lessons;
CREATE TABLE fits AS
SELECT DISTINCT instrument, room FROM lessons;
CREATE TABLE uses AS
SELECT DISTINCT teacher, room FROM lessons;
SELECT t.teacher, t.instrument, f.room,
       EXISTS (
           SELECT 1 FROM lessons AS l
           WHERE l.teacher = t.teacher
             AND l.instrument = t.instrument
             AND l.room = f.room
       ) AS existed
FROM teaches AS t
JOIN fits AS f ON f.instrument = t.instrument
JOIN uses AS u ON u.teacher = t.teacher AND u.room = f.room
ORDER BY t.teacher, t.instrument, f.room;
```
:::

Iara teaches guitar. Guitar fits in the green room. Iara uses the green room. All three sentences are true, and even so Iara never taught guitar in the green room. The original fact had three ends at the same time, and no pair keeps them together.

```svg alt="A triangle with Iara, guitar and green room at the corners; each side is true because of a different lesson and the centre shows a lesson that never happened" legenda="Each side of the triangle comes from a different real lesson. The middle, dashed, is the lesson invented by the join."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M200 58L70 196" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M200 58L330 196" fill="none" stroke="#34d399" stroke-width="3"/><path d="M112 212H282" fill="none" stroke="#f472b6" stroke-width="3"/><rect x="150" y="26" width="100" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="49.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Iara</text><rect x="14" y="194" width="98" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="63.0" y="217.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">guitar</text><rect x="282" y="194" width="106" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="335.0" y="217.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">green room</text><text x="64" y="108" fill="#6aaeff" font-size="15" text-anchor="middle">she teaches</text><text x="64" y="126" fill="#6aaeff" font-size="15" text-anchor="middle">it: true</text><text x="338" y="108" fill="#34d399" font-size="15" text-anchor="middle">she uses</text><text x="338" y="126" fill="#34d399" font-size="15" text-anchor="middle">it: true</text><text x="197" y="250" fill="#f472b6" font-size="15" text-anchor="middle">it fits there: true</text><circle cx="200" cy="150" r="49" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="146" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">this lesson</text><text x="200" y="165" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">never was</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M200 62L70 194L112 212H282L330 194L200 62"/></circle></svg>
```

The test to run with someone who knows the subject is one sentence: "If I know the three pairs, do I know the trio?" If the answer is "it depends on the day", the table has three reference columns. When the pairs *are* independent, the opposite holds, and it is storing the trio that repeats. That other side is in [aula:normal].

## When the thing has no identity of its own
Room 2 exists at three sites. The number 2 only identifies the room **within** a site. Chen already dealt with this case, and the name that stuck is **weak entity**: its key includes the key of another. In tables, it becomes `PRIMARY KEY (site_id, number)`, with `site_id` pointing to `sites`.

More than half of the papers in the study cited above confused this with mandatory participation. One question separates the two ideas. Every enrolment needs a student, and in that sense participation is mandatory. But an enrolment could have its own number and still be recognised without the student. Room 2 without the site cannot be recognised. **Mandatory** says that a link is missing. **Weak** says that the name is missing.

Kent shows where this ages badly. He uses employees' dependants, identified by their name plus the employee's number. If father and mother both work for the company, the child has two identifiers. If one of them leaves, the child's key changes [@kent1979, section 8.2]. Use the borrowed key when the thing really does not outlive the other, like the room and the building.

## A key that describes or a key that only points
A **natural** key is a piece of data that already exists in the world, such as an email address. A **surrogate** is a number created by the system, with no meaning. Kent left a list of questions that still serves to judge a natural identifier: do all things of that type have one? Is it unique across the whole reach of the system, and not only within one department? Can the same thing have two? Can it change? [@kent1979, sections 3.1 and 8.1].

Put three candidates through them. The CPF is the Brazilian taxpayer number:

| candidate | does everyone have it? | unique? | only one per person? | does it change? |
|---|---|---|---|---|
| name and birth date | yes | no | no, spellings vary | yes |
| email address | no, children | not always, families share one | no | yes |
| CPF | no, someone from abroad may not have it | yes, by law | yes, by law | no, by law |

The last row changed in recent years. Brazil's Law 14,534, of 2023, adopted the CPF as the single and sufficient number to identify citizens in the databases of **public services**, and says that it is unique and permanent for each person [@brasil14534, art. 1 and 3]. The argument "the number changes" became weak. Three remain that do not depend on the law: typing errors, people without one, and the fact that it is personal data that would be copied into every table that points to the person. How to handle that data is the subject of [aula:lgpd].

Wieringa and de Jonge recall a limit that holds for any choice: identifying a person can conflict with their privacy, and recognising the right person is a separate problem from giving them a number [@wieringa1995]. For research data, the published recommendation goes the same way: avoid meaning inside the identifier and keep the meaning beside it [@mcmurry2017, lesson 4].

The surrogate has a cost that is rarely counted. It **accepts the duplicate in silence**:

```sql rodar
CREATE TABLE people (
    id INTEGER PRIMARY KEY, name VARCHAR, email VARCHAR
);
INSERT INTO people VALUES
  (1, 'Nina Prado', 'nina@example.org'),
  (2, 'Nina Prado', 'nina@example.org');
SELECT email, count(*) AS records, list(id ORDER BY id) AS ids
FROM people
GROUP BY email
HAVING count(*) > 1;
```

`PRIMARY KEY` kept its promise: there are no two equal numbers. The promise that each person appears once was made by nobody. That is why the safest practice is to use both: the surrogate to point, and a `UNIQUE` on the best natural key, when there is one you trust.

# quebre
## The constraint that left in three stages
Vassiliadis and colleagues gathered the schema history of twenty databases from open-source programs. When they turned to foreign keys, they had a surprise: of 13 content publishing systems, only two used them. Both ended with none [@vassiliadis2019, p. 6 and 15].

One of them left the reason in the comments of the code. First, 22 references went because the column types did not match. Then 10 more, because the tables used different storage engines. The last ones went because something failed and there was no time to investigate. One of them failed because the installer filled the tables in alphabetical order, and the one that pointed came before the one pointed at. Another, because the program stored zero to say "no discussion" [@vassiliadis2019, p. 14-15].

Read those last two reasons again. The constraint was **right** in both. It had found a wrong loading order and a zero pretending to be a reference. The repair was to change the order and to turn the zero into a null. The alarm went out, and the defect stayed.

The authors offer two explanations: people who build the screen with a list of options believe that it already guarantees the data, and the check has a cost they prefer not to pay. Six schemas were studied in depth, all of them open, and the article itself asks for confirmation by other groups [@vassiliadis2019, p. 6 and 15]. Companies' internal databases may differ, for better or for worse.

What it costs to trust only the program, when two people write at the same time, is measured in [aula:agregado].

## Where there is no constraint, keep the test
Analytical databases and files often do not check references. If that is your case, write the check as a query. It looks for **orphans**, rows that point to what does not exist:

```sql rodar
CREATE TABLE students (id INTEGER, name VARCHAR);
CREATE TABLE enrolments (student_id INTEGER, course VARCHAR);
INSERT INTO students VALUES (1, 'Nina'), (2, 'Omar');
INSERT INTO enrolments VALUES
  (1, 'guitar'), (9, 'singing'), (NULL, 'flute'), (0, 'singing');
SELECT e.student_id, count(*) AS row_count
FROM enrolments AS e
WHERE e.student_id IS NOT NULL
  AND NOT EXISTS (
      SELECT 1 FROM students AS s WHERE s.id = e.student_id)
GROUP BY e.student_id
ORDER BY e.student_id;
```

The zero showed up. It is the same zero as in the case above. The null did not, and that is correct: it does not claim any link. What to do with the rows you find, whether to block or set aside, is a decision for [aula:gate].

## Finding lost references helps, and does not decide
An old database arrives with no declared references. Rostin and colleagues propose starting from all the inclusions the data show and then classifying which ones are true references. In a protein database with 2,713 columns, the first stage found 40,415 inclusions, almost all of them meaningless [@rostin2009, p. 2]. A column with the numbers 1 to 5 is contained in any other that runs from 1 to 1,000.

Their classifier uses clues such as similar names, the share of values covered and the size of the tables. It reached a combined accuracy measure above 80% on six databases, often close to 100% [@rostin2009, abstract]. The authors are clear about the limit: inclusion can be computed exactly, and only a person who knows the subject can promote it to a reference [@rostin2009, p. 2]. You can save yourself from reading forty thousand pairs. You cannot save yourself the conversation.

## How many students does the school have?
The music school in the lesson has grown. Ventania School has three sites, and everything in this scene is fictional. On Tuesday the director, Noêmia, asked in a message: "how many students do we have?". It was for a council grant that pays £40 per student towards instruments. The deadline was Friday.

Dalva, from reception, answered 412. Ubirajara, from finance, answered 287. Both answered within five minutes, with confidence, and both took the number from the same table of records.

```sql rodar
CREATE TABLE records (
    id INTEGER PRIMARY KEY, who_plays VARCHAR, who_pays VARCHAR
);
INSERT INTO records VALUES
  (1, 'Tom', 'Selma'), (2, 'Lia', 'Selma'), (3, 'Davi', 'Selma'),
  (4, 'Rosa', 'Rosa'), (5, 'Caio', 'Jurema');
SELECT count(*) AS reception,
       count(DISTINCT who_pays) AS finance
FROM records;
```

For Dalva, a student is whoever walks into the room. Her number decides how many chairs and how many people at reception. For Ubirajara, a student is whoever signs the contract. His number goes to the bank that lent the money for the third site. Selma, who has never played a note, is his student. Her three children are Dalva's students.

```svg alt="The word student in the centre, linked to people walking in on the left, with 412, and to a person with a contract on the right, with 287" legenda="The same word, two entities. Each number was born from the question that department asks every day."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="140" y="22" width="120" height="40" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="47.0" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">“student”</text><path d="M160 62L92 96" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M84 90l6 11 6-11z" fill="#6aaeff"/><path d="M240 62L308 96" fill="none" stroke="#34d399" stroke-width="3"/><path d="M304 90l6 11 6-11z" fill="#34d399"/><circle cx="44" cy="122" r="11" fill="#6aaeff"/><path d="M26 158q0-22 18-22t18 22z" fill="#6aaeff"/><circle cx="90" cy="122" r="11" fill="#c084fc"/><path d="M72 158q0-22 18-22t18 22z" fill="#c084fc"/><circle cx="136" cy="122" r="11" fill="#f472b6"/><path d="M118 158q0-22 18-22t18 22z" fill="#f472b6"/><path d="M20 176h142" stroke="#6aaeff" stroke-width="2"/><text x="91" y="198" fill="#6aaeff" font-size="15" text-anchor="middle">walks into the room</text><text x="91" y="232" fill="#6aaeff" font-size="28" text-anchor="middle" font-weight="700">412</text><circle cx="284" cy="122" r="11" fill="#34d399"/><path d="M266 158q0-22 18-22t18 22z" fill="#34d399"/><rect x="312" y="124" width="46" height="32" rx="4" fill="#f3ead2"/><path d="M318 134h30M318 142h34M318 150h18" stroke="#1d2630" stroke-width="2"/><path d="M240 176h142" stroke="#34d399" stroke-width="2"/><text x="311" y="198" fill="#34d399" font-size="15" text-anchor="middle">signs the contract</text><text x="311" y="232" fill="#34d399" font-size="28" text-anchor="middle" font-weight="700">287</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M160 62L92 96"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M240 62L308 96"/></circle><text x="200" y="150" fill="#fb8b8b" font-size="30" text-anchor="middle" font-weight="700">≠</text></svg>
```

Lorena, who looks after the database, opened the records before taking a side. She found a third thing. Thirty-one children appeared twice, because the record from the trial lesson was never linked to the one from the enrolment. The people who play numbered 381. **Neither number would do for the grant**, and last year's had been sent with the same defect.

### What each of them stood to lose
Dalva created new records because the screen demanded the document of the person who pays, and at a trial lesson nobody has it to hand. She was not careless. She had a queue. There is a similar trace in the study of voters: 14% of the vote records had a birthday on the first of the month, when chance would give about 3%. The authors say that the first of the month is sometimes entered in place of a missing date [@goel2020, p. 459]. A mandatory field that the person cannot fill in does not bring the data. It brings a value that gets through.

Ubirajara had another reason to leave things alone. When the bank asks, his number has to match last month's, or someone telephones.

And there was something nobody said out loud. A `people` table, with each person once, would settle the question. Lorena proposed it. Both agreed at once, and each explained why the other should look after it. Whoever looks after it takes the "my name is wrong" calls, and neither department had an hour to spare for work that mostly benefits the other.

### The choice, at two speeds
For Friday, Lorena did not repair the database. She wrote one line and asked all three to sign beneath it: "**Player**: a person with at least one lesson attended in the past 60 days, counted once. **Payer**: a person with an open contract". The word *student* left the reports. The grant spoke of people served, so the first number applied.

This cost money and some embarrassment. It meant $31 \times 40 = 1{,}240$ pounds less in the application, and Noêmia had to write to the council that the previous year's number was too high. She asked whether they could correct it "only from now on". They could. Lorena replied that, if the council compared the two years, it would see a fall that never happened, and the explanation would come late. The notice went with the application.

For later, the `people` table was built with ownership **shared out by column**. Name and birth date belong to reception, which sees the person. Document and contract belong to finance, which sees the paper. Lorena answers for the rule that prevents the duplicate, and not for the content. The trial lesson no longer asks for a document, and with that reception won back the time it would spend linking the records.

The price fell on Ubirajara. He had to explain to the bank why the report was now called "payers", with the same number and another name. And ownership by column has a known weak spot: if the mother marries and changes her name on the contract, two departments need to talk. They agreed what to do in that case. They did not remove it.

Remember Chen: whoever administers defines what counts as an entity. And Simsion and colleagues: requirements are negotiated. At Ventania, the definition had already been made, twice, by people who did not know they were defining anything.

::: exercicio Write the missing definition
A network of libraries wants to know how many **readers** it has. The front desk counts people who got a card (9,200). The collection counts people who borrowed a book in the year (3,100). The children's section counts children who come to story time and have no card (about 600). The council department will use the number to decide the Saturday opening hours. Write in up to eight lines: the definition you propose, what it leaves out and who loses by it.
:::
::: solucao
One version: "To decide on Saturdays, I propose **visitor**: a person who was in a branch at least once in the past three months. It leaves out the unused cards and people who read only through the app. The front desk loses: the public number falls from 9,200 to something we do not know yet, and it looks like failure. So I will publish both, with name and date, and explain the change beforehand. Children at story time come in through a head count, without names, because we do not need to identify them to decide opening hours. 'Reader' leaves the report, because each department uses the word for a different thing."

**Marking, from 0 to 5.** Ties the definition to the decision it will serve (1). Can be checked, with a time window (1). Says what is left out (1). Recognises who loses and how to tell them (1). Does not collect personal data the decision does not need (1).
:::

**One step up.** A principal notices that the question "how many students?" was asked for four years without the rest of the sentence, "in order to decide what?", and starts asking for it before answering. A director looks at herself. Noêmia praised whoever answered quickly, and she got two numbers in five minutes. The answer she needed was "it depends on the grant, give me an hour", and nobody at Ventania thought they could say that.

# agora
## Exercises, from the counter to the qualifying exam
::: exercicio The same table, three rules
The table `loans(book, reader, borrowed, returned)` records loans by day. Give the candidate key in each case: (a) each book goes out at most once a day; (b) the book may go out and come back several times on the same day, but never twice with the same reader on the same day; (c) nothing stops the same reader from taking the same book twice in a day.
:::
::: solucao
(a) `(book, borrowed)`. (b) `(book, reader, borrowed)`. (c) No set of the first three columns will do. Something more must be recorded, such as the time or a loan number.

Today's rows may be identical in all three cases. The answer comes from the rule, and not from the table. Notice that `returned` does not help: it is null while the book is out.
:::

::: exercicio What deleting costs
A table `customers` has 500 thousand rows, and `orders`, 8 million, with a reference to `customers` and no index on it. How many comparisons does it take to clear out a thousand customers with no orders? And with an index? Does the fact that these customers have no orders change the sum?
:::
::: solucao
Without an index, each deletion scans `orders` until it finds someone or reaches the end: $1{,}000 \times 8{,}000{,}000 = 8$ billion comparisons. With an index, there are a thousand lookups.

Having no orders makes it **worse**. When an order exists, the scan can stop at the first one. When none exists, it has to go to the end to be sure of the absence.
:::

::: exercicio Is the ceiling reached?
The theorem says that there are at most $\binom{n}{\lfloor n/2 \rfloor}$ candidate keys. Build a table in which that number appears, for any $n \ge 2$, and check it with a program.
:::
::: solucao
Let $k = \lfloor n/2 \rfloor$. Start with a row of zeros only. For each group $S$ of $k-1$ columns, add a row with zero in the columns of $S$ and a new number, used nowhere else, in the others.

The row for $S$ agrees with the row of zeros exactly on $S$. Two added rows, for $S$ and $T$, agree on $S \cap T$, which is smaller. So a set $X$ of columns fails as a key if, and only if, it fits inside some $S$, that is, if it has at most $k-1$ columns. The candidate keys are all the sets of $k$ columns, and there are $\binom{n}{k}$ of them.
```python rodar
from itertools import combinations
from math import comb


def table(n):
    k = n // 2
    rows = [[0] * n]
    for i, fixed in enumerate(combinations(range(n), k - 1), 1):
        rows.append([0 if c in fixed else i for c in range(n)])
    return rows


def keys(rows, n):
    found = []
    for size in range(1, n + 1):
        for g in combinations(range(n), size):
            distinct = len({tuple(r[c] for c in g) for r in rows})
            extra = any(set(a) <= set(g) for a in found)
            if distinct == len(rows) and not extra:
                found.append(g)
    return len(found)


for n in (4, 5, 6, 7):
    t = table(n)
    print(f"{n} columns, {len(t):>2} rows: {keys(t, n):>2} keys, ceiling {comb(n, n // 2)}")
```
:::

::: exercicio Counting settles what logic does not
A finite table $R(A, B)$ obeys two rules: each value of $A$ appears with a single value of $B$, and every value of $A$ also appears in column $B$. Prove that every value of $B$ appears in column $A$. Then show an infinite table in which this fails.
:::
::: solucao
Call the numbers of distinct values in the two columns $a$ and $b$. By the first rule, each value of $A$ leads to one value of $B$, and every value of $B$ comes from some row, so $b \le a$. By the second, the values of $A$ are among those of $B$, so $a \le b$. Therefore $a = b$. A finite set contained in another of the same size is equal to it, and the two columns have the same values.

In the infinite version, use the rows $(1,0), (2,1), (3,2), \dots$ Each $A$ has one $B$, and every value of $A$ appears in $B$, but zero is only in $B$. The step that breaks is "same size, therefore equal". The result and the counterexample are from Abiteboul, Hull and Vianu [@abiteboul1995, p. 198].
:::

::: exercicio Qualifying level: merging two people
It turns out that people 1 and 2 are the same Nina. Both have an enrolment in guitar. Nine tables from four departments point to `people`.
1. Write the query that shows the enrolments already unified, without deleting anything.
2. Say what is lost by changing 2 to 1 in every table and deleting person 2.
3. Propose a design in which the merge can be undone, and state the price.
:::
::: solucao
**1.** A `merges` table stores who goes and who stays. The query swaps the number while reading and groups, because the two guitar enrolments become one.
```sql rodar
CREATE TABLE enrolments (
    person_id INTEGER, course VARCHAR, since DATE
);
INSERT INTO enrolments VALUES
  (1, 'guitar', DATE '2026-02-10'),
  (2, 'guitar', DATE '2026-03-05'),
  (2, 'singing', DATE '2026-03-05'),
  (3, 'singing', DATE '2026-02-01');
CREATE TABLE merges (goes INTEGER PRIMARY KEY, stays INTEGER NOT NULL);
INSERT INTO merges VALUES (2, 1);
SELECT coalesce(m.stays, e.person_id) AS person, e.course,
       min(e.since) AS since, count(*) AS rows_joined
FROM enrolments AS e
LEFT JOIN merges AS m ON m.goes = e.person_id
GROUP BY person, e.course
ORDER BY person, e.course;
```
**2.** You lose the ability to separate them. If it later turns out that they were mother and daughter with the same name, nobody knows which enrolment was whose. The copies fail too: reports, files and other departments that kept the number 2. And the change hits the key `(person, course)`, because guitar already exists for 1. Someone has to decide which date stays, and that is a rule of the subject, not of the database.

**3.** Keep the original rows and the merges table, with date, reason and who decided. The number 2 is never reused. Undoing means deleting one row from `merges`. The price: every read goes through one more join, and a query that forgets it counts two Ninas. A view with the person already resolved reduces the risk. Chained merges, 3 into 2 and 2 into 1, need a rule: either `stays` always points to the final number, or the query follows the chain.

**Marking.** An answer that deletes person 2 and does not mention the copies outside the database earns half at most. A complete answer says who has the authority to declare that two people are one.
:::

## A research plan that fits in four weeks
**Question.** In a database you are allowed to read, how many references really exist, how many are declared, and how many of the undeclared ones have orphans?

**Method.** List the declared references in the catalogue. Compute the inclusions between columns of the same type, on a sample if it is large. Ask two people from different departments to classify each candidate, without talking to each other, as a reference, a coincidence or don't know. Measure how much they agree. Only then run the search for orphans.

**Data and authorisation.** Ask for access in writing, and work with counts. There is no need to copy values.

**Threats to validity.** One database is one case. Violated references do not show up as an exact inclusion, and those are the ones of most interest: accept a small proportion of failures and say which one you used.

**What would change the conclusion.** If the undeclared ones have as few orphans as the declared ones, declaring protects less than this lesson supposes, in that database.

# lembrar
## What is proof, what is measurement and what is choice
- **Proved.** A table has at most $\binom{n}{\lfloor n/2 \rfloor}$ candidate keys. A mandatory reference to the same table forces a cycle. In general, there is no algorithm that reasons about functional and inclusion dependencies together.
- **Measured, in specific contexts.** The same name and birth date belonged to different people in 97% of the matching votes of one election. Of 13 open publishing systems, two had foreign keys, and lost them. Students get three-way relationships wrong far more than entities.
- **Choice.** What counts as an entity, which key is the primary one, what happens on delete, and what the word *student* means.

**How far we read.** Of the works in this lesson, five were read only in the abstract: the one on modelling practitioners, the one by Parsons and Wand, the one by Wieringa and de Jonge, and the two proofs about inclusion dependencies. For the first, we saw passages of the abstract in the search results.

::: debate Natural or surrogate key?
**Natural**, say those who follow the theory closely. The key should identify the thing, and an invented number identifies nobody outside the system. The surrogate hides the duplicate, as Nina's example showed.

**Surrogate**, say those who have already changed a key in nine tables. Kent observes that the key needs to be a fact that does not change, because changing it means changing every place that uses it [@kent1979, section 8.1].

The two positions answer different questions. The natural key answers "is it the same person?". The surrogate answers "where do I point?". A system needs both answers. The common mistake is to create the number and think that the first question has been answered.
:::

## Open problems and how to attack them
::: aberto Can a language model design the schema?
Researchers at the Federal University of Campina Grande, in Brazil, asked two language models to create schemas from texts about a hospital, with three ways of asking and three levels of difficulty. The schemas came out clear, well presented and incomplete: in the best configuration, the average completeness score was 33 out of 100. One configuration scored 100 for clarity and zero for completeness. The differences between configurations were not statistically significant [@siqueira2026, p. 9-10].

The zero is the warning for anyone who reviews. **A clean drawing is no sign that nothing is missing.** **Question:** which human review finds the omissions in the least time? **Method:** give the same schema to groups with different scripts, one of them with the four questions about each relationship. **Threat:** models change quickly, and the study is still under review.
:::
::: aberto Keys when values are missing
A primary key forbids nulls. SQL's uniqueness constraint accepts them and stops checking the rows that have them. Köhler, Link and Zhou propose a middle way, the **certain key**: one that would still hold whatever value was hidden in each null. In 130 public tables, they found 43 of these with a null column, against 87 keys without nulls [@kohler2015, p. 1127-1128]. The authors regard the result as qualitative, because many of those keys may be chance. **Question:** how many real tables gave up the key because of one field that is sometimes missing? **Would change the conclusion:** if there were almost always a complete field beside it, the proposal would have little use.
:::
::: aberto Who defines the entity, and with what effect
In this search we did not find a study comparing organisations where the definition of "customer" or "student" was written and signed with others where it was not. **Method:** follow, for six months, how many times two different numbers reach a decision. **Threat:** people who write definitions may already be better organised in everything.
:::

## For Monday
Choose the most important table you use. Write a sentence starting with "each row is...". Show the sentence to someone from another department and ask what was left out. Then look for duplicates by the natural key, and not by the number.

To go on, read Codd's paper up to section 1.4, and Kent's, which lists with short examples everything a table cannot say. The natural next stop is [aula:normal], which takes a schema with the right entities and looks for facts stored twice. When the word changes meaning between whole departments, the subject becomes [aula:linguagem].
