# ideia
## The two words only make sense after the cut
A whole program, with no division at all, has neither cohesion nor coupling. It has pieces and links between the pieces. The two words are born when someone draws a line and says: this stays together, that stays outside. From then on, every link falls on one side. Either it joins two pieces of the same group, or it crosses the line.

Lionel Briand, Sandro Morasca and Victor Basili gave this a mathematical form that works for functions, files, tables or services [@briand1996, p. 5].

::: definicao Modular system
A system is a pair $(E, R)$: a set $E$ of elements and a set $R$ of relations between them. A **modular system** adds a division $M$, which places each element in one module and only one. The relations inside some module form the set $IR$. Those that cross a boundary are the others, $R - IR$.
:::

**Cohesion** is a measure taken over $IR$. **Coupling** is a measure taken over $R - IR$. The same link changes its name when the line moves, without anyone editing the code. That is why moving a function to another file can improve a project in which no calculation has changed.

The definition leaves two choices to you: what counts as an element and what counts as a relation. Almost every argument about whether "this code is coupled" is, underneath, a disagreement about the second choice.

## Five different relations share the same name
| Relation observed | How it is measured | What it cannot see |
|---|---|---|
| structural: one file calls or imports another | by reading the code | the rule copied into the lesson's three files |
| of execution: one called the other while the program ran | by recording the calls | whatever was not exercised in that period |
| evolutionary: both changed in the same commit | by reading the history | links that have not been exercised yet |
| of vocabulary: both talk about the same things | by comparing words in the code | equal rules written with different names |
| of work: whoever edits one needs to talk to whoever edits the other | by looking at tasks and people | conversations that leave no record |

The first is the oldest. The paper by Stevens, Myers and Constantine on structured design, from 1974, is the one that later work tends to cite when it treats coupling as the strength of the links between components [@stevens1974; @sousa2018, p. 26 of the PDF]. Twenty years later, Chidamber and Kemerer proposed six measures for object-oriented design and collected them from 634 classes at one company and 1,459 at another [@chidamber1993, p. 12 and 13]. One of them, CBO, counts how many other classes a class is coupled to.

The relation of execution exists because the text of a program does not always say who will be called. The "Watch it run" part shows a case.

The evolutionary one appeared in 1998. Gall, Hajek and Jazayeri analysed 20 releases, covering 21 months, of a telecommunications system with more than 10 million lines, without looking at the code. They compared the releases in which each program had changed. Then they opened the change reports to check whether the reason was the same, such as a defect with the same number [@gall1998, sections 3 and 4]. That second step tends to be forgotten by those who copy the first. The idea went on to gather several names: logical, evolutionary or change coupling. They are the same thing. It is the measure used in this lesson's challenge.

The one about vocabulary was put to the test by asking people. Bavota and colleagues showed pairs of classes from three Java systems to 76 participants, among them students, academics, professionals and 12 active developers of those systems. The measure based on vocabulary was the one that best followed what people called coupled [@bavota2013]. The authors explain why: part of the relation lives in the words of the code and does not show up in the calls.

The one about work comes from Cataldo and colleagues, who compared three families of dependency in projects from two companies, with 154 developers and eight years of activity between them. All of them were associated with more failures reported by customers. Logical dependencies explained most of the variation, and workflow dependencies weighed more than syntactic ones [@cataldo2009]. The relation that analysis tools show most readily was the one that explained least.

## Copying a number is also a dependency
Gustavo Oliva and Marco Aurélio Gerosa, from the University of São Paulo, recall the explanation Meilir Page-Jones gave for two pieces changing together: *connascence*, something like "being born together". It exists when changing one piece forces you to change the other, in some circumstance, for the program to stay correct [@oliva2015, p. 287]. This happens in two ways: one depends on the other, or both depend on a third thing, such as a requirement [@oliva2015, p. 288]. The workshop is the second way. The counter does not depend on the receipt. Both depend on the charge.

The scattered project and the gathered project both have three files that depend on the charge. The difference is in what each file needs to know:

- in the scattered one, each knows the **value** of the charge and the **formula** that applies it;
- in the gathered one, each knows the **name** `with_charge` and the order of the arguments.

The name rarely changes, and a wrong name speaks up: Python stops with `NameError` or `ImportError`. The value changes whenever the workshop adjusts its prices, and an old value says nothing. Gathering did not remove the coupling. It swapped a silent, unstable dependency for a loud, stable one.

## The lesson's number is an average over the future
"How many files a change touches" looks like a count. To compare projects, it has to become an expected value, that is, a weighted average.

::: definicao Expected cost of change
Let $C$ be the set of changes that may be requested, $p(c)$ the chance that the next request is $c$, and $T(c)$ the set of files that $c$ forces you to touch. The expected cost of the project is
$$ K = \sum_{c \in C} p(c)\,\lvert T(c)\rvert $$
:::

This sum can be read file by file. If you swap the order of the sum, $K$ is the total, over every file $f$, of the chance that $f$ is touched: $K = \sum_f \Pr[f \in T(c)]$. A file touched by almost every change contributes almost 1 by itself. Ten files that nobody opens contribute almost 0. The size of the project vanishes from the formula, as the lesson showed in practice.

The formula also shows the limit of the measure. $K$ depends on $p$, and $p$ speaks about the future. There is no such thing as a loosely coupled project in the abstract. There is a project that is loosely coupled **for the changes that are going to arrive**. The lesson [aula:ocultar] deals with how to choose that bet.

# imagine
## The card by the door solves the copy and creates a single point
The workshop gets the main thing right: three copies of a number are three chances to forget. The analogy misleads in three places.

- **Old paper stays in circulation.** Changing the card does not collect the leaflets already handed out. In software, that is the old version of the app on somebody's phone. Gathering the rule protects what you control.
- **A wrong card is wrong for everybody.** With three copies, one mistake hits one place. With a single one, it hits all three at once. The single copy needs more care, because its reach has grown.
- **Walking to the card costs something.** At the counter it is two steps. Between two services it is a call over the network, which can be slow or fail. Gathering inside a program and gathering behind the network are decisions with very different prices.

The analogy also hides a question: who may write on the card? If the counter wants to offer a discount on Tuesdays, the shared card becomes something to discuss. A gathered rule needs an owner.

# preveja
## Counting files or imports leads to the wrong guess
The lesson's question has a bait in it: the gathered project has more files, so it should be more work. The same bait has turned up at a large scale. MacCormack, Rusnak and Baldwin compared versions of Linux and Mozilla of similar size, with about 1,680 files each. Mozilla had **fewer** dependencies, 6,717 against 9,110. Even so, a change to one of its files could reach, on average, three times as many files [@maccormack2006, table 1].

Anyone looking only at the number of links would choose the wrong project. What decides is where they run, and the "Watch it run" part shows the calculation.

## Searching for the number finds less than you imagine
The prediction code looks for `"1.10" in text`. It works there because the three copies were written in the same way. See what happens when each person writes in their own style:

```python rodar
files = {
    "counter.py": "total = price * 1.10",
    "site.py": "shown = price * 1.1",
    "receipt.py": "line = price + price / 10",
    "app.js": "const total = price + charge(price, 10)",
}
for wanted in ["1.10", "1.1", "10"]:
    found = [name for name, text in files.items() if wanted in text]
    print(wanted, "->", len(found), "of", len(files), found)
```

All four files charge 10%. No search finds all four. And the widest one, for `10`, would also bring back network ports, page sizes and dates in a real project.

Copying a piece of code creates the dependency. Rewriting it in other words hides it. So the number of files you **find** is always a floor for the number of files the change **requires**.

## "I would remember the other copies"
This prediction has been tested. Juergens and colleagues examined five systems, four from companies and one open source, looking for copied pieces that had grown different from each other. Then they asked people who knew the code whether the difference was deliberate [@juergens2009, section 6].

| What they counted | Groups of copies |
|---|---|
| all the groups | 1,427 |
| with some difference between the copies | 724 |
| with an unintended difference | 203 |
| with an unintended difference that was a defect | 107 |

Of the differences nobody meant to create, about half were defects. The receipt that says 55 belongs to this family. The study has limits, which the authors state: the systems have no complete history, so we do not know whether each difference really came from a forgotten change. In one of the systems nobody could be consulted, and its differences were counted as intentional [@juergens2009, sections 5 and 7].

## Four common predictions and what contradicts them
| Prediction | Why it fails |
|---|---|
| fewer files, less work | the cost is per change, and a huge file is touched by almost all of them |
| no `import`, no dependency | a copy, a table and a shared format also link |
| if they changed together, one depends on the other | the commit may have mixed subjects |
| a good cohesion score, a good class | the measure can give a poor mark to a class in one piece and a better one to two loose halves, as the "Line by line" part shows |

# rodar
## Three copies: gather if more than a third of the changes are shared
The gathered project won in the lesson because the change requested applied to everyone. Suppose another request: only the site starts charging 8%. In the scattered project, you open `site.py`. In the gathered one, you open `site.py` and also `charge.py`, to create the exception.

Let us put both kinds of request into the same sum. There are $k$ copies of the rule. With chance $p$, the next change applies to all of them. With chance $1-p$, it applies to one only.

$$ K_{\text{apart}} = p\,k + (1-p) \qquad K_{\text{gathered}} = p + 2(1-p) $$

::: teorema Threshold for gathering
In this model, gathering touches fewer files on average if, and only if, $p > 1/k$.
:::

::: demonstracao
Gathering wins when $p + 2(1-p) < p\,k + (1-p)$. The left side is $2 - p$. The right side is $1 + p\,k - p$. Adding $p$ to both sides leaves $2 < 1 + p\,k$, that is, $p\,k > 1$. The steps hold in both directions.
:::

```python rodar
from fractions import Fraction


def expected(p, copies):
    apart = p * copies + (1 - p) * 1
    gathered = p * 1 + (1 - p) * 2
    return apart, gathered


for copies in [2, 3, 5]:
    print("copies:", copies, "| threshold:", Fraction(1, copies))
    for p in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(9, 10)]:
        apart, gathered = expected(p, copies)
        best = "tie" if apart == gathered else "gather" if gathered < apart else "keep apart"
        print(
            f"  p={float(p):.2f}  apart={float(apart):.2f}  gathered={float(gathered):.2f}  {best}"
        )
```

```svg alt="Chart with two lines. The one for the separate project rises from 1 to 3 files and the one for the gathered project falls from 2 to 1. They cross at one third" legenda="Three copies of the rule. The vertical axis counts files touched per change. To the left of the crossing, keeping them apart touches fewer files; to the right, gathering does."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="56" y="30" width="106.66666666666666" height="198" rx="0" fill="#2b2114" stroke="none" stroke-width="2" /><rect x="162.66666666666666" y="30" width="213.33333333333334" height="198" rx="0" fill="#13291f" stroke="none" stroke-width="2" /><path d="M56.0 30.0L56.0 228.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M56.0 228.0L376.0 228.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><text x="44" y="217" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="44" y="137" font-size="15" fill="#a9b7c6" text-anchor="end">2</text><text x="44" y="57" font-size="15" fill="#a9b7c6" text-anchor="end">3</text><path d="M56.0 212.0L376.0 52.0" fill="none" stroke="#fb8b8b" stroke-width="4" /><path d="M56.0 132.0L376.0 212.0" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="9 5"/><path d="M162.7 30.0L162.7 228.0" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><circle cx="162.7" cy="158.7" r="6" fill="#facc15"/><text x="109" y="50" font-size="15" fill="#facc15" text-anchor="middle">keep apart</text><text x="260" y="50" font-size="15" fill="#34d399" text-anchor="middle">gather</text><text x="242" y="100" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">apart</text><text x="370" y="186" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">gathered</text><text x="56" y="247" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="163" y="247" font-size="15" fill="#a9b7c6" text-anchor="middle">1/3</text><text x="376" y="247" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="216" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">chance that the change applies to all</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M56 132L163 159L376 212"/></circle></svg>
```

With two copies, more than half of the changes must be shared. With five, one fifth already pays. This gives a countable reason for the advice to wait for the third copy, which [aula:abstracao] discusses in depth.

The model belongs to this lesson, not to a study, and it makes strong assumptions. Every file costs the same. Nobody forgets a copy. An exception always touches the shared file. If forgetting a copy is expensive, the threshold falls, and exercise 4 asks for that calculation.

## One more dependency can link everything to everything
Counting the files that changed looks backwards. You can also look forwards: if I touch this file, how far **can** the effect travel? MacCormack, Rusnak and Baldwin called the answer propagation cost [@maccormack2006, p. 12].

::: definicao Propagation cost
In a system of $n$ files, let $V$ be the matrix in which $V_{ij} = 1$ when $i$ reaches $j$ by following dependencies, in any number of steps, including zero. The propagation cost is the fraction of filled cells:
$$ PC = \frac{1}{n^2}\sum_{i,j} V_{ij} $$
:::

```python rodar
def reach(graph, start):
    seen, stack = {start}, [start]
    while stack:
        for neighbour in graph[stack.pop()]:
            if neighbour not in seen:
                seen.add(neighbour)
                stack.append(neighbour)
    return seen


def cost(graph):
    return sum(len(reach(graph, x)) for x in graph) / len(graph) ** 2


paper = {"A": "BC", "B": "D", "C": "E", "D": "", "E": "F", "F": ""}
print("example from the paper:", f"{cost(paper):.1%}")

chain = {i: [i + 1] for i in range(9)} | {9: []}
ring = chain | {9: [0]}
star = {0: []} | {i: [0] for i in range(1, 10)}
for name, graph in [("chain", chain), ("ring", ring), ("star", star)]:
    links = sum(len(v) for v in graph.values())
    print(f"{name}: {links} dependencies, propagation {cost(graph):.0%}")
```

The first line reproduces the example in the paper, which gives 42%. The others compare three shapes with ten files. The chain and the star have the same nine dependencies, and one propagates almost three times as much as the other. In the ring, a tenth dependency closes the circle and takes the cost to 100%.

```svg alt="Three drawings of dots joined by arrows: a chain at 55 per cent, a star at 19 per cent and a ring at 100 per cent, with the arrow that closes the ring highlighted" legenda="The percentages come from the program, with ten files; the drawing uses six to fit. The thick red arrow closes the ring and lets every file reach every other."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="68" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">chain</text><text x="200" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">star</text><text x="332" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">ring</text><path d="M68.0 60.0L68.0 61.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 60.0) rotate(90)"/><path d="M68.0 84.0L68.0 85.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 84.0) rotate(90)"/><path d="M68.0 108.0L68.0 109.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 108.0) rotate(90)"/><path d="M68.0 132.0L68.0 133.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 132.0) rotate(90)"/><path d="M68.0 156.0L68.0 157.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 156.0) rotate(90)"/><circle cx="68.0" cy="52.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="76.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="100.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="124.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="148.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="172.0" r="8" fill="#6aaeff"/><path d="M200.0 76.0L200.0 94.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(200.0 93.0) rotate(90)"/><path d="M234.2 100.9L217.1 106.4" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(218.1 106.1) rotate(162)"/><path d="M221.2 141.1L210.6 126.6" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(211.2 127.4) rotate(-126)"/><path d="M178.8 141.1L189.4 126.6" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(188.8 127.4) rotate(-54)"/><path d="M165.8 100.9L182.9 106.4" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(181.9 106.1) rotate(18)"/><circle cx="200.0" cy="68.0" r="8" fill="#34d399"/><circle cx="241.8" cy="98.4" r="8" fill="#34d399"/><circle cx="225.9" cy="147.6" r="8" fill="#34d399"/><circle cx="174.1" cy="147.6" r="8" fill="#34d399"/><circle cx="158.2" cy="98.4" r="8" fill="#34d399"/><circle cx="200.0" cy="112.0" r="11" fill="#facc15"/><path d="M338.9 72.0L356.2 82.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(355.4 81.5) rotate(30)"/><path d="M370.1 98.0L370.1 118.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(370.1 117.0) rotate(90)"/><path d="M363.2 138.0L345.9 148.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(346.7 147.5) rotate(150)"/><path d="M325.1 152.0L307.8 142.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(308.6 142.5) rotate(-150)"/><path d="M293.9 126.0L293.9 106.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(293.9 107.0) rotate(-90)"/><path d="M300.8 86.0L318.1 76.0" fill="none" stroke="#fb8b8b" stroke-width="3.5" /><path d="M0 -5L9 0L0 5z" fill="#fb8b8b" transform="translate(317.3 76.5) rotate(-30)"/><circle cx="332.0" cy="68.0" r="8" fill="#c084fc"/><circle cx="370.1" cy="90.0" r="8" fill="#c084fc"/><circle cx="370.1" cy="134.0" r="8" fill="#c084fc"/><circle cx="332.0" cy="156.0" r="8" fill="#c084fc"/><circle cx="293.9" cy="134.0" r="8" fill="#c084fc"/><circle cx="293.9" cy="90.0" r="8" fill="#c084fc"/><text x="68" y="216" font-size="24" fill="#6aaeff" text-anchor="middle" font-weight="700">55%</text><text x="200" y="216" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">19%</text><text x="332" y="216" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">100%</text><text x="68" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">9 links</text><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">9 links</text><text x="332" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">10 links</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M332 68L370 90L370 134L332 156L294 134L294 90Z"/></circle></svg>
```

::: teorema Limits of propagation cost
For $n$ files, $1/n \le PC \le 1$. The minimum occurs only when there is no dependency between different files. The maximum occurs only when every file reaches all the others. A chain of $n$ files has $PC = (n+1)/(2n)$, and a single dependency from the last to the first takes it to 1.
:::

::: demonstracao
Each file reaches itself, so the sum has at least $n$ filled cells and at most $n^2$. Dividing by $n^2$ gives the limits. The sum is $n$ exactly when nobody reaches another file, which is the same as having no dependency between different files. It is $n^2$ exactly when they all reach each other. In the chain, file $i$ reaches the files from $i$ to $n$, which are $n - i + 1$. The sum from 1 to $n$ is $n(n+1)/2$, and dividing by $n^2$ gives $(n+1)/(2n)$. With the way back from the last to the first, any file gets to the end of the chain, jumps to the start and goes on to wherever it likes. So $PC = 1$.
:::

The consequence is practical. A new `import` does not always cost the same: in one place it changes nothing, in another it closes a cycle that takes in the whole project. That is why so many teams forbid cycles with an automatic test and tolerate many other dependencies.

The best-known real case is Mozilla. Between April and December 1998, a redesign meant to make it more modular brought its propagation cost down from 17.35% to 2.78% [@maccormack2006, p. 20]. The paper measures the structure. It does not measure whether the work became faster.

## The text says who may be called, and the run says who was
In the code below, the `Till` class never writes the name of any charge. A reading of the text finds no link between it and `FullCharge`. When it runs, the link appears, and with a weight.

```python rodar
from collections import Counter

calls = Counter()


class Till:
    def charge(self, price, rule):
        calls["Till", type(rule).__name__] += 1
        return rule.apply(price)


class FullCharge:
    def apply(self, price):
        return price * 110 // 100


class NoCharge:
    def apply(self, price):
        return price


def working_day():
    for customer in range(1000):
        Till().charge(50, NoCharge() if customer % 100 == 0 else FullCharge())


working_day()
print("charge names written in Till: 0")
for (source, target), times in sorted(calls.items()):
    print(source, "called", target, times, "times")
```

This is the difference between **static** coupling, read in the text, and **dynamic** coupling, counted while the program runs. Henning Schnoor and Wilhelm Hasselbring asked whether the two agree. They instrumented a commercial system in real use for four periods of four weeks and recorded almost 4 billion calls. Then they compared the lists of classes ordered from highest to lowest coupling [@schnoor2019, sections 5 and 6].

The measure of comparison is the share of pairs that appear in swapped order: 0 means identical lists, 0.5 is what you expect from two random lists. Between the static reading and the weighted count, the average per class was between 0.39 and 0.41. Per package, between 0.33 and 0.35 [@schnoor2019, tables 2 to 5]. The lists are related, and four in every ten pairs change places. Anyone choosing what to separate by looking only at the text may miss the busiest point of the system. The study covers a single program, with students on a course as its users.

The two rulers serve different questions. To know what a change may break, the text. To know what will suffer if a call goes over the network, the run.

## Measure your own repository
The experiment below creates a small repository and counts how many files each commit touched. The last three lines are the ones that matter. Run them inside a project of yours.

```shell rodar
git init -q workshop && cd workshop
echo 1 > charge.py; echo 1 > site.py; echo 1 > receipt.py
git add . && git commit -q -m "first version"
echo 2 > charge.py; git commit -q -a -m "raise the charge"
echo 2 > site.py; echo 2 > receipt.py; git commit -q -a -m "change the footer"
echo 3 > site.py; git commit -q -a -m "fix the title"
git log --name-only --format=format:@ |
  awk '/^@/ {if (n) print n; n = 0; next} NF {n++} END {if (n) print n}' |
  sort -n | awk '{v[NR] = $1; s += $1} END {print NR " commits, mean " s/NR ", largest " v[NR]}'
```

When you read the result for your project, prefer the median and the percentiles to the mean. A few enormous changes pull the mean upwards. In Mozilla, only 5.93% of the patches altered more than 11 files, according to a survey cited by Luciana Silva [@silva2015, p. 46]. Set aside the first commit and automatic formatting too, since they say nothing about coupling.

# linhas
## What a measure must respect to be called cohesion or coupling
Line 13 of the prediction counts files in which a piece of text appears. It is an honest measure for that case. To know whether any given number deserves the name of cohesion or coupling, Briand, Morasca and Basili proposed properties it should satisfy [@briand1996, p. 15 to 19]. In words:

| Property | Cohesion | Coupling |
|---|---|---|
| range | lies between 0 and a maximum, so that modules of different sizes can be compared | is never negative, and has no maximum |
| zero | is 0 if there is no internal link | is 0 if no link crosses the boundary |
| new link | one more internal link does not lower it | one more external link does not lower it |
| merging modules | joining two modules unrelated to each other does not raise it | joining two modules does not raise it; if they were unrelated, it is the sum of the two |

The authors warn that the set is neither complete nor fully objective, and that other choices would be possible [@briand1996]. Even so, it already rejects measures that were proposed in earnest. One example from the paper itself: using the **median** coupling between pairs as the mark for the system. If you add a weak link, the median may fall, and the mark improves because the project became more connected [@briand1996, p. 20].

## Zero coupling exists, and it is called a single file
The properties lead to a result that changes how you use the two words.

::: teorema Neither measure chooses the cut by itself
In any system: (a) the cut that puts everything in a single module has coupling 0; (b) the cut that puts each element in its own module has cohesion 0, if no element is related to itself.
:::

::: demonstracao
(a) With one module, every relation is internal, so $IR = R$ and $R - IR$ is empty. By the zero property, coupling is 0, the lowest value possible. (b) With one element per module, an internal relation would have to link the element to itself. Since that does not happen, $IR$ is empty, and cohesion is 0.
:::

Whoever is given the target "reduce coupling" can meet it by pasting the files together. Whoever is given "split into smaller parts" can meet it until all cohesion is destroyed. A decision about where to cut needs both forces at once, or a cost that combines them.

The experiment uses a cost inspired by the one from MacCormack and colleagues. A link inside a module costs the square of the module's size. A link that crosses costs the square of the system's size [@maccormack2006, p. 14]. The system has two tightly linked trios and a bridge between them, and the program tests every possible cut.

```python rodar
elements = "abcdef"
links = ["ab", "bc", "ac", "de", "ef", "df", "cd"]


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield [first] + p
        for i in range(len(p)):
            yield p[:i] + [first + p[i]] + p[i + 1 :]


def outside(p):
    return sum(not any(a in m and b in m for m in p) for a, b in links)


def cost(p):
    total = 0
    for a, b in links:
        together = [m for m in p if a in m and b in m]
        total += len(together[0]) ** 2 if together else len(elements) ** 2
    return total


every = list(partitions(elements))
print("possible cuts:", len(every))
print("lowest coupling:", min(every, key=outside), "with", min(map(outside, every)))
print("lowest cost:", min(every, key=cost), "with", min(map(cost, every)))
print("all together costs", cost(["abcdef"]), "and all apart costs", cost(list(elements)))
```

```svg alt="The same graph of six letters cut in two ways. On the left, one block with everything and a cost of 252. On the right, two trios joined by a bridge and a cost of 90" legenda="The single block has zero coupling and costs more, because every link lives in a module of six. The two trios pay for one crossing, in yellow, and cost less."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><text x="100" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">one module</text><text x="300" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">two modules</text><path d="M200.0 14.0L200.0 186.0" fill="none" stroke="#33414f" stroke-width="2" /><rect x="18" y="34" width="164" height="100" rx="14" fill="#1b2a3a" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 4"/><path d="M40.0 56.0L40.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M40.0 112.0L82.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M40.0 56.0L82.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M118.0 84.0L160.0 56.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M160.0 56.0L160.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M118.0 84.0L160.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M82.0 84.0L118.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle cx="40.0" cy="56.0" r="11" fill="#6aaeff"/><text x="40" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">a</text><circle cx="40.0" cy="112.0" r="11" fill="#6aaeff"/><text x="40" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">b</text><circle cx="82.0" cy="84.0" r="11" fill="#6aaeff"/><text x="82" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">c</text><circle cx="118.0" cy="84.0" r="11" fill="#6aaeff"/><text x="118" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">d</text><circle cx="160.0" cy="56.0" r="11" fill="#6aaeff"/><text x="160" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">e</text><circle cx="160.0" cy="112.0" r="11" fill="#6aaeff"/><text x="160" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">f</text><rect x="218" y="34" width="80" height="100" rx="14" fill="#13291f" stroke="#34d399" stroke-width="2" /><rect x="302" y="34" width="80" height="100" rx="14" fill="#13291f" stroke="#34d399" stroke-width="2" /><path d="M240.0 56.0L240.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M240.0 112.0L282.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M240.0 56.0L282.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M318.0 84.0L360.0 56.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M360.0 56.0L360.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M318.0 84.0L360.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M282.0 84.0L318.0 84.0" fill="none" stroke="#facc15" stroke-width="4" /><circle cx="240.0" cy="56.0" r="11" fill="#6aaeff"/><text x="240" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">a</text><circle cx="240.0" cy="112.0" r="11" fill="#6aaeff"/><text x="240" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">b</text><circle cx="282.0" cy="84.0" r="11" fill="#6aaeff"/><text x="282" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">c</text><circle cx="318.0" cy="84.0" r="11" fill="#6aaeff"/><text x="318" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">d</text><circle cx="360.0" cy="56.0" r="11" fill="#6aaeff"/><text x="360" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">e</text><circle cx="360.0" cy="112.0" r="11" fill="#6aaeff"/><text x="360" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">f</text><text x="100" y="160" font-size="15" fill="#a9b7c6" text-anchor="middle">nothing crosses</text><text x="300" y="160" font-size="15" fill="#facc15" text-anchor="middle">one link crosses</text><text x="100" y="182" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">cost 252</text><text x="300" y="182" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">cost 90</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" repeatCount="indefinite" path="M294 84H306"/></circle></svg>
```

The lowest coupling chooses the single block. The lowest cost finds the two trios. Notice the last line: joining everything and separating everything tie at the worst value, 252. The exponent 2 is a choice. The authors say there is no right value and recommend testing whether the conclusion survives a change [@maccormack2006, p. 14].

With six elements there are 203 cuts. The number grows so fast that, in a real system, programs look for a good solution with no guarantee of finding the best.

## The automatic judge disagrees with itself
If a program can test every cut of six elements, why not let it divide the system? The idea is called clustering, and it is decades old. The program looks for the cut that gets the best mark. So everything depends on the mark.

One widely used mark, TurboMQ, gives each module the fraction $\mu/(\mu + \epsilon/2)$, where $\mu$ is the number of internal links and $\epsilon$ the number that leave or enter. Then it adds them up. Since the sum favours whoever creates many modules, Lutellier and colleagues started dividing it by the number of modules [@lutellier2018, section 5.5]. See both versions on our graph:

```python rodar
links = ["ab", "bc", "ac", "de", "ef", "df", "cd"]


def factor(module):
    inside = sum(a in module and b in module for a, b in links)
    outside = sum((a in module) != (b in module) for a, b in links)
    return inside / (inside + 0.5 * outside) if inside else 0


for cut in [["abcdef"], ["abc", "def"], ["ab", "c", "d", "ef"]]:
    total = sum(map(factor, cut))
    print(cut, f"sum {total:.2f}, mean {total / len(cut):.2f}")
```

The sum prefers the two trios. The mean prefers the single block, with full marks. The authors report the same defect in real systems: joining everything guarantees 100% [@lutellier2018, section 7.1]. It is the previous theorem, now hidden inside a tool.

The other way to judge is to compare with the cut that the project's own people recognise as right. Obtaining that cut for the Chromium browser took two years of conversations with the team. With it in hand, the authors compared nine variants of techniques on five systems [@lutellier2018, sections 1 and 3].

| System | Best clustering technique | Using the folders as they are |
|---|---|---|
| Bash | 59 | 57 |
| ITK | 68 | 59 |
| Chromium | 79 | 69 |
| ArchStudio | 78 | 88 |
| Hadoop | 41 | 63 |

The numbers measure similarity to the recognised cut, from 0 to 100, always in each technique's best configuration [@lutellier2018, tables 2 to 6]. In two of the five systems, the division into folders that already existed came closer than any algorithm. One discount is due: in some of the systems the reference cut was itself born from the folder structure, which favours the last column. And, with the other similarity measure in the same paper, the folders win in only one system, Hadoop [@lutellier2018, tables 7 to 11]. Even the judge of the judge matters.

The kind of data matters too. Replacing "this file includes that one" with "this one uses a symbol from that one" improved almost every result [@lutellier2018, section 6.1]. A clustering made with badly extracted dependencies measures the extraction.

## What LCOM actually measures
The LCOM measure, by Chidamber and Kemerer, stands for "lack of cohesion in methods". Count the pairs of methods with no variable in common, $\lvert P\rvert$, and the pairs that have one, $\lvert Q\rvert$. The result is $\lvert P\rvert - \lvert Q\rvert$, or 0 if the sum is negative. If no method uses a variable, the definition also gives 0. The authors suggest reading a high value as a sign that the class is trying to do too many things and should perhaps be split [@chidamber1993, p. 25 to 28].

The program calculates LCOM and two other measures. "Pieces" counts how many groups of methods have no link at all between them. "Density" is the fraction of pairs that share something.

```python rodar
from itertools import combinations


def lcom(methods):
    if not any(methods):
        return 0
    pairs = list(combinations(methods, 2))
    sharing = sum(bool(a & b) for a, b in pairs)
    return max(len(pairs) - 2 * sharing, 0)


def pieces(methods):
    groups = []
    for m in methods:
        joined = [g for g in groups if g & m]
        groups = [g for g in groups if not g & m] + [set(m).union(*joined)]
    return len(groups)


def density(methods):
    pairs = list(combinations(methods, 2))
    return sum(bool(a & b) for a, b in pairs) / len(pairs)


halves = [{"name"}] * 5 + [{"price"}] * 5
classes = {
    "chain": [{i, i + 1} for i in range(10)],
    "two halves": halves,
    "halves and constructor": halves + [{"name", "price"}],
    "no attribute": [set()] * 4,
    "one uses an attribute": [{"name"}] + [set()] * 3,
}
print("class                  LCOM   pieces    density")
for name, c in classes.items():
    print(f"{name:<22} {lcom(c):>4} {pieces(c):>8} {density(c):>10.2f}")
```

```svg alt="Three drawings. A chain of methods with LCOM 27. Two groups of methods, each around its own variable, with LCOM 5. The same groups joined by a red constructor, with LCOM 0" legenda="Circles are methods and squares are variables, in a reduced version; the values come from the program, with ten methods, plus the constructor in the third case. The red constructor touches both variables, and that alone turns the mark into zero."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="68" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">chain</text><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">two halves</text><text x="332" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">with constructor</text><path d="M92.0 50.0L44.0 70.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M44.0 70.0L92.0 90.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M92.0 90.0L44.0 110.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M44.0 110.0L92.0 130.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M92.0 130.0L44.0 150.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="92.0" cy="50.0" r="8" fill="#6aaeff"/><circle cx="44.0" cy="70.0" r="8" fill="#6aaeff"/><circle cx="92.0" cy="90.0" r="8" fill="#6aaeff"/><circle cx="44.0" cy="110.0" r="8" fill="#6aaeff"/><circle cx="92.0" cy="130.0" r="8" fill="#6aaeff"/><circle cx="44.0" cy="150.0" r="8" fill="#6aaeff"/><path d="M154.0 56.0L170.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M186.0 56.0L170.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M170.0 84.0L170.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="154.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="186.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="170.0" cy="84.0" r="8" fill="#6aaeff"/><rect x="161" y="111" width="18" height="18" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><path d="M214.0 56.0L230.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M246.0 56.0L230.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M230.0 84.0L230.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="214.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="246.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="230.0" cy="84.0" r="8" fill="#6aaeff"/><rect x="221" y="111" width="18" height="18" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><path d="M286.0 56.0L302.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M318.0 56.0L302.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M302.0 84.0L302.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="286.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="318.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="302.0" cy="84.0" r="8" fill="#6aaeff"/><path d="M302.0 120.0L332.0 150.0" fill="none" stroke="#fb8b8b" stroke-width="3" /><rect x="293" y="111" width="18" height="18" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><path d="M346.0 56.0L362.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M378.0 56.0L362.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M362.0 84.0L362.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="346.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="378.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="362.0" cy="84.0" r="8" fill="#6aaeff"/><path d="M362.0 120.0L332.0 150.0" fill="none" stroke="#fb8b8b" stroke-width="3" /><rect x="353" y="111" width="18" height="18" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><circle cx="332.0" cy="150.0" r="10" fill="#fb8b8b"/><text x="200" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">nothing in common</text><text x="68" y="196" font-size="19" fill="#fb8b8b" text-anchor="middle" font-weight="700">LCOM 27</text><text x="200" y="196" font-size="19" fill="#facc15" text-anchor="middle" font-weight="700">LCOM 5</text><text x="332" y="196" font-size="19" fill="#34d399" text-anchor="middle" font-weight="700">LCOM 0</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">zero would be the perfect mark</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M302 120L332 150L362 120"/></circle></svg>
```

Read the table looking for the class you would split. It is the second: half looks after the name, half after the price.

- **LCOM** accuses the chain, which is a single piece, with 27, and gives 5 to the glued halves.
- **Density** is fooled too: 0.20 for the chain and 0.44 for the halves.
- **Pieces** gets it right, until somebody writes a constructor. It touches both variables, links everything, and all three measures now approve of the class. LCOM becomes 0.

The last two lines show the worst of it. Four methods with no variable at all receive LCOM 0, the perfect mark. Make one of them use a variable, and the mark worsens to 6.

::: teorema LCOM does not grow with the lack of cohesion
(a) A chain of $n \ge 4$ methods, each sharing a variable only with its neighbour, has LCOM $(n-1)(n-4)/2$, which grows without limit, although the class is a single piece. (b) There are classes in which adding an internal relation raises LCOM.
:::

::: demonstracao
(a) There are $n(n-1)/2$ pairs, and $n-1$ of them share something. So $\lvert P\rvert - \lvert Q\rvert = n(n-1)/2 - 2(n-1) = (n-1)(n-4)/2$, which is positive for $n > 4$ and grows with the square of $n$. (b) Take a class with $n \ge 2$ methods that use no variable: LCOM is 0. Make one method use a variable. Now there is use, no pair shares anything, and LCOM is $n(n-1)/2 > 0$.
:::

None of this is our discovery. Briand, Daly and Wüst gathered the cohesion measures for classes and tested each against the four properties. LCOM failed on range and on monotonicity, with the same anomaly as in part (b). They also cite the chain, proposed by Hitz and Montazeri, with the values 2, 5, 9 and 14 for 5, 6, 7 and 8 methods [@briand1998, p. 92 and 93]. The formula above gives the same four numbers. Only three families of measure met every property, and meeting them, they say, does not yet prove usefulness [@briand1998, p. 90 and 91].

So what does LCOM measure? A mixture of three things: how many methods the class has, because pairs grow with the square; how many of them only read or write one variable, because each becomes a pair with nothing in common; and, last, the link between the methods. In a study with systems built by students, it was the only one of the six measures with no significant relation to defects. The reason given was the excess of zeros [@briand1998, p. 103].

The practical conclusion is modest. Count the pieces without the constructor and without the methods that only read or write. If there is more than one, read the class. If there is one, the measure has said nothing about the reason the parts are together, which is the question of [aula:srp].

## The pair that changes together: support, confidence and what they lack
The lesson's challenge counts how many times each pair changed together. Zimmermann and colleagues turned that count into a recommendation, in the style of "whoever changed this function also changed that one" [@zimmermann2005]. Two measures order the suggestions:

- **support**: in how many commits both sides changed together;
- **confidence** of the rule "if A changed, B changes": support divided by the number of commits that changed A.

In the challenge, `receipt` and `site` have support 3. The confidence from receipt to site is $3/3 = 1$. From site to receipt it is $3/4$. The relation has a direction: the receipt never changed without the site, and the site has changed without the receipt.

One question is missing: could this result be chance? The site changed in 4 of the 5 commits. Almost any file would look linked to it. **Lift** corrects this by dividing the confidence by the normal frequency of B. And the chance of such a meeting in a random draw comes from counting combinations.

::: definicao Chance of coincidence
In $N$ commits, file A changed in $a$ and file B in $b$. If the $b$ commits of B were drawn without looking at A, the chance of at least $s$ meetings would be
$$ \Pr[X \ge s] = \sum_{k \ge s} \frac{\binom{a}{k}\binom{N-a}{b-k}}{\binom{N}{b}} $$
:::

```python rodar
from math import comb


def by_chance(commits, a, b, together):
    """Chance of at least `together` meetings if the commits were drawn at random."""
    cases = sum(comb(a, k) * comb(commits - a, b - k) for k in range(together, min(a, b) + 1))
    return cases / comb(commits, b)


for commits, a, b, together in [(5, 4, 3, 3), (50, 4, 3, 3), (500, 40, 30, 3), (500, 40, 30, 15)]:
    confidence = together / b
    lift = confidence / (a / commits)
    print(
        f"{commits} commits, {a} and {b} changes, {together} together: "
        f"confidence {confidence:.2f}, lift {lift:.2f}, chance {by_chance(commits, a, b, together):.2g}"
    )
for files in [3, 30, 300]:
    print("one commit with", files, "files creates", comb(files, 2), "pairs")
```

The first line is the lesson's challenge. The confidence is total, and yet a random draw would produce the three meetings 40% of the time. The same numbers over 50 commits no longer look like luck. That is why the challenge's explanation says "a clue, not proof": with five commits, even the clue is weak.

Two cautions. A project with 1,000 files has 499,500 pairs, and some will coincide by bad luck even at odds of one in a thousand. And commits are not independent draws: in the same week, the same person works on the same subject. The calculation is a baseline for being suspicious, and not a verdict.

The last three lines of the output explain a cleaning rule. A commit that touches 300 files creates 44,850 pairs in one go. Zimmermann and colleagues ignored changes with more than 30 items [@zimmermann2005, p. 432]. Silva discarded commits spread over more than ten packages [@silva2015, p. 45]. Without this cut, a single automatic formatting run dominates the result.

## Two rulers together find more than the better one alone
Changing a file and finding out what else must change is the most practical use of all this. Hassan and Holt compared four sources of suggestion on five open systems. History found 87% of what was missing, but only 6% of the suggestions were right. Following only the calls in the code did worse [@oliva2015, p. 313].

Malcom Gethers, in a PhD thesis, joined history with the similarity of vocabulary between files. On the Apache server, in lists of 30 suggestions, vocabulary found 58% of the right files, history found 51%, and the two together, 70% [@gethers2012, p. 112]. The explanation is in another table: the hits they had in common never exceeded 46% [@gethers2012, p. 110]. The two rulers see different links, as the table of five relations at the start of the lesson foresaw.

The price shows there too. With 30 suggestions, only 4% to 6% were right, depending on the option [@gethers2012, p. 114]. That is about two hits per list. For someone reviewing a risky change, the list is worth reading. As an alarm on every commit, nobody would put up with it.

# quebre
## A large class has more of everything, defects included
Many studies have shown that more coupled classes have more defects. In 2001, El Emam and colleagues asked an awkward question: what if both grow only because the class is large? In a C++ telecommunications system, they found a strong effect of size and cast doubt on the earlier validations [@elemam2001].

The experiment shows how this happens. The data are drawn at random for the lesson, and in them coupling does **not** cause any defect. Both depend only on size.

```python rodar
import random
from statistics import correlation


def sample(how_many, seed):
    draw = random.Random(seed)
    size = [draw.randint(20, 1000) for _ in range(how_many)]
    coupling = [t / 50 + draw.uniform(-4, 4) for t in size]
    defects = [t / 100 + draw.uniform(-3, 3) for t in size]
    return size, coupling, defects


size, coupling, defects = sample(2000, seed=13)
raw = correlation(coupling, defects)
cs, ds = correlation(coupling, size), correlation(defects, size)
partial = (raw - cs * ds) / ((1 - cs**2) * (1 - ds**2)) ** 0.5
print(f"coupling and defects: {raw:.2f}")
print(f"the same relation, with size taken out: {partial:.2f}")
```

The 0.80 relation would impress people in a report. With size taken out, 0.02 is left. Zhou, Leung and Xu repeated the question for the tendency to change, with data from Eclipse. They found the same kind of confusion: for many measures, size explains the whole association or even reverses its sign [@zhou2009].

```svg alt="A size box at the top sends arrows to coupling and to defects. Between the two lower boxes there is only a dashed line marked 0.80" legenda="The yellow arrows are the only causes in the experiment. The dashed line is the correlation seen by anyone who did not measure size."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="130" y="20" width="140" height="46" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="200" y="49" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">size</text><rect x="14" y="140" width="150" height="46" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="89" y="169" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">coupling</text><rect x="236" y="140" width="150" height="46" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="311" y="169" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">defects</text><path d="M168.0 68.0L109.4 132.1" fill="none" stroke="#facc15" stroke-width="3" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(110.1 131.4) rotate(132)"/><path d="M232.0 68.0L290.6 132.1" fill="none" stroke="#facc15" stroke-width="3" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(289.9 131.4) rotate(48)"/><path d="M168.0 163.0L232.0 163.0" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="6 5"/><text x="200" y="132" font-size="18" fill="#a9b7c6" text-anchor="middle" font-weight="700">0.80</text><text x="200" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">associated, with neither causing the other</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 68L104 138"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M232 68L296 138"/></circle></svg>
```

The discussion did not stop there. Tahir, Bennin, Xiao and MacDonell redid the analysis over 23 systems, against the single system with 174 classes in the 2001 study. The role of size appeared most consistently precisely in coupling between classes, CBO: in 13 of the 23 systems, in the model that counts defects [@tahir2021, section 4.2]. The authors conclude that the effect varies from system to system and should be examined in each data set.

The tables for the two systems they detail hold something useful for our question. In Mylyn and in Xerces, after size was put into the model, CBO **remained** associated with defects, with a smaller effect. LCOM did not: what was left of it could no longer be told from zero [@tahir2021, tables 5 and 6]. This reading is the lesson's own, on two systems. It suggests that part of the signal of coupling belongs to coupling, and that much of LCOM's signal was size.

A correlation with no control for size, then, will not do as an argument. And with control, the answer is neither "nothing" nor "everything".

## What is known about changing together and breaking
Kirbas and colleagues looked at seven years of two industrial systems, a legacy financial one and a telecommunications one, with 176 thousand files. Three of their results are worth more than the headline [@kirbas2017].

- **The strength varies a great deal.** Across modules, the correlation between joint change and defects went from 0 to 0.8. In some of them there was no relation at all [@kirbas2017, p. 11].
- **The effect per file is small.** In the final model, each extra file that changes jointly multiplies the odds of a defect by 1.08. Each extra developer multiplies them by 2.67 [@kirbas2017, p. 10].
- **The path of the defect is the one in this lesson.** Reading cases by hand, they found faults in which a change had not reached every linked file, with no structural link between those files [@kirbas2017, p. 9].

The second item needs care. The two ratios use different units, a file and a person, and do not form a direct ranking. Even so, they fit the finding by Cataldo and colleagues on work dependencies [@cataldo2009]. Looking only at the code shows you part of the story. The link between design and organisation is the subject of [aula:conway].

The same pattern appears in an open project. Igor Wiese and colleagues, from universities in Paraná and São Paulo, Brazil, followed six releases of Apache Aries. Among the pairs that most often changed together, 57% to 100% had at least one defect linked to them, depending on the release, and the overall correlation was moderate, 0.46 [@wiese2015, section 3.1]. That correlation does not discount size, and fixing a defect itself creates the pair. Exercise 9 asks you to untie that knot.

## Is copying always bad? Two studies, two answers
::: debate Juergens and colleagues on one side; Kapser and Godfrey on the other
**Juergens and colleagues (2009)** started from the differences between copies and asked which were defects. They found 107 faulty groups in five systems and concluded that copying matters [@juergens2009].

**Kapser and Godfrey (2008)** started from the copies and asked which made sense as design. In the Apache server, with pieces of 30 tokens or more, 71% of 59 groups were judged good. In Gnumeric, under the same condition, 33% [@kapser2008, section 4.6]. Copying to experiment without risking the stable part, or to serve two platforms, was often the better choice.

Both can be right, because they answer different questions. One measures what happens when the copies **should** be equal. The other shows that many **should not**. Their limits differ too: in the study by Kapser and Godfrey each case was judged by one of the authors, as they themselves point out [@kapser2008, section 4.7].
:::

The lesson [aula:abstracao] enters this dispute with more studies. What matters here is the link with the threshold model, which joins the two. A copy born to diverge has a low $p$, and gathering it would cost more. A copy that stands for a single rule has $p$ close to 1, and each one is a receipt saying 55, waiting for its turn.

## Gathering the rule also decides who waits
The threshold $1/k$ counts files. It doesn't count who has to ask whose permission. When three copies become one, someone gains the right to say "not yet", and that seldom shows up in the design. The company, the people and the numbers in this scene are fictional.

A chain of car parks allows a few minutes' grace on the way out. The number lives in three programs: the **barrier**, the **cash desk** and the **app**. In March the grace period went from 10 to 15 minutes. The cash desk was left behind and wrongly charged £12 to 212 people. Hermínio, the director, paid back £2,544 and wrote to everyone: "from now on this rule exists in one place only".

The year's history seems to prove him right. The rule changed 20 times, and 8 of the changes applied to all three programs. That is 40%, above one third.

| Design | Files touched in the year | Who approves the change |
|---|---|---|
| Three copies | $8 \times 3 + 12 = 36$ | each team, its own |
| One rule, in the barrier | $8 + 12 \times 2 = 32$ | the barrier team, always |
| Shared rule, with exceptions in their own file | $8 + 10 + 2 \times 2 = 22$ | the barrier for the rule, the app for the exceptions |

### What each team is defending
Plínio looks after the barrier. If his program goes wrong at 11 pm, there is a car stuck, a queue behind it and a phone ringing, and the phone is his. That is why he releases every 14 days, after testing on a real barrier. To Plínio, gathering the rule there means putting the number where someone takes care of it.

Zilda looks after the app. Of the 12 changes that concerned one program, 10 were hers: 30 minutes near the hospital, 25 on match days. She releases when she needs to. With the rule in the barrier, each promotion waits for Plínio's next release, seven days on average. Added up, that is 70 days of waiting a year that no file count shows.

In the meeting Zilda says: "you are centralising because of a mistake that wasn't mine". Plínio answers: "and when your promotion traps a car, who picks up the phone?". Both are right.

### Waiting grows with the number of people
James Herbsleb and Audris Mockus measured delay in an organisation that developed software at several sites. A task split between sites took about two and a half times as long as a similar task done at a single site. The data point to one mechanism: the split task involves **more people**, and the number of people goes with calendar time. The result was repeated in another organisation [@herbsleb2003].

We read the abstract. The study is about different sites, and Plínio's and Zilda's teams share a floor. Applying the idea to the border between two teams is this lesson's inference. It suggests a question missing from the threshold model: **for each change, how many people have to say yes?**

### The way out costs both of them something
They choose the third row of the table. The shared grace period lives in a file that belongs to the barrier. The exceptions live in another, which belongs to the app, and the barrier reads them. Zilda releases any exception between 15 and 30 minutes on her own. Outside that range, the barrier refuses the value and uses the shared one.

Plínio loses the last word on what the barrier does, within the range. Zilda loses the freedom to announce a free hour on Saturday without agreeing it first. The project gains one more file, and the range check is new code that someone will have to test. Hermínio doesn't get the "one place" he asked for. He gets two places, each with one owner and one subject.

The cash desk's copy disappears, and that was the defect in March. Notice that the second row would have solved it too. What the third adds is not making Zilda pay for the cash desk's mistake.

::: exercicio Who can change it without asking
Write the part of this decision record that says who can change what. Use up to six sentences and include what happens when the rule is broken.
:::
::: solucao
One version: "The shared grace period belongs to the barrier team, which gives the others five days' notice. Exceptions by site and date belong to the app team, between 15 and 30 minutes, with no approval. Outside the range, the barrier ignores the exception, uses the shared value and alerts both teams. Changing the range takes both. The cash desk reads the two files and stores no number of its own. We review in six months, with two counts: exceptions refused and days spent waiting."

**Marking, from 0 to 5.** Gives each part an owner (1). Says what each one does **without asking** (1). Defines what the program does with an invalid value, and not only what people should do (1). Says how the border itself is changed (1). Sets a review with a measure that catches waiting, besides files (1). A text that says "the teams should align" scores nothing: aligning is what they were already failing to do.
:::

**One step up.** A principal reads "one place only" and asks whose place, because every time code is gathered a decision is transferred. A director has something to notice about himself. Hermínio's message was born of a £2,544 loss, on a bad day, and it nearly put ten decisions a year in another team's queue. Nobody told him so, because the sentence had arrived as a solution. Had he written the problem, "nobody else may be charged under an old rule", the design would have come sooner.

## History also lies
Joint change depends on how people make commits. If someone puts two subjects in the same commit, the measure invents a link.

- Herzig and Zeller examined five Java projects and found up to 15% of bug fixes mixed with something else. On average, at least 16.6% of the files were linked to a defect by mistake [@herzig2013].
- Herbold and many colleagues labelled fixes line by line, with four people on each line. They estimate that only 17% to 32% of the alterations in those commits actually fix the problem. Looking only at production code, the range rises to between 66% and 87% [@herbold2022].

The difference between the two ranges teaches you how to use the measure: tests, documentation and configuration change together for good reasons. Decide beforehand whether they count.

The opposite error exists too. In one of the systems studied by Kirbas, people hardly ever sent more than one file at a time. Counting by commit would have shown nothing, and the files had to be grouped by the number of the change request [@kirbas2017].

The amount of cleaning is startling. In Luciana Silva's thesis, after removing commits with no associated report, joining those that dealt with the same subject and discarding the mixed and the enormous ones, 14.3% to 22.4% of the initial records of four Java systems were left. And, of the pairs found, between 64% and 81% had changed together only once [@silva2015, p. 46 to 48]. Every list of "most coupled files" depends on these decisions. Ask to see them before discussing the list.

## The cost of a tangled core, measured at one company
Daniel Sturtevant, in a PhD thesis at MIT, followed eight versions of a commercial product, with about 12 thousand C++ files per version. He did not count neighbours. He worked out how far each file reaches and from how far it is reached, as in propagation cost, and separated four groups: periphery, utility, control and **core**, where almost everything reaches almost everything. Then he compared the groups after discounting size, age, changes that were not fixes and the internal complexity of each file [@sturtevant2013, p. 80, 105 and 106].

| What was compared | Periphery | Core | How many cases |
|---|---|---|---|
| fixes per typical file, of low complexity | 0.059 | 0.200 | 94,364 observations |
| lines produced per person, per version | 5,359 | 3,594 | 478 observations, 178 people |
| chance of the person leaving the company | 2% | 31% | 108 people, 17 departures |

The rows come from the thesis's simulations [@sturtevant2013, tables 11, 21 and 27]. The first is the firmest: 3.4 times as many fixes, with size already discounted. It is the most direct answer we found for anyone who says that "coupling is only size".

The other two need careful reading.

- **Productivity.** The abstract speaks of 50% drops. The table for typical work, mixing new features and fixes, shows 5,359 against 3,594, a drop of 33%. For fixes alone, 44%. The text itself says "near halving" [@sturtevant2013, p. 128 and 129]. The number that gets quoted is the strongest rounding. Besides, productivity was measured in lines, and writing fewer lines can be a virtue.
- **People leaving.** The result rests on 17 cases. For someone working only on the periphery, the confidence range goes from 0.03% to 14%. For someone working only in the core, from 15% to 51% [@sturtevant2013, table 27]. The difference seems to exist. The "ten times" factor is not measured with that precision.

The author reminds us that complexity also brings value, that the thesis does not calculate the benefits, and that a successful company only shows the cost of complexity kept under control [@sturtevant2013, p. 151 and 152]. It is an observational study: files that are difficult by nature may have ended up in the core and also have more defects.

## A real redesign that the measures did not recognise
If cohesion and coupling measure good division, a redesign done by people who know the system should improve the numbers. Nicolas Anquetil and Jannik Laval tested this on Eclipse, over two versions that went through a declared restructuring and one that did not [@anquetil2011].

The result went against expectations. The average cohesion of the packages **fell** with each version: 0.099, 0.087, 0.081 and 0.076. Average coupling hardly moved. The largest dependency cycle between packages grew from 16 to 66 packages. And nothing told the restructured versions apart from the ordinary one [@anquetil2011, tables 3 and 5].

Part of the explanation is arithmetic, and the authors point it out. The cohesion they used divides the internal links by the square of the number of classes. If each class has the same number of links on average, the numerator grows like $n$ and the denominator like $n^2$. The module grows, the mark falls, and nobody made anything worse [@anquetil2011, section V-B]. Exercise 7 redoes that sum.

The other side is more awkward. The plain count of external classes, which does not have this problem, got worse as well. The authors favour the hypothesis that people who restructure work with concepts that these measures cannot see [@anquetil2011, section VI]. Santos, Valente and Anquetil looked for those concepts in the vocabulary of the code, in six restructurings of four systems. When a package was split, the new ones tended to have words more alike among themselves than the original package had [@santos2014]. The intention of the redesign showed in the names, and not in the calls.

Two cautions. Eclipse is a single case. And "the team meant to improve" does not prove that it did.

## When the number rises because the copy has gone
Matthew LaMantia's dissertation shows the opposite mistake in the Tomcat server. From version 4.0 to 4.1.31, propagation cost fell from 9.5% to 7.5%. It looks like progress. Examining the packages, he saw that repeated utility classes had come back into the project. Each part depended on its own copy, and that is why the reach shrank. In version 5.0.28, clearing out the repetition took propagation to 13.5% [@lamantia2006, p. 39 to 42].

It is the workshop's dilemma in a real product. Gathering increases the reach of one file and reduces the number of places to remember. Propagation cost sees only the first effect. The author concludes that going up or down is neither good nor bad in itself, and that the measure serves to show where to look [@lamantia2006, p. 42].

## A change that crosses folders may be the right design
If cohesion means "what changes together stays together", then every group that changes together should fit in one folder. Luciana Silva tested this in her PhD thesis at UFMG, in Brazil, with 1,802 groups of files that changed together in popular GitHub projects [@silva2015, p. 102 and 103].

| Shape of the group | Share of the groups |
|---|---|
| octopus: a body in one folder and arms in others | 48.33% |
| contained: fills the folders it touches | 38.35% |
| scattered: a little in many folders | 8.71% |
| no defined shape | 4.61% |

The most common shape was the one that crosses folders. It is also more work: with the size of the group in the model, an octopus received about 308 commits, against 112 for a contained group, and involved 29 people instead of 14 [@silva2015, p. 108 and 109]. Even there, size alone explained most of the variation. And the people interviewed, in general, saw the octopuses as an expected distribution that would be hard work to encapsulate. The scattered ones, by contrast, were linked to design problems in about half of the cases. One of them summed up that even a well-divided system is still a system, and not every change fits in one package [@silva2015, p. 91]. The author concludes that she was not able to recommend improvements for these two shapes [@silva2015, p. 121 and 122].

A result from INPE, Brazil's space research institute, points the same way. Eduardo de Sousa compared web applications built with three kinds of framework. In projects using traditional Spring MVC, 71% of the changes stayed within a single architectural role. In projects using JSF, 57% [@sousa2018, table 4.5]. Reading the code explains it: in JSF, the page reads the properties of the class that serves it directly, and a change in that class took the page with it in about 67% of the cases. In the others, what passes between the two is a map of names and values. The coupling counted is lower, and part of it went into hiding: the author found addresses repeated on both sides, hard to locate [@sousa2018, p. 75 to 79 of the PDF]. Part of the coupling came in the box, with the tool that was chosen. The author warns that the groups had quite different levels of maturity, so the comparison is a hint.

## Between services, coupling changes its address
Dividing the system into separate services does not erase the links. It changes the place where they show, and several rulers stop working. If each service has its own repository, there is no shared commit to count.

Xiaozhou Li and colleagues proposed counting people. Two services are linked when the same person alternates between them and contributes a good deal to both. They applied the measure to Spinnaker, with 12 services, 43,654 commits and 801 developers [@li2023, sections 3 and 4]. In 11 of the 12 services, the person who contributed most was also an important contributor to another. The Orca and Clouddriver services formed the most linked pair. Between 2018 and 2019 the measure for that pair was 12,912, and between 2021 and 2022 it fell to 738 [@li2023, p. 10 and 11].

Before celebrating the fall, look at the formula. It uses the volume of changed lines, divided by nothing. If the whole project slows down, the measure falls, and the design stays the same. The bands for "highly coupled" were chosen by the authors, and the paper presents itself as a proof of concept.

Three years later, Li and Andrea Janes also measured the cohesion of teams, in six other projects besides that one. The classic expectation is that high cohesion goes with low coupling. The correlation was weak, -0.23, and changed sign when they changed how time was sliced [@li2026, sections 5 and 6]. The two words have lived in the same sentence for fifty years. In the data, one says little about the other. It is the same thing Anquetil and Laval saw in code, where the two fell together.

The lessons [aula:chamardireto] and [aula:modular] deal with the decision to separate or not. From here, take the right question: after the split, **what** still has to change together, and **who** has to agree?

## Every target on this number can be gamed
| If the target is | A way to meet it without improving anything | What to watch alongside it |
|---|---|---|
| fewer files per change | join everything in one enormous file | file size and conflicts between people |
| fewer files per commit | split the change into several commits | group by request, and not by commit |
| lower propagation cost | add loose files that nobody uses | number of dependencies and size of the largest cycle |
| low LCOM | make every method touch some variable or other | read the class |

Zimmermann and colleagues noticed the first row in their own work: if all the code fitted into one file, suggesting that file would always be right and would be useless [@zimmermann2005, p. 440]. The third appears in Matthew LaMantia's master's dissertation at MIT. A product went from 18.7% to 10.3% propagation after a split, and the author warns that part of the fall may come from the new classes that entered the sum [@lamantia2006, p. 52 and 53]. Exercise 5 shows the trick with numbers.

# agora
## Exercises, from the notebook to the examining board
::: exercicio Reading an output
A project has three likely requests: change the charge (chance 0.5), change the wording of the receipt (0.3) and replace the whole site (0.2). They touch 3, 1 and 4 files. What is the expected cost? After gathering the charge, the touches become 1, 1 and 4. How much is gained?
::: solucao
Before: $0.5 \times 3 + 0.3 \times 1 + 0.2 \times 4 = 1.5 + 0.3 + 0.8 = 2.6$ files per change. After: $0.5 + 0.3 + 0.8 = 1.6$. The gain is 1 file per change. Now the largest weight is replacing the site, and more work on the charge would not help.
:::
:::

::: exercicio Reach by hand
Four files: A depends on B, B depends on C, and D depends on C. Work out the propagation cost. Then add a dependency from C to A and work it out again.
::: solucao
Reach: A gets to A, B and C (3); B to B and C (2); C only to C (1); D to D and C (2). The sum is 8, divided by 16: 50%. With C depending on A, the cycle A, B, C closes. Each of the three reaches all three, and D reaches all four. The sum is $3 + 3 + 3 + 4 = 13$, and $13/16 = 81.25\%$. One link took it from half to more than four fifths.
:::
:::

::: exercicio When forgetting is expensive
In the model with $k$ separate copies, suppose every shared change has a chance $q$ of leaving a copy behind, and that this defect costs as much as touching $d$ files. In the gathered project, that does not happen. What is the new threshold? Work it out for $k = 3$, $q = 0.1$ and $d = 20$.
::: solucao
The separate cost gains the term $p\,q\,d$: $K = p\,k + (1-p) + p\,q\,d$. Gathering wins when $2 - p < 1 - p + p\,(k + q\,d)$, that is, $p > 1/(k + q\,d)$. The expected defect works like $q\,d$ extra copies. With the numbers given, $k + q\,d = 3 + 2 = 5$, and the threshold falls from $1/3$ to $1/5$.
:::
:::

::: exercicio Improving the number without improving the project
Prove that adding $m$ isolated files, with no dependency at all, to a system can bring its propagation cost down to nearly zero. Work out the case of a chain of 10 files with 10 isolated ones.
::: solucao
Let $S$ be the sum of the reaches in the original system. Each isolated file reaches only itself, so the new sum is $S + m$, and the new cost is $(S+m)/(n+m)^2$. The numerator grows like $m$ and the denominator like $m^2$, so the fraction tends to 0. In the chain, $S = 55$: the cost falls from $55/100 = 55\%$ to $65/400 = 16.25\%$, with every old dependency still in place. Always compare systems of similar size, as MacCormack and colleagues did.
:::
:::

::: exercicio Coincidence or link
In 200 commits, file A changed in 20 and file B in 10. They changed together in 4. (a) How many meetings would you expect from a random draw? (b) The chance of 4 or more from a draw is about 1.05%. The project has 300 files. How many pairs that look like this would turn up with no link at all, if they all changed at these frequencies? (c) What do you do with the pair?
::: solucao
(a) A changes in 1 of every 10 commits, so 10 changes of B meet A once on average. The lift observed is 4. (b) There are $300 \times 299 / 2 = 44{,}850$ pairs, and 1.05% of them is close to 470. A result that is rare for one pair is common in a list of all the pairs. (c) Open the two files and the reports for the 4 changes, as Gall and colleagues did. If the reason is the same, the link is real, with or without statistics.
:::
:::

::: exercicio A cohesion that falls by itself
A module has $n$ classes, and each calls on average 3 others in the same module. Cohesion is the number of internal calls divided by $n^2$. Work it out for $n = 10$ and $n = 40$. Propose a correction and say what it loses.
::: solucao
There are $3n$ links, and cohesion is $3n/n^2 = 3/n$: 0.30 with 10 classes and 0.075 with 40. The module quadrupled, the pattern of each class is the same, and the mark fell to a quarter. Dividing by $n$ instead of $n^2$ gives 3 in both cases and stops punishing growth. In exchange, the value loses its fixed maximum: with $n$ classes it can reach $n$. The range property, which asked for comparison between sizes, was swapped for another idea of comparison. No version pleases both.
:::
:::

::: exercicio A published proof with a hole in it
In the paper that proposed CBO, the authors argue that joining two classes never leaves the coupling lower than that of each of them. Find a counterexample and say which of the two properties, theirs or the one by Briand, Morasca and Basili, you want a measure to satisfy.
::: solucao
Take P and Q related only to each other. Then CBO(P) = CBO(Q) = 1. Joined, no external class is left, and the value is 0, less than 1. The original argument assumes that joining removes no more links than one of the classes had [@chidamber1993, p. 21], and here it removes P's and Q's, two in all. Briand, Morasca and Basili ask for the opposite: joining **cannot raise** coupling, because external links may become internal. To decide where to cut, the second is the one that serves. The first came from properties designed for complexity, where joining two programs simplifies neither.
:::
:::

::: exercicio Qualifying level
(a) Show, with examples, that a structural dependency is neither necessary nor sufficient for two files to change together. (b) A team claims that "evolutionary coupling causes defects" because it found a correlation of 0.6 between the two over 300 files. List three rival explanations and design a study able to separate them.
::: solucao
(a) It is not necessary: `site.py` and `receipt.py` with a copied charge change together with no call between them. It is not sufficient: `counter.py` calls `round`, from the standard library, and a change to the counter does not touch the library.

(b) Rivals: **size**, because a large file changes more and has more defects; **activity**, because a file that changes a lot appears in more pairs and in more fixes; and **circular counting**, because the bug fix itself creates the commit that creates the pair. One possible design: measure joint changes in one period and defects in the **next**, which undoes the circularity; remove fixing commits from the count; fit a model with size, number of commits and number of people; compare each pair with the chance of coincidence; and discard enormous commits. Even then, the result will be a controlled association. To speak of cause, an intervention is missing, such as gathering copied rules in modules drawn at random and following the defects afterwards. The threats that remain are contagion between neighbouring modules and the fact that the team knows which ones were altered.
:::
:::

## A research plan that fits in a month
**Question.** In projects like yours, does the share of changes that apply to every copy exceed the threshold $1/k$?

1. Choose three open repositories with more than 500 commits and a language in common.
2. Find groups of copied code with a public detector and record $k$, the size of each group.
3. For each group, follow the history and classify every change: did it touch all the copies, or only some?
4. Ask a second person to classify a sample of 50 and measure the agreement.
5. Calculate $p$ per group with a confidence interval and compare it with $1/k$.

**What may mislead you.** A partial change can be a legitimate exception or an oversight, and only reading separates the two. Groups that have already been gathered have vanished from the sample, and they were perhaps the ones with the highest $p$. **What would change the conclusion.** If almost every group falls below the threshold, the advice "do not repeat yourself" is being applied far from where it pays.

# lembrar
## What is firm, what is measured and what is opinion
| Claim | Status |
|---|---|
| minimising coupling alone leads to the single block | proved from the properties |
| one dependency can take propagation to its maximum | proved, with an example |
| copies that should be equal drift apart unnoticed | observed in five systems |
| LCOM can get worse when the class becomes more connected | proved, with an example that was run |
| files that change together have more defects | a frequent association, of very variable strength |
| files in the core receive more fixes, with size discounted | measured at one company, with 94 thousand observations |
| a good redesign improves measured cohesion and coupling | not what was seen in Eclipse |
| reducing coupling reduces defects | plausible; the studies read here do not test it with an intervention |
| there is a maximum acceptable value for coupling | none of the works read supports one |

The last row deserves emphasis, because many tools come with a ready-made limit. Treat that number as an invitation to open the file.

## Open problems
::: aberto Warning about the missing change
The dream is a tool that says "you forgot the receipt". In 2005, with strict criteria, the alert by Zimmermann and colleagues was right in 66% of its suggestions, but it appeared in only 3% of the cases in which something was missing [@zimmermann2005, p. 438]. In 2016, Igor Wiese, in a thesis at the University of São Paulo, used data from the context of each task, such as altered lines and discussion between people, and reported precision three times higher than that of association rules in ten Apache projects [@wiese2016]. In 2026, a method that also compares the text of commits hit some forgotten location, among ten suggestions, in 40.3% of 543 incomplete changes from 17 projects. The best competitor reached 32.2% [@kitabayashi2026].

**How to investigate.** Question: does the alert change what the person does? Method: draw at random, for each change, whether the alert appears. Data: changes completed before review. Threat: the 543 cases are omissions that somebody corrected later; those nobody noticed are left out, as the authors say.
:::

::: aberto Measuring coupling between services
When each part lives in its own repository, the shared commit disappears, and the measure goes with it. In 2023, D'Aragona and colleagues registered the plan of a study to validate a measure of logical coupling between microservices. They note that the earlier version did not notice when two services stopped being linked [@daragona2023]. It is a registered plan, and not a result.

Counting people who alternate between services, as Li and colleagues do, gets round the lack of a shared commit and measures something else: coordination between teams [@li2026].

**How to investigate.** Question: do changes tied to the same request, in different repositories, predict releases that must be coordinated between teams? Data: request identifier and release date. Threat: teams that coordinate well leave less of a trace.
:::

::: aberto Separating mixed subjects
This whole building rests on commits that deal with one subject. A 2026 paper built a set of mixed commits from pull requests. With the proposed filtering rules, the share of ideal cases rose from 9.5% to 55% [@ueno2026]. In other words, even after filtering, almost half of the material is not the ideal case.

**How to investigate.** Question: how much does the list of most coupled pairs change when the commits are separated? If it changes little, the cleaning is worth less than people imagine.
:::

::: aberto Grouping by meaning, and not by link
If measures of structure do not see the concept, a language model might read the code and correct the grouping. A 2026 paper tested this on the output of ten tools, over nine projects with a published reference cut, and reports improvement in all five measures used [@zhang2026]. The measures are of similarity to the reference. What Lutellier and colleagues were already asking stays open: does a cut with a mark of 90 help anyone to do maintenance [@lutellier2018, section 7.1]?

**How to investigate.** Question: do people given the suggested cut find every place in a change sooner? Method: real tasks already solved, with the model's cut, the folders' or none, drawn at random. Threat: famous projects, with their architecture described on the internet, may have been in the model's training.
:::

## A way to decide on Monday morning
1. Write down the three most likely change requests for the coming months.
2. For each one, list the files it touches. Add them up with their weights.
3. Look in the history for pairs that change together and discard the enormous commits.
4. Open the two files of the strongest pair and look for the shared rule. If you do not find one, leave them as they are.
5. If you do, compare the chance of a shared change with $1/k$ before gathering.
6. Redo the sum after a few months. If the cost per change has not fallen, the bet on the future was wrong, and that is information too.

Saying that a project is too tightly coupled is the start of a sentence. Finishing it means saying for which change, measured how, and compared with what.
