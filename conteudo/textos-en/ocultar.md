# ideia
## A module is a responsibility, and its secret is a decision
In 1972, almost everyone agreed that large programs should be divided into modules. David Parnas noticed that nobody was saying **how** to choose the division. In his paper, a module is an assignment of responsibility, and not a piece of code [@parnas1972, p. 1054]. Each module is characterised by knowing a design decision that it hides from the others, and its interface should reveal as little as possible about its inner workings [@parnas1972, p. 1056].

The hidden decision is usually called the module's **secret**. A secret here is not a password. It is a choice that others do not need to know in order to work, such as "deliveries are kept in a list".

::: definicao Hidden decision
A decision $D$ allows several options $d_1, d_2, \dots$ A module hides $D$ from its users when no use permitted by the interface can tell one option from another. Swapping $d_1$ for $d_2$ changes no answer that the user can observe.
:::

The definition is this lesson's own, in the spirit of the works cited. It has two demanding words: **permitted** and **observe**. The report in the "Break it on purpose" part made a use that was not permitted. And what somebody can observe goes beyond the value returned, as we shall see.

## Three neighbouring words that are not synonyms
| Word | Question it answers | At the seed bank |
|---|---|---|
| information hiding | which decision should others not know? | jars or drawers |
| encapsulation | what prevents or discourages entry? | the wall, or the underscore |
| abstraction | what is left when the detail leaves the scene? | "how many beans do we have?" |

The first is a design criterion. The second is a mechanism. The third is the result seen from outside. A class can have every attribute private and hide nothing, if the interface gives the decision away. The name `get_item_list` already tells you there is a list.

## The origin: the same program, cut in two ways
Parnas's example is an index of titles. The program reads lines of text, produces every shift of each line, moving the first word to the end, and shows it all in alphabetical order. He compares two cuts [@parnas1972, p. 1054 and 1055].

- **By steps.** Read, shift, sort, show and coordinate. Every module reads the same tables in memory.
- **By decisions.** Store lines, read, shift, sort, show and coordinate. Whoever wants a word asks the module that stores the lines.

The lists look almost the same. The difference appears when he imagines five likely changes and asks who has to be altered.

```svg alt="Table with five changes. In the cut by steps they hit 1, all, all, 3 and more than one module. In the cut by decision, always 1" legenda="Each row is a change imagined by Parnas, and each cell says how many modules it hits. The right-hand column is always 1. “Over one” sums up what he describes without giving a number."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="238" y="24" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">by steps</text><text x="342" y="24" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">by decision</text><text x="12" y="60" font-size="15" fill="#e6edf3" text-anchor="start">input format</text><rect x="190" y="38" width="96" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="238" y="61" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><rect x="300" y="38" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="61" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="102" font-size="15" fill="#e6edf3" text-anchor="start">lines in memory</text><rect x="190" y="80" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="103" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">all</text><rect x="300" y="80" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="103" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="144" font-size="15" fill="#e6edf3" text-anchor="start">packed characters</text><rect x="190" y="122" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="145" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">all</text><rect x="300" y="122" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="145" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="186" font-size="15" fill="#e6edf3" text-anchor="start">storing the shifts</text><rect x="190" y="164" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="187" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><rect x="300" y="164" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="187" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="228" font-size="15" fill="#e6edf3" text-anchor="start">when to sort</text><rect x="190" y="206" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="229" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">over one</text><rect x="300" y="206" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="229" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text></svg>
```

Two of those changes, moving the lines out of memory and changing how the characters are packed, hit **every** module in the first cut and only one in the second [@parnas1972, p. 1055]. The cut by steps follows the flowchart, which is what courses taught. Parnas concludes that starting from the flowchart almost always leads to the wrong cut, and proposes starting from a list of decisions that are difficult or likely to change [@parnas1972, p. 1058].

The two cuts, he observes, may produce the same executable program [@parnas1972, p. 1055]. The machine does not see the difference. The person who has to understand, share out or change the work does.

## Hiding creates another problem: finding
At the end of the 1970s, Parnas's team at the United States Navy's research laboratory decided to rebuild, with these ideas, a flight program that already existed. It was small, barely fitted in memory and had to meet hard deadlines. They wanted a difficult case, so that nobody could say the idea only worked in textbook examples [@parnas1985, p. 1].

A limit that the 1972 paper did not show soon appeared. With up to 25 modules, you can know which ones a change will hit. With hundreds, you cannot. Whoever maintained the system would have to open many documents only to discover where to work. The authors realised that hiding could backfire [@parnas1985, p. 3].

The way out was a **module guide**: a tree, in fewer than 30 pages, that states the secret of each module. At the first level there are three secrets: how the equipment works, what behaviour was asked for, and what decisions the programmers made [@parnas1985, p. 5 and 13]. Two of their lessons hold for any project:

- Describe the secret, and not the function. When haste made them forget this, modules with no clear responsibility appeared, and the design had to be revised [@parnas1985, p. 13].
- Not everything can be hidden. A diagnosis of the equipment has to reach the screen, and whoever uses it changes when the equipment changes. They marked those interfaces as **restricted** [@parnas1985, p. 4].

The authors warn that their conclusions were tentative, because the program was not yet running [@parnas1985, p. 12].

## A family of programs, and not one program
Why imagine changes? Parnas answered in 1979: a designer does not make one program, but a **family** of them. The members run on different machines, read different formats, or offer only part of the functions. In other kinds of engineering, foreseeing such variations is routine [@parnas1979, p. 129].

From this comes a distinction that prevents a lot of useless code. The **interface** must be general, that is, valid for every member of the family. The **contents** need not be: they can be specialised, because that is what makes them cheap and fast [@parnas1979, p. 131]. A module that tries to serve every possible case on the inside has confused the two.

He also separates two structures that tend to be drawn as one. The **module** is the unit of change. The **uses** relation says who needs whom in order to work, and it joins programs, not modules [@parnas1979, p. 131 and 136]. If the "uses" relation has loops, nothing works until everything works [@parnas1979, p. 130]. The lesson [aula:inverter] deals with how to undo those loops.

## The idea entered the language and gained a price
In 1974, Liskov and Zilles argued that the language should let people create their own abstractions, with data and operations together, since nobody can foresee all those that will be needed [@liskov1974]. In 1987, Barbara Liskov explained the gain in one word: **locality**. If each module meets a specification and its inside is closed, you can understand, correct or replace one module at a time, reading only the specification of the others [@liskov1987, p. 19 and 20].

In the early 2000s, the question became how much it is worth. Sullivan and colleagues applied to Parnas's two cuts a theory that treats modules as options, in the financial sense. The result agreed with his conclusions [@sullivan2001]. The "Watch it run" part builds a small version of that calculation.

The lesson [aula:coesao] measures files touched per change. Here the question comes earlier: which cut makes that sum equal 1 for the changes you are betting on?

# imagine
## The counter hides the jars, but not the queue
The analogy gets the centre right: you ask about the problem (grams of beans) and not about the store room. It misleads in three places.

- **The counter does not hide everything.** If the answer takes twice as long with drawers, you notice. Time, size limits and decimal places pass through the wall even when nobody mentions them.
- **A secret can be missed.** A researcher who needs to know whether the seeds shared the same jar cannot ask that at the counter. What is a detail for one person is another's subject.
- **The wall belongs to those who respect it.** At the seed bank there is a locked door. In Python there is a sign.

Nor does the analogy show the cost of the counter. Somebody has to serve, decide which questions to accept and keep the answers meaning the same thing for years.

# preveja
## "The attribute is internal, so it is protected"
This is the most common wrong prediction. The underscore protects the name, and the contents can leave by another door. The class below lets nobody touch `_items`, in theory:

```python rodar
class Stock:
    def __init__(self):
        self._items = {}

    def store(self, name, grams):
        self._items[name] = self._items.get(name, 0) + grams

    def items(self):
        return self._items


stock = Stock()
stock.store("beans", 200)
report = stock.items()
report["beans"] = 0
print("in the stock:", stock.items())
```

The report emptied the stock without writing a single underscore. The `items` method returned the dictionary itself, and not a copy. From then on the same information had two owners. The rule "only `store` alters the stock" stopped being true, and no line looks guilty.

The repairs have different prices. Returning `dict(self._items)` costs one copy per call. Returning only the answer to the question, as `total` does, needs no copy and also hides the fact that there is a dictionary.

## "The totals matched, so the versions are the same"
The prediction program showed 250 for both classes. One case that works does not prove that they all do. To which questions, and with which numbers, do the two versions give the same answer? The "Line by line" part proves they are equal for whole grams and shows a case with 0.1 in which they are not.

Ostermann and colleagues describe this leap as normal. Programmers test a module with a few inputs and conclude a general rule, all the more when the documentation is vague [@ostermann2011, section 3.1]. The trouble is that nobody ever promised the rule they concluded.

## "If I hid the structure, I hid the decision"
Parnas himself made this mistake, and said so. In his second cut, the module that produces the shifts hid how they were stored, but promised an **order**. With the order in the interface, a version that produced everything in alphabetical order from the start, which would be excellent, was ruled out. He classed this as a design error: the definition revealed more than necessary [@parnas1972, p. 1056].

| What the interface says | What it rules out without meaning to |
|---|---|
| "returns the shifts in line order" | producing them in alphabetical order from the start |
| "returns a list" | handing over one item at a time |
| "raises `KeyError` if it does not exist" | replacing the dictionary with a database without imitating the error |
| "the order code is an increasing number" | generating codes on two machines at once |

Every extra word in the contract is a decision that has left the store room.

## "Nobody would use the default value without thinking"
A default value is a decision by the module that the user accepts without seeing. Montandon and colleagues, from institutions in Minas Gerais, Brazil, and in Canada, looked for changes of default values in three data science libraries and found 93. In Scikit Learn, 35% of client programs made at least one call exposed to one of them. In NumPy, 0.13% [@montandon2025]. The signature stays the same, the program runs, and the result changes.

# rodar
## Parnas's cut in Python, with the store room swapped
The program below rebuilds the central part of the index. The two classes keep the lines in opposite ways: one as lists of words, the other as a single text. The `shifts` function does not know which it received.

```python rodar
class LinesInList:
    def __init__(self, texts):
        self._lines = [t.split() for t in texts]

    def count(self):
        return len(self._lines)

    def words(self, line):
        return len(self._lines[line])

    def word(self, line, position):
        return self._lines[line][position]


class LinesInText:
    def __init__(self, texts):
        self._whole = "\n".join(texts)

    def count(self):
        return self._whole.count("\n") + 1

    def words(self, line):
        return len(self._whole.split("\n")[line].split())

    def word(self, line, position):
        return self._whole.split("\n")[line].split()[position]


def shifts(lines):
    for n in range(lines.count()):
        total = lines.words(n)
        for start in range(total):
            yield " ".join(lines.word(n, (start + i) % total) for i in range(total))


texts = ["local seed bank", "the school garden"]
for holder in [LinesInList, LinesInText]:
    print(holder.__name__, sorted(shifts(holder(texts))))
```

The outputs are the same. The change that would hit every module in the cut by steps fitted inside one class. Notice the price too: the second version splits the whole text again for every word requested.

Parnas foresaw this bill. He warned that the cut by decisions, built with a function call for each operation, tends to be less efficient, and that a tool would be needed to assemble the code without that cost [@parnas1972, p. 1057]. Many present-day compilers do this by copying small functions into the place of the call. Ordinary Python generally pays for the call.

## What it is worth to be able to swap one part alone
Why spend effort on hiding if the change may never come? Baldwin and Clark answered with the theory of options: a hidden module gives you the right, and not the obligation, to swap that part later. LaMantia summarises the idea in his master's dissertation at MIT [@lamantia2006, p. 14]. The model that follows is a simplified version, made for this lesson.

Imagine that redoing the system produces a gain drawn at random: zero on average, with spread $\sigma$. If it turns out worse, you keep the old one. The value is the average of the gain when it is positive.

::: definicao Value of an optional swap
If the gain $X$ follows a normal distribution with mean 0 and standard deviation $\sigma$, the right to swap is worth
$$ \mathrm{E}[\max(X, 0)] = \frac{\sigma}{\sqrt{2\pi}} \approx 0.4\,\sigma $$
:::

Now divide the system into $N$ independent modules, each with a fraction $1/N$ of the variance. You can accept the swap that worked and refuse the one that did not, module by module. Hiding has a cost $c$ per module: designing the interface, documenting it, maintaining it.

::: teorema Number of modules that pays
In this model, the net value is $V(N) = \sigma\sqrt{N}/\sqrt{2\pi} - cN$, and it is greatest at $N^* = \sigma^2/(8\pi c^2)$.
:::

::: demonstracao
Each module has standard deviation $\sigma/\sqrt{N}$ and, by the previous definition, is worth $\sigma/(\sqrt{N}\sqrt{2\pi})$. Adding up all $N$ gives $\sigma\sqrt{N}/\sqrt{2\pi}$, and $cN$ is taken off. The derivative in $N$ is $\sigma/(2\sqrt{N}\sqrt{2\pi}) - c$. It is zero when $\sqrt{N} = \sigma/(2c\sqrt{2\pi})$, that is, $N = \sigma^2/(8\pi c^2)$. Before that point the derivative is positive and after it negative, so the point is the maximum.
:::

```python rodar
from math import pi, sqrt


def value(modules, sigma, cost):
    return sigma * sqrt(modules) / sqrt(2 * pi) - cost * modules


sigma, cost = 100, 5
best = sigma**2 / (8 * pi * cost**2)
print("best point:", round(best, 1), "modules")
for modules in [1, 4, 16, 36, 64, 100]:
    print(modules, "modules are worth", round(value(modules, sigma, cost), 1))
```

```svg alt="Curve that rises fast from one module, peaks at 16 and falls to almost zero at 64" legenda="The curve uses the invented numbers from the program. On the left, there are too few parts to swap; on the right, the interfaces cost more than they return."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M50.0 30.0L50.0 196.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M50.0 178.0L386.0 178.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M50.0 178.0L51.3 150.0L55.1 125.7L60.2 108.4L70.4 88.3L80.6 76.4L95.9 66.0L111.2 60.7L131.6 58.6L152.0 60.4L177.5 66.3L203.0 75.2L233.6 89.0L264.2 105.2L299.9 126.6L335.6 150.2L376.4 179.3" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M131.6 58.6L131.6 128.0" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><circle cx="131.6" cy="58.6" r="6" fill="#facc15"/><text x="132" y="44" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">peak at 16</text><text x="63.1" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">a single block</text><text x="330" y="92" font-size="15" fill="#a9b7c6" text-anchor="middle">too many pieces</text><text x="55" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="132" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="234" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">36</text><text x="376" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">64</text><text x="216" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">number of modules</text><text x="60" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">net value</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 178.0L51.3 150.0L55.1 125.7L60.2 108.4L70.4 88.3L80.6 76.4L95.9 66.0L111.2 60.7L131.6 58.6L152.0 60.4L177.5 66.3L203.0 75.2L233.6 89.0L264.2 105.2L299.9 126.6L335.6 150.2L376.4 179.3"/></circle></svg>
```

With these invented numbers, dividing into 16 more than doubles the value. Dividing into 64 makes a loss. The model teaches three things:

- **Uncertainty pays for the wall.** The best point grows with $\sigma^2$. Where nothing changes, almost no interface is justified.
- **The cost of the interface weighs heavily.** If $c$ doubles, the ideal number of modules falls to a quarter.
- **There is such a thing as too much.** A class for every variable sits to the right of the peak.

The model misleads too. Real modules are neither independent nor of equal size, and nobody measures $\sigma$ beforehand. Use it to reason about directions, and not to calculate how many classes to create.

## The same answer, three hundred trips
A tool that turns database rows into objects hides the database. You write as if everything were in memory. The program counts what was hidden, assuming 5 ms per trip to the database:

```python rodar
class Store:
    def __init__(self, growers):
        self._growers, self.trips = growers, 0

    def orders(self):
        self.trips += 1
        return list(range(len(self._growers)))

    def grower(self, order):
        self.trips += 1
        return self._growers[order]

    def orders_with_grower(self):
        self.trips += 1
        return list(enumerate(self._growers))


for total in [3, 300]:
    one_by_one = Store(["Ana"] * total)
    a = [(o, one_by_one.grower(o)) for o in one_by_one.orders()]
    all_at_once = Store(["Ana"] * total)
    b = all_at_once.orders_with_grower()
    print(f"{total} orders, same answer: {a == b}")
    print(f"  one by one: {one_by_one.trips} trips,", end=" ")
    print(f"{one_by_one.trips * 5} ms")
    print(f"  all at once: {all_at_once.trips} trip,", end=" ")
    print(f"{all_at_once.trips * 5} ms")
```

With 3 orders, nobody notices. With 300, the screen takes a second and a half. The answers are the same both ways, so no test of results complains.

Tse-Hsun Chen and colleagues looked for this pattern, and for that of fetching data nobody uses, in two open systems and one commercial one. In about half of the test suites they assessed, fixing it had a measurable effect on time. The average improvement was 35%, and the largest 98% [@chen2014, section 4]. In the other half, the fix made no difference. That is why they rank the cases by measured effect, instead of ordering that all be fixed.

The fault does not lie in hiding itself. The interface only had the question "one at a time". By adding `orders_with_grower`, the module goes on hiding the database and starts offering the question the screen really asks. The lesson [aula:orm] shows the tool from the inside.

## Hiding the shape of the tables
A table is internal structure too. When several programs query it directly, each column becomes a promise. A **view** gives a name to a question, and the database keeps how to answer it:

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")


def ask(sql):
    try:
        return db.execute(sql).fetchall()
    except sqlite3.OperationalError as error:
        return f"error: {error}"


db.executescript("""
CREATE TABLE delivery (seed TEXT, grams INTEGER, grower TEXT);
INSERT INTO delivery VALUES
  ('beans', 200, 'Ana'), ('beans', 50, 'Ben');
CREATE VIEW stock AS
  SELECT seed, SUM(grams) AS grams FROM delivery GROUP BY seed;
""")
by_table = "SELECT SUM(grams) FROM delivery WHERE seed = 'beans'"
by_view = "SELECT grams FROM stock WHERE seed = 'beans'"
print("before:", ask(by_table), ask(by_view))

db.executescript("""
DROP VIEW stock;
CREATE TABLE batch (id INTEGER, seed TEXT, grower TEXT);
CREATE TABLE weighing (batch INTEGER, grams INTEGER);
INSERT INTO batch SELECT rowid, seed, grower FROM delivery;
INSERT INTO weighing SELECT rowid, grams FROM delivery;
DROP TABLE delivery;
CREATE VIEW stock AS
  SELECT seed, SUM(grams) AS grams
  FROM batch JOIN weighing ON batch.id = weighing.batch GROUP BY seed;
""")
print("after, by the table:", ask(by_table))
print("after, by the view:", ask(by_view))
```

The `delivery` table was split in two. The query written against the table broke. The one written against the view noticed nothing.

```svg alt="Two moments. Before, the query talks to the stock view, which reads the delivery table. After, the same query talks to the same view, which reads the batch and weighing tables" legenda="Green is the wall. On its left nothing changed. On its right, one table became two."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">before</text><rect x="12" y="44" width="104" height="44" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="64" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">query</text><rect x="152" y="44" width="96" height="44" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="200" y="71" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">stock</text><path d="M118.0 66.0L140.0 66.0" fill="none" stroke="#6aaeff" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#6aaeff" transform="translate(139.0 66.0) rotate(0)"/><rect x="286" y="44" width="102" height="44" rx="6" fill="#2b2114" stroke="#facc15" stroke-width="2" /><text x="337" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">delivery</text><path d="M250.0 66.0L274.0 66.0" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(273.0 66.0) rotate(0)"/><text x="12" y="168" font-size="15" fill="#a9b7c6" text-anchor="start">after the split</text><rect x="12" y="184" width="104" height="44" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="64" y="211" font-size="15" fill="#e6edf3" text-anchor="middle">query</text><rect x="152" y="184" width="96" height="44" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="200" y="211" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">stock</text><path d="M118.0 206.0L140.0 206.0" fill="none" stroke="#6aaeff" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#6aaeff" transform="translate(139.0 206.0) rotate(0)"/><rect x="286" y="162" width="102" height="40" rx="6" fill="#2b2114" stroke="#facc15" stroke-width="2" /><text x="337" y="187" font-size="15" fill="#e6edf3" text-anchor="middle">batch</text><path d="M250.0 206.0L275.6 186.8" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(274.8 187.4) rotate(-37)"/><rect x="286" y="220" width="102" height="40" rx="6" fill="#2b2114" stroke="#facc15" stroke-width="2" /><text x="337" y="245" font-size="15" fill="#e6edf3" text-anchor="middle">weighing</text><path d="M250.0 206.0L276.5 234.2" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(275.8 233.4) rotate(47)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M118 66H282"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M118 206H250L282 182"/></circle></svg>
```

What does it cost not to have that wall? Qiu, Li and Su followed ten open applications. Each elementary change to the schema came with 7 to 120 lines of changed code, on average, depending on the application. The average hides a lot: the **median** is between 1 and 9 [@qiu2013, table 7]. The typical change is small. A few enormous ones pull the average up.

Nor are the changes spread evenly: 80% of them fell on 20% to 30% of the tables, and almost 40% of the tables never changed [@qiu2013]. Vassiliadis and colleagues saw the same over time. In 98 of 195 open projects, three quarters of the schema's evolution happened in the first 20% of the project's life [@vassiliadis2023].

There are two readings of this second result. The schema may have become good early. Or it may have become **expensive to change**, because a lot of code already depended on it. The authors defend the second and call it gravitation to rigidity [@vassiliadis2023, p. 28]. The data show that change stops, and not why.

The view does not solve everything. It hides the shape when reading, but writing through it has restrictions, and a query that has become slow stays slow. To change tables while the system is running, see [aula:paralela].

# linhas
## Why the two classes really are interchangeable
Lines 1 to 7 and 9 to 15 of the prediction have almost nothing in common inside. Even so, no program that uses only `store` and `total` can tell one from the other. This can be proved, and the technique works for any change of structure.

The decisive step is to connect the two store rooms. Let us say that a list $L$ and a dictionary $S$ **correspond** when, for every name $n$, the value of $S$ at $n$ (or 0, if missing) is the sum of the grams of $n$ in $L$.

::: teorema The two versions of the stock are indistinguishable
If the grams are whole numbers, any sequence of calls to `store` and `total`, starting from a new stock, receives the same answers from both classes.
:::

::: demonstracao
**Start.** An empty list and an empty dictionary correspond: every sum is 0, and every name is missing.

**Storing preserves the correspondence.** Suppose $L$ and $S$ correspond and call `store(n, g)`. In the list, the sum for $n$ grows by $g$ and the others stay the same. In the dictionary, the value of $n$ goes from the old one, or 0, to the old one plus $g$, and the others stay the same. The correspondence continues.

**Total answers the same and alters nothing.** If $L$ and $S$ correspond, the sum of the grams of $n$ in $L$ is the value of $S$ at $n$, or 0 if it is missing. That is what each method returns.

By induction on the number of calls, the store rooms correspond at every moment, and every answer from `total` is the same.
:::

```svg alt="Two parallel tracks of three states. Above, the empty list, then with 200, then with 200 and 50. Below, the empty dictionary, then with 200, then with 250. Dashed lines join each pair and show the same total" legenda="Read from left to right. Each delivery moves both tracks, and the yellow line, which is the total seen from outside, stays true for both."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="22" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">list version</text><text x="200" y="226" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">dictionary version</text><rect x="12" y="34" width="108" height="40" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="66" y="59" font-size="15" fill="#e6edf3" text-anchor="middle">[ ]</text><rect x="12" y="166" width="108" height="40" rx="6" fill="#2a1d3a" stroke="#c084fc" stroke-width="2" /><text x="66" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">{ }</text><path d="M66.0 78.0L66.0 162.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="42" y="108" width="48" height="24" rx="6" fill="#0f1419" stroke="none" stroke-width="2" /><text x="66" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">0</text><path d="M121.0 54.0L137.0 54.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(136.0 54.0) rotate(0)"/><path d="M121.0 186.0L137.0 186.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(136.0 186.0) rotate(0)"/><text x="133" y="104" font-size="15" fill="#a9b7c6" text-anchor="middle">+200</text><text x="133" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">+200</text><rect x="146" y="34" width="108" height="40" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="200" y="59" font-size="15" fill="#e6edf3" text-anchor="middle">[200]</text><rect x="146" y="166" width="108" height="40" rx="6" fill="#2a1d3a" stroke="#c084fc" stroke-width="2" /><text x="200" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">200</text><path d="M200.0 78.0L200.0 162.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="176" y="108" width="48" height="24" rx="6" fill="#0f1419" stroke="none" stroke-width="2" /><text x="200" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">200</text><path d="M255.0 54.0L271.0 54.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(270.0 54.0) rotate(0)"/><path d="M255.0 186.0L271.0 186.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(270.0 186.0) rotate(0)"/><text x="267" y="104" font-size="15" fill="#a9b7c6" text-anchor="middle">+50</text><text x="267" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">+50</text><rect x="280" y="34" width="108" height="40" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="334" y="59" font-size="15" fill="#e6edf3" text-anchor="middle">[200, 50]</text><rect x="280" y="166" width="108" height="40" rx="6" fill="#2a1d3a" stroke="#c084fc" stroke-width="2" /><text x="334" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">250</text><path d="M334.0 78.0L334.0 162.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="310" y="108" width="48" height="24" rx="6" fill="#0f1419" stroke="none" stroke-width="2" /><text x="334" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">250</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M12 82H388"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M12 158H388"/></circle></svg>
```

This property is called **representation independence**. Mitchell studied it in a typed language: if there is a correspondence between the behaviour of the operations of two implementations, type checking guarantees that programs cannot tell them apart [@mitchell1986]. In Python that guarantee does not come from the language. It holds while people respect the underscore, and that was the assumption the report broke.

## The proof fails with 0.1, and the failure teaches
The theorem says "whole numbers". See what happens with tenths of a gram:

```python rodar
class ListStock:
    def __init__(self):
        self._items = []

    def store(self, name, grams):
        self._items.append((name, grams))

    def total(self, name):
        return sum(g for n, g in self._items if n == name)


class SumStock:
    def __init__(self):
        self._items = {}

    def store(self, name, grams):
        self._items[name] = self._items.get(name, 0) + grams

    def total(self, name):
        return self._items.get(name, 0)


for amount in [1, 0.1]:
    as_list, as_sum = ListStock(), SumStock()
    for _ in range(10):
        as_list.store("cloves", amount)
        as_sum.store("cloves", amount)
    print(
        amount,
        as_list.total("cloves"),
        as_sum.total("cloves"),
        as_list.total("cloves") == as_sum.total("cloves"),
    )
```

With 1 gram, all is equal. With 0.1, the list answers `1.0` and the dictionary answers `0.9999999999999999`. Both added the same number ten times in the same order.

The cause is an internal detail of the `sum` function. Since Python 3.12, on most builds, it adds floating-point numbers with a more accurate method [@pyfuncoes]. The dictionary class adds with `+`, one at a time, and accumulates the rounding. In Python 3.11 the two would give the same answer. A decision hidden inside the language went through two layers and appeared on the screen.

What should you do? There are three honest ways out:

1. write in the interface that grams are whole numbers, and refuse the rest;
2. use an exact type, such as `Decimal` or whole numbers of milligrams;
3. promise only a precision, such as "correct to the milligram", and compare on that basis.

What does not work is leaving the question unanswered. Somebody will compare with `==`.

## What the interface promises is a set of answers
The two earlier cases, the order of the shifts and the rounding, have the same form. The interface left **more than one** answer possible, and somebody counted on one of them. It is worth writing this down with care.

::: definicao An interface as a set of answers
An interface says which requests it accepts, the set $A$, and, for each request $x$ in $A$, which answers are allowed, the set $R(x)$. An implementation is correct when it always answers within $R(x)$. A user is correct when it only makes requests in $A$ and works with **any** answer in $R(x)$.
:::

::: teorema Which interface changes break no correct user
Replace the interface $(A, R)$ with $(A', R')$. Every correct user of the old one stays correct with the new one if, and only if, $A \subseteq A'$ and $R'(x) \subseteq R(x)$ for every $x$ in $A$.
:::

::: demonstracao
**If.** A correct user of the old interface only makes requests in $A$, which are still accepted. The new answers lie in $R'(x) \subseteq R(x)$, and the user works with all those in $R(x)$. **Only if.** Suppose some $x$ in $A$ is not in $A'$. The user that only requests $x$ was correct and no longer is. Now suppose there is a $y$ in $R'(x)$ outside $R(x)$. The user that requests $x$ and fails exactly when it receives $y$ was correct, because $y$ was not allowed, and now it may fail.
:::

In words: accept more, vary less. It is the same rule that says when one part replaces another, in [aula:substituir]. The theorem has important small print. It protects **correct** users. Whoever counts on one answer among the several allowed is not protected, and usually does not know it.

The program below shows how to find out. The class does not promise an order. So, during the tests, it draws one:

```python rodar
from random import Random


class Catalogue:
    def __init__(self, draw=None):
        self._names, self._draw = [], draw

    def add(self, name):
        self._names.append(name)

    def names(self):
        """Returns the names. The order is not promised."""
        answer = list(self._names)
        if self._draw:
            self._draw.shuffle(answer)
        return answer


def first(catalogue):
    return catalogue.names()[0]


def how_many(catalogue):
    return len(catalogue.names())


def check(use, right, rounds=100):
    failures = 0
    for seed in range(rounds):
        catalogue = Catalogue(Random(seed))
        for name in ["beans", "maize", "squash"]:
            catalogue.add(name)
        failures += use(catalogue) != right
    return failures


plain = Catalogue()
for name in ["beans", "maize", "squash"]:
    plain.add(name)
print("no shuffling:", first(plain), how_many(plain))
print("failures of first:", check(first, "beans"), "in 100")
print("failures of how_many:", check(how_many, 3), "in 100")
```

The `first` function always passed, because the order of arrival repeated itself. With shuffling, it failed in 67 of 100 rounds, close to the two thirds expected with three names. The `how_many` function uses only what was promised and did not fail once.

## Hiding can belong to the type or to the object
Line 17 puts both versions in the same list. William Cook explains why this should not be taken for granted: **objects** and **abstract data types** are different things, although many textbooks treat them as one [@cook2009, section 1]. The classes in the prediction work as objects.

The difference appears when an operation needs two stocks. Imagine `merge(other)`:

- in an **abstract type**, there is one representation at a time, and the operation can open both sides and use a fast shortcut;
- in an **object**, each one knows only its own inside and has to talk to the other through the public interface. Different versions live side by side, and some shortcuts become impossible [@cook2009, sections 2 and 3].

| | Abstract type | Object |
|---|---|---|
| can two representations mix in the same program? | no | yes |
| can it look inside the other argument? | yes | no |
| optimising an operation on two values | more direct | requires a wider interface |

If `SumStock.merge` reads `other._items`, it no longer accepts a `ListStock`. The underscore was respected in the eyes of the class and breached in the eyes of the object.

## Who polices the wall: the compiler, the run or custom
Barbara Liskov separated languages by the moment of policing. In the CLU language, created by her group, the compiler refuses access to the inside. In Smalltalk, the refusal comes while the program runs. Others do not refuse. In that third case the wall depends on people reading the code, and she foresaw that this gets worse quickly as the program is modified [@liskov1987, p. 22].

The same text points to a door that languages leave open: inheritance. A subclass can usually use the internal variables and methods of the class above. Then you have to understand the two together, and replacing one forces you to review the other [@liskov1987, p. 23]. The lesson [aula:heranca] starts from this point.

And what about a language that polices a great deal? Rust checks the use of memory at compile time and offers a way out, the `unsafe` block, for what the compiler cannot verify. The advice is to hide that block behind a safe interface. Ian McCormack and colleagues interviewed 19 people who do this and heard from another 160 in a questionnaire [@mccormack2026].

- Among those who publish a safe interface over `unsafe` code, 62% said that, most of the time or always, all the requirements fit in the type system. The rest depend on something the compiler does not see.
- Only 58% usually add checks at run time in these cases.
- Many of those interviewed were not sure that the wall held in every situation.

The numbers are in section 5.5 of the open version [@mccormack2026, p. 21 to 23]. They are answers from people who volunteered to answer, and not defects counted. The conclusion we draw: the language changes **where** trust sits. It leaves all the users and gathers in whoever wrote the block. That is a large gain, because there are fewer lines to review with care. It is not the end of trust.

## The underscore, line 3, is a notice with its own rules
The official tutorial says that private variables, which cannot be reached from outside the object, do not exist in Python. There is a convention: a name that starts with an underscore should be treated as a non-public part, subject to change without notice [@pyclasses, section 9.6]. PEP 8 calls the single underscore a weak indicator of internal use. With two, the language changes the name to include that of the class, and the reason is to avoid name clashes with subclasses. Anyone who insists can still get in [@pep8].

A machine can police the agreement. This program reads the code in other files and points out who touches somebody else's inside:

```python rodar
import ast

sources = {
    "stock.py": "class Stock:\n    def total(self):\n        return len(self._items)\n",
    "report.py": "def first(stock):\n    return stock._items[0]\n",
    "screen.py": "def show(stock):\n    print(stock.total())\n",
}
for name, text in sources.items():
    for node in ast.walk(ast.parse(text)):
        if (
            isinstance(node, ast.Attribute)
            and node.attr.startswith("_")
            and not node.attr.startswith("__")
        ):
            owner = node.value.id if isinstance(node.value, ast.Name) else "?"
            if owner not in ("self", "cls"):
                print(f"{name}, line {node.lineno}: {owner}.{node.attr}")
```

The idea is an old one. In 1994, David Evans presented, in his master's dissertation at MIT, a checker for the C language, which has no abstract types. In one of the examples, a single line declaring a type to be abstract made the checker point out seven direct accesses to its inside, in a program that already existed [@evans1994, p. 55 and 56]. Our program is much weaker: it looks only at names, and does not know which class each object belongs to.

# quebre
## With enough users, everything observable becomes a contract
The report read `_items`, and the blame seemed to be its own. There is a harder case: someone who uses only the public interface can also depend on a detail. Hyrum Wright, drawing on large-scale migrations at Google, put it like this: when an interface has enough users, somebody will depend on every observable behaviour, promised or not [@wright]. It is an observation from practice, with no measurement published on the page.

A short calculation shows why it is plausible. If each user has an independent chance $q$ of depending on a certain detail, the chance that **nobody** depends on it is $(1-q)^n$. It shrinks fast.

```python rodar
from math import ceil, log

for q in [0.01, 0.001, 0.0001]:
    half = ceil(log(0.5) / log(1 - q))
    nearly_certain = ceil(log(0.01) / log(1 - q))
    print(f"1 in {round(1 / q)}: {half} users for 50%, {nearly_certain} for 99%")
```

A detail that only one in a thousand would use has a 50% chance of already being in use by the time you reach 693 users. The assumption of independence is generous: whoever copies an example from the internet copies the dependency along with it.

```svg alt="A small circle with what was promised inside a large circle with everything that can be observed. Order, error text, time and rounding lie between the two" legenda="The green circle is the contract. The band between the two circles is what nobody promised and someone may be using."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><circle cx="130" cy="130" r="112" fill="#2b2114" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><circle cx="130" cy="146" r="66" fill="#13291f" stroke="#34d399" stroke-width="2.5"/><text x="130" y="142" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">promised</text><text x="130" y="162" font-size="15" fill="#34d399" text-anchor="middle">total by name</text><text x="130" y="52" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">observable</text><text x="262" y="59" font-size="15" fill="#e6edf3" text-anchor="start">order</text><path d="M254.0 54.0L196.0 72.0" fill="none" stroke="#facc15" stroke-width="2" /><text x="262" y="107" font-size="15" fill="#e6edf3" text-anchor="start">error text</text><path d="M254.0 102.0L212.0 102.0" fill="none" stroke="#facc15" stroke-width="2" /><text x="262" y="155" font-size="15" fill="#e6edf3" text-anchor="start">time</text><path d="M254.0 150.0L212.0 150.0" fill="none" stroke="#facc15" stroke-width="2" /><text x="262" y="203" font-size="15" fill="#e6edf3" text-anchor="start">rounding</text><path d="M254.0 198.0L196.0 186.0" fill="none" stroke="#facc15" stroke-width="2" /><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M254 102H212"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M254 150H212"/></circle></svg>
```

The order of items, the text of the error message, the response time and the decimal places are the usual suspects. Writing "do not depend on this" in the manual helps to explain the break. It does not prevent it. A better defence is to vary on purpose what you do not promise, for example by returning items in shuffled order during tests.

## The observation has numbers, at least in Java
Wright's page measures nothing. Others have measured one particular case of it: tests that count on an order that the Java documentation says it does not guarantee. The NonDex tool does to the official library what our `Catalogue` did, and shuffles everything that was not promised.

- In 2021, Zhang and colleagues ran it on 200 open projects and found 275 tests that failed for this reason. Going through a `HashMap` or `HashSet` accounted for 152, and listing the fields of a class for 93 [@zhang2021, section I].
- In 2025, Ke and Marinov ran it on larger projects. They found 734 such tests in 31 of the 125 projects that used Maven, and 267 in 25 of the 121 that used Gradle [@ke2025, p. 24].
- In the same work, a single wrong assumption inside the Gradle tool explained 109 of the 626 fragile tests examined in other projects [@ke2025, p. 24].

The last item is the most instructive. The dependency was not in the code of those who suffered. It came along with a tool they all used. The assumption of independence in our calculation fails in exactly this way.

Read the proportion too. The 734 tests are among 108 thousand that passed, less than 1%. Most tests do not count on the order, or they do and the tool did not see it. And these are tests: in production, the proportion may be different.

If users depend on what you did not promise, their tests know more about your contract than yours do. Lingchao Chen and colleagues used this idea: they ran the tests of thousands of client projects against new versions of libraries. They found 97 behavioural defects, 19 of them confirmed as previously unknown [@chen2020].

## Twenty years to close a door: the Java case
The `sun.misc.Unsafe` class was born in 2002 for Java's internal use. At the time, there was no way to stop outsiders from using it, and its methods became a tool for libraries in search of speed [@jep471].

- In 2015, Mastrangelo and colleagues analysed 86,479 Java archives. A quarter of them depended on third-party code that used these features [@mastrangelo2015].
- In 2021, Java 17 closed access to the inside of the platform, except for a few critical points. `sun.misc.Unsafe` was one of the exceptions, because replacements were still missing [@jep403].
- In 2024, Java 23 marked that class's memory-access methods for removal, now with official replacements [@jep471].

The Java team describes the cost frankly: the effort of preserving internal interfaces so as not to break others is effort that does not go into moving the platform forward [@jep403]. And the order that worked was to offer the missing question, give notice, and only then lock the door. It is this lesson's repair, on a scale of decades.

## Do those who breach the wall suffer? In Eclipse, it depends
Eclipse separates official interfaces from internal ones by the name of the package, and warns that the internal ones may vanish. In his thesis, John Businge followed 513 plug-ins, in 1,873 versions. Of these, 44% used some internal part. They were the larger ones, and the reason most often given was that the official interface did not offer what was needed [@businge2013, p. 428].

Those that kept to official interfaces went on compiling against new releases. The others did worse as a whole. The surprise: **recent** plug-ins that used internal parts also did very well, because they mostly depended on old parts, which had already stopped changing [@businge2013, p. 428 and 429].

The name `internal` says "this may change", and not "this will change". Whoever breaches the wall makes a bet, and sometimes wins. The trouble is that only the module's owner knows the odds.

The owner can learn from this. Hora, Valente, Robbes and Anquetil saw that, in five Java systems, 195 of 2,722 internal interfaces ended up promoted to public ones. Those promoted had more users [@hora2016]. An internal access repeated many times is a request: a question is missing at the counter.

## Hiding the structure protects, hiding the reason isolates
The word "hide" has two meanings at work, and they often live in the same module. One is this lesson's: the decision stays behind the interface so that it can change. The other is human: someone knows why the number is what it is and doesn't say. The factory, the people and the numbers below are invented.

A paint factory has a module that everyone avoids opening. It answers one question, "how many grams of each pigment for so many litres of this colour?". Genival wrote it seven years ago. Inside there is a table of corrections: each batch of pigment arrives a little stronger or weaker, and the sum adjusts.

On Friday Genival replaced the table with a faster one. He was entitled to, and the doses came out perfect. On Monday the report belonging to Doroteia, from quality control, showed a correction of zero for everything. Her program read the internal table. So did the ones in purchasing and in the laboratory.

Genival writes: "the table is internal, I'm locking access today". Doroteia replies to the whole group: "he hides everything, he always has".

### Two things locked in the same drawer
Anyone reading the exchange picks a side quickly. First, separate what is hidden:

| What is hidden | Who gains from it | Who loses |
|---|---|---|
| The shape of the table | everyone: it could change in a day | nobody, if the right question exists |
| The correction in force for a batch | nobody | the three departments, which need it to do their work |
| The reason why blue has 1.08 | nobody | whoever inherits the module, and Genival, who can't fall ill or change department in peace |

In the first row, Genival is right. In the second, a question is missing at the counter. The third is the one nobody mentions. Doroteia had already asked about the blue. The answer was "it's complicated".

What did "it's complicated" mean? Genival has an explanation he hasn't given anyone: the 1.08 came from two batches measured in 2019, on a rushed afternoon. He doesn't know whether it still holds. The three times he told people something about the module, he was called in to explain someone else's mistake. Keeping quiet seemed safer. Doroteia, for her part, signs certificates with a number she can't justify.

### What research calls hiding
Catherine Connelly and colleagues studied people who deliberately conceal what a colleague has asked for. They found three forms: answering evasively, giving a justification for not telling, and pretending not to know. **Distrust** predicted all three, and each also had causes of its own [@connelly2011]. A meta-analysis from 2023, with 131 studies and 47,348 participants, adds a useful detail: hiding is not the opposite of sharing. The two measures don't go together [@skerlavaj2023]. A person can help a great deal and, on one subject, dodge.

There is also a finding that goes against the tone of Doroteia's message. Those who met the refusal did not always see it as harm, and some forms of hiding may even improve the relationship between colleagues [@connelly2014]. We read the abstracts of all three. They support a distinction, and not a diagnosis of Genival: saying "I can't vouch for this, and here is why" is very different from saying "it's complicated".

### Count before you lock
Doroteia proposes a count in place of the quarrel. In one month, the three programs read the table 41 times. In 36 of them the question was the same: which correction applies to this batch? The other 5 asked for the history, for an audit.

Genival adds two questions to the interface and keeps the old table for six weeks, with notice. He loses the freedom to touch the structure during that time, and takes on two answers he will have to maintain for years. The departments lose the shortcut that satisfied any curiosity. And the reason is now written beside the number: "1.08, two batches from 2019, to be confirmed". That line costs him the most, because it shows a weakness with his name on it. Doroteia offers to measure three new batches. It isn't a favour: the certificate is hers.

::: exercicio The module's card
Write the card for the dosing module in five lines: what it hides, why, which questions it answers, what it doesn't promise and what is still unknown.
:::
::: solucao
One version: "**Hides** how the corrections are stored. **Because** that has changed twice and will change again. **Answers** the dose by colour and litres, the correction in force for a batch and the history of a batch. **Does not promise** order or response time. **We don't know** whether the correction for blue, 1.08, still holds: it came from two batches in 2019, and quality control will measure three new ones by the 20th."

**Marking, from 0 to 5.** States the hidden decision, and not the module's function (1). The reason is about change, and not about protection from colleagues (1). The questions are the ones the departments really ask (1). There is a line for what isn't promised (1). The doubt appears with its origin, a person responsible and a date, without blaming whoever did the sum (1).
:::

**One step up.** A principal treats every reading of someone else's interior as a request, and not as a break-in. Whoever runs the department should be troubled by something else. For seven years the module was praised because it "never gives any trouble". Nobody asked who else would know how to change it. Genival's silence was rewarded, until the day it became an accusation.

## How many changes break somebody: two studies of the same repository
::: debate Raemaekers and colleagues; Ochoa and colleagues
Semantic versioning promises that only a new major number breaks the public interface [@semver]. Is that respected?

**Raemaekers, van Deursen and Visser (2017)** compared versions in Maven Central. They found at least one incompatible change in 35.7% of minor releases and in 23.8% of patches, the former almost the same as in major releases, 35.8% [@raemaekers2017, table 6].

**Ochoa and colleagues (2022)** repeated the question with seven more years of data and another protocol. They concluded that 83.4% of upgrades respect the rule, and that only 7.9% of client programs are affected [@ochoa2022].

What changed between the two? The second study removed packages that are not libraries and parts marked as unstable or internal. The first had considered the number of internal packages negligible [@raemaekers2017, section 12.3]. The divergence is about the subject of this lesson: **what counts as the interface?**
:::

A Brazilian study reaches the same question from the other side. Aline Brito and colleagues detected suspicious changes in Java libraries and asked the people who had made them. Of 151 cases with an answer, only 59 were acknowledged as breaks. Many of the others were in parts that the authors considered internal, without the name saying so [@brito2018, section IV]. The secret existed in the head of whoever wrote it, and the user had no way of knowing.

## Over the network, the wall is higher and so is the leak
A service called over the network looks like the perfect hiding place, because nobody can read `_items` on the other side. In exchange, the provider does not see the code of those who use it, and may change the answer while the program at the other end is running.

Souhaila Serbout and Cesare Pautasso studied the history of 3,075 network interfaces described in a standard format. Of these, 927 never made an incompatible change. Among those that did, in the best scenario, 517 always gave notice with a new major version number [@serbout2024]. Only 32% of the minor versions brought nothing but compatible changes [@serbout2024, p. 9].

Their classification is an application of our theorem, with something new. Of the 195 types of change, 33 were left as **undecidable**: reading the description does not tell you whether they break anything [@serbout2024, p. 5]. Adding a field to the answer is the typical case. If the interface said "ignore fields you do not know", the set $R(x)$ already included answers with extra fields, and nothing breaks. If it did not, a strict user may refuse.

| Change to the network interface | According to the theorem |
|---|---|
| accept a new optional parameter | safe: it accepts more |
| make an optional parameter mandatory | breaks: it accepts less |
| stop returning a promised field | breaks: it answers outside the agreement |
| return a new value in a closed list of states | breaks |
| return one field more | depends on whether the interface gave warning |

And what does the user do when the answer changes? Tiago Espinha and colleagues altered the answers received by 48 mobile phone applications. One field more troubled none of them. One field fewer brought down 10 [@espinha2014, section IV]. The applications tolerated what the rule tells them to tolerate. The study is from 2014, with applications chosen for their popularity.

There is a leak that the version number does not catch. If the service returns the database row as it stands, each column becomes a public field, including the one nobody should see. The answer deserves a structure of its own, written for the question. In Serbout's thesis, this separation between the internal and the published form appears among the patterns that allow change without breaking those who use the service [@serbout2025, p. 160 of the PDF]. The lesson [aula:versaoapi] deals with what to do when the break cannot be avoided.

## The criticism: hiding also gets in the way
Ostermann and colleagues wrote the most direct criticism we read. They do not propose abandoning information hiding. They say it has limits that custom does not discuss [@ostermann2011].

- **Performance does not fit into a short interface.** To those who care about time, memory or rounding, the representation matters. If the interface tells all of that, only one implementation satisfies it, and there is nothing left to hide [@ostermann2011, section 4.1].
- **Tightly linked parts have little to hide.** Their example is the Linux kernel, in which memory and the file system need to know about each other [@ostermann2011, section 4.2].
- **One cut serves only one point of view.** What is a detail to one group is central to another [@ostermann2011, section 4.3]. Tarr and colleagues had already argued that the dominant methods separate subjects along a single dimension, and that real problems have several that overlap [@tarr1999].
- **You have to guess the future.** Hiding what will change assumes you know what will change [@ostermann2011, section 4.4].

The attempt to solve the third point created a new problem. Aspect-oriented programming separates subjects that cut across the system, such as logging and security. Alberto Costa Neto showed, in his PhD at UFPE, in Brazil, that it can break the modularity of classes, because the aspect depends on their details with no contract. His proposal is to write design rules between the two sides and check them [@costaneto2010]. Moving the decision out of one place does not remove the need to agree on who depends on it.

## Code written by models: is the wall still useful?
Two questions are mixed together here. Do models **create** good walls? And do they **need** them?

On the first, two studies from 2026. Zushuai Zhang and colleagues gave three models a postgraduate assignment in Java and compared the projects with those of students from before and after code assistants. The models' projects had fewer classes and lower total coupling. It looked good. But the missing classes were the ones that represented concepts from the problem, and what was left was, on average, larger and more coupled [@zhang2026oo, section 5.1]. A module that does not exist shows up as a fault in no measure.

Yue Cai Zhu and colleagues had a set of agents write five programs, in four stages each. The number of signs of bad architecture grew almost in step with size, with a correlation of 0.94, and more detailed requests did not help. They call it a modular mirage when code is separated into files whose parts are still tangled together [@zhu2026, sections 4.2 and 4.3]. Be careful with the 0.94: it is a count, and a larger program has more of almost everything. There were 20 programs, from one model and one tool.

::: debate Wang and colleagues; this lesson's reply
**Wang and colleagues (2026)** argue, in an opinion paper, that hiding was created for people's short memory. A model reads far more at once. Forcing it to respect walls would be blindfolding it, and it would invent detours [@wang2026, p. 2 and 3].

**What weighs against.** The authors themselves acknowledge that these principles also serve to control dependencies, to verify and to let parts evolve separately [@wang2026, p. 2]. And this lesson's theorem says nothing about memory. It says which swaps are safe for **all** users, including those nobody on the project knows. A reader who sees the whole repository still does not see other people's programs.

**Where agreement is possible.** Inside a repository that the agent can read and test completely, the memory argument weakens. At the border with those outside, the compatibility argument stands. In this search we did not find an experiment that compares the two cases.
:::

## Symptoms of hiding too much
| Sign | What happened | Repair |
|---|---|---|
| a class with one method for each attribute | there is a wall, and no decision behind it | show the data, or replace the methods with questions from the problem |
| every new request changes the interface | the hidden decision was not the one that varies | redo the list of likely changes |
| users read the database directly | a question is missing at the counter | add the question |
| five layers that only pass the call along | each wall cost something and none keeps a secret | merge layers |

# agora
## Exercises, from the counter to the proof
::: exercicio Find the secret
For each module, say which decision it should hide and one detail that tends to leak: (a) sending messages; (b) calculating delivery charges; (c) searching for books.
::: solucao
One possible answer. (a) The supplier and the protocol; the supplier's error code leaks. (b) The table and the formula; the name of the courier leaks inside the value returned. (c) The way of indexing; the query syntax of the search engine leaks when the screen passes it on untranslated.
:::
:::

::: exercicio Close the leak
The `Stock` class in the "Predict" part returns the dictionary itself. Propose two repairs and say what each still reveals.
::: solucao
Returning `dict(self._items)` prevents alteration from outside, costs a copy, and still reveals that there is a dictionary with names and sums. Offering `names()` and `total(name)`, with the names sorted, reveals less: the list version can answer too. Alphabetical order becomes a promise, so write it on purpose or say that there is no order.
:::
:::

::: exercicio The price of the interface
In the options model, $\sigma = 100$ and $c = 5$ give a best point of about 16 modules. (a) What happens if a good tool cuts $c$ in half? (b) And if the field stops changing and $\sigma$ falls to 25?
::: solucao
(a) $N^* = \sigma^2/(8\pi c^2)$ depends on $1/c^2$, so half the cost quadruples the best point: close to 64. (b) $\sigma$ fell to a quarter, and the best point falls to 1/16 of the previous one: about 1. In a field that stands still, the model recommends a single module.
:::
:::

::: exercicio Another swap, another proof
The challenge's `Schedule` keeps the days in a set. Write the correspondence for a version that keeps a list of 31 true or false values, and prove that `is_free` and `book` give the same answers. What assumption is needed?
::: solucao
Correspondence: day $d$ is in the set if, and only if, position $d$ of the list is true. At the start, an empty set and all false correspond. `is_free(d)` answers the opposite of the same condition in both. `book(d)`: if taken, both return false and nothing changes; if free, both return true, one adds $d$ and the other marks position $d$, and the correspondence holds. By induction, the answers are the same. Assumption: $1 \le d \le 31$. With $d = 45$, the set accepts and the list fails. With $d = 0$ or a negative number, a Python list may accept it and mark the wrong position. The domain is part of the interface.
:::
:::

::: exercicio How many rounds are enough
In the program that shuffles the order, with three names, a test that demands a certain first name passes by luck in 1 of every 3 rounds. (a) What is the chance of it passing in 5 rounds in a row? (b) Another test fails in only one of the 6 possible orders. How many rounds give a 99% chance of catching it? (c) What can you conclude from a test that never failed?
::: solucao
(a) $(1/3)^5 = 1/243$, about 0.4%. (b) It passes with chance 5/6. We need $(5/6)^k \le 0.01$, and the smallest integer is $k = 26$. (c) That it does not depend on the order at the frequency you tested. It may depend on something else that the shuffling does not vary, such as time or the text of the error.
:::
:::

::: exercicio Who breaks
A booking service answers `free(day)` with `yes` or `no`. Use the interface theorem to judge three changes: (a) starting to answer `maybe` as well; (b) accepting dates in the following year, previously refused; (c) answering `no` for public holidays, for which it could previously answer `yes` or `no`.
::: solucao
(a) It breaks: `maybe` is outside the old set, and whoever handled only two cases fails. (b) Safe for correct users: the set of requests grew. Whoever used the refusal as a sign of "wrong year" suffers, if the refusal was part of what was promised; in that case the request was already accepted, with the answer "refused", and the change breaks. (c) Safe: the set of answers shrank. The discussion in item (b) shows why errors also have to be in the interface.
:::
:::

::: exercicio Qualifying level
Add to the stock's interface the question `deliveries(name)`, which returns how many deliveries there were. (a) Prove that no implementation whose state depends only on the sum for each name can answer it. (b) Generalise: what condition must the state of **any** implementation satisfy for a given interface? (c) What does this say about adding questions to a module?
::: solucao
(a) Compare two histories: one delivery of 250, and two deliveries of 200 and 50. The sums are equal, so the state is the same, and the answer would be too. But the right answers are 1 and 2. Contradiction.

(b) Say that two histories are **equivalent** when no later sequence of calls produces different answers after one and after the other. If two histories that are not equivalent led to the same state, the calls that follow would be answered alike, against the definition. So a correct implementation needs different states for histories that are not equivalent. The number of equivalence classes is the minimum number of states that the interface demands. It is the same reasoning used to find the smallest automaton that recognises a language.

(c) Each new question can separate histories that used to be equivalent, and never joins them. The larger interface demands more memory of the past and admits fewer implementations. Adding `deliveries` rules out the version that keeps only the sum. It is the exact form of Parnas's warning: revealing more than necessary restricts the systems you can build.
:::
:::

## A research plan that fits in a month
**Question.** In open Python projects, how often does the code of one package read underscored names from **another** package, and what happens when the other one changes?

1. Choose 30 projects with tests and declared dependencies.
2. Adapt the program from the "Line by line" part to point out accesses to `_name` that come from another package.
3. Check a sample of 100 accesses by hand and calculate the tool's precision.
4. Upgrade one dependency at a time and run the tests.
5. Compare the frequency of failures between dependencies with and without access to the inside.

**What may mislead you.** Python decides many things while running, so reading the code misses accesses. The projects that trespass may also be the most active ones. A test that passes does not prove that behaviour stayed the same. **What would change the conclusion.** If failures are similar in both groups, as with the recent Eclipse plug-ins, the underscore warns of a risk that rarely comes true.

# lembrar
## What is firm and what is a bet
| Claim | Status |
|---|---|
| two representations joined by a correspondence are indistinguishable | proved, within the assumptions |
| each extra question in the interface never enlarges the set of possible implementations | proved in exercise 8 |
| accepting more and varying less breaks no correct user | proved; real users are not always correct |
| the cut by decisions hits fewer modules in the changes Parnas imagined | shown in one small example, chosen by him |
| users end up depending on details that were not promised | measured in tests of Java projects and in Eclipse plug-ins |
| language models create worse modules than people | two small studies, with signs in the same direction |
| hiding decisions lowers the total cost of a project | plausible; in this search we did not find an experiment that measures it directly |

Parnas himself described as a subjective judgement the claim that the second cut is more comprehensible [@parnas1972, p. 1056].

## Open problems
::: aberto Noticing that behaviour has changed
A systematic review from 2026 gathered 97 studies on changes that break users. The tools are very accurate when the signature changes and cover little when only the behaviour does. The review lists this point among three open challenges [@chen2026revisao]. It is the case of 0.1 in this lesson: no signature changed. Running the clients' tests, as Chen and colleagues did, has already found new defects [@chen2020]. We do not know what part of the total this reaches.

**How to investigate.** Question: what part of the behavioural changes do users' tests find? Data: pairs of versions with a known change. Threat: we only know of those that somebody reported.
:::

::: aberto Do AI agents respect the wall?
Ferdous and colleagues compared 7,191 change requests made by agents with 1,402 made by people in Python projects. In code generation, the agents broke compatibility less often: 3.45% against 7.40%. In maintenance tasks, their risk rose, with 6.72% in refactoring and 9.35% in routine chores [@ferdous2026]. The measure is static and speaks of **potential** breaks.

**How to investigate.** Question: does a module guide in the repository reduce agents' access to other modules' insides? Method: the same tasks, with and without the guide, in random order. Threat: the agent may already have seen the repository during training.
:::

::: aberto A theory for what passes through the wall
Ostermann and colleagues propose looking for other logics to talk about modules, in which you can conclude something and go back on it when new information arrives [@ostermann2011]. It is a research invitation, and not a ready-made method.

**How to investigate.** Question: which assumptions do people make about a module without the interface stating them? Data: questions in code reviews and tests that failed after an internal swap.
:::

## A module guide on one page
This format, inspired by the guide of Parnas, Clements and Weiss, fits in the `README` of a small project:

| Module | Secret | Questions it answers | What it does not promise |
|---|---|---|---|
| stock | how deliveries are kept | total by name | order, history, response time |
| schedule | where the days are kept | is it free? book | days outside the month |
| report | page format | show the day's summary | position of the columns |

The last column is the most useful and the least often written. It answers, before the argument starts, what to do when somebody depends on something that was never promised.

1. List the decisions that may change in the coming year. If the list is empty, hide nothing.
2. Give each one an owner. If two decisions always change together, they are one.
3. Write the interface in the words of the problem and reread it looking for words of the solution.
4. Implement it in two ways, even if the second is a toy. Whatever does not fit the second has leaked.
5. Write down what you do not promise.
