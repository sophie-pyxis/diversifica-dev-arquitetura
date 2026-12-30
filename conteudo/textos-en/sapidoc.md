# ideia
## The document is one thing, and its history is another
The three parts of an IDoc are usually drawn stacked, like the floors of a building. The drawing hides a difference. Two parts travel, and the third stays.

::: definicao An IDoc, for this lesson
An IDoc is a triple $(C, D, S)$.

- $C$, the **control**, is a single record: document number, format, subject, who sends, who receives.
- $D$, the **data**, is an ordered list of segments. Each has a number, a name and, where there is one, a parent segment.
- $S$, the **status**, is a list that only grows. Each line says what happened and when.
:::

SAP's documentation confirms the format: three tables in the database, one per part, and a control record that is the same for every type. It adds that the status **does not go along** when the document travels; if someone needs it on the other side, it goes in a separate transmission [@sapbapiidoc]. So your program won't find the answer to "has this been posted already?" in the file. Whoever did the posting is the one who knows.

The control also holds a copy of the last status [@sapbapiidoc]. That is handy for listing documents, and not enough to understand a case. "Posted" on the cover doesn't tell you that it stopped twice before.

## A format made of letters
In an IDoc there are no numbers and no dates. **There are only characters** [@saplib46]. The field with `5.000` is a text of five characters that somebody agreed to read as five. The reader has to bring the agreement from outside: which sign separates decimals, how many places, which unit.

Each segment carries a short header and a field of up to **1,000 characters** with the data [@saplib46; @msformato]. The segment's name says how to slice those thousand positions. The XML in the short part is another suit of clothes on the same body: tags take the place of positions.

Two names get mixed up. The **message type** says what the subject is, such as an order. The **IDoc type** says what the shape is. One shape may serve more than one subject: SAP's example is `ORDERS01`, which carries both the order and its confirmation [@sapbapiidoc]. A program that decides what to do by looking only at the shape may pick jars for a confirmation.

## "Process once" can mean three things
The phrase in this lesson's title looks like one promise. It hides three, each stronger than the last.

1. **Receive once.** The transport doesn't deliver the same transmission again.
2. **Run once.** The posting program doesn't run again for the same document.
3. **Cause once.** The shop's purchase becomes one order, and only one, whatever happens on the way.

The warehouse cares only about the third. The first two are means, and neither of them guarantees it.

::: definicao Idempotent receiver
Let $E$ be the receiver's state and $r(E, m)$ the state after handling message $m$. The receiver is idempotent if handling $m$ again, at any later moment, changes nothing else that matters: $r(r(E,m),m) \equiv r(E,m)$, and the same with other messages in between.
:::

The $\equiv$ sign deserves a reading. The program in the short part notes "repeat, ignored", so the state does change. What doesn't change is what matters, the jars. **Choosing what counts as equal is a business decision**, and it ought to be written down.

Hohpe and Woolf give two ways to get there: remember what has already been seen, or phrase the message so that repeating it does no harm, such as "the balance is 110" instead of "add 10" [@hohpewoolf2003, p. 529, 531]. A purchase order is of the second kind only in appearance. "I want 7 jars" may be the same wish said twice, or two equal wishes. The sentence doesn't tell them apart, and that is where this lesson lives.

## Who should recognise a repeat
The answer is more than forty years old. Jerome Saltzer, David Reed and David Clark examined functions that people tend to ask of the network, and showed that some of them can be completed only at the ends. Suppressing duplicates is one of the examples. Even if the network removes every copy it makes itself, the **application** may create one, by trying again after a doubt. To the network, the two are different messages [@saltzer1984, p. 6].

That is the new label of the short part, described in 1984. An integrator that promises single delivery tells the truth about what it sees. The purchase repeated under another number is beyond its reach.

The argument has a limit that the authors discuss too: doing part of the work lower down may pay for itself in performance [@saltzer1984, p. 4]. An integrator that stops most of the repeats spares the receiver's database. It helps. It is no substitute.

## What belongs to the neighbouring lessons
The repeat key in an API is in [aula:idem]. The publisher that doesn't lose notices is in [aula:outbox], and the queue of what failed, in [aula:dlq]. Choosing between RFC, IDoc, OData and events was the previous lesson, [aula:sapinterface]. What stays here is the document: reading its shape, its tree and its history, and deciding which equality protects the warehouse.

# imagine
## What the laboratory knows and the label doesn't say
The blood tube shows the three parts well. It also shows the limit of each.

A new label on the same blood fools the conveyor, and it doesn't fool a person who reads the doctor's request: same patient, same test, taken ten minutes apart. She gets suspicious. **Suspicion** is what the program lacks, and "Break it on purpose" teaches it to be suspicious at a cost.

The analogy fails at one point. Two tubes from the same person, on the same day, may be right: a glucose curve calls for several. The laboratory knows because the request says "curve". In the shop, whoever buys 7 jars on Monday and 7 more on Monday afternoon doesn't write down why.

# preveja
## A point is worth three noughts
Whoever answered 7,000 read `5.000` with the eyes of a country that marks thousands with a point, as Brazil does. It wasn't carelessness; it was the wrong agreement, brought in from outside. The same mistake the other way round turns five thousand jars into five.

The danger is that neither of them fails. `float("5.000")` returns 5.0 with the same confidence in both situations. A cheap defence uses what the business knows: what was the largest quantity of this item in a year? A value a thousand times larger or smaller than usual isn't proof of an error. It is a reason for a person to look before the lorry leaves.

## "Electronic means fewer repeats"
It is an almost universal prediction: replacing paper with a system puts an end to the double order. One hospital measured it.

Tosha Wetterneck and colleagues counted duplicate prescriptions in two intensive care units, before and after electronic ordering, over about 4 thousand patient-days on each side. The new system even had a **duplicate alert**. The duplicates went from **48 to 167** [@wetterneck2011]. Among the factors they point to: two people prescribing within minutes of each other, shift changes, a screen that didn't show what had already been ordered, and an alert that went off by mistake so often that it lost its worth.

It is a single hospital, compared before and after, and we read the abstract. A prescription isn't an order for honey. What carries over is the mechanism: the system made **repeating** as quick as ordering, and the warning about repeats turned into noise.

## "If the number is unique, there is no repeat"
The document number is unique because whoever creates it doesn't use it twice. That guarantees that two documents will never have the same number. It doesn't guarantee the reverse, that two **intentions** will never share a number, or that one intention will have only one. "Line by line" shows where each number fails.

# rodar
## Cutting at the right column
Before XML, IDocs travelled as lines of text in fixed positions, and many still do. SAP published the list of fields in the data record, with the size of each [@sapforma46]. The program builds and reads a line with those widths.

```python rodar
WIDTHS = [
    ("table", 10),
    ("client", 3),
    ("document", 16),
    ("number", 6),
    ("segment", 10),
    ("parent", 6),
    ("level", 2),
    ("blank", 2),
    ("data", 1000),
]


def write(**fields):
    return "".join(str(fields.get(name, "")).ljust(size) for name, size in WIDTHS)


def read(line):
    record, start = {}, 0
    for name, size in WIDTHS:
        record[name] = line[start : start + size].strip()
        start += size
    return record


line = write(
    client="100",
    document="0001".zfill(16),
    number="000003",
    segment="E1EDP01",
    parent="000001",
    level="02",
    data="000010   5.000",
)
r = read(line)
before = len(line) - 1000
print(len(line), "positions; the data start at", before + 1)
print(r["segment"], "| item", r["data"][:6], "| parent", r["parent"])
crooked = line[1:]
print("without the first letter:", read(crooked)["segment"])
```

That is 55 positions of header and 1,000 of data. The last line is the lesson: one letter missing at the start, and **everything** moves along one place. The segment becomes `1EDP01   0`, a name that doesn't exist, and that is luck. Between two fields of digits that touch, the same loss passes a digit from one to the other. The result is still a number, and nobody complains.

Two rules follow. Check the length of the line before you slice it. And be wary of whoever "trims spaces" along the way: in fixed positions, a space is data. Microsoft warns, in the documentation for its connector, that SAP sends the record **without** filling in the 1,000 spaces at the end [@mslogic]. A short line may be perfect. A line that is too long never is.

::: limite The widths change with the release
The list used here comes from the documentation of an old release, 4.6C, and repeats that of a newer release of another product. More than one record layout is in use; segment names, for example, became longer in release 4 [@msformato]. At work, ask for the description of **your** partner's format and keep it beside the program.
:::

## The tree shows up by two routes
Item 10 has a due date. So does item 20. In the file, they are five lines in a row. Who says that the second due date belongs to item 20?

The record answers in two ways: it carries the segment's **level** and its **parent's number**. The documentation describes them and says that neither is compulsory on the way in [@sapforma46]. It looks like redundancy. It is a check for free.

::: teorema The level is enough to rebuild the tree
Consider a list of segments in which each parent comes before its children, and the descendants of a segment all come straight after it. If the first level is 1 and the level never goes up by more than one at a time, there is a single forest with those levels. The parent of each segment of level $n > 1$ is the last earlier segment of level $n-1$.
:::
::: demonstracao
Take a segment $x$ of level $n > 1$. Its parent has level $n-1$ and comes earlier. Let $p$ be the last segment of level $n-1$ before $x$. Suppose the parent were another one, $q$, earlier than $p$. The descendants of $q$ form a continuous block that starts straight after $q$ and includes $x$, so it includes $p$, which lies between the two. But $p$ has the same level as $q$, and a descendant has a higher level. Contradiction. So the parent is $p$, and the tree is unique.

$p$ exists: the level starts at 1 and goes up one at a time, so, to reach $n$, the list passed through $n-1$.
:::

```python rodar
def parents_from_level(segments):
    latest, parents = {0: 0}, {}
    for number, name, level, _ in segments:
        if level - 1 not in latest:
            raise ValueError(f"{name} {number}: skipped a level")
        parents[number] = latest[level - 1]
        latest = {n: s for n, s in latest.items() if n < level}
        latest[level] = number
    return parents


# number, name, level, declared parent
order = [
    (1, "header", 1, 0),
    (2, "item 10", 2, 1),
    (3, "due date", 3, 2),
    (4, "item 20", 2, 1),
    (5, "due date", 3, 2),
]
computed = parents_from_level(order)
for number, name, level, declared in order:
    right = computed[number] == declared
    print(
        "   " * level + name,
        "" if right else f"<- says its parent is {declared}, sits under {computed[number]}",
    )
```

The last due date says it belongs to item 10 and sits under item 20. One of two mistakes happened: somebody copied the line and forgot to change the parent, or somebody moved the line. The program doesn't know which. It knows that it **must not choose**. If item 10 is due tomorrow and item 20 next week, the wrong choice makes the shop's order late.

```svg alt="Five segments in a tree; the fifth, a due date, sits under item 20, and a dashed arrow says its parent is item 10" legenda="Solid line: the tree from the levels. Dashed line: the parent that segment 5 declares. The two disagree, and the document stops."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M34 48V175H60" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M34 79H60" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M80 96V127H106" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M80 192V223H106" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="14" y="14" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="79" y="36" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">1 header</text><rect x="60" y="62" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="125" y="84" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">2 item 10</text><rect x="106" y="110" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="171" y="132" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">3 due date</text><rect x="60" y="158" width="130" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="125" y="180" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">4 item 20</text><rect x="106" y="206" width="130" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="171" y="228" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">5 due date</text><path d="M236 223H268V79H194" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M202 73l-8 6l8 6" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="278" y="140" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">says it is</text><text x="278" y="160" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">child of 2</text><text x="278" y="206" font-size="15" text-anchor="start" fill="#94a3b8" font-weight="400">it sits</text><text x="278" y="226" font-size="15" text-anchor="start" fill="#94a3b8" font-weight="400">under 4</text></svg>
```

## What the shape guarantees and what it can't see
SAP's documentation gives an example of a type definition: one header; then one or more items; each item with 1 to 99 subitems and, optionally, up to 9,999 texts; at the end, a closing segment [@saplib46]. That is a grammar. One letter per segment, and it fits in a regular expression.

```python rodar
import re

letter = {"header": "H", "item": "I", "subitem": "S", "text": "T", "closing": "C"}
shape = re.compile(r"H(IS{1,99}T{0,9999})+C")


def fits(names):
    text = "".join(letter[n] for n in names)
    return bool(shape.fullmatch(text))


good = ["header", "item", "subitem", "text", "item", "subitem", "closing"]
cases = {
    "complete": good,
    "text before the subitem": ["header", "item", "text", "subitem", "closing"],
    "without the closing": good[:-1],
    "one whole item missing": good[:4] + good[-1:],
}
for name, names in cases.items():
    answer = "passes" if fits(names) else "refused"
    print(f"{name:<25}", answer)
```

The fourth line is the frightening one. The document lost a whole item, and the check **passes**.

::: teorema No check of the shape notices an item that vanished
If the type definition accepts $k$ items and also accepts $k-1$, then no program that looks only at the shape can tell a document of $k-1$ items from a document of $k$ items that lost one on the way.
:::
::: demonstracao
Both are the same sequence of segments. A program that looks only at the sequence gives the same answer to the two.
:::

The proof is two lines long, and the consequence is large. SAP's syntax check exists and is switched on partner by partner [@sapbapiidoc; @saperro46]. Switched on, it catches the segment missing from the shape. It doesn't catch the jar missing from the order.

The remedy is extra information, put there by whoever sends: a total in the closing, with the number of items and the sum of the quantities. The receiver does the sum again. The closing in SAP's example is there to accumulate.

Murata, Lee, Mani and Kawaguchi studied the languages that describe XML documents and sorted them into classes, according to how much they can demand. In the most restricted class, each element name has **one** definition, anywhere in the tree. The price is not being able to say "the text inside an item is different from the text inside the header". The gain is that each document has a single interpretation, and checking is done in one pass [@murata2005, p. 6-7, 18 of the manuscript]. An IDoc type in which each segment has only one layout falls in that class. That link is the lesson's own.

# linhas
## Which equality recognises a purchase
Line 11 asks "has this number been here before?". There are at least four candidate numbers, and each answers a different question.

| Key | Who creates it | What it identifies |
|---|---|---|
| sending number (transaction) | the program that transmits | an attempt at delivery |
| `DOCNUM` | the system that generates the IDoc | a document |
| partner plus `BELNR` | the person or system that buys | a purchase |
| digest of the content | the receiver | an equal text |

To compare keys, you can say exactly what getting it right means. Each arrival $x$ was born of a real purchase, $v(x)$. A key is a function $k(x)$. The program posts the first arrival for each value of $k$ and ignores the others.

::: teorema The two halves of a good key
For any set of arrivals, in any order:

(a) the program never posts the same purchase twice if and only if $v(x)=v(y)$ implies $k(x)=k(y)$;

(b) the program never loses a purchase if and only if $k(x)=k(y)$ implies $v(x)=v(y)$.
:::
::: demonstracao
(a) If the same purchase always has the same key, its second arrival finds the key already seen and is ignored. The other way round, if two arrivals have the same purchase and different keys, the sequence $x, y$ posts both.

(b) Suppose an equal key implies an equal purchase. If $y$ was ignored, there was an earlier $x$ posted with the same key, hence from the same purchase, and the purchase wasn't lost. The other way round, if $x$ and $y$ have the same key and different purchases, the sequence $x, y$ loses the purchase of $y$.
:::

A key that is too **fine**, that separates what is equal, posts twice. A key that is too **coarse**, that joins what is different, loses purchases. The only one that is always right is the one that separates exactly as the purchases do.

```python rodar
# (sending, document, order, content, real purchase)
arrivals = [
    ("t1", "0001", "ORD-77", "7 jars", "A"),
    ("t1", "0001", "ORD-77", "7 jars", "A"),  # technical resend
    ("t2", "0002", "ORD-77", "7 jars", "A"),  # rebuilt from zero
    ("t3", "0003", "ORD-78", "7 jars", "B"),  # another purchase
    ("t4", "0004", "ORD-79", "9 jars", "C"),
]
keys = {"sending": 0, "document": 1, "order": 2, "content": 3}
print("key          posts  doubled  purchases lost")
for name, column in keys.items():
    seen, posted = set(), []
    for arrival in arrivals:
        if arrival[column] not in seen:
            seen.add(arrival[column])
            posted.append(arrival[4])
    doubled = len(posted) - len(set(posted))
    lost = len({a[4] for a in arrivals} - set(posted))
    print(f"{name:<11}{len(posted):>7}{doubled:>9}{lost:>16}")
```

Sending and document are fine: each posts one purchase twice. Content is coarse: it swallows purchase B, which was a second purchase of 7 jars. The order number gets both sides right, **in this set**. It goes on being right as long as the partner doesn't reuse numbers and each change comes with another mark. Both conditions are in the architecture block of the short part, and now they have a name: the first protects half (b), and so does the second.

```svg alt="Five arrivals, three of purchase A, one of B and one of C; the document key splits A into two groups, the order key forms three right groups and the content key joins A and B" legenda="Each box is one value of the key, and only the first ball in the box is posted. Look for the same letter in different boxes, and for different letters in one box."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">document</text><text x="386" y="28" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">fine: posts A twice</text><rect x="14" y="38" width="144" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="164" y="38" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="239" y="38" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="314" y="38" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="48" cy="58" r="14" fill="#6aaeff"/><text x="48" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="123" cy="58" r="14" fill="#6aaeff"/><text x="123" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="198" cy="58" r="14" fill="#6aaeff"/><text x="198" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="273" cy="58" r="14" fill="#facc15"/><text x="273" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">B</text><circle cx="348" cy="58" r="14" fill="#c084fc"/><text x="348" y="64" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">C</text><text x="14" y="108" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">order</text><text x="386" y="108" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">gets it right</text><rect x="14" y="118" width="219" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="239" y="118" width="69" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="314" y="118" width="69" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="48" cy="138" r="14" fill="#6aaeff"/><text x="48" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="123" cy="138" r="14" fill="#6aaeff"/><text x="123" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="198" cy="138" r="14" fill="#6aaeff"/><text x="198" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="273" cy="138" r="14" fill="#facc15"/><text x="273" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">B</text><circle cx="348" cy="138" r="14" fill="#c084fc"/><text x="348" y="144" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">C</text><text x="14" y="188" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">content</text><text x="386" y="188" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">coarse: loses B</text><rect x="14" y="198" width="294" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="314" y="198" width="69" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="48" cy="218" r="14" fill="#6aaeff"/><text x="48" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="123" cy="218" r="14" fill="#6aaeff"/><text x="123" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="198" cy="218" r="14" fill="#6aaeff"/><text x="198" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">A</text><circle cx="273" cy="218" r="14" fill="#facc15"/><text x="273" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">B</text><circle cx="348" cy="218" r="14" fill="#c084fc"/><text x="348" y="224" font-size="16" text-anchor="middle" fill="#0b1220" font-weight="700">C</text></svg>
```

A digest of the content has one good use: comparing two arrivals **of the same purchase**. Equal key and equal content is a repeat. Equal key and different content is a change or a mistake, and calls for a person. That is what the repair in the short part does.

::: debate Is it a good idea to use the order number as the key?
Hohpe and Woolf advise against it. Their example: one day the business starts to accept amendments, which arrive with the **same** order number. The key that protected against repeats now blocks genuine changes. A single field, they say, shouldn't carry two meanings [@hohpewoolf2003, p. 530-531].

The documentation of SAP's integrator does the opposite in one of its scenarios: when the protocol carries no identifier, it tells you to derive one from a business number, such as the booking reference, on the assumption that it is unique [@sapduplica].

The two positions fit together if each key keeps to its role. The sending number recognises the attempt. The order number recognises the purchase. A version, or the date of the change, says which content holds. The mistake Hohpe and Woolf point to is saving on the third.
:::

## "Before the effect" means in the same transaction
Line 15 gives a warning: if the program crashes between adding and noting, the effect exists and the note doesn't. Reversing the order swaps the defect: it notes, crashes, and the purchase is lost as "already seen". There is no good order. The two things have to happen together.

The program uses a real database, SQLite, which comes with Python. The unique key lives **in the database**, and the crash is deliberate.

```python rodar
import sqlite3


def database():
    d = sqlite3.connect(":memory:", isolation_level=None)
    d.execute("create table purchase (partner, number, jars, unique (partner, number))")
    d.execute("create table picking (number, jars)")
    return d


def post(d, partner, number, jars, crash=False):
    d.execute("begin")
    try:
        d.execute("insert into purchase values (?, ?, ?)", (partner, number, jars))
        if crash:
            raise RuntimeError("crash")
        d.execute("insert into picking values (?, ?)", (number, jars))
        d.execute("commit")
        return "posted"
    except sqlite3.IntegrityError:
        d.execute("rollback")
        return "already there"
    except RuntimeError:
        d.execute("rollback")
        return "crashed, nothing stayed"


d = database()
print(post(d, "CHAIN", "ORD-77", 7, crash=True))
print(post(d, "CHAIN", "ORD-77", 7))
print(post(d, "CHAIN", "ORD-77", 7))
print("jars:", d.execute("select sum(jars) from picking").fetchone()[0])
```

The first attempt crashes after noting and before picking. Undoing the transaction takes the note with it, and the second attempt works. The third hits the uniqueness rule. Notice that the program doesn't ask "is it there already?" before writing. It tries to write and lets the database answer. With two copies of the program running at the same time, a question asked beforehand may get "no" in both; the database's rule accepts only one. Why that happens is in [aula:corrida].

The documentation of SAP's integrator says the same in other words: the check for duplicates should sit as close as possible to whoever uses the data and, preferably, in the same transaction as the write. When it sits somewhere along the way, a small risk remains that can't be removed, that of the lost confirmation [@sapnaoidem]. Ramalingam and Vaswani gave the idea a form that can be proved: they defined what it is to be correct in spite of crashes and repeated requests, and built the guarantee **without** coordination between databases, using local transactions [@ramalingam2013]. We read the abstract.

## The memory in the middle has a deadline and a size
If you use the integrator, two lines of its documentation are worth reading, because they change the design. When it translates the source identifier into an SAP identifier, it keeps that translation for **90 days**. And it considers only the **first 120 characters** of the source identifier [@sapidocadapter]. The program imitates both rules.

```python rodar
class Map:
    def __init__(self, days=90, letters=120):
        self.days, self.letters = days, letters
        self.kept, self.upcoming = {}, 1

    def target(self, source, day):
        key = source[: self.letters]
        number, since = self.kept.get(key, (None, None))
        if number is None or day - since > self.days:
            number = self.upcoming
            self.upcoming += 1
            self.kept[key] = (number, day)
        return number


ids = Map()
print("same order, days 0, 89 and 91:", [ids.target("ORD-77", day) for day in (0, 89, 91)])
address = "chain/" + "very-distant-branch/" * 6
print("two orders, long name:", [ids.target(address + o, 0) for o in ("ORD-1", "ORD-2")])
print("with the order in front:", [ids.target(o + address, 0) for o in ("ORD-1/", "ORD-2/")])
```

In the first line, a resend 91 days later gets a new identifier and stops being a repeat. It seems unlikely, until someone reprocesses an archived file to close an audit. In the second, two **different** orders get the same identifier, because their names differ only after character 120. It is the theorem's coarse key, created by a limit on size: the second purchase vanishes.

Put the part that varies at the beginning, and keep your own memory for longer than anyone may resend. OData's specification for repeats draws the same conclusion from the other side: a server that has already forgotten **refuses** the old request rather than take the risk [@odatarepete, section 3.1.2]. Aroeira's notes last 400 days. After that, a document with an old date should stop for a person, and not pass for a new one.

## A genuine change can arrive out of order too
The chain orders 7 jars, changes it to 12 and cancels. Three documents for the same order, which may arrive in any sequence. The program tests all six sequences with three rules.

```python rodar
from itertools import permutations

changes = {1: 7, 2: 12, 3: 0}  # version: jars (3 cancels)


def last_to_arrive(queue):
    return changes[queue[-1]]


def drop_the_older(queue):
    version = 0
    for v in queue:
        if v > version:
            version = v
    return changes[version]


def wait_for_previous(queue):
    held, following, jars = set(), 1, None
    for v in queue:
        held.add(v)
        while following in held:
            jars, following = changes[following], following + 1
    return jars, following > 3


orders = list(permutations(changes))
print("last to arrive stays:", sum(last_to_arrive(o) == 0 for o in orders), "of", 6)
print("drops the older one: ", sum(drop_the_older(o) == 0 for o in orders), "of", 6)
print("waits for previous:  ", sum(wait_for_previous(o) == (0, True) for o in orders), "of", 6)
print("if version 2 never comes:", drop_the_older((1, 3)), "or", wait_for_previous((1, 3)))
```

Keeping the last to arrive is right in 2 out of 6. The other two rules are always right, and **they aren't equivalent**. The last line shows the difference: if version 2 never comes, dropping the older one ends at zero jars, cancelled. Waiting for the previous one stays stuck at 7, with version 3 held.

SAP offers both, under names of their own. In serialisation at document level, each one carries a time stamp, and the posting function may refuse whatever is older than what has already been processed [@sapserieidoc]. In serialisation by object, each message gets a running number; if one is missing, the next waits with status **66** until the previous one is posted [@sapserieobjeto].

| When the document carries | Use | Because |
|---|---|---|
| the whole state ("it is now 12") | drop the older one | the last one says it all |
| a difference ("5 more") | wait for the previous one | skipping one spoils the sum |

Dropping the older one fails silently: nobody finds out that version 2 existed. Waiting fails loudly: everything behind it stops. The second is usually better for money and worse for the dock at 7:00.

## The size of the channel decides the size of the damage
Waiting for the previous one forces an answer: previous **what**? In the same order, in the same shop, in the whole partner? The documentation calls that grouping a channel: inside it, order holds; between channels, it doesn't [@sapserieobjeto].

::: teorema How many get in before the first stumble
In a channel with $n$ documents, each fails with chance $f$, independently of the others, and whatever comes after a failure waits. The mean number posted is $(1-f)\,\dfrac{1-(1-f)^n}{f}$, and it never goes above $(1-f)/f$, however large $n$ is.
:::
::: demonstracao
Document $i$ gets in if neither it nor the $i-1$ before it fail, which has chance $(1-f)^i$. The mean number posted is the sum of those chances, from $i=1$ to $n$: a geometric series with ratio $1-f$, which gives the formula. As $n$ grows, $(1-f)^n$ goes to zero, and $(1-f)/f$ is left.
:::

```python rodar
def posted(per_channel, fault):
    good = 1 - fault
    return good * (1 - good**per_channel) / fault


total, fault = 3000, 0.01
print("one channel per  channels  posted  stopped")
for name, per_channel in [("partner", 3000), ("shop", 60), ("order", 2)]:
    channels = total / per_channel
    enter = channels * posted(per_channel, fault)
    print(f"{name:<13}{channels:>12.0f}{enter:>8.0f}{total - enter:>9.0f}")
```

There are 3,000 documents in a night, with 1% failing. A single channel for the whole partner posts **99** on average and stops. The same 1%, with one channel per order, leaves 45 stopped. Nobody got the code wrong in either case. Somebody chose "per partner" because it looked safer.

The rule: the channel is the **smallest** group within which order changes the result. For orders and their amendments, it is the order. The model assumes independent failures; one missing master record brings many down at once, and leaves the real sum worse in some channels and better in others.

## The status is a diary, and the numbers have owners
The short part used names. SAP uses two-digit codes. These are the ones that the pages we read explain, for whoever is **receiving**:

| Code | What happened | Who usually resolves it |
|---|---|---|
| 60 | the shape is wrong | the sender: corrects the structure and sends another [@saperro46] |
| 63 | there is no agreement with this partner | whoever maintains the partner profiles [@saperro46] |
| 64 | received, waiting to be processed | nobody, if it is on purpose; somebody, if the scheduled job didn't run [@saperro46; @siebelstatus] |
| 66 | waits for the document before it | whoever resolves the one before [@sapserieobjeto] |
| 51 | the application refused it: usually, a piece of data | the department that owns the data [@siebelstatus] |
| 53 | posted | nobody [@sapserieobjeto] |

Read the third column before the second. A screen that shows "38 documents in error" mixes four owners. The same screen grouped by code sends each pile to its own desk.

Code 64 needs care. Many places have everything stored first and processed in batches, because posting on arrival takes up the system's processes when many come in together [@siebelstatus; @sapagenda]. Then 64 is normal at 22:00 and a problem at 6:00. **The code is the same; what changes is its age.** The alarm has to look at both.

# quebre
## "Maybe" needs a third answer
The repair in the short part recognises `ORD-77` twice. And what if the chain rebuilds the order with **another** number, `ORD-81`, with the same items, twenty minutes later? No key catches that. It may also be a second purchase.

A program that knows only "yes" and "no" will err to one side. In 1969 Ivan Fellegi and Alan Sunter wrote the theory of joining records that may belong to the same person, and put three decisions on the table: it is the same, it isn't, and **possible**, which goes to a person. Their optimal rule, for fixed error rates, is the one that leaves the fewest cases in the middle [@fellegi1969]. We read the abstract.

With costs, the sum is short. Posting a repeat costs $D$. Refusing a genuine purchase costs $R$. Asking somebody to look costs $q$. If the chance of its being a repeat is $p$, posting costs $pD$ on average, refusing costs $(1-p)R$, and asking costs $q$. Ask when $q/D < p < 1 - q/R$.

```python rodar
doubled = 400  # cost of posting a repeat
lost = 250  # cost of refusing a genuine purchase
look = 12  # cost of a person checking


def decide(p):
    costs = {"post": p * doubled, "refuse": (1 - p) * lost, "ask": look}
    choice = min(costs, key=costs.get)
    return choice, costs[choice]


print(f"below {look / doubled:.1%} post, above {1 - look / lost:.1%} refuse")
for p in (0.01, 0.10, 0.60, 0.97):
    choice, cost = decide(p)
    print(f"chance of a repeat {p:>4.0%}: {choice:<8}mean cost {cost:.2f}")
```

The values are invented. With them, it is worth posting without looking only if the chance of a repeat is below 3%. The band in the middle is wide because the question is cheap. If the person who checks cost 160 a case, the band would **vanish**: the lower limit would pass the upper one.

Where does $p$ come from? From your own history: among pairs of orders with the same items, from the same partner, in less than an hour, how many were repeats? Fifty cases looked at by hand already give a first answer, better than a corridor rule.

Beware of a rule that is too wide. Hussein Issa looked for duplicate payments at a telecommunications company. Comparing date, amount and supplier's name, one of the databases, with 47,683 records, returned **more than 24 thousand** candidates; the invoice number had to be added. In the other database, most of the 168 suspects were false alarms, according to the company [@issa2010, p. 7, 9-10]. The results are preliminary, and the author says so. They repeat the hospital's lesson: **an alarm that always rings turns into silence**.

The hospital story has a better ending too. Another group, in New York, followed duplicate prescriptions for 84 weeks. It found that they came more from different people than from the same one, and more from ready-made sets than from single orders. It changed the sets, the workflow, the training and the alerts. The rate fell by **84.8%** [@forrer2012]. It wasn't a better key. It was work on the place where the repeat was born. Here too, only the abstract.

## Reprocess, edit and resend are three buttons
A document has stopped. There are three ways out, and confusion between them is a factory for double orders.

**Reprocessing** is trying to post the **same** document, after fixing something outside it: the missing master record was created. The number doesn't change, the history gains lines, and the key protects.

**Editing** is changing the data of the document received and posting it. It solves things at 6:00 in the morning. It creates an order that the shop never made.

**Resending** is asking whoever sent it to send another. It is compulsory when the shape is wrong: the documentation says that such documents can't be repaired and have to be transmitted again [@saperro46]. It comes with another number, and then only the purchase key recognises the two.

The typical accident combines two of them. Document 0001 stops, someone asks for a resend, 0002 arrives and is posted. The following week, a clean-up reprocesses "everything that got stuck", with 0001 among it. The purchase key holds. Without it, the warehouse picks again an order delivered seven days ago.

## The answer that was missing is half the repeats
Go back to the start of the short part. The chain sent again because it **didn't receive the confirmation**. The whole lesson has dealt with whoever receives. Part of the repair lies in answering.

SAP has an IDoc for that, `SYSTAT01`: it carries back the status of other documents, and the lines are noted on the sender's original document [@sapsystat]. The page brings a detail that holds for any design. If not every line finds its document, the notice itself ends up in an error status, and a person can correct which number it refers to. **The confirmation gets lost too, goes to the wrong address too, and needs an owner too.**

Three different answers can go to the partner, and mixing them up creates repeats:

| Answer | It means | It doesn't mean |
|---|---|---|
| "I received the file" | no need to send again | that anyone has read it |
| "the document is valid" | the shape is right | that there will be a delivery |
| "order 77 became our 5012" | it is posted | that the stock exists |

A partner who gets only the first will ring the next morning. If nobody answers, they send again. The third, with the two numbers side by side, is the one that ends the conversation: it gives the shop a name to ask about, and gives you proof that purchase 77 already exists.

## The order that said 2 and meant 24
Every day, at 6:10, Dirce opens the list of the night's documents. She has looked after Aroeira's sales for nineteen years. At 7:00, Cássia starts picking.

Otávio took the new program to show her: control, data, status, purchase key. At the end he said, cheerfully, that nobody would be **able** to touch a received document any more. The auditors had asked for that. "Great," Dirce replied, and went back to her desk.

In the first week, the program posted everything without an error. On Thursday, eleven shops in the Sol chain received 2 jars instead of 24.

The field said `2.000`. The Sol chain orders in **boxes**, and each box holds twelve. That isn't in the document, it isn't in the contract and it hadn't been in any meeting. It was in Dirce. Every day, at 6:10, she opened Sol's orders, changed 2 to 24 and posted. She did that for three partners, in three different ways, in some thirty documents a morning.

Why didn't she warn anyone? Lia, a colleague of hers, asked that question over a coffee, and not in the meeting. The answer came in pieces.

*She didn't know it was a secret.* "Everyone knows Sol buys by the box."

*She realised the moment Otávio said it.* "Was I going to say that I alter the documents, in front of the auditors?"

*And she did a sum.* The hour from 6:00 to 7:00 is overtime. That is £640 a month. And, if the program does what she does, what does she do?

Otávio wasn't wrong either. A received document altered without a record is an order the shop doesn't recognise. If Sol says "I ordered 2", Aroeira has no way of showing otherwise. The auditors asked for the right thing. Nobody asked what would stop happening.

The way out was ready in nine days, with Dirce and Otávio at the same desk from 6:10 to 7:00. They read thirty documents a morning and wrote down, for each correction, the **rule** she was applying without saying it. It came to a table of fourteen rows: partner, item, unit they write, factor. The document stays untouched. The posted order keeps both numbers, the one received and the one converted, and the name of the rule. The table has an owner, with her name in the heading: Dirce. A change to it goes through Dirce.

That has a price, and not all of it can be mended.

- Dirce **lost the overtime**. Lia proposed adjusting her job to include the table and the contact with partners. The request was accepted three months late, and in those three months the money was missed.
- Three rules didn't fit in the table. "When Ademar, at Sol, is on holiday, his stand-in orders in single jars." Those cases stop for a person to look at, who is still Dirce, and during her holidays is Lia.
- Sol received a formal request: write the unit in the document within 60 days. They replied that they would look into it. Aroeira doesn't have the strength to insist.

### What is known about work that nobody sees
Vincent Blijleven, Florian Hoxha and Monique Jaspers reviewed 62 studies of workarounds in electronic health records. Among the reasons they found are a lack of standards in the data, information exchange that doesn't work between systems, and the absence of the option the person needs. Many workarounds seem to help at the time and put safety, quality and efficiency at risk [@blijleven2022]. Both halves describe Dirce: she rescued Sol's deliveries every day, and the record was false every day.

Lan Cao and Hongwei Zhu looked at a large manufacturer in China, with an ERP in place and considered a success, and found data problems that persisted. Their reading is that of normal accidents: in complex systems that are tightly coupled, certain defects are expected, and not an exception [@cao2013]. We read the abstract. It is a single case, and the thesis is a strong one. It serves as a warning against the sentence "after the project, this will stop".

Karine Ferreira recorded the optimistic side at a Brazilian food company. People who used to type in orders became able to take on "other functions" [@ferreira2005, p. 124]. The study doesn't say what those people thought of it. That is a question worth asking before, and not after.

::: exercicio Ask before you automate
You are going to replace the manual checking of delivery notes in a storeroom with a program. Nivaldo has been doing the checking for twelve years. Write what you would say to him at the first meeting, in six sentences at most, and one question that brings out what isn't written down.
:::
::: solucao
One version: "Nivaldo, from April a program will do the first check of the delivery notes. Before we switch it on I need to learn from you, because what you correct today isn't in any manual. I haven't come to look for your mistakes, and whatever you tell me about adjustments made by hand goes in as a rule, without a name. What changes in your job hasn't been decided yet; Marta decides, and I have asked her for an answer by the 10th. May I sit beside you for three mornings?". The question: "show me the last note that the program would have accepted and you didn't".

**Marking, from 0 to 5.** It says what will change and when (1). It recognises knowledge the project lacks (1). It doesn't promise what it can't deliver about the job, and says who decides (2). The question asks for a case, and not for a list of rules (1). Take off a point if it promises secrecy about something the auditors need to know.
:::

**One step up.** A principal starts to ask, in every project that takes somebody's hand out of a flow, for a week of **shadowing**: the program runs alongside, with no effect, and every difference between it and the person becomes a conversation. The eleven shops would have turned up on Monday, in a list. A director notices that Dirce knew the risk at once and worked out that it wasn't worth speaking. What had she learnt, in nineteen years, about what happens to people who tell?

## A small file that brings the reader down
The reader in the short part will do for a file of your own. Python's manual warns about documents from outside: definitions that refer to one another can make a few lines grow to gigabytes in memory. Newer versions of the library that does the work protect themselves; the manual says from which one, and how to check yours [@pythonxml].

The layered defence is short: limit the size of the file before opening it, check the version, refuse a document that brings its own definitions, because a legitimate IDoc has no need of them, and run the reader in a process that can crash on its own. The partner may be honest and have been broken into.

## Where our imitation lies
- **One document per file.** A file may bring many. In SAP's integrator, the reply to a transmission with several carries, in one of its fields, only the number of the **first** [@sapidocadapter]. Whoever notes only that one loses track of the others.
- **One copy of the program.** The `statuses` dictionary lives in memory. The program goes down, and the protection ends.
- **`float` for quantities.** Three tenths plus six tenths no longer make exactly nine tenths. For whole jars, you won't notice. For kilos and money, use `Decimal`.
- **No permissions.** A partner who changes `SNDPRN` in the file places orders in someone else's name. Who sent it is checked on the connection, and not in the text.

# agora
## Exercises, from reading to proof
::: exercicio Who owns each pile
The 6:00 list shows: 12 documents in 51 with "customer not set up in the sales organisation"; 3 in 60; 40 in 64, of which 38 are twenty minutes old and 2 are nine hours old; 1 in 66. Say who gets each pile and what you ask for.
:::
::: solucao
**The 12 in 51** go to whoever looks after customer records. Ask first whether they are 12 customers or one customer with 12 orders. After the repair, reprocess, and don't resend. **The 3 in 60** go back to the partner, with the segment that is missing or extra: they have to be sent again. **The 38 in 64** have no owner now: they are waiting for the scheduled job. **The 2 that are nine hours old** are the real alarm: the job ran and passed them by, or they aren't in its selection. They go to whoever maintains the schedule. **The 1 in 66** is waiting for another. Find the one before it, which may be one of the 12.
:::

::: exercicio The closing that checks
Write a check for the total the partner sends in the closing: number of items and sum of the quantities. Show a lost item being caught. Then find an error that it does **not** catch.
:::
::: solucao
```python rodar
from decimal import Decimal


def check(items, items_said, sum_said):
    added = sum(Decimal(q) for _, q in items)
    faults = []
    if len(items) != items_said:
        faults.append(f"{len(items)} items, the closing says {items_said}")
    if added != Decimal(sum_said):
        faults.append(f"sum {added}, the closing says {sum_said}")
    return faults or ["agrees"]


whole = [("10", "5.000"), ("20", "2.000"), ("30", "0.500")]
print(check(whole, 3, "7.500"))
print(check(whole[:2], 3, "7.500"))
swapped = [("10", "2.000"), ("20", "5.000"), ("30", "0.500")]
print(check(swapped, 3, "7.500"))
```
The second line shows the lost item. The third **agrees** and is wrong: the quantities of items 10 and 20 were swapped, and the sum is the same. To catch the swap, the total has to mix the quantity with the item, for example by adding up the product of the two. Even so, some swaps will get through: a single number can't tell apart every possible order.
:::

::: exercicio The queue that waits
Implement the rule of status 66: documents numbered in sequence, each getting in only after the one before. Run it with the arrivals 1, 3, 4, 2, 3, 6 and explain what is left stopped.
:::
::: solucao
```python rodar
def post(arrivals, last=0):
    held, diary = {}, []
    for number in arrivals:
        if number <= last:
            diary.append(f"{number}: already posted, ignored")
            continue
        held[number] = True
        if number != last + 1:
            diary.append(f"{number}: waits for {last + 1}")
        while last + 1 in held:
            last += 1
            del held[last]
            diary.append(f"{last}: posted")
    return diary, sorted(held)


diary, stopped = post([1, 3, 4, 2, 3, 6])
print("\n".join(diary))
print("stopped at the end:", stopped)
```
Documents 3 and 4 wait for 2, and go in together when it arrives. The second 3 is a repeat: the running number also serves as a key, with no list of what has been seen, because remembering the **last** one posted sums up all the earlier ones. Document 6 is left stopped, and the program has no way of knowing whether 5 is late or never existed. Only time or the sender can say. That is why every queue that waits needs a deadline and someone to ring.
:::

::: exercicio When the key needs the year
The Lua chain starts its numbering again in January. The key is partner plus number. (a) Which half of the theorem fails? (b) The team proposes including the year **in which the document arrived**. Find a case in which that posts twice. (c) Propose something better.
:::
::: solucao
(a) Half (b): two orders from different years have the same key, and the second is lost. (b) `ORD-3` arrives on 31 December, at 23:58. The confirmation is lost, and the resend arrives on 1 January. The same purchase gets two keys, and half (a) fails. (c) Use the year of the **order date**, which comes in the document and doesn't change on a resend. A key can be made only of things the sender repeats identically.
:::

::: exercicio Do two keys protect more than one?
A colleague suggests refusing an arrival if the document number **or** the order number has already been seen. Another suggests refusing only if **both** have been seen. Use the theorem to say what each rule gains and loses compared with using only the order.
:::
::: solucao
Suppose that the order number separates purchases exactly, and that a document number always belongs to a single purchase.

**With "or":** a repeated order is already enough to refuse, so nothing goes out twice. A repeated document implies the same order, so it adds no refusals. The result is the same as using only the order. It differs only if the second assumption fails: if a partner reuses document numbers, "or" starts to **lose** purchases.

**With "and":** the new label has an unseen document and gets through. Against repeats, it is as weak as using only the document. Joining conditions with "and" makes the key finer, and with "or", coarser. More keys don't mean more protection.
:::

## A qualifying case: the publisher and the bookshops
Editora Ipê, a fictional publisher, receives orders from 40 bookshop chains, 9,000 documents a week. An audit found 63 double deliveries in the half-year. Facts:

- **IT:** "our integrator guarantees exactly once". It uses the sending number, and keeps identifiers for 90 days.
- **Sales:** 41 of the 63 came from three chains, in the back-to-school week.
- **Dispatch:** "in 15 cases, the second delivery was accepted and paid for".
- **Farol chain:** sends amendments with the same order number, sometimes the whole order, sometimes only the difference.
- **Finance:** each double delivery costs £180. A sale refused by mistake, £300 on average.
- **Board:** wants to "block any order equal to another in the same week".

Write the recommendation in a page and a half at most.

::: solucao
**What the facts say together.** IT's sentence is true and answers another question: it holds for the transmission, and not for the purchase. The 41 in three chains, in a week when systems were loaded, fit "it crashed and rebuilt from scratch". That is a hypothesis; confirm it with five documents from each chain, comparing the numbers of the sending, the document and the order.

**The 15 accepted and paid for** may not be repeats. They may be genuine second purchases, or bookshops that kept the books out of politeness. Ask five of them. If they were purchases, the problem is smaller than 63, and a hard rule would have lost 15 sales, £4,500, to avoid 48 repeats, £8,640.

**Recommendation.** Store partner, number and date of the order, in the same transaction as the posting. Equal content, ignore and note. Different content, stop for a person. With the Farol chain, agree on a single format: always the whole order, with a version number. Until that comes, anything from Farol that repeats a number stops.

**On the board's idea.** "Equal in the same week" is a coarse key: in the back-to-school week, the same bookshop orders the same book twice because it sold out. Propose the version it can agree to measure: for four weeks the rule only **marks**, without blocking, and someone counts how many marks were repeats.

**Marking, from 0 to 10.** It separates the guarantee for the transmission from the guarantee for the purchase (2). It treats the 15 as a doubt, and not as a given (2). It solves Farol by contract and not only in code (2). It puts the key in the posting's transaction (1). It does the sum for both errors (2). It gives the board a test in place of a no (1).
:::

## A research plan that fits in a month
**Question.** Among the repeats that reach a company, what share comes from the transport, what share from the sending system and what share from a person who ordered again?

**Method.** Take 90 days of documents received from five partners. Group those with the same partner and the same order, and those with the same partner, the same items and less than 24 hours between them. Classify each pair by the four numbers: same sending, same document, same order, content only. Ring the partner about a sample of fifty.

**Threats.** The integrator has already removed repeats that you can't see; ask for its log. And the chance of finding each type depends on how the search was done: the one by content also finds genuine purchases.

**What it changes at work.** If most of them come from people, the repair is on the buyer's screen, as in the New York hospital, and not in your key.

# lembrar
## What is proved, what is documented and what is a choice
**Proved here.** The segments' levels determine the tree. Checking the shape doesn't notice a lost item. A key avoids doubles when the purchase determines the key, and avoids losses when the key determines the purchase. A channel that is too wide stops, on average, after $(1-f)/f$ documents.

**Tested here, on all six sequences.** Whoever waits for the previous one and whoever drops the older one reach the same result, and disagree when one is missing.

**Documented by SAP and by those who connect to it.** The three parts and the three tables; the sizes of the fields; codes 51, 53, 60, 63, 64 and 66; the 90 days and the 120 characters; the recommendation to check close to the posting. Some of those pages belong to old releases, 4.6C among them. The ideas remain; for widths and screen names, check your release.

**The lesson's choice.** The 400 days, the table of fourteen rules, the costs of doubt. Change them for your own numbers.

**How far we read.** Of the 27 works in this long part, 5 were read only in abstract: the two studies of duplicate prescriptions, Fellegi and Sunter, Ramalingam and Vaswani, and Cao and Zhu. We didn't find, in this search, a study that measures how often an IDoc is posted twice in companies. The hospitals came in because there somebody counted.

## The debate that goes on
**Where should the intelligence go: in the document or in whoever reads it?** A rich document, with version, total and unit, protects every reader and demands an agreement with forty partners. A clever reader solves it today, and keeps rules that only it knows, as Dirce did. In forty years of electronic exchange, the formats have become richer, and the tables of exceptions haven't gone away. The lesson bets on a reader with **written** rules, as a bridge, and on asking for a better document with a date attached.

## Open problems
**Learning $p$ without asking so much.** The chance that a similar pair is a repeat changes with the partner and the time of year. A model that learns from the person's answers seems natural. The difficulty is that she answers only about the cases that stopped; those posted straight away are never checked, and the model learns from a skewed sample. Setting aside at random a small fraction of the "certain" ones to check measures that error.

**Saying what "the same effect" is.** Proofs of correctness with repeated requests compare states of the database [@ramalingam2013]. In the warehouse, the effect is a lorry. A posting undone at 6:50 left no mark in stock, and the person who has already picked the jars disagrees. How do you write down, for a whole process, what can be repeated without harm?

**Counting the work that vanishes.** How many silent corrections exist before an automation? The week of shadowing finds those that change the result. It doesn't find those the person makes by telephone, before the document is born.

## Five questions for Monday
1. Which number does our check for duplicates use, and what does it identify: sending, document or purchase?
2. Are the key and the effect in the same transaction? Show me the line.
3. What is the oldest document stopped right now, and who owns it?
4. Which corrections does someone make by hand every morning, and where is the reason written down?
5. If a partner sent again a file from six months ago, what would happen?
