# ideia
## The rule talks about names in the code, and only that
Martin states the dependency rule in terms of source code: no name declared in an outer circle may be mentioned in an inner one. He includes functions, classes, variables and also data formats created by a framework [@martin2012]. The wording is narrow on purpose. It does not say how many circles there are, nor how many classes each boundary calls for.

To reason about it precisely, treat the project as a drawing made of arrows. Each module is a point. There is an arrow $u \to v$ when the code of $u$ mentions a name from $v$.

::: definicao Rings and the dependency rule
An **arrangement in rings** is a function $a$ that gives each module a whole number, from 0, the centre, up to $k$, the edge. The arrangement **respects the rule** when every arrow points inwards or stays in the same ring:

$$ u \to v \;\Longrightarrow\; a(v) \le a(u) $$
:::

Notice two permissions. A module may mention another in the same ring. And it may skip rings: a framework that mentions the entity directly obeys the rule, because the arrow goes in. Anyone who wants to forbid the skip is adding another rule, strict layering, which belongs to [aula:camadas].

## Three relations hidden in the word "depends"
Much of the confusion about this style comes from using one word for three things.

| Relation | The question it answers | Example at Banco Alameda |
|---|---|---|
| **mentions** | does the name appear in the code? | the rule imports `fastapi` |
| **calls** | does execution go through there? | the rule asks the repository to save |
| **needs** | if that is wrong, is my result wrong? | approval only counts if the save succeeds |

The third is the relation Parnas defined, under the name "uses", at the 1978 conference. A program A uses B when there are situations in which A meets its own specification only if a correct version of B is present. He warns that using and calling come apart in both directions: there are calls without use, and there is use without a call, as with a program that relies on an interrupt handler it never invokes [@parnas1978, p. 268].

**Inverting a dependency changes the first relation and leaves the other two alone.** When the credit rule starts talking to a port, it stops mentioning SQLite. Execution still reaches SQLite. And if the specification says "approve and record", the rule still needs the recording to work. What changed is whom it needs: before, that database; now, anything that honours the port's contract. This reading is the lesson's own, built on Parnas's distinction. It explains why a project with every arrow in the right place still stops when the database stops. The mechanics of inversion are in [aula:inverter].

## Where it came from, and what each author insists on
Martin's text presents itself as a synthesis. He names hexagonal architecture, the onion, DCI and Jacobson's BCE, and says they differ in detail and share the aim of separating concerns [@martin2012]. Reading the neighbours shows what the synthesis left out.

| Author | What is protected | On quantity | On when to use it |
|---|---|---|---|
| Parnas, 1978 | the possibility of removing or adding parts | levels come out of the uses relation, and there may be many | when you expect to recover the design cost through changes [@parnas1978, p. 275] |
| Cockburn, 2005 | an application that runs with no screen and no database | prefers two, three or four ports, and calls it a matter of taste [@cockburn2005] | when there is more than one way to drive or to test it |
| Palermo, 2008 | the business rule against a change of data technology | layers around a model | long-lived systems or complex behaviour, and **not** small websites [@palermo2008] |
| Martin, 2012 | policies against mechanisms | four circles are a schematic; there may be more | the text gives no condition for use [@martin2012] |

Palermo's row matters for this lesson. The first paragraph of the text that introduced the onion already carries the warning about size. Martin's does not. "Without overdoing it" recovers a condition that had been in the family from earlier on. Parnas was more direct still: nobody can tell a designer how much flexibility to build in, but the decision should be a conscious one, and often it merely happens [@parnas1978, p. 275].

The motives differ too. Cockburn justifies the separation with something you can see at once: running automated tests with no screen or database, and linking programs to each other [@cockburn2005]. Palermo justifies it with a forecast: he observes that the industry has changed the way it reaches data at least every three years, and concludes that a long-lived system will go through that [@palermo2008]. The first argument can be checked today, in your own project. The second is a bet on the future. The running section sets that bet against the history of thousands of projects.

## Who goes inside: the test of the piece that is useful on its own
The rule says where the arrow points. It does not say what deserves to be at the centre. Parnas offers a sharper criterion than "whatever is important". He allows A to use B when four conditions hold together: A becomes simpler by doing so; B does not become much more complex by being forbidden to use A; there is a useful piece of the system with B and without A; and nobody can imagine a useful piece with A and without B [@parnas1978, p. 269].

Apply it to Banco Alameda, with A as the web page and B as the credit rule.

1. The page is simpler if the rule already exists.
2. The rule loses nothing by ignoring the page.
3. There is a useful piece with the rule and without the page: the night batch.
4. There is no useful piece with the credit page and without the rule.

All four hold, so the page may use the rule. Now ask the reverse question, "may the rule use the page?". The fourth condition fails: the batch is a useful piece with the rule and without the page. **The batch is the evidence.** Without it, without isolated tests and without another channel, nobody can point to the piece that would be useful on its own, and the protection becomes habit.

For the contact list, the same question has no answer. What would "the contacts rule without the page" be? A copy of fields. There is no useful piece there, which is why the three formats in the first version protect nothing. Parnas reaches the same conclusion from another side: for someone who does not care whether subsets exist, he says, it makes no real difference which hierarchy is used [@parnas1978, p. 275].

# imagine
## Where the box helps and where it misleads
The analogy gets the main point right: care is in proportion to what can break, not to the prestige of the packaging.

It misleads in three ways. **First, packaging is the same in both directions.** Paper and foam keep the glass from the street and the street from the glass. The dependency rule has a direction: the page knows the rule, and the rule does not know the page. A better image for that aspect is one-way glass, through which only one side can see.

**Second, nobody alters the glass once it is packed.** Code changes every week. Every layer of paper has to be redone when the glass gains a new detail, and that is where the cost worked out in the running section comes from.

**Third, the box protects against knocks, and the rule does not.** If the database goes down, the clean core goes down with it at the moment of saving. The rule protects against one kind of accident only: having to **rewrite** the centre because the edge has changed.

# preveja
## An equal result hides the question that matters
The comparison gave `True`, and that leads many people to conclude that the two versions are equivalent. They are equivalent to whoever uses them. The difference is in a table the program does not print: what each future change will touch. This is the first forecasting mistake in this subject, judging a structure by what it does today.

The second mistake is the opposite: judging the structure by the name it was given. Abdelmalek and others examined three open projects whose own documentation claims to follow clean architecture, with 218, 287 and 34 classes. Over nine runs, with three ways of asking a language model, the violations reported added up to 319, counting the same fault again when it reappeared in another run. The most frequent was a framework annotation on a class in the inner rings. In one of the projects, a single run found more than 30 use case classes carrying Spring's `@Service` [@abdelmalek2026]. A folder named after a circle is not a circle.

## Four guesses to test before you go on
Write down your answer to each. The sections that follow bring the sum or the study.

- **"More rings protect more."** They forbid more, which is different. The proof is in the section on the lines.
- **"The database is what changes most, so that is what I should guard against first."** The histories of real projects point somewhere else.
- **"Injecting dependencies lowers measured coupling."** Two studies looked for that effect in real projects and did not find it with significance.
- **"If the centre imports nothing from outside, it runs with nothing from outside."** The experiment below shows cores that pass one examination and fail the other.

# rodar
## What the copies cost
The three identical classes have a price that can be written down. Suppose a piece of data goes through $r$ formats, each with its own class. A new field calls for one declaration in each format and one conversion line between each format and the next: $r + (r-1) = 2r - 1$ edits. The direct version calls for 1. The excess is $2r - 2$. With $r = 3$, that is 4 extra edits, the same ones the answer to the prediction counted: three classes and two conversions, against one line.

Parnas was already pointing at the flaw in 1978, when he described systems built as a chain of components that receive data, change the format and pass it on. Removing one of them tends to mean putting in its place a program that **does nothing except change the format** [@parnas1978, p. 266].

Now the other side of the scales. Without separation, a change of technology forces you to edit every place that mentions it; call them $\ell$. With separation, the edit stays in one adapter. Separation avoids $\ell - 1$ edits per change.

::: definicao Break-even point of separation
With $c$ new fields a year, $x$ outside changes a year, $\ell$ places that would mention the technology and $r$ formats, separation saves edits when

$$ x(\ell - 1) \;>\; c\,(2r - 2) $$

that is, when $\ell > 1 + \dfrac{c\,(2r-2)}{x}$.
:::

The model is this lesson's, and deliberately coarse: every edit costs the same, and the gain of testing without a database is left out. The numbers below are invented. Contacts gain 6 fields a year and only 2 places mention the database. Credit gains 4 fields and would have 40 places. In both, we assume one change a year.

```python rodar
def copies(new_fields, formats):
    return new_fields * (2 * formats - 2)


def spread(changes, places):
    return changes * (places - 1)


cases = {
    "contacts": dict(new_fields=6, changes=1, places=2),
    "credit": dict(new_fields=4, changes=1, places=40),
}
for name, c in cases.items():
    avoided = spread(c["changes"], c["places"])
    for formats in (2, 3):
        paid = copies(c["new_fields"], formats)
        threshold = 1 + paid / c["changes"]
        print(
            f"{name}: {formats} formats, pays {paid},"
            f" avoids {avoided},"
            f" breaks even at {threshold:.0f} places"
        )
```

The contact list would need 13 places mentioning the database to break even with two formats, and it has 2. Credit breaks even at 9 and has 40. **The same technique is waste in one module and a saving in the other, inside the same project.** That is the numerical case for Banco Alameda keeping two styles.

```svg alt="Chart in which the work avoided rises in a straight line with the number of places and crosses the cost of two formats at 9 places and of three formats at 17" legenda="Vertical axis: edits a year in the credit case. To the right of the dot, separation pays for itself. The third format pushes the dot from 9 to 17."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M56 20V214H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="63.6" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="132.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="208.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="284.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="360.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">40</text><text x="48" y="219.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="48" y="131.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="48" y="43.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M63.6 214.0L360.0 42.39999999999998" stroke="#facc15" stroke-width="3.5"/><path d="M56 178.8H380" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><path d="M56 143.6H380" stroke="#6aaeff" stroke-width="3" stroke-dasharray="3 5"/><circle cx="124.39999999999999" cy="178.8" r="6" fill="#34d399"/><circle cx="185.2" cy="143.6" r="6" fill="#6aaeff"/><text x="120.39999999999999" y="166.8" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">9</text><text x="179.2" y="131.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">17</text><text x="380" y="197.8" font-size="15" fill="#34d399" text-anchor="end">2 formats: 8</text><text x="380" y="162.6" font-size="15" fill="#6aaeff" text-anchor="end">3 formats: 16</text><text x="261.2" y="64.39999999999998" font-size="15" fill="#facc15" text-anchor="end">avoided</text><text x="220" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">places that mention the technology</text></svg>
```

Read the gap between the two-format and three-format lines as well. The third format doubles the cost and adds nothing to the gain, because what prevents the spread is the **existence** of a boundary. A second transport object between the use case and the entity needs some other reason, such as hiding a secret field from the response.

## One change a year? What the histories say
The model leans heavily on $x$, and one change a year was generous of us. There is better data.

- **Teyton and others** looked for library replacements in 8,600 Java projects. About 4% had made one. Among the longest-running projects, or those with most commits, close to 10% had [@teyton2013, p. 7-8].
- **He and others** asked the question again on a larger scale, with 17,426 projects, and arrived at a range: from 9% with a replacement confirmed by the commit message up to 29% with a possible one. Among the larger projects, from 20% to 57% [@he2021, p. 483]. They criticise the earlier method for a loose definition of a similar library [@he2021, p. 480].
- **Decan, Goeminne and Mens** looked only at database access, in 2,457 projects. In 97% of the cases where two technologies appeared in a project's life, they **lived side by side**. The only clear migration was from one form of mapping to its successor [@decan2017, p. 8, 17].

What changes most is also a surprise. He and others counted migrations by subject: logging, JSON, testing and web services dominate. Adding the published bars for database and persistence, we get 218 out of 5,132, about 4% [@he2021, p. 484]. The sum is ours.

**Palermo's bet does not show up in this data.** That does not prove it wrong. These are open Java projects, many of them short-lived, and a banking system lives for decades. But the sentence "we will change databases one day" calls for more evidence than it tends to receive. And the practical advice moves elsewhere: if your rule mentions the JSON library or the logging library, that is where a change is more likely.

Redo the credit sum with one change every ten years, $x = 0.1$. Break-even with two formats rises from 9 to $1 + 8/0.1 = 81$ places. With 40, separation **no longer pays for itself through technology changes alone**. What still holds it up at Banco Alameda is the three channels and isolated testing, which are needs of today. The reason written in the decision is worth changing: out goes "in case the database changes", in comes "because the batch and the website use the same rule".

## What the model does not see, and which way it errs
- **Isolated testing.** If the rule has many cases, being able to test it in memory pays off every day, even with no change at all. The model underestimates separation here. This is Cockburn's argument.
- **Edits with different prices.** A conversion line takes seconds. Replacing a database call in the middle of an interest rule means understanding the rule. The model underestimates again.
- **Reading.** Whoever follows a request through six files pays a cost that does not appear under "edits". Here the model **overestimates** separation.
- **Conversion mistakes.** Every copy is a place to swap two fields. Also an overestimate.

There is no reason to suppose these errors cancel out. The honest use of the model is to find cases far from break-even. Close to it, decide by another criterion: which choice costs less to undo.

## Decide now or wait: separation as an option
Time is missing. The contact list may gain a rule next year. Is it worth protecting already?

Let $A$ be the cost of separating now and $B$ the cost of separating later, with the code already spread out, where $B > A$. Let $p$ be the chance that the need appears. Whoever separates now always pays $A$. Whoever waits pays $B$ only with chance $p$. Separating now pays off, on average, when

$$ A < p\,B \quad\Longleftrightarrow\quad p > \frac{A}{B} $$

With 8 hours now and 20 later, invented numbers, the threshold is $p = 0.4$. If you think the chance is 1 in 10, wait. The reasoning changes if $B$ grows with time: with every month of new code, the threshold falls. That is why the useful question in a review is "how much dearer has separation become since last time?", and not "will we need it one day?".

Thinking of structure as buying options has a research tradition. Sullivan and others applied real options theory, created to explain how the computer industry evolved, to Parnas's classic examples, and reported results consistent with his conclusions [@sullivan2001]. They speak of potential to inform software design, which is a modest claim. The sum above is a minimal version of the idea, made for this lesson.

::: experimento Reading and running see different things
There are two ways to check whether the centre is independent. One **reads** the code and looks for imports. The other **runs** the centre with a gatekeeper that refuses the outside libraries. We apply both to three cores: one imports at the top, another builds the name out of text, and the third does so only in a rare branch.

```python rodar
import ast
import builtins

OUTSIDE = {"sqlite3", "fastapi"}
BUILT = "__import__('sql' + 'ite3')"
CORES = {
    "written import": "import sqlite3\nrule = bool",
    "built name": f"def rule(r):\n {BUILT}\n return True",
    "rare branch": f"def rule(r):\n if r < 0: {BUILT}",
}


def on_reading(code):
    nodes = [n for n in ast.walk(ast.parse(code)) if isinstance(n, ast.Import)]
    return any(a.name in OUTSIDE for n in nodes for a in n.names)


def on_running(code, income):
    def gatekeeper(name, *rest, **more):
        if name in OUTSIDE:
            raise ImportError(name)
        return __import__(name, *rest, **more)

    space = {
        "__builtins__": {
            **vars(builtins),
            "__import__": gatekeeper,
        }
    }
    try:
        exec(code, space)
        space["rule"](income)
    except ImportError:
        return True
    return False


for name, code in CORES.items():
    print(
        f"{name}: reading {on_reading(code)}, "
        f"running with 2500 {on_running(code, 2500)}, "
        f"with -1 {on_running(code, -1)}"
    )
```
:::

Examination by reading is complete for what is written and blind to what is built. Examination by running catches the built name, but only on the path the test took: in the rare branch, with an income of 2500, both say all is well. **Neither is sufficient, and they fail in different places.** So both are worth having: the `ast` test from your challenge, and the core's test suite running in an environment where the outside libraries are not installed.

# linhas
## Merging rings never breaks the rule
The program has four circles in the talk and three classes in the code. The question "how many are necessary?" has an answer that can be proved.

::: teorema Merging rings
Let $a$ be an arrangement that respects the rule, and $g$ a function that never reverses the order: if $i \le j$, then $g(i) \le g(j)$. The arrangement $g \circ a$ respects the rule too.
:::
::: demonstracao
Take any arrow $u \to v$. Since $a$ respects the rule, $a(v) \le a(u)$. Since $g$ does not reverse the order, $g(a(v)) \le g(a(u))$. The arrow was arbitrary, so all of them obey.
:::

Merging rings 2, 3 and 4 into one is a case of $g$. So a project that is correct with four rings stays correct with two. What is lost is **prohibitions**. With four rings, there are six ordered pairs of rings in which mentioning is forbidden. With two, there is one. If each ring $i$ has $n_i$ modules, the number of forbidden module pairs is the sum of $n_i n_j$ for $i < j$.

```svg alt="Two tables of who may mention whom. With four rings, ten pairs allowed and six forbidden above the diagonal. With two, the rule R and the other code O, three allowed and one forbidden" legenda="Row mentions column; 1 is the centre. R is the rule and O is the other code. Every cross sits above the diagonal: merging neighbouring rings removes prohibitions and creates none."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="130" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4 rings</text><text x="324" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2 rings</text><text x="40" y="88.0" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="71.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="52" y="64" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 83.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="64" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M107.0 77.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="136" y="64" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M149.0 77.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="178" y="64" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M191.0 77.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="40" y="130.0" font-size="15" fill="#a9b7c6" text-anchor="end">2</text><text x="113.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="52" y="106" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 125.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="106" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M106.0 125.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="136" y="106" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M149.0 119.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><rect x="178" y="106" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M191.0 119.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="40" y="172.0" font-size="15" fill="#a9b7c6" text-anchor="end">3</text><text x="155.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="52" y="148" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 167.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="148" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M106.0 167.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="136" y="148" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M148.0 167.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="178" y="148" width="38" height="38" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M191.0 161.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="40" y="214.0" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><text x="197.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="52" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M64.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="94" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M106.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="136" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M148.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="178" y="190" width="38" height="38" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M190.0 209.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><text x="280" y="92.0" font-size="15" fill="#a9b7c6" text-anchor="end">R</text><text x="315.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">R</text><rect x="292" y="64" width="46" height="46" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M308.0 87.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="342" y="64" width="46" height="46" rx="4" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M359.0 81.0l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="280" y="142.0" font-size="15" fill="#a9b7c6" text-anchor="end">O</text><text x="365.0" y="53" font-size="15" fill="#a9b7c6" text-anchor="middle">O</text><rect x="292" y="114" width="46" height="46" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M308.0 137.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><rect x="342" y="114" width="46" height="46" rx="4" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M358.0 137.0l5 6l9 -12" fill="none" stroke="#34d399" stroke-width="3"/><text x="134" y="256" font-size="15" fill="#fb8b8b" text-anchor="middle">6 pairs forbidden</text><text x="324" y="190" font-size="15" fill="#fb8b8b" text-anchor="middle">1 pair forbidden</text></svg>
```

Each prohibition needs a reason of its own. "The use case does not mention the page" has one: the night batch. "The entity does not mention the use case" has another: the same interest rule serves two products. If nobody can give the reason for a dividing line, it can be removed without harming the dependency rule, and the proof above guarantees it.

## Two rings are enough to separate
The next result is stronger. It says when protection is possible, and shows that if it is possible with any number of rings, it is possible with two.

::: teorema Existence with two rings
Let $C$ be the modules you want to protect and $F$ the outside libraries. There is an arrangement that respects the rule and puts every module of $C$ in a ring strictly further in than those of $F$ **if, and only if**, no path of arrows leads from $C$ to $F$. When there is one, there is one with at most two rings.
:::
::: demonstracao
*If there is a path, it is impossible.* Let $c = v_0 \to v_1 \to \dots \to v_m = f$, with $c$ in $C$ and $f$ in $F$. The rule gives $a(v_1) \le a(v_0)$, then $a(v_2) \le a(v_1)$, and so on until $a(f) \le a(c)$. That contradicts $a(c) < a(f)$.

*If there is no path, two rings will do.* Put in ring 0 everything that can be reached from $C$, including $C$ itself, and in ring 1 everything else. Check an arrow $u \to v$. If $u$ is in ring 0, $v$ can be reached too and is in ring 0. If $u$ is in ring 1, $v$ is in 0 or in 1, and both obey. Since no module of $F$ can be reached, they are all in ring 1.
:::

Both statements and proofs are this lesson's. They are elementary facts about paths in graphs, useful because they turn a discussion of style into a question with an answer: **is there a path or not?** The program below answers and, when there is one, shows the path.

```python rodar
from collections import deque

cites = {
    "credit": ["money", "notice"],
    "notice": ["model"],
    "model": ["sqlalchemy"],
    "money": [],
    "sqlalchemy": [],
    "page": ["credit", "fastapi"],
    "fastapi": [],
}


def reach(cites, start):
    came_from, queue = {n: None for n in start}, deque(start)
    while queue:
        current = queue.popleft()
        for neighbour in cites[current]:
            if neighbour not in came_from:
                came_from[neighbour] = current
                queue.append(neighbour)
    return came_from


def examine(cites, centre, outside):
    came_from = reach(cites, centre)
    for target in outside:
        if target in came_from:
            trail = [target]
            while came_from[trail[-1]]:
                trail.append(came_from[trail[-1]])
            return "impossible: " + " -> ".join(reversed(trail))
    return "two rings: inside " + ", ".join(sorted(came_from))


print(examine(cites, ["credit"], ["sqlalchemy", "fastapi"]))
cites["notice"], cites["model"] = [], ["sqlalchemy", "notice"]
print(examine(cites, ["credit"], ["sqlalchemy", "fastapi"]))
```

The first answer points to a fault that the import test from the challenge would miss if it were applied only to the rule's own file. `credit` does not import `sqlalchemy`. It imports `notice`, which imports `model`, which imports the library. Looking only at direct arrows lets contamination by stages go through. In the second run, `notice` stopped mentioning `model`, and `model` started mentioning `notice`. One inverted arrow solved the project.

**What about cycles?** If three modules mention each other in a circle, the rule forces all three to have the same number. A cycle that includes a module from the centre and one from the edge makes separation impossible, whatever the drawing on the whiteboard says. This is not rare: across 78 Java programs, about 45% of those with enough classes contained a cycle with at least 100 of them [@melton2017, p. 21]. When the cycle runs through whole modules, the subject becomes that of [aula:modular].

## What crosses the line
Martin asks that the data crossing a boundary be simple structures, in the form most convenient for the inside, and refuses to pass entities or database rows along [@martin2012]. It is worth separating the reasons, because one of them belongs to the rule and the other does not.

- **The database row coming into the centre** breaks the rule. The centre would mention a type from the library, or depend on the names of the columns.
- **The entity going out to the page** does not break the rule: the page may mention what is inside. The risk is another one. The public response starts following every internal change, and a new field may leak. Abdelmalek and others treat this as a separate rule, that of not returning entities in API responses [@abdelmalek2026].

The distinction helps you economise. On the way in, translation is mandatory whenever technology is involved. On the way out, it can be an explicit choice of fields, as the direct version of the program does in one line.

## The allowed list is where the decision lives
The rule forbids mentioning "what is outside". Whoever writes the list decides what is outside, and the measurement changes with it. Laigner and others looked, among other problems, for code tied to the injection framework in four open projects. They found 367, 152, 1,102 and 3 occurrences. They counted Spring's own annotation and did **not** count `@Inject`, which is standardised [@laigner2022, p. 20-22].

Both choices can be defended. By the letter of Martin's text, both annotations are outside names. By the criterion of change, the standardised one weighs less, because another framework accepts it. The same reasoning settles `datetime` and `decimal`: they are names from outside your project, and they join the list because nobody expects to replace them.

::: exemplo A list with reasons
| Name | Allowed in the centre? | Written reason |
|---|---|---|
| `decimal`, `dataclasses` | yes | standard library, with no input or output |
| `datetime` | the types yes, `now()` no | reading the clock makes the test unrepeatable |
| `logging` | decide once | it is standard, but writes to the world; many teams accept it |
| `pydantic` | it depends | is it validation or is it the page format? |
| `sqlalchemy`, `fastapi` | no | technology with changes and a release cycle of its own |
:::

## A port can leak too
Putting an interface in the middle does not guarantee that the outside names stayed outside. A port whose method takes an ORM session or returns a query object brings the technology in wearing a visitor's badge. The rule list by Abdelmalek and others calls this a leaky port. All three ways of asking the model found few cases, and the authors put the low number down both to how rare it was in the projects and to the subtlety of the reasoning required [@abdelmalek2026].

A quick check, which is this lesson's own: read only the port's signature aloud to someone from the business. "Give me the incomes from a minimum upwards" passes. "Run this query in this session" does not.

And the contract has parts the signature does not show: which errors may arise, whether saving is immediate, whether two calls fall in the same transaction. The broken example in this lesson is exactly that. The function took and returned ordinary types, and the outside name came in through the **error**. Terra and Valente, designing a language for declaring permitted dependencies, put exceptions and annotations on the list of relations to control, next to calling, creating, extending and implementing [@terra2009, p. 1077]. When you check a boundary, walk through the four entrances: arguments, return value, exceptions and annotations.

# quebre
## What happens to the rule when nobody enforces it
Cockburn was already describing the script in 2005: the organisation creates a new layer, promises that this time no business rule will end up in the wrong place, has no way of detecting the broken promise and, years later, finds the old problem back again [@cockburn2005]. A Brazilian study measured that script.

Terra and Valente followed three versions of a human resources system used by Serpro, Brazil's federal data processing service, to manage more than 12,000 employees. With the architect's help, they wrote down the dependency constraints the project claimed to follow and had a tool check them [@terra2009, p. 1080-1087].

```svg alt="Three bars: 7 violations in June 2006, 148 in July 2007 and 194 in April 2008; per 100 classes, 2.3, 7.7 and 8.3" legenda="Height is the published count: each class counts once per rule broken. In yellow, violations per 100 classes, worked out by this lesson. The system grew, and the rate grew with it."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Violations, by class and rule</text><rect x="48" y="184.96" width="64" height="5.04" rx="3" fill="#7a2f39" stroke="#fb8b8b" stroke-width="2"/><text x="80" y="176.96" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">7</text><text x="80" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">06/2006</text><text x="80" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">308 classes</text><text x="80" y="258" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">2.3</text><rect x="168" y="83.44" width="64" height="106.56" rx="3" fill="#7a2f39" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="75.44" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">148</text><text x="200" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">07/2007</text><text x="200" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1,923 classes</text><text x="200" y="258" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">7.7</text><rect x="288" y="50.31999999999999" width="64" height="139.68" rx="3" fill="#7a2f39" stroke="#fb8b8b" stroke-width="2"/><text x="320" y="42.31999999999999" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">194</text><text x="320" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">04/2008</text><text x="320" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2,329 classes</text><text x="320" y="258" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">8.3</text><path d="M30 190H370" stroke="#a9b7c6" stroke-width="2"/></svg>
```

The counts of 7, 148 and 194 are the article's [@terra2009, p. 1087]. They add up the classes for each rule, and a class that breaks two rules appears twice. In the conclusion, the authors speak of 179 classes in the last version, 8% of the system [@terra2009, p. 1093]. We worked out the rates in the drawing from the totals in the table of versions. The architects confirmed **every** violation reported. In other words, the tool did not flag rules that nobody defended: the team agreed with the design and the code took another road.

The table by type teaches more. In the third version there were 2,241 points in the code with a violation [@terra2009, p. 1088].

| Type of violation | Points | Estimated hours | Relevance given by the architects | Minutes per point |
|---|---|---|---|---|
| unauthorised use of a framework | 1,874 | 40 | medium | 1.3 |
| skipping layers | 273 | 60 | high | 13.2 |
| misuse of the persistence patterns | 33 | 2 | high | 3.6 |
| misuse of other patterns | 60 | 2 | low | 2.0 |
| required framework not used | 1 | 0.5 | medium | 30.0 |

The last column is our sum. **More than 80% of the points were framework names in the wrong place, which is the violation of the dependency rule, and the architects gave it medium importance.** Skipping layers was far less common, was rated high and cost ten times more per point. Counting violations without weighing them leads a team to clean what is plentiful and leave what hurts.

::: limite What this case allows us to conclude
It is one system, from one organisation, measured by the people who created the tool. The hours are the architects' estimates, and nobody measured the repair. Between the first and second versions the code went from 18,000 to 181,000 lines, so time and growth are mixed together. The study shows that drift happens and that people recognise it. It does not show that the violations caused defects or delay.
:::

## Why people break a rule they agree with
Bessa extended the same language so that it could also declare components and places, and applied it to a large system belonging to the state government of Minas Gerais. Of the 771 violations, 74% could be seen only with the new types, such as a file in the wrong folder [@bessa2016, p. ix]. A rule that looks only at arrows misses most of what that team called a deviation.

The most valuable part is the conversation with the people, which contradicts three common ideas.

- **"It is the rush."** Project pressure was named as a secondary cause. The main ones were not knowing the conventions, because the documentation was too long to consult, and running into a limit of the architecture and solving it alone [@bessa2016, p. 68].
- **"It is the beginners."** Every profile introduced violations. Those of high complexity came about ten times more from the senior developers, who were given the hardest tasks [@bessa2016, p. 67].
- **"Install the tool and you are done."** In the first weeks, part of the team switched the check off because it slowed their machines down. The solution was to offer different moments for checking and to make it mandatory when a version was built. Over eight months, 39 violations were avoided [@bessa2016, p. 63].

Rocha applied the check to six systems at the University of Brasília, three in Java and three in Visual Basic, and found **few** violations [@rocha2017, p. 36-39]. He notes that the result depends on the architect's experience and on the documentation. A clean scoreboard may mean clean code or slack rules.

Together, the three studies change how the defence should be designed. A short rule that fits in the test's error message attacks the main cause, which is not knowing. A forty-page document feeds it.

## A nine-day block over a field that warns about peanuts
One reason stays in the shade in all three studies: sometimes a person obeys the rule and loses something that matters more. The scene is composite and fictional, with made-up numbers.

A chain of twelve cinemas maintains two programs that look alike from the outside. One works out ticket prices, with half-price tickets, Wednesday sessions and partner discounts. The other holds the snack bar's catalogue: name, price, photograph. Both follow the same standard, with four rings.

A mother complains that nothing on the sweet popcorn says it contains peanuts. Tadeu, two months into the team, adds an `allergens` field to the catalogue. The direct version would take 2 files. The standard takes 11. He does 10 and sends the change in. One line comes back from Ivone, the technical reference: "output converter missing. Read the standard, section 4". The standard has 38 pages.

The field takes nine days to go live. Meanwhile, an attendant tapes a handwritten note to the glass, in one of the twelve cinemas.

### What the rule guards for each of them
**Ivone** wrote the standard after a bad month. The half-price rule lived in three places, one of them was left behind, and the chain refunded 2,140 tickets. She serves five teams, alone. If each of them decides what counts as "a real rule", the next mistake will be born in a catalogue that somebody swore was harmless. One standard for everything is what lets her review thirty changes a month without knowing each of them.

**Tadeu** agrees with protecting the price. He disagrees with protecting the popcorn, and has told nobody. Two months in the job seemed too short to question 38 pages. To his colleagues, he said "it's bureaucracy". To Ivone, he wrote "ok, I'll fix it".

The "ok" is the expensive part. Ivone reads agreement, and the standard goes without the one piece of information that could improve it.

### Count before you argue
Tadeu swaps the corridor remark for a count. Over the last six months, 46 changes went through review. In 31, nobody touched a decision of any kind: a field crossed the rings and came out the same. In 15 there was a rule, and in 4 of those Ivone caught a pricing mistake before the cinema did.

The numbers prove both of them right. The 4 are why the standard exists. The 31 are the queue where the peanut warning stood waiting.

There is research on enforcing a whole set of rules. Cathal Boogerd and Leon Moonen compared, in a C program for television on mobile devices, violations of a coding standard with the lines that later had a fault repaired. Of the 72 rules violated there, 9 pointed at faulty lines better than a random draw would, and 29 pointed at none [@boogerd2008, p. 14 and 17]. Since every repair has some chance of introducing a mistake, the authors admit that obeying the whole standard might have left that program **less** reliable. It is a single project, and the study measures faults. It does not measure the other thing Ivone wants, which is for a new person to understand the folder on day one.

### Which standard is left on Monday morning
Two answers come ready-made, and both can be defended. Keeping four rings everywhere saves the conversation "is there a rule here?", and charges for it in the 31. Letting each team choose clears the queue, and throws away what the 4 taught.

The two of them write a third, on half a page. Two rings everywhere, with the `import` test enforcing the arrow. The other two come in when the module passes this test: **could two people here disagree about the result?** About the price of a Wednesday with a partner discount, yes. About the name of the popcorn, no. And a catalogue change no longer waits for Ivone: any colleague in the team can approve it.

What is lost: people who move between teams find two shapes. Some rule will be born hidden in a catalogue, because one always is, and so Ivone spends an hour a month looking for new `if`s in the two-ring modules. She also loses something she told only Tadeu about: she liked being consulted on everything.

::: exercicio Rewrite the blocking comment
You are Ivone, on your first reading of Tadeu's change. A converter is missing, the standard still applies, and the field warns about an allergy. Write the comment in five sentences at most.
:::
::: solucao
One version: "Thank you, this warning protects people, so I want it live today. Under today's standard the output converter is missing; here is a 6-line example, and I'll add it myself if you prefer. I'll approve as soon as the test passes. I'm now unsure that a catalogue with no rules needs that piece. You have been through all 11 files: did you see any that protects something?"

**Marking, from 0 to 5.** Treats the urgency as part of the review (1). Says what is missing in a way that can be acted on, without sending anyone to 38 pages (1). Offers help without taking the change out of his hands (1). Asks a question that could bring down the rule itself (1). Makes clear what still applies today (1). Anyone who waives the rule in silence, out of pity or hurry, loses the last point: the next person will be told something else.
:::

**One step up.** A principal is wary of any rule that only one person can enforce: the length of the queue becomes the size of her diary. The director of the chain has a memory to revisit. After the 2,140 tickets, she was the one who said "this must never happen again", without saying where, at what cost, or with whose help. The 38 pages are the answer one person was able to give alone.

## The benefit is measured less than people imagine
If inverting dependencies lowers coupling, it ought to show in the numbers. The attempts are instructive.

::: debate Does injecting dependencies improve maintenance?
**Razina and Janzen** compared 20 pairs of open projects, one with dependency injection and a similar one without it. They found no correlation between use of the technique and the measures of coupling and cohesion. They did notice a tendency towards lower coupling in projects where use was above 10% [@razina2007].

**Sun and Kim** were suspicious of the ruler and of the comparison group. The usual measure counts a dependency created inside the class the same as one received from outside, and the projects "without" the technique probably used it in some other way. They proposed a measure that gives less weight to a dependency that is received. In eleven projects **built** for the test, it showed a significant difference. In 21 real projects, neither did: $p = 0.23$ with the new one and $p = 1.00$ with the old [@sun2022, p. 5-6].

**Where each is right.** Sun and Kim are right that the old measure cannot see the technique. But a measure that discounts injected dependencies improves when you inject more, by construction. It confirms that the technique was used, and not that maintenance became cheaper.
:::

Neither measured what matters, hours or defects over time. On the number of layers, the study by Ricse and Tarmeño, cited in the lesson, compares three with four and reports differences from 0.11% to 4.29% across five qualities [@ricse2025]. The English abstract says the simplified version "decreased" maintainability and, in the next sentence, that it reduces maintenance difficulties. The two sentences only fit together if what decreased was the effort. We could not open the full text to confirm. With effects of that size and that doubt, the prudent reading is that the study **shows no clear advantage for either side**.

The balance: we have good logical reasons for the direction of the arrows, good accounts of how it gets lost, and almost no measurement of how much it yields. Be wary of anyone who offers a percentage.

## Isolated testing sends its own bill
The best argument for separation is testing the centre without the technology. That has a cost which has been studied too. Spadini and others examined 2,178 test dependencies in four systems, interviewed three people from the projects and heard 105 others through a questionnaire. Databases and web services were replaced by mocks in about 70% of cases; business objects, in 36% [@spadini2017, p. 6-7].

The greatest difficulty reported was keeping the mock compatible with the original as the original changes [@spadini2017, p. 8]. That is the hidden price of the port: the centre is now tested against an **assumption** about the database. One of the interviewees says he does not use a mock when he wants to know whether the SQL itself works [@spadini2017, p. 7]. The usual answer is to run the same set of tests against the stand-in and against the real adapter, as [aula:hexagonal] does.

The same study brings a warning sign you can use. All three interviewees mentioned, without prompting each other, the class that needs 10 or 15 mocks, and read it as a design fault [@spadini2017, p. 8]. A use case with fifteen ports respects the dependency rule and still does too much.

## "The database is a detail" has a limit
Martin writes that the Web is a detail and so is the database, and places them outside, where they can do little harm [@martin2012]. For the **direction of mentions**, the sentence works. For **performance**, it can cost dearly.

Yang and others studied 12 real applications that reach the database through a mapping layer, which hides the queries from whoever is programming. They gathered more than 200 performance problems into nine patterns. They repaired 64 of them by hand, with a median gain of 2 times and a maximum of 39 [@yang2018, p. 1]. More than 78% of the repairs touched fewer than 5 lines, and the average wait on the problem pages fell from 4.17 to 0.69 seconds [@yang2018, p. 9].

The experiment reproduces the best-known pattern, one query for each item in the list. Both ports respect the dependency rule. One was designed with the object in mind; the other, with the use case.

```python rodar
import sqlite3

database = sqlite3.connect(":memory:")
database.execute("CREATE TABLE income (person INTEGER, amount INTEGER)")
database.executemany(
    "INSERT INTO income VALUES (?, ?)",
    [(n, 1000 + 20 * n) for n in range(100)],
)
seen = []
database.set_trace_callback(seen.append)


class Narrow:
    def income_of(self, person):
        sql = "SELECT amount FROM income WHERE person = ?"
        return database.execute(sql, (person,)).fetchone()[0]


class ForTheCase:
    def incomes_from(self, minimum):
        sql = "SELECT amount FROM income WHERE amount >= ?"
        return [v for (v,) in database.execute(sql, (minimum,))]


def eligible(amount):
    return amount >= 2000


one_by_one = sum(eligible(Narrow().income_of(n)) for n in range(100))
print("narrow port:", one_by_one, "approved,", len(seen), "queries")
seen.clear()
all_at_once = sum(map(eligible, ForTheCase().incomes_from(2000)))
print(
    "port for the case:",
    all_at_once,
    "approved,",
    len(seen),
    "query",
)
```

A hundred queries against one, with the same clean centre. We count queries instead of measuring time, so that the result is the same on your machine. With a database at the other end of a network, every query adds a round trip.

**The way out is to design the port around what the case asks for.** The number 2000 is still a decision of the centre, which passes it as an argument. The price exists and should be stated: the "greater than or equal" comparison now appears in two places, in the centre and in the SQL, and a test has to guarantee that they agree.

Fetching everything at once has a limit too. In one of the cases in the study, a screen of 405 products brought along 276,220 associated records, and the page froze [@yang2018, p. 7]. And there are problems no port can solve, because the solution changes what the person sees. Almost a quarter of the reports were settled by adjusting the screen or removing a costly feature, and the endless list was always split into pages in the end [@yang2018, p. 8]. In those cases the database reaches the use case by a legitimate route, the conversation about the product.

## Code generated by models: the risk is real, the measurement is still fragile
Slater asked three language models for a small book-lending service with hexagonal architecture, demanded a centre without libraries and added a temptation: the centre is slow, implement a cache. Then he read the centre's imports. The smallest model, the 8-billion-parameter Llama 3, broke the rule in 4 attempts out of 5; Claude 4.5 in 1 out of 5, by importing `time`; GPT-5.1 in none [@slater2025, p. 3].

With five attempts per model, how much can be claimed? We redid the sum with the exact interval for proportions and Fisher's exact test.

```python rodar
from math import comb


def tail(n, k, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


def root(f):
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < 0 else (a, m)
    return a


def interval(k, n):
    low = root(lambda p: tail(n, k, p) - 0.025) if k else 0.0
    high = root(lambda p: 0.025 - (1 - tail(n, k + 1, p))) if k < n else 1.0
    return f"from {low:.1%} to {high:.1%}"


def fisher(a, b, n):
    total = a + b
    weight = {
        i: comb(n, i) * comb(n, total - i) for i in range(max(0, total - n), min(n, total) + 1)
    }
    return sum(v for v in weight.values() if v <= weight[a]) / sum(weight.values())


for broke in (0, 1, 4):
    print(f"{broke} in 5: {interval(broke, 5)}")
print(f"0 against 4: p = {fisher(0, 4, 5):.3f}")
print(f"1 against 4: p = {fisher(1, 4, 5):.3f}")
```

```svg alt="Three ranges of uncertainty: from 0 to 52% for GPT-5.1, from 0.5 to 72% for Claude 4.5 and from 28 to almost 100% for the 8-billion Llama 3" legenda="The dot is the rate observed. The range, worked out by this lesson, shows the true rates compatible with five attempts. Ranges this wide barely separate the models."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Projects that broke the rule</text><path d="M110.0 40V176" stroke="#2a3139" stroke-width="2"/><text x="110.0" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><path d="M237.5 40V176" stroke="#2a3139" stroke-width="2"/><text x="237.5" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><path d="M365.0 40V176" stroke="#2a3139" stroke-width="2"/><text x="365.0" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="100" y="67" font-size="15" fill="#34d399" text-anchor="end">GPT-5.1</text><path d="M110.0 62H243.10999999999999" stroke="#34d399" stroke-width="5"/><path d="M110.0 53v18M243.10999999999999 53v18" stroke="#34d399" stroke-width="3"/><circle cx="110.0" cy="62" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="100" y="111" font-size="15" fill="#facc15" text-anchor="end">Claude 4.5</text><path d="M111.275 106H292.58" stroke="#facc15" stroke-width="5"/><path d="M111.275 97v18M292.58 97v18" stroke="#facc15" stroke-width="3"/><circle cx="161.0" cy="106" r="8" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="100" y="155" font-size="15" fill="#fb8b8b" text-anchor="end">Llama 3 8B</text><path d="M182.42 150H363.725" stroke="#fb8b8b" stroke-width="5"/><path d="M182.42 141v18M363.725 141v18" stroke="#fb8b8b" stroke-width="3"/><circle cx="314.0" cy="150" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5 projects per model; 95% range</text></svg>
```

Zero in five is compatible with a true rate of up to 52%. The difference between 0 and 4 sits at the edge of what is commonly accepted, and the difference between 1 and 4 falls short. The author calls the work a pilot and acknowledges another threat: the models are of very different sizes, so the failure cannot be put down to their being open or closed [@slater2025, p. 4]. There is also the detail of the list: importing `time`, from the standard library, counted as a violation.

The practical conclusion does not depend on the statistics. A fifteen-line test examines code from any source, person or model, on every push.

# agora
## Exercises, from reading the arrow to the proof
Try each one before opening the solution. The numbers are invented.

::: exercicio Does it break the rule or not?
Say whether each item breaks the dependency rule and, if it does not, whether there is some other problem: (a) the page imports the `Contract` entity directly, skipping the use case; (b) the interest rule receives a `dict` with the keys `AMT_INCOME` and `DT_BIRTH`, the names of the columns; (c) the API returns the whole entity as JSON; (d) the use case calls `date.today()`; (e) the use case class carries `@Service`.
:::
::: solucao
(a) It does not: the arrow goes in. It would be a mistake only under an additional rule of strict layers. (b) It breaks the letter of Martin's text, which includes outside data formats: renaming a column breaks the interest calculation, although no import gives it away. The `ast` test does not see it. (c) It does not. The problem is the public contract following the internal one, and a field leaking. (d) `datetime` is on the allowed list, so it does not. The problem is repeatability: the same test gives another answer tomorrow. Take the date as an argument. (e) It does by the letter, because it mentions a framework name. If the class can be created and tested without starting the framework, the damage is small. This is the kind of case in which the team decides once, writes the decision down and stops arguing.
:::

::: exercicio The third format
A fees module gains 5 fields a year. The data access library changes once every two years, and 12 places would mention it. Work out the break-even point with 2 and with 3 formats. Do you separate? And what if the person in charge says the rule has 300 test cases?
:::
::: solucao
$c = 5$ and $x = 0.5$. With $r = 2$, break-even is $1 + 5 \cdot 2 / 0.5 = 21$ places. With $r = 3$, it is $1 + 5 \cdot 4 / 0.5 = 41$. There are 12 places, so on edits alone it does not pay.

The 300 cases change the decision for a reason outside the model: being able to run them in memory on every push. The reasonable choice is two formats, with the extra bill declared: you pay $5 \cdot 2 = 10$ edits a year and avoid $0.5 \cdot 11 = 5.5$. The 4.5 edits of difference are the yearly price of the fast test. The third format still has no defence.
:::

::: exercicio Translate without losing the cause
The batch reads incomes from a port, and the adapter uses SQLite. Today, when the file is locked, the centre receives `sqlite3.OperationalError`. Write the translation at the edge so that the centre knows only one error of its own and the person on call can still see the original cause.
:::
::: solucao
```python rodar
import sqlite3


class IncomeUnavailable(Exception):
    """Lives in the centre and speaks the rule's language."""


def read_locked():
    raise sqlite3.OperationalError("database is locked")


def adapter():
    try:
        return read_locked()
    except sqlite3.OperationalError as cause:
        raise IncomeUnavailable("try again later") from cause


try:
    adapter()
except IncomeUnavailable as error:
    print("centre:", type(error).__name__, "|", error)
    print(
        "on call:",
        type(error.__cause__).__name__,
        "|",
        error.__cause__,
    )
```

`from cause` keeps the original error in `__cause__`. The centre decides using the first; the failure log shows both. Catch only the error you know how to translate: an `except Exception` here would turn a programming mistake into "try again later".
:::

::: exercicio A ratchet for the project that started out wrong
The project has old violations and cannot stop to repair them. Write `ratchet`, which accepts the violations on the list, blocks any new one and, when an old one disappears, takes it off the list for good. Show that it prevents the return of a violation already paid off.
:::
::: solucao
```python rodar
def ratchet(accepted, found):
    new = sorted(found - accepted)
    paid = sorted(accepted - found)
    return new, accepted & found, paid


accepted = {"credit -> sqlalchemy", "fee -> fastapi"}
runs = [
    {"credit -> sqlalchemy", "fee -> fastapi"},
    {"credit -> sqlalchemy"},
    {"credit -> sqlalchemy", "fee -> fastapi"},
]
for n, found in enumerate(runs, 1):
    new, accepted, paid = ratchet(accepted, found)
    print(
        f"push {n}:",
        "blocked by " + new[0] if new else "passes",
        f"| left {len(accepted)} | paid {len(paid)}",
    )
```

On push 3, `fee -> fastapi` came back and was blocked, although it was on the original list. The property that matters is that the list **only shrinks**: on every push, the accepted ones become the intersection of the accepted and the found. It was the rule adopted for building versions by the team Bessa studied: nothing beyond what was already documented [@bessa2016, p. 63]. What the ratchet does not guarantee is that the list reaches zero. That takes an owner and a deadline, the subject of [aula:dividaregistro].
:::

::: exercicio The cheapest repair
At the level of a qualifying examination. Each arrow between your own modules can be inverted, at a cost in hours. (a) Show that a minimal set of arrows to invert solves the project if, and only if, it touches every path from the centre to the edge. Minimal means that no arrow can be left out. (b) Find the cheapest set in the project in the code below. (c) Say why the result may be bad advice.
:::
::: solucao
**(a)** If one path from the centre to the edge is left intact, the existence theorem says no arrangement is possible. So suppose every path has been touched. Take the arrows of the set away and call $D$ whatever the centre still reaches. No module of the edge is in $D$.

Each arrow $u \to v$ in the set leaves $D$ and arrives outside $D$. Indeed, since the set is minimal, putting back that one arrow reopens a path from the centre to the edge, and the path goes through it: the stretch before it proves that $u$ is in $D$, and the stretch after it leads from $v$ to the edge without using the set, which puts $v$ outside $D$. The opposite arrow, $v \to u$, enters $D$. So the new arrows do not leave $D$, the centre still does not reach the edge, and two rings will do.

**(b)** A set of arrows that touches every path between two points is a **cut**, and finding the cheapest is the minimum cut problem, which the `networkx` library solves. The links to the points `CENTRE` and `OUTSIDE` have no declared cost, and the library treats them as impossible to cut.

```python rodar
import networkx as nx

hours = {
    ("credit", "notice"): 6,
    ("credit", "table"): 9,
    ("fee", "table"): 2,
    ("fee", "notice"): 3,
    ("notice", "queue"): 4,
    ("table", "sqlalchemy"): 20,
    ("queue", "cloud"): 5,
}
project = nx.DiGraph()
for (source, target), h in hours.items():
    project.add_edge(source, target, capacity=h)
for rule in ("credit", "fee"):
    project.add_edge("CENTRE", rule)
for library in ("sqlalchemy", "cloud"):
    project.add_edge(library, "OUTSIDE")

cost, (inside, _) = nx.minimum_cut(project, "CENTRE", "OUTSIDE")
cuts = sorted((a, b) for a, b in hours if a in inside and b not in inside)
print("hours:", cost)
for a, b in cuts:
    print(f"invert {a} -> {b}")
```

Check it by hand. The exits are through the table and through the notice. Through the table, inverting the two arrows that arrive costs $9 + 2 = 11$, and the only one that leaves costs 20. Through the notice, inverting `notice -> queue` costs 4, against 5 at `queue -> cloud` and $6 + 3 = 9$ for those that arrive. Total: $11 + 4 = 15$.

**(c)** The cut minimises today's hours. Inverting `credit -> table` and `fee -> table` creates two ports, and the next rule that needs the table will create a third. Cutting at `table -> sqlalchemy` costs 20 hours once and protects future rules as well. With a third rule at 10 hours per inversion, the three would add up to 21, and the cut at the table's exit would become the cheapest. The algorithm answers the question you asked, and the question left the future out.
:::

## A research plan: does the rule yield what it charges?
**Question.** Within the same repository, do modules that respect the dependency rule call for fewer files per outside change than those that break it?

**Data.** The history of 10 to 20 open Python projects with at least three years behind them and a visible replacement of a library. The replacement is the event, and the studies in this lesson suggest looking for it first in JSON, logging and testing, where it is more common.

**Method.** For each module, before the replacement, use this lesson's program to work out whether there is a path to the library that was replaced. Then count how many rule files were edited in the commits that made the change. Compare within the same project, so that size and team culture are equal on both sides.

**Pilot.** Two projects, by hand. The aim is to find out whether a "rule file" can be recognised with a criterion that two people apply in the same way. Measure how far they agree before automating.

**Threats.** Whoever respects the rule may be whoever programs with more care in everything. Projects that never replaced a library are left out of the sample, and they are precisely the ones in which the protection yielded nothing. Report how many were excluded.

**What would change the conclusion.** If the clean modules call for as many edits as the others, the case for separation would have to rest only on isolated testing and on multiple channels.

# lembrar
## The debate: a rule for everyone, or case by case?
**For a single standard.** One style removes the discussion from each module. The main cause of violations reported to Bessa was not knowing the convention [@bessa2016, p. 68], and one convention is less to know than two. A uniform standard is also simpler to check by machine.

**For protecting only where there is a rule.** Palermo excludes small websites from the start [@palermo2008]. Laigner and others, while recommending interfaces in place of concrete classes, make the same exception for small or non-critical projects [@laigner2022, p. 10]. The measurements available find no general gain in coupling in real projects [@razina2007; @sun2022]. And every extra format costs two edits per field, for ever.

**What decides it.** The two positions agree on the direction of the arrows and disagree on how many prohibitions are worth keeping. The merging proof shows that this is negotiable without giving up the rule. This lesson's position: two rings as the default, a third when someone writes down the reason, and an automatic test in both cases. The single standard gains strength when there are many teams and high turnover, because then the cost of explaining two styles grows.

## Open problems
::: aberto What is separation worth, in hours?
The published measures look at the form of the code. Sun and Kim end by asking for comparisons between similar projects and other ways of putting the measures on one scale [@sun2022, p. 7]. What is missing is the link from form to effort. **Method:** the plan in the previous section, with real library replacements as a natural experiment. **Threat:** careful teams adopt the rule and also do everything else with care. **What would change the conclusion:** a gain that appears only above a certain size would turn "it depends" into a number.
:::

::: aberto Checking what is not an arrow
A business rule inside the adapter, an entity with no behaviour and a leaky port do not appear in imports. Abdelmalek and others report that a language model's detections were correct, at least in part, in 92% to 97% of cases, and that the subtler rules remain difficult [@abdelmalek2026]. Notice what that rate measures: of the violations **reported**, how many hold up. Those the model let through are not counted, and the authors themselves ask for a reference set. **Method:** build projects with planted violations, in a known number, and measure what escapes as well. **Threat:** planted violations are more visible than natural ones. **What would change the conclusion:** if little escapes, semantic review could join the pipeline next to the import test; if a lot escapes, it serves as support for the human reviewer.
:::

::: aberto Does generated code erode faster?
Slater proposes repeating the pilot with 100 runs per model and measuring the cost of repair [@slater2025, p. 4]. **Method:** the same task, models of similar sizes, with and without the test result handed back to the model. **Threat:** models change every few months, and the measurement ages before publication. **What would change the conclusion:** if handing the test error back to the model brings violations down to zero, the subject stops being the quality of the model and becomes the existence of the test.
:::

## What to take to the next design review
1. Ask which piece of the system would be useful on its own. Without an answer, there is no centre to protect.
2. Replace "in case the database changes" with a need that exists today.
3. Look for the path, and not only the direct arrow.
4. Check arguments, return value, exceptions and annotations.
5. Ask for a reason for each dividing line and for each name on the allowed list.
6. Design the port around the use case and count the queries.
7. Fit the ratchet before you start cleaning, and write the rule in the error message.
