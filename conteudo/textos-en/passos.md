# ideia
## Changing the shape, and proving it was only the shape
"Without changing the behaviour" sounds clear until someone asks: which behaviour? The new function takes longer, uses a different amount of memory, writes its log entries in another order. Something of that kind has always changed. A useful definition has to say what counts.

::: definicao Refactoring
Let $O$ be what you have decided to observe in a program and $D$ the set of permitted uses. A transformation that takes $p$ to $q$ is a **refactoring**, relative to $O$ and $D$, when $O(p, x) = O(q, x)$ for every use $x$ in $D$. We write $p \equiv q$.
:::

The definition belongs to this lesson, and continues the one in [aula:seguranca]: there the comparison was made on some inputs, here it is required on all of them. The test checks a sample of what the definition promises. The two letters are the team's choices. If response time is part of the contract, it goes into $O$. If nobody may call the function with an empty list, that use stays out of $D$.

Small steps work because of a modest property.

::: teorema Correct steps add up
If $p_0 \equiv p_1$, $p_1 \equiv p_2$, and so on up to $p_{n-1} \equiv p_n$, all relative to the same $O$ and $D$, then $p_0 \equiv p_n$.
:::

::: demonstracao
Take a use $x$ in $D$. Then $O(p_0, x) = O(p_1, x) = \dots = O(p_n, x)$, because equality is transitive. As $x$ is arbitrary, $p_0 \equiv p_n$.
:::

The proof is short, and the condition hidden in it is the one that fails in practice: *the same* $O$ and $D$ at every step. Whoever loosens the comparison at the third step ("the difference is only rounding") loses the sum. You saw in the previous lesson that tolerances do not chain.

## Where the word came from
The idea is older than the popular name. In 1991, William Griswold defended a thesis at the University of Washington on restructuring programs to help maintenance. The argument is still current: restructuring by hand is expensive and prone to error, and by separating changes of structure from the others, a tool can hold the meaning constant [@griswold1991]. The following year, William Opdyke's thesis, in Illinois, set the criterion that research uses to this day. For the same inputs, the outputs should be the same before and after, and each transformation carries **preconditions**, the conditions that must hold for it to be applied [@alomar2021, p. 3]. Martin Fowler's book took the practice to teams, with the image of a series of small transformations: each one does little, and the system goes on working after every one of them [@fowler].

## What people mean when they say "refactor"
Kim, Zimmermann and Nagappan asked engineers at Microsoft how they defined the term. The 328 who replied had already used the word in some delivery. Almost half, 46%, did not mention preserving behaviour. For 78%, refactoring means improving some aspect of the code, such as readability, maintenance or performance [@kim2012, p. 3].

| Word | What it promises | How you check it |
|---|---|---|
| Refactor | the agreed behaviour does not change | the earlier tests pass unaltered |
| Optimise | the same answer, with less time or memory | the tests pass and the measurement improves |
| Fix | the behaviour changes, and towards what is right | a new test was failing and now passes |
| Rewrite | a new program takes the place of the old one | the answers of the two are compared |

The mismatch has a cost. When someone writes "refactoring" in the title of a delivery, the reviewer relaxes and looks for fewer defects. If half the team uses the word for "I improved a few things", that relaxation is a risk. Agree on the meaning, or write in the text of the delivery: "no result changes".

# imagine
Climbing gets the essentials right: move one thing at a time, with the others firm, so that a mistake costs little. It is also right that a hold has to be *tested* before it takes your weight.

It misleads on two points. On the wall, the holds are made of stone, and were there before you. In code, firmness comes from the tests, and someone wrote them. You can feel a loose hold with your hand. A test that checks nothing seems firm until the day of the fall.

And the wall has a top. Refactoring does not. The image hides the most important question, which is when to stop, and the answer is not in the code: it is in the next change you need to make.

# preveja
## A small step errs less, and the arithmetic is not what it seems
The common guess is proportional: if a line has a certain chance of error, dividing the work into pieces removes the risk. Purushothaman and Perry measured this in the history of a large telephony system. Fewer than 4% of one-line changes caused an error. Inserting a line went wrong in about 2% of cases, modifying one in close to 5%. And changes of more than 500 lines had close to a 50% chance of bringing at least one error [@purushothaman2005, p. 6-7].

Compare that with what would happen if each line erred on its own, with a 4% chance.

```python rodar
def at_least_one_error(per_line, lines):
    return 1 - (1 - per_line) ** lines


for lines in [1, 10, 50, 500]:
    print(f"{lines:3} lines, 4% each, independent: {at_least_one_error(0.04, lines):.0%}")
```

With independent lines, 500 of them would almost certainly bring an error, and what was observed was close to half. Lines do not err on their own. One possible explanation, which is this lesson's, is that mistakes cluster: the same confusion spoils several lines at once, and counts as one change with an error. Draw a lesson about steps from this. Splitting 500 lines into fifty deliveries of ten does **not** by itself reduce the number of mistakes. What steps reduce is *how long each mistake survives* and the work of finding it. The "Watch it run" part calculates by how much.

It is a single system, and an old one, and a change "causes an error" there when a later fix points back at it. The shape of the curve matters more than the numbers.

## Not every refactoring carries the same risk
Another guess treats all transformations as equal. Di Penta, Bavota and Zampetti cross-checked 103 Java projects and calculated, for each kind, the ratio between the odds that the commit would provoke a fix later. Above 1, the kind appears more in commits that gave trouble.

```svg alt="Five bars from a centre line at the value 1. Rename method and extract variable are at 0.54 and extract method at 0.86, on the left. Extract class is at 1.65 and extract subclass at 2.07, on the right" legenda="The dashed line is 1. Bars to the left are kinds found less often in commits that later needed a fix. To the right, more often. Being present is not being to blame."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M236 26V212" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="138" y="34" width="98" height="24" fill="#34d399" fill-opacity=".85"/><text x="148" y="51" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">0.54</text><text x="10" y="51" font-size="15" fill="#e6edf3" text-anchor="start">rename method</text><rect x="138" y="70" width="98" height="24" fill="#34d399" fill-opacity=".85"/><text x="148" y="87" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">0.54</text><text x="10" y="87" font-size="15" fill="#e6edf3" text-anchor="start">extract variable</text><rect x="212" y="106" width="24" height="24" fill="#34d399" fill-opacity=".85"/><text x="204" y="123" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">0.86</text><text x="10" y="123" font-size="15" fill="#e6edf3" text-anchor="start">extract method</text><rect x="236" y="142" width="79" height="24" fill="#fb8b8b" fill-opacity=".85"/><text x="323" y="159" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1.65</text><text x="10" y="159" font-size="15" fill="#e6edf3" text-anchor="start">extract class</text><rect x="236" y="178" width="115" height="24" fill="#fb8b8b" fill-opacity=".85"/><text x="359" y="195" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2.07</text><text x="10" y="195" font-size="15" fill="#e6edf3" text-anchor="start">extract subclass</text><text x="228" y="230" font-size="15" fill="#34d399" text-anchor="end">fewer fixes</text><text x="244" y="230" font-size="15" fill="#fb8b8b" text-anchor="start">more fixes</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">odds ratio, 1 = same as the others</text></svg>
```

Renaming a method sits at 0.54, and so does extracting a variable. Extracting a method, at 0.86. Extracting a class rises to 1.65, and extracting a subclass to 2.07 [@dipenta2020, p. 7]. The pattern fits the idea of a step: what touches a single place is safer than what redistributes responsibilities. Store the number with care, because the "Break it on purpose" part shows what it does not prove.

# rodar
## What is the right size for a step?
The lesson answers with a criterion of feeling: small enough that you would rather undo than investigate. You can get there with a sum. Make $k$ moves and only then run the tests. Let $T$ be the time the tests take, $p$ the chance that a move breaks something and $c$ the time spent per move when you have to look for the cause inside the batch. A batch fails with probability $1 - (1-p)^k$, which is about $pk$ when $pk$ is small. The cost per move is

$$ \text{cost}(k) \approx \frac{T}{k} + p \, c \, k $$

The first term falls as the batch grows, because the tests are shared among more moves. The second rises, because large batches fail more and hide the cause better. The minimum is where the derivative vanishes, $-T/k^2 + pc = 0$:

$$ k^{*} = \sqrt{\frac{T}{p \, c}} $$

The program compares the formula with a simulation, using invented numbers: a 4% chance of breaking something and 3 minutes of searching per move.

```python rodar
import math
import random


def cost(batch, chance, test, search, rounds=200_000):
    draw = random.Random(3)
    total = 0.0
    batches = rounds // batch
    failure = 1 - (1 - chance) ** batch
    for _ in range(batches):
        total += test
        if draw.random() < failure:
            total += search * batch
    return total / (batches * batch)


def compare():
    CHANCE, SEARCH = 0.04, 3
    for test in [0.2, 2, 20]:
        ideal = math.sqrt(test / (CHANCE * SEARCH))
        measured = {n: cost(n, CHANCE, test, SEARCH) for n in range(1, 31)}
        best = min(measured, key=measured.get)
        print(
            f"{test:4} min test: formula {ideal:4.1f}, "
            f"simulation {best:2}, one at a time {measured[1]:.2f}, "
            f"thirty at once {measured[30]:.2f}"
        )


compare()
```

```svg alt="Three curves. The testing one falls as the batch grows, the searching one rises, and their sum has the shape of a valley with its floor at four moves" legenda="Tests of 2 minutes. The solid yellow curve is the sum of the two dashed ones. The floor of the valley is the best batch, and it is shallow: being out by one or two moves costs little."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M50 24V196H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><polyline points="68,72.0 77,113.3 86,134.0 95,146.4 104,154.7 113,160.6 122,165.0 131,168.4 140,171.2 149,173.5 158,175.3 167,176.9 176,178.3 185,179.5 194,180.5 203,181.4 212,182.2 221,182.9 230,183.6 239,184.2 248,184.7 257,185.2 266,185.7 275,186.1 284,186.5 293,186.8 302,187.1 311,187.4 320,187.7 329,188.0 338,188.2 347,188.5 356,188.7 365,188.9 374,189.1" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><polyline points="68,188.6 77,184.8 86,181.1 95,177.4 104,173.7 113,170.0 122,166.2 131,162.5 140,158.8 149,155.1 158,151.4 167,147.6 176,143.9 185,140.2 194,136.5 203,132.8 212,129.0 221,125.3 230,121.6 239,117.9 248,114.2 257,110.4 266,106.7 275,103.0 284,99.3 293,95.6 302,91.8 311,88.1 320,84.4 329,80.7 338,77.0 347,73.2 356,69.5 365,65.8 374,62.1" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="3 4"/><polyline points="68,64.6 77,102.2 86,119.1 95,127.8 104,132.3 113,134.5 122,135.2 131,135.0 140,134.0 149,132.5 158,130.7 167,128.6 176,126.2 185,123.7 194,121.0 203,118.2 212,115.3 221,112.3 230,109.2 239,106.1 248,102.9 257,99.7 266,96.4 275,93.1 284,89.7 293,86.4 302,83.0 311,79.6 320,76.1 329,72.7 338,69.2 347,65.7 356,62.2 365,58.7 374,55.2" fill="none" stroke="#facc15" stroke-width="3.5"/><circle cx="123" cy="135" r="7" fill="#facc15"/><path d="M123 145V196" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="127" y="103" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">best: 4</text><text x="365" y="179" font-size="15" fill="#6aaeff" text-anchor="end">testing time</text><text x="257" y="163" font-size="15" fill="#f472b6" text-anchor="start">searching time</text><text x="68" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="122" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="194" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="266" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="338" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="215" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">moves per batch</text></svg>
```

Read the middle column from top to bottom. With 12-second tests, the best is one move at a time. With 2-minute tests, four. With 20-minute tests, the sum pushes people towards enormous batches. The formula underestimates the last case because, with large batches, $pk$ stops being a good approximation.

The most useful conclusion is not a number. **The size of the step is a consequence of the speed of the tests.** Asking for discipline from a team whose suite takes 20 minutes is asking it to pay 20 minutes per move instead of 3. Whoever wants small steps starts by setting apart a fast set, which runs in seconds over the piece being changed.

## When it broke and you did not see it
Sometimes the error appears days later, with sixty commits in between. If each of them is small and passes the tests that existed, there is a cheap way out: test the one in the middle, discard the innocent half and repeat. Git has this ready, in the command `git bisect` [@gitbisect].

```python rodar
def bisect(test, good, bad):
    tests = 0
    while bad - good > 1:
        middle = (good + bad) // 2
        tests += 1
        if test(middle):
            good = middle
        else:
            bad = middle
    return bad, tests


print("broke at 45 and stayed broken:", bisect(lambda c: c < 45, 0, 64))
back_and_forth = {12, 13, 14, 40, 41, 64}
print("broke, recovered, broke:", bisect(lambda c: c not in back_and_forth, 0, 64))
```

```svg alt="Six stacked bands. In each, the stretch still under suspicion is lighter and half the size of the previous one. A circle in the middle shows the commit tested, green if good and red if bad. A yellow arrow points to commit 45" legenda="Read from top to bottom. The light stretch is what may still contain the cause. Each test, at the circle, discards half of it."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">64 commits, 6 tests</text><rect x="20" y="42" width="358" height="18" rx="3" fill="#1c2632"/><rect x="20" y="42" width="358" height="18" rx="3" fill="#475569"/><circle cx="199" cy="51" r="8" fill="#34d399"/><path d="M195 51l3 4l5 -7" fill="none" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="68" width="358" height="18" rx="3" fill="#1c2632"/><rect x="199" y="68" width="179" height="18" rx="3" fill="#475569"/><circle cx="289" cy="77" r="8" fill="#fb8b8b"/><path d="M286 74l6 6m0 -6l-6 6" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="94" width="358" height="18" rx="3" fill="#1c2632"/><rect x="199" y="94" width="90" height="18" rx="3" fill="#475569"/><circle cx="244" cy="103" r="8" fill="#34d399"/><path d="M240 103l3 4l5 -7" fill="none" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="120" width="358" height="18" rx="3" fill="#1c2632"/><rect x="244" y="120" width="45" height="18" rx="3" fill="#475569"/><circle cx="266" cy="129" r="8" fill="#34d399"/><path d="M262 129l3 4l5 -7" fill="none" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="146" width="358" height="18" rx="3" fill="#1c2632"/><rect x="266" y="146" width="22" height="18" rx="3" fill="#475569"/><circle cx="278" cy="155" r="8" fill="#fb8b8b"/><path d="M275 152l6 6m0 -6l-6 6" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="172" width="358" height="18" rx="3" fill="#1c2632"/><rect x="266" y="172" width="11" height="18" rx="3" fill="#475569"/><circle cx="272" cy="181" r="8" fill="#fb8b8b"/><path d="M269 178l6 6m0 -6l-6 6" stroke="#0f1419" stroke-width="2.2"/><path d="M272 200l-6 10h12z" fill="#facc15"/><text x="272" y="228" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">number 45 broke it</text><text x="20" y="250" font-size="15" fill="#34d399" text-anchor="start">✓ good version</text><text x="380" y="250" font-size="15" fill="#fb8b8b" text-anchor="end">✗ bad version</text></svg>
```

Sixty-four commits, six tests. The second case is the one people do not expect: the defect came in at 12, was fixed at 15, returned at 40, vanished at 42 and reappeared at 64. The search answered 64, and not 12. Is that right?

::: teorema What searching by halves guarantees
If the first version is good, the last is bad and every test answers good or bad, the search ends at a bad version whose predecessor is good, after at most $\lceil \log_2 n \rceil$ tests for $n$ commits.
:::

::: demonstracao
The search keeps two markers, one always good and the other, further on, always bad. At the start this is true. At each test, the middle one replaces the marker of its own kind, and the claim remains true. The distance between the markers falls by half, rounded up, and the search stops when it is 1. At that point the markers are neighbours: the first good, the second bad.
:::

It guarantees *one* passage from good to bad, and not the first. You are only sure to find the origin if the defect, once in, never left. Notice what the theorem requires: **every commit must be testable**. An intermediate commit that does not run answers neither good nor bad. That is the practical reason to finish every step on green.

Zeller and Hildebrandt generalised the idea to failures that depend on a combination of changes. In the best case, with a single guilty change, the number of tests grows with the logarithm. In the worst, it grows with the square [@zeller2002, p. 6]. The difference between the two cases is whether the changes interfere with one another, and that is something you decide when you separate subjects into commits.

# linhas
## The lesson's example has a condition nobody wrote down
Look at `step_1` again. The function `step_0` went through the items once. The new one calls `subtotal(items)` twice: once to compare, once to return. With a list, it makes no difference. Now hand it an **iterator**, an object that can be walked through only once, such as an open file or the result of a query.

```python rodar
def step_0(items):
    subtotal = 0
    for price, quantity in items:
        subtotal += price * quantity
    if subtotal > 100:
        subtotal = subtotal - 10
    return subtotal


def subtotal(items):
    return sum(price * quantity for price, quantity in items)


def step_1(items):
    return subtotal(items) - 10 if subtotal(items) > 100 else subtotal(items)


order = [(50, 2), (1, 1)]
print("list:    ", step_0(order), step_1(order))
print("iterator:", step_0(iter(order)), step_1(iter(order)))
```

From 91 to −10. The lesson's tests pass, the move was "only extracting", and the behaviour changed for a whole class of inputs. Was it a wrong step? It depends on what was agreed. If `items` is always a list, $D$ does not include iterators, and the step is a refactoring. If someone calls the function with a file, it is not. The code did not say which of the two holds, and the extraction made the question visible.

There is a second condition, a quieter one, in the same step. It replaced a loop with `+=` by `sum`. For whole numbers, the two always give the same. For numbers with a fraction, they do not.

```python rodar
def in_a_loop(items):
    subtotal = 0
    for price, quantity in items:
        subtotal += price * quantity
    return subtotal


def with_sum(items):
    return sum(price * quantity for price, quantity in items)


for name, items in {
    "whole pennies": [(10, 1)] * 10,
    "pounds with a fraction": [(0.1, 1)] * 10,
}.items():
    print(f"{name}: {in_a_loop(items)!r} and {with_sum(items)!r}")
```

Since version 3.12, Python's `sum` adds floating-point numbers with a more accurate method [@pythonsum]. The swap *improved* the result, and for that very reason changed the behaviour. In a report that compares totals with `==`, or in an order whose total sits right on the discount limit, the difference shows. The lesson's tests use whole prices and have no way of seeing it. That is two warnings in one: choose examples with the real type of data, and store money in pennies.

## The condition, written out in full
What happened was that one stored value was swapped for several evaluations of the same expression. When is that safe?

::: lema Swapping the name for the sum
Let $e$ be an expression that, in the stretch considered, (a) always finishes without an error, (b) alters nothing that is observed and nothing it depends on itself, and (c) depends only on things that nobody alters in that stretch. Then storing $e$ in a name and using the name, or writing $e$ at each use, produces the same observations, whatever the number of uses.
:::

::: demonstracao
By (c) and (b), at each evaluation of $e$ within the stretch, everything it depends on has the same content as at the first. So every evaluation gives the same value $v$. By (a) and (b), evaluating neither interrupts the program nor leaves an observable trace. Swapping each use for $v$ therefore alters nothing, whether you start from the version with the name or from the one with the repeated sum. Both are equal to the version with $v$, and so equal to each other.
:::

`subtotal(items)` with an iterator breaks condition (b): the first evaluation consumes what the second depends on. Other common culprits are reading the clock, drawing random numbers, writing to the database and taking an element out of a list. Notice that time was left out: the version with the repeated sum does twice the work, and that matters only if $O$ includes time.

The lesson's last form, `step_2`, evaluates the subtotal twice as well. A third move would settle it: store `total = subtotal(items)` and use the name. By the lemma, this move is safe for lists, and it *widens* the permitted uses, because it goes back to walking through the items only once.

## Why tools get it wrong too
An editor that offers "extract method" has to check preconditions like these on its own. It is harder than it looks. Gustavo Soares's doctoral thesis at UFCG, in Brazil, generated small Java programs exhaustively, applied refactorings from well-known tools and compared before and after. In 153,444 transformations, 63 behaviour faults and 57 compilation faults appeared [@soares2013, p. 1]. It also found the opposite mistake: 24 conditions that were too strict, and blocked correct transformations [@soares2014, p. 108].

Eleven years later, Wang and colleagues analysed 518 recorded faults in three tools. Most give themselves away, with a compilation error (242) or a crash of the tool (106). Those that change the behaviour in silence number 66 [@wang2024, p. 3]. They are the minority, and the most expensive.

In Python the problem looks different, because there is less to check before running. A Brazilian group applied 1,152 automatic transformations to a real project, compared the type report before and after, and arrived at 29 defects in the tools, some also present in popular editors [@oliveira2025, p. 1, 5]. One of them renamed the method `__lt__` to a prettier name. The program reproduces that case and adds a relative of it, created for this lesson.

```python rodar
class Mark:
    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        return self.value < other.value

    def export_csv(self):
        return f"{self.value}"


class RenamedMark:
    def __init__(self, value):
        self.value = value

    def less_than(self, other):
        return self.value < other.value

    def export_spreadsheet(self):
        return f"{self.value}"


def attempt(label, action):
    try:
        print(label, "->", action())
    except Exception as error:
        print(label, "->", type(error).__name__)


for kind in (Mark, RenamedMark):
    a, b = kind(7), kind(9)
    attempt(f"{kind.__name__}: lower of two", lambda: min(a, b).value)
    attempt(f"{kind.__name__}: format read from settings", lambda: getattr(a, "export_" + "csv")())
```

`__lt__` is the name Python looks for when it compares with `<` or works out a minimum. Nobody writes a call to it, and so a search for uses comes back empty. In the second case, the name of the method is assembled from a piece of text, and no tool has a way of joining the two ends. A practical rule: before renaming anything public in Python, look for the name *as text too*, including pieces of it, in settings, page templates, tests and documentation.

## When you can prove instead of testing
A test checks examples. A proof covers them all. It is worth doing once, to see what it demands.

::: teorema The lesson's three versions are equivalent, within what was agreed
If `items` is a finite list of pairs of whole numbers, `step_0`, `step_1` and `step_2` return the same value.
:::

::: demonstracao
Let $S$ be the sum of the products of all the pairs. In `step_0`, claim that, after $j$ turns of the loop, the variable `subtotal` holds the sum of the first $j$ products. With $j = 0$ it is 0, and the claim is true. If it holds for $j$, the next turn adds product number $j + 1$, and it goes on holding. At the end, the variable holds $S$, and the function returns $S - 10$ if $S > 100$ and $S$ otherwise.

The function `subtotal` returns $S$ for a list of whole numbers, and walking through the list does not alter it. By the lemma, each call gives $S$. So `step_1` returns $S - 10$ if $S > 100$ and $S$ otherwise. In `step_2`, `discount` returns 10 if $S > 100$ and 0 otherwise, and subtracting it from $S$ gives the same result in both cases.
:::

Compare the hypotheses with the surprises above: "list" excludes the iterator, "whole" excludes the fraction. A proof does not remove the conditions. It forces you to say them.

There are two routes for taking this beyond paper. Borba, Sampaio, Cavalcanti and Cornélio, working between Recife, in Brazil, and Canterbury, wrote a set of laws for a language similar to a piece of Java, proved that each law preserves meaning and showed how to derive refactorings from them. Their language has no **sharing**, the case in which two names point to the same object [@borba2004, p. 1-2]. In Python that happens all the time, and it is where many innocent transformations fail.

The other route is to ask a machine for the proof. Godlin and Strichman argue that comparing two close versions may be more accessible than proving one of them right, because it does away with writing the specification: the old version plays that part. Both problems remain undecidable in general [@godlin2012]. It is the idea of the photo, with a proof in place of the examples, and it becomes more viable the smaller the step.

## Not every change fits in a list of moves
If each step is a known transformation, can any reorganisation be assembled from the pieces on the list? Someya and colleagues tested this with pairs of Java methods that do the same thing. A tool that recognises the classic refactorings explained 33.9% of the differences. With 67 new operations, defined by the authors, the explained part reached 77.5% [@someya2025, p. 1]. The remainder includes changing the algorithm.

That is where the small step meets its limit. Replacing one sorting method with another has no halfway point that is green. The way out is to keep both versions alive, compare the answers and then switch, which is the subject of [aula:paralela].

# quebre
## Two subjects in the same commit
The lesson's leap joined a tidy-up and a change of rule. Herzig and Zeller called this a **tangled** change and went to measure it. They classified by hand more than 7,000 sets of alterations in five Java projects. Up to 15% of the defect fixes carried more than one subject. By their reckoning, at least 16.6% of the files ended up associated with defects they had nothing to do with [@herzig2013, p. 1].

The damage does not stay in research. A tangled commit cannot be half undone. Searching by halves finds it and does not say which of the subjects is to blame. And the reviewer has to separate, line by line, what was meant to change from what was not.

## The merge that does not complain
There is a kind of break that neither author can see alone. One person renames a function on a branch. Another, on the same day, creates on another branch a file that uses the old name. Each branch is right. Look at the merge.

```shell rodar
git init -q -b main .
printf 'def subtotal(items):\n    return sum(items)\n' > sums.py
printf 'from sums import subtotal\nprint(subtotal([1, 2]))\n' > screen.py
git add . && git commit -qm "start"

git switch -qc rename
sed 's/subtotal/total/g' sums.py > n && mv n sums.py
sed 's/subtotal/total/g' screen.py > n && mv n screen.py
git commit -qam "rename subtotal to total"

git switch -q main && git switch -qc receipt
printf 'from sums import subtotal\nprint("receipt", subtotal([5]))\n' > receipt.py
git add . && git commit -qm "add the receipt"

git switch -q main
git merge -q rename && git merge -q --no-edit receipt
echo "conflicts: $(git status --short | wc -l | tr -d ' ')"
echo "who still uses the old name:"
grep -n "subtotal" *.py
```

No conflict, and the merged program is broken. Git compares lines, and no line was touched by both. Only running the tests *after* merging reveals the problem. That is why a small step ends integrated, and not kept on a branch for three weeks.

And the conflicts that do appear? Mahmoudi, Nadi and Tsantalis examined almost 3,000 Java projects. Refactorings were involved in 22% of the merges with a conflict, and in those cases the disputed piece was larger: a median of 12 lines, against 7 in the rest [@mahmoudi2019, p. 6-7]. In 2026, a group that includes Brazilian researchers analysed 64 projects and saw that the number and the variety of refactorings on the branches each increase, on their own, the effort of merging [@oliveira2026, p. 1]. These are associations: long-lived branches accumulate refactorings *and* conflicts. The advice survives the caveat, because integrating early attacks both. Give notice before renaming something many people use, do the renaming on its own, in a delivery of minutes, and only then go back to the rest.

## Does refactoring cause defects?
The number seems to answer: in Bavota and colleagues, with 12,922 refactorings checked by hand in three systems, about 15% of the fixes had probably been induced by refactorings, above all by those that touch hierarchies [@bavota2012, p. 1-2]. Eight years later, part of the team repeated the study on 103 projects, with other tools. Accounting for the size of the commit, the presence of a refactoring still multiplied by 2.29 the odds that it would provoke a fix [@dipenta2020, p. 7].

Then they did something rare: they opened 384 of those commits and read them. In 62%, they found no sign that the refactoring was the cause. Sometimes the defect was in other lines of the same commit, sometimes it already existed and was only moved, sometimes the subjects were so mixed up that nobody could tell [@dipenta2020, p. 8]. The automatic method accuses the last person who touched the line, and refactoring means touching many lines.

In the other 38%, the refactoring really was to blame. One of the examples is a method extraction that lost sight of a null value, later repaired with a check [@dipenta2020, p. 9]. The honest number is smaller than the one advertised and larger than zero.

Ferreira and colleagues arrived from the other side. In 12 projects and 27,450 refactorings, refactored code turned out to be *less* prone to defects than code that was not refactored. Yet refactoring the same element several times brought no further protection [@ferreira2025, p. 1]. The studies do not contradict each other as much as it seems. One asks whether *the commit* that refactors carries risk. The other, whether *the piece* that was refactored is better off afterwards. Both answers may be yes, and neither design separates cause from choice: whoever refactors may be choosing the code they already look after.

## Extracting does not always help reading
Another promise that deserves measurement is that of clarity. José Aldo da Costa's doctoral thesis at UFCG followed the eyes of 32 novices in Java while they solved tasks with the method extracted or with everything in the same place. In two of the eight tasks, extraction cut the time by 70% to 78.8% [@costa2022]. In the task of finding the highest mark and in that of calculating a factorial, the eyes went back over the code far less. In that of adding numbers and in that of checking whether a number is even, they went back *more* [@costa2022, p. 100].

The last two are sums you understand at a glance. Giving them a name and a place forced the person to go there and come back. The reading this lesson proposes is that extracting helps when the name *replaces* reading the body, and hinders when the body was as clear as the name. These were novices, with short programs, and the thesis points to the study with experienced people as future work.

## Asking a model
Liu and colleagues gave 180 real refactorings to two language models. Of the 176 solutions from one of them, 63.6% were comparable to those of experts or better, and 13 were defective: they changed the behaviour or did not even compile. In the other, 9 out of 137 [@liu2024, p. 17]. The automatic tests caught only 4 of the 22 defective cases, and the rest depended on human reading [@liu2024, p. 17]. It is the argument of [aula:seguranca] under another name: the net has to exist *before* the model comes in.

The authors propose an ingenious route. Instead of accepting the model's code, you detect *which* refactoring it made and apply the same one with the editor's tool, which has already been tested [@liu2024, p. 1]. The model chooses the move, and the trustworthy machine carries it out. On a harder set, from 2026, the best model's success with a single request was 41.6%, and an agent that used tools reached 39.4% on compound refactorings [@xu2026, p. 1, 6]. A compound refactoring is a sequence of moves. The recipe for people holds for them: one at a time, with a test in between.

::: limite What these numbers do not say
Almost all of these studies use Java and open-source projects, recognise refactorings with a tool and deduce the origin of a defect from the history. A refactoring made and undone before the commit does not appear. Nor does a conversation that prevented the defect.
:::

# agora
## Exercises, from the first to a qualifying one
::: exercicio What is the subject?
A delivery (a) renames `calc` to `work_out_fine`, (b) swaps `>` for `>=` in the limit of days and (c) deletes an unused function. Into how many commits do you split it, and in what order?
:::

::: solucao
Three. First (a) and then (c), which change no result and can be checked with the earlier tests. Last (b), with a new test for the exact day of the limit. The order leaves the change of rule alone at the end, where it can be discussed and undone without taking the rest with it. Before (c), look for the name as text too.
:::

::: exercicio Is it a refactoring?
Say whether each swap preserves the behaviour, and under what condition: `x * 2` for `x + x`; `f() + f()` for `2 * f()`; `a and b` for `b and a`.
:::

::: solucao
The first preserves it for numbers. For text too, by luck: both repeat. If `x` is a call with an effect, the swap runs it twice, and the lemma does not apply. The second requires `f` to return the same value in both calls and leave no trace: with `input` or a random draw, it fails. The third changes two things: the order of evaluation, which matters when `a` protects `b`, as in `items and items[0]`, and the value returned when they are not true or false.
:::

::: exercicio Finding the size
Your tests take 45 seconds, one move in every 30 breaks something, and looking for the cause costs 2 minutes per move in the batch. What is the ideal batch? And if you cut the tests to 5 seconds?
:::

::: solucao
$k^{*} = \sqrt{0.75 / (0.0333 \times 2)} = \sqrt{11.25} \approx 3.4$. With 5 seconds, $T = 0.0833$ minutes, and $\sqrt{1.25} \approx 1.1$: one at a time. Running the tests every three or four moves is already reasonable in the first case.
:::

::: exercicio Keeping commits changes the sum
Suppose that, when a batch fails, you do not search by hand: you search by halves over the $k$ commits you kept, at a cost of $T \log_2 k$. What does the best batch become?
:::

::: solucao
The cost per move is close to $T/k + p\,T \log_2 k$. Differentiating: $-T/k^2 + pT/(k \ln 2) = 0$, and $k^{*} = \ln 2 / p$. The time the tests take has vanished. With $p = 4\%$, it gives about 17. Two readings: with slow tests, small commits that are kept let you run the whole suite in batches without losing the cause. And this holds only if each commit can be tested on its own.
:::

::: exercicio Qualifying
A team wants to prove that the practice "one move, one test, one commit" reduces defects. It compares, in its own history, small and large commits, and sees fewer defects per commit in the small ones. Criticise this and propose a better study.
:::

::: solucao
**The unit is wrong.** A hundred commits of five lines and one of five hundred do the same work. Defects *per commit* fall by division, even if nothing improves. The comparison has to be per finished task.

**The choice is not random.** Undemanding tasks produce small commits. Difficulty explains both sides.

**Detection depends on size.** In a large commit, it is harder to attribute the defect, and automatic attribution accuses whoever touched it last, as the manual reading by Di Penta and colleagues showed [@dipenta2020, p. 8].

**A better design.** Choose real maintenance tasks, with an acceptance suite that people do not see. Each participant does two similar tasks, one under each way of working, with the order drawn by lot. In form A, the tests run at every move. In B, only when the person wants. Measure the total time, the failures in the hidden suite and the minutes between introducing and noticing each mistake, with the screen recorded. The third number is the most informative, because that is where the proposed mechanism acts. Analyse the difference *within* each person. Threats: learning between tasks, tasks too short for the effect to appear, and the fact that volunteers already like tests. The conclusion would change if mistakes were noticed earlier in form A and total time and failures did not change: the practice would be comfortable, and not effective.
:::

## A one-month research plan
**Question.** In your team, how long does a mistake survive, and does that depend on the size of the delivery?
**Method.** Take the last fifty defects fixed. For each, use the search by halves to find the version in which it came in. Read the commit and mark whether it mixed subjects.
**Data.** Days between entry and fix, lines altered, number of subjects, and whether there was a test that could have reported it.
**Threats.** Only fixed defects appear. The old ones have had more time to survive. A single person marking the subjects tends to see what they expect: use two and measure the agreement, as in [aula:cheiro].
**What would change the conclusion.** If mixed deliveries neither last longer nor take longer to repair, the effort of separating is not paying for itself here.

# lembrar
## Today's debate
**Separate it from normal work, or do it alongside?** Murphy-Hill, Parnin and Black told two modes apart. In **flossing**, the person refactors a little while doing something else. In a **root canal**, they stop everything and tidy for a good while. Adjusting the sample, about 30% of the Eclipse commits mixed refactoring with a change of behaviour, and only 3% were pure refactoring [@murphyhill2009, p. 7]. That is 40 commits read by hand, from a project that makes refactoring tools.

The lesson recommends separate commits, and almost nobody works like that. Both sides are right about different things. *Doing it* alongside is natural: Silva, Tsantalis and Valente, at UFMG, asked 222 people why they had refactored, days after the fact. The most common answers were about finishing the task in hand, such as reusing a piece of code or accommodating a new case. Of the 11 reasons for extracting a method, only 2 spoke of removing smells [@silva2016, p. 6, 9-10]. Jalisson Henrique's master's dissertation at UFBA confirms it by another route: in only 16% of the extractions did the commit message state an intention to improve the code [@henrique2023]. *Storing it* separately is a courtesy to the reviewer and to whoever goes looking for a defect. You can work mixed and separate before you deliver.

**Never ask for a month only for this?** The lesson's interview answer is good for most cases and is not a law. In Windows, a dedicated team reorganised dependencies between modules for years, from the top down, with its own tools and an automatic block on new violations. The aim had business value: reusing parts of the system in other products [@kim2012, p. 6-7]. The most refactored modules had a reduction in defects 12% larger than the set of all altered modules [@kim2012, p. 9]. The authors warn that this is correlation, and that the expertise of that team may explain part of the result [@kim2012, p. 9-10]. What separates this case from the "cleaning month" is having a defined destination, an owner and a way of measuring arrival.

**By hand or with the tool?** In 2009, 89% of the refactorings observed in Eclipse had no trace of a tool, even when one existed [@murphyhill2009, p. 8]. In 2016, 55% of people said they had done it by hand, and lack of trust led the reasons [@silva2016, p. 8-9]. With 66 silent faults on record [@wang2024, p. 3], the distrust is no whim. The sensible combination is to use the tool for what it knows how to check, such as renaming in a typed language, and to run the tests all the same.

## The date spoken on stage and the work nobody sees
The Windows case had a destination, an owner and a measure. Much refactoring keeps other company: a promise made in public by someone who didn't ask first. The scene is composite and fictional, and the numbers are made up.

In May, at an industry fair, Leocádia, operations director of a coach company, said into the microphone: "in November, passengers will buy on a new system". The fare calculation is eleven years old and serves 84 coach routes. Dimas's team decided to change that calculation in small steps, with the tests green. By August they had delivered 61 steps. Every Friday report ended the same way: "no result changes".

Leocádia reads the twelfth and asks: "what have you done since May?". Then she asks for everything to be switched at once on 1 November, two weeks before the busiest holiday of the year.

### What each one is holding
Leocádia spoke on stage because a competitor had recently launched its site, and the board wanted an answer. Going back costs her word in front of people she sees every month. And, going by what she received in writing, nothing has happened.

Dimas knows that a single switch of 84 routes, right before the holiday, is the leap this lesson says to avoid. But he has a share in the knot too. Since June he had suspected that "a new system in November" wouldn't fit. He told his own team, and he didn't tell her. He wrote "refactoring in progress" and hoped she would understand.

### Saying the date aloud changes the date
Stephanie Pezzo, Mark Pezzo and Eric Stone asked people to predict how long a task would take them. Some said the prediction aloud, to an experimenter they knew. Others answered anonymously. The spoken predictions were too optimistic, and tracked the real time less well. The anonymous ones didn't show the optimism [@pezzo2006]. We read the abstract. It is a laboratory task, and not a system that takes months. Nor does the study say what to do with a promise already made.

It does support a reasonable suspicion: the audience may have helped to choose November. And it suggests a precaution that serves both. The next estimate will be written by three people, separately, before anyone speaks.

### Three possible answers
| Path | Gains | Loses |
|---|---|---|
| Switch the 84 routes on 1 November | the sentence from the stage, whole | the chance of finding the cause if something breaks over the holiday |
| Say that November is off | the steps keep their pace | the trust of Leocádia, who only heard in August |
| Take 6 routes to the new calculation and the new screen in November, and the rest by March | something true to show, with a way back | five weeks of tidying, the loyalty points, and four months with two calculations live |

Dimas recommends the third and starts with the part that is his: "I suspected this in June and didn't tell you. The mistake was mine". Only then does he show what the 61 steps bought. In April, adding a fare took nine days. The last three took four. That is what the report should have said every Friday.

Leocádia doesn't like it. She will have to say in public that it is 6 routes, and that the loyalty points have moved to the following year. She accepts on one condition: any doubt about March reaches her in the same week. Dimas pays too. The remaining steps stop for five weeks, and two calculations side by side mean comparing answers every day.

::: exercicio Report small steps to someone who promised a date
You have delivered two months of refactoring and nothing has changed on the screen. Write the report, in up to six sentences, to a director who promised something new in public.
:::
::: solucao
One version: "Leocádia, passengers can't see a difference yet, and that is expected at this stage. What has changed is the price of the next change: adding a fare took nine days in April, and four for each of the last three. The whole system won't be ready in November. Six routes will, with the new screen, if the loyalty points leave the scope. I need your decision by Thursday. What about that date can you not afford to lose?"

**Marking, from 0 to 5.** Shows the gain through something she can check, and not through a count of commits (2). Says what won't fit, without hiding it at the end (1). Offers a piece that is true, with what goes in exchange (1). Asks what the promise protects (1). Lose a point for blaming the stage. If "nine to four" comes from three hand-picked cases, the report misleads; use them all.
:::

**One step up.** A principal puts into the plan of any invisible work one monthly measure that an outsider can understand. A director asks something else: why did June's doubt only arrive in August? The year before, the person who raised a delay early was moved off the project. The team saw it, and learned to write "in progress".

## Open problems
::: aberto Checking behaviour in a dynamic language
The mapping study by AlOmar and colleagues concludes that there are kinds of refactoring whose behaviour preservation has been little studied, and that several strategies can be combined [@alomar2021, p. 1]. **Question:** in Python, how much is gained by adding up type analysis, a search for the name as text and a run of the tests? **Method:** apply automatic renames to projects with a good suite and count what each check reports on its own. **Threat:** projects with a good suite are the least representative.
:::

::: aberto Compound refactorings that finish
Ana Carla Bibiano's doctoral thesis at PUC-Rio starts from an observation: an isolated move seldom removes a smell, and sequences often stop short or create new problems. Of the 21 developers who assessed the proposed set of recommendations, 85% said they would use it [@bibiano2023]. **Question:** does knowing the whole sequence beforehand bring more people to the end? **Method:** the same task, with and without the script. **Data:** did the smell go, and did another appear? **Threat:** saying you would use it is not using it.
:::

::: aberto Models that respect the step
In the data of Xu and colleagues, compound refactorings are the main source of failure for the models [@xu2026, p. 1]. **Question:** does forcing the agent to test and save at every move improve success, or only the cost? **Method:** the same tasks, with the short loop and with a single delivery. **Threat:** the public tasks may have been part of the training.
:::

## When to stop
Go back to the question that the climbing wall was hiding. One more move is justified when it makes cheaper a change you *know* is coming. If you cannot say which, stop and save. Before you leave, make the last check, which fits in one line of the delivery text: "no result changes, checked by these tests, for these uses". If that sentence is hard to write, the step is not finished yet.
