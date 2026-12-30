# ideia
## The right size exists only in relation to somebody
"Small interface" sounds like advice about counting methods. The principle says something else. A one-method contract can be too large, if nobody uses it. A ten-method one can be exactly the right size, if everybody uses all ten. Size is a relation between the contract and whoever uses it.

::: definicao Use and excess
Let $M$ be the set of operations of a contract and, for each client $c$, let $U(c) \subseteq M$ be the set of operations it calls. The **excess** of $c$ is $M \setminus U(c)$: what it receives and does not use. The contract is the size of its use when the excess of every client is empty.
:::

Robert Martin published the principle in 1996, in a column for people who programmed in C++, under the name of interface segregation. The statement is short: no client should be forced to depend on operations it does not use. A "fat" interface is one that breaks up into groups of operations, each group serving a different set of clients [@martin1996, p. 1 and 5].

The most interesting detail of the text is hardly ever taught. We usually think of the interface pushing changes on to its clients. Martin draws attention to the **opposite force**: often it is a client that forces the interface to change [@martin1996, p. 4]. Put the two forces together and the problem appears. Client A asks for a new operation. The interface changes. Client B, which never heard of that operation, is hit. The large interface linked A and B, which did not know each other.

## The original example is a door with an alarm
Martin starts from a security system with a contract `Door`: lock, unlock, say whether it is open. One of the doors has to sound an alarm if it stays open for too long, and for that it needs to be told by a clock. The hasty solution puts the notification method in the contract of **every** door. Ordinary doors gain an empty method that does nothing, for the benefit of a single one [@martin1996, p. 2-3].

It is Zélia's case, made worse. Her `sell` shouted with `NotImplementedError`. An empty method does not shout: it accepts the call and does nothing. The lesson [aula:substituir] deals with the broken agreement; what matters here is **why** somebody wrote an empty method. The contract asked for it.

## Role interface and header interface
Martin Fowler named the two ways of designing. A **header interface** copies all the public methods of the class. A **role interface** is born of a specific conversation between supplier and user, and the same class usually fulfils several roles [@fowler2006]. He prefers the second and states the cost: it is more work, because each collaboration has to be looked at, while copying the header takes no thought.

Fowler also records a legitimate discomfort. A role interface seems to depend on whoever uses it, and many people argue that a service should publish what it offers without caring about who will use it. The two positions suit different situations.

| Situation | Who knows the clients | What tends to work |
|---|---|---|
| Inside one project | everybody, with a search | a role, written next to the user |
| Public library | nobody, completely | a few general, stable contracts |
| Service between teams | partly, from access logs | a general contract with a choice of what comes back |

## Three neighbours that get confused with this principle
- **One reason to change** looks inwards: who asks for changes to the module. That is the lesson [aula:srp]. Here the view comes from outside: what each client sees. A class with a single owner may have clients that use different halves of it.
- **Depending on the contract** decides which way the arrow points, the subject of [aula:inverter]. This principle decides how **wide** the arrow is.
- **Least privilege** is a security rule from 1975: each program should operate with the smallest set of permissions needed for the job [@saltzer1975, principle f]. The argument is a relative, because it limits the damage of an error. The difference is force. A denied permission blocks the call. A small `Protocol` in Python only warns those who use the checker.

# imagine
## The advert gets the applicant right and forgets the employer
The analogy shows well the side of whoever fulfils the contract: demanding too much drives away someone who would do a part. It leaves out the other side.

- **The employer pays as well.** Whoever depends on a post with three functions has to know what to do when any of the three changes. In code, that is the more frequent cost.
- **Three adverts have to be read.** With thirty, nobody finds theirs. Splitting moves the effort, from the demand to the search.
- **Zélia can decline the post.** A class does not decline. It accepts the whole contract and lies in one method. The long advert drives people away; the long interface corrupts.

# preveja
## Checking that a method exists checks almost nothing
Python lets you test, while the program is running, whether an object fulfils a `Protocol`. It looks like the solution to Zélia's problem. Predict how many times `True` appears.

```python rodar
from typing import Protocol, runtime_checkable


@runtime_checkable
class Seller(Protocol):
    def sell(self, how_many: int) -> str: ...


class Zelia:
    def sell(self, how_many):
        raise NotImplementedError("Zélia does not sell")


class Stall:
    def sell(self):
        return "sold, no idea how many"


class Ruth:
    sell = None


for person in [Zelia(), Stall(), Ruth()]:
    print(type(person).__name__, isinstance(person, Seller))
```

Zélia has the method and refuses the work: `True`. The stall sells without receiving the quantity: `True`. Only Ruth, whose `sell` is `None`, was left out. The documentation warns that this test looks at the presence of the attributes and ignores their signatures [@typing].

The type checker sees more: it flags the stall, because the signature does not match. Zélia still passes, because no signature says "this method refuses". What remains is the way out from the first pass: do not give her the method.

## Three common bets, and what the data say
| Bet | What was measured |
|---|---|
| "My method needs the whole object" | Among the parameters that could be analysed in 19 Java programs, 94% had a type with more methods than necessary [@malayeri2009, p. 4-5] |
| "Interfaces are nearly all huge" | In 42,318 public interfaces with uneven use, the median was 4 methods; the largest had 370 [@romano2014, p. 6] |
| "Whoever receives a large piece of data uses a good part of it" | In seven systems that queried web services, the median was 93.5 fields received, and 5.5 were enough [@brito2019, p. 7] |

The three rows together tell a story. The typical interface is small, and even so each client uses little of what it receives. The problem does not live only in the giants.

# rodar
## Excess has a measure, used in research
The **usage cohesion** of an interface is the average, over its clients, of the fraction of operations each one uses. With $n$ clients:

$$ \mathrm{IUC} = \frac{1}{n} \sum_{c} \frac{\lvert U(c) \rvert}{\lvert M \rvert} $$

It equals 1 when everybody uses everything. The complement, $1 - \mathrm{IUC}$, is the average fraction of excess. The measure was born for services and was taken to Java interfaces by Romano and Pinzger [@romano2011, section II]. With the museum from the challenge:

```python rodar
def iuc(operations, screens):
    uses = [len(use & operations) / len(operations) for use in screens if use & operations]
    return sum(uses) / len(uses)


museum = {"open", "guide", "sell", "count", "close"}
screens = [{"open", "close"}, {"guide"}, {"sell", "count"}]
print("one contract:", round(iuc(museum, screens), 3))
for role in screens:
    print(sorted(role), iuc(role, screens))
```

The single contract scores 1/3: on average, each screen carries two thirds of operations that belong to others. The three roles score 1.

## The roles can be computed
In the challenge's data, no operation was shared between screens. Life is seldom like that. Suppose every screen also needs `count`, and that shop and till share `sell`. Where do you cut?

::: definicao Atoms of use
Two operations are equivalent when they are used by exactly the same clients. The classes of this equivalence are the contract's **atoms of use**.
:::

::: teorema The coarsest division with no excess
Consider the divisions of $M$ into separate contracts, in which each client asks for the contracts that contain something it uses, and suppose every operation has at least one client. A division leaves nobody with excess if, and only if, each contract fits inside one atom. The division into atoms has the fewest contracts among those that leave no excess, and with $n$ clients it has at most $\min(\lvert M \rvert,\, 2^n - 1)$ contracts.
:::

::: demonstracao
There is no excess when, for every contract $B$ and every client $c$, either $c$ uses nothing of $B$ or it uses the whole of $B$. That says that two operations in $B$ always have the same clients, in other words that $B$ lies inside an atom. It holds in both directions.

If each contract lies inside an atom and the division covers $M$, each atom is the union of one or more contracts. So there are at least as many contracts as atoms, and the division into atoms reaches that minimum.

Each atom corresponds to a non-empty set of clients, and different sets give different atoms. There are $2^n - 1$ non-empty sets. And there are no more atoms than operations, because each has at least one.
:::

```python rodar
uses = {
    "gate": {"open", "close", "count"},
    "tour": {"guide", "count"},
    "shop": {"sell", "count"},
    "till": {"sell", "refund", "count"},
}
atoms = {}
for operation in sorted(set().union(*uses.values())):
    clients = tuple(sorted(c for c, use in uses.items() if operation in use))
    atoms.setdefault(clients, []).append(operation)
for clients, operations in atoms.items():
    print(operations, "<-", ", ".join(clients))
for client, use in uses.items():
    print(
        client,
        "asks for",
        sum(client in c for c in atoms),
        "contracts",
    )
```

The program found five atoms. The result is correct and not very practical: two contracts have a method used by a single screen, and the till has to ask for three. **Zero excess is an extreme, and not a goal.**

## How much each extra contract gives back
The useful question is another one: with $k$ contracts, what is the smallest possible excess? With six operations, every division can be tried.

```python rodar
def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield [{first}] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1 :]


def excess(partition, uses):
    return sum(len(block - use) for use in uses for block in partition if block & use)


uses = [
    {"open", "close", "count"},
    {"guide", "count"},
    {"sell", "count"},
    {"sell", "refund", "count"},
]


def table():
    every = list(partitions(sorted(set().union(*uses))))
    least = {k: min(excess(p, uses) for p in every if len(p) == k) for k in range(1, 7)}
    return len(every), least


how_many, least = table()
print(how_many, "possible divisions")
for k, value in least.items():
    print(k, "contracts, least excess", value)
```

```svg alt="Bar chart of the least excess: 14 with one contract, 8 with two, 4 with three, 1 with four, 0 with five and with six" legenda="Each bar is the smallest excess possible with that number of contracts. The first cuts return a lot. After the fourth, almost nothing."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M50 24V214H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="64" y="45" width="38" height="168" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="83" y="36" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">14</text><text x="83" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="118" y="117" width="38" height="96" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="137" y="108" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">8</text><text x="137" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="172" y="165" width="38" height="48" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="191" y="156" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="191" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="226" y="201" width="38" height="12" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><text x="245" y="192" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="245" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="280" y="209" width="38" height="4" rx="2" fill="#c084fc" stroke="none" stroke-width="2" /><text x="299" y="204" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="299" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="334" y="209" width="38" height="4" rx="2" fill="#c084fc" stroke="none" stroke-width="2" /><text x="353" y="204" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="353" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="218" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">number of contracts</text><text x="56" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">least excess</text><text x="228" y="150" font-size="15" fill="#34d399" text-anchor="start">excess 1, with names</text><path d="M244 158V178" stroke="#34d399" stroke-width="2"/><text x="276" y="186" font-size="15" fill="#c084fc" text-anchor="start">zero excess</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M83 45L137 117L191 165L245 201L299 209L353 209"/></circle></svg>
```

The curve falls quickly and then almost stops. The second contract removes six units of excess, the fourth removes three and the fifth, one. With four contracts a single excess remains: the shop receives `refund` together with `sell`. Perhaps that is acceptable. Perhaps not: a refund gives money back, and the designer may not want the shop even to see that operation. **The sum shows the price. The meaning of the operation decides.**

Trying every division works only with few operations. With six, there are 203. The number grows explosively. Romano and colleagues mention a service with 118 operations, in which the groups of 20 alone would be about $2 \times 10^{21}$ [@romano2014, p. 3]. That is why they used an approximate search, with two aims at once: raising usage cohesion and lowering the number of contracts.

# linhas
## The contract lives next to whoever uses it
In the first pass, `Guide` was written close to `tour`, and neither Zélia nor Ivo mentions it. That is possible only because Python's `Protocol` compares the **shape**: anyone with the methods and compatible signatures will do, without declaring anything [@pep544]. In languages that require a declaration, such as Java, the class has to list the contracts it fulfils.

The difference changes the price of splitting. With declarations, creating a new role forces you to edit every class that fulfils it, and library classes cannot be edited. With shapes, the role is born where it is used and no class changes. The Go language followed this path, and its official guide says that interfaces of one or two methods are common there [@effectivego].

Malayeri and Aldrich measured what happens when the language charges for the declaration. In 19 Java programs, methods used on average 3.5 operations of the parameter they received, and the declared type offered 37.8 [@malayeri2009, p. 4]. For 91% of the parameters analysed, no type of the exact size existed. People knew what they used and had no way of saying so without paying.

```svg alt="Thirty-eight squares, of which three and a half are filled in yellow and the rest are grey" legenda="Each square is one operation of the declared type; the average was 37.8. In yellow, the ones the method calls. All the grey is contract it receives and does not use."
<svg viewBox="0 0 400 208" font-family="system-ui"><rect width="400" height="208" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">an average parameter in Java</text><rect x="20" y="42" width="22" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><rect x="48" y="42" width="22" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><rect x="76" y="42" width="22" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><rect x="104" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#facc15" stroke-width="2" /><path d="M104 46q0-4 4-4H115V64H108q-4 0-4-4z" fill="#facc15"/><rect x="132" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="160" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="188" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="216" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="244" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="272" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="300" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="328" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="356" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="20" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="48" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="76" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="104" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="132" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="160" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="188" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="216" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="244" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="272" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="300" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="328" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="356" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="20" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="48" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="76" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="104" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="132" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="160" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="188" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="216" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="244" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="272" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="300" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="328" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="20" y="144" width="20" height="20" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><text x="50" y="160" font-size="15" fill="#facc15" text-anchor="start">used: 3.5 on average</text><rect x="20" y="174" width="20" height="20" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="50" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">received, not used</text></svg>
```

The same study works out the price of saying it. Creating a new interface for each case would increase the number of interfaces by 313% on average [@malayeri2009, p. 5]. And the authors reject the tempting conclusion. They do not recommend making every parameter as general as possible, because the method may come to need more operations, and a tight contract would hinder that evolution. Examining the cases by hand in two programs, they judged 58% and 66% of the generalisations useful [@malayeri2009, p. 6].

::: limite The reach of this figure
The comparison of 3.5 with 37.8 holds for the 15% of parameters the analysis could examine. The others were primitive types, text, unused parameters or objects passed on to libraries [@malayeri2009, p. 4]. The programs date from before 2009, and usefulness was judged by the authors themselves.
:::

## Small for the implementer, large for the user
One device undoes part of the conflict: require little and offer a lot. Python's standard library does this with its collection contracts.

```python rodar
from collections.abc import Mapping, MutableMapping


class Timetable(Mapping):
    def __init__(self, **hours):
        self._hours = hours

    def __getitem__(self, day):
        return self._hours[day]

    def __iter__(self):
        return iter(self._hours)

    def __len__(self):
        return len(self._hours)


museum = Timetable(saturday=14, sunday=10)
print(
    museum.get("monday", "closed"),
    "saturday" in museum,
    dict(museum.items()),
)
for kind in [Mapping, MutableMapping]:
    public = [n for n in dir(kind) if not n.startswith("_")]
    print(
        kind.__name__,
        "requires",
        len(kind.__abstractmethods__),
        "and offers",
        public,
    )
```

`Timetable` wrote three methods and gained `get`, `items`, `keys`, `values` and the test with `in`. They are derived from the three. The implementer sees a contract of three operations. The user sees one of eight or more.

```svg alt="On the left a narrow box with three required operations; on the right a tall box with get, keys, items, values, in and equality; dashed lines link the two" legenda="One interface with two widths. Whoever implements Mapping writes three operations. Whoever uses it receives several, computed from the three."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="76" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">who implements</text><text x="324" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">who uses</text><rect x="16" y="86" width="120" height="70" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="76" y="117" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">3</text><text x="76" y="142" font-size="15" fill="#34d399" text-anchor="middle">required</text><rect x="258" y="40" width="128" height="164" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="322" y="64" font-size="16" fill="#6aaeff" text-anchor="middle">get</text><text x="322" y="90" font-size="16" fill="#6aaeff" text-anchor="middle">keys</text><text x="322" y="116" font-size="16" fill="#6aaeff" text-anchor="middle">items</text><text x="322" y="142" font-size="16" fill="#6aaeff" text-anchor="middle">values</text><text x="322" y="168" font-size="16" fill="#6aaeff" text-anchor="middle">in</text><text x="322" y="194" font-size="16" fill="#6aaeff" text-anchor="middle">==</text><path d="M136 86L258 40M136 156L258 204" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="197" y="117" font-size="15" fill="#facc15" text-anchor="middle">the rest</text><text x="197" y="137" font-size="15" fill="#facc15" text-anchor="middle">is derived</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 150L254 196"/></circle></svg>
```

This separates two widths that the word "interface" mixes up.

| Width | Who feels it | What makes it too large |
|---|---|---|
| **required**: what has to be written | the implementer | methods that do not derive from the others and that not everybody can fulfil |
| **offered**: what can be called | the user | operations the client should not see, or that change because of others |

A derived method forces nobody to lie, so it costs almost nothing on the first side. The second row still applies. Notice that the library separated `Mapping` from `MutableMapping`: reading and altering are different roles. A function that only looks things up should ask for `Mapping`. The checker then rejects a change made by mistake.

## A small contract can become protection, if the object is small too
`tour` receives Ivo through the contract `Guide`, and Ivo still knows how to sell. The contract informs. To **prevent**, you have to hand over another object, one that has only the permitted operation.

```python rodar
class Ivo:
    def guide(self, group):
        return f"Ivo guides {group}"

    def sell(self, how_many):
        return f"Ivo sold {how_many}"


class GuideOnly:
    def __init__(self, person):
        self.guide = lambda group: person.guide(group)


def tour(guide):
    try:
        return guide.sell(3)
    except AttributeError:
        return guide.guide("the school")


print(tour(Ivo()))
print(tour(GuideOnly(Ivo())))
print(Ivo().guide.__self__.sell(1))
```

In the first call, a badly behaved `tour` made a sale. In the second, it received `GuideOnly` and found nothing to sell with. The third line shows that not even the loose method is isolated: in Python, `Ivo().guide` carries the whole object in `__self__`. Anyone who wants to get round `GuideOnly` can do it too, by examining the stored function. This protects against mistakes, and not against attack.

The idea has a strong version. In the capability model studied by Mark Miller, a reference to an object is at once its name and its permission. Each part reaches only what it was given, and reducing power means handing over a narrower reference [@miller2006, p. 16-18]. The size of the interface becomes the size of the access. The language has to help, by forbidding the short cuts Python allows.

Do people ask only for what they need? Felt and others examined 940 Android applications. About a third asked for permissions they did not use. The excess was small: more than half of those asked for a single extra one, and 6% asked for more than four. The main cause was not greed. The documentation gave the permissions of 78 methods, and tests found a requirement in 1,259 [@felt2011, p. 1]. **Whoever does not know what an operation requires asks for more.** It holds for contracts: the right size depends on somebody being able to find out what they use.

## Handing over the whole object under another name
There is one more step that often undoes the work. Suppose three small contracts and a class `Services` with all three inside, to make them convenient to pass around. Every function receives `Services`. The roles were separated and glued together again.

Martin describes this trap in his cash machine example. He separates the contracts for deposit, withdrawal and transfer, considers gathering them in one globally accessible class and concludes that it **recombines** what had been separated: whoever wants one comes to depend on all three [@martin1996, p. 12]. In the same text he asks how to pass two roles fulfilled by the same object, and the answer he discusses is two parameters, one per role. It looks odd to pass the same object twice. The signature, however, tells the truth: this function guides and sells.

# quebre
## The largest library in the Java world turned the principle down, with a reason
The most studied case of a large contract is a choice. Java's collections have optional operations: a list that cannot be altered has the method `add`, and it throws `UnsupportedOperationException`. It is Zélia's `sell`, in the standard library.

The library's team explains the decision in an official document. Separating "alterable" from "not alterable" asked for four new interfaces. Then would come the append-only ones, the fixed-size ones and the corresponding iterators. The hierarchy would explode, and errors at run time would still remain. They considered it a reasonable engineering compromise to have a very small set of core interfaces that may fail [@javafaq].

::: debate Explosion or exaggeration?
Malayeri and Aldrich returned to the case with data. The designers spoke of at least 25 more interfaces. Counting the combinations that the sampled programs actually used, it would be 18, in a library with 27: an increase of 67%. There were 50 iterator classes that did not allow removal and 19 collections that allowed only reading [@malayeri2009, p. 8].

Both sides look at the same number and conclude different things, because they weigh different costs. The public library has millions of readers, and each interface is a name to learn and a commitment for ever. The study has in mind a language in which the type would need neither name nor declaration.

This lesson's reading: Java's decision was defensible **given** the price the language charged. In Python, with `Protocol`, a project that keeps repeating `NotImplementedError` does not have the same excuse.
:::

## Interfaces with uneven use change more, and the cause is not proved
Romano and Pinzger measured ten open Java projects. Usage cohesion had the strongest correlation with the number of changes to the interface: a median of $-0.605$, that is, the more uneven the use, the more changes [@romano2011, table III]. It is the best piece of data in favour of the principle, and it calls for three provisos.

1. **Size.** The number of methods also correlates with changes, with a median of 0.505 [@romano2011, table III]. And it appears in the denominator of usage cohesion. A large interface tends to have low cohesion and more places to change. Part of the relation may be arithmetic. This proviso is the lesson's own.
2. **Direction.** Popular interfaces attract varied requests, which increase unevenness and changes at the same time.
3. **Remedy.** Showing that a fat interface changes more does not show that splitting it reduces the changes. In the later study, with 42,318 interfaces, the algorithm split them into more cohesive parts, and the authors say they have not yet asked programmers what they thought of the result [@romano2014, section VIII].

On understanding, there is one direct piece of data. In the experiment with 100 data scientists, the questions on this principle showed a significant difference in favour of the divided code, with a medium to large effect [@cabral2024, p. 9]. These are opinions of people who read fragments of code, at a significance level of 0.1, and not measures of time or error.

And there is one that goes against intuition. In Sjøberg's study with six professionals, the "refused bequest" smell, in which a class inherits what it does not want, was associated with **less** maintenance effort [@sjoberg2013]. It is not the same fault, and the sample is small. The result acts as a brake: a method that is surplus sometimes bothers the reviewer more than the maintainer.

## Is a small interface more usable? Size alone does not answer
Intuition says that fewer operations mean less to learn. Research on the usability of APIs, the interfaces a program offers to programmers, gives a more interesting answer.

Myers and Stylos summarise more than a decade of studies. They report finding no correlation between the number of elements in an API and how usable it is, as long as the names were appropriate and the organisation was good. Something else weighed: finding things. In a small laboratory study, people were 2.4 to 11.2 times faster when the method was on the class where they expected it. And the chance of finding the right class was affected by how many others were in the same package [@myers2016, p. 63 and 67].

Robillard asked those who suffer. Among 74 Microsoft professionals who reported obstacles when learning an API, 50 mentioned a lack of material, such as examples and documentation, and 36 mentioned the structure of the API itself [@robillard2009, p. 30]. In the interviews, many people needed to know the **intention** of the design to choose between similar paths.

::: debate Does splitting help or hinder whoever is searching?
This principle asks for smaller contracts. The usability studies warn that each new contract is one more name in the list somebody has to search. The two are reconciled by the **role** of each person. Whoever receives a small contract already has it in hand: they read it and use it. Whoever comes from outside and looks for where to begin gains from a few well-named doors.

One way out combines both: a wide entrance that newcomers can find, and narrow contracts in the internal signatures.
:::

**A few functions can also hide an enormous interface.** Luiz Marques Afonso, in a thesis at PUC-Rio, analyses a connection API with a protocol he calls narrow: one generic function receives the name of an option and a value, and dozens of behaviours pass through it. Among them, whether or not to check the server's identity. The similar names of the options and the lack of examples led many people to switch the check off without noticing what they were doing [@afonso2015, p. 127-129]. `configure(name, value)` has one method. Its real width is the list of accepted names, and neither the type checker nor the signature shows it. Count behaviours, and not methods.

## Who breaks the contract, and who feels it
If a surplus operation changes, does the client feel it? The data call for calm.

| Study | What it measured | Result |
|---|---|---|
| Xavier, 2017 (UFMG) | 317 Java libraries and 260,000 clients | 14.78% of changes break the contract; 2.54% of clients are hit [@xavier2017] |
| Ochoa and others, 2022 | 119,879 upgrades in the Maven repository | 7.9% of clients would break; most breaks fall on code that no client uses [@ochoa2022, p. 2 and 30] |
| Brito and others, 2018 (UFMG) | changes in 400 libraries, asking whoever made them | 39% of the candidate breaks were confirmed [@brito2018, p. 4-5] |

Martin's original argument, that changing an operation hits those who do not use it, is strong when the link is made by compilation. In these data, most breaks touch nobody. **The cost of excess depends on the technology that links the parts.**

There is an irony in the third study. Asked why they broke the contract, people mentioned new features in 32% of cases and, in 29%, the wish to **simplify the API** [@brito2018, p. 5-6]. An interface born too wide charges twice: while it exists and when somebody shrinks it. Aline Brito developed the study in her dissertation and records that most people give no advance warning, with a deprecation mark, because keeping both versions is work [@alinebrito2018, abstract]. Shrinking costs more than growing, which is a good reason to publish little at the start.

## Outside code, the same design appears on a larger scale
**In the operating system.** Tsai and others analysed every package in a Linux distribution. Of the 320 system calls, 224 are indispensable for a typical installation, and 40 are enough to run the simplest programs. In the C library, with 1,274 exported functions, 39.7% had an importance below 1% [@tsai2016, p. 6 and 9]. A public interface only grows: removing the operation that hardly anyone uses breaks somebody.

**In web services.** Brito, Mombach and Valente, at UFMG in Brazil, replaced the queries of seven systems with a language in which the client chooses the fields. The median fell from 93.5 to 5.5 fields [@brito2019, p. 7]. A contract the size of its use became a feature of the query language. The limits are in the same paper: 17 of the 22 functions still made a single call, one came to need two, and migrating 29 calls took about 60 hours [@brito2019, p. 6-7]. In another study, 22 students wrote the queries in 6 minutes, against 9 in the traditional way, taking medians [@brito2020].

**In data exposure.** In web services, excess can be a leak. OWASP's 2023 list of API security risks includes the case in which the service returns properties the person should not see. The earlier name said it all: excessive data exposure. The recommendation is that of this principle, with another justification: avoid converting the whole object and choose, one by one, the fields that go out [@owasp2023].

```python rodar
volunteer = {
    "name": "Zélia",
    "shift": "Saturday",
    "phone": "0000-0000",
    "address": "10 B Street",
}


def everything(person):
    return dict(person)


PUBLIC = ("name", "shift")


def badge(person):
    return {field: person[field] for field in PUBLIC}


print(sorted(everything(volunteer)))
print(badge(volunteer))
volunteer["health"] = "allergy"
print(len(everything(volunteer)), len(badge(volunteer)))
```

When somebody added a health field to the record, `everything` began to hand it over at once, without anyone having decided so. `badge` kept its two fields. The handwritten list, which looked like repeated work, is the decision. A warning from the same source: letting the client choose the fields does not solve it alone, because it may ask for ones it should not have.

Fowler gives a warning about harmless excess. A service may return more than was asked without offending the principle, as long as the client **ignores** what it does not use and checks only what it needs [@fowler2006]. The dependency lies in what is checked, and not in what arrives.

## A compulsory contract teaches people to invent the number
A method nobody knows how to fulfil becomes `NotImplementedError` or a false value. The first stops the program, and someone fixes it. The second gets through. When the implementer is a small organisation, and whoever wrote the contract pays the bills, the false value is the likeliest way out. The federation, the people and the numbers in this case are fictional.

A federation brings together 31 recycling cooperatives. To sell jointly, each connects its program to the federation's through a contract with 12 operations: weight, type of material, date, and also moisture, density, a photo of the batch. Four large cooperatives have the instruments. The other 27 have a set of scales.

The contract doesn't accept an empty field. So `moisture()` answers `0` in 27 cooperatives. In the federation's report, the average moisture of the cardboard is 1%, and with that number Marilda agreed a price with a factory. The factory measured the bales: 8%. Damp cardboard is worth less, and along came a discount nobody expected.

Marilda talks of fraud. Dinis, from a cooperative of nine people, answers: "the program wouldn't let me send the weight without the moisture. I had a lorry waiting".

### Each answered to what was being asked of them
Dinis needed to sell the bale. The zero seemed to him to say "not measured", because anyone who knows cardboard knows that zero doesn't exist. Marilda needed a complete report. A foundation pays for the system and asks for "indicators from every cooperative". The foundation wanted to show that the money served the small ones. Nobody there meant to deceive the factory.

The defect is the lesson's, made worse. Zélia, at the museum, was free not to apply. Dinis wasn't: outside the contract, he couldn't sell.

Health care has studied this closely, because there too the compulsory field meets people in a hurry. Vincent Blijleven, Florian Hoxha and Monique Jaspers reviewed 62 studies of the workarounds that grow up around electronic patient records. Among the reasons is this one: the system forces staff to enter a piece of data that neither they nor the patient knows [@blijleven2022, results]. The workaround, there, is a response to the design. The study lists reasons, and doesn't say how often each occurs.

And there is a case that goes against "compulsory never works". Alexander Avidan and Charles Weissman made the fields in an anaesthesia system compulsory **only when the situation called for them**. In a year, 99.6% of 12,290 records were complete. In the data that could be checked against the patient's age, agreement was 98.7% to 99.9% [@avidan2012]. We read the abstract, which warns that there was no comparison with another design. This lesson's reading is that demanding can work when the demand is the size of what the person knows at that moment.

### Splitting the contract also splits the photograph
The federation separates two roles. **Delivery**, with 4 operations, is fulfilled by all. **Quality**, with the other 8, only by those who measure. The buyer can now see, for each batch, whether a measurement was made.

The costs show up the same week. The "moisture" indicator falls from 31 cooperatives to 4, and the foundation will ask what got worse. The factory starts to prefer measured batches and pays 3% more for them. Without meaning to, the small contract has created two classes of cooperative, and Dinis is in the second.

Code doesn't solve that, and the federation discusses two ways out. Pay for a portable meter that visits the 27 in rotation, with a delay of up to three weeks and one more salary. Or do nothing and let the price decide. They choose the rotation for six months. The four large ones, which had already paid for their own instruments, complain of funding everyone else's, and they have a point. The agreement has the meter visit them too, to check the measurements they already make.

::: exercicio Explain the number that fell
Draft for Marilda the message she should send to the foundation: the moisture indicator is going from 31 cooperatives to 4. Use up to six sentences.
:::
::: solucao
One version: "In the next report, moisture will come from 4 cooperatives, and not from 31. The earlier number was wrong: 27 cooperatives have no instrument, and our system demanded a value, so they sent zero. The mistake lay in our contract, and not with them. It cost us a discount on a sale of cardboard. We have separated what everyone reports from what only some measure, and a meter starts visiting the 27 in March. We ask that the indicator become 'batches with a real measurement', which starts low and has room to rise."

**Marking, from 0 to 5.** Gives the bad news in the first sentence, with both numbers (1). Accepts the defect in the design, without exposing the cooperatives (1). States the consequence that has already happened (1). Shows what changed and when it improves (1). Proposes an indicator that doesn't reward the zero (1). Writing "methodological adjustment" without saying that the old number was false loses two marks.
:::

**One step up.** A principal is wary of a column that is always filled in and looks for the value that repeats too often. Whoever runs the foundation can look at its own form. It asked for "indicators from every cooperative" to protect the small ones. The request reached Dinis as a field that wouldn't let him work, and came back as a zero. Each step added a demand, and none asked who had the instrument.

## Four ways to go wrong when splitting
**One contract per method.** Zero excess and no idea. Whoever reads `HasOpen`, `HasClose` and `HasCount` does not discover that there is a gatekeeper. Methods used together form the role; separating them erases the information.

**One contract per class.** `GuideImpl` implements `Guide`, which has one method for each method of the class. It is the header interface. It doubles the files and narrows nothing.

**Splitting by today's use.** Use is a snapshot. If `tour` is going to need `cancel` next week, the tight contract changes next week. Inside a project that costs one line. In a published interface it costs a migration, the subject of the lesson [aula:paralela].

**Using the small contract as a padlock.** `tour` receives Ivo as a `Guide`, but the object is still Ivo, with `sell` and everything else. Anyone who wants to can call it. If the restriction is about security, hand over an object that has only the permitted operation.

# agora
## Exercises, from basic to qualifying level
::: exercicio Large or small?
Say whether the contract is the size of its use: (a) one operation, two clients, and one of them never calls it; (b) eight operations, three clients, and all three call all eight; (c) two operations, `open` and `close`, and one client that calls only `open`.
::: solucao
(a) No. For one of the clients, everything is excess. It should not receive the contract. (b) Yes, in spite of the size. (c) By the definition, no. Before splitting, look at the case: someone who opens and never closes may have a defect, and not a smaller role. Use shows what the code does, and not what it should do.
:::
:::

::: exercicio Compute and propose
A contract with four operations, `read`, `write`, `delete` and `list`, has three clients: the report uses `read` and `list`; the form uses `read` and `write`; the clean-up uses `list` and `delete`. Compute the usage cohesion, find the atoms and propose a division.
::: solucao
Each client uses 2 of 4, so the cohesion is $0.5$. The clients of each operation are: `read`, report and form; `write`, form; `delete`, clean-up; `list`, report and clean-up. The four sets are different, so there are four atoms, one per operation.

Four one-method contracts would be zero excess with no idea at all. A proposal with names: `Reading`, with `read` and `list`, plus `Writing`, with `write`, and `Removal`, with `delete`. The report is an exact fit. The form receives an extra `list`, and the clean-up an extra `read`. These are two harmless excesses, for reading. The dangerous operation has been isolated.
:::
:::

::: exercicio The price of a new client
A contract has usage cohesion $I$ with $n$ clients and $m$ operations. A client that uses $u$ operations arrives. What is the new cohesion? Under what condition does it fall?
::: solucao
The sum of the fractions was $nI$. It becomes $nI + u/m$, with $n+1$ clients:
$$ I' = \frac{nI + u/m}{n+1}. $$
It falls exactly when $u/m < I$, that is, when the new client uses a smaller fraction than the average. A client that uses little is the cheapest sign that the contract needs a review, and it appears on the day somebody writes the first call.
:::
:::

::: exercicio One contract per client
Instead of separate contracts, allow them to overlap: the same operation may be in several. How many contracts are enough for each client to depend on **only one**, with no excess? Compare with the atoms.
::: solucao
One contract for each different set $U(c)$. There are at most $n$, and each client asks for exactly one, with no excess. With atoms, there may be up to $2^n - 1$, and a client may have to ask for many.

The trade-off lies with whoever implements and whoever changes. With overlap, `count` appears in four contracts; if its signature changes, that makes four places. With `Protocol`, contracts can be composed: `class Till(Selling, Refunding, Counting, Protocol)`. That way each operation has a single definition, and the client asks for a single name.
:::
:::

::: exercicio Qualifying level: excess and change
Suppose each operation $m$ changes, in a month, with probability $p_m$, independently of the others. A client is **disturbed** when some operation of a contract it asks for changes. (a) Write the probability of a client being disturbed with a single contract $M$ and with zero excess. (b) Show that splitting never increases this probability. (c) Say when the gain is almost nil and what that teaches.
::: solucao
(a) With the single contract: $1 - \prod_{m \in M}(1-p_m)$. With zero excess: $1 - \prod_{m \in U(c)}(1-p_m)$.

(b) In any division, the operations the client reaches form a set $A(c)$ with $U(c) \subseteq A(c) \subseteq M$. Each factor $(1-p_m)$ is between 0 and 1. Multiplying by more factors does not increase the product. So $\prod_{A(c)} \ge \prod_{M}$, and the disturbance with the division is smaller or equal.

(c) The gain is almost nil when the operations in the excess hardly ever change: if $p_m = 0$ for every $m$ outside $U(c)$, the two values are equal. **The excess that matters is the one that changes.** A large, still contract disturbs little; a medium one with an unstable operation disturbs everybody every month. Before splitting by use, separate what changes from what is still. The model ignores reading and testing, where still excess also costs something.
:::
:::

## A small research plan
**Question:** in your project, does changing excess really disturb anyone?

1. List the five contracts with the most clients. Note the operations each client calls.
2. Compute the usage cohesion of each one.
3. In the past year's history, find the signature changes in those contracts. For each one, count how many clients were edited and how many of them did not use the altered operation.
4. Compare with the number of operations in the contract, and not only with cohesion, to separate the effect of size.

With `Protocol` and no recompilation, expect a low number in step 3. If it is zero, the excess costs reading and tests, and not editing. That is a useful result: it says which argument holds in your team.

# lembrar
## What is still under discussion
**Does the original argument survive outside C++?** Martin showed clients recompiled because of operations they did not use [@martin1996, p. 4-5]. In Python nothing recompiles. Three things remain of the damage: the reader has to find out what matters; the tester has to imitate a larger object; the implementer may be led to lie. These are real costs. The Maven study suggests that being broken is rare [@ochoa2022], and in this search we did not find one that measures the others separately.

**Should the user rule the contract?** Inside a project, yes, almost always. In a public interface, following each client produces dozens of variations. Romano and colleagues mention that Java's text class was used in 2,460 different ways [@romano2014, p. 2]. No division serves that. There, a small and stable core is worth more, with the rest derived from it.

**Do people make good use of what they already have?** Carlos Eduardo Dantas, in a dissertation at the Federal University of Uberlândia, analysed 1,656 open Java systems. The classes had little relation to the interfaces they implemented, and there were signs that the feature is underused [@dantas2017]. Before discussing the ideal size, many projects still have to find out what the contract is for.

::: aberto Does splitting reduce changes?
The correlation between uneven use and change is known [@romano2011]. The effect of splitting is not. *Question:* after splitting, does the set of contracts change less than it would have changed whole? *Method:* find in the history interfaces that were split and compare them with others, similar in size, age and usage cohesion, that were not. *Data:* repositories with known clients. *Threat:* people split precisely what is changing a lot, and the fall may come afterwards without the split being its cause.
:::

::: aberto Can a machine find the violation?
In a test with 240 synthetic examples, the best language model reached 71.1 out of 100 on the F1 measure for this principle, well below the 99.7 it obtained for the principle of one reason to change [@pehlivan2025, p. 3]. *Question:* does it do better if the model also receives whoever calls the contract? This lesson's definition suggests that it does, because the excess is not in the interface: it is in the clients. *Threat:* in a synthetic example, the fat contract usually has a name that gives it away.
:::

## What would change this lesson's mind
- A study of real splits in which nothing improves: neither changes, nor reading time, nor tests. The principle would become a matter of taste.
- A checker that pointed out, at each call, which operations of the parameter are not used. Much of what a small contract tells you would then be told by the tool.

The suggested order of work: start with the methods that refuse or do nothing, because they lie. Then isolate the dangerous operations, such as deleting and refunding. Next, separate reading from writing. Split the rest only when a new client uses far less than the others.
