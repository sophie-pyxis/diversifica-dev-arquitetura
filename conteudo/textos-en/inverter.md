# ideia
## A definition you can check in the code
"Depend on the contract" sounds like advice about attitude. To turn it into something you can check, you have to separate two relations that everyday talk mixes up.

The first is the **call**: at run time, one part of the program asks another for something. The second is the **source-code dependency**: to read, check, compile or publish one file, you need to have the other. The kitchen calls the market in both versions of the lesson. Only the second relation changed.

::: definicao Inverting a dependency
Let $D$ be the set of pairs $(a, b)$ in which module $a$ depends on module $b$ in the source code. Let $r$ be a module holding a rule, and $d$ a module holding a detail that $r$ calls at run time. The dependency of $r$ on $d$ is **inverted** when there is a contract $k$ such that:

1. $(r, d) \notin D$: the rule does not know the detail;
2. $r$ uses $k$, and $d$ meets $k$;
3. $k$ belongs to $r$: it is published with the rule, written in the rule's vocabulary, and whoever looks after the rule decides when it changes.
:::

Conditions 1 and 2 fit in a tool that reads imports. Condition 3 is about ownership, and ownership is a relation between people and files. It is what separates inversion from an ordinary use of interfaces, and it is the part most often lost when the principle is summarised.

There is a short test for condition 3. Imagine the contract needs a new field. **Who can approve that change without asking anyone's permission?** If the answer is "the market's team", the kitchen still depends on the market, with or without `Protocol`.

## The 1996 text does not say whose contract it is
The principle got its name in an article by Robert C. Martin for the magazine *The C++ Report*. It makes two statements: high-level modules should not depend on low-level ones, and both should depend on abstractions; abstractions should not depend on details, and details should depend on abstractions [@martin1996, p. 6]. The central example is a program that copies characters from the keyboard to the printer. The part that knows how to copy is the one worth reusing, and it is the one tied to both devices [@martin1996, p. 4].

The word "inversion" has a point of comparison in history. Martin explains that the structured methods of the time produced hierarchies in which the high level depended on the low one, because the whole aim was to describe who calls whom [@martin1996, p. 6]. The arrow is inverted *relative to that custom*. To anyone who never learnt to design from the top down, the name sounds odd, and rightly so.

Read the two statements again. Neither says which package the abstraction lives in. In the figure about layers, the article describes each lower layer as represented by an abstract class [@martin1996, p. 7], which allows the reading that the interface goes with the supplier. The ownership rule, which this lesson puts at the centre, is a later reading. It appears explicitly in the official guidance for the Go language: an interface generally belongs in the package that uses the values, not the one that implements them [@gowiki]. When someone says "we follow dependency inversion", it is worth asking which of the two readings they mean.

## Four definitions in circulation
The same name covers different ideas in serious texts. The table gathers four that we read for this lesson.

| Source | What it calls inversion | What is left out |
|---|---|---|
| Martin, 1996 | high and low levels depend on abstractions | who owns the abstraction |
| Schuchert, 2013 | depending on abstractions at the level of the problem, with examples in which injecting does not help | a measure |
| Stevenson, 2019 | treats it as another name for "program to an interface" | which side the interface lives on |
| Cabral and others, 2024 | the less stable module depends on the more stable one | what to do when the rule changes more than the detail |

The definitions disagree on concrete cases. Think of a pricing rule that changes every week and a date library that has not changed in ten years. On the stability reading [@cabral2024, p. 2], the rule may depend directly on the library, and all is well. Martin himself, two years before the article on the principle, defined a good dependency as one that points to something very stable [@martin1994, p. 4]. On the literal reading of the 1996 text, an abstraction would be missing. On the reading of Stevenson, who presents the principle and "program to an interface" under one heading [@stevenson2019, p. 16], any interface would do. Schuchert avoids the excess by another route. He recalls that access to databases in Java already goes through interfaces, and that the system is still tied to the database all the same, because transactions and prepared statements leak into the domain. Using an abstraction, he concludes, is not enough: it has to be at the level of the problem [@schuchert2013].

This lesson keeps to the definition in the box because it is the only one of the five that says what to check and whom to talk to. That is a teaching choice, not a fact from the literature.

## The older relative: the "uses" relation
Seventeen years before the name, David Parnas was already treating the direction of dependencies as the critical point in designing a system that has to grow and shrink. He defines a relation: A *uses* B when the correctness of A may depend on there being a correct version of B [@parnas1979, p. 268]. And he insists that using is different from calling. A program can call another without using it, if its task was only to make the call. It can use without calling, as every program does that assumes interrupt handling works.

Put the two ideas side by side and a limit of inversion appears. This comparison is the lesson's, not Parnas's. Once inverted, the kitchen no longer knows the market in the code. But lunch still needs *some* correct supplier to exist. In Parnas's sense, the kitchen goes on using a supplier. What changed is the target: before, it needed *this* market; now it needs *something that meets the contract*. **Inversion swaps dependence on an implementation for dependence on a specification.** It does not produce independence. If the contract is vague, the dependency is still there, only invisible.

Parnas also gave four conditions for allowing A to use B: A is simpler because it uses B; B is not much more complex for being unable to use A; there is a useful subset of the system with B and without A; and there is no useful subset with A and without B [@parnas1979, p. 269]. The last one makes an excellent review question. Is there a useful product with the rule and without this particular database? If there is, the rule should not point to it.

## Four neighbours that are given the same name
Schuchert separates three of them with a useful sentence: injection is about wiring, inversion of control is about the direction of calls, and dependency inversion is about the shape of the object the code depends on [@schuchert2013].

**Dependency injection.** This is the technique of receiving a ready object instead of creating it. Fowler proposed the name in 2004 because the previous one was too broad [@fowler2004]. Injecting answers "who creates it?". Inverting answers "who writes the contract?". A class that receives a `MarketClient` through its constructor has injection and no inversion.

**Inversion of control.** This is what characterises frameworks: outside code calls yours. Fowler remarks that saying a container is special because it has inversion of control is like saying a car is special because it has wheels [@fowler2004]. It is about who drives the execution, not who knows whom.

**Service locator.** The class asks a central register for the supplier. The dependency on the detail goes away, and another appears, on the register. Fowler compares the two routes and considers the choice between them less important than separating configuration from use [@fowler2004].

**Adapter.** This is the piece that translates between the contract and a detail that cannot be altered. Martin was already showing it for the case of a third-party library [@martin1996, p. 11]. The adapter is what makes inversion possible when the other side is not going to change on your account. When to use patterns like this one is the theme of the lesson [aula:padroes].

## Why the direction mattered before it had a name
In a compiled language, the arrow in the source code has a physical effect: it decides what must exist for a file to be compiled. Luca Cardelli recalls that modules were born of that need, splitting large programs into pieces that could be compiled, and that interfaces appeared in order to reduce compilation dependencies [@cardelli1997, p. 1].

He describes the ideal as a story told in days. On the first, the library publishes only its interface. On the third, the user compiles their own module against it, with no implementation in existence. On the fourth, the library is written. On the fifth, the parts are linked. On the seventh, a new version of the library goes in without recompiling the user [@cardelli1997, p. 1-2]. The inverted kitchen is day three: it is finished and checked before there is a market.

The article's formal model helps you think. A program fragment is checked in an environment $E$, which gives the types of what is missing, and this is written $E \vdash a : A$: under the assumptions $E$, the fragment $a$ has type $A$. **The contract is the rule's $E$.** Linking means replacing each assumption with a fragment that has that type, and the article proves that separately compiled, compatible modules can be linked safely [@cardelli1997, p. 9]. The proof has a proviso that comes back in the last exercise: linking can still fail if there is a cyclic dependency [@cardelli1997, p. 10].

Python has no linking stage. That role is played by the program's starting point, where the concrete objects are created and handed over. So the composition root is not a detail of style: it is the place where each rule's $E$ is filled in. The difference is that nobody checks the type there, unless you run a checker.

## Contract by name or by shape
In Java or C#, a class has to declare that it meets the interface. The detail imports the contract, and the inverted arrow shows up in the import. This is **nominal** typing: the declared name is what counts.

Python's `Protocol` is **structural**: having the right methods is what counts. The proposal that created it says clearly that declaring it explicitly is possible and is not needed for type checking [@pep544]. That changes the picture. A market written years ago, by someone who never heard of your kitchen, can meet the contract without knowing it.

| | Nominal | Structural |
|---|---|---|
| Who imports the contract | the detail | nobody has to |
| Third-party library meets it without an adapter | no | yes, if the shape matches |
| Meeting it by accident | impossible | possible |
| Finding out who meets it | search for the name | needs the checker |

The third row deserves attention. A `Registrar` class with a method `deliver(item, kilos)` would be accepted as a supplier of tomatoes. The same shape does not guarantee the same meaning. A nominal type is a small signed promise: whoever wrote the class declared the intention. A structural type waives the signature and gains reach. Neither of them checks *behaviour*, and that is the subject of the lesson [aula:substituir].

# imagine
The kitchen's sheet gets the essential point right: whoever needs it writes it, in the words of whoever needs it. It also gets right a detail that goes by quickly. The sheet says "by 7 o'clock". A real contract carries a deadline, a unit and what to do when there is none, not only the name of the product.

It misleads in two places. First, a sheet obliges nobody. The farm can read "10 kilos" and send 8. The same goes for code: `Protocol` checks the shape of the order, and the wrong delivery gets through. Second, the analogy assumes the kitchen has the power to impose its sheet. A small school facing the only wholesaler in town is given the wholesaler's price list and has to cope with it. In software this happens every day with the bank, the payment provider or the government's API. They are not going to adopt your contract. In that case someone on *your* team acts as translator, and that translator is the adapter.

The picture hides one more cost. If five kitchens write five different sheets, the farm now has five sheets to read. Ownership on the user's side protects the user and spreads the work among suppliers. The "Watch it run" part counts how much.

# preveja
## Three guesses that make sense and fail
In this search we did not find a study that measured how people predict the effect of inverting a dependency. What follows are guesses suggested by the texts and by documented mistakes, and the reason each one fails.

**"Whoever calls, depends."** This is the most natural guess, because for years it was true: to call a function you had to import it. An object received as a parameter breaks that link. The kitchen calls `deliver` without knowing which file the method is in. If you confuse the two arrows, you will conclude that inversion changed nothing, since the call is still the same.

**"I created an interface, so I inverted it."** The interface may have been born as a copy of the class that already existed: same names, same codes, same mistakes. In 11 Java systems, Stevenson found 733 interfaces with a single implementation, 40% of the total [@stevenson2019, p. 140]. The number does not say they are bad. It says that having an interface is common and, on its own, does not reveal the direction of anything.

**"Python will check it."** At run time, the annotation `supplier: Supplier` is not checked. And the check you can ask for looks at less than it seems to. Predict the output before you read it.

```python rodar
from typing import Protocol, runtime_checkable


@runtime_checkable
class Supplier(Protocol):
    def deliver(self, item: str, kilos: int) -> str: ...


class Lorry:
    def deliver(self, street, number, district):
        return f"left at {street}, {number}"


lorry = Lorry()
print("isinstance says:", isinstance(lorry, Supplier))
try:
    lorry.deliver("tomatoes", 10)
except TypeError as error:
    print("the call says:", error)
```

Both lines talk about the same object. The documentation warns that `runtime_checkable` looks at whether the methods are present, not at their signatures or types [@pythontyping]. The lorry has a method called `deliver`, and to `isinstance` that is all there is. Anyone who uses this check as a doorkeeper lets in people with the right badge who cannot do the job.

## A method for predicting the direction
When in doubt, ask three questions, in this order:

1. **If I delete the detail's file, does the rule's file still load?** If not, the dependency exists, even if there is an interface along the way.
2. **Would the words in the contract exist if the detail had never been invented?** `deliver(item, kilos)` would. `send_xml(barcode, branch)` would not.
3. **When the contract changes, who starts the change?** The answer tells you whose it is.

The first question is mechanical, and the lesson's challenge has already turned it into a program. The second and third call for a conversation.

# rodar
## How far the rule can see
A dependency rarely comes alone. Lunch imports the market, which imports the network and the invoice, which imports the digital certificate. Martin already pointed this out about layers: dependency is transitive [@martin1996, p. 7]. What is worth measuring is a module's **reach**, that is, everything you find by following the arrows from it.

```python rodar
def reach(arrows, start):
    seen, queue = set(), [start]
    while queue:
        current = queue.pop()
        for target in arrows.get(current, []):
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return seen


before = {
    "lunch": ["market", "menu"],
    "market": ["network", "invoice"],
    "invoice": ["network", "certificate"],
    "menu": ["spreadsheet"],
}
one_cut = {**before, "lunch": ["supplier", "menu"], "market": ["supplier", "network", "invoice"]}
shortcut = {**one_cut, "menu": ["spreadsheet", "market"]}

for name, arrows in [("before", before), ("inverted", one_cut), ("with shortcut", shortcut)]:
    arrives = sorted(reach(arrows, "lunch"))
    print(f"{name}: {len(arrives)} modules -> {', '.join(arrives)}")
```

```svg alt="At the top, lunch points to the market, which points to the network and the invoice. Below, lunch and the market both point to the supplier contract, and the market sits on the far side with a dashed outline" legenda="Follow the arrows from lunch. At the top you reach everything in red. Below, you stop at the contract. The market still exists, but no path leads to it."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Before</text><rect x="12" y="38" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="60.5" font-size="15" fill="#e6edf3" text-anchor="middle">lunch</text><path d="M98.0 55.0L121.0 55.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(121.0 55.0) rotate(0.0)"/><rect x="130" y="38" width="92" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="176.0" y="60.5" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><path d="M222.0 55.0L245.0 55.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(245.0 55.0) rotate(0.0)"/><rect x="254" y="38" width="78" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="293.0" y="60.5" font-size="15" fill="#e6edf3" text-anchor="middle">network</text><path d="M206.0 72.0L246.1 93.7" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(246.1 93.7) rotate(28.4)"/><rect x="254" y="84" width="134" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="321.0" y="106.5" font-size="15" fill="#e6edf3" text-anchor="middle">invoice</text><path d="M55.0 72.0L55.0 89.0" stroke="#6aaeff" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#6aaeff" transform="translate(55.0 89.0) rotate(90.0)"/><rect x="12" y="98" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="120.5" font-size="15" fill="#e6edf3" text-anchor="middle">menu</text><path d="M8 148H392" stroke="#a9b7c6" stroke-width="1.5"/><text x="12" y="174" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">After</text><rect x="12" y="188" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="210.5" font-size="15" fill="#e6edf3" text-anchor="middle">lunch</text><path d="M98.0 205.0L121.0 205.0" stroke="#34d399" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#34d399" transform="translate(121.0 205.0) rotate(0.0)"/><rect x="130" y="188" width="104" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="182.0" y="210.5" font-size="15" fill="#e6edf3" text-anchor="middle">supplier</text><path d="M300.0 234.0L244.4 213.2" stroke="#34d399" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#34d399" transform="translate(244.4 213.2) rotate(-159.4)"/><rect x="286" y="234" width="102" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="337.0" y="256.5" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M300 234L236 210"/></circle><path d="M55.0 222.0L55.0 239.0" stroke="#6aaeff" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#6aaeff" transform="translate(55.0 239.0) rotate(90.0)"/><rect x="12" y="248" width="86" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55.0" y="270.5" font-size="15" fill="#e6edf3" text-anchor="middle">menu</text></svg>
```

The drawing shows part of the first and second cases. Before, reading lunch with all its dependencies meant going through six modules, the digital certificate among them. A cook changing the menu can be held up by an expired certificate. After one inversion, three are left.

The third case is the one that tends to appear months later. Someone needed the price of tomatoes while building the menu and imported the market there. One line, and the reach went to seven, **worse than at the start**, because now there is the contract *and* the old route. The proposition below says why.

::: teorema The cut only counts if it is the only route
Let $D$ be the set of dependencies, with no cycles. Replace $(r, d)$ with $(r, k)$ and $(d, k)$, where $k$ is a new module that depends on nobody. Let $S$ be the set of the other modules, apart from $d$, on which $r$ depends directly. Then $d$ is still within the reach of $r$ if, and only if, some $x \in S$ reaches $d$.
:::

::: demonstracao
The reach of $r$ is made up of the paths that leave $r$. The first step of each path goes to $k$ or to some $x \in S$. No arrow leaves $k$, so no path starting with $k$ arrives at $d$, which is different from $k$. So if $d$ is within the reach of $r$, the path starts with some $x \in S$, and that $x$ reaches $d$ in the new graph.

The only new arrows are $(r, k)$ and $(d, k)$, and neither appears in the middle of a path that ends at $d$, because $k$ has no way out. Nor does the path from $x$ to $d$ go through $(r, d)$, the arrow removed: for that, $x$ would have to reach $r$, and with $r$ depending on $x$ there would be a cycle in $D$. So "reaching $d$" means the same before and after the change. The other direction is immediate: if $x$ reaches $d$, then $r$ reaches $d$ through $x$.
:::

The practical consequence is harsh. **Inverting one arrow does not protect the rule. Inverting the last route does.** That is why the gain from inversion comes as a step: almost nothing up to the last route but one, everything on the last. A team that measures the effort halfway through will conclude that it was not worth it.

## Is reach related to defects and effort?
The best evidence we read comes from a doctoral thesis at MIT. Daniel Sturtevant studied a large commercial system, with versions of 9,937 to 13,941 C++ files over eight releases [@sturtevant2013, p. 95]. For each file he worked out the reach in both directions: how many others it reaches and how many reach it. That gave four groups. **Peripheral** files have little of either. **Utility** files are used a lot and use little. **Control** files use a lot and are used little. **Core** files have plenty of both, usually inside large cycles [@sturtevant2013, p. 80].

Compared with peripheral files, and with other characteristics controlled for in the model, utility files had 48% more defects fixed, control files 2.4 times as many and core files 3.4 times [@sturtevant2013, p. 112]. Our `lunch` from before, which reaches a lot and is reached by little, has the profile of a control file. Inversion pushes it towards the periphery.

Three cautions before you take these numbers into a meeting. It is a single company, and the author discusses the limits on generalising [@sturtevant2013, p. 153]. It is an observational study: central files may have more defects because they do the hardest work. And he measured position in the network, not the effect of *changing* position. The thesis supports "files with a lot of reach cost more". It does not support "invert this arrow and defects will fall by a factor of 2.4".

## How many translations someone will write
Reach looks at one module. Now look at the whole: $n$ rules and $m$ details that do the same thing under different names.

```svg alt="On the left, three rules joined to three details by nine lines. On the right, the same six circles joined through a contract in the middle, with six lines" legenda="Count the lines. With no contract, each rule knows each detail. With a shared contract, each side knows only the middle. The gain disappears when the rules want different things from the contract."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="95" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">No contract</text><text x="300" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Shared contract</text><path d="M40 52L150 52" stroke="#fb8b8b" stroke-width="2"/><path d="M40 52L150 102" stroke="#fb8b8b" stroke-width="2"/><path d="M40 52L150 152" stroke="#fb8b8b" stroke-width="2"/><path d="M232 52L296 102" stroke="#6aaeff" stroke-width="2"/><path d="M304 102L368 52" stroke="#34d399" stroke-width="2"/><path d="M40 102L150 52" stroke="#fb8b8b" stroke-width="2"/><path d="M40 102L150 102" stroke="#fb8b8b" stroke-width="2"/><path d="M40 102L150 152" stroke="#fb8b8b" stroke-width="2"/><path d="M232 102L296 102" stroke="#6aaeff" stroke-width="2"/><path d="M304 102L368 102" stroke="#34d399" stroke-width="2"/><path d="M40 152L150 52" stroke="#fb8b8b" stroke-width="2"/><path d="M40 152L150 102" stroke="#fb8b8b" stroke-width="2"/><path d="M40 152L150 152" stroke="#fb8b8b" stroke-width="2"/><path d="M232 152L296 102" stroke="#6aaeff" stroke-width="2"/><path d="M304 102L368 152" stroke="#34d399" stroke-width="2"/><circle cx="40" cy="52" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="150" cy="52" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="232" cy="52" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="368" cy="52" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="40" cy="102" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="150" cy="102" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="232" cy="102" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="368" cy="102" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="40" cy="152" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="150" cy="152" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><circle cx="232" cy="152" r="12" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><circle cx="368" cy="152" r="12" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><rect x="284" y="86" width="32" height="32" rx="6" fill="#facc15"/><text x="95" y="194" font-size="15" fill="#fb8b8b" text-anchor="middle">9 translations</text><text x="300" y="194" font-size="15" fill="#34d399" text-anchor="middle">3 + 3 links</text><text x="40" y="220" font-size="15" fill="#6aaeff" text-anchor="middle">rules</text><text x="150" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">details</text><text x="232" y="220" font-size="15" fill="#6aaeff" text-anchor="middle">rules</text><text x="364" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">details</text><text x="300" y="220" font-size="15" fill="#facc15" text-anchor="middle">contract</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M232 52L300 102L368 152"/></circle></svg>
```

With no contract, each rule may need to know each detail: up to $n \cdot m$ translations. With a shared contract, each detail is adapted once, and the total is $m$ adapters plus $n$ uses. This is the classic argument for abstraction, and it has a hidden assumption: **all the rules want the same thing**.

If each rule owns its contract, as this lesson's definition says, what happens to the sum? It depends on how alike the vocabularies are:

| Situation | Contracts | Adapters | Who suffers when one rule changes |
|---|---|---|---|
| No contract | 0 | up to $n \cdot m$ scattered snippets | the rule itself, in several places |
| One shared contract | 1 | $m$ | all the other rules |
| One per rule, same shapes | $n$ | $m$, if the language is structural | only that rule |
| One per rule, different shapes | $n$ | up to $n \cdot m$, small and in one place | only that rule |

The last row has the same quantity as the first. The difference is where the code sits. In the last one, the translations live in files with a single subject, and the rule sees none of them. In exchange, someone maintains more files. That is why the shared contract becomes tempting again as $n$ grows, and with it comes back the coupling between rules that have nothing to do with one another. There is no cost-free option here. There is a choice of who pays.

## When the contract pays for itself
Every contract costs twice. It costs when you create it. And it costs at every reading, because anyone investigating a problem reaches the line `supplier.deliver(...)` and needs one more step to find out who is on the other side. The model below is the lesson's own, linear and deliberately poor. It is for organising the conversation, not for predicting the future.

Let $K$ be the hours to create the contract and the adaptation; $\lambda$ how many times a year the detail changes in a way that would hit the rule; $s$ the hours saved each time; $n$ the test runs per year and $\delta$ the hours saved in each; $\ell$ the readings per year that go through the contract and $\rho$ the detour in each. The contract pays for itself in

$$ T^{*} = \frac{K}{\lambda s + n \delta - \ell \rho} $$

years, if the denominator is positive. If it is zero or negative, it never does.

```python rodar
def break_even(create, swaps, saves, tests, gain, reads, detour):
    per_year = swaps * saves + tests * gain - reads * detour
    return create / per_year if per_year > 0 else None


cases = {
    "external bank": dict(create=6, swaps=1, saves=10, tests=200, gain=0.05, reads=60, detour=0.05),
    "e-mail": dict(create=4, swaps=0.5, saves=6, tests=100, gain=0.02, reads=30, detour=0.05),
    "tax": dict(create=4, swaps=0.1, saves=8, tests=200, gain=0, reads=50, detour=0.05),
}
for name, case in cases.items():
    years = break_even(**case)
    print(f"{name}: " + (f"pays back in {years * 12:.1f} months" if years else "never pays back"))
```

```svg alt="Three lines showing the balance of hours over 36 months. The external bank line rises quickly, the e-mail line crosses zero after a year and the tax line only falls" legenda="The dashed line is zero. Every contract starts in debt. The bank's pays back early, the e-mail one takes over a year, and the tax one moves away from zero for ever. Numbers invented for the lesson."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M52 36V214H382" stroke="#a9b7c6" stroke-width="1.5" fill="none"/><path d="M52 172.0H382" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M52.0 188.2L372.0 50.5" stroke="#6aaeff" stroke-width="3.5"/><text x="190" y="62" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">external bank</text><path d="M52.0 182.8L372.0 154.4" stroke="#facc15" stroke-width="3.5"/><text x="250" y="146" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">e-mail</text><path d="M52.0 182.8L372.0 196.6" stroke="#fb8b8b" stroke-width="3.5"/><text x="250" y="208" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">tax</text><text x="52.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="158.66666666666669" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="265.33333333333337" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">24</text><text x="372.0" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">36</text><text x="217" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">months</text><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">balance in hours</text><text x="44" y="177.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="44" y="69.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text></svg>
```

The numbers are invented, and what matters is the shape. Three lessons come out of it. The first: for the external bank, half the gain comes from the tests, 10 hours a year, and half from changes at the bank, another 10. Anyone defending inversion only with "one day we may change banks" leaves half the sum out, and precisely the half that starts paying in the first week. The second: the tax case does not improve with time. Waiting does not rescue a contract that charges more per reading than it gives back. The third: solving for $\lambda$, you can say from how many changes a year it is worth it:

$$ \lambda > \frac{\ell \rho - n \delta}{s} $$

For the tax case, that gives $2.5 / 8 \approx 0.31$ changes a year, one every three years or so. If your law changes more often than that, redo the sum.

The model ignores the value of uncertainty. A contract is also an option: it gives you the right to change later, if that is good, without the obligation. Sullivan and colleagues applied real-options techniques to software designs using Parnas's own examples, and report results consistent with his conclusions [@sullivan2001]. We read only the abstract of that work. What it changes in the reasoning is the direction of an error: the more uncertain the future, the more the linear model underestimates the contract.

# linhas
## What `Protocol` checks, line by line
Line 3 of the prediction declares `class Supplier(Protocol)`, and line 4 gives the shape of the operation. What reads those two lines strictly is a type checker, before the program runs. The general rule is in the specification: a class meets a protocol when it defines all of the protocol's attributes and methods with compatible types [@typingspec].

"Compatible" has a precise meaning. The parameters may accept *more* than was asked for, and the return may be *more* specific. The program below gives mypy three classes and a rule that calls the method using the parameter names.

```python rodar
from pathlib import Path
from mypy import api

program = """
from typing import Protocol

class Supplier(Protocol):
    def deliver(self, item: str, kilos: int) -> str: ...

class Right:
    def deliver(self, item: str, kilos: float, urgent: bool = False) -> str:
        return item

class OtherName:
    def deliver(self, product: str, kilos: int) -> str:
        return product

class ItemOnly:
    def deliver(self, item: str) -> str:
        return item

def lunch(supplier: Supplier) -> str:
    return supplier.deliver(item="tomatoes", kilos=10)

lunch(Right())
lunch(OtherName())
lunch(ItemOnly())
"""
Path("kitchen.py").write_text(program)
text, _, _ = api.run(["--no-error-summary", "--hide-error-context", "kitchen.py"])
for line in text.splitlines():
    if "error" in line:
        print("mypy:", line)

try:
    exec(program)
except TypeError as error:
    print("Python:", error)
```

Read the two results together. Mypy refused `ItemOnly`, which does not accept kilos. It accepted `Right`, which takes a `float` where an `int` was asked for and has one extra parameter with a default value: anyone following the contract will never notice. And it accepted `OtherName`, whose parameter is called `product`. Only the rule called `deliver(item=...)`, and Python stopped there. **A parameter's name is part of the contract when someone uses it in the call, and this checker gave no warning.** The result holds for the version of mypy used in the lesson; another checker may behave differently.

There are two defences. A slash in the signature, `def deliver(self, item: str, kilos: int, /) -> str`, forbids calling by name and takes the names out of the contract. An asterisk, `def deliver(self, *, item: str, kilos: int) -> str`, does the opposite and makes the names compulsory. Both say out loud what the lesson's version left implicit.

## Inverting in four steps that break nothing
The "Break it on purpose" part shows the kitchen trapped and the kitchen set free. Between the two there is a path along which the program works the whole time:

1. **Extract the contract from the bottom up.** Look at which of the market's methods the kitchen *calls*, and only those. Write the `Protocol` with them, in the kitchen's file. Nothing has changed at run time.
2. **Open the way in.** Accept the supplier in the constructor with a default value: `def __init__(self, supplier=None)`, and create the market inside if none is given. Existing users of the class do not notice. The dependency is still there.
3. **Change the vocabulary.** Rename the contract's operations into the kitchen's words. Now the market no longer fits the shape, and an adapter is born next to it.
4. **Remove the default.** Move the creation of the market to the program's starting point, the composition root. Delete the import. It is here, and only here, that the arrow turns.

Steps 1 and 2 are the ones that appear in many examples. Stopping at 2 has a name in the literature. Yang, Tempero and Melton separate pure injection from injection with a default value, because the second still forces you to bring the implementation along when compiling or reusing the class [@melton2016, p. 221]. The catalogue by Laigner and colleagues records a similar anti-pattern, described earlier by Seemann: the constructor that creates the default dependency to help testing [@laigner2022, p. 5]. As a stepping stone in a refactoring, step 2 is excellent. As a destination, it gives the appearance of inversion and leaves the reach intact.

## Failure is part of the contract too
Line 4 promises a `str`. And when there are no tomatoes? The lesson's contract does not say, and the kitchen finds out in the worst way.

```python rodar
class NoDelivery(Exception):
    """Part of the kitchen's contract: the supplier could not deliver."""


class MarketNetwork:
    def order(self, code, crates):
        raise ConnectionError("port 443 refused")


class LeakyMarket:
    def __init__(self, network):
        self.network = network

    def deliver(self, item, kilos):
        return self.network.order("TOM-20", kilos / 20)


class TranslatingMarket(LeakyMarket):
    def deliver(self, item, kilos):
        try:
            return super().deliver(item, kilos)
        except ConnectionError as cause:
            raise NoDelivery(f"{kilos} kg of {item}") from cause


def lunch(supplier):
    try:
        return "lunch with " + supplier.deliver("tomatoes", 10)
    except NoDelivery as shortage:
        return f"lunch with soup, because this is missing: {shortage}"


for kind in [LeakyMarket, TranslatingMarket]:
    try:
        print(kind.__name__, "->", lunch(kind(MarketNetwork())))
    except Exception as error:
        print(kind.__name__, "-> brought the rule down with", type(error).__name__)
```

In the first case, the network's exception went straight through the contract and reached the rule. The kitchen has two bad ways out: fall over, or write `except ConnectionError`. The second looks harmless and rebuilds the dependency. A rule that handles `ConnectionError` knows there is a network. If the supplier becomes a file tomorrow, the error will be a different one, and the handling will stop working with nothing to flag it.

In the second case, the adapter translated the failure into one of the kitchen's words, `NoDelivery`, and kept the original cause with `from cause`, for whoever investigates. The rule decided what to do: soup. Notice that `NoDelivery` is defined *next to the contract*. An exception the rule has to handle belongs to the rule.

Other terms deserve the same care and are often left out: how long the operation may take, whether it is safe to repeat it, what happens if it is called twice at once, and what "delivered" means. None of them fits in the signature. All of them fit in three lines of text under the `def`, and in tests.

## Where the contract should live
```svg alt="Three rows. In the first, the contract is inside the market's frame and the arrow leaves the kitchen. In the second, it is inside the kitchen's frame and the arrow leaves the market. In the third, it stands alone in the middle, with arrows from both sides" legenda="The dashed frame tells you with whom the contract is published. All three drawings use the same interface. Only the second inverts the dependency."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1. With the supplier</text><rect x="12" y="34" width="86" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">kitchen</text><rect x="188" y="34" width="200" height="48" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="196" y="41" width="88" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="240.0" y="63.5" font-size="15" fill="#e6edf3" text-anchor="middle">contract</text><text x="336" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><path d="M98.0 58.0L186.0 58.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(186.0 58.0) rotate(0.0)"/><text x="12" y="102" font-size="15" fill="#a9b7c6" text-anchor="start">The rule imports the market's package.</text><text x="12" y="130" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2. With the user</text><rect x="12" y="140" width="190" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><text x="56" y="169" font-size="15" fill="#e6edf3" text-anchor="middle">kitchen</text><rect x="104" y="147" width="90" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="149.0" y="169.5" font-size="15" fill="#e6edf3" text-anchor="middle">contract</text><rect x="302" y="140" width="86" height="48" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" /><text x="345" y="169" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><path d="M302.0 164.0L204.0 164.0" stroke="#34d399" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#34d399" transform="translate(204.0 164.0) rotate(180.0)"/><text x="12" y="208" font-size="15" fill="#a9b7c6" text-anchor="start">The rule imports nobody.</text><text x="12" y="236" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">3. In its own package</text><rect x="12" y="246" width="86" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="55" y="275" font-size="15" fill="#e6edf3" text-anchor="middle">kitchen</text><rect x="155" y="253" width="90" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200.0" y="275.5" font-size="15" fill="#e6edf3" text-anchor="middle">contract</text><rect x="302" y="246" width="86" height="48" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2" /><text x="345" y="275" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><path d="M98.0 270.0L145.0 270.0" stroke="#c084fc" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#c084fc" transform="translate(145.0 270.0) rotate(0.0)"/><path d="M302.0 270.0L255.0 270.0" stroke="#c084fc" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#c084fc" transform="translate(255.0 270.0) rotate(180.0)"/><text x="12" y="314" font-size="15" fill="#a9b7c6" text-anchor="start">Both depend on a third party.</text></svg>
```

The drawing gathers the three possible positions. The first is the most common in libraries: the supplier publishes the interface and the implementation. It works well when the supplier is the centre of the relationship and has many unknown clients. The second is the lesson's. The third, a package holding only contracts, appears when neither side can depend on the other.

The separate package avoids a technical problem. If the contract lives inside the rule's module, and the rule already reached the detail by another route, the new arrow closes a **cycle**. The last exercise proves it. In exchange, the common package tends to become the place where everybody puts things, and to lose its owner.

Ian Robinson took the idea of the second position to services that talk over a network. Each consumer publishes what it really uses, and the provider gathers those expectations to learn what it can change without breaking anyone [@robinson2006]. The provider's contract stops being a guess and becomes the sum of what consumers declared. It is this lesson's question, "who writes it?", at another scale.

## Whoever writes the contract stops depending, and the other side notices
Turning an arrow round affects files and power. The supplier loses the privilege of saying how things are asked for. None of this shows in the `import`, and it shows a good deal in the meeting. The telephone company in this scene and everything that happens in it are fiction.

The messaging team, four people, sends notices for nine teams. Firmino coordinates it. The interface is his: message template, handset number, queue and priority. Abigail looks after collections. In November, Firmino's team changed the meaning of "priority 2", and 1,300 bill reminders went out at 10.40 pm. The complaints were answered by her team.

Abigail wants to write her own contract, `notify(customer, subject, by_when)`, and asks Firmino to meet it. This lesson's definition is on her side. The reply is curt: "if I accept your sheet, tomorrow it's nine sheets. There are four of us".

### The two sides of the same arrow
The refusal looks like possessiveness. Do the sum the lesson has already done: nine contracts of different shapes are nine translations. If they all stay with the supplier, Firmino ends up maintaining the vocabulary of teams he doesn't even know, and he is still the one on call.

On Abigail's side, the dependency keeps office hours of its own. Any change in Firmino's vocabulary can turn into a night of complaints, and she only finds out afterwards.

In 1962, Richard Emerson proposed a short theory that helps to read the scene: power and dependence form **a reciprocal relation**, and when it is out of balance, moves arise to restore the balance [@emerson1962]. Writing your own contract is one of those moves. Abigail presented it as code hygiene. Firmino took it for what it also was.

Tiziana Casciaro and Mikołaj Piskorski separated two things that had been mixed up in that theory: power **imbalance** and **mutual dependence**. In mergers between American companies from different industries, from 1985 to 2000, mutual dependence favoured the deal, and imbalance got in its way [@casciaro2005]. We read the abstracts of both works. A merger is not an integration between teams, and the step from one to the other is this lesson's guess. The guess says where to start the conversation: with what each needs from the other.

### What Firmino needs from Abigail
She stops repeating the principle and asks. Collections accounts for 40% of the messages. When someone complains, it is her team that can say whether the text was wrong or went out at the wrong time, and today Firmino learns that from a weekly spreadsheet. He also needs something else: to know **before** releasing whether he is going to break someone.

| Who maintains the translation | What Firmino loses | What Abigail loses |
|---|---|---|
| Firmino, one per team | four people's time, for ever | nothing, until his queue jams |
| Nobody, as today | trust, with every change | evenings |
| Abigail, with tests that he runs before releasing | the freedom to change without seeing who breaks | two days now, and the upkeep later |

The third row keeps the inversion. The contract belongs to collections, in its own vocabulary, and so does the adapter. What crosses the border is a set of tests: "priority 2 arrives by 8 pm". Firmino runs them before releasing.

They still have to agree what a red test means. To Abigail, "don't release". To Firmino, that would hand each of the nine teams a veto. They settle somewhere else: a red test obliges him to give five working days' notice, and doesn't stop the change. Firmino gives up the surprise. Abigail gives up the veto, and will have to react in five days when it happens.

::: exercicio Propose the inversion to the supplier
Write Abigail's proposal to Firmino, in up to seven sentences. He is in greater demand than you are and has reason to say no.
:::
::: solucao
One version: "Firmino, in November priority 2 changed its meaning and 1,300 reminders went out at 10.40 pm. I don't want your team to maintain my vocabulary: the translation stays with me. What I'm asking is that you run six of our tests before releasing, about a minute's work. If one fails, you change it anyway and give me five days' notice. In return, I'll send you complaints about timing the same day, instead of on Friday as now. If the other eight teams want the same, does the rule work for all of them or does it become a burden for you? If it does, I'd rather change the proposal now."

**Marking, from 0 to 5.** Takes on the work the inversion creates (1). Asks for something small, and says how small (1). Defines what happens when the test fails, without taking away the other's right to decide (1). Offers something he needs, without using the fact of being the largest customer as a threat (1). Thinks of the other eight teams (1). "By the inversion principle, the contract is mine" scores nothing: it is correct and doesn't persuade whoever is left with the bill.
:::

**One step up.** A principal draws the arrow and writes beside it who gains autonomy and who gains work. Solano, the director, measures Firmino by messages sent and Abigail by bills paid. The 10.40 pm notice counted as a success on one dashboard and as a loss on the other. With four people for nine teams, "no" was the only defence he had left Firmino.

## The smallest contract that works is the one that admits most people
The ownership rule looks like a matter of habit. Part of it can be proved. Reduce the contract to a set of operations $K$. Each rule $r$ uses a set $U_r$, and each supplier $f$ offers a set $O_f$.

::: teorema The minimum contract
A contract $K$ serves all the rules in a set $R$ if, and only if, it contains $\bigcup_{r \in R} U_r$. Among all the contracts that serve $R$, that union is the one that admits the largest number of suppliers.
:::

::: demonstracao
Rule $r$ can call only what is in the contract, so it needs $U_r \subseteq K$. Holding for every $r \in R$ is the same as $K$ containing the union. Supplier $f$ meets $K$ when $K \subseteq O_f$. If $K_0$ is the union and $K$ is another contract that serves $R$, then $K_0 \subseteq K$, and every supplier with $K \subseteq O_f$ also has $K_0 \subseteq O_f$. So whoever meets $K$ meets $K_0$, and $K_0$ admits at least the same suppliers.
:::

```python rodar
uses = {"lunch": {"deliver"}, "snacks": {"deliver", "cancel"}}
offer = {
    "farm": {"deliver"},
    "cooperative": {"deliver", "cancel"},
    "market": {"deliver", "cancel", "invoice"},
}


def status(contract):
    rules = [r for r, used in uses.items() if used <= contract]
    fit = [f for f, has in offer.items() if contract <= has]
    return rules, fit


versions = {
    "lunch's minimum": uses["lunch"],
    "union of the uses": uses["lunch"] | uses["snacks"],
    "all the market has": offer["market"],
}
for name, contract in versions.items():
    rules, fit = status(contract)
    print(f"{name}: serves {rules}; fits {fit}")
```

A supplier that publishes the interface tends to publish $O_f$, everything it can do. A user tends to write $U_r$. The theorem states the price of the first choice: the contract that copies the market admits only the market. The farm would serve lunch perfectly well and is left out because it does not issue invoices.

The second result is about change, and comes from the same reasoning. **Adding an operation to the contract breaks no rule and may break suppliers. Removing an operation breaks no supplier and may break rules.** The contract's owner should be whoever feels the change that will be made most often. In a system where the rules evolve, that side is the rule's.

The suppliers' part is a real problem for anyone who publishes interfaces. Java 8 allowed an interface to carry a default implementation precisely so that it could grow without breaking those who already implement it. Khatchadourian and Masuhara proposed that change, through automatic alterations, to 19 open-source projects, and it was not always accepted [@khatchadourian2018, p. 1]. The model of sets ignores parameter types, exceptions and behaviour. Splitting a contract that has grown too large is the theme of the lesson [aula:interfacepequena], and changing one while people are using it is that of [aula:paralela].

## When the contract is a function
If $U_r$ has a single operation, a class with one method is ceremony. In Python, the function is already the contract.

```python rodar
from collections.abc import Callable
from functools import partial

Deliver = Callable[[str, int], str]


def lunch(deliver: Deliver) -> str:
    return "lunch with " + deliver("tomatoes", 10)


def from_farm(item, kilos):
    return f"{kilos} kg of {item} from the farm"


def from_market(branch, item, kilos):
    return f"{kilos} kg of {item} from {branch}"


print(lunch(from_farm))
print(lunch(partial(from_market, "the city branch")))
```

`Deliver` names what the kitchen needs and lives with it: the three conditions of the definition still hold. `partial` plays the adapter's part, fixing the branch that matters only to the market. When a second operation appears that has to go along with the first, such as cancelling *that* delivery, `Protocol` is worth it again, because there is now a state shared by the two.

## The stability metric, and what it says about the kitchen
Martin proposed measuring a package's stability with two counts: $C_a$, how many outsiders depend on it, and $C_e$, how many outsiders it depends on. Instability is $I = C_e / (C_a + C_e)$, from 0, very stable, to 1, very unstable [@martin1994, p. 6].

```python rodar
def measure(arrows, package):
    outgoing = len(arrows.get(package, []))
    incoming = sum(package in targets for targets in arrows.values())
    return outgoing / (outgoing + incoming)


before = {"lunch": ["market"], "market": []}
after = {"lunch": [], "market": ["lunch"], "farm": ["lunch"], "main": ["lunch", "market", "farm"]}
for name, arrows in [("before", before), ("after", after)]:
    print(name, {p: round(measure(arrows, p), 2) for p in arrows})
```

Before, lunch had an instability of 1: nobody depends on it, and it depends on someone. Afterwards, 0. "Stable" here does not mean "does not change". It means **expensive to change**, because others hang from it. Inversion gave the rule freedom from the detail and charged for it: altering the contract now disturbs the farm and the market.

The same article suggests that stable packages should be abstract and unstable ones concrete [@martin1994, p. 6]. The author presents the proposal on the basis of his own experience, without a study relating distance from that ideal line to defects or cost. Use the metric to find the odd package and start the conversation. As a team target it has a predictable flaw: you can improve the number by creating interfaces nobody asked for.

# quebre
## What has been measured, and what each measurement lets you say
The principle is thirty years old and is quoted as settled truth. Its empirical base is smaller than the confidence with which it is taught. These are the studies we read.

| Study | What it looked at | What it found | What it does not let you say |
|---|---|---|---|
| Yang and others, 2008 | 34 open-source Java applications | 5 with no class using injection and 5 with only one | whether using more would have been better |
| Sun and Kim, 2022 | 21 Java projects | no significant difference in maintainability | that injection does not help |
| Laigner and others, 2022 | 6 Java projects and interviews | frequent injection anti-patterns | how much each one costs |
| Cabral and others, 2024 | 100 data scientists | code with SOLID perceived as more understandable | time, accuracy or the separate effect of inversion |
| Stevenson, 2019 | 102 practitioners and 11 systems | 83% consider programming to interfaces important | that real use follows the opinion |

Three of them are worth going through slowly.

**Real use is smaller than the reputation.** Yang, Tempero and Melton looked, by examining the compiled program, for classes that receive their dependencies from outside. Out of 34 applications, 5 had none and another 5 had only one. The one with the most, Hibernate, had 84 classes. Their conclusion is that injection was not being widely applied [@yang2008; @melton2016, p. 229]. The authors warn that the shape of the code does not reveal intention: some of the cases counted may be accidents, or side effects of a design pattern. These are also projects from before 2008, and habits have changed since.

**The experiment is about perception.** Cabral and colleagues took industrial machine-learning code, which raises odour alerts at refineries, and rewrote it according to the five SOLID principles. One group of 48 people saw the rewritten version, and another of 52 saw the original [@cabral2024, p. 4]. Adding the three sites together, every question favoured the rewritten version, at a significance level of 0.1 [@cabral2024, p. 7]. It is one of the few controlled experiments on the subject that we found, carried out partly in Brazil, with practitioners from the state IT company Serpro among the participants. What it measures is how understandable people *found* the code and how far they *agreed* with statements such as "the controller has loose coupling". Nobody measured time, errors or a change actually made. Inversion was assessed together with Liskov substitution, in a single block of questions. And at PUC-Rio, taken alone, the three questions about replacing and decoupling did not reach a significant difference [@cabral2024, p. 9].

**Opinion is strong and comes with a caveat.** Of Stevenson's 102 respondents, 83% considered it important to program to an interface, and the reasons most often given were depending on abstractions, isolating parts and testing. The same respondents warned against overdoing it [@stevenson2019, p. 87]. When he looked at the code of 11 systems, the variation was enormous, to the point of concluding that there cannot be an ideal proportion of interfaces [@stevenson2019, p. 142].

::: limite What is missing
Among the works we read, none directly measured the effect of inverting a dependency, in the sense of this lesson's definition, on the effort of a later change. Verhaeghe and colleagues went in the right direction by comparing, in 126 Java projects, interfaces with changes made together [@verhaeghe2019], but we had access only to the abstract, which describes the question and not the result.
:::

## A metric that could give no other result
The work by Sun and Kim deserves a critical reading, because it teaches you to distrust numbers about code design. They start from a well-known measure, CBO, which counts how many classes each class is connected to. They observe, rightly, that CBO does not tell a dependency that was received from one created with `new`. So they propose DCBO, in which a received dependency weighs half, and define it as CBO minus the number of injected parameters [@sun2022, p. 3].

In artificial projects, DCBO falls as injection rises, and the maintainability worked out from it improves significantly. With ordinary CBO, it does not [@sun2022, p. 5]. It looks like a finding. Now write the definition in another order. If $p$ is the proportion of injection, which they compute as twice the injected parameters divided by CBO, then

$$ \mathrm{DCBO} = \mathrm{CBO} - \frac{p \cdot \mathrm{CBO}}{2} = \mathrm{CBO}\left(1 - \frac{p}{2}\right) $$

DCBO *is* CBO with a discount proportional to injection. Check it against the numbers the article itself publishes for real projects [@sun2022, p. 6].

```python rodar
published = {
    "argouml": (0.12, 9.89, 9.30),
    "poi": (0.17, 7.65, 6.99),
    "ant": (0.26, 8.52, 7.40),
    "tomcat": (0.36, 5.20, 4.26),
    "colt": (0.48, 6.75, 5.13),
    "xerces": (0.50, 5.36, 4.02),
}
for project, (di, cbo, dcbo) in published.items():
    by_formula = cbo * (1 - di / 2)
    print(f"{project:8} published {dcbo:.2f}  by the formula {by_formula:.2f}")
```

All six values match, with a difference of one hundredth in two of them, which is rounding in the published proportion. So "more injection lowers DCBO" is not a discovery about software. It follows from the definition, and would hold for any program, good or bad. The name for this is **circularity**: the hypothesis was built into the instrument.

The authors are honest on the point that matters. In the 21 real projects, neither version of the measure found a significant difference: $p = 0.2253$ with the new metric and $p = 0.9999$ with the old one [@sun2022, p. 6]. They put this down to the narrow range of injection in the projects and to the arbitrary cut between "with" and "without". Those are plausible explanations. The other one, that there is no effect on this kind of measure, fits the data equally well. The remark about circularity is the lesson's, not the authors'.

Take the question to any quality dashboard: **what code would have to exist for this metric to contradict what we want to prove?** If there is none, it does not measure. It repeats.

## Anti-patterns that keep up appearances
Rodrigo Laigner studied the subject for his master's at PUC-Rio [@laigner2020], and later with colleagues in an extended version. The catalogue has 12 injection anti-patterns in Java, searched for by a tool in four open-source projects and two closed ones, and put to practitioners for their opinion. At least nine appeared frequently [@laigner2022, p. 1]. Three speak directly to this lesson:

- **Concrete class injection.** The class receives the dependency from outside, but the declared type is the concrete one. It is injection without inversion, spelt out in full.
- **Direct call to the container.** Instead of receiving what it needs, the class asks the container. Dependence on the market has become dependence on the tool.
- **Open window.** The injected object is passed on to other methods or other classes, and before long nobody knows who depends on it.

The study is about Java, with an injection container in the middle. In Python, one version of the second case is a global module with a dictionary of services. The symptom is identical: the function's signature does not tell you what it needs, and you find out by running it.

There is also the cost of magic. Containers usually resolve the links by reflection, at run time, and that gets in the way of editor features such as finding callers and renaming safely [@sun2022, p. 3]. Wiring the parts by hand, in a `main` function, takes more lines and holds no surprises.

## The double that agrees with everything
Inversion opens the door to testing with a double. A problem comes in through the same door. `TestSupplier`, in the lesson's fix, always delivers, at once, what was ordered. The real market is late, sends short crates and sometimes does not answer. The tests go green in a world that does not exist.

The study by Spadini and colleagues of four Java systems shows that web services and databases are the dependencies most often replaced by doubles [@spadini2017, p. 6], which are exactly this lesson's details. Among the difficulties reported is keeping the double's behaviour the same as the original's [@spadini2017, p. 1]. The subject has become more urgent with agents that write code: in 2025 repositories, 36% of the test commits made by agents added doubles, against 26% of the others [@hora2026, p. 2]. The authors do not measure whether those tests are worse. They draw attention to the risk.

The answer is a single set of contract tests, run against the double and against the real adapter. That is the subject of the lesson [aula:substituir].

## When not to invert
**When the detail is more stable than the rule.** `math`, `datetime`, the language's own list. A contract in front of them only adds reading.

**When the contract would have to hide a difference that matters.** A local supplier answers in microseconds and a remote one may not answer. If the contract treats the two as equal, the rule will call it a thousand times inside a loop, because nothing warned that each call crosses the network. Put an operation in the contract that takes the whole list.

**When the contract becomes the minimum that everyone can do.** To fit any database, it loses transactions, range queries and everything else that led you to choose that database. You pay for a feature and forbid yourself to use it.

**When there is no second case yet, nor a test that needs one.** A contract designed from a single example copies the example. The lesson [aula:abstracao] deals with this point.

**When the team cannot change the contract.** If whoever looks after the rule has no authority over the interface, the inversion exists only in the diagram.

# agora
## Exercises, from the first to a qualifying one
::: exercicio Inject, invert, both or neither
Classify each case. (a) `Report` creates a `PostgresConnection` in its constructor. (b) `Report` receives a ready `PostgresConnection`. (c) `Report` receives a `Reader`, an interface published in the Postgres package, with the method `run_sql(text)`. (d) `Report` receives a `SalesSource`, defined next to the report, with the method `sales_of_month(month)`. (e) `Report` calls `services["sales"]`, a global dictionary.
:::
::: solucao
(a) Neither. (b) Injection: it receives a ready object, but knows the concrete type. (c) Injection with an interface and without inversion. The Postgres package owns the contract, and `run_sql` is the detail's vocabulary. If the data came from a file, the contract would be no use. (d) Both. (e) Service locator: there is no dependency on the detail in the code, and the dependency on the dictionary is hidden from the signature.

Case (c) is the one that misleads most in review, because it has an interface, it has injection and it has a test with a double. It fails only the question about the words.
:::

::: exercicio A supplier that sells by the crate
The depot sells tomatoes in sealed 4-kilo crates, with `buy(code, crates)`. The kitchen wants `deliver(item, kilos)` and accepts receiving up to less than 4 kilos too many, never too few. Write the adapter and show that it meets the agreement for 4, 10 and 12 kilos. Where should this rounding rule be written down?
:::
::: solucao
```python rodar
import math


class CrateDepot:
    def buy(self, code, crates):
        return {"code": code, "kilos": crates * 4}


class DepotAdapter:
    codes = {"tomatoes": "TOM-4"}

    def __init__(self, depot):
        self.depot = depot

    def deliver(self, item, kilos):
        crates = math.ceil(kilos / 4)
        receipt = self.depot.buy(self.codes[item], crates)
        return receipt["kilos"]


supplier = DepotAdapter(CrateDepot())
for kilos in [4, 10, 12]:
    received = supplier.deliver("tomatoes", kilos)
    meets = kilos <= received < kilos + 4
    print(f"asked {kilos}, received {received}: {meets}")
```

The rule "never too few, and at most one crate too many" belongs to the contract, because the kitchen is the one that knows what to do with a surplus. The way of getting there, `math.ceil`, belongs to the adapter. If the tolerance stays only inside the adapter, the next supplier will round down without anyone noticing.
:::

::: exercicio An architecture rule that fails by itself
Write a checker that takes a project, with the name and code of each file, and a list of forbidden pairs of packages, and points out the file and line of each violation. It should also find an import hidden inside a function. What can it not see?
:::
::: solucao
```python rodar
import ast

project = {
    "rule.lunch": "from rule.contracts import Supplier",
    "rule.contracts": "from typing import Protocol",
    "rule.menu": "def build():\n    from detail.spreadsheet import read",
    "detail.market": "import socket",
    "detail.spreadsheet": "import csv",
    "main": "import rule.lunch, detail.market",
}
forbidden = [("rule", "detail"), ("detail", "main")]


def imports(code):
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.ImportFrom) and node.module:
            yield node.module, node.lineno
        elif isinstance(node, ast.Import):
            for alias in node.names:
                yield alias.name, node.lineno


def violations(project):
    for file, code in project.items():
        for target, line in imports(code):
            pair = file.split(".")[0], target.split(".")[0]
            if pair in forbidden:
                yield f"{file}, line {line}: imports {target}"


print("\n".join(violations(project)))
```

`ast.walk` goes through the whole tree, which is why it finds the import inside `build`. The checker does not see `importlib.import_module(name)`, nor a name put together at run time, nor a dependency that goes through a configuration file or a database table. The constraint language by Terra and Valente, created in Brazil for Java, states the same limit: it does not reach dependencies created by reflection [@terra2009, p. 1076].

It is worth doing all the same. Applying that language to a real system of about 240,000 lines and more than 2,300 classes, they found 194 classes that violated the planned architecture [@terra2009, p. 1074]. A rule that exists only in the diagram comes apart in silence.
:::

::: exercicio From how many changes
A shipping rule uses a carrier's price table. Creating the contract and the adapter costs 5 hours. Each change of format by the carrier would cost 4 hours in the rule. The contract saves 0.02 hours in each of 150 test runs a year. There are 100 readings a year, with a detour of 0.05 hours. How many format changes a year make the contract pay for itself within 2 years?
:::
::: solucao
The tests save $150 \cdot 0.02 = 3$ hours a year, and the readings charge $100 \cdot 0.05 = 5$. To pay back 5 hours in 2 years, the yearly balance must be at least $2.5$. So $4\lambda + 3 - 5 \ge 2.5$, which gives $\lambda \ge 1.125$. You need a little more than one change a year. With exactly one, the yearly balance is 2 and the contract takes two and a half years.

The sum is sensitive to the reading detour, the number that fewest people measure. With 0.03 hours instead of 0.05, the threshold falls to $0.625$. Before arguing about the carrier's future, improve the contract's name.
:::

::: exercicio When inverting creates a cycle
This one would fit in a qualifying exam. Let $D$ be a dependency graph with no cycles and with $(r, d) \in D$. Consider two ways of inverting. In form A, the contract lives inside $r$: remove $(r, d)$ and add $(d, r)$. In form B, the contract is a new module $k$, with no dependencies: remove $(r, d)$ and add $(r, k)$ and $(d, k)$. Determine exactly when each form produces a cycle, and prove it.
:::
::: solucao
**Form B never creates a cycle.** A cycle in the new graph would have to use a new arrow, because $D$ without $(r, d)$ has no cycles. The new arrows arrive at $k$, and none leaves $k$. No cycle passes through a vertex with no way out.

**Form A creates a cycle if, and only if, there is a path in $D$ from $r$ to $d$ other than the direct arrow.** Suppose the path exists. It does not use $(r, d)$: if it did, either it would come back to $r$, forming a cycle in $D$, or it would start with that arrow and go on from $d$ to $d$, another cycle. So it survives the removal, and with $(d, r)$ it closes into a cycle. In the other direction, suppose there is a cycle in the new graph. It uses $(d, r)$, by the argument for form B. The rest of the cycle is a path from $r$ to $d$ made of arrows of $D$ without $(r, d)$, and is therefore different from the direct arrow. $\square$

The program checks the equivalence on every acyclic graph of four modules, with the vertices in a fixed order, that contains the arrow from $r$ to $d$.

```python rodar
from itertools import combinations, product

nodes = "rabd"
pairs = list(combinations(nodes, 2))


def arrives(arrows, begin, to):
    seen, queue = {begin}, [begin]
    while queue:
        x = queue.pop()
        for a, b in arrows:
            if a == x and b not in seen:
                seen.add(b)
                queue.append(b)
    return to in seen


def has_cycle(arrows):
    return any(arrives(arrows, b, a) for a, b in arrows)


def check():
    total = creates = 0
    for choice in product([0, 1], repeat=len(pairs)):
        arrows = {p for p, used in zip(pairs, choice) if used}
        if ("r", "d") not in arrows:
            continue
        total += 1
        rest = arrows - {("r", "d")}
        together = rest | {("d", "r")}
        separate = rest | {("d", "k"), ("r", "k")}
        assert has_cycle(together) == arrives(rest, "r", "d")
        assert not has_cycle(separate)
        creates += has_cycle(together)
    return total, creates


total, creates = check()
print(f"graphs with the arrow r -> d: {total}")
print(f"form A creates a cycle in {creates}; form B, in none")
```

In almost half the cases, the form most often taught creates a cycle. In so small a graph the fraction does not represent real projects, but the reason is general: a second path is all that is missing to close the loop. So before you put the contract next to the rule, work out the reach. If the detail still appears without the direct arrow, remove the other path first, or use a separate module.
:::

## A small research plan
**Question.** In open-source Python projects, does the contract live with the user or with the supplier?

**Method.** Choose 30 projects by a criterion written beforehand, such as size and activity in the past year. With `ast`, locate classes that inherit from `Protocol` or from `ABC`. For each, record which package it is in, which packages use it as a parameter annotation and which packages contain classes that meet it. Classify it as "the user's", "the supplier's" or "separate".

**What is measured.** The proportion of each position and, in a sample of 50 contracts, who made the last five changes.

**Threats to validity.** Structural conformance is invisible to a search by name, so suppliers will be undercounted; use a type checker on the sample to estimate by how much. A package is a rough stand-in for a team. Popular open-source projects are largely libraries, and libraries have a reason to publish the interface on the supplier's side.

**What would already be a result.** If almost all the contracts are with the supplier, practice departs from what this lesson recommends, and the next question is whether that costs anything.

# lembrar
## Where serious people disagree
::: debate Does the contract stay with the user or with the supplier?
**With the user.** This is the Go language's guidance, which also recommends not creating interfaces on the implementer's side only to help with doubles, and returning concrete types so that new methods can be added without breaking anyone [@gowiki]. Robinson reaches a similar place for services [@robinson2006].

**With the supplier.** This is the route of libraries with many unknown clients. Whoever publishes a standard for access to databases cannot expect each client to write its own, and the single contract lets third parties provide compatible implementations.

**When each side is right.** If the users are known and few, the user's contract is smaller and more honest. If the users are unknown and many, the supplier's contract becomes a standard, and each client's rule can still have its own, smaller one, with an adapter in between. The two positions live together in the same system. The conflict appears when someone applies the second inside a single product, with a single client, and calls it inversion.
:::

::: debate Do more interfaces make the code better?
Stevenson found authors who recommend writing at least 80% of the code in terms of interfaces, and the wording that no dependency should point to a concrete class [@stevenson2019, p. 16]. His data, with very large variation between systems, led to the opposite position: there is no ideal proportion, and it is worth more to look at the concrete dependencies left over than to count the abstract ones [@stevenson2019, p. 142]. This lesson takes the second position. Ask of each concrete dependency whether it gets in anyone's way, instead of chasing a percentage.
:::

## Where inversion turns up after this lesson
The same idea changes its name with the scale. When the whole application talks to the world through contracts of its own, we have [aula:hexagonal]. When the direction rule holds for whole layers, we have [aula:limpa]. And the choice of what to hide behind the contract, which this lesson took as given, is the decision discussed in [aula:ocultar]. Anyone who understands the arrow between two files already understands all three.

## What is still open
| Question | How to investigate | Data | Main threat |
|---|---|---|---|
| Does inverting reduce the effort of the next change? | experiment with a real task of changing supplier, measuring time and errors | two versions of the same code | the chosen task favours the inverted version |
| Does the perceived benefit become accuracy? | repeat Cabral's design with questions that have a checkable answer | the study's open material | participants who recognise the principle |
| How many changes does the gain come from? | history of projects before and after the contract was created | commits that touch rule and detail together | whoever creates a contract also changes other things |
| Do doubles generated by agents drift further from the real thing? | run the same tests against the double and against the service | repositories with both | real services that cannot be called |

The second row answers an explicit request from the authors, who call for replications with more varied participants, objects and tasks [@cabral2024, p. 10]. The fourth starts from a study that describes how frequent doubles are and leaves their quality as an implication to be examined [@hora2026]. The first two questions look the same and are not: one measures what people do; the other, what they understand.

**What would change this lesson's conclusion.** An experiment with change tasks in which the inverted version saved no time and reduced no errors, with experienced people and in more than one system, would weaken the recommendation for almost everything except testing without a network, which is a logical consequence and not a statistical average. A result showing equal gains with the contract on the supplier's side would bring down the part about ownership, which today rests on argument and experience.

## What to take to the next review
Four questions, in one minute, in front of any new interface:

1. Which words in it exist only because of this supplier?
2. Who approves a change to it?
3. Is there another path from the rule to the detail?
4. What does it say about failure?

If the answers are "none", "whoever looks after the rule", "no" and "it is written down", the dependency has been inverted. If one is missing, the interface may still be useful, and the right name for it is another one.
