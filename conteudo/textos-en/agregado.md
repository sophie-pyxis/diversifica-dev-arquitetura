# ideia
## Three authors, three reasons for the same line
*Aggregate* is often taught as "a group of objects with a boss". That is not enough. The people who shaped the idea had different problems in mind, and each problem pulls the boundary to one side.

Eric Evans starts from the difficulty of keeping linked objects coherent. He asks for a root, rules defined for the whole set, and one strong decision: the same boundary governs transactions *and* distribution between machines. Inside it, the rules hold at once; across it, changes follow asynchronously [@evans2015, p. 16].

Vaughn Vernon tightens the definition. For him an aggregate is a synonym for a transactional consistency boundary, and the design should not be driven by a wish to navigate through linked objects [@vernon2011a, p. 3-4]. An aggregate that protects no rule loses its reason to exist.

Pat Helland arrives from elsewhere: systems that grow with no foreseeable limit. He uses *entity* for a collection of data with a unique key that lives entirely in one scope of serialisability. The program can count on a transaction only inside one entity, because two of them may be on different machines tomorrow [@helland2007, p. 134-136].

| Author | What defines the boundary | What they want to avoid |
|---|---|---|
| Evans | the rules of the model | objects caught out by changes in their parts |
| Vernon | the rules that must hold at the same instant | conflicts between people who are not competing for anything |
| Helland | what always fits on one machine | a program that breaks when the data is split |

The three agree in the common case and part ways at the edge. Think of an order with 50,000 lines and a spending limit. For Vernon, the limit rule says keep it all together. Helland sets no size, as long as it fits in one scope. Whoever runs the system will complain about the time it takes to load 50,000 lines. The useful question stops being "which aggregate is right?" and becomes "which rule am I protecting, and what do I pay for it?".

## A definition you can check
To discuss this without relying on taste, it helps to write the idea down precisely. The wording below belongs to this lesson; it brings the three readings together.

::: definicao Aggregate
Let $S$ be the set of data in the system, divided into disjoint parts $A_1, \dots, A_n$. An **invariant** is a condition on the data that has to be true after every committed transaction. The **reach** of an invariant is the smallest set of data you need to read to know whether it holds. The division is a **division into aggregates** for a set of invariants when:

1. the reach of each invariant fits in a single part;
2. each transaction changes at most one part;
3. each part has an identity and a root, through which every change goes.
:::

Condition 1 is the one people forget. It says that you do not find an aggregate by looking at the nouns ("the trip *has* seats") but by looking at what each rule needs to read. Capacity needs all the bookings of one trip, so the bookings stay with the trip. The driver's phone number takes part in no rule about the trip, and it can live far away.

```svg alt="Two boxes. V1 and V2 are trips, and the capacity rule fits entirely inside V1. A dashed red line connects V1 to V2: it is the rule that nobody can be on two trips at the same time, and it crosses both boundaries" legenda="Each frame is an aggregate. The green rule reads data from one frame only. The red one reads from two, and neither root can enforce it alone."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="16" width="162" height="140" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="97" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Trip V1</text><rect x="36" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="80" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="124" y="54" width="34" height="30" rx="6" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="28" y="98" width="138" height="46" rx="8" fill="none" stroke="#34d399" stroke-width="2"/><text x="97" y="117" font-size="15" fill="#34d399" text-anchor="middle">capacity</text><text x="97" y="136" font-size="15" fill="#34d399" text-anchor="middle">fits in here</text><rect x="222" y="16" width="162" height="140" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="303" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Trip V2</text><rect x="242" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="286" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="330" y="54" width="34" height="30" rx="6" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="234" y="98" width="138" height="46" rx="8" fill="none" stroke="#34d399" stroke-width="2"/><text x="303" y="117" font-size="15" fill="#34d399" text-anchor="middle">capacity</text><text x="303" y="136" font-size="15" fill="#34d399" text-anchor="middle">fits in here</text><path d="M97 160V196H303V160" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M97 160V196H303V160"/></circle><text x="200" y="221" font-size="15" fill="#fb8b8b" text-anchor="middle">nobody on two trips</text><text x="200" y="241" font-size="15" fill="#fb8b8b" text-anchor="middle">at the same time</text><text x="200" y="261" font-size="15" fill="#a9b7c6" text-anchor="middle">who enforces it?</text></svg>
```

## Identity is a decision, and it is older than DDD
The split between entity and value is older than design patterns. In 1982 Bruce MacLennan described values as timeless abstractions, for which updating, sharing and creating copies have no meaning, and objects as things that exist in time and can be created, copied, shared and updated [@maclennan1982]. In 1986 Setrag Khoshafian and George Copeland treated identity as the property that distinguishes an object from all others, and argued for an identifier of its own, separate from the data, in languages and databases alike [@khoshafian1986].

Evans takes the question to the business: it is the model that has to say what it means to be the same thing [@evans2015, p. 11]. That has a consequence people miss. **The same thing in the world can be a value in one context and an entity in another.** Martin Fowler gives the example of a postal address: for almost every system it is a text with equality by content; for a mapping system it may be an object with an identity and links of its own [@fowlervalor]. If you ask "is an address an entity?" without saying *to whom*, there is no answer to give.

The short example in this lesson declared V1 equal to V1 even with a different capacity. Read that equality with care: it says that the two copies speak of the *same trip*. It does not say that the copies are equally up to date. Mixing up the two readings makes an automated test pass when the capacity is wrong. In tests, compare the fields that matter as well.

## What the root protects inside
There is a second problem, which has nothing to do with databases: the reference that escapes. If someone keeps a shortcut to an inner part, they can change it without the root knowing. David Clarke, John Potter and James Noble described this defect in 1998, under the name *aliasing*: the state of a composite object changes through a path it is unaware of. They proposed types that record who owns each object and limit who can see it [@clarke1998].

Mike Barnett and colleagues asked when a rule about an object *and its parts* can be relied upon. Their answer has two ingredients. The part must have a single owner while the rule holds. And the object must declare when it is "open", with the rule suspended, and when it is "closed" [@barnett2004, p. 34-36]. The root of an aggregate is the handmade version of this. In Python, Java or C#, no compiler checks it: the protection depends on the team not handing out the inner collection, as the "Break it" part shows.

## Neighbours that cause confusion
- **A bounded context** separates *models*: where the word "trip" has one meaning only. One context holds many aggregates. See [aula:contexto2].
- **A module** separates *code*. Two aggregates can live in the same module. See [aula:ocultar].
- **A table** separates *storage*. An aggregate can span three tables, and its limit is still the transaction.
- **A query for a screen** is not an aggregate. A screen brings together data from ten aggregates without changing any, and it has its own lesson: [aula:lerescrita].
- **A domain service** is the place for a calculation that has to read several aggregates. Khononov recommends it for that, and warns that it is not a licence to write to more than one per transaction [@khononov2021, p. 92-93]. The lesson adds a caution: if the decision depends on an aggregate that was *read* and whose version nobody checks, it falls into the write skew you will see in "Line by line".

# imagine
The van gets two things right. The driver checks the whole list before answering, because capacity is a rule about the set. And each van has its own notebook, so a busy one does not delay another.

It misleads on a third. In the van there is *one* driver, and she serves one person at a time. In a system the "driver" is a piece of code that runs in several copies at once. Two copies read the notebook at the same instant, both see a free place, and both say yes. The root organises *which way* people go in. *One at a time* is guaranteed by something else: a version checked on saving, a lock, or a queue per aggregate.

The analogy also hides the person who booked on both vans. Neither driver is wrong, and the rule was broken all the same. Much of what follows is about that case.

# preveja
## The guess that a check in the code is enough
People who read the `book` method tend to predict that capacity will never be exceeded: the check is right there, one line before the write. The guess holds for one copy of the program. With two, each takes two steps, read and write, and the steps can interleave. There are only six possible orders, so we can try them all. There is one place and two people, A and B. The first time a letter appears is the read; the second is the write.

```python rodar
from itertools import combinations


def execute(order, check_version):
    taken, version = [], 1
    seen, result = {}, {}
    for who in order:
        if who not in seen:
            seen[who] = (version, len(taken))
        else:
            version_read, count = seen[who]
            allowed = count < 1 and (not check_version or version_read == version)
            if allowed:
                taken.append(who)
                version += 1
            result[who] = allowed
    return len(taken)


orders = []
for places in combinations(range(4), 2):
    orders.append("".join("A" if i in places else "B" for i in range(4)))
for check in [False, True]:
    print("with version:" if check else "without version:")
    print("  ", {o: execute(o, check) for o in orders})
```

Without the version, four of the six orders sell the place twice. The only ones that escape are the two in which one person finishes before the other starts, and those are exactly the ones you see when testing alone on your machine. With the version, all six are right. The mechanism is the subject of [aula:corrida]; what matters here is that the aggregate tells you *which* version to check.

## What was measured in real programs
Peter Bailis and colleagues examined 67 open applications written in Ruby on Rails, a framework that encourages people to write rules in the code rather than in the database. They found on average 1.80 validations and 3.19 associations per model, against 0.13 transactions [@bailis2015feral, p. 4]. Then they asked which of those rules survive two copies running together. When there are only insertions, 86.9% of the uses of built-in validations survive. With deletions, 36.6% [@bailis2015feral, p. 6].

The ones that do not survive have something in common: *they need to look at other records*. "The name cannot be empty" looks at one record and is safe. "The name cannot be repeated" looks at all of them. In a stress test, with 64 simultaneous requests for the same key, validation cut duplicates from 6,300 to fewer than 700. Only the unique index in the database brought them to zero [@bailis2015feral, p. 8].

The study looked at open programs and a single framework, and the authors themselves warn that large commercial systems may behave differently [@bailis2015feral, p. 4]. The reasoning about the rules does not depend on the sample: it is logic, and the "Line by line" part proves it.

## The guess about equality
Another common mistake appears when an entity ends up in a set or becomes a dictionary key. The program tries three classes: a frozen value, an entity compared by its code, and a mutable class compared by all its fields.

```python rodar
from dataclasses import dataclass


@dataclass
class ByEverything:
    code: str
    capacity: int


@dataclass(frozen=True)
class Value:
    row: int
    letter: str


class ByCode:
    def __init__(self, code, capacity):
        self.code, self.capacity = code, capacity

    def __eq__(self, other):
        return isinstance(other, ByCode) and self.code == other.code

    def __hash__(self):
        return hash(self.code)


print("values in a set:", len({Value(1, "A"), Value(1, "A")}))
t = ByCode("V1", 2)
group = {t}
t.capacity = 40
print("entity still found:", t in group)
try:
    {ByEverything("V1", 2)}
except TypeError as error:
    print("compared by everything:", error)
```

The third does not even get into the set. Python removes the `hash` from a mutable data class that defines equality, because an object whose key changes would be lost in there. The error is a modelling hint: either the thing is a value and should be immutable, or it is an entity and should be compared only by its identity, which does not change.

# rodar
## How many writes will run into each other
The size of an aggregate has a price you can work out before writing the system. Suppose requests arrive independently, $\lambda$ per second, and spread evenly over $m$ aggregates. Each takes $d$ seconds between reading and writing. A request is at risk when another one, on the same aggregate, started less than $d$ seconds before it. Each aggregate receives $\lambda/m$ requests per second, and the chance of at least one in that interval is

$$ P = 1 - e^{-\lambda d / m} $$

This is a ceiling for the refusals, because the other request may itself have been refused and left the version alone. The program compares the formula with a simulation. There are 20 bookings per second, with a quarter of a second between reading and writing.

```python rodar
import math
import random


def simulate(per_second, window, parts, seconds=4000):
    draw = random.Random(11)
    t, total, overlaps = 0.0, 0, 0
    last_seen = [-1.0] * parts
    while t < seconds:
        t += draw.expovariate(per_second)
        which = draw.randrange(parts)
        total += 1
        overlaps += t - last_seen[which] < window
        last_seen[which] = t
    return overlaps / total


print("aggregates  simulated  formula")
for parts in [1, 10, 100, 1000]:
    exact = 1 - math.exp(-20 * 0.25 / parts)
    print(f"{parts:10}  {simulate(20, 0.25, parts):9.2%}  {exact:7.2%}")
```

With the whole fleet in one aggregate, practically every booking meets another on the way. With a hundred trips, one in twenty does. The sum confirms an observation by H. T. Kung and John Robinson, who in 1981 proposed working without locks and checking at the end: with $n$ equally likely objects and two processes, a lock would only be needed about once every $n$ transactions [@kung1981, p. 214]. They also said under which condition the bet fails, and that is what comes next.

## When splitting does not help
"Equally likely" is a strong assumption. On a bank holiday, 30% of the bookings go to the same beach. The sum separates the popular trip from the others.

```python rodar
import math


def overlap_chance(total, window, parts, hot_share):
    hot = hot_share * total
    cold = (1 - hot_share) * total / (parts - 1)
    in_hot = 1 - math.exp(-hot * window)
    in_cold = 1 - math.exp(-cold * window)
    return in_hot, in_cold, hot_share * in_hot + (1 - hot_share) * in_cold


print("trips  hot trip  the others  overall")
for parts in [10, 100, 1000]:
    h, c, t = overlap_chance(20, 0.25, parts, 0.30)
    print(f"{parts:5}  {h:8.1%}  {c:10.1%}  {t:7.1%}")
```

From 10 to 1,000 trips, the others become free of conflict. The popular trip stays at 77.7%, because multiplying aggregates changes nothing inside it. The overall figure settles near 23%, which is 30% of 77.7%. If you only watch the average, you conclude that "splitting helped". The people who booked the beach disagree.

```svg alt="Chart of the chance of meeting another request as the number of trips grows. The curve for ordinary trips falls from 32 per cent, with 10 trips, to close to zero, with a thousand. The line for the popular trip stays at 78 per cent" legenda="Read from left to right: more trips, less competition. The pink line does not fall, because its competition happens inside a single aggregate."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M60 24V210H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60.0 152.0L67.5 157.8L75.0 163.1L82.5 167.9L90.0 172.2L97.5 176.1L105.0 179.6L112.5 182.8L120.0 185.7L127.5 188.3L135.0 190.6L142.5 192.6L150.0 194.5L157.5 196.1L165.0 197.6L172.5 198.9L180.0 200.1L187.5 201.2L195.0 202.1L202.5 203.0L210.0 203.7L217.5 204.4L225.0 205.0L232.5 205.6L240.0 206.0L247.5 206.5L255.0 206.9L262.5 207.2L270.0 207.5L277.5 207.8L285.0 208.0L292.5 208.2L300.0 208.4L307.5 208.6L315.0 208.7L322.5 208.9L330.0 209.0L337.5 209.1L345.0 209.2L352.5 209.3L360.0 209.4" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M60 70.1H360" stroke="#f472b6" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M60.0 210v6" stroke="#a9b7c6" stroke-width="2"/><text x="60.0" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><path d="M210.0 210v6" stroke="#a9b7c6" stroke-width="2"/><text x="210.0" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><path d="M360.0 210v6" stroke="#a9b7c6" stroke-width="2"/><text x="360.0" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">1,000</text><text x="52" y="215" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="52" y="125.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="52" y="35" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="212" y="257" font-size="15" fill="#a9b7c6" text-anchor="middle">trips (each step is ten times more)</text><text x="210" y="60.139999999999986" font-size="15" fill="#f472b6" text-anchor="middle">popular trip: 78%</text><text x="130" y="150" font-size="15" fill="#34d399" text-anchor="start">the other trips</text></svg>
```

There are four ways out for a hot aggregate, and none is free:

- **Shorten $d$.** Read and write in a single command, without waiting for a person to think in between. This is usually the largest gain.
- **Queue the requests.** One copy of the program looks after that aggregate, one request at a time. No refusals, but waiting. The ceiling is $1/d$ requests per second, because transactions competing for the same data cannot move together [@bailis2014, p. 2].
- **Weaken the rule.** Accept selling 2% too many, and pay compensation.
- **Split the quantity.** Give each point of sale a quota. The "Line by line" part shows how far that goes.

## The cost of loading
The second price is memory and reading time. Vernon tells of a product with lists of items, releases and cycles: to add *one* item, the system loaded thousands [@vernon2011a, p. 4]. The example is fictional, made up for the essay, and the sum he does later is a good model to copy. The team estimates 12 tasks with 12 log entries each, 144 objects. Then it asks how many are loaded *in one operation*, and arrives at 25: the item, its 12 tasks and the 12 entries of one of them [@vernon2011c, p. 12-13]. Twenty-five is not many. The team decides not to split.

The value is in the method, and not in the number. Before separating, count three things: how many objects the common operation loads, how many people touch the same aggregate at the same time, and whether the collection has an end. A trip has at most 50 places. "All the comments on a video" has no maximum, and a collection with no maximum inside an aggregate is a problem with a date already set.

# linhas
## Which rules force someone to wait
Now the underlying question. Does every rule require the copies of the system to agree before they answer? Bailis and colleagues proved that it does not, and said exactly which ones do.

The model is this. Each copy of the database accepts transactions by itself, as long as rule $I$ still holds *in that copy*. From time to time, the copies bring their states together with a merge operation, written $\sqcup$. In the most basic case, the merge is the union of the records.

::: definicao Invariant confluence
A set of transactions is **confluent** with respect to rule $I$ when, for any two valid states $D_i$ and $D_j$ reached from the same initial state by valid steps, the merge $D_i \sqcup D_j$ also satisfies $I$ [@bailis2014, p. 5].
:::

::: teorema When you can do without agreement [@bailis2014, p. 5]
A system can run a set of transactions keeping $I$ in every copy, always answering, converging, and with no communication during the transaction **if and only if** the set is confluent with respect to $I$.
:::

::: demonstracao The idea of the proof, in this lesson's words
*If it is confluent, it can.* Each copy checks $I$ locally before committing. So every state created by a transaction is valid. Every state created by a merge is valid too, by the definition. Therefore no copy reaches an invalid state.

*If it is not, it cannot.* Then there are two valid states $D_i$ and $D_j$, from the same start, with $D_i \sqcup D_j$ invalid. Cut two copies off from each other. On the first, run the transactions that lead to $D_i$; on the second, those that lead to $D_j$. With no communication, each copy sees a history in which everything is right, and it has to answer: both commit. When communication returns, converging requires the merge, which breaks $I$. One of the four promises falls.
:::

The theorem swaps opinion for a mechanical test: *look for two good states whose sum is bad*. The program does it by brute force, with three people, three seats and at most three facts per state.

```python rodar
from itertools import product

people, seats = ["Ana", "Rui", "Eva"], ["1A", "1B", "2A"]


def book(state, person, seat):
    return state | {("booking", person, seat)}


def register(state, person):
    return state | {("record", person)}


def bookings(state):
    return [f for f in state if f[0] == "booking"]


rules = {
    "no repeated seat": lambda s: len({b[2] for b in bookings(s)}) == len(bookings(s)),
    "at most 2 bookings": lambda s: len(bookings(s)) <= 2,
    "every booking has a record": lambda s: all(("record", b[1]) in s for b in bookings(s)),
    "seat starts with 1 or 2": lambda s: all(b[2][0] in "12" for b in bookings(s)),
}
steps = [lambda s, p=p: register(s, p) for p in people]
steps += [lambda s, p=p, a=a: book(s, p, a) for p, a in product(people, seats)]


def reachable(rule):
    seen, front = {frozenset()}, [frozenset()]
    while front:
        state = front.pop()
        for step in steps:
            new = frozenset(step(state))
            if new not in seen and len(new) <= 3 and rule(new):
                seen.add(new)
                front.append(new)
    return sorted(seen, key=lambda s: (len(s), sorted(s)))


def search():
    for name, rule in rules.items():
        valid = reachable(rule)
        bad = next(((a, b) for a in valid for b in valid if not rule(a | b)), None)
        print(name, "->", "no failure found" if bad is None else "needs coordination")
        if bad:
            print("   ", sorted(bad[0]), "+", sorted(bad[1]))


search()
```

Read the four answers. Repeated seat and capacity have a counterexample, and the program shows it. "Every booking has a record" has none: each copy accepts the booking only if the record is already there, and the union deletes nothing. The last one looks at one record at a time, and the union does not alter records.

"No failure found" in a small space is not a proof. In these two cases the proof is in the paper, which classifies the common rules of a database: inserting under a foreign key is confluent, deleting is not; choosing *some* unique number is confluent, choosing *this* number is not [@bailis2014, p. 7]. Consider the third rule with a new operation, "delete record". It would stop being confluent. **The answer depends on the rule and the operations together**, never on the rule alone.

| Rule about the trip | Operations | Need to agree? | Where it lives |
|---|---|---|---|
| no repeated seat | book | yes | in the aggregate |
| maximum capacity | book | yes | in the aggregate |
| maximum capacity | cancel | no | anywhere |
| a booking has a record | book, register | no | it may cross |
| a booking has a record | delete record | yes | deactivate instead of deleting |

There is a serious limit, pointed out by Bailis himself in his thesis: the analysis protects only the rules that someone wrote down. One that was left out is treated as if it did not matter, and the burden of remembering them all falls on the programmer [@bailis2015tese, p. 186].

This is the reading the lesson proposes, joining the two worlds: **the aggregate is the place for rules that are not confluent.** Confluent ones can cross the boundary without danger. Vernon speaks of "true invariants" and recommends finding them by understanding the business rules [@vernon2011a, p. 3]. The test above does not replace that conversation. It stops a harmless rule from fattening the aggregate.

Khononov reaches the boundary through another question: would the rule lead the system to a wrong state if it worked on stale data? If so, the data lives inside [@khononov2021, p. 90]. It catches a case that the two-state test lets through. Imagine the rule "the day before, cancel any trip with fewer than five bookings". With a stale count, the program cancels a van that already had six. No invariant was broken, because a cancelled trip with six bookings is a possible state. What was wrong was the *decision*. Use the merge question for conditions that always hold, and the staleness question for actions the system takes on its own. The example and the comparison are the lesson's.

## Why one version per aggregate is enough
We still have to connect the definition to the database. The usual recipe is: read the aggregate with its version, decide, and write only if the version is still the same.

::: teorema The root's version protects the rules inside
Suppose a division into aggregates, as defined at the start of the lesson. Suppose that every transaction reads one aggregate and its version $v$, works out a new state that keeps the invariants of *that* aggregate, and writes with an atomic operation that takes effect only if the version is still $v$, replacing it with $v + 1$. Then every invariant of the system holds in every committed state, whatever the order in which the steps interleave.
:::

::: demonstracao
By induction on the number of committed writes. At the start, the invariants hold by assumption. Suppose they hold after $k$ writes, and take write $k+1$, on aggregate $A$.

It took effect, so the version of $A$ was the version $v$ that was read. Every write to $A$ changes the version, and the version only grows. So no write to $A$ happened between the read and now, and the current state of $A$ is the state that was read. The new state was worked out from it and keeps the invariants of $A$.

Let $I$ be any invariant. By condition 1 of the definition, its reach fits in one aggregate. If that is $A$, we have shown that it holds. If it is another one, its data was not touched, by condition 2, and it still holds by the induction hypothesis.
:::

The proof shows where each condition is used, and so it shows what breaks when one is missing. Without condition 1, the last paragraph falls.

## The rule that crosses
"Nobody can be on two trips at the same time" reads two trips. The program runs two requests from Ana at once, each checking the version of *its own* trip.

```python rodar
def two_at_once(guards):
    diary = {"V1": set(), "V2": set()}
    version = {"V1": 1, "V2": 1, "person Ana": 1}
    seen = dict(version)
    decisions = []
    for trip, other in [("V1", "V2"), ("V2", "V1")]:
        if "Ana" not in diary[other]:
            decisions.append(trip)
    for trip in decisions:
        names = [trip] + guards
        if any(version[n] != seen[n] for n in names):
            print("  refused on", trip)
            continue
        for n in names:
            version[n] += 1
        diary[trip].add("Ana")
    print("  Ana is on", [t for t in diary if "Ana" in diary[t]])


print("each trip with its own version")
two_at_once([])
print("plus one row for the person")
two_at_once(["person Ana"])
```

Both versions were right, and the result is wrong. The technical name is **write skew**: two transactions read a common set and write to different places. Berenson and colleagues described it in 1995, with the case of accounts that may go negative as long as their sum does not [@berenson1995, p. 9]. It is not a problem only for people who use versions. PostgreSQL's "repeatable read" level allows it too, and the manual warns that only the serialisable level prevents it, at the cost of retrying refused transactions [@pgisolamento].

```svg alt="Two timelines. Request 1 reads V2 and writes to V1. Request 2 reads V1 and writes to V2. The reads happen before both writes, and each write checks only the version of the trip it writes to" legenda="Follow each line. Each request reads what the other will change, and neither checks again. The writes land in different places, so they never bump into each other."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="38" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Request 1</text><path d="M14 60H386" stroke="#6aaeff" stroke-width="2.5"/><circle cx="70" cy="60" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="70" y="88" font-size="15" fill="#e6edf3" text-anchor="middle">reads V2: empty</text><rect x="252" y="51" width="18" height="18" rx="4" fill="#6aaeff"/><text x="261" y="88" font-size="15" fill="#e6edf3" text-anchor="middle">writes to V1</text><text x="14" y="148" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Request 2</text><path d="M14 170H386" stroke="#facc15" stroke-width="2.5"/><circle cx="96" cy="170" r="8" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="96" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">reads V1: empty</text><rect x="278" y="161" width="18" height="18" rx="4" fill="#facc15"/><text x="287" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">writes to V2</text><text x="200" y="118" font-size="15" fill="#a9b7c6" text-anchor="middle">nobody reads again before writing</text><rect x="30" y="218" width="340" height="38" rx="9" fill="#3a1d24" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="243" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Ana on V1 and on V2</text></svg>
```

The second half of the output shows a known repair: create a row that stands for the rule, here "person Ana", and make both requests go through it. Stephen Revilak, in his thesis, calls the technique materialising the constraint, and illustrates it with an employee who receives ten hours of assignments on a day with an eight-hour limit [@revilak2011, p. 7]. In modelling terms, a missing aggregate was discovered: the **person's diary**. Vernon reaches the same idea through conversation: the wish to change two aggregates together may be a concept without a name [@vernon2011a, p. 5].

There are four possible answers to a rule that crosses:

1. **Merge** the two aggregates, if the rule is strong and the competition is low.
2. **Name the missing aggregate**, and make it the owner of the rule.
3. **Ask the database** for the serialisable level, and handle the refusals. This works only while everything lives in the same database.
4. **Accept the delay**: write one, announce the fact and correct the other. The announcement is the subject of [aula:eventodominio], and the correction, of [aula:saga].

## The trap of the version on the child
A quiet mistake appears when each part has its own version. An order has a limit of 100 and two lines of 40. Two people raise *different* lines by 15 each.

```python rodar
def attempt(version_on_root):
    lines = {"l1": {"value": 40, "version": 1}, "l2": {"value": 40, "version": 1}}
    root = {"limit": 100, "version": 1}
    plans = []
    for line in ["l1", "l2"]:
        total = sum(x["value"] for x in lines.values())
        if total + 15 <= root["limit"]:
            plans.append((line, lines[line]["version"], root["version"]))
    for line, line_version, root_version in plans:
        guard, seen = (root, root_version) if version_on_root else (lines[line], line_version)
        if guard["version"] != seen:
            print("  refused:", line)
            continue
        guard["version"] += 1
        lines[line]["value"] += 15
    print("  total:", sum(x["value"] for x in lines.values()), "of", root["limit"])


print("version on each line")
attempt(version_on_root=False)
print("version on the root")
attempt(version_on_root=True)
```

With the version on each line, nobody bumps into anybody, and the total reaches 110. The reach of the rule is the whole order, and neither request checked the order. The version has to cover the reach of the rule. Tools that map objects to tables usually raise only the version of the row that changed. In Vernon's example, the team uses a version per entity on purpose, because the only rule changes a field of the root, and then the root's version moves on [@vernon2011c, p. 12]. Anyone who copies the setting without copying the reasoning gets the defect.

## In the database, in one command
When the rule fits in numbers kept on the root, reading and writing become a single command. The example carries both the version condition and the capacity one. Both requests read version 7.

```sql rodar
create table trip (code text primary key, capacity int, taken int, version int);
create table booking (code text, seat text, person text, primary key (code, seat));
insert into trip values ('V1', 2, 1, 7);
insert into booking values ('V1', '1A', 'Ana');

update trip set taken = taken + 1, version = version + 1
where code = 'V1' and version = 7 and taken < capacity
returning 'Rui' as person, taken, version;

update trip set taken = taken + 1, version = version + 1
where code = 'V1' and version = 7 and taken < capacity
returning 'Eva' as person, taken, version;
```

The first `update` returns a row; the second returns none. **Zero rows is the refusal.** No error appears, and a program that forgets to look at how many rows changed reports success to someone who has no seat. The booking itself would be inserted in the same transaction.

The database helps in two more cases. The primary key `(code, seat)` prevents a repeated seat even if the code gets it wrong. And PostgreSQL offers exclusion constraints, which refuse two rows that clash according to chosen operators, such as two overlapping time ranges. One limit is stated openly: a `CHECK` constraint cannot depend on other rows. The manual warns that it may *appear* to work in tests and still let the database reach an invalid state [@pgrestricoes].

## Splitting the rule into quotas
And when the rule is a quantity, and the aggregate is hot? In 1986 Patrick O'Neil proposed the *escrow* method: instead of locking the balance, the system records the promised withdrawals and accepts a new one only if it fits whatever happens to the others [@oneil1986, p. 409]. The most direct version divides the balance between the points of sale. Each point sells from its quota without asking anyone, and agrees with the others only when it runs out. There are 400 places at 4 points.

```python rodar
import random


def sell(places, points, requests, seed):
    draw = random.Random(seed)
    quota = [places // points] * points
    sold = agreed = refused = 0
    for _ in range(requests):
        point = draw.randrange(points)
        if quota[point] == 0:
            agreed += 1
            left = sum(quota)
            quota = [left // points + (i < left % points) for i in range(points)]
            if quota[point] == 0 and left:
                rich = quota.index(max(quota))
                quota[rich] -= 1
                quota[point] += 1
        if quota[point]:
            quota[point] -= 1
            sold += 1
        else:
            refused += 1
    return sold, agreed, refused


for places, requests in [(400, 200), (400, 380), (400, 400), (400, 440)]:
    s, a, r = sell(places, 4, requests, 7)
    print(f"{requests} requests: {s} sales, {a} agreements, {r} refusals")
```

With half the places sold, no agreement was needed. With a full house, 5 in 400 sales. The cost is concentrated at the end, when there is little left to share out. In the last line, the 40 requests that arrive after the last place still ask the neighbours. If there are no cancellations, a "sold out" notice can be kept at each point and removes those questions.

Michael Whittaker and Joseph Hellerstein generalised the idea. They divide the valid states into *segments*; within a segment the copies work alone, and they agree only to move to the next. In their prototype, when little agreement was needed, throughput was 10 to 100 times that of replicas that always agree [@whittaker2018, p. 15]. That is a measurement on a research prototype, with no fault tolerance [@whittaker2018, p. 22], and not a promise for your system.

# quebre
## Three ways to get the boundary wrong
**Too large.** Someone reads "the company *has* trips" and puts everything under the company. Vernon calls the rules that justify this design false invariants: restrictions that developers invented and the business never asked for [@vernon2011a, p. 2]. The symptom is refusal between people who are not competing for anything. One registers a trip, another changes the company's phone number, and one of the two loses their work.

**Too small.** The reach of a rule was split. The symptom is worse, because there is none: no refusal, no error, and one day three people turn up for two places. It is found only by someone who looks, with a query that checks the rule against the stored data. Write that query on the same day you write the rule.

**The right size, with the door open.** This is the case of the code above. The rule exists, the boundary is right, and a side path changes the data: the collection handed out, a repair script, a report that "takes the opportunity to fix" a field.

## What the studies found
Chuzhe Tang and colleagues studied 91 places, in 8 popular web applications, where the program itself coordinates access to the database without using a database transaction. They found correctness issues in 53, and the teams confirmed 33 [@tang2022]. Checking a version on the root is one form of this kind of coordination. It is right on paper and often wrong in practice: the version does not travel back to the screen, the `update` forgets the condition, nobody looks at how many rows changed.

Spree, an e-commerce program, offers a concrete case. Its stock count was protected by a version. The protection was *removed* because refusals got in the way of people checking out [@bailis2015feral, p. 4-5]. The decision has a logic: stock is a hot aggregate, and the refusal came at the worst moment. What it throws away is the rule. The sums in the "Run it" part offer intermediate ways out, such as the single command and the quotas.

Between different services the picture repeats. Rodrigo Laigner and colleagues analysed nine open microservice applications and heard from more than 120 practitioners. They found several cases in which a reference between services had to hold for the system to be correct, and nothing in the code enforced it, such as a deleted product that another service still assumes to exist [@laigner2021, p. 7]. It is the "delete record" row of our table.

## The refusal lands on somebody, and that somebody finds a way
At Spree, the people who touched the protection were the program's own team. There is a quieter version, in which the aggregate stays perfect and people go round the outside. The scene is composite and fictional, with made-up numbers.

A distributor of cement and steel has a rule: the sum of a client's open orders never exceeds that client's credit limit. Ruan designed the `Client` aggregate with the open orders inside and a version on the root. The reach of the rule fits within the boundary. By this lesson's definition, it is correct.

Osvaldo, in credit control, asked for the rule after a builder went under owing 410,000 reais. Cátia, in sales, earns commission on whatever she closes by the 30th.

### The 30th, seen through the formula
The screen reads the version when the order is **opened**. Putting a large order together takes about 6 minutes, or 0.1 hours. For the largest builder, with seven sites, 2 orders an hour arrive on an ordinary day. On the last two days of the month, 20.

| Day | $\lambda d$ | Chance of meeting another order |
|---|---|---|
| ordinary | $2 \times 0.1 = 0.2$ | 18% |
| end of the month | $20 \times 0.1 = 2$ | 86% |

It is the sum from "Watch it run", with $m = 1$. On the worst day, almost nine orders in ten end like this: the saleswoman types 40 lines and reads "order refused, start again". Three times, while Cátia was starting again, the client bought from a competitor.

The fourth time, she registers "Horizonte South Site", with the same owner and another code. The order goes through. Two colleagues learn. In four months there are five registrations for the same builder, each with its own limit of 300,000, and 780,000 in open orders.

Notice what happened to the model. The invariant holds on every root, in every committed state, exactly as the theorem promises. And the company is exposed to more than double what it had decided. **Identity, which is the aggregate's first decision, was now being chosen by people who wanted to escape the refusal.**

### Two refusals with the same face
Osvaldo finds out and wants names. From where he sits, five registrations look like fraud. Cátia says "the system won't let us work". From where she sits, that is true.

Ruan opens the log for the last month-end. There were 64 refusals: 57 for an old version and 7 for an exceeded limit. The screen showed the same sentence for both. The sales team had learned, with 57 proofs, that "refused" meant "try another way". By the time the refusal was Osvaldo's rule speaking, it had already lost its voice.

Ross Koppel and colleagues studied something similar in five hospitals, where a barcode reader confirms the medicine and the patient. They found 15 types of workaround, among them sticking the patient's label on the cart or the door frame, and 31 types of cause: a crumpled label, a dying battery, a network that drops [@koppel2008]. We read the abstract. A hospital is not a cement business, and we claim one likeness only: the workaround **satisfies the check and empties out what it protected**, almost always for a reason that can be repaired.

### What to repair first, and what to do about those who went round
The technical part is short. The screen now reads the version on confirmation, in a single command. The interval drops from 6 minutes to about 0.2 seconds, and the chance on the worst day from 86% to around 0.1%. The 57 vanish. The 7 get their own text: "limit reached; Osvaldo replies within two hours". Registration now requires the company's official number, which is unique.

What is left is the decision no command settles. Osvaldo proposes punishing all three. That would be consistent with the rule, and would teach the whole department to hide better. The sales manager proposes forgetting it. That would be kind, and would leave 780,000 in open orders without anyone understanding how.

Ruan takes the log to both of them, and they agree on two weeks in which anybody may declare duplicate registrations, with no consequences. The window has one exception in writing: a registration created **right after a refusal for the limit** is no way round a bad screen, and goes to an inquiry. There is one such case among the five. It is not Cátia's.

The price shows on both sides. The window forgives somebody who may have known perfectly well what they were doing. Merging the five registrations freezes the builder for ten days, because 780 is more than 300, and Cátia loses the commission on the month she tried to save. Osvaldo now owes a reply within two hours, on the 30th included.

::: exercicio The notice that opens the window
Write, in six sentences at most, the message that opens the two weeks. It is signed by Osvaldo and the sales manager. Those who read it have already heard talk of punishment.
:::
::: solucao
One version: "Until yesterday, the screen refused orders for two reasons and showed the same sentence for both. That has changed: each refusal now gives its reason. Along the way, several clients ended up with more than one registration, and we need to merge them to know how much each one really owes. By the 18th, send the ones you know of to Osvaldo; nobody will be held to account for them. The exception is registrations opened after a refusal for the limit, which will be discussed one by one, with the manager present. When the limit blocks one of your sales, ring: the answer comes within two hours."

**Marking, from 0 to 5.** Admits the screen's failure before asking for anything (1). Explains what merging is for (1). Gives a deadline and says what will not happen (1). States the exception clearly, instead of leaving it as a surprise (1). Offers a better path than the workaround (1). Anyone who promises a general pardon and investigates in secret scores 1.
:::

**One step up.** When approving an invariant, a principal asks who receives the refusal, on which day, and with what way out. A director realises that she was paying both sides of the quarrel: commission for what closes by the 30th, in one area, and pressure over what goes unpaid, in another. The screen was the place where her two targets met.

## What is known about the pattern itself
Less than its popularity suggests. A systematic review from 2025 gathered 36 peer-reviewed studies on DDD and concluded that empirical evaluations are lacking [@ozkan2025, p. 1]. The study closest to our subject is by Susanne Braun and colleagues. They gave two developers a guide for classifying aggregates and designing operations that can happen in parallel. In the first model, the share of compatible operations went from 0 out of 2 to 4 out of 4 and 2 out of 3, in the two redesigns. In the second model, it was 21 out of 22 [@braun2021, p. 8].

::: limite How to read these numbers
There were two developers, in one organisation. The person who wrote the guide also assessed the results. The participants described themselves as DDD novices and said they had never applied the aggregate pattern in practice [@braun2021, p. 10]. The authors point out these threats. The study supports the claim that the guide can be applied. It does not measure whether smaller aggregates reduce refusals or defects in production. We did not find, in this search, a controlled study that measures it.
:::

In 2026 the authors of the review examined public repositories and identified 2,502 that do practise DDD, out of 11,742 candidates [@ozkan2026, p. 1-3]. The work shows that the approach is used, and in which languages. The screening was done by a language model, with substantial agreement with experts on a sample of 50. It does not say whether the boundaries are well placed.

## When "one transaction, one aggregate" gives way
It is a recommendation, and the author who made it popular lists exceptions: creating several aggregates in one go, when that is the same as creating them one by one; the lack of a queue or background task; global transactions imposed by the company; and query performance [@vernon2011b, p. 10-11]. Microsoft's documentation describes the choice between a single transaction and delayed consistency as controversial, and shows both implementations [@mseventos].

Khononov closes that door. For him, needing to commit changes to several aggregates together is a sign of a wrong boundary [@khononov2021, p. 87]. Take the sentence as an alarm, not as proof: before accepting the exception, look for the concept without a name, such as the person's diary.

There is a way out that comes before all of these. For parts with simple rules, he does without the aggregate and points to one script per transaction or one object per row [@khononov2021, p. 161-162]. Two writes can still collide there, and the version on the row is still worth having.

One criterion helps you decide. Changing two aggregates in the same transaction *does not break rules*, as long as both versions are checked (exercise 5 asks for the proof). What you lose is something else: the chance of refusal adds up the competition on both, and the two aggregates are tied to the same database. If you have a single database, little competition and no plan to separate, a transaction with two aggregates is honest and cheap. Record the decision, as in [aula:dividaregistro].

# agora
## Exercises
::: exercicio Value or entity, depending on who asks
A theatre sells two kinds of ticket: numbered seats and standing. For each, say whether the ticket is a value or an entity (a) for the people at the door and (b) for accounting, which adds up revenue by kind.
:::
::: solucao
(a) At the door both are entities: the same ticket cannot get in twice, so it matters *which* one it is. Standing tickets have no marked place, and each still needs a code. (b) For accounting both are values: two tickets of the same kind and price are interchangeable in the sum. The question "which one is it?" has a different answer depending on the context, and that is why each context may have its own model.
:::

::: exercicio How many aggregates are enough
A system receives 50 writes per second, evenly spread, and each takes 100 ms between reading and writing. (a) How many aggregates are needed for the chance of meeting another write to stay at or below 1%? (b) What happens to the sum if one aggregate receives 10% of the writes?
:::
::: solucao
(a) $1 - e^{-\lambda d/m} \le 0.01$ is the same as $m \ge \lambda d / (-\ln 0.99)$. With $\lambda d = 50 \times 0.1 = 5$, we have $5 / 0.01005 \approx 497.5$. That is 498 aggregates.

(b) The hot aggregate receives 5 writes per second. The chance on it is $1 - e^{-5 \times 0.1} = 1 - e^{-0.5} \approx 39\%$, whatever $m$ is. Creating more aggregates does not help. Cutting the interval from 100 ms to 5 ms brings it to $1 - e^{-0.025} \approx 2.5\%$.
:::

::: exercicio The library and the two rules
A library has two rules: a copy of a book can be with only one person, and a person can have only 5 books. A loan involves one person and one copy. (a) Give the reach of each rule. (b) Are they confluent for the operation "lend"? (c) Propose aggregates and say what protects each rule.
:::
::: solucao
(a) The first reads the active loans *of that copy*. The second, the active loans *of that person*.

(b) Neither is. Two copies of the system lend the same book to different people: each state is valid, the union is not. Two copies of the system lend a fifth book to the same person: the union has six.

(c) The reaches cross at the loan, so no division puts both rules entirely in different aggregates without repeating the data. One solution: the **person's account** is the aggregate, holds their loans and protects the limit of 5 with the root's version. The rule about the copy goes to a uniqueness constraint in the database, on copies with an active loan. Both are checked in the same transaction. Notice that the uniqueness constraint works as a second aggregate, with one row per copy. If people and copies moved to different databases, one of the rules would have to accept a delay. The natural candidate is the limit of 5, because going over it for a few seconds leaves nobody without a book.
:::

::: exercicio Two aggregates in one transaction
Show that the version theorem still holds if a transaction may change two aggregates, provided that the atomic write takes effect only when *both* versions are the ones that were read, and that each new state keeps the invariants of its own aggregate. Then say whether this fixes the rule that crosses.
:::
::: solucao
In the induction, take write $k+1$ on $A$ and $B$. As both versions are the ones that were read, no other write has changed $A$ or $B$ since the read. The new states of $A$ and $B$ keep their respective invariants. The other aggregates did not change. So all of them hold.

On its own, this does not fix the rule that crosses, because it is not an invariant of $A$ or of $B$. It does become a fix if the transaction checks the version of *every* aggregate it **read** to evaluate the rule, even without changing it, and if the new joint state keeps the rule. In Ana's example, both requests check V1 and V2, and the second to write finds a version that has changed. That gives you the protection without creating a new aggregate, at the price of more refusals.
:::

::: exercicio Quotas are confluent (qualifying level)
A balance $N$ is divided into fixed quotas $q_1, \dots, q_s$, with $\sum_i q_i \le N$. Server $i$ keeps the total sold $v_i$ and commits a sale only if $v_i + 1 \le q_i$. The state of each copy is the vector $(v_1, \dots, v_s)$, in which only server $i$ changes $v_i$, and never lowers it. The merge is the maximum, position by position. (a) Prove that the rule $\sum_i v_i \le N$ is kept without communication. (b) Show that, if servers can *transfer* quota among themselves without agreeing, it can be broken.
:::
::: solucao
(a) Consider the stronger condition $J$: $v_i \le q_i$ for every $i$. It implies the rule, since $\sum_i v_i \le \sum_i q_i \le N$. A sale at server $i$ keeps $J$, because it is checked first. The merge of two states that satisfy $J$ satisfies it too: $\max(a_i, b_i) \le q_i$ when $a_i \le q_i$ and $b_i \le q_i$. The initial state, all zeros, satisfies $J$. By induction every reachable state satisfies $J$, and therefore the rule. The merge loses no sales either: as only server $i$ changes $v_i$ and it only grows, the larger value is the more recent one.

(b) Take $N = 2$, $q_1 = q_2 = 1$. Server 2 decides alone to hand its quota to server 1. If it announces this and carries on selling before recording the withdrawal, server 1 sells 2 and server 2 sells 1: three sales for two places. The transfer needs server 2 to lower $q_2$ for good *first*, and only *then* server 1 to raise $q_1$. That order is a form of coordination. The proof in (a) uses fixed quotas in the step $\max(a_i, b_i) \le q_i$, and that is where it stops holding.
:::

## A small research plan
**Question.** In the system you work on, do the transaction boundaries match the reach of the rules?

**Method.** List the rules written in the code and in the database. For each one, note which data it reads and where it is checked. Then switch on the database's statement log in a test environment and group the writes by transaction. Count how many change one root, two or more.

To find rules nobody wrote down, ask the people who know the business for scenarios of the form "given, when, then". Eloisa Santos, in a dissertation at the Federal University of São Carlos in Brazil, combined DDD with tests written that way and reports that using the language of the domain in the scenarios helps everyone on the project understand them [@santos2015].

**What to expect.** Three lists: rules whose reach is not covered by any version or constraint; transactions that change several roots with no rule to justify it; and aggregates with many refusals. The first is the urgent one.

**Threats.** Rules that exist only in people's heads do not show in the code. The test environment does not have the competition of production. A rule checked in two places may have two versions, and that is a finding, not a counting error.

# lembrar
## What is still debated
::: debate Model first or competition first
Evans proposes that the boundary come from the model, and treats trouble with transactions as a clue that a concept is missing [@evans2015, p. 16]. Helland turns it round: the boundary is imposed by scale, and the model adapts to it [@helland2007, p. 134]. Vernon stands in the middle, with a question he credits to a conversation with Evans: *is it this person's job to make the data consistent?* If so, do it at once; if it is the job of another person or of the system, accept the delay [@vernon2011b, p. 9].

This lesson's reading: the three describe stages. Start with the rules. Measure the competition. If the two clash, Vernon's question decides which rule can wait.
:::

::: debate Rules in the code or in the database
The community studied by Bailis argues for keeping rules in the code, to switch databases and test more comfortably [@bailis2015feral, p. 4]. The authors show the price, in counted duplicates. The positions conflict less than they seem to. The code gives the good message and the rich rule; the database constraint catches what slips through. Repeating uniqueness in both places is not wasteful duplication, because only one of them sees every copy of the program.
:::

## Open problems
::: aberto Who draws the segments
Whittaker and Hellerstein's method checks whether a division into segments is safe, but it does not invent one. They write that this work can be onerous and leave automatic suggestions for the future [@whittaker2018, p. 21]. **How to investigate:** start from numerical rules written as constraints, generate candidate divisions and compare how much agreement each needs under recorded workloads. **Threat:** real rules mix quantities, deadlines and permissions, and a restricted language may leave out the ones that matter.
:::

::: aberto The effect of size, measured
The 2025 review asks for more empirical evaluation of DDD [@ozkan2025, p. 1]. What is missing is a link from aggregate size to refusals and defects. **Question:** after an aggregate is split, do refusals fall as much as the sum predicts, and how many rules are left uncovered? **Method:** find, in the history of open projects, changes that split a root; replay the workload before and after; check the rules against the data. **Threat:** people who split usually change other things along with it. **What would change this lesson's conclusion:** finding that most refusals come from long intervals between reading and writing, and not from size. In that case the advice "make aggregates small" should come after "shorten the transaction".
:::

::: aberto Rules between services
Laigner and colleagues report that today's database systems do not give adequate support for constraints that cross microservices [@laigner2021, p. 1-2]. **How to investigate:** declare the rule once, outside the services, and measure how long each violation lasts until it is corrected. **Threat:** without a common clock, the measured duration includes the delay of the measurement itself.
:::

## Three sentences to take away
An aggregate is defined by what a rule needs to read. The root's version protects everything inside and nothing outside. A rule that crosses boundaries calls for a written decision: merge, name what is missing, pay for the database's isolation, or accept a delay with a correction.
