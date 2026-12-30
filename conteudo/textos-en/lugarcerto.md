# ideia
## Finding and deciding are two questions, and they can disagree
The first pass asked for the point where the reader looks and the owner decides. To use that in a hard case, both halves need a definition.

::: definicao The two criteria for a place
Let $L$ be the set of possible places for a rule $r$: functions, files, modules, systems.

- **The reader's criterion.** Each person looking for $r$ opens places in some order and pays a cost for each place opened. $B(\ell)$ is the average cost of finding $r$ when it is in $\ell$.
- **The owner's criterion.** Someone has the authority to change $r$. $M(\ell)$ is what the change costs that person when $r$ is in $\ell$: files opened, other teams consulted, releases.

A place is good when $n_b\,B(\ell) + n_m\,M(\ell)$ is small, with $n_b$ searches and $n_m$ changes a month.
:::

The sum explains why the advice "put it where it makes sense" starts arguments. People who read a lot and change little look at $B$. People who change it every week look at $M$. Both are right about their own part.

It also shows that there is more than one repair. Moving the code changes $B$ and $M$ together, and it costs. A better name changes only $B$, and usually costs less.

```svg alt="Four cases: readers find the code or miss it, and the owner of the rule is there or elsewhere" legenda="Read the column to see whether anyone finds the code, and the row to see whether the owner of the rule is there. Each box names the cheapest repair."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="110" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">readers find it</text><text x="294" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">readers miss it</text><rect x="20" y="58" width="176" height="78" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="108" y="92" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">right place</text><text x="108" y="116" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">leave it alone</text><rect x="204" y="58" width="176" height="78" rx="9" fill="#33300f" stroke="#facc15" stroke-width="2"/><text x="292" y="92" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">needs a signpost</text><text x="292" y="116" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">name, index, link</text><rect x="20" y="172" width="176" height="78" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="108" y="206" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">needs a path</text><text x="108" y="230" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">call the owner</text><rect x="204" y="172" width="176" height="78" rx="9" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2"/><text x="292" y="206" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">reception drawer</text><text x="292" y="230" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">move at next change</text><text x="200" y="48" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">the owner is here</text><text x="200" y="162" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">the owner is elsewhere</text></svg>
```

The word **owner** here is the one from [aula:srp]: whoever asks for the change and answers for it. It is not whoever wrote the line.

## The name is half of the address
Nobody searches a file for what it contains. They search for what the name promises. So the question of place is partly a question of words, and people's words agree very little.

George Furnas and colleagues asked people to name objects in five domains. In all of them, two people favoured the same term with a probability below 0.20. Giving access through a single name, chosen by the designer, would fail 80% to 90% of the time in many common situations [@furnas1987].

With programs, the result was similar. Dror Feitelson and colleagues asked 334 people to name variables, constants and functions in described scenarios. Over 47 questions, the median chance of two people giving the same full name was 6.9% [@feitelson2022, p. 6].

The same study brings the good news. Once chosen, the name is usually understood by most people [@feitelson2022, p. 6]. **Inventing the name the other person would use is hard. Recognising a good name is less so.** The consequence for placement: count on someone running their eyes down a list of names, more than on someone guessing yours.

## Three traditions answer "where?" with different fears
**The object tradition** wants data and behaviour together. Martin Fowler calls it an *anaemic model* when objects only hold values and all the rules live in services around them. His argument is about cost: you pay for the work of linking objects to a database without receiving what objects offer [@fowler2003anemico]. The fear is the scattered rule.

**The systems tradition** wants the function where there is enough knowledge to complete it. Jerome Saltzer, David Reed and David Clark open their 1984 article by saying that choosing the boundaries between functions is perhaps the primary activity of a system designer [@saltzer1984, p. 1]. Their argument pushes the function upwards, closer to whoever uses it. The fear is the guarantee that looks complete and is not.

**The data tradition** wants the sum close to the rows it reads. If the program asks, waits and asks again, a good part of the time goes on the network. Sending the whole procedure to the database avoids that conversation [@kleppmann2017, p. 254]. The fear is the journey.

The three are not fighting over the same case. The first is about *change*, the second about *correctness*, the third about *time*. When someone says "this is in the wrong place", ask which of the three is at stake. Much of the argument ends there.

## What belongs to the neighbouring lessons
[aula:camadas] is about who may depend on whom. [aula:ocultar] is about what a module hides. [aula:bordafina] is about the same rule across several channels, and [aula:chamardireto] about the cost of crossing the network. The question here comes earlier: given one line of rule, in which of those places does it live?

# imagine
## The drawer is right about the reader and hides who decides
The story of the gloves shows the first criterion well. The nurse has a search order, the dressing room comes first, and reception is not even on the list. The cost did not appear to the person who put them away. It appeared later, to someone else, as a box bought without need.

The analogy misleads in two ways.

- **A glove exists in only one place.** A rule can exist in two. The nurse who cannot find the gloves notices they are missing. Someone who cannot find the rule about fines writes another, and nobody notices until the two disagree.
- **The drawer decides nothing.** Gloves do not change price. A rule changes, and someone answers for it. That is the owner's half, which the story leaves out.

The health centre also has a way out that code inherits: the sign. If the gloves must stay in the pharmacy for stock control, a notice in the dressing room solves the search without moving the box. In a program, the sign is a name, a shortcut, a line in the documentation or a small function that only calls the right one.

# preveja
## People search by symptom, and the symptom lives somewhere else
The question in this lesson has an answer you can work out. The next one does not: where would a newcomer open first?

Andrew Ko and colleagues filmed ten students with Java experience working on a 508-line drawing program that none of them knew. There were five tasks in 70 minutes. Of 48 task starts, 40 began with a text search. On average, **88% of searches led to nothing that was useful later** [@ko2006, p. 977].

One example from the study could have been made for this lesson. In one of the repair tasks, half of the people first opened the class `PencilPaint`. The file that mattered had a generic name, `PaintWindow` [@ko2006, p. 977]. The specific name attracted them, and the generic one gave no warning.

It is a small sample, with one program and an editor from 2006. The percentages do not carry over to your team. The mechanism is what matters: the person turns the symptom into a word and searches for the word.

Other authors reached the same point through a theory. Joseph Lawrance and colleagues compared someone debugging with an animal following the scent of its prey. With ten professionals, a model that used only cues and links between pieces of code predicted navigation better than comparable models without the cues [@lawrance2013]. The "scent" is the word that appears in the file name.

## "The right name is obvious"
Imagine that twenty people on a team say what they would call the function for the fine. The answers below are invented for the lesson. Before you read the output, take a guess: how many names would you have to accept to serve 80% of them?

```python rodar
from collections import Counter

names = Counter(
    fine=5,
    fine_amount=4,
    calculate_fine=4,
    late_fee=3,
    charge=2,
    delay_price=1,
    penalty=1,
)
total = names.total()

same = sum((n / total) ** 2 for n in names.values())
print(f"same name by chance: {same:.0%}")

found = 0
for how_many, (name, n) in enumerate(names.most_common(4), 1):
    found += n
    print(how_many, f"{found / total:.0%}", "with", name)

with_fine = sum(n for name, n in names.items() if "fine" in name)
print(f"search for the piece 'fine': {with_fine / total:.0%}")
```

The chance of two people giving the same name is the sum of the squared proportions, the same sum used in Feitelson's study [@feitelson2022, p. 6]. It came to 18%, even with a clear favourite.

Compare the last two lines. It takes four full names to cover 80% of the people. The piece `fine`, alone, covers 65%. Hence a recommendation from this lesson: **put the business word in the name, whole and without abbreviation**. Someone searching for a piece will find it, even if they would have chosen another name.

## "I would read the body before using it"
In "Break it on purpose", the newcomer believed `read_delay_plus`. Many people's first reaction is to say they should have read the function. Reading every function you call would take the whole day. The name exists so that you can skip the reading.

And reasonable names already divide opinion. Feitelson asked what `pay(hours, rate)` does in a factory. That it *works out* the amount was the reading of 49 people. That it *transfers* the money was the reading of 36 [@feitelson2022, p. 6]. If half the team thinks the function only does a sum, someone will call it inside a report.

The difference between working out and transferring is a difference of place. The sum lives in the rules. The transfer talks to a bank. When a name leaves doubt between the two, the likeliest reason is that the function is in two places at once.

# rodar
## The best search order is chance divided by cost
Turn the search into numbers. The rule about fines is in one of three files. You have a guess about the chance of each and you know how many lines you would have to read. In which order do you open them?

::: teorema Optimal search order
The rule is in exactly one of the places $1, \dots, n$. Place $i$ contains it with chance $p_i$ and costs $c_i > 0$ to read. Whoever reads the right place recognises the rule and stops. The average cost is smallest when places are opened in decreasing order of $p_i / c_i$.
:::

::: demonstracao
Number the places in the order they are opened. The average cost is $\sum_i p_i \sum_{j \le i} c_j$.

Take two neighbours in the order, $a$ right before $b$, and swap them. Anything before or after the pair keeps its cost, because the total of lines read up to there is the same. If the rule is in $a$, the swap adds $c_b$. If it is in $b$, the swap saves $c_a$. The change is
$$ \Delta = p_a c_b - p_b c_a. $$
It is negative exactly when $p_a / c_a < p_b / c_b$. So an order with a neighbour of smaller ratio in front of one with a larger ratio can be improved. Swapping neighbours that are out of order ends in the decreasing order, without ever raising the cost. You reach it from any order, so none is better.
:::

The program tries all six possible orders. The chances and sizes are invented.

```python rodar
from itertools import permutations

places = {
    "delays.py": (0.20, 40),
    "fines.py": (0.45, 60),
    "screen.py": (0.35, 200),
}


def average(order):
    read = total = 0
    for name in order:
        chance, lines = places[name]
        read += lines
        total += chance * read
    return round(total, 1)


for order in sorted(permutations(places), key=average):
    print(average(order), " > ".join(order))

for name, (chance, lines) in places.items():
    print(name, round(1000 * chance / lines, 2))
```

The best order reads 152 lines on average. The worst, 253. And look at the position of `screen.py`: it has a 35% chance, almost twice that of `delays.py`, and still comes last. A 200-line file pushes the search away, even when it is a good guess.

```svg alt="Two search orders. Starting with fines, you read 60, 100 or 300 lines; starting with the screen, 200, 260 or 300" legenda="Each bar is the total number of lines read before finding the code in that file. A long file at the start makes every other answer dearer."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="400">lines read until found, if it is in</text><text x="16" y="54" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">fines.py first</text><text x="384" y="54" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">average: 152</text><text x="16" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">fines</text><rect x="84" y="68" width="48" height="18" rx="4" fill="#34d399"/><text x="140.0" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">60</text><text x="16" y="110" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">delays</text><rect x="84" y="96" width="80" height="18" rx="4" fill="#34d399"/><text x="172.0" y="110" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">100</text><text x="16" y="138" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">screen</text><rect x="84" y="124" width="240" height="18" rx="4" fill="#34d399"/><text x="332.0" y="138" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">300</text><text x="16" y="172" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">screen.py first</text><text x="384" y="172" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">average: 247</text><text x="16" y="200" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">screen</text><rect x="84" y="186" width="160" height="18" rx="4" fill="#fb8b8b"/><text x="252.0" y="200" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">200</text><text x="16" y="228" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">fines</text><rect x="84" y="214" width="208" height="18" rx="4" fill="#fb8b8b"/><text x="300.0" y="228" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">260</text><text x="16" y="256" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">delays</text><rect x="84" y="242" width="240" height="18" rx="4" fill="#fb8b8b"/><text x="332.0" y="256" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">300</text></svg>
```

The proof assumes that whoever reads the right place recognises the rule. Ko showed that this fails: bad names make people walk past it. In that case they come back to the same file, and the real cost is higher than the model's.

## What a convention is worth
Now switch roles. You are the one *putting things away*. If people follow the best order, finding the rule in `fines.py` costs 60 lines. In `delays.py`, 100. In `screen.py`, 300. **The same code costs five times more to find in the last place on the list than in the first.**

A team convention acts on the $p_i$. If everyone knows that prices live in `fines.py`, the chance there goes to nearly 100%, and the average falls from 152 to 60 lines. The saving appears once per search, and the cost of agreeing the convention is paid once. By the same sum, a convention that half the team ignores is worth little: the chances stay spread out.

The choice between "the most logical drawer" and "the drawer everybody already opens" becomes clear. By the reader's criterion, the second wins. A slightly less elegant, well-known place beats a perfect one that nobody imagines.

## Repeating a step is harmless in only one case
In "Break it on purpose", the fine was applied twice. Not every repeated step does damage. You can say exactly which ones do.

::: definicao Idempotent step
A function $f$ from a set to itself is **idempotent** when $f(f(x)) = f(x)$ for every $x$.
:::

::: teorema When the distracted layer does no harm
If $k \ge 1$ layers apply $f$ in sequence, the result equals that of a single layer for every $x$ and every $k$ if, and only if, $f$ is idempotent.
:::

::: demonstracao
If the result is equal for every $k$, take $k = 2$: that is the definition. The other way, by induction: for $k = 1$ there is nothing to prove. If $f^{k}(x) = f(x)$, then $f^{k+1}(x) = f(f^{k}(x)) = f(f(x)) = f(x)$.
:::

```python rodar
from html import escape


def fine(days):
    return days * 2


def cap(days):
    return min(days, 30)


steps = {
    "strip spaces": (str.strip, "  ladder "),
    "cap at 30": (cap, 45),
    "round": (round, 7.6),
    "double": (fine, 3),
    "escape HTML": (escape, "saw & file"),
}
for name, (step, data) in steps.items():
    once = step(data)
    twice = step(once)
    print(f"{name}: {once!r} -> {twice!r}", once == twice)
```

Stripping spaces, capping and rounding survive repetition. Doubling does not. Nor does escaping text for HTML: the `&` becomes `&amp;`, and the second time the `&` of `&amp;` is escaped again. If you have ever seen `&amp;amp;` on a page, you have seen two layers that did not agree on who would do the work.

This gives a priority. Converting units, applying rates, adding tax, shifting time zones and escaping text **need a single place and a name that warns**. Normalising and capping tolerate carelessness. If time is short, start tidying with the first group.

## The type closes the door that the name leaves ajar
The name warns people who read. The type warns people who did not. If days and pounds are different types, applying the fine to a fine stops being possible.

```python rodar falha
from dataclasses import dataclass


@dataclass(frozen=True)
class Days:
    value: int


@dataclass(frozen=True)
class Pounds:
    value: int


def fine(delay):
    if not isinstance(delay, Days):
        raise TypeError(f"fine expects Days, got {delay}")
    return Pounds(delay.value * 2)


print(fine(Days(3)))
print(fine(fine(Days(3))))
```

The error points at the line that made the call and says what arrived. The step now goes from one set to *another*, from `Days` to `Pounds`, and the composition `fine(fine(x))` has lost its meaning. Here the check happens while the program runs. A type checker would find the same mistake without running it, from the annotations `delay: Days` and `-> Pounds`.

The price is more ceremony when you add and display values. It is worth it for quantities that cross modules. Inside a three-line function, a number will do.

# linhas
## Four questions, in the order in which they rule places out
The exercise in this lesson used two questions. With real cases, four solve more, and the order matters: the first ones cut options, the last ones break ties. The list is this lesson's own.

1. **Does the rule still hold without this channel?** If it also holds by phone, by file or through an agent, it does not live on the screen.
2. **Who has the knowledge to complete it?** If only one point in the system knows everything it needs, it lives there, even if a partial copy comes earlier.
3. **Who asks for the change?** It lives in the module that this person or area already causes to change.
4. **How much data does it read to return how much?** If it reads a lot and returns little, the *execution* can move close to the data.

Apply them to the lines of the example.

| Line | What it does | Question that decides | Place |
|---|---|---|---|
| 1 | keeps the delays | 2: only storage knows the format | storage |
| 7 | returns the days | 2 | storage |
| 10 | multiplies by 2 | 1 and 3: it holds by phone, and the board decides | rules |
| 4 | reads and multiplies | none: it joins two owners | split in two |
| 13 | shows them side by side | 1: it exists only on the screen | screen |

The fourth question is about *where it runs*, and the first three about *where it is written*. Confusing the two is behind many arguments about databases. The text of the rule can live in a file owned by the payments team and be executed inside the database.

## Moving a step can change the result
"I only moved the line" sounds safe. It depends on what the line does and on what it crossed. The commonest case is swapping the order of a calculation and a sum.

::: teorema When a calculation can cross the sum
Let $f$ be a function from numbers to numbers. $f(x_1 + \dots + x_n) = f(x_1) + \dots + f(x_n)$ holds for every non-empty list if, and only if, $f(x + y) = f(x) + f(y)$ for every pair.
:::

::: demonstracao
One way is the case $n = 2$. The other is by induction. For $n = 1$, both sides are $f(x_1)$. If it holds for $n$, call $s = x_1 + \dots + x_n$. Then $f(s + x_{n+1}) = f(s) + f(x_{n+1})$, and $f(s)$ is the sum of the parts by hypothesis.
:::

Multiplying by 2 passes the test. Rounding does not. Capping does not either.

```python rodar
from decimal import ROUND_HALF_UP, Decimal

PENNY = Decimal("0.01")


def pence(amount):
    return amount.quantize(PENNY, rounding=ROUND_HALF_UP)


fines = [Decimal("0.335")] * 3
per_item = sum(pence(f) for f in fines)
on_total = pence(sum(fines))
print("round each one:", per_item)
print("round the sum: ", on_total)

double = [2 * f for f in fines]
print(
    "doubling commutes with adding:",
    sum(double) == 2 * sum(fines),
)
```

Three fines of 0.335 give 1.02 if each is rounded and 1.01 if the rounding comes at the end. Neither is a programming mistake. They are **two rules**, and the choice belongs to whoever answers for the charges. With $n$ amounts rounded to the penny, the sum drifts from the exact value by up to $n \times 0.005$. Over a million rows, the limit is 5,000 pounds.

That is why moving a rounding step from the screen to the database, or from the item to the total, is not tidying. It is a change of rule, with an owner and with a test.

## When the calculation should run inside the database
The interview question about adding up a million rows has research behind it. Alvin Cheung, Samuel Madden, Owen Arden and Andrew Myers built a system that splits a program between the application server and the database server. It measures the execution, builds a graph of what each step hands to the next and solves an optimisation problem: cut as little communication as possible without exceeding a limit on work in the database [@cheung2012, p. 1476].

[aula:chamardireto] shows the minimum cut between two processes. What is new here is the **slack**: how much more processing the database can take. The program tries every way of splitting a four-step task. The numbers are invented.

```python rodar
from itertools import product

steps = ["fetch", "filter", "add up", "format"]
cpu = {"fetch": 0, "filter": 3, "add up": 2, "format": 1}
network = {
    ("fetch", "filter"): 900,
    ("filter", "add up"): 80,
    ("add up", "format"): 1,
}


def best(slack):
    options = []
    for sides in product(["db", "app"], repeat=len(steps)):
        where = dict(zip(steps, sides))
        if where["fetch"] == "app" or where["format"] == "db":
            continue
        in_db = [p for p in steps if where[p] == "db"]
        if sum(cpu[p] for p in in_db) > slack:
            continue
        kb = sum(v for (a, b), v in network.items() if where[a] != where[b])
        options.append((kb, in_db))
    return min(options)


for slack in [6, 4, 2]:
    kb, in_db = best(slack)
    print(f"slack {slack}: {kb} KB, in the database: {', '.join(in_db)}")
```

```svg alt="Three rows with the four steps. With slack 6, three steps stay in the database; with slack 4, two; with slack 2, one" legenda="The dashed line is the network. The less slack the database has, the sooner work leaves it and the more data travels."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="400">blue: in the database</text><text x="384" y="24" font-size="15" fill="#34d399" text-anchor="end" font-weight="400">green: in the app</text><text x="16" y="56" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">slack 6</text><text x="384" y="56" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">1 KB on the network</text><rect x="16" y="66" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="57.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">fetch</text><rect x="111" y="66" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="152.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">filter</text><rect x="206" y="66" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="247.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">add up</text><rect x="301" y="66" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342.5" y="88" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">format</text><path d="M295 60V106" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><text x="16" y="132" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">slack 4</text><text x="384" y="132" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">80 KB on the network</text><rect x="16" y="142" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="57.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">fetch</text><rect x="111" y="142" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="152.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">filter</text><rect x="206" y="142" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">add up</text><rect x="301" y="142" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342.5" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">format</text><path d="M200 136V182" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><text x="16" y="208" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">slack 2</text><text x="384" y="208" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">900 KB on the network</text><rect x="16" y="218" width="83" height="34" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="57.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">fetch</text><rect x="111" y="218" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">filter</text><rect x="206" y="218" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">add up</text><rect x="301" y="218" width="83" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342.5" y="240" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">format</text><path d="M105 212V258" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/></svg>
```

With slack, filtering and adding up go to the database, and 1 KB crosses. Without it, the best split *allowed* carries 900 KB. The optimal answer changed without a single line of the program changing.

The authors observed this under real load. With 16 cores on the database, the automatic split put almost all the logic there, like the version made by hand. Limited to three cores and under heavy demand, the database became the bottleneck, and the version with everything in the database lost to the one that left the logic in the application [@cheung2012, p. 1479]. The largest gain they report is 3 times in delay and 1.7 times in throughput, in standard tests and with a network answering in 2 milliseconds.

Another group looked at the problem from inside the database. Karthik Ramachandra and colleagues explain why functions written in SQL Server were slow: they were called once per row, with a context switch each time, and the optimiser could not see what was inside [@ramachandra2017, p. 3]. When the function was translated into an expression of the query itself, one example fell from 24.2 to 0.8 seconds [@ramachandra2017, p. 11]. **"In the database" does not guarantee "close to the data".** A loop inside the database is still a loop.

Fowler weighs the other side: understanding, duplication, testing, changing supplier. His position is that ease of change comes first and gives way to a critical performance problem. In that case, he suggests writing the query as a *data source*, with as little of the rule in it as possible [@fowler2003sql]. Kleppmann lists what is awkward about code in the database: debugging, versioning, testing and monitoring are harder, and a poor procedure hurts every application sharing that database [@kleppmann2017, p. 255].

Put the four together and a working rule comes out, which is this lesson's inference:

- **filtering, joining and adding up** go to the database, because they shrink what travels;
- **the definition** ("a delay counts from the second working day") stays in a place with a name, an owner and a test, be it a function or a view versioned alongside the code;
- **the decision to move** has a number before and after, and is reviewed when the load on the database changes.

## Some rules are complete only at the end point
Saltzer, Reed and Clark tell of a case at MIT. The network checked each packet on each hop. The people writing programs trusted that. One machine along the way swapped two bytes about once every million, *inside its own memory*, where nothing was checked. The files of an operating system were corrupted little by little, and the repair was comparing them with old listings, by hand [@saltzer1984, p. 3-4].

The general argument: when a function can be done completely only with the knowledge of whoever stands at the end point, the version done in the middle does not replace it. It can exist as a help to performance [@saltzer1984, p. 2].

Read the question about the form again through that lens. The screen knows whether the field is empty. It *does not know* whether someone else took the last drill a second ago. The public catalogue of software weaknesses has a name for the mistake of trusting only the screen, CWE-602, and asks for every security check done in the client to be repeated on the server [@cwe602].

The service is not the last end point either. "There are no two active loans of the same ladder" depends on every record, and two simultaneous requests pass the service's check together. Peter Bailis and colleagues examined 67 applications and showed that the no-duplicates rule, written only in the application, lets duplicates in when there is concurrency [@bailis2015, p. 6]. [aula:agregado] has the numbers.

| Rule | The screen helps | The service guarantees | The database guarantees |
|---|---|---|---|
| field filled in | yes, at once | yes | it can |
| up to three loans | shows how many are left | yes, if the group is protected | with a lock or a version |
| one ladder, one loan | does not know | not alone | yes, with a unique constraint |
| date written as 05/03 | yes, this is its job | no | no |

There is repetition in that table, and it differs from the repeated fine. Checking "is it filled in?" twice is idempotent: the second time confirms or refuses, and does not alter the value. **Checking may repeat. Transforming may not.**

## The owner can be written down, and the file helps
If the place depends on who decides, it is worth recording who decides. A repository on GitHub accepts a `CODEOWNERS` file that links paths to people or teams. When a change touches the path, their review is requested automatically [@github2026].

```text
/rules/fine.py     @loans-board
/storage/          @data-team
/screen/           @front-desk-team
```

The example is not executed, and the names are fictional. Notice the useful side effect: **writing this file tests your design**. If one path needs three owners, there are three subjects in it. If the rule about fines is in `/storage/`, the review goes to people who do not decide the price.

## "It's the rule" doesn't say what the rule protects
A file can record who approves. An architecture rule goes further: it decides the place before the case exists. When the reason is lost, an order remains, and whoever applies it can no longer defend it. The supermarket chain in this scene, with its people and numbers, does not exist.

The rule is one line long: "business rules only in the central service". Quitéria reviews the projects and enforces it. Evaldo looks after the tills in 11 shops.

In the last quarter, the shops' connection to the central service dropped 27 times, 14 hours in all. During that time the till goes on selling, but it doesn't work out "buy 3, pay for 2". The customer pays in full, complains and comes back. Refunds came to £8,900. Evaldo asks to work out the offer in the till itself when the connection drops.

Quitéria refuses: "that's the rule". Evaldo asks why. She answers: "because business rules live in the central service". What he hears is that nobody read the request. She, on her way to the next meeting, thinks she has explained.

### A sentence with "because" and no reason
Quitéria's second answer has the shape of an explanation and repeats the rule. This was studied in a photocopier queue. In 1978, Ellen Langer, Arthur Blank and Benzion Chanowitz had people ask to go first, sometimes with a reason that made sense, sometimes with one that said nothing. They concluded that, if the request has the usual shape and demands no effort, people respond without noticing that the reason says nothing [@langer1978].

The result became a legend on persuasion courses, and deserves its other half. In 1985, Valerie Folkes recreated the situation in four studies. She didn't reproduce the result in the two that tested it, and saw people **weigh** the reason: those who said they didn't want to wait got less than those who said they were feeling ill [@folkes1985]. We read both abstracts.

For a project, the two studies together suggest caution. Don't rely on the empty sentence even when it gets through. The 1978 work itself foresaw the exception: a request that costs a lot makes people pay attention. Accepting 27 drops costs Evaldo a lot.

### The story that was missing
Quitéria tries to write down the reason and finds that she doesn't know it. She inherited the rule. She asks Leonor, the director who signed it, and the story comes out. Two years ago, each shop worked out the offer in its own way. There were four versions, and the same basket cost different amounts in two parts of town.

The rule protected **a single definition**. It was never about which machine does the sum. The lesson separated those two things: where the rule is written and where it is run. Now the proposals can be compared by the reason:

| Proposal | A single definition? | Works without a connection? | Price |
|---|---|---|---|
| Everything in the central service | yes | no | £8,900 a quarter, and the ill will |
| Each till with its own sum | no | yes | the return of the four versions |
| Definition in the centre, table published every night and applied in the till | yes | yes | an offer cancelled in the morning still holds, until night, in a till with no connection |

They recommend the third to Leonor, with its price in plain view. Someone in the commercial department will have to accept, in writing, that a withdrawn offer may hold for a few more hours in a shop without a network. The till gains a copy, and the centre checks afterwards, sale by sale, whether the sum was the same. Evaldo gets what he needed and also an obligation: a table more than 24 hours old is not used.

Quitéria loses something that wasn't on the table. She spent two years saying no with conviction, and some of those refusals may have had no reason. Instead of defending the past, she reopens three refusals from the last six months and tells the people who asked.

::: exercicio Rewrite the order
Turn "business rules only in the central service" into a rule that someone can defend and challenge. Use up to five sentences.
:::
::: solucao
One version: "Each pricing rule has a single definition, in the central service, with an owner in the commercial department. Reason: in 2024, four versions of the same offer charged different amounts for the same basket. Another system may **run** the rule from the published table, if it checks the version and refuses an expired table. Writing the sum again elsewhere needs a record with a reason, an owner and an end date. Anyone who thinks the rule gets in the way brings the case and the cost to Thursday's review, and gets an answer within five days."

**Marking, from 0 to 5.** Says what it protects, with the fact that gave rise to it (2). Separates what is forbidden from what only looks forbidden (1). Opens a route for exceptions with an owner and an end (1). Says how to challenge it and how soon the answer comes (1). "Except where justified", without saying by whom, scores nothing.
:::

**One step up.** A principal tests each rule she applies with one question: which case would it let through? If none, it has become a reflex. Leonor can recognise her part. She signed the rule the day after the problem, with the reason so fresh that writing it down seemed unnecessary. Two years later, the person charged with defending it could only repeat it, and got the name for being inflexible in place of the one who signed.

# quebre
## The tool that suggests a place knows neighbours, not owners
There is real research on moving methods to the right class, and part of it is Brazilian. The shared idea: a function belongs with whatever it talks to most.

Vitor Sales, in a dissertation at UFMG, compared the set of things a method depends on with the sets of the methods in each candidate class. On systems from a public collection, average precision was 60% and recall 81%, better than the well-known tool of the time [@sales2014]. Christian Couto, in a dissertation at UFLA, preferred to move whatever improves a set of quality metrics. He moved methods at random in 13 systems and checked whether the tool sent them back: 84% returned, against 30% and 29% for two earlier tools [@couto2018].

Notice what that test assumes: that the *original* place was the right one. It is a reasonable choice for measuring, and it is not a truth about design. Couto himself included an evaluation with experts on two company systems, and there the count is of another kind: eight recommendations rated positively [@couto2018].

The program rebuilds the central idea in miniature. It measures the similarity between sets, the size of what they share divided by the size of the total, for two versions of the fine.

```python rodar
uses = {
    "read_delay": {"delays", "open_database"},
    "save_delay": {"delays", "open_database"},
    "price_per_day": {"price_table"},
    "discount": {"price_table", "members"},
}
modules = {
    "storage": ["read_delay", "save_delay"],
    "rules": ["price_per_day", "discount"],
}
to_place = {
    "hidden_fine": {"delays", "open_database"},
    "fine": {"price_table"},
}


def similarity(a, b):
    return len(a & b) / len(a | b)


for name, deps in to_place.items():
    for module, functions in modules.items():
        marks = [similarity(deps, uses[f]) for f in functions]
        average = sum(marks) / len(marks)
        print(f"{name} in {module}: {average:.2f}")
```

`fine` goes to the rules, as we wanted. `hidden_fine` gets full marks in *storage*. The tool did not get its sums wrong. The function reads delays and opens the database, exactly like its neighbours. The number 2 written inside it is not a dependency, so nobody sees it.

Nikolaos Tsantalis and Alexander Chatzigeorgiou, authors of one of the most cited tools in the field, call their method semi-automatic: the final decision belongs to the designer, on conceptual grounds [@tsantalis2009]. **Use the score to find candidates. Ask about the owner before you move.**

## Rules inside data access: what was measured
Maurício Aniche and colleagues interviewed and surveyed 53 people who program for the web and drew from them six signs of poor design. One of them is our case: the *brain repository*, a data access class with complicated logic. In 100 projects, 85 of the 1,185 repository classes had the sign, about 7% [@aniche2017, p. 18].

Classes with that sign changed more. The odds ratio was 5.08 against clean classes. Now for the caution: they are also bigger, and big classes change more anyway. Comparing only large classes, the ratio falls to 2.79 for changes. For defects, the difference is no longer statistically significant [@aniche2017, p. 20-21].

| Sign | Changes, all | Changes, large only | Defects, large only |
|---|---|---|---|
| repository with complicated logic | 5.08 | 2.79 | 2.03, not significant |
| service that queries the database directly | 3.74 | 2.89 | 2.53 |

The second sign is the opposite mistake: the *rule* that talks to the database. It is the only one that kept a link with defects among large classes. And 69% of the signs were never removed during the history observed [@aniche2017, p. 23].

The study shows association, in open projects built on a single Java platform. It does not prove that moving the logic would reduce the changes. A rule that is changed a lot may attract code to where it already is.

## Moving breaks things too
If moving were free, the question "where?" would matter little. Massimiliano Di Penta, Gabriele Bavota and Fiorella Zampetti looked at 103 systems and compared changes with and without refactoring. They counted in which of them a line that was touched needed a fix later [@dipenta2020].

| What the change did | Odds ratio of needing a fix |
|---|---|
| move and inline a method | 1.65 |
| extract and move a method | 1.52 |
| move a method | 1.15 |
| move a class | 0.37 |
| change the package | 0.33 |

This reading is the lesson's, not the authors': moving a whole file changes the *address*; moving a piece changes the *content* of two places. The first is usually done by a tool. The second asks someone to understand what the piece was using around it. The table is the one on p. 7 of the article [@dipenta2020, p. 7], and it measures association: people who mix a change and a refactoring in the same commit appear there too.

The history suffers along with it. In a survey of 42 professionals, Felix Grund and colleagues found a wide gap between what history tools show and what people need in order to understand how a method reached its current state [@grund2021]. Someone asking "why does this line exist?" may stop at the day it changed address.

So why do teams move code? Danilo Silva, Tsantalis and Marco Tulio Valente asked people who had recently moved some. The most cited reason for moving a method was to take it to a more suitable class: 8 answers. Allowing reuse and cutting dependencies had 3 each [@silva2016, p. 7]. These are few cases. The general finding of the study is firmer: people refactor mostly because a requirement changed, and much less because the code smells [@silva2016, p. 1].

Hence the advice in "To remember": wait for the next change in that stretch of code. It pays for the reading, the tests and the review. Move in a separate commit, with the behaviour unchanged, and change the rule in the next one. [aula:passos] shows how.

## The name checker helps less than it promises
If the name lies, a program could warn you. The simplest one looks for functions that promise to read and do a sum.

```python rodar
import ast

source = """
def read_delay(item):
    return delays[item]
def read_delay_plus(item):
    return delays[item] * 2
def read_delay_in_hours(item):
    return delays[item] * 24
def read_balance(person):
    return apply_fine(balances[person])
"""

for function in ast.parse(source).body:
    promises_read = function.name.startswith("read_")
    sums = [n for n in ast.walk(function) if isinstance(n, ast.BinOp)]
    if promises_read:
        print(
            function.name,
            "| check" if sums else "| nothing to say",
        )
```

It found `read_delay_plus`. It also accused `read_delay_in_hours`, which converts a unit and says so in its name. And it let `read_balance` through, which applies the fine by *calling* another function. One false alarm and one miss in four functions.

Machine learning tools go further and hit the same wall. Kisub Kim and colleagues put together a set of names changed during code reviews, with the conversation that justified each change. Existing techniques did worse on that set than in the usual tests, both at detecting and at suggesting [@kim2023]. The reason a name is wrong usually lives in the team's heads, and not in the body of the function.

## Now a program is searching too
A coding agent searches the way a newcomer does: by the name of the file. This was tested on purpose. Hanyu Li and colleagues took real repair tasks and altered the repositories without changing their behaviour: they hid dependencies behind shortcuts, renamed the file that mattered and put similar copies nearby, and moved values into external files [@li2026, p. 4].

All eight models got worse. The relative fall in the rate of solved tasks ranged from 16% to 53%, and the average number of files opened rose from 4.8 to 13.2 [@li2026, p. 5]. Each alteration alone already lowered the success rate. The text has not yet been peer reviewed, and the alterations are artificial and, together, harsher than ordinary mess.

Another study, also a preprint, swapped only the identifiers. With misleading names, the models' answers leaned towards the meaning suggested by the name, against what the code did [@shen2026]. It is the story of the payment screen, with a different reader.

And distance weighs. In a study on locating where to make a fix, every method got worse as the number of steps grew between the function mentioned in the report and the function that had to change [@chen2025, p. 8703]. Code in which the symptom and the cause live close together is kinder to both readers.

The practical conclusion is modest. The reader's criterion became *more* important, because there are more readers, and they open more files a day. The owner's criterion did not change: the agent does not answer for the rule.

## One folder per layer or one folder per subject
The places in this lesson, storage, rules and screen, can become three folders. In a small program, that works. Fowler recommends stopping when one of them grows: the top-level split becomes one by subject, and the layers go inside each [@fowler2015]. Vlad Khononov suggests the same first step for modernising an old system: align folders and packages with the business subjects before separating anything into services [@khononov2021, p. 205]. He reminds you to bring along the procedures stored in the database, which nobody sees when looking at the folders.

The reader's criterion shows why. A person searching thinks "fine", and not "rules layer". A folder `fines/` with three files settles the search in one step. Three folders with forty files each take three. [aula:modular] continues from here.

# agora
## Exercises, from warm-up to qualifying level
::: exercicio 1. Three places, five tasks
Say where each task lives and which of the four questions decided: (a) show the delay in red; (b) do not lend to anyone who owes more than 20 pounds; (c) store the date with a time zone; (d) work out the total lent in the year; (e) warn that the "name" field is empty.
:::

::: solucao
(a) Screen, question 1: the colour exists only there. But "what counts as late" is a rule. (b) Rules, questions 1 and 3. (c) Storage, question 2, with a caveat: choosing *which* time zone applies to the deadline is a rule. (d) The definition stays in the rules and the adding up runs in the database, question 4. (e) Screen to help and service to guarantee, question 2. Four of the five split into two parts, and noticing that is worth more than getting the name of the drawer right.
:::

::: exercicio 2. The order of someone searching
A rule may be in `a.py` (chance 0.5; 300 lines), `b.py` (0.3; 60 lines) or `c.py` (0.2; 50 lines). Find the best order and the average cost. Then say how much is gained by splitting `a.py` into two files of 150 lines, with chances 0.4 and 0.1.
:::

::: solucao
Ratios per thousand lines: $a = 1.67$; $b = 5$; $c = 4$. Order: b, c, a. Cost: $0.3 \times 60 + 0.2 \times 110 + 0.5 \times 410 = 18 + 22 + 205 = 245$.

With the split, the ratios are $a_1 = 2.67$ and $a_2 = 0.67$. Order: b, c, a1, a2. Cost: $18 + 22 + 0.4 \times 260 + 0.1 \times 410 = 18 + 22 + 104 + 41 = 185$. That saves 60 lines per search. It exists only because the split separated the likely from the unlikely: with 0.25 in each half, it would be $40 + 65 + 102.5 = 207.5$.
:::

::: exercicio 3. Which steps survive repetition?
Classify: (a) convert to lower case; (b) add 3 hours of time zone; (c) take off 10%; (d) pad with zeros on the left up to 8 places; (e) `items.append(x)`; (f) add a person to a set.
:::

::: solucao
Idempotent: (a) for ordinary English text; (d), because the second time there are already 8 places; (f), because the set keeps no repeats. Not idempotent: (b), (c) and (e). The pair (e) and (f) shows that the data structure you choose can make repetition harmless. It is the same idea used for receiving repeated messages.
:::

::: exercicio 4. Capping and adding
The fine per tool is capped at 30. Someone wants to replace "sum of the capped fines" with "sum of the fines, capped at 30", because the query gets shorter. Show when the two give the same result and who decides.
:::

::: solucao
With $f(x) = \min(x, 30)$ and fines that are never negative, $f(x+y) \le f(x) + f(y)$. They are equal when the sum does not exceed 30, or when at most one fine is other than zero. An example where it fails: 20 and 20 give 40 one way and 30 the other. The swap favours people who owe on more than one tool. That is a decision for whoever answers for the charges, and not for whoever writes the query.
:::

::: exercicio 5. Prove the limit on rounding
Show that the sum of $n$ amounts, each rounded to the penny, differs from the exact sum by at most $n \times 0.005$, and that the limit can be reached.
:::

::: solucao
Let $r(x) = x + e$, with $\lvert e \rvert \le 0.005$. The difference is $\lvert \sum e_i \rvert \le \sum \lvert e_i \rvert \le 0.005\,n$, by the triangle inequality. With $n$ amounts of 0.335 and half a penny always going up, each error is $+0.005$ and the errors add up to $0.005\,n$. Rounding the half to the nearest even number does not change the limit. It stops all the errors having the same sign when the amounts vary.
:::

## Qualifying exercise
::: exercicio 6. The rule that lives in three systems
A fictional cooperative works out interest on late payments in three places: a procedure in the database, used by the nightly close over 4 million rows; a function in the service, used by the app; a formula in the treasury's spreadsheet. They differ by pence. The treasury decides the rate. The database runs above 80% of its processing during the day and is free at night. The service belongs to another team. Propose where the rule lives, where it runs and the order of the change. Say what you would need to measure first.
:::

::: solucao
**One defensible answer.** The definition (rate, days, rounding) goes in a rules module with the treasury as owner and with test cases written by them. It runs in two places: in the service during the day, because there are few rows per request and the database has no slack; in the database at night, because there are 4 million rows and there is slack. Both executions pass the same test cases. The spreadsheet stops calculating and starts reading the result.

**Another, also defensible.** A single execution in the database, through a function the service calls. It removes the second version. It requires proof that the daytime load fits in a database already above 80%, and it accepts that the service team depends on the database team for every change.

**Order.** First, find out whether the pence come from rounding, from counting days or from the rate. Second, ask the treasury to choose *the* rule, in writing. Third, write the cases. Only then move, one execution at a time, comparing the new with the old in parallel.

**Marking criteria (10 points).** Separates where it is written from where it runs (3). Treats the difference in pence as a decision about the rule, and not as a fault to hide (2). Uses the database's slack at both times of day (2). Names the owner and how they validate it (1). Brings a plan with comparison and a way back (1). Says what would change the choice (1). Points are lost by anyone who solves everything with "an interest service" without stating the cost of the crossing for 4 million rows.
:::

## A research plan that fits in a month
**Question.** In your team, does the place of a rule affect the time to find it more than its name does?

**Method.** Choose 12 rules in the system. Ask 8 people who did not write them to locate each one from a business sentence, and record the files opened and the time. Beforehand, ask each person for the three places where they would look. That gives the $p_i$ of the model.

**Analysis.** Compare the number of files opened with the position of the real place in the list of guesses and with the presence of the business word in the name. Use a model with person and rule effects, because the measurements repeat.

**Threats.** People who know the system find things faster. The sentence may give away the word in the name, so write it with someone who has not seen the code. These are 96 observations in groups: the study finds large effects and misses small ones.

# lembrar
## What is firm and what is a bet
**Firm.** People give different names to the same things, as measured in more than one study [@furnas1987; @feitelson2022, p. 6]. Steps that are not idempotent do damage when repeated: that is logic. A check made only in the client can be bypassed [@cwe602].

**Likely.** Rules mixed into data access go together with more changes, even among large classes [@aniche2017, p. 20-21]. The cause was not isolated.

**A bet.** That moving code to the "right place" pays back what it cost. We did not find in this search an experiment that measured it with working teams.

## Where researchers still disagree
::: debate Group by what the code uses or by what people decide
Tools that move methods look at dependencies, because dependencies are in the code and can be measured. Fowler and Khononov start from the subject and from who decides, which are not in the code. In this lesson's reading the two usually coincide, since the function of whoever decides about fines uses the price table. When they diverge, the dependency shows the cost *today*, and the owner points to the cost of the *next change*. If the rule hardly changes, follow the dependency. If it changes every month, stay with the owner.
:::

::: aberto Three questions without an answer
- **Does the place change the work of agents?** The studies cited make the repository worse on purpose and measure the fall. The opposite is missing: improving names and places in real repositories and measuring whether success goes up. Method: pairs of the same repository before and after a reorganisation, with the same tasks. Threat: the model may have seen the repository in training.
- **Can the owner's criterion be measured?** The request for change is in conversations and tickets, and not in the code. Kim and colleagues showed the value of linking a change of name to the review that prompted it. The same could be done with changes of place.
- **When does moving pay?** The model in this lesson adds up searches and changes. Nobody has supplied the numbers for an ordinary team. Three months of recording the searches that failed would already give a first estimate.
:::

## What would make this lesson change its advice
If searches by meaning, rather than by word, start finding the right code almost every time, the reader's criterion loses weight, and the owner's is left alone. In 2025, with 1,945 responses and records from more than a hundred thousand users, code search at Google was still as frequent as before the assistants arrived [@stolee2025]. Searching did not disappear there.

## A one-page guide
1. State the rule in one business sentence. Write down who can change it.
2. Ask two people where they would look. If the answers agree, start with that place.
3. Separate **reading**, **deciding** and **showing**. If the function does two, split it.
4. Is the step idempotent? If not, it has a single place, a name that warns and, if it crosses modules, a type of its own.
5. Are you about to change the order of rounding, capping and adding? That is a change of rule. Call the owner.
6. Does it need to run close to the data? Move the execution, measure before and after, and leave the definition with a name and a test.
7. Do reader and owner disagree? The code stays with the owner, and the reader gets a sign.
8. Is it in the wrong place and nobody touches it? Improve the name and wait for the next change.
