# ideia
## A pattern is an argument with a shape at the end
The word came from outside computing. Christopher Alexander introduced patterns in the architecture of buildings in 1974, and twenty years later the work of Gamma and colleagues brought the idea to program design [@khomh2018]. On the journey, what became famous was the drawing: boxes, arrows and a name. The drawing is the part that decides least.

::: definicao Pattern and pressure
A **design pattern** is an argument in four parts: a *context*, a *problem* that keeps coming back in it, the *forces* that pull the solution in different directions and a *shape* that balances them, with its consequences. The **pressure** is the evidence that the forces exist in your program today: a case that has arrived, a supplier that does not comply, an environment that demands another object.
:::

Without the pressure, the shape still works. That is why no tool reports a pattern used without a reason: what is missing is the first half of the argument.

The three patterns of this lesson answer pressures of different kinds, and it is worth stating precisely **what varies** in each:

| Pattern | What varies | Who chooses | What stays still |
|---|---|---|---|
| strategy | one part of the calculation | the caller | the calculation around it |
| adapter | the interface of something you do not control | the supplier | the interface your code already uses |
| factory | which object exists | the configuration or the environment | the code that uses the object |

## The same idea, three levels of visibility
In 1996, Peter Norvig showed that the size of a pattern depends on the language. He separated three levels. The **invisible** pattern is so much part of the language that nobody notices it. The **informal** one is a recipe in prose, rewritten at each use. The **formal** one is code you call [@norvig1996, p. 7]. Of the 23 patterns in the classic book, he counted 16 with a qualitatively simpler implementation in Lisp or Dylan than in C++, at least for some uses [@norvig1996, p. 9]. Strategy is among those that become simpler when functions are values, and abstract factory among those that become simpler when classes are values [@norvig1996, p. 10].

Python is on that side. The lesson's `charge(fare, price)` is the whole of strategy, and `{"test": FakeCard}` is almost a whole factory. Anyone who translates into Python a diagram made for C++ writes classes the language does not ask for.

Hannemann and Kiczales ran the test in another direction. They rewrote the 23 patterns in AspectJ, an extension of Java, and saw better modularity in 17. The interest lies in which ones did not improve: abstract factory and factory method were among those that gained nothing, because ordinary Java already handled them well with inheritance [@hannemann2002, p. 6 to 8]. What is a pattern in one language is a feature in another, and the list changes with the feature.

::: debate What is left of a pattern once the language absorbs it?
**Almost nothing, on the code side.** Jeremy Gibbons argues that describing patterns only in prose and pictures shows a lack of expressiveness in current languages. With functions that take functions and programs parameterised by the shape of the data, the code of some patterns becomes a library [@gibbons2006, p. 1].

**The other half remains.** Gibbons himself acknowledges that there is more to a pattern: the motivation, the examples, the trade-offs, the story behind it. His technique reaches only the side that fits in code, and he did not see how to include the patterns that create objects, such as factory [@gibbons2006, p. 8].
:::

The two positions speak of different halves of the argument. The *shape* of strategy disappears in Python. The *decision* to take the fare out of `charge` still has to be made by someone, and no library says whether the next fare will come.

## Relatives with the same face
**Adapter and decorator** wrap one object in another. The adapter changes the interface and keeps the service. The decorator keeps the interface and adds service. If your adapter has started to log, retry and measure, it has become both.

**Adapter and facade** stand in front of something else. The adapter obeys an interface that *already exists* in your code. The facade invents a new, shorter one.

**Strategy and a yes-or-no option** both vary behaviour through a parameter. The option chooses among behaviours the function already knows. The strategy hands over one it does not know. The lesson [aula:abstracao] shows what happens when options pile up.

**Factory and contract.** Deciding that the rule depends on a contract, and not on the concrete card, is the subject of [aula:inverter]. The factory deals with what is left: someone, somewhere, has to write the name of the concrete class. When that place is the edge of the whole program, the conversation moves to [aula:hexagonal].

# imagine
The plug adapter is right about the motive: nobody buys one before the trip. It is also right about the place, because it sits between two things you cannot change, the wall and the appliance.

It misleads on one point. An ordinary travel adapter changes the **fit** and lets the **voltage** through. The pin goes in, and an appliance made for 110 volts receives 230. The error in the lesson, `debit_pence(6)`, is the same: the call fits, and the quantity is wrong. A code adapter has to convert both, and only the absence of the first shows at once.

The analogy also hides strategy and factory. Choosing the fare is more like changing the blade of a food processor. Deciding which card to create is more like the hotel reception that hands you the right key. One picture alone does not serve all three.

# preveja
## Nobody expects a factory
Twelve programmers were given a blank page and asked to create an email with any interface they cared to imagine. All twelve wrote a constructor. None used a factory, or said they had thought of one [@ellis2007, p. 6]. When the ready-made interface required a factory, seven of the ten who reached that task first tried the constructor that did not exist [@ellis2007, p. 6].

The time matched the surprise. With objects about nothing in particular, creating one through a factory took 7 minutes and 10 seconds (median), against 1 minute and 20 through a constructor [@ellis2007, p. 6]. With two real classes from the Java library, the one you can only obtain through a factory took on average 20 minutes and 5 seconds, against 9 and 31. Five of the twelve did not finish, all because of it [@ellis2007, p. 7].

The most instructive detail came at the end. Asked which example was *better*, six chose the factory one and five the constructor one. Among the six, four reasoned that whoever made the library must know more than they did [@ellis2007, p. 9]. Complexity was read as a sign of quality, even by people who had only a moment before tripped over it.

These are twelve people, on short tasks, with a library full of other difficulties. In a third task, finding a defect, there was no significant difference between factory and constructor [@ellis2007, p. 6]. The study measures those who **use** an interface for the first time, not those who maintain it. For your `create_card`, the lesson is small and useful: put the function's name where people would look for the constructor, and make the error message say what exists.

## The guess about what becomes cheap
The second common guess is "with strategy, change became cheaper". Cheaper for *which* change? Philip Wadler gave the picture that settles the doubt: a table in which cases are rows and operations are columns. When the program is organised by functions, adding a column costs little, and adding a row forces you to touch every function. When it is organised by classes, it is the other way round [@wadler1998].

```svg alt="Table with three cases already written, adult, student and senior, and two operations, charge and receipt. A new row, Sunday, in purple, adds two cells; a new column, explain, in yellow, adds three" legenda="Each cell is a piece somebody has to write. With `if`, the code is grouped by column, and the purple row scatters the work. With classes, it is grouped by row, and the yellow column does the scattering."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="226" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">operations</text><text x="146" y="44" font-size="15" fill="#e6edf3" text-anchor="middle">charge</text><text x="228" y="44" font-size="15" fill="#e6edf3" text-anchor="middle">receipt</text><text x="344" y="44" font-size="15" fill="#facc15" text-anchor="middle">explain</text><text x="94" y="76" font-size="15" fill="#e6edf3" text-anchor="end">adult</text><rect x="108" y="54" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="190" y="54" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="300" y="54" width="88" height="32" rx="5" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="344" y="76" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="94" y="116" font-size="15" fill="#e6edf3" text-anchor="end">student</text><rect x="108" y="94" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="190" y="94" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="300" y="94" width="88" height="32" rx="5" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="344" y="116" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="94" y="156" font-size="15" fill="#e6edf3" text-anchor="end">senior</text><rect x="108" y="134" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="190" y="134" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="300" y="134" width="88" height="32" rx="5" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="344" y="156" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="94" y="210" font-size="15" fill="#c084fc" text-anchor="end">Sunday</text><rect x="108" y="188" width="76" height="32" rx="5" fill="#3a2a4d" stroke="#c084fc" stroke-width="2" /><text x="146" y="210" font-size="18" fill="#c084fc" text-anchor="middle" font-weight="700">+</text><rect x="190" y="188" width="76" height="32" rx="5" fill="#3a2a4d" stroke="#c084fc" stroke-width="2" /><text x="228" y="210" font-size="18" fill="#c084fc" text-anchor="middle" font-weight="700">+</text><rect x="300" y="188" width="88" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="20" y="252" font-size="15" fill="#c084fc" text-anchor="start">new row: a case</text><text x="20" y="276" font-size="15" fill="#facc15" text-anchor="start">new column: an operation</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" repeatCount="indefinite" path="M108 204H266"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M344 54V166"/></circle></svg>
```

The program counts how many places already written change in each situation.

```python rodar
def touched(form, new, cases, operations):
    if form == "if":
        return operations if new == "case" else 1
    return 1 if new == "case" else cases


print("form      new       places that change (5 cases, 2 operations)")
for form in ["if", "class"]:
    for new in ["case", "operation"]:
        print(f"{form:<9} {new:<9} {touched(form, new, cases=5, operations=2)}")


def cost(form, new_cases, new_operations, cases=5, operations=2):
    total = 0
    for _ in range(new_cases):
        total += touched(form, "case", cases, operations)
        cases += 1
    for _ in range(new_operations):
        total += touched(form, "operation", cases, operations)
        operations += 1
    return total


for future in [(6, 0), (3, 1), (0, 2)]:
    print(future, "if:", cost("if", *future), "class:", cost("class", *future))
```

Read the last three lines as three futures. With six new fares and no new operation, one class per fare wins: 6 places against 12. With no new fare and two new operations (print the receipt, explain the discount), the `if` wins by 2 to 10. Saying "flexible" without saying in which direction does not describe a program.

The count assumes that every place costs the same and ignores the risk of forgetting one. If the language or a test warns you when a case is missing, the places of the `if` become less dangerous.

# rodar
## When it is worth building ahead of the pressure
"Pressure first" can be put into numbers. The model belongs to this lesson and uses the costs that Fowler separates when he discusses presumptive features, especially those of building and of carrying a part that is not needed yet [@fowleryagni].

Today, preparing the variation costs $F$. While the pressure does not arrive, the extra part gets in the way of reading and costs $C$ in all. If you wait and the pressure arrives, preparing later costs $M$. The chance that it arrives is $p$.

- Building now costs $F + C$, whether or not the pressure arrives.
- Waiting costs $pM$ on average.

::: teorema Minimum chance for building ahead
With $M > 0$, building now has the lower expected cost when, and only when,
$$ p > p^* = \frac{F + C}{M}. $$
If $M \le F + C$, waiting is never worse, whatever $p$ is.
:::

::: demonstracao
$F + C < pM$ is equivalent to $p > (F+C)/M$, because $M > 0$. If $M \le F + C$, then $p^* \ge 1$, and no probability is greater than 1.
:::

With $F = 4$ and $C = 2$, which are invented numbers:

```python rodar
def threshold(now, carry, later):
    return (now + carry) / later


print("change later   building ahead pays off if the chance is above")
for later in [4, 6, 8, 12, 24]:
    p = threshold(now=4, carry=2, later=later)
    print(f"{later:>12}   {f'{p:.0%}' if p < 1 else 'never'}")
```

The second sentence of the theorem is the most useful. For strategy in Python, $M$ is almost equal to $F$: replacing an `if` of two cases with a dictionary of functions takes the same work today or six months from now. So $M \le F + C$, and the argument about guessing the future ends before it starts. **When changing later costs almost the same, there is nothing to bet on.**

The opposite case exists. If `debit_pence` is called in forty files, putting in an adapter later is a migration ([aula:paralela]), and $M$ is several times $F$. An interface published for other teams has an even larger $M$. That is why the same team can, consistently, refuse a presumed strategy and accept an adapter at the border with a supplier.

The model leaves out risk: it compares averages. A team that could not bear to pay $M$ in a bad week may prefer to pay $F + C$ even with $p < p^*$, like someone who pays for insurance.

## What the first experiment measured
In 1997, Prechelt and colleagues gave 29 professionals programs in two versions. One used patterns. The other solved the same problem more directly, without the flexibility that most tasks did not call for. It is this lesson's question, in the laboratory [@prechelt2001, p. 1135].

| Task | With pattern (min) | Direct (min) | Who won |
|---|---|---|---|
| observer: show one more display, before the course | 46.6 | 18.5 | direct |
| observer: the same task, after the course | 20.0 | 16.2 | direct |
| observer: accept new displays while the program runs | 15.3 | 21.4 | pattern |
| visitor: evaluate the formula, after the course | 42.4 | 29.5 | direct |
| decorator: add a function to the channel | 28.8 | 46.2 | pattern |
| decorator: create a channel with two functions | 6.4 | 3.0 | direct |
| abstract factory: add a type of output | 37.5 | 32.0 | inconclusive (p = 0.10) |

The numbers come from pages 1138 to 1142 [@prechelt2001, p. 1138 to 1142]. In observer, a program notifies several displays when a piece of data changes. In visitor, each new operation becomes an object that travels through the data. In decorator, each extra function is an object that wraps the channel.

```svg alt="Bars in minutes for five tasks, with a pattern and in the direct version: 46.6 and 18.5; 20.0 and 16.2; 15.3 and 21.4; 28.8 and 46.2; 6.4 and 3.0" legenda="Average minutes in the 1997 experiment: a shorter bar is better, and the value in bold is the winner. The pattern wins when the task uses the flexibility it offers and loses on tasks that do not use it."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="20" y="12" width="16" height="14" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="42" y="24" font-size="15" fill="#e6edf3" text-anchor="start">with pattern</text><rect x="200" y="12" width="16" height="14" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2" /><text x="222" y="24" font-size="15" fill="#e6edf3" text-anchor="start">direct version</text><text x="20" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">observer, before the course</text><rect x="20" y="62" width="298.24" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="326.24" y="74" font-size="15" fill="#6aaeff" text-anchor="start">46.6</text><rect x="20" y="79" width="118.4" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="146.4" y="91" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">18.5</text><text x="20" y="114" font-size="15" fill="#a9b7c6" text-anchor="start">observer, after the course</text><rect x="20" y="120" width="128" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="156" y="132" font-size="15" fill="#6aaeff" text-anchor="start">20.0</text><rect x="20" y="137" width="103.68" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="131.68" y="149" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">16.2</text><text x="20" y="172" font-size="15" fill="#a9b7c6" text-anchor="start">observer, displays at run time</text><rect x="20" y="178" width="97.92" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="125.92" y="190" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">15.3</text><rect x="20" y="195" width="136.96" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="164.96" y="207" font-size="15" fill="#facc15" text-anchor="start">21.4</text><text x="20" y="230" font-size="15" fill="#a9b7c6" text-anchor="start">decorator, new function</text><rect x="20" y="236" width="184.32" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="212.32" y="248" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">28.8</text><rect x="20" y="253" width="295.68" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="323.68" y="265" font-size="15" fill="#facc15" text-anchor="start">46.2</text><text x="20" y="288" font-size="15" fill="#a9b7c6" text-anchor="start">decorator, create the channel</text><rect x="20" y="294" width="40.96" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="68.96" y="306" font-size="15" fill="#6aaeff" text-anchor="start">6.4</text><rect x="20" y="311" width="19.2" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="47.2" y="323" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">3.0</text></svg>
```

The first two rows alone are worth the study. The same pattern, the same task: before the course, those who were given observer took two and a half times as long as with the direct version. After a short course, the disadvantage fell to 23%. The cost of a pattern depends on **who reads it**, and part of that cost is paid in training.

The third row is the pressure arriving. When the task asked for exactly the flexibility the pattern offered, the pattern won. The authors call that task unfair, and rightly [@prechelt2001, p. 1139].

The last row is the closest to this lesson's factory, and it teaches least: the difference may be chance.

## What changed when it was repeated
The 1997 experiment was done on paper. Vokáč and colleagues repeated it with 44 paid professionals, from several companies, in a real programming environment [@vokac2004, p. 51]. Some results turned round.

- **Observer** stopped getting in the way. Before the course, almost the whole difference was due to one person. After it, the group with the pattern took 48% less time, and on the second task, 72% less [@vokac2004, p. 77 and 78].
- **Visitor** did worse than in the original. Most people did not even use it: 3 of 12 before the course, 4 of 10 after. On the second task, only 6 of 21 solutions were correct or nearly so [@vokac2004, p. 80 and 81].
- **Decorator** confirmed its advantage, with better correctness before the course and 49% less time after it [@vokac2004, p. 82].
- **Abstract factory** still made no great difference [@vokac2004, p. 87].

Their conclusion fits in one sentence: no pattern is good or bad in general; there is what suits the problem and the people [@vokac2004, p. 50].

A third round, at four universities, looked for what explained the disagreements. Bringing together 126 participants, Krein and colleagues concluded that decorator is preferable to the simpler solution in maintenance **as long as** the maintainer already knows something of the pattern [@krein2015]. The variable missing from the question "do patterns help?" was the reader.

# linhas
## Swapping the `if` for a function is moving between two spellings of the same thing
Line 5 asks for the kind, and line 10 applies what it was given. They look like different ideas. They are two representations of the same information, and there is a mechanical procedure that leads from one to the other in both directions.

John Reynolds described the outward trip in 1972, while studying interpreters. Do you want to remove functions used as values? Replace each one with a record that holds the variables it depends on, and write an `apply` function that looks at the record and does what the function would have done [@reynolds1998, p. 376 and 377]. He called the result a *defunctionalised* program [@reynolds1998, p. 378]. Danvy and Nielsen took the technique up again almost thirty years later and describe it like this: each anonymous function becomes a data constructor, and each use of it becomes an analysis of cases [@danvy2001, p. 4].

The program shows three fares in both forms.

```python rodar
from dataclasses import dataclass


def discount(amount):
    return lambda price: price - amount


def half(price):
    return price / 2


@dataclass(frozen=True)
class Half:
    pass


@dataclass(frozen=True)
class Discount:
    amount: int


def apply(fare, price):
    match fare:
        case Half():
            return price / 2
        case Discount(amount):
            return price - amount
    raise ValueError(f"unknown fare: {fare}")


pairs = [(half, Half()), (discount(1), Discount(1)), (discount(3), Discount(3))]
for function, data in pairs:
    assert all(function(p) == apply(data, p) for p in range(100))
    print(data, function(6), apply(data, 6))
print("data equal:", Discount(1) == Discount(1))
print("functions equal:", discount(1) == discount(1))
```

::: teorema Both forms compute the same
Consider a program in which the fares are functions created at a finite number of places in the code, and which does only three things with them: create, pass on and apply. Replace each place of creation $i$ with a record $(i, w)$, where $w$ holds the values of the free variables at that moment, and each application $t(v)$ with $\mathit{apply}(t, v)$, with one case per place of creation containing the original body. The new program produces the same results, provided the captured variables do not change afterwards.
:::

::: demonstracao
Throughout both runs, maintain this relation: where the first has the function created at place $i$ with variables $w$, the second has the record $(i,w)$; all other values are equal. It holds at the start, because there are no fares yet. Creating preserves the relation by construction. Passing on copies the value in both. Applying runs, in the first, body $i$ with $w$ and the argument; in the second, `apply` chooses case $i$ and runs the same body with the same $w$, which has not changed, and the same argument, with related results. By induction on the number of steps, the relation holds to the end, and what is printed, which contains no fares, coincides.
:::

The technique is Reynolds's; the proof, for this restricted case, was written for the lesson. The practical value lies in what changes **outside** the result:

| | Function | Record with `apply` |
|---|---|---|
| a new fare | appears in any file | requires opening `apply` |
| compare, store, send over the network | not directly possible | they are data |
| list every fare | nobody knows which exist | they are in one place |
| forget a case | does not apply | possible |

The last two lines of the output show the second row of the table: two `Discount(1)` are equal, and two functions with the same body are not. A cooperative that needs to **store in the database** which fare was charged needs the record, or a name, and not the function. The choice between `if` and strategy is the choice between a closed set and an open one, and each side has an advantage.

## The adapter is a square that has to close
The fix in the lesson multiplies by 100 and rounds. Is it right? To answer, you have to say what "right" means.

::: definicao Correct adapter
Let $T$ be the translation from old values to new ones (pounds to pence). The adapter is correct when, for every sequence of calls that the old interface accepts, translating and then running on the new object leads to the same state as running on the old one and then translating. And what the old interface refused, the adapter refuses too, with the error the caller already knows.
:::

```svg alt="Square of four states: at the top, the old card goes from 20 to 14 pounds when 6 is debited; at the bottom, the new one goes from 2,000 to 1,400 pence when 600 is debited; vertical arrows multiply by 100" legenda="There are two paths from the top left corner to the bottom right. The adapter is correct when both arrive at the same place, for every balance and every amount."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="20" y="20" width="130" height="58" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="85" y="45" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">old</text><text x="85" y="66" font-size="15" fill="#6aaeff" text-anchor="middle">balance £20</text><rect x="250" y="20" width="130" height="58" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="315" y="45" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">old</text><text x="315" y="66" font-size="15" fill="#6aaeff" text-anchor="middle">balance £14</text><rect x="20" y="170" width="130" height="58" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="85" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">new</text><text x="85" y="216" font-size="15" fill="#34d399" text-anchor="middle">2,000 pence</text><rect x="250" y="170" width="130" height="58" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="315" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">new</text><text x="315" y="216" font-size="15" fill="#34d399" text-anchor="middle">1,400 pence</text><path d="M150 49H238" stroke="#a9b7c6" stroke-width="2.5" fill="none" /><path d="M248 49l-12-6v12z" fill="#a9b7c6"/><text x="200" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">debit 6</text><path d="M150 199H238" stroke="#a9b7c6" stroke-width="2.5" fill="none" /><path d="M248 199l-12-6v12z" fill="#a9b7c6"/><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">debit 600</text><path d="M85 78V158" stroke="#facc15" stroke-width="2.5" fill="none" /><path d="M85 168l-6-12h12z" fill="#facc15"/><text x="95" y="128" font-size="15" fill="#facc15" text-anchor="start">× 100</text><path d="M315 78V158" stroke="#facc15" stroke-width="2.5" fill="none" /><path d="M315 168l-6-12h12z" fill="#facc15"/><text x="305" y="128" font-size="15" fill="#facc15" text-anchor="end">× 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M85 78V199H248"/></circle><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M150 49H315V168"/></circle></svg>
```

The definition has three obligations, and only the first is usually remembered: name, **value** and **refusal**. Start with the value. Whoever wrote `int(price * 100)` instead of `round` has a defect that hardly any casual test catches.

```python rodar
def cut(price):
    return int(price * 100)


def round_off(price):
    return round(price * 100)


def wrong(convert, up_to):
    return [p / 100 for p in range(up_to + 1) if convert(p / 100) != p]


for convert in [cut, round_off]:
    found = wrong(convert, 10_000)
    print(convert.__name__, len(found), "wrong; the first ones:", found[:4])
```

Of 10,001 amounts up to 100 pounds, 573 lose a penny with the cut, and the first is 0.29. The reason is that 0.29 has no exact binary representation: the product falls slightly below 29, and `int` cuts. With `round`, none is wrong. Ten thousand examples are still not all of them; this sum covers the rest.

::: teorema Rounding gives back the right pence
Let $c$ be an integer between 0 and $2^{50}$ and let $x$ be the 64-bit floating-point number closest to $c/100$. Then `round(x * 100)` is exactly $c$.
:::

::: demonstracao
In 64-bit floating point, each operation rounds with a relative error of at most $u = 2^{-53}$. So $x = \frac{c}{100}(1+\delta_1)$, and the computed product is $y = 100x(1+\delta_2) = c(1+\delta_1)(1+\delta_2)$, with $\lvert\delta_1\rvert, \lvert\delta_2\rvert \le u$. The error is
$$ \lvert y - c\rvert \le c(2u+u^2) \le 2^{50}(2^{-52}+2^{-106}) = 2^{-2} + 2^{-56} < \frac{1}{2}. $$
The integer closest to $y$ is $c$. For $c = 0$, everything is zero.
:::

The hypothesis matters: $x$ is *one* amount converted once. If the value arrives as a sum of many instalments in floating point, the errors accumulate and the guarantee is gone. The remedy is to keep money in whole pence or in decimal, and to leave the conversion to the edge.

## What types do not see: the order of the calls
A newer card asks for the session to be opened before debiting. Name and unit are right, and something is still missing.

```python rodar
class NewCard:
    def __init__(self):
        self.is_open = False
        self.statement = []

    def open(self):
        self.is_open = True

    def debit_pence(self, pence):
        if not self.is_open:
            raise RuntimeError("session closed")
        self.statement.append(pence)

    def close(self):
        self.is_open = False


class OnlyTranslates:
    def __init__(self, new):
        self.new = new

    def debit(self, price):
        self.new.debit_pence(round(price * 100))


class TranslatesAndOrders(OnlyTranslates):
    def debit(self, price):
        self.new.open()
        try:
            super().debit(price)
        finally:
            self.new.close()


for Adapter in [OnlyTranslates, TranslatesAndOrders]:
    new = NewCard()
    try:
        Adapter(new).debit(6)
        print(Adapter.__name__, new.statement, "open:", new.is_open)
    except RuntimeError as error:
        print(Adapter.__name__, "failed:", error)
```

Yellin and Strom studied this case. They add constraints of order to the interface, which they call a *protocol*, and show that comparing protocols discovers a class of errors that the type system alone does not find. They also define what a well-formed adapter is and generate adapters from a description of how the two interfaces correspond [@yellin1997].

The `finally` in the second adapter is part of its correctness: without it, a charge that fails leaves the session open, and the next call meets a state the old interface never produced. The question for reviewing an adapter is: *which states does the new object have that the old one did not?* Each of them needs an owner, and the owner is the adapter.

## The factory keeps a list, and the list may be incomplete
The `CARDS` dictionary in the solution is a closed set: whoever opens the file sees them all. The open version lets each class sign itself up.

```python rodar
FACTORIES = {}


def factory(name):
    def keep(cls):
        if name in FACTORIES:
            raise ValueError(f"repeated name: {name}")
        FACTORIES[name] = cls
        return cls

    return keep


def create(name):
    if name not in FACTORIES:
        raise ValueError(f"unknown: {name}; there is {sorted(FACTORIES)}")
    return FACTORIES[name]()


@factory("street")
class Card:
    pass


print(type(create("street")).__name__)
try:
    create("test")
except ValueError as error:
    print(error)


@factory("test")
class FakeCard:
    pass


print(type(create("test")).__name__)
```

The behaviour of the last part is what matters. `test` did not exist, and came to exist when the line with `@factory("test")` was *executed*. In a real project, that line is in another file, and the file has to be imported by someone. If nobody imports it, the class is written, reviewed and off the list. That is why the error message shows what is there: it is the only clue.

The trade is the same as with the fares. The handwritten dictionary forces you to edit a file and shows everything. The automatic registry forces no editing and depends on an invisible effect. The lesson [aula:explicito] deals with that preference. For two cards, the dictionary wins. The registry starts to be worth it when those who add cases cannot touch your code, as in a system of extensions.

# quebre
## Three strategies that became one
Anyone who discovers that a fare is a function soon wants to create several in a loop.

```python rodar
fares = {}
for name, discount in [("senior", 6), ("student", 3), ("sunday", 1)]:
    fares[name] = lambda price: price - discount
print({name: charge(6) for name, charge in fares.items()})


def with_discount(discount):
    return lambda price: price - discount


for name, discount in [("senior", 6), ("student", 3), ("sunday", 1)]:
    fares[name] = with_discount(discount)
print({name: charge(6) for name, charge in fares.items()})
```

In the first version, all three fares charge 5. The functions do not keep the *value* of `discount`: they keep access to the variable, and by the time they are called the loop has finished with 1. It is the hypothesis of the theorem, "the captured variables do not change afterwards", violated. The fix creates one function for each turn, with a variable of its own. No error appears, and a test that checks only the last fare passes.

## A missing adapter cost a spacecraft
In September 1999, the Mars Climate Orbiter was lost on arrival at Mars. The program that calculated the effect of small manoeuvres delivered the impulses in pound-force seconds. The navigation program read them as newton seconds, which was what the interface document had agreed. The effect was underestimated by a factor of 4.45 [@nasa1999, p. 16].

The board that investigated named the use of the wrong unit in the file as the root cause [@nasa1999, p. 7]. The detail that matters for this lesson: **the interface was written down, and correct**. The format fitted, the numbers were plausible, and nothing in the file stated the unit. The recommendation was to verify the consistent use of units and to audit compliance with the specification in all the data exchanged [@nasa1999, p. 16].

It would not be honest to say that an adapter would have saved the mission. The board listed other contributing causes, among them an error in modelling the changes of velocity that went unnoticed and a correction manoeuvre that was not performed [@nasa1999, p. 7]. What the case shows is that the hard part of the adapter is the meaning, and that it deserves a test with a value known on both sides.

## The stand-in that accepts what the real one refuses
The factory in the lesson hands over a fake card in tests. The fake is a second implementation of the same contract, and it can drift.

```python rodar
class Real:
    def __init__(self):
        self.total = 0

    def debit(self, price):
        if price <= 0:
            raise ValueError("price must be positive")
        self.total += round(price * 100)


class LooseFake:
    def __init__(self):
        self.total = 0

    def debit(self, price):
        self.total += round(price * 100)


def honours(Card):
    card = Card()
    card.debit(6)
    if card.total != 600:
        return "wrong total"
    for bad in [0, -6]:
        try:
            card.debit(bad)
            return f"accepted {bad}"
        except ValueError:
            pass
    return "keeps the agreement"


for Card in [Real, LooseFake]:
    print(Card.__name__, "->", honours(Card))
```

The fake accepts a debit of zero. Every test passes with it, and the error appears in the street. The fix is to run the **same** set of checks against both classes, which is the subject of [aula:substituir]. Without that, a test factory is an organised way of testing another program.

## Do patterns reduce defects? It depends which, and the cause is not proved
In the same thesis in which he repeated the experiment, Vokáč followed a commercial C++ product of 500 thousand lines for three years and compared, week by week, the classes that took part in patterns with the rest [@vokac2004, p. 139].

| Pattern | Odds ratio of a defect | 95% interval |
|---|---|---|
| factory | 0.63 | 0.51 to 0.77 |
| template method | 0.72 | 0.52 to 1.00 |
| observer | 1.55 | 1.26 to 1.91 |

The values are on page 161 and already allow for the size of the class [@vokac2004, p. 161]. Classes linked to a factory had fewer defects. It is tempting to read "use a factory and have fewer defects", and the author warns that correlation does not guarantee cause [@vokac2004, p. 160]. His explanation goes another way: factory is used in pieces that are more compact and less bound to each other, and observer in central, complicated ones [@vokac2004, p. 139]. The pattern would be a **sign** of the kind of code, not a remedy.

There is a contradiction inside the thesis itself, and the author points to it: observer did well in the experiment and badly in the product [@vokac2004, p. 35]. Both results may be true. In the laboratory, the program had 441 lines. In the product, the same pattern linked large parts of the system.

## Experts do not think they help with everything either
Khomh and Guéhéneuc asked 20 people with long experience to assess the effect of each pattern on quality [@khomh2008, p. 6]. The table shows the share who answered "positive" for the patterns of this lesson.

| Pattern | Extend | Reuse | Understand |
|---|---|---|---|
| strategy | 77% | 42% | 69% |
| adapter | 50% | 67% | 50% |
| abstract factory | 100% | 46% | 38% |
| factory method | 73% | 60% | 45% |

The numbers are from tables 4 to 6 [@khomh2008, p. 10 to 12]. Everyone sees a gain in extension from abstract factory, and little more than a third sees a gain in understanding. It is the same picture as Ellis's experiment, by another route. These are the opinions of a few people, and each cell has fewer than twenty answers.

Cheng Zhang's thesis heard from more people: 206 usable responses, mostly from experienced people, together with a mapping of 20 primary studies [@zhang2011, abstract]. The thesis set the promises made on behalf of patterns against the evidence. There was support for "they give a common vocabulary" and "they encourage good practice". There was none for "they improve novices' skills". For "they increase productivity and quality", the studies contradict one another [@zhang2011, p. 200]. Only a few people had used patterns in the maintenance phase [@zhang2011, p. 200], which is precisely where the promise of flexibility would have to show.

::: debate When in doubt, pattern or direct code?
**Pattern.** Prechelt and colleagues, after finding results in both directions, recommend the pattern as the default choice when there is no clear reason against it, because unexpected requirements appear often [@prechelt2001, p. 1143].

**With caution.** Khomh and Guéhéneuc conclude that patterns may get in the way of maintenance and should be used with care [@khomh2008, p. 1].

**It depends on who will maintain it.** Vokáč and Krein point to the reader's knowledge as the deciding variable [@vokac2004, p. 93; @krein2015].
:::

This lesson takes the third position and adds the sum: when putting it off costs little, the default choice is direct code. Prechelt's recommendation was born of programs in C++, where turning a `switch` into classes later is expensive. In Python, for strategy, it costs little. That is an inference of this lesson, and none of the experiments tested it.

## Seventeen comments about an `if`
When experts disagree in a table, the disagreement is data. In a code review it becomes a relationship between two people, and one of them has often been there longer. The lift maintenance company in this story is invented.

Vicente has been on the team for a year. He sends 38 lines for review: a lift tells the control room when there is a problem with the door or the motor, and an `if` chooses the message. Dalila, with twelve years' experience, comments: "this calls for a strategy, with a factory". Vicente asks whether it is needed. She answers: "it's the right way". Other comments follow: a variable name, the order of the methods, quotation marks.

That makes 17 comments in six days. Vicente redoes it all, and the code now has 112 lines. A third colleague joins in: "why so many classes for two cases?". Vicente thinks of dropping the change. A lift with a faulty door still reports by telephone.

### What each brought to the conversation
Dalila once maintained a C++ program with forty cases in a `switch`. Each new type took a week and broke another. Her comment is a memory, written as a law. Vicente wants to see the change go live, and doesn't know whether disagreeing will look like arrogance. He obeyed what he didn't understand, and the team lost the question he had.

Pavlína Wurzel Gonçalves, Gül Çalıklı and Alberto Bacchelli interviewed 22 people about conflict in review. All but one had been through some [@goncalves2022, p. 12 of the arXiv version]. A significant part was about readability and style, and one person described colleagues who treat their personal taste as if it were the whole company's [@goncalves2022, p. 13 of the arXiv version]. Experience creates hierarchy: beginners tend to accept, and those with more years can become rigid. New knowledge gets lost that way [@goncalves2022, p. 19 and 20 of the arXiv version].

The same study blocks the hasty conclusion that conflict is a defect. Several people described it as useful, and one recalled that a review with no tension at all may also be a review that never happened [@goncalves2022, p. 12 of the arXiv version]. These are interviews, with people the authors reached through their own network. They show what exists, and not how often.

### One question separates taste from reason
The question is: **which case, today or already scheduled, goes wrong with the code as it is?**

| Comment | Case that goes wrong | Where it goes |
|---|---|---|
| use strategy and factory | none: the control room expects no new type this year | noted down, with the trigger "third type" |
| change quotation marks and method order | none | goes to the automatic formatter, and nobody comments on it again |
| the `else` treats any other type as motor | a notice of type `cable` calls out the wrong team | fix now |

The third row was among the 17 comments, in the same tone as the rest. It was the only defect, and Dalila saw it. **The taste hid the finding.** Vicente answered the quotation marks and missed the `else`.

The lesson's sum closes the first row. In Python, creating the variation later costs almost the same as now. So waiting is never worse. Dalila wasn't wrong about the past: in the C++ program, changing later was expensive. What changed was $M$.

### The agreement, and what is lost with it
The team adopts three labels for comments: **blocks**, with the case that goes wrong; **suggestion**, with the reason; **taste**, which nobody has to answer. Only the first keeps the change out.

There is a cost, and Dalila names it: "sometimes I know there'll be trouble and I can't say what". Experience arrives first as unease. If only what comes with a ready case counts, part of that knowledge is left out. So the suggestions need to be read aloud once a week, with her telling the story of the `switch`. And Vicente loses a shelter: he can no longer say he changed it because he was told to.

::: exercicio Answer without giving in or picking a fight
You received "this calls for a strategy, it's the right way" from someone more experienced. You see no reason for it and you may be wrong. Write the reply, in up to five sentences.
:::
::: solucao
One version: "I want to understand the case you have in mind. Today there are two types, and the control room expects no other this year. By my estimate, swapping later takes two hours, the same as now. If you have seen this grow in a way I can't picture, tell me, because it changes the decision. If not, I'll leave the `if` and note that a third type calls for the swap."

**Marking, from 0 to 5.** Asks for the case before disputing it (1). Brings a fact and an estimate, and not another preference (2). Says what would change their mind (1). Proposes an ending with a trigger, so the subject doesn't come back every week (1). "I prefer it this way" scores nothing, and so does "fine, I'll change it": in both cases nobody learned the reason.
:::

**One step up.** A principal reads her own comments for the month and counts how many came with a case. It is an uncomfortable number, and hers alone. Mateus, who leads the department, displayed the average number of comments per review as a sign of care. Dalila had the highest average. He asked for volume and got volume, with the only defect lost inside it, while the door notice waited six days.

## Patterns age too
Over the years, a well-applied pattern gathers methods and links that are not part of it. Isaac Griffith calls this *design pattern grime* and ran seven experiments with 26 forms of it, on 16 types of pattern, measuring the effect on maintainability and technical debt [@griffith2021, abstract]. In general, the more grime, the higher the estimated debt, with exceptions by type [@griffith2021, p. 279 and 280].

The author himself reports the most important limit. The grime was *injected* by a program, and a comparison with real systems revealed a distance between what is injected and what happens [@griffith2021, abstract]. The measures also come from a quality model, and not from hours of work.

::: limite What remains to be known
The experiments used tasks of minutes or a few hours, on programs of a few hundred lines. No source read for this lesson measured strategy or adapter on its own in a controlled experiment. What is said here about those two rests on expert opinion, on the model and on the proofs, and not on measured maintenance time.
:::

# agora
The exercises get harder as you go. Try each one before opening the solution.

::: exercicio Which pressure?
For each situation, say whether there is pressure, which pattern answers it and what you would do today.
1. The health centre sends reminders by text message. Management "may one day" want email.
2. The choir receives its list of singers in a spreadsheet with the columns in another order and dates in the American format. The spreadsheet comes from another institution.
3. The library system has to write to disk in production and to memory in tests.
4. The repair shop works out labour in four ways, and each branch asks for a new one every two months.
:::

::: solucao
1. There is no pressure. A `send_reminder` function that talks to the text service will do. If email comes, the change costs little.
2. There is: a format you do not control. Adapter, with name, **value** (the date!) and refusal. Test with 3 April, on which swapped day and month go through without an error.
3. There is: the object depends on the environment. Factory, or even less: create the object at the program's entrance and pass it as an argument.
4. There is: new cases at a steady pace, requested by different people. Strategy with functions in a dictionary.
:::

::: exercicio Fill in the table
A program has 4 means of payment and 3 operations (charge, refund, print). (a) How many cells does Wadler's table have? (b) In an organisation with `if`, how many places already written change when you add a means of payment? And in one with classes, when you add an operation? (c) What can a test check so that no cell is forgotten?
:::

::: solucao
(a) $4 \times 3 = 12$.
(b) With `if`, 3: once in each operation. With classes, 4: one method in each class.
(c) A test goes through every pair of means and operation and checks that none falls into the "unknown" case. It does not say whether the cell is right, and it does say whether it exists. It is cheap and covers the most common mistake of both organisations.
:::

::: exercicio Before or after?
Preparing an adapter today costs 3 days. Carrying it unused costs 1 day per year, and the decision will be reviewed in 2 years. If the supplier changes and there is no adapter, the migration costs 20 days. (a) What chance of a change within 2 years justifies building now? (b) And if the code already calls the supplier in a single place, and the migration would cost 4 days?
:::

::: solucao
(a) $p^* = (3 + 2)/20 = 25\%$.
(b) $M = 4 \le 5 = F + C$. Waiting is never worse. Calling the supplier in a single place has already given almost all the benefit, with no class at all. This is a frequent way out: reduce $M$ instead of betting on $p$.
:::

::: exercicio The adapter on the way back
The new card returns the balance in pence, and the old code expects `balance()` in pounds, with `InsufficientFunds` when there is not enough money. In that case the new one returns `-1`. List the adapter's obligations and point to the one that a happy-path test does not catch.
:::

::: solucao
On the way in: name, and value times 100, with `round`. On the way back: divide by 100 and turn `-1` into `InsufficientFunds`. The dangerous one is the last. Without it, the adapter returns `-0.01`, which is a number, travels on and can be added to a total. A special value that fits the type of the normal result is invisible to those who do not know about it. The test that catches it is the one that provokes a lack of funds in the new object.
:::

::: exercicio When classes win (qualifying-exam level)
There are $n \ge 2$ cases and $m \ge 1$ operations. Each future change is a new case with probability $q$ and a new operation with probability $1-q$. In the organisation with `if`, a new case touches $m$ places and a new operation touches 1. In the organisation with classes, 1 and $n$. (a) Find the value of $q$ at which the two are equal for the next change. (b) What happens when $m = 1$? (c) Is the lesson's decision, functions in a dictionary for a single operation, wrong?
:::

::: solucao
(a) The expected cost with `if` is $qm + (1-q)$ and with classes it is $q + (1-q)n$. Classes win when $q(m-1) > (1-q)(n-1)$, that is,
$$ q > q^* = \frac{n-1}{n+m-2}. $$

(b) With $m=1$, $q^* = 1$. Counting places **never** favours classes: with a single operation, a new case also touches one place in the `if`.

(c) The count does not justify the decision, and the decision does not rest on it. The model measures *how many* places change. The cooperative's constraint is *who* changes them: different people request fares almost every month, and with the `if` they all edit the same function, at the risk of one breaking another's. Separating the fares isolates the testing and the review of each. The exercise shows an honest use of a model: it discarded an argument that looked good and forced us to say which one is the real one.

```python rodar
from fractions import Fraction as F


def expected(form, q, cases, operations):
    new_case, new_operation = (operations, 1) if form == "if" else (1, cases)
    return q * new_case + (1 - q) * new_operation


def threshold(cases, operations):
    return F(cases - 1, cases + operations - 2)


for cases, operations in [(5, 1), (5, 2), (5, 5), (3, 8)]:
    q = threshold(cases, operations)
    equal = [expected(f, q, cases, operations) for f in ("if", "class")]
    assert equal[0] == equal[1]
    print(cases, "cases,", operations, f"operations: classes win above {float(q):.0%}")
```
:::

::: experimento A research plan for one afternoon
**Question.** Have your project's extension points been used?

**Method.** List the interfaces, abstract classes, dictionaries of strategies and factories. For each one, count how many production implementations exist today (test ones separately) and, in the history, when the second appeared.

**Measure.** The share with a single implementation, and the time between the creation of the point and the second implementation.

**Threats.** A point with one implementation may exist because of tests, and that is a reason. Points that were removed do not appear in today's count. The history may have started after the project.

**What to do with the result.** The share of points that received a second implementation is an estimate of $p$ for your team. Use it in the sum of the first theorem, in place of the guess.
:::

# lembrar
## Do language models recognise patterns? It depends on what you measure
::: debate Three measures, three pictures
**Pan and colleagues: badly.** They asked language models to say which of 12 patterns was present in files from 48 repositories. The best was right 38.81% of the time overall, with 53.33% in Java and at most 29.73% in Python. Singleton and factory were the most frequent guesses when the model was wrong [@pan2025, p. 2 and 3].

**Pandey and colleagues: well.** They used smaller models to turn Java code into vectors and classified each piece by its most similar neighbours. The best reached a mean F1 of 0.91 [@pandey2025, p. 1].

**Machado and colleagues: generation fails in a fifth of the cases.** In 150 programs requested from three assistants, with patterns for creating objects, the rate of critical failures was 22.67% [@machado2025].
:::

The numbers do not contradict one another, because the tasks are different. In the second study, the classifier had labelled examples from a selected set of Java projects. In the first, the model answered without examples, about files from varied projects. The gap between Java and Python fits Norvig's argument: if strategy in Python is a function passed on, there is less of a drawing to recognise. That is a hypothesis of this lesson, and the authors of the study mention others, such as syntax and exposure in training.

For those who use assistants, the consequence is modest. None of the three studies asked whether the pattern **ought** to be there. An assistant that generates a correct factory for a single product got the shape right and the lesson wrong.

## Open problems
::: aberto The missing theory
Ten years after their study, Khomh and Guéhéneuc asked where the theories are that explain the effect of patterns, and proposed studying which patterns people really use [@khomh2018].
**Question.** What mechanism links the shape of a pattern to a maintainer's time?
**Method.** Predict, before the experiment, the result of each task from two quantities: how many places change and how many have to be read.
**Data.** Prechelt's programs and tasks, already repeated at several universities.
**Threat.** With so few tasks, a theory with two parameters fits almost anything. New tasks have to be predicted.
:::

::: aberto The reader as a variable
**Question.** How much knowledge of a pattern is enough for it to stop costing time? Krein showed that experience and knowledge resolve much of the divergence between studies, for decorator [@krein2015]. For strategy, adapter and factory, we did not find an equivalent study in this search.
**Method.** Small, coordinated repetitions in several places, with knowledge measured beforehand by a test, and not by self-assessment.
**Threat.** People who know patterns tend to have more experience of everything. The two things have to vary separately.
:::

::: aberto Suggesting the pattern and judging whether it pays
Beluzzo noticed that the approaches he found in the literature for inserting patterns did not assess beforehand whether the pattern would bring a benefit, and built one that shows quality metrics beside each suggestion [@beluzzo2018].
**Question.** Do metrics calculated before the change predict the effort of the changes that follow?
**Method.** Apply the suggestion to an old version of a project and compare how many places the real later changes would have touched with and without the pattern.
**Threat.** Metrics of coupling and size change by construction when a class is created, which makes them a partial judge.
:::

## What would make this lesson change its mind
**"Strategy in Python fits in a function" and "both forms compute the same".** This is proved, under the conditions of the theorem. No study changes it.

**"Pressure first, pattern second".** This follows from the model when changing later costs little. A study that measured the real cost of introducing strategy, adapter and factory later, in Python projects, and found high values, would reverse the advice for those cases.

**"A pattern costs reading".** This is the claim with the most experimental support, and the one that depends most on who is reading. In a team where everyone knows the vocabulary, the cost may vanish, and the name of the pattern becomes a saving in explanation.
