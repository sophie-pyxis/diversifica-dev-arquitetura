# ideia
## A layer is a rule about who may need whom
Drawing three stacked boxes creates no layer at all. What creates one is a prohibition that somebody can check. To speak of it precisely, treat the program as a graph: each module is a point, and there is an arrow from $a$ to $b$ when $a$ uses $b$.

::: definicao Layered program
A **division into layers** is a function $h$ that gives each module a number from 1 (the top) to $L$ (the bottom), together with a rule about the arrows. For an arrow from $a$ to $b$:

- if $h(b) < h(a)$, the arrow **goes up**, and the rule forbids it;
- if $h(b) - h(a) \ge 2$, the arrow **skips**. The *strict* version forbids this; the *open* version accepts it;
- if $h(a) = h(b)$, the arrow stays inside the layer, and the rule says nothing.
:::

With this definition, you can measure. Thakare and Kiwelekar count the arrows that go up and those that skip, and divide by the total number of arrows. They argue for counting *arrows* rather than guilty modules, because the relation is what has to be mended [@thakare2021, p. 5-9]. In three Java libraries, with the layers recovered from the code by a tool, they found two very different portraits: JCommon had three arrows that skipped and none that went up; JFreeChart had 51 that skipped and none that went up [@thakare2021, p. 16-19]. By the open criterion, both are in order. By the strict one, the second is not. Anyone who says "our system is layered" without saying *which of the two rules* applies has not yet said what could be broken.

## Three authors, three answers to "what goes at the bottom?"
The word is old, and each author put the same stack to work on a different question.

**Dijkstra, 1968: at the bottom goes what those above may forget.** The Eindhoven operating system had levels numbered from zero. Level 0 shared out the processor; above it, the number of processors no longer mattered. Level 1 looked after the drum memory; above it, only segments of information existed, and the physical page had dropped out of sight. Level 2 gave each process the impression of having its own console [@dijkstra1968]. Each step takes one worry away. The gain Dijkstra values most is in *verifying*: level 0 was tested in full before level 1 existed, and so the number of relevant situations stayed small enough to try them all. He states that, without the separation between the first two levels, that number would have exploded.

**Parnas, 1979: at the bottom goes what can be delivered on its own.** He replaces the picture with a relation: $A$ *uses* $B$ if $A$ needs a correct $B$ to do what it promises. Using is not the same as calling. A program whose only duty is to notify another calls it without using it: it has done its part even if the one notified fails. And a program depends on the interrupt handler without ever calling it [@parnas1979, p. 268]. If the relation has no circles, the levels follow from it, and each level together with everything below forms a subset that works. He warns that level and module are distinct things: parts of the same module may live on different levels. And he goes further: for someone who does not care about subsets, the choice of hierarchy makes almost no difference [@parnas1979, p. 275].

**The OSI standard, 1994: at the bottom goes whatever has a narrow boundary.** The reference model for networks lists principles for deciding where to cut. Do not create so many layers that integrating them becomes the problem. Cut where the description of the service is small and the interactions are few. Separate functions that are manifestly different in process or in technology [@x200, clause 6.2]. The standard itself admits, in a note, that it may be difficult to prove that one division is the best.

The stack of today's applications, screen, rule and data, comes from that third criterion: they are three different technologies. Fowler defends it for a more modest reason than the one usually quoted: it *reduces what you need to hold in your head* at any moment. Swapping the database or helping the tests are bonuses; he would divide this way even without them [@fowler2015]. Evans adds what has to be protected: the code that expresses the domain goes into a single layer, with no dependency on screen or infrastructure [@evans2015].

| Who | What the stack organises | How to know it is right |
|---|---|---|
| Dijkstra | abstractions of resources | a level can be tested assuming only those below |
| Parnas | who needs whom to be correct | each level, with those below, is a useful product |
| OSI standard | services between neighbours | the description of the boundary is short |
| Fowler | kinds of work | you change one part while thinking only of it |

The difference shows when you ask where to put a function that formats dates. By kind of work, it belongs "to the screen". By the uses relation, it uses nobody and many use it: it is level 0. Both answers are legitimate, and a project that mixes the criteria without noticing ends up with a `common` folder that nobody can place. The "Break it on purpose" part shows the damage it does.

## What the word does not mean
**A layer is not a machine.** All three can run on one laptop, or the screen can sit in a browser and the rule on a server. Fowler separates the two terms: a layer is logical, a *tier* is physical [@fowler2015]. Crossing a machine changes the physics of the call, and [aula:chamardireto] deals with that.

**A layer is not a team.** Splitting teams by layer seems natural, because it gathers people who use the same tools. Fowler calls it an antipattern: almost every delivery needs all three parts, and the boundary between teams starts charging a toll on each one [@fowler2015].

**A layer is not the contract between the parts.** The stack says *who* may ask. What guarantees that a swap at the bottom goes unnoticed is the *promise* made at the boundary, and that is the subject of [aula:ocultar] and [aula:hexagonal]. The defect in this lesson's "Break it on purpose" part had every arrow pointing down and broke all the same.

# imagine
The post office gets the essential right: the bicycle is news only for delivery because the counter never promised a van. The promise was "it arrives by Friday". If the notice on the counter said "we deliver items of up to 200 kilos", the swap would reach the street on the same day.

It misleads on one point. At the post office, the parcel passes through the three teams in a queue, and each finishes before the next begins. In code, the layer above *waits* for the answer from below. Slow delivery does not delay only the parcel: it holds up the counter with the customer standing there.

And it hides the cost of existing. A post office with seven departments stamping the same letter would be a joke. In code, seven functions that only pass the call along look like organisation.

# preveja
## The right guess with an incomplete contract
If you answered 16, you were right, and you may leave with too much certainty: "I changed the unit and nothing changed above". That held because 3,000 grams make exactly 3 kilos. The sentence "answers in kilos" does not say what to do with 3,001 grams, and two competent people would complete that sentence in opposite ways.

```python rodar
def postage(kilos):
    return 10 + 2 * kilos


def round_down(grams):
    return grams // 1000


def round_up(grams):
    return -(-grams // 1000)


def disagree(limit):
    return sum(postage(round_down(g)) != postage(round_up(g)) for g in range(1, limit + 1))


for g in [3000, 3001, 3999]:
    print(g, "g:", postage(round_down(g)), "or", postage(round_up(g)))
print("from 1 to 12000 g, different prices:", disagree(12000))
```

For 11,988 of the 12,000 possible weights, the choice of rounding changes the price. Both versions respect the layer, have the same name and return the same type of value. No arrow checker tells them apart. What was missing was to write, at the boundary, "whole kilos, rounded up", and to decide who owns that sentence. Rounding a weight in order to charge for it is a business rule: if the data layer rounds on its own account, a piece of the rule has moved down without anyone seeing.

## Three predictions the data contradicts
**"People who know the rule do not break it."** In Monteiro's thesis, developers of three systems explained why certain violations existed. There were 137 answers, sorted into five reasons, and an answer could fall under more than one. The most cited was the ease of doing it that way, with 68 mentions; not knowing the rule had 25, and lack of time, 23 [@monteiro2014, p. 67]. Informing the team helps, but it does not address the most cited cause: the forbidden path was the shortest.

**"Violations are spread over the whole system."** In four open projects, the ten classes with the most violations accounted, on average, for 40% to 66% of the total, and they were nearly always the same ones over time [@monteiro2014, p. 41]. In one of them, the worst was a screen class that had already been worrying the team five years before the period studied.

**"Every alarm is a defect."** In the three systems where Monteiro examined relevance, more than half of the violations detected were accepted exceptions or alarms that nobody dealt with [@monteiro2014, p. 64]. Test and logging classes, for instance, did need special access. A layer rule written without its legitimate exceptions teaches the team to ignore the alarm.

These are few systems, all in Java, and some of the answers come from interviews. Read the numbers as a portrait of those projects, and the direction as a good hypothesis to test on yours.

# rodar
## The top folder can follow only one of the two cuts
The lesson's program has a single subject, postage. A real system has several, and each subject needs a screen, a rule and data. The code forms a grid.

```svg alt="A grid of three layers by three subjects; a dashed band covers the data row and a solid band covers the post column" legenda="Each square is a piece of code. The dashed band is a change of database; the solid one is signed-for mail. The project's folders can follow only one of the two directions at a time."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="150" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">quote</text><text x="242" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">post</text><text x="334" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">track</text><text x="94" y="73" font-size="16" text-anchor="end" fill="#a9b7c6">screen</text><rect x="108" y="46" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="200" y="46" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="292" y="46" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="94" y="129" font-size="16" text-anchor="end" fill="#a9b7c6">rule</text><rect x="108" y="102" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="200" y="102" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="292" y="102" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="94" y="185" font-size="16" text-anchor="end" fill="#a9b7c6">data</text><rect x="108" y="158" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="200" y="158" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="292" y="158" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="102" y="152" width="280" height="56" rx="10" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="194" y="38" width="96" height="178" rx="10" fill="none" stroke="#34d399" stroke-width="3"/><text x="200" y="244" font-size="16" text-anchor="middle" fill="#facc15">dashed: the technique changed</text><text x="200" y="268" font-size="16" text-anchor="middle" fill="#34d399">solid: the business changed</text></svg>
```

A *technical* change runs along a row: reading, for every subject, moves to another database. A *business* change runs down a column: signed-for mail appears on the screen, in the rule and in the table of "post". The number of cells touched is the same however you organise. What the organisation decides is how many **folders** those cells occupy, that is, how many places, owners and reviews the change involves.

::: teorema Break-even point between the two cuts
Suppose $L$ layers and $S$ subjects, with $L + S > 2$. A fraction $t$ of the changes is technical and touches one layer in every subject. The rest are business changes and touch every layer of one subject. The cut by layer and the cut by subject touch the same average number of folders when
$$ t^{*} = \frac{L - 1}{L + S - 2} $$
Below $t^{*}$, the cut by subject touches fewer folders. Above it, the cut by layer does.
:::

::: demonstracao
With folders by layer, the technical change touches 1 folder and the business change touches $L$. The average is $C(t) = t + (1 - t)L$. With folders by subject, the technical change touches $S$ and the business one touches 1. The average is $A(t) = tS + (1 - t)$.

Set them equal: $t + L - tL = tS + 1 - t$. Gather the terms in $t$: $L - 1 = t(L + S - 2)$, which gives the value in the statement. When $t = 0$, $C = L$ and $A = 1$, so the cut by subject wins at the start. The difference $C(t) - A(t)$ is a straight line, with slope $2 - L - S < 0$, and so it changes sign only once.
:::

```python rodar
from fractions import Fraction as F


def folders(technical, layers, subjects):
    by_layer = technical * 1 + (1 - technical) * layers
    by_subject = technical * subjects + (1 - technical) * 1
    return by_layer, by_subject


def break_even(layers, subjects):
    return F(layers - 1, layers + subjects - 2)


print("3 layers, 5 subjects")
for t in [F(1, 10), F(1, 3), F(6, 10)]:
    a, b = folders(t, 3, 5)
    print(f"technical {float(t):4.0%}: by layer {float(a):.2f},", f"by subject {float(b):.2f}")
for subjects in [2, 5, 10, 20]:
    print(subjects, "subjects, break-even at", f"{float(break_even(3, subjects)):.1%}")
```

```svg alt="Chart with two straight lines; the cut by layer falls from 3 to 1 and the cut by subject rises from 1 to 5; they cross at 33 per cent, at a height of 2.33" legenda="Read from left to right. With few technical changes, the cut by subject touches fewer folders. After the crossing, the cut by layer wins. It holds for 3 layers and 5 subjects."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M60 40V210H370" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="48" y="215" font-size="16" text-anchor="end" fill="#a9b7c6">1</text><text x="48" y="135" font-size="16" text-anchor="end" fill="#a9b7c6">3</text><text x="48" y="55" font-size="16" text-anchor="end" fill="#a9b7c6">5</text><text x="60" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">0%</text><text x="160" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">33%</text><text x="360" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M60 130L360 210" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5" fill="none"/><path d="M60 210L360 50" stroke="#34d399" stroke-width="3" fill="none"/><path d="M160 157V210" stroke="#94a3b8" stroke-dasharray="3 4" fill="none"/><circle cx="160" cy="157" r="6" fill="#e6edf3"/><text x="72" y="116" font-size="16" text-anchor="start" fill="#facc15">cut by layer</text><text x="270" y="72" font-size="16" text-anchor="end" fill="#34d399">cut by subject</text><text x="210" y="258" font-size="16" text-anchor="middle" fill="#e6edf3">changes that are technical</text><text x="60" y="24" font-size="16" text-anchor="start" fill="#e6edf3">folders touched, on average</text></svg>
```

The last part of the output holds the most interesting consequence. With two subjects, the cut by layer wins when more than two thirds of the changes are technical. With twenty subjects, it wins from as little as 9.5%. That looks like a strong argument for layers, and the reason deserves attention: with twenty subjects, a single technical swap touches twenty folders under the cut by subject, and that is why it is expensive. The model treats the technical swap as something that *forces* a visit to every subject. If reading the database is a shared part, used by all twenty, the swap touches one folder under the cut by subject too, and the balance disappears in its favour. That is the arrangement Fowler suggests when the system grows: modules by subject at the top level, and layers inside each one [@fowler2015]. Whoever cuts by subject has to look after the shared parts; [aula:modular] carries on from there.

## How much code a new column drags along
The model supposes that business changes cross the layers. Qiu, Li and Su measured something close to it in ten open applications with databases: when the schema changes, how much code changes in the same revision? For each elementary change, such as creating a column, the average per project was between 7 and 120 lines [@qiu2013, table 7].

Now look at the median of the same data: between 1 and 9 lines. The distribution has a long tail, in which a few changes drag thousands of lines and most drag almost nothing. In the sample the authors checked by hand, about 22% of the database revisions required no change to the code [@qiu2013, section 3.3]. And 60% to 90% of the changes fell on 20% of the tables.

Two cautions. The study counts *lines*, not layers, and does not say whether the applications had a declared separation. It shows that schema and code move together; it does not show that layers would help, nor that they would hinder. The useful reading is another: the decision to protect can be local. The few tables that are always changing deserve a careful boundary.

## How far a change climbs
There is a second model, for the change that starts at the bottom. Suppose that, at each boundary, the chance of the change *getting through* is $p$, independent of the others. The expected number of layers touched is
$$ E = 1 + p + p^2 + \dots + p^{L-1} = \frac{1 - p^{L}}{1 - p} $$
With three layers and $p = 0.2$, that gives 1.24. With $p = 0.8$, it gives 2.44. With $p = 0.8$ and five layers, it gives 3.36. The sum separates two things that the drawing mixes. What protects you is a small $p$, which comes from a well-chosen contract. Raising $L$ without lowering $p$ only adds places for the change to visit. Independence between boundaries is this lesson's simplification: in real projects, the same haste that pierces one tends to pierce the next.

# linhas
## When stacking is possible
Not every program accepts a numbering. The condition is exact, and knowing it saves argument.

::: teorema Stacking is the same as having no circle [@parnas1979, p. 269]
A finite graph of uses accepts a numbering in which every arrow goes down, with no arrows inside the same level, if and only if it has no circle.
:::

::: demonstracao
**If there is a numbering, there is no circle.** Walk around a circle $a_1 \to a_2 \to \dots \to a_k \to a_1$. Each arrow goes down at least one level. On returning to $a_1$, you would have to be below $a_1$. Contradiction.

**If there is no circle, there is a numbering.** Every path visits different modules, because repeating one would close a circle. As the graph is finite, there is a longest path starting from each module. Define $n(a)$ as the number of arrows on that path. Whoever uses nobody gets 0. If $a$ uses $b$, the longest path from $b$, preceded by the arrow from $a$ to $b$, is a path leaving $a$. So $n(a) \ge n(b) + 1$, and the arrow goes down.
:::

The proof builds Parnas's numbering: level 0 for whoever uses nobody, and each module one step above the highest it uses. Here the numbers grow upwards, the opposite of the definition at the start of the lesson; the order is the same. Notice too what the proof does *not* give. It guarantees some numbering, and not the one with screen, rule and data. A program without circles in which the rule uses the screen can also be stacked, with the screen at the bottom. Absence of a circle is a property of the graph. Having the right layers is a decision about what each level means.

## What to do when two parts need each other
Postage wants to consult the customer registry, to find the discount. The registry wants to consult postage, to show the last amount paid. There is a circle, and neither part works without the other. Parnas's way out is to slice one of them in two, so that one half goes below and the other above, like a sandwich [@parnas1979, p. 269].

```svg alt="On the left, postage and registry use each other; on the right, the registry was split into full and basic, with postage in between and every arrow pointing down" legenda="On the left, neither part can be tested alone. On the right, start at the bottom: each level is tested with what has already been tested."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="90" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">before</text><text x="290" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">after</text><rect x="20" y="60" width="140" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="90.0" y="88.5" font-size="16" text-anchor="middle" fill="#e6edf3">postage</text><rect x="20" y="164" width="140" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="90.0" y="192.5" font-size="16" text-anchor="middle" fill="#e6edf3">registry</text><path d="M66 106V152M114 164V118" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(66 152) rotate(90)"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(114 118) rotate(-90)"/><rect x="212" y="44" width="156" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="290.0" y="72.5" font-size="16" text-anchor="middle" fill="#e6edf3">full registry</text><rect x="212" y="122" width="156" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="290.0" y="150.5" font-size="16" text-anchor="middle" fill="#e6edf3">postage</text><rect x="212" y="200" width="156" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="290.0" y="228.5" font-size="16" text-anchor="middle" fill="#e6edf3">basic registry</text><path d="M290 90V110M290 168V188M368 67H384V223H380" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(290 110) rotate(90)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(290 188) rotate(90)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(380 223) rotate(180)"/><text x="90" y="240" font-size="16" text-anchor="middle" fill="#fb8b8b">a circle</text><text x="290" y="272" font-size="16" text-anchor="middle" fill="#34d399">three levels</text></svg>
```

```python rodar
from graphlib import CycleError, TopologicalSorter


def levels(uses):
    level = {}
    for part in TopologicalSorter(uses).static_order():
        targets = uses.get(part, [])
        level[part] = 1 + max((level[t] for t in targets), default=-1)
    return level


def show(name, uses):
    try:
        print(name, dict(sorted(levels(uses).items())))
    except CycleError as error:
        print(name, "circle:", " uses ".join(reversed(error.args[1])))


show("before:", {"postage": ["registry"], "registry": ["postage"]})
show(
    "after:",
    {
        "full_registry": ["postage", "basic_registry"],
        "postage": ["basic_registry"],
    },
)
```

The technique works because "registry" was the name of two things: keeping the customer's details and assembling her full record. The circle gave the mixture away. When no division suggests itself, there is another way out, which is to invert one of the arrows with a contract; it has a lesson of its own, [aula:inverter].

Parnas also gives a criterion for accepting an arrow from $A$ to $B$. There are four conditions: $A$ becomes simpler by using $B$; $B$ does not become much more complicated by being forbidden to use $A$; there is a useful product with $B$ and without $A$; and there is no useful product with $A$ and without $B$ [@parnas1979, p. 269]. Put the lesson's program through them. The postage rule is useful without the counter, in a report for instance. The counter without postage is no use. The arrow points the right way, and now for a reason rather than out of habit.

## Why testing level by level is enough
Dijkstra said that, without levels, the number of situations to test would explode. A sum lets you see the explosion. Suppose $L$ levels, each with $k$ relevant situations. If the situations combine freely, testing the whole takes $k^L$ cases. If each level can be tested on the assumption that the one below keeps its promise, it takes $k \cdot L$. With four levels of ten situations, 10,000 cases become 40.

The saving has a condition, and it is a strong one: the behaviour of the level above may depend only on what the one below *promises*, and never on how it got there. If the screen behaves differently when the answer came from a stored copy, the pair "screen and copy" becomes a case to test again. Each leak brings back a multiplication. That is a more precise reason to avoid leaks than "it looks ugly". The model is this lesson's; Dijkstra gives the argument in words and reports that, in the implementation, the tests found only trivial coding errors, about one per 500 instructions [@dijkstra1968].

## What goes up without being an arrow
Three things travel upwards even in a correct stack.

**The answer.** The value returned always goes up. It has to speak the language of whoever asked, and that is where the lesson's defect came in.

**The error.** If the parcel does not exist, the lesson's read raises `KeyError`, a dictionary's word. A read in SQLite would return `None`, and another, over a network, a connection failure. If the screen handles `KeyError`, it knows about the dictionary. The data layer has to translate the absence into a term of the rule, such as `UnknownParcel`, and let through untranslated only what nobody there knows how to handle. The error is part of the promise as much as the answer is.

**The notice.** Sometimes the bottom has to report that something happened: the lorry has left. If `data` imports `screen` to notify it, the arrow goes up. If `screen` hands over a function and `data` calls it without knowing whose it is, the arrow does not exist. Here Parnas's distinction between using and calling works in your favour: `data` calls the function and does not *use* the screen, because it does its job even if the function does nothing [@parnas1979, p. 268]. If `data` depends on what the function returns, it has started to use it, and the circle is back, now invisible to anyone who reads only `import`. The domain event, in [aula:eventodominio], is the organised version of this idea.

## Why checking only the direct arrows misleads
The lesson's challenge checks who imports whom. One case is missing: the arrow that goes up *by an outside route*. The `common` folder below belongs to no layer, and so it escapes the direct rule.

```python rodar
import ast

ORDER = ["screen", "rule", "data"]
SOURCES = {
    "screen.counter": "import rule.postage\nimport data.parcel",
    "rule.postage": "import data.parcel\nimport common.text",
    "data.parcel": "import common.dates",
    "common.text": "",
    "common.dates": "import rule.postage",
}


def imports(source):
    return [
        a.name
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Import)
        for a in node.names
    ]


GRAPH = {m: imports(s) for m, s in SOURCES.items()}


def height(module):
    layer = module.split(".")[0]
    return ORDER.index(layer) if layer in ORDER else None


def reach(module, seen):
    for target in GRAPH[module]:
        if target not in seen:
            seen.add(target)
            reach(target, seen)
    return seen


def examine(name, neighbours):
    for who in GRAPH:
        for target in sorted(neighbours(who)):
            start, end = height(who), height(target)
            if None not in (start, end) and end < start:
                print(f"{name}: {who} goes up to {target}")
            elif None not in (start, end) and end - start > 1:
                print(f"{name}: {who} skips to {target}")


examine("direct", lambda m: GRAPH[m])
examine("with detours", lambda m: reach(m, set()))
```

In the direct examination, only the counter's skip appears. In the examination with detours, the serious problem emerges: `data.parcel` reaches `rule.postage` by way of `common.dates`. The data depends on the rule, and the rule depends on the data. It is a three-step circle that no file, read alone, reveals.

The second examination is also what a real tool does. Import Linter, for Python, lists the layers from top to bottom and refuses the import that goes up, *including the indirect one* [@importlinter]. It allows the top to import any of those below: it checks the open version. Anyone who wants the strict one needs another rule. The configuration below, for reading only, was not run here:

```toml
[tool.importlinter]
root_packages = ["screen", "rule", "data"]

[[tool.importlinter.contracts]]
name = "Post office layers"
type = "layers"
layers = ["screen", "rule", "data"]
```

In Java, ArchUnit writes the same idea as a test, saying which layers may be accessed by which [@archunit]. It also solves a practical problem: an old system may have hundreds of violations on the day the rule is born. The tool *freezes* the existing ones in a file and from then on complains only about new ones. The debt stops growing while the team decides what to pay, which is the subject of [aula:divida].

**The limit of this examination.** It reads `import`. It does not see the query written as text, the column name that crossed as a position in a list, nor two parts that agree with each other through a file. In this lesson's defect, every arrow was correct. Checking layers is necessary for the rule to hold, and it is not sufficient for the change to stop.

# quebre
## A layer that hides too much charges you in time
The lesson's defect is the leak: the data showed too much. The opposite defect is as common. The layer hides a piece of information that the one above needed to work well.

The classic example is the list built item by item. The data layer offers `city(code)`, an honest and well-named question. The screen wants fifty parcels with the city of each.

```python rodar
import sqlite3

database = sqlite3.connect(":memory:")
database.executescript("""
create table parcel (code text primary key, kilos integer);
create table route (code text primary key, city text);
""")
for i in range(50):
    database.execute("insert into parcel values (?, ?)", (f"P{i}", i % 7))
    database.execute("insert into route values (?, ?)", (f"P{i}", "Leeds"))
seen = []
database.set_trace_callback(seen.append)


def city(code):
    return database.execute("select city from route where code = ?", (code,)).fetchone()[0]


def list_one_by_one():
    parcels = database.execute("select * from parcel").fetchall()
    return [(c, k, city(c)) for c, k in parcels]


def list_all_at_once():
    return database.execute("""select code, kilos, city
        from parcel join route using (code)""").fetchall()


def count(listing):
    seen.clear()
    return sorted(listing()), len(seen)


a, na = count(list_one_by_one)
b, nb = count(list_all_at_once)
print("same answer:", a == b, "| queries:", na, "and", nb)
```

The two lists are equal, and one costs 51 trips to the database. Nobody wrote wrong code: whoever made the screen does not *see* that `city` is a query, because the layer exists so that they do not. In 12 Rails applications, Yang and colleagues found this case in 15 problematic actions and in 9 performance reports [@yang2018, p. 7]. They fixed 64 problems of various kinds, most with fewer than five lines, and the median speed-up was twofold. Chen's thesis, on the same sort of layer, reports an average improvement of 34% from resolving the bad patterns that its analysis of the code detected, and of 17% from removing repeated access [@chen2016].

The repair is not to abolish the layer. It is to change the question: `parcels_with_city()` says what the screen needs and leaves the join to whoever knows how to do it. The boundary is still there, with a service the size of its use.

## The criticism that came from networks
The people who built the internet know layers better than anyone, and they left the harshest criticism of them.

Clark and Tennenhouse separate two things that used to go together: the layer as a way of *describing* a protocol and the layer as a way of *executing* it. Nothing obliges the second to copy the first [@clark1990, p. 200]. They measured it. On a machine of the time, copying the data ran at 130 megabits per second, and verifying the checksum, at 115. Done one after the other, as the layers suggest, the two steps gave about 60. Done in a single loop, 90 [@clark1990, p. 202]. The reason is physical: each pass fetches the same data from memory all over again.

RFC 3439 has a section called "layering considered harmful". Its arguments: one layer may repeat another's work, such as error recovery; it may need a piece of information that lives two layers down; and each extra level tends to make operation more expensive [@rfc3439, section 3]. The text is informational, not a standard, and it speaks of large networks.

Saltzer, Reed and Clark explain why the repetition happens. Certain guarantees are complete only at the end point, with the knowledge of whoever uses them. Providing them lower down helps performance and does not remove the need to provide them above [@saltzer1984]. At the post office: delivery may check every mailbag, and still only the addressee knows whether the right letter arrived.

This reaches your application at one concrete point. The rule "this e-mail is unique", checked in the middle layer, does not hold when two requests arrive together; it also needs the database's index. [aula:hexagonal] shows the numbers.

::: debate Do layers help or hinder?
Dijkstra and the OSI standard speak of *understanding and verifying*. Clark and the RFC speak of *executing and operating*. The two positions live together, because they answer different questions. Clark and Tennenhouse say so outright: the criticism does not make the layer unsuitable for design; its main role is to isolate meanings [@clark1990, p. 207]. The mistake is to take an advantage in reading as if it were an obligation in execution.
:::

## The tax that multiplies
Lampson did the sum for interfaces in general: with six levels, each costing 50% more than is reasonable, the service at the top misses by more than ten times [@lampson1983]. Indeed, $1.5^6 \approx 11.4$. No level looks guilty, and that is why the problem takes so long to find.

The tax is also paid in reading. A layer that only passes the call along adds a file to every change and does not reduce the chance $p$ of its getting through. The test is direct: delete the layer on a branch of the project and see what got worse. If the answer is "nothing", it was a corridor.

## The layer that exists because two teams don't talk
The corridor test assumes that deleting a layer is a matter of code. Some are there for another reason, which no diagram shows. The scene is composite and fictional, and the numbers are made up.

At an airport, the flights system belongs to Anselmo's team, and the baggage system to Yasmin's. Between them is a layer called `bridge`, with two people, Ulisses and Cida. It receives 38 fields for each flight and passes them to baggage. Now a large flight needs two belts. The change waits in three queues, one per team, and has already taken eleven weeks.

Cecília, the architect, runs this lesson's test: she deletes the layer on a branch. For 31 fields, nothing gets worse. The other seven hide rules. One of them holds back any gate change for 20 minutes.

"Whose rule is this?", she asks. Ulisses laughs: "it belongs to the bank holiday".

### The bank holiday six years ago
A gate change sent 140 bags to the wrong belt. In the report, each team blamed the other. The manager of the day grew tired of the quarrel and created a group in the middle, so that the two needn't speak. It worked: the quarrel ended. So did the conversation.

Today everyone has a reason to keep the box. Anselmo gets no complaints from baggage, because they go to Ulisses. Yasmin doesn't depend on the word of Anselmo, whom she stopped trusting. Ulisses and Cida do difficult work, and do it well, and the layer is their job. Nobody is lying when they say "it keeps us safe". What goes unsaid is safe from what.

### What gets measured when the conversation is missing
Bilal Gokpinar, Wallace Hopp and Seyed Iravani compared, at a large car maker, the links between parts of the car with the conversations between teams. Where parts depended on each other and people talked less than that called for, there were more warranty repairs [@gokpinar2010]. The `bridge` has that shape: a strong dependency and no conversation.

The result is no order to mirror the organisation chart in the code. Lyra Colfer and Carliss Baldwin reviewed 142 studies and found the match between ties and dependencies common in firms, and not universal. In open projects, most of them software, the idea didn't hold up [@colfer2016]. We read both abstracts. They allow us to say that separate teams **can** settle a boundary with a good contract. They don't allow us to say that a third team replaces the agreement.

| Path | Gains | Loses |
|---|---|---|
| Keep the `bridge` | nobody has to sit down with anybody | eleven weeks per change, and seven rules with no owner |
| Delete it now | two fewer queues | the seven rules, and the quarrel returns with the first error |
| Connect the 31 fields directly, by contract, and hand each rule back to one of the teams | changes in two queues, rules with owners | five weeks, tense conversations, and Ulisses and Cida's place |

Cecília recommends the third and almost gets the order wrong. She was going to present the design at the general meeting. Yasmin stops her over coffee: "does Cida know you deleted her work in a test?". She didn't. Cecília goes to talk to the two of them first, with the manager present, because only he can say where they will work afterwards.

Four rules go to baggage and three to flights. The 20-minute one takes work: Anselmo calls it absurd, and Yasmin tells him about the 140 bags, which he had never heard about **from her**. It ends up at 8 minutes, with a notice to both teams. Ulisses writes the contract, under his name, and runs the fortnightly conversations for three months. Then he joins the flights team. Cida chooses baggage.

The cost shows up soon. Complaints that used to stop at Ulisses now ring Anselmo's on-call phone. The first two conversations end without agreement. And the sentence "it was your fault" comes back, in April. This time there is a place to answer it.

::: exercicio Open the conversation the layer was avoiding
You are going to bring together two teams that spent years speaking through a third. Write the opening, in up to six sentences, without deciding who was wrong in the past.
:::
::: solucao
One version: "Thank you for coming. A belt change takes eleven weeks today, and much of that is waiting between us. We have seven rules in the middle of the path, and no team answers for them. Today we want to leave with an owner for two, starting with the 20-minute wait. It was born on a bad day, and I would like to hear from each team what it prevents, and not whose fault it was. Ulisses, could you tell us how it works?"

**Marking, from 0 to 5.** States today's cost with a number that belongs to both (1). Proposes a small result for the day (1). Asks what the rule protects before removing it (1). Acknowledges that something happened, without judging it (1). Gives a voice to whoever kept the middle (1). If that person's future hasn't been discussed with them yet, the meeting is too early.
:::

**One step up.** A principal asks of every layer: "which conversation does it replace?". Sometimes the answer is good, and the layer stays. A director does the sum nobody has done: two salaries for six years so as not to close a quarrel from one bank holiday. Whoever put a box in the middle solved the board's discomfort. The problem of the bags was left to those who came later.

## Layers rot, and this has been measured
The division drawn at the beginning drifts away from the one in the code. The name in the literature is erosion. Li and colleagues gathered 73 studies and found technical and non-technical causes: architecture violation appears as a reason in 18 of them, and loss of knowledge, in 11 [@li2022, section 5]. The conclusion asks for non-technical causes to receive the same attention.

Repair costs money. In one of Monteiro's systems, the team took 183 hours to undo the accesses that mixed model, action and data [@monteiro2014, p. 66]. Part of the repair also comes undone: in three of the four open projects, 11% to 23% of the corrected violations reappeared in later versions. In the fourth it was 94%, because one large change was rolled back [@monteiro2014, p. 43].

Two theses from UFMG, a Brazilian federal university, tackle different parts of that cost. Terra suggested the repair along with the alarm, and the suggestions were right for 31 of 41 violations in one system and for 632 of 787 in another, according to the architect [@terra2013]. Maffort looked for violations *without* asking for a full specification, from the habits of the code itself. Precision was between 51.2% and 62.7% in the four systems of the main evaluation [@maffort2014]. The comparison suggests that writing the rule is worth the work: without it, the machine guesses, and is wrong nearly half the time.

## Crossing the boundary goes along with defects
Kouroshfar and colleagues tested, in seven projects, whether it matters *where* the files that change together fall. The answer was yes: changes that cross modules are associated with more defects than internal changes. In the one case with an architecture confirmed by the system's own authors, Hadoop, the coefficient for changes that cross was 1.80, against 0.94 for internal ones, controlling for file size [@kouroshfar2015, table III]. And the kind of change explained more than the number of files.

Read the study with three cautions. It is an association: a hard task may cause both things, the crossing and the defect. In the other six projects, the modules were inferred by tools. And the order was reversed in two projects when the modules were the top-level folders. In one of them, nearly 65% of the files were in a single folder [@kouroshfar2015, p. 8]. A division that is too coarse separates nothing.

Put this together with the start of the lesson. If the top folder is the layer, *every* business change crosses boundaries. The study did not test layers, and to conclude that they cause defects would be to go beyond the data. It does give, however, a measured reason to count how often yours are crossed.

# agora
::: exercicio Name the arrows
A system has the layers screen, rule and data, in that order. Classify each arrow as allowed, going up, skipping or internal: (a) `screen.list` uses `data.parcel`; (b) `rule.postage` uses `rule.discount`; (c) `data.parcel` uses `rule.Weight`, a class with the definition of weight; (d) `screen.list` uses `rule.postage`.
:::
::: solucao
(a) It skips: it goes from level 1 to level 3. The open rule accepts it; the strict one does not. (b) Internal: the layer rule says nothing about it. (c) It goes up. The intention is good, to return a weight with meaning, and the arrow is still forbidden in this stack. There are two ways out: move `Weight` down to a level below both, which is a sandwich, or adopt a design in which the data may know the rule, such as the one in [aula:hexagonal]. (d) Allowed in both versions.
:::

::: exercicio How much is violated
A reports module has 40 arrows in all. Five skip a layer and two go up. The two that go up are in the same circle. Work out the proportion of arrows that skip and that go up. Then say which to repair first.
:::
::: solucao
Skipping: $5/40 = 12.5\%$. Going up: $2/40 = 5\%$. The larger proportion is not the more urgent. Those that go up close a circle, and by this lesson's theorem no numbering will do while it exists: the parts of the circle cannot be tested or delivered separately. Those that skip keep the order. Begin with the two. It is also what Thakare and Kiwelekar do: they charge double for bad arrows that take part in a circle [@thakare2021, p. 10].
:::

::: exercicio Where your system's break-even lies
A system has 4 layers and 8 subjects. Of the last 100 completed requests, 12 were technical and ran through every subject; 88 were business requests and ran through the 4 layers of one subject. Which cut touches fewer folders, and how many on average? What would change if the technical part became a shared part?
:::
::: solucao
The break-even is $t^{*} = 3/10 = 30\%$, and the technical fraction is 12%. The cut by subject wins. By layer: $0.12 \times 1 + 0.88 \times 4 = 3.64$ folders. By subject: $0.12 \times 8 + 0.88 \times 1 = 1.84$.

With the technical part shared, the technical change touches 1 folder under the cut by subject too, and the average falls to $0.12 + 0.88 = 1$. The price shows up elsewhere: the shared part has eight users, and a change to its *contract* reaches them all.
:::

::: exercicio Slice in order to stack
`order` uses `stock` to reserve an item. `stock` uses `order` to find out which reservations have expired. Draw a division without a circle and say what useful product each level delivers.
:::
::: solucao
One division: `basic_stock` (quantities and reservations with an expiry date), `order` (uses the basic one to reserve) and `expired_stock` (uses `order` and the basic one to release reservations of abandoned orders). Levels: 0, 1 and 2.

Level 0 alone already serves for a shelf count. With level 1, the shop sells. With level 2, it recovers idle items. Another good answer: keep the expiry inside the reservation itself, and then `stock` need not ask `order` anything. This one is better when the expiry rule is only a date, because it removes the dependency instead of rearranging it.
:::

::: exercicio Proof: when the strict version is possible
The strict version requires every arrow to go down exactly one level. (a) Show a graph without a circle that accepts no strict numbering. (b) Prove: in a connected graph, a strict numbering exists if and only if, on every closed walk that ignores the direction of the arrows, the number of arrows travelled forwards equals the number travelled backwards.
:::
::: solucao
**(a)** $a \to b$, $b \to c$, $a \to c$. By the first two, $c$ is two levels below $a$; by the third, one.

**(b) Forwards.** Suppose the numbering $h$. On a walk, travelling an arrow forwards adds 1 to the level, and backwards subtracts 1. The walk returns to its starting point, so the sum is zero and the quantities are equal.

**Backwards.** Fix a module $r$ with $h(r) = 0$. For each module $x$, choose a walk from $r$ to $x$, which exists because the graph is connected, and define $h(x)$ as forward arrows minus backward arrows. The value does not depend on the walk chosen: two walks to $x$, one followed by the other in reverse, form a closed walk. Its sum is the difference between the two values and, by hypothesis, is zero. Finally, if $a \to b$, extend the walk to $a$ with that arrow: $h(b) = h(a) + 1$. The arrow goes down exactly one level. Add a constant so that the smallest level is 1.

**What this says about projects.** A single legitimate shortcut, such as a query screen that reads straight from the data, already makes the strict version impossible for the whole system, under any numbering. That is why almost every real system adopts the open version or a list of exceptions. The fault lies in doing so without writing down which.
:::

::: exercicio Translate the absence
The postage rule receives `read`. Today it may be given a dictionary read, which raises `KeyError`, or an SQLite one, which returns `None`. Write both reads so that the rule knows only `UnknownParcel`, and show that the two behave alike when the code does not exist.
:::
::: solucao
```python rodar
import sqlite3


class UnknownParcel(Exception):
    pass


def postage(code, read):
    return 10 + 2 * read(code)


def read_dictionary(code):
    try:
        return {"A1": 3}[code]
    except KeyError:
        raise UnknownParcel(code) from None


database = sqlite3.connect(":memory:")
database.execute("create table parcel (code text, kilos integer)")
database.execute("insert into parcel values ('A1', 3)")


def read_sqlite(code):
    row = database.execute("select kilos from parcel where code = ?", (code,)).fetchone()
    if row is None:
        raise UnknownParcel(code)
    return row[0]


for read in [read_dictionary, read_sqlite]:
    print(read.__name__, postage("A1", read), end=" ")
    try:
        postage("Z9", read)
    except UnknownParcel as missing:
        print("unknown:", missing)
```

The name of the error lives with the rule, because the rule knows what "unknown" means. Both reads import it. By the count of arrows, the data now knows a name from the rule: it is arrow (c) of the second exercise. If that bothers you in your design, put the error on a level below both. Turning the direction round once and for all is the subject of [aula:inverter].
:::

## A two-week research plan
**Question.** In your system, how often does a business change cross every layer?

**Data.** The last 200 completed requests, with the files each one touched, taken from the version control history.

**Method.** Give each file a layer and a subject. Before looking at the files, classify each request as technical or business from its description alone. Ask another person to classify 50 of them without seeing your answer, and measure the agreement. Then work out $t$, the average number of layers and of subjects per request, and compare with $t^{*}$.

**Threats.** A request may have been split into several commits, which hides the crossing. A commit may mix two requests, which invents one. Rare, large swaps, such as a change of database, may not fall in the window. And the present organisation influences which changes people ask for.

**What would change the conclusion.** If the changes that cross are concentrated in one or two subjects, do not reorganise everything: separate those.

# lembrar
## What is settled and what is a bet
**Proved.** A set of parts can be stacked if and only if the uses relation has no circle. A single shortcut between layers that are not neighbours can make the strict version impossible.

**Measured, with limits.** The breakdown of hierarchy goes along with high costs. In the company that Sturtevant studied for his doctorate, differences in architectural complexity accounted for 50% drops in productivity, three times the defects and tenfold staff turnover [@sturtevant2013]. It is one company and one product, over eight versions. And clean hierarchy seems to be the exception: in 1,286 releases of 19 applications, 75% to 80% of the systems had a core and periphery structure, with the core's components scattered and hard to locate [@maccormack2010].

**Expert opinion.** That the top cut should be by subject when the system grows. The argument is good, this lesson's model supports it under explicit assumptions, and in this search we found no controlled experiment comparing the two cuts on the same system.

::: aberto Do layers reduce the cost of change?
The review by Li and colleagues ends by asking for more empirical studies of how industry detects and treats erosion [@li2022]. The question underneath is harder: comparing systems with and without layers confuses the structure with size, age and team.

**How to investigate.** One path is the natural experiment: projects that moved from the cut by layer to the cut by subject. Compare, before and after, the number of folders per request and the time to delivery, with a group of similar projects that did not change. **Central threat:** those who reorganise have often also changed leadership, process or scale. **What would change this lesson's conclusion:** an equal gain in the group that did not reorganise.
:::

::: aberto Does whoever writes the code respect the stack?
The cause of violation most cited by Monteiro's developers was the ease of the forbidden path. Tools that generate code shift the question: is the short path tempting for them too? [aula:hexagonal] discusses a first, small study of this. What can already be done does not depend on the answer: a rule that fails the delivery holds for any author.
:::

## One decision per symptom
| What you observe | What it usually is | First step |
|---|---|---|
| Almost every request touches every folder | the top cut is by layer, and the changes are business ones | measure $t$ and separate the subject that changes most |
| A function only passes the call along | a layer with no promise of its own | remove it on a branch and see what gets worse |
| The screen is slow, and each query is fast | the boundary asks item by item | one question the size of its use |
| Nobody can test one part alone | there is a circle, perhaps through a common folder | find the circle and slice one of the parts |
| The layer alarm is ignored | the rule lacks its legitimate exceptions | write the exceptions and freeze the past |
| Changing the database broke the rule | the shape of the data went up | return the rule's own terms, in errors too |

## To take away
Before creating a layer, answer three questions in writing. What change will it contain? What promise does it make at the boundary, with unit, rounding and the case of absence? What test fails anyone who goes round it? A layer without all three answers is a folder with a pretty name.
