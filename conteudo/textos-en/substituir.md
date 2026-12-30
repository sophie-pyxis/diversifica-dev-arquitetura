# ideia
## From a sentence to a criterion
The lesson's idea says that whoever uses the class must not need to know about the swap. What remains is to decide what counts as "needing to know". If any difference counted, nothing could ever replace anything: a program that prints the class's name tells the two apart on its first line.

Barbara Liskov and Jeannette Wing settled this in 1994 with one word. They do not speak of everything that is true about an object, but of what can be **proved** from the type's specification. Whatever is proved about objects of the general type should hold for objects of the subtype [@liskov1994, p. 1812]. The class's name, its speed and the way it stores things are not in the specification, so nobody has the right to count on them.

::: definicao Specification and safe swap
The **specification** of an operation is a pair $(\mathrm{pre}, \mathrm{post})$. The precondition says in which situations you may call it. The postcondition says what holds afterwards, in terms of the earlier state and the result. A program **meets** the specification when, called in a permitted situation, it finishes and leaves the postcondition true. Outside the permitted situations, it may do anything.

A specification $E_2$ **refines** $E_1$ when every program that meets $E_2$ also meets $E_1$. The swap is **safe** when the specification of the one coming in refines that of the one going out, for every operation the client knows.
:::

The definition has a consequence that changes the tone of many code reviews. **There is no violation without a specification.** Saying "this class breaks Liskov" without saying which promise it breaks is an unfinished sentence. In the lesson, `InPairs` is guilty only because someone wrote "takes away exactly `how_many` seats".

## Six questions, not one
The 1994 rule is more detailed than the summary in circulation. For one type to be a subtype of another, it asks for [@liskov1994, p. 1823]:

| Condition | In words | What the box office would answer |
|---|---|---|
| parameters | accepts at least the types the original accepts | `sell` still takes an integer |
| return | returns the same type or a more specific one | it still returns an integer |
| exceptions | signals none that the original does not signal | no new `ValueError` |
| precondition | demands the same or less | it does not refuse odd numbers |
| postcondition | guarantees the same or more | it takes away exactly what was asked for |
| invariant and history | what always held still holds, including between two moments | seats never go up by themselves |

```svg alt="On the left, the set of what the substitute accepts contains the original's. On the right, the set of what it returns lies inside the original's" legenda="Solid blue is the original; dashed green is the one taking its place. On inputs, the substitute lies outside. On outputs, inside. The dot is a real case: it has to be in both areas."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="100" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">What it accepts</text><text x="300" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">What it returns</text><ellipse cx="100" cy="118" rx="88" ry="76" fill="#173a30" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><ellipse cx="100" cy="130" rx="54" ry="38" fill="#16283d" stroke="#6aaeff" stroke-width="3"/><text x="100" y="70" font-size="15" fill="#34d399" text-anchor="middle">substitute</text><text x="100" y="135" font-size="15" fill="#6aaeff" text-anchor="middle">original</text><ellipse cx="300" cy="118" rx="88" ry="76" fill="#16283d" stroke="#6aaeff" stroke-width="3"/><ellipse cx="300" cy="130" rx="54" ry="38" fill="#173a30" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><text x="300" y="70" font-size="15" fill="#6aaeff" text-anchor="middle">original</text><text x="300" y="135" font-size="15" fill="#34d399" text-anchor="middle">substitute</text><text x="100" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">may grow</text><text x="300" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">may shrink</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M64 146H136"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M264 146H336"/></circle></svg>
```

The type checker takes care of the first two. In languages with declared exceptions, it takes care of part of the third. The other three are behaviour. The authors use a short example to show the size of the gap: a stack and a queue may have the same `put` and `get` methods, with the same types, and a program written for one is unlikely to work with the other [@liskov1994, p. 1812].

The last row is the contribution they defend most, and the one that most often disappears from summaries. We will come back to it.

## Who said what
**Meyer, 1992: subcontracting.** Bertrand Meyer came close by way of contracts. A class that redefines an operation is like a subcontractor. The client did business with the main contractor and does not even know about the other firm. There are two ways to cheat them: demand more than the contractor demanded, or deliver less than it promised [@meyer1992, p. 47-48]. That is this lesson's summary sentence.

**Cook, Hill and Canning, 1990: inheriting is something else.** They showed, in a formal model, that an object obtained by inheritance has an inherited type that is not always a subtype of the original [@cook1990, p. 125]. The typical case is the method that compares two objects of the same class. The inheriting version wants to compare the new field as well, and for that it needs to receive an object that has the field. It now demands more.

**Liskov and Wing, 1994: prove it.** They brought together the rules about types, behaviour and history in a criterion that is checked case by case.

**Findler, Latendresse and Felleisen, 2001: whose fault is it?** When a contract fails at run time, there are three suspects: whoever called, whoever implemented and whoever wrote the inheritance. The tools they examined got the third one wrong [@findler2001, p. 2-3].

**Leavens and Naumann, 2015: necessary and sufficient.** They proved, for a sequential language similar to Java, that specifications have this property if, and only if, it is valid to reason about a call by looking only at the declared type [@leavens2015, p. 8]. The words "only if" are what is new: giving up substitution means giving up understanding the code without opening every subclass.

**Martin, 1996: the version that became famous.** The article that made the acronym popular paraphrases the principle in terms of functions that use references to base classes, and brought the square and the rectangle into the conversation [@martin1996, p. 2-4]. The paraphrase is excellent for memorising and loses the specification along the way. Much of the argument about the square is born of that loss.

## Four neighbours
**Inheritance.** It is a mechanism for reusing code. Substitution is a relation between promises. You can have one without the other: the Java documentation says of `java.sql.Timestamp` that its relationship with `java.util.Date` is inheritance of implementation, not of type, and recommends not treating one as the other [@timestamp].

**Contracts at run time.** Checking preconditions and postconditions while running reports the violation when it happens. Substitution wants to know beforehand, by comparing the two specifications.

**Version compatibility.** Version 2 of a library also takes the place of version 1. The same rules hold, with time in the role of inheritance. Dietrich and colleagues studied both questions with the same tool, treating them as two kinds of substitution [@dietrich2017, p. 9:1]. How to change a promise while people are relying on it is the theme of the lesson [aula:paralela].

**Dependency inversion.** The lesson [aula:inverter] decides who writes the contract. This one decides whether whoever turns up to meet it really does.

# imagine
The replacement bus is spot on about separating what was promised from the rest. It is also right on a quieter point: the one who discovers the problem is the person going to the hospital, not the one at the market. A bad swap can go for months without a complaint because the case it breaks is rare.

The analogy misleads when it suggests that the agreement is written on the sign. Usually it is not. The number 12 says "route 12", and each passenger filled in the rest from experience. Code is the same. The specification the test checks is the one somebody wrote, and the one clients rely on is the one they saw working.

There is one more detail that the 1994 version would not let pass. Imagine a replacement that stops at every stop, but lets the driver change the route halfway through the journey. At each stop, everything is right. Yet someone who looked at the map on boarding and counted the stops will get off in the wrong place. That is a violation of history, and no stop, looked at on its own, shows it.

# preveja
## Three shortcuts that lead to the mistake
In a survey of 71 people who develop software, this was the SOLID principle named as the most difficult [@mendes2026, p. 5]. It is a perception, gathered through the authors' network of contacts, and not a measure of performance. Even so, it fits the three shortcuts below.

**"If it is a kind of, it can inherit."** A square is a rectangle in geometry. An ostrich is a bird in zoology. Those sentences are about *things*, and substitution is about *promises made by objects that change*. Liskov and Wing give examples that go against the ear: an array that can be altered is not a subtype of a sequence that does not change, and a 32-bit integer is not a subtype of a 64-bit one, because there are sums the second can do and the first cannot [@liskov1994, p. 1813]. The reverse fails too: anyone expecting the 32-bit overflow does not get it [@liskov1994, p. 1836].

**"If it compiles, it will do."** The lesson's prediction has already shown that it will not. The "Line by line" part shows exactly how far checking goes.

**"If it is in the standard library, it is right."** Predict the output.

```python rodar
from collections import OrderedDict
from datetime import date, datetime

print("is datetime a date?", issubclass(datetime, date))
diary = [date(2026, 3, 2), datetime(2026, 3, 1, 9, 0)]
try:
    print(sorted(diary))
except TypeError as error:
    print("sorting:", error)

out = OrderedDict([("school", 1), ("market", 2)])
back = OrderedDict([("market", 2), ("school", 1)])
plain = {"school": 1, "market": 2}
print("out == plain:", out == plain)
print("plain == back:", plain == back)
print("out == back:", out == back)
```

The first case: `datetime` inherits from `date`, and the documentation warns that an order comparison between one and the other raises `TypeError` [@pydatetime]. A function that sorts dates stopped working when it was given a "kind of date".

The second is subtler. `OrderedDict` compares with an ordinary dictionary without looking at order, and with another `OrderedDict` looking at order. The documentation explains that the first rule exists so that it can take a dictionary's place anywhere [@pycollections]. The choice protects users of the general type and sends the bill elsewhere: `out` equals `plain`, `plain` equals `back`, and `out` does not equal `back`. Equality has lost its transitivity, which many people assume without writing it down.

Liskov and Wing dealt with this dilemma using pairs and triples. Two triples that differ only in the third field should be equal to anyone who sees them as pairs and different to anyone who sees them as triples. Their way out was to have **two operations with different names** [@liskov1994, p. 1832]. A single operator, such as `==`, cannot keep both promises.

## How to predict
Before accepting a swap, write the promise in one sentence and look for a call that respects the original and fails on the substitute. Three places pay off best:

1. **The edge of the input.** Zero, empty, odd, the largest value allowed, null.
2. **The second call.** Many differences appear only after the object has been altered once.
3. **Another reference to the same object.** Someone changes it, someone else is watching.

# rodar
## The rule as a search
The rule has quantifiers: "for every situation", "for every result". When the situations are few, you do not have to prove it. You can go through them all. The program compares four versions of the box office with the ordinary one, for up to 6 seats. The answer $-1$ stands for "not sold, wait in the queue".

```python rodar
from itertools import product

SEATS, ORDER, NEW = range(7), range(7), range(7)
ANSWER = range(-1, 7)


def pre_plain(l, q):
    return 1 <= q <= l


def post_plain(l, q, new, r):
    return new == l - q and r == new


def pre_pairs(l, q):
    return pre_plain(l, q) and q % 2 == 0


def post_waiting(l, q, new, r):
    if q <= l:
        return post_plain(l, q, new, r)
    return new == l and r == -1


def post_surplus(l, q, new, r):
    return new == l - q and r >= new - 1


versions = {
    "WithLog": (pre_plain, post_plain),
    "InPairs": (pre_pairs, post_plain),
    "WithWaiting": (lambda l, q: q >= 1, post_waiting),
    "WithSurplus": (pre_plain, post_surplus),
}


def check(pre, post):
    inputs = list(product(SEATS, ORDER))
    cases = [(l, q, n, r) for l, q in inputs for n in NEW for r in ANSWER if post(l, q, n, r)]
    accepts = all(pre(*e) for e in inputs if pre_plain(*e))
    strong = all(post_plain(*c) for c in cases)
    exact = all(post_plain(*c) for c in cases if pre_plain(*c[:2]))
    return accepts, strong, exact


print("version      pre    strong post  exact post")
for name, (pre, post) in versions.items():
    accepts, strong, exact = check(pre, post)
    print(f"{name:12} {accepts!s:6} {strong!s:12} {exact}")
```

Read it row by row. `WithLog` passes everything. `InPairs` fails on the way in: there are orders the ordinary one serves and it does not. `WithSurplus` fails on the way out: it sometimes answers one seat fewer than the truth.

`WithWaiting` is the interesting case. It accepts orders larger than the seats available and answers $-1$. The middle column uses the condition as it was published in 1994, in which the new postcondition must *always* imply the old one. By that condition `WithWaiting` is rejected, since $-1$ was never an answer from the ordinary box office. Yet no existing client will ever see that $-1$: it appears only for orders that the old contract forbade.

Leavens and Naumann point to exactly this slack. The published condition is correct and demands more than is necessary [@leavens2015, p. 8]. Their example is a diet program that throws an exception precisely where the original contract said nothing [@leavens2015, p. 9-10]. The adjusted condition asks for the old postcondition only in the situations that the old precondition allowed:

$$ \mathrm{pre}_1 \Rightarrow \mathrm{pre}_2 \qquad\text{and}\qquad \mathrm{pre}_1 \wedge \mathrm{post}_2 \Rightarrow \mathrm{post}_1 $$

The second part reads: "if the call was allowed by the old contract, what the new one guarantees must guarantee what the old one promised". The "Line by line" part proves that this is enough and that you cannot ask for less.

## Finding the smallest counterexample
The search above compares specifications. In real life there are often two *programs* and no written specification. What is left is to use the original as the reference and look for a script of calls on which the two disagree.

The program does this with the challenge's stack, which drops the oldest item when it goes past its limit. `S` stores a new value, `P` pops one. It tries every script, from the shortest to the longest.

```python rodar
from itertools import product


class ShortStack:
    def __init__(self, limit):
        self.items, self.limit = [], limit

    def push(self, value):
        self.items.append(value)
        self.items = self.items[-self.limit :]

    def pop(self):
        return self.items.pop() if self.items else None


def disagrees(limit, script):
    model, version = [], ShortStack(limit)
    for i, step in enumerate(script):
        if step == "S":
            model.append(i)
            version.push(i)
        else:
            right = model.pop() if model else None
            if right != version.pop():
                return True
    return False


def smallest_counterexample(limit):
    tried = 0
    for size in range(1, 20):
        for script in product("SP", repeat=size):
            tried += 1
            if disagrees(limit, script):
                return "".join(script), tried


for limit in [1, 2, 3, 4, 5]:
    script, tried = smallest_counterexample(limit)
    print(f"limit {limit}: {script}, after {tried} scripts")
```

The script it finds always has the same shape: fill once past the limit, then empty. For a limit $k$, it has $2(k+1)$ steps. The number of attempts grows by almost four times for each extra unit of the limit, because there are $2^n$ scripts of $n$ steps. With a limit of 50, the full search would have to go through more than $2^{101}$ scripts. The defect is the same; it has only gone deeper.

This explains why the "Your turn" part asks for three items, not two. Whoever writes the test knows where the limit lives. Whoever is handed the finished class does not.

## And if the scripts are drawn at random?
Randomly generated tests are the alternative to a full search. The chance that a random script finds the defect can be worked out without drawing anything, by following the probability of each state.

```python rodar
from collections import defaultdict


def chance(limit, push):
    states, found = {(0, 0): 1.0}, 0.0
    for g in push:
        fresh = defaultdict(float)
        for (full, short), p in states.items():
            fresh[full + 1, min(short + 1, limit)] += p * g
            if full and not short:
                found += p * (1 - g)
            else:
                end = max(full - 1, 0), max(short - 1, 0)
                fresh[end] += p * (1 - g)
        states = fresh
    return found


draws = {
    "10 steps, half and half": [0.5] * 10,
    "50 steps, half and half": [0.5] * 50,
    "200 steps, half and half": [0.5] * 200,
    "200 steps, 80% push": [0.8] * 200,
    "100 filling, 100 emptying": [0.8] * 100 + [0.2] * 100,
}
limits = [2, 5, 10, 50]
print("stack limit".ljust(27), *(f"{k:>6}" for k in limits))
for name, push in draws.items():
    line = [f"{chance(k, push):6.3f}" for k in limits]
    print(name.ljust(27), *line)
```

```svg alt="Four probability curves against the number of steps, from 0 to 200. The one for limit 2 gets close to 100% at 50 steps; for limit 5, at 200; for limit 10 it stops at 41%; for limit 50 it stays at zero" legenda="Follow one curve up: longer scripts find more. Compare the curves: each rise in the limit pushes the discovery further away. The line for 50 is at zero, and the defect is there."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="12" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">chance of finding the defect</text><path d="M52 34V200H384" stroke="#a9b7c6" stroke-width="1.5" fill="none"/><text x="46" y="205" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="46" y="125.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="46" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="52.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="134.5" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">50</text><text x="217.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="299.5" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">150</text><text x="382.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">200</text><path d="M52.0 200.0L58.6 200.0L65.2 190.6L71.8 169.3L78.4 145.0L85.0 122.2L91.6 102.7L98.2 87.0L104.8 74.7L111.4 65.3L118.0 58.3L124.6 53.1L131.2 49.3L137.8 46.6L144.4 44.7L151.0 43.3L157.6 42.3L164.2 41.6L170.8 41.1L177.4 40.8L184.0 40.5L190.6 40.4L197.2 40.3L203.8 40.2L210.4 40.1L217.0 40.1L223.6 40.1L230.2 40.0L236.8 40.0L243.4 40.0L250.0 40.0L256.6 40.0L263.2 40.0L269.8 40.0L276.4 40.0L283.0 40.0L289.6 40.0L296.2 40.0L302.8 40.0L309.4 40.0L316.0 40.0L322.6 40.0L329.2 40.0L335.8 40.0L342.4 40.0L349.0 40.0L355.6 40.0L362.2 40.0L368.8 40.0L375.4 40.0L382.0 40.0" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray=""/><text x="96" y="56" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2</text><path d="M52.0 200.0L58.6 200.0L65.2 200.0L71.8 200.0L78.4 199.4L85.0 197.8L91.6 194.9L98.2 190.8L104.8 185.8L111.4 180.1L118.0 173.8L124.6 167.2L131.2 160.4L137.8 153.5L144.4 146.7L151.0 140.0L157.6 133.5L164.2 127.1L170.8 121.1L177.4 115.3L184.0 109.8L190.6 104.5L197.2 99.6L203.8 95.0L210.4 90.7L217.0 86.6L223.6 82.8L230.2 79.3L236.8 76.1L243.4 73.0L250.0 70.3L256.6 67.7L263.2 65.3L269.8 63.1L276.4 61.1L283.0 59.2L289.6 57.5L296.2 55.9L302.8 54.5L309.4 53.2L316.0 52.0L322.6 50.9L329.2 49.9L335.8 49.0L342.4 48.2L349.0 47.4L355.6 46.7L362.2 46.1L368.8 45.5L375.4 45.0L382.0 44.5" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><text x="150" y="110" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5</text><path d="M52.0 200.0L58.6 200.0L65.2 200.0L71.8 200.0L78.4 200.0L85.0 200.0L91.6 200.0L98.2 200.0L104.8 200.0L111.4 199.9L118.0 199.9L124.6 199.7L131.2 199.5L137.8 199.1L144.4 198.7L151.0 198.1L157.6 197.5L164.2 196.6L170.8 195.7L177.4 194.7L184.0 193.5L190.6 192.2L197.2 190.8L203.8 189.4L210.4 187.8L217.0 186.2L223.6 184.4L230.2 182.6L236.8 180.8L243.4 178.9L250.0 176.9L256.6 174.9L263.2 172.9L269.8 170.8L276.4 168.7L283.0 166.6L289.6 164.5L296.2 162.3L302.8 160.2L309.4 158.0L316.0 155.8L322.6 153.7L329.2 151.5L335.8 149.3L342.4 147.2L349.0 145.0L355.6 142.9L362.2 140.8L368.8 138.7L375.4 136.6L382.0 134.6" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="3 4"/><text x="268" y="150" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10</text><path d="M52.0 200.0L58.6 200.0L65.2 200.0L71.8 200.0L78.4 200.0L85.0 200.0L91.6 200.0L98.2 200.0L104.8 200.0L111.4 200.0L118.0 200.0L124.6 200.0L131.2 200.0L137.8 200.0L144.4 200.0L151.0 200.0L157.6 200.0L164.2 200.0L170.8 200.0L177.4 200.0L184.0 200.0L190.6 200.0L197.2 200.0L203.8 200.0L210.4 200.0L217.0 200.0L223.6 200.0L230.2 200.0L236.8 200.0L243.4 200.0L250.0 200.0L256.6 200.0L263.2 200.0L269.8 200.0L276.4 200.0L283.0 200.0L289.6 200.0L296.2 200.0L302.8 200.0L309.4 200.0L316.0 200.0L322.6 200.0L329.2 200.0L335.8 200.0L342.4 200.0L349.0 200.0L355.6 200.0L362.2 200.0L368.8 200.0L375.4 200.0L382.0 200.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="12 4 3 4"/><text x="330" y="190" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">50</text><text x="218" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">steps in the random script</text><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">number on the line = stack limit</text></svg>
```

Look first at the rows for the balanced draw, which are the ones in the drawing. With a limit of 2, fifty steps find the defect 95% of the time. With a limit of 10, two hundred steps find it 41% of the time. With a limit of 50, the chance vanishes from the table: you would have to store 51 more than you pop and then empty everything, and a balanced draw almost never strays that far.

The natural guess is to push more often. The fourth row shows that this makes the test **worse**: with an 80% chance of pushing, the stack soon goes past its limit and never empties again, and the defect shows itself while emptying. The last row solves it. The same number of steps, split into a filling phase and an emptying phase, finds the defect practically always with a limit of up to 10, and 81% of the time with a limit of 50.

The lesson is not that random draws work or do not work. It is that **the distribution of the draw is part of the test**, and choosing it requires thinking about the contract. The sentence "we ran ten thousand random cases and it passed" tells you nothing until someone says cases of what. In interviews with 30 people experienced in this kind of testing, 17 spoke of the need to generate values that respect the precondition, and 11 admitted not thinking as hard as they should about how effective their passing tests are [@goldstein2024, p. 6-7].

A real figure gives the scale of ordinary cases. In more than 29,000 lines of Java with written contracts, Alysson Milanez, in his master's at the Federal University of Campina Grande, in Brazil, detected 84 disagreements between code and contract using randomly generated tests. On average, each appeared after 2.54 calls in the script [@milanez2014, p. i]. It is an average of what was *found*. The deep defects, by construction, are not in it, and the author rules out any generalisation about the kinds of disagreement [@milanez2014, p. 61].

# linhas
## Why the adjusted condition is the right one
The function `keeps`, on lines 18 and 19 of the prediction, tests two orders. The theorem below says what it is trying to approximate. It is a special case of the result by Leavens and Naumann, who treat a whole language [@leavens2015, p. 27]; the proof is the lesson's. "Satisfiable" means that, in every permitted situation, there is at least one result that meets the postcondition.

::: teorema When the swap is safe
Let $E_1 = (\mathrm{pre}_1, \mathrm{post}_1)$ and $E_2 = (\mathrm{pre}_2, \mathrm{post}_2)$, with $E_2$ satisfiable. Then $E_2$ refines $E_1$ if, and only if, for every initial state $s$ and final state $t$:

(a) $\mathrm{pre}_1(s) \Rightarrow \mathrm{pre}_2(s)$;

(b) $\mathrm{pre}_1(s) \wedge \mathrm{post}_2(s, t) \Rightarrow \mathrm{post}_1(s, t)$.
:::

::: demonstracao
**The conditions are sufficient.** Let $P$ be a program that meets $E_2$, and $s$ a state with $\mathrm{pre}_1(s)$. By (a), $\mathrm{pre}_2(s)$ holds. So $P$ finishes in some $t$ with $\mathrm{post}_2(s, t)$. By (b), $\mathrm{post}_1(s, t)$ holds. Since $s$ was arbitrary, $P$ meets $E_1$.

**The conditions are necessary.** We show that, if one of them fails, there is a program that meets $E_2$ and does not meet $E_1$.

If (a) fails, there is an $s_0$ with $\mathrm{pre}_1(s_0)$ and without $\mathrm{pre}_2(s_0)$. Let $P$ be the program that, where $\mathrm{pre}_2$ holds, picks a permitted result, which is possible because $E_2$ is satisfiable, and in the other states never finishes. $P$ meets $E_2$. At $s_0$ it does not finish, and $E_1$ required it to.

If (a) holds and (b) fails, there are $s_0$ and $t_0$ with $\mathrm{pre}_1(s_0)$, $\mathrm{post}_2(s_0, t_0)$ and without $\mathrm{post}_1(s_0, t_0)$. By (a), $\mathrm{pre}_2(s_0)$ holds, so taking $s_0$ to $t_0$ is permitted by $E_2$. The program that does this at $s_0$, and behaves like the previous one in the other states, meets $E_2$ and violates $E_1$.
:::

Notice what the second half does: it **builds the traitor**. Whenever the new specification leaves slack that the old one did not, there is a program honest with the new one that uses that slack. It is no use claiming that "our implementation does not do that". The contract allows it, and the next version may do it.

The theorem is about one call. For a client with many, the argument repeats: whoever proved that the client works used, at each call, only "if the precondition holds before, the postcondition holds after". If each new operation offers the same sentence, the proof still holds without a line being changed. It sounds too evident to check, and what happened next is worth telling. Leavens and Naumann report that earlier versions of their own work had a fatal flaw in the proof of this step, precisely in the case of one command followed by another, which had seemed to them too evident to verify in full detail [@leavens2015, p. 13].

The program checks the theorem in a tiny world: two inputs, two possible answers and all 64 pairs of precondition and postcondition. For each pair of specifications it compares the condition with the definition, that is, with the set of programs that meet each one.

```python rodar
from itertools import product

INPUTS, OUTPUTS = (0, 1), ("a", "b", "error")


def all_specs():
    pairs = list(product(INPUTS, "ab"))
    for pre in product([0, 1], repeat=2):
        for holds in product([0, 1], repeat=4):
            yield pre, {p for p, v in zip(pairs, holds) if v}


def meets(program, spec):
    pre, post = spec
    return all((x, program[x]) in post for x in INPUTS if pre[x])


def count():
    programs = list(product(OUTPUTS, repeat=2))
    listed = [(e, {p for p in programs if meets(p, e)}) for e in all_specs()]
    pairs = safe = strong = 0
    for (pre1, post1), right1 in listed:
        for (pre2, post2), right2 in listed:
            if not right2:
                continue
            accepts = all(pre2[x] for x in INPUTS if pre1[x])
            rule5 = accepts and all(p in post1 for p in post2 if pre1[p[0]])
            assert rule5 == (right2 <= right1)
            pairs += 1
            safe += rule5
            strong += accepts and post2 <= post1
    return pairs, safe, strong


pairs, safe, strong = count()
print("pairs of specifications:", pairs)
print("safe swaps:", safe)
print("safe ones the strong rule recognises:", strong)
```

The internal check, the `assert`, did not fail once: the adjusted condition is always right. The 1994 condition never approved an unsafe swap, and recognised 361 of the 1,089 safe ones, a third. The fraction says nothing about real projects, in which hardly anyone writes wild postconditions for forbidden cases. It shows that the slack exists and is not a corner case.

## Where the type rule comes from
People who memorise "parameters are contravariant, returns are covariant" tend to swap the two under pressure. The rule comes out of the theorem in two lines.

A parameter type is a precondition: "the argument is in the set $A$". Condition (a), $\mathrm{pre}_1 \Rightarrow \mathrm{pre}_2$, becomes $A_1 \subseteq A_2$. The set of what is accepted can only **grow**. A return type is a postcondition: "the result is in $B$". Condition (b) becomes $B_2 \subseteq B_1$. The set of what is returned can only **shrink**. The drawing in the idea already showed this.

```python rodar
from pathlib import Path
from mypy import api

Path("sales.py").write_text("""
class BoxOffice:
    def sell(self, how_many: int) -> int:
        return 10 - how_many

class AcceptsMore(BoxOffice):
    def sell(self, how_many: float) -> bool:
        return True

class AcceptsLess(BoxOffice):
    def sell(self, how_many: bool) -> int:
        return 0

class ReturnsMore(BoxOffice):
    def sell(self, how_many: int) -> float:
        return 0.5

class Liar(BoxOffice):
    def sell(self, how_many: int) -> int:
        return 10 + how_many

def add_one(offices: list[BoxOffice]) -> None:
    offices.append(BoxOffice())

windows: list[Liar] = []
add_one(windows)
""")
options = ["--no-error-summary", "--hide-error-context"]
text, _, _ = api.run([*options, "sales.py"])
for line in text.splitlines():
    if "error" in line:
        print(line)
```

Three errors, and one silence. `AcceptsMore` went through: `float` is wider than `int` for the checker, and `bool` is more specific. `AcceptsLess` and `ReturnsMore` were refused, one for each half of the rule, which the mypy documentation attributes to Liskov's principle [@mypydocs]. The third error is about lists. A `list[Liar]` will not do where a `list[BoxOffice]` is asked for, because the function could *add* an ordinary box office. Anything that both reads and writes needs the two halves at once, and only equality satisfies both. That is why collections that change are **invariant**.

The silence is `Liar`, which adds instead of subtracting. Its signature is perfect.

## When everything inside is different
So far both versions spoke of the same seats. Usually that is not so. A stack keeps a sequence, and a bag keeps items in no order at all. How do you compare the promises of one with those of the other?

Liskov and Wing's answer is the **abstraction function**: a function $A$ that takes each internal state of the substitute to the state that a client of the general type sees. The stack $[a, b, a]$ becomes the bag with two $a$ and one $b$. The conditions stay the same, read through $A$ [@liskov1994, p. 1823]:

$$ \mathrm{pre}_1(A(s)) \Rightarrow \mathrm{pre}_2(s) \qquad\text{and}\qquad \mathrm{pre}_1(A(s)) \wedge \mathrm{post}_2(s, t) \Rightarrow \mathrm{post}_1(A(s), A(t)) $$

The proof of the theorem repeats step by step, replacing $s$ and $t$ with $A(s)$ and $A(t)$ wherever the general type is spoken of. As a picture: acting and then looking through $A$ has to give something the general type would allow to whoever looked before acting.

This too can be gone through case by case. The program takes sequences of up to three items, applies one operation and checks, through `bag`, whether the result is one that the bag allows.

```python rodar
from collections import Counter
from itertools import product


def bag(stored):
    return Counter(stored)


def meets_bag(before, step, value, after, removed):
    if step == "push":
        return bag(after) == bag(before) + Counter([value])
    return bag(after) + Counter([removed]) == bag(before)


def stack(stored, step, value):
    if step == "push":
        return stored + (value,), None
    return stored[:-1], stored[-1]


def queue(stored, step, value):
    if step == "push":
        return stored + (value,), None
    return stored[1:], stored[0]


def no_repeats(stored, step, value):
    if step == "push" and value in stored:
        return stored, None
    return stack(stored, step, value)


def first_failure(version):
    for n in range(4):
        for before in product("ab", repeat=n):
            for step, value in [("push", "a"), ("take", None)]:
                if step == "take" and not before:
                    continue
                after, removed = version(before, step, value)
                if not meets_bag(before, step, value, after, removed):
                    return f"fails on {before} at {step} {value}"
    return "meets the bag in every case"


for version in [stack, queue, no_repeats]:
    print(f"{version.__name__}: {first_failure(version)}")
```

The stack and the queue both meet the bag, although they disagree with each other on almost everything. The bag's contract says only that *some* item that was there comes out. The third version throws away repeats, and the counterexample is the smallest possible: there was already an `a`, another was stored, and the bag expected two.

The abstraction function has a use that needs no mathematics. **If you cannot say how the subclass's state appears to someone who knows only the general class, the inheritance has not been thought through yet.** Leavens and Naumann observe that it is not part of the essence of substitution: it goes away when you look only at observable behaviour [@leavens2015, p. 5]. As an instrument for checking a concrete case, it is still the most direct.

## Who has to comply, and who escapes
In 1994, the relation was required between each type and the type immediately above. Leavens and Naumann show that, for the client's reasoning, what matters are the classes from which objects are created. An interface in between may have a specification that does not fit with the one above, as long as the concrete class meets both [@leavens2015, p. 10-11]. They themselves recall a good reason for requiring it of everyone: anyone reading only the interface in the middle draws incomplete conclusions [@leavens2015, p. 11-12].

There is also a way to escape the rule by the letter. A specification can say "if this object is exactly of class `Cell`, then...". The subclass is never exactly that class, so nothing is required of it, and the condition is satisfied for lack of cases. The authors' example has an inheriting cell store double what it was given [@leavens2015, p. 38-39]. It is formally correct and it warns users: this promise does not hold for subclasses. It is more honest than silence, and makes clear that inheritance is there to reuse code.

## The row that summaries lose: history
The conditions on preconditions and postconditions look at one call at a time. What is missing is what you can prove by looking at two moments. If a type has no operation that alters the route, the client can read the total now and trust it in a little while.

```python rodar
class Route:
    def __init__(self, stops):
        self._stops = list(stops)

    def stop(self, i):
        return self._stops[i]

    def how_many(self):
        return len(self._stops)


class EditableRoute(Route):
    def skip(self, name):
        self._stops.remove(name)


def print_sign(route, halfway=lambda: None):
    total = route.how_many()
    halfway()
    return [route.stop(i) for i in range(total)]


line = EditableRoute(["school", "hospital", "market"])
print("alone:", print_sign(line))
try:
    print_sign(line, halfway=lambda: line.skip("hospital"))
except IndexError as error:
    print("with someone else editing:", error)
```

```svg alt="At the top, a route with three stops that never changes. Below, the same route loses the hospital after the call to skip and is left with two stops" legenda="Each inherited method is still right when seen alone. What was lost is a promise about two moments: the total read earlier still holds later."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Route: what you see once stays true</text><path d="M30 56H270" stroke="#6aaeff" stroke-width="3"/><circle cx="40" cy="56" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="34" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">school</text><circle cx="160" cy="56" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="160" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">hospital</text><circle cx="280" cy="56" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="280" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><text x="330" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">3 stops</text><path d="M8 104H392" stroke="#a9b7c6" stroke-width="1.5"/><text x="12" y="130" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">EditableRoute: one more method</text><path d="M30 162H270" stroke="#c084fc" stroke-width="3"/><circle cx="40" cy="162" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="34" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">school</text><circle cx="160" cy="162" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="160" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">hospital</text><circle cx="280" cy="162" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="280" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><text x="330" y="166" font-size="15" fill="#a9b7c6" text-anchor="middle">3 stops</text><path d="M160.0 196.0L160.0 217.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(160.0 217.0) rotate(90.0)"/><text x="172" y="217" font-size="15" fill="#fb8b8b" text-anchor="start">skip</text><path d="M30 246H150" stroke="#c084fc" stroke-width="3"/><circle cx="40" cy="246" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="34" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">school</text><circle cx="160" cy="246" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="160" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">market</text><text x="330" y="250" font-size="15" fill="#fb8b8b" text-anchor="middle">2 stops</text></svg>
```

`EditableRoute` altered none of the inherited methods. `stop` and `how_many` are the same, and a test that goes through their contracts passes. What broke the sign was one *extra* method, called by someone who held another reference to the same object.

Liskov and Wing call a property historical when it holds between any two states in the object's life, and ask the type to declare it in a clause of its own. Our route's would be: "at any two moments, the stops are the same". The subtype has to keep that clause, including with its new methods [@liskov1994, p. 1823]. With this tool, they refuse relations that earlier work accepted [@liskov1994, p. 1838].

Another example of theirs is surprising. A window on the screen moves only up and to the right, because the operation demands a positive displacement. A subclass accepts any direction. It **demands less**, which the precondition rule allows. But the client could deduce that windows never go down, and that has stopped being true [@liskov1994, p. 1829]. Demanding less is safe for the call and may not be for the history. The lesson's summary, "may not demand more or deliver less", needs this note: *delivering* includes what is promised about time.

Not everyone agrees with that strictness. Liskov and Wing report that Dhara and Leavens accepted a mutable pair as a subtype of an immutable pair, provided that no object was seen through both types at once [@liskov1994, p. 1838]. With no other reference, nobody notices the change. It is a real condition in programs that do not share objects, and hard to guarantee in those that do.

## Leaving the door open on purpose
If the specification rules the swap, you can write it with those who will come later in mind. The more general type should say less. Liskov and Wing use a bag with the operation "take out one element", without saying which. That indecision lets a stack and a queue be subtypes of it, each deciding in its own way [@liskov1994, p. 1833]. When there is no honest common type, they create one that nobody implements, holding only what all of them keep [@liskov1994, p. 1835].

For the box office, the more open sentence would be: "selling takes away *at least* `how_many` seats, and returns how many are left". With it, `InPairs` passes. The price falls on the users: nobody can work out the remaining seats for themselves any more, only ask. **Every freedom given to a substitute is a certainty taken from a user.** Choosing the point is design, and no test chooses it for you.

# quebre
## What is found in real code
```svg alt="Bars: demands more, 1,242; unclassified, 556; the same, 351; minor change, 193; demands less, 40" legenda="Data from Dietrich and colleagues, table 7. The red bar is the only one that breaks the swap. The numbers count only methods in which some contract was detected."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Contracts on overridden methods</text><text x="12" y="54" font-size="15" fill="#e6edf3" text-anchor="start">demands more than the original</text><rect x="12" y="60" width="310" height="14" rx="3" fill="#fb8b8b"/><text x="330.0" y="73" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1,242</text><text x="12" y="98" font-size="15" fill="#e6edf3" text-anchor="start">unclassified</text><rect x="12" y="104" width="139" height="14" rx="3" fill="#a9b7c6"/><text x="158.77616747181963" y="117" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">556</text><text x="12" y="142" font-size="15" fill="#e6edf3" text-anchor="start">the same</text><rect x="12" y="148" width="88" height="14" rx="3" fill="#6aaeff"/><text x="107.6086956521739" y="161" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">351</text><text x="12" y="186" font-size="15" fill="#e6edf3" text-anchor="start">minor change</text><rect x="12" y="192" width="48" height="14" rx="3" fill="#6aaeff"/><text x="68.17230273752013" y="205" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">193</text><text x="12" y="230" font-size="15" fill="#e6edf3" text-anchor="start">demands less than the original</text><rect x="12" y="236" width="10" height="14" rx="3" fill="#34d399"/><text x="29.98389694041868" y="249" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">40</text></svg>
```

| Study | Material | Finding |
|---|---|---|
| Pradel and Gross, 2013 | widely used Java classes | about 30% of those tested crashed in place of the superclass |
| Dietrich and others, 2017 | 200 projects on Maven Central | 1,242 cases of a greater demand on an overridden method |
| Maddox and others, 2018 | more than 20 million Java classes | only 8% to 24% of the pairs with effects had the same effects |
| Ferreira and others, 2024 | 2,390 Android applications | 232 of 610 records with a greater demand |

The numbers are striking and measure different things. Read each for what it counts.

**Pradel and Gross** generated automatic tests that use the superclass and the subclass in the same way and give a warning when the subclass does something the other never does. The figure of 30% is for classes that crash [@pradel2013]. We had access only to the abstract.

**Dietrich and colleagues** compared the detectable contracts on overridden methods. Among the 2,382 records, 1,242 demand more than the original, and 40 demand less [@dietrich2017, p. 9:18]. That is 52% of the total, or 68% of those the tool managed to classify. But the universe is that of methods with some recognisable contract, almost always an exception thrown when the argument will not do. A method with no written contract does not appear. The authors warn that their analysis is mechanical and does not assess impact [@dietrich2017, p. 9:20]. Even so, the examples are concrete: in Hibernate, the base class accepts any offset, and the subclass for one particular database refuses negative ones, with no warning in the base's documentation [@dietrich2017, p. 9:18-19].

**Maddox, Long and Rajan** compared effects: exceptions, locks, input and output, calls. Most pairs differ [@maddox2018, p. 1]. A different effect is not yet a violation. That is why they read samples by hand. In 20 pairs in which the subclass threw `UnsupportedOperationException`, all 20 broke substitution [@maddox2018, p. 5]. In 50 pairs with more input and output in the subclass, 37 had some violation [@maddox2018, p. 8]. The samples were drawn within suspect categories, so none of these proportions holds for the whole.

**Ferreira, Mendes and Ferreira** repeated Dietrich's design on Android applications, with Java and Kotlin. Demanding more was again the most common kind of violation, with 232 of 610 records, 38% [@ferreira2024, p. 10]. It is the closest thing to a replication that we found.

The pattern common to the studies is useful to reviewers: **the typical violation is one more refusal on the way in.** It can be born of good intentions, like the `InPairs` that raises `ValueError`. When the refusal is there because the subclass has nothing to do with that operation, the defect usually lies in the size of the contract, which is the theme of the lesson [aula:interfacepequena].

## The same rule, with time in the role of inheritance
A library's new version takes the old one's place in its users' lives. Dietrich and colleagues applied the same classification to neighbouring versions. The picture changes: 652,395 contracts stayed the same, 12,675 came to demand less, 2,777 came to demand more and 7 came to guarantee less [@dietrich2017, p. 9:18]. The safe direction is more than four times as common as the dangerous one, the reverse of what was seen in inheritance.

The comparison between the two tables is the lesson's and calls for care, because the universes are different. One plausible explanation is that whoever publishes a new version knows there are clients, and whoever writes a subclass often thinks only of their own case. The exception is instructive: a widely used logging library withdrew, in a patch release, its guarantee of never returning null [@dietrich2017, p. 9:18]. The version number said "nothing changed", and the contract had.

## Why so many violations and so few crashes
If there are so many, why do systems not crash every day? The studies suggest three answers.

The first: much inheritance is not used for substituting. Tempero, Yang and Noble examined 93 Java systems and concluded that at least two thirds of the inheritance relations are, somewhere, used as subtypes [@tempero2013, p. 15]. The other third, roughly, never swaps anything. Brekelmans repeated the study in a master's dissertation, with 86 Java systems and 83 in C#. In Java, the results were similar; in C#, the inheritance patterns were used less [@brekelmans2014, p. 1].

The second: the violation is there and has not been called yet. In Maddox's sample, in only one case did the client check the class before calling, to protect itself. The authors read this as a sign of dormant defects [@maddox2018, p. 5].

The third: nobody wrote the promise down. The same authors found, in the pairs they read, no documentation at all about safe use by several threads, although in 15 of 50 the subclass had lost the protection that the superclass had [@maddox2018, p. 6-7]. Without the written sentence, each side is right.

## The monitor that hides the mistake
A team decides to check contracts at run time. To respect substitution, it joins the base's and the child's preconditions with "or". It looks like the right translation of the rule, because the combination always demands less than either.

```python rodar
def base_pre(a):
    return a > 0


def child_pre(a):
    return a > 10


def merge(a):
    if base_pre(a) or child_pre(a):
        return "passed"
    return "the caller is to blame"


def compare(a):
    if not base_pre(a):
        return "the caller is to blame"
    if not child_pre(a):
        return "whoever wrote the subclass is to blame"
    return "passed"


for a in [-1, 5, 20]:
    print(f"{a}: merge says {merge(a)!r}; compare says {compare(a)!r}")
```

With the value 5, the call is legitimate under the base's contract and forbidden by the child's. The monitor that merges lets it through: the mistake made by whoever wrote the inheritance has vanished, and the value 5 goes on into code that was counting on more than 10. It will blow up later, with the blame pointing at someone else. The example is from Findler, Latendresse and Felleisen, who examined four tools of the time and showed the problem in them [@findler2001, p. 2-3]. Their way out is to treat the case as a third kind of failure, that of the hierarchy, and to name whoever declared the relation [@findler2001, p. 4].

The discussion is still current in any language that checks data at the boundary. Joining rules so that everything passes is different from checking that they fit together.

## How far types can help
Khan and colleagues took the public defects already fixed in 210 Python projects, went back to the version before the fix, added annotations and ran mypy. It would have prevented 15% of those that were corrections, or 11% of them all [@khan2022, p. 2]. The study does not single out violations of substitution, so the number serves only as an order of magnitude for what type checking reaches in Python. The authors regard it as a lower bound, since defects caught before publication are not counted.

And even the half that types promise to cover may have holes. Amin and Tate showed short programs that, in Java and in Scala, turn a value of one type into another with no explicit conversion, through an interaction between generic types and the null value. The flaw had been there for 12 years, in languages formally studied many times [@amin2016, p. 1 and 10]. It is rare to run into it by accident. The lesson for us is modest: "the compiler guarantees it" is a sentence about the compiler's theory.

## Contract tests in practice
The everyday tool is still the lesson's: the same set of tests against each version. Interviews with 30 people experienced in property-based testing, at a single financial company, show that comparing with a reference implementation was the most used kind of property, by 17 of them [@goldstein2024, p. 6]. One reason is the difficulty this lesson keeps repeating: writing the specification is hard work, and the original already is one. The cost is that the original's defects become part of the agreement.

When one of the versions is an outside service, the tests need not run at every change to your code. Fowler suggests following the rhythm of changes to the service, often once a day, and treating a failure as a prompt for a conversation, without stopping the delivery [@fowler2011]. That is how the double from the lesson [aula:inverter] stops agreeing with everything.

## Whoever knows the promise is the one being replaced
The original serves as the reference for testing the new version. There is nearly always a person who is the original: they know what nobody wrote down. And they are asked to help make their own work unnecessary. The weather institute in this scene, with its people and numbers, is fictional.

For eleven years Rufino has maintained the service that reads 180 rain gauges. Anaí's team wrote another, faster one, to go live in June. Clóvis, the director, writes to Rufino: "I need you to document the current behaviour by Friday". Rufino sends four lines.

The new service passes every test built from the four lines. The two run side by side as a precaution. In the first week of rain, nine gauges lose their signal. The old service answers `-1`, which means "I don't know". The new one answers `0`, which means "it didn't rain". If only the new one had been live, three neighbourhoods in a storm would have looked dry on the warning map.

"You hid this", says Anaí. "Everybody knows it's minus one", says Rufino.

### Ill will is the first hypothesis, and maybe the worst
Both sentences may be sincere. To Rufino, the `-1` stopped being a detail ten years ago. He didn't leave it out; it never crossed his mind that anyone didn't know. To Anaí, four lines in answer to an official request are a message.

There is also what Rufino didn't say, because nobody asked: what happens to him in July? Clóvis doesn't know. He thought about it and decided to speak once he had the answer. Rufino learned, from the silence, that there was no answer.

Gabriel Szulanski studied 122 transfers of good practice within eight companies. The habit is to blame motivation. What got in the way most was something else: the receivers had no grounding with which to absorb it, nobody could say for certain **why** it worked, and the relationship between the two sides was laborious [@szulanski1996]. We read the abstract. There, the practice being transferred would go on existing at the source. Here, the source is going to be switched off, and motivation may weigh more than the study suggests. Even so, it changes the order of the questions. Before "why doesn't he want to?" comes "what question would bring out what he doesn't even know he knows?".

### From interrogation to list
Asking someone to "document the behaviour" doesn't help, because what is missing is invisible to the writer. Anaí changes the request. She takes Rufino the cases in which the two services disagreed and asks, one by one: is this a promise, a defect or an accident?

In two weeks, there are 23 differences:

| What Rufino says | How many | What is done |
|---|---|---|
| a promise, and someone depends on it | 14 | becomes a contract test |
| an old defect, which users learned to work around | 6 | fix it and **say so**, because someone relies on it |
| "I never understood why" | 3 | ask the users, before choosing |

The six in the middle are this lesson's trap. Copying the original with its defects would be safer for the date. Fixing them without notice would break whoever had adapted.

Clóvis has two reasonable options. Keep June and accept the 14 promises already tested, with three open questions in the rainy season. Or run both services until August, with the cost of twice the machines and a team watching the comparison. He chooses August. Anaí's team loses its June celebration and spends two months unable to start the next project. And he does, late, what should have come before the request: he tells Rufino what has been decided about his post, and what hasn't.

::: exercicio Ask for what only he knows
You need a person to help write the tests for the system that will replace theirs. Their future hasn't been decided. Write the request, in up to seven sentences.
:::
::: solucao
One version: "Rufino, the new service disagreed with yours in 23 cases, and I can't judge any of them alone. I'd like to go through them with you one by one: is it a promise, a defect or an accident? That's four meetings of an hour, and the list goes out with both our names. I know I'm asking for help to switch off what you built. I asked Clóvis what happens to your post in July, and he hasn't decided yet; we agreed that he'll speak to you by Wednesday, even if only to say that. If you'd rather hear it from him before we start, I'll wait. What do you think I haven't asked yet?"

**Marking, from 0 to 5.** Brings concrete cases, instead of asking for "the documentation" (1). Gives credit and says how much work it is (1). Says frankly what the request means for the person (1). Doesn't promise what they can't: separates what is decided from what isn't, and says who will answer (1). Leaves room to wait and for what you haven't seen (1). "Your experience is very important to us", with nothing else, scores nothing.
:::

**One step up.** A principal puts a line in the replacement plan for whatever exists only in someone's head, with time and an owner, as she does for the machines. Clóvis needs to look at the sequence of what he did. He asked a man to describe his own replacement, by Friday, without telling him what came next. The four lines were an answer in proportion to the request. Three dry neighbourhoods on the map were nearly the price.

# agora
## Exercises, from the first to a qualifying one
::: exercicio Allowed or not allowed
The agreement for `find(code)` is: "takes a 6-digit code, returns the book or `None`, within 1 second". Say whether each change allows the swap. (a) It also accepts 13-digit codes. (b) It raises an error when it finds nothing. (c) It never returns `None`, because it buys the book on the spot. (d) It returns within 3 seconds. (e) It notes each search in a file. (f) It requires `log_in()` to have been called first.
:::
::: solucao
(a) Allowed: it demands less. (b) Not allowed: an exception the original did not have. (c) By the letter, allowed: "the book or `None`" includes "always the book". If buying spends money, the agreement was incomplete, and the right discussion is about the agreement. (d) Not allowed, because the deadline was promised. Had it not been, it would be allowed, and many people would rightly complain about a promise nobody wrote down. (e) Allowed, with the same reservation as (c). (f) Not allowed: it is a new precondition, disguised as an order of calls.

Cases (c) and (e) show the limit of the theory. It compares what is written. Finding what has not been written is work for a conversation.
:::

::: exercicio The square, once and for all
Write a rectangle with `set_width` and a square that inherits from it and keeps its sides equal. Write two contracts: one that promises only that the width ends up as asked, and another that also promises that the height does not change. Run both against both classes.
:::
::: solucao
```python rodar
class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def set_width(self, value):
        self.width = value


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, value):
        self.width = self.height = value


def width_obeys(shape):
    shape.set_width(7)
    return shape.width == 7


def height_stays(shape):
    before = shape.height
    shape.set_width(before + 3)
    return shape.height == before


contracts = {
    "width only": [width_obeys],
    "independent sides": [width_obeys, height_stays],
}
for name, rules in contracts.items():
    for make in [lambda: Rectangle(2, 5), lambda: Square(5)]:
        failures = [r.__name__ for r in rules if not r(make())]
        kind = type(make()).__name__
        print(f"{name} | {kind}: {failures or 'meets it'}")
```

The same class meets one contract and violates the other. The question "is a square a rectangle?" has no answer; "does the square meet *this* contract?" has one. In the 1996 article, the function that breaks is the one that sets the width and the height and trusts their product. It assumes the sides are independent [@martin1996, p. 4-5]. If nobody will ever alter the shape, the contract loses both rules about change, and the question disappears.
:::

::: exercicio Can a cache take the place of a store?
Write a cache's contract as "reading returns `None` or the last value stored, never an old value" and a store's as "reading returns the last value stored". Test three classes: a dictionary, one that remembers only the last key and one that updates late. Which contract refines which?
:::
::: solucao
```python rodar
class Memory:
    def __init__(self):
        self.data = {}

    def push(self, key, value):
        self.data[key] = value

    def read(self, key):
        return self.data.get(key)


class Forgetful(Memory):
    def push(self, key, value):
        self.data = {key: value}


class Late(Memory):
    def __init__(self):
        super().__init__()
        self.waiting = {}

    def push(self, key, value):
        if key in self.waiting:
            self.data[key] = self.waiting[key]
        self.waiting[key] = value


def never_shows_old(cache):
    last = {}
    for key, value in [("a", 1), ("b", 2), ("a", 3), ("b", 4)]:
        cache.push(key, value)
        last[key] = value
        seen = [(cache.read(c), v) for c, v in last.items()]
        if any(got not in (None, v) for got, v in seen):
            return False
    return True


def keeps_all(cache):
    cache.push("a", 1)
    cache.push("b", 2)
    return (cache.read("a"), cache.read("b")) == (1, 2)


for kind in [Memory, Forgetful, Late]:
    fresh, everything = never_shows_old(kind()), keeps_all(kind())
    print(f"{kind.__name__}: cache {fresh}, store {everything}")
```

The store refines the cache: "the last value" is a case of "`None` or the last value". Every store will do as a cache, and the reverse fails. `Forgetful` is an honest cache. `Late` is no use as either: it returns an old value, the one thing both forbid.

Here the weaker postcondition is an advantage. Writing "or `None`" in the contract obliges users to deal with absence, and that is what leaves the door open to discarding items when memory runs out.
:::

::: exercicio Substituting twice
Prove that, if $E_2$ refines $E_1$ and $E_3$ refines $E_2$, then $E_3$ refines $E_1$. Then explain why this does not guarantee that an object which passed the tests for $E_2$ will do in place of $E_1$.
:::
::: solucao
By the definition, $E_2$ refines $E_1$ when the set of programs that meet $E_2$ is contained in the set of those that meet $E_1$. Set inclusion is transitive, and that is the end of it. It is worth doing it through the conditions too. If $\mathrm{pre}_1 \Rightarrow \mathrm{pre}_2$ and $\mathrm{pre}_2 \Rightarrow \mathrm{pre}_3$, then $\mathrm{pre}_1 \Rightarrow \mathrm{pre}_3$. And, if $\mathrm{pre}_1$ and $\mathrm{post}_3$ hold, then $\mathrm{pre}_2$ holds, hence $\mathrm{post}_2$, hence $\mathrm{post}_1$.

The second part: passing tests is not meeting the contract. Transitivity belongs to the specifications. Each step of incomplete tests can let a different case through, and after three steps the last object may fail in something that no test covered.
:::

::: exercicio One class, two contracts
This one would fit in a qualifying exam. A class has to meet $E_1$ and $E_2$ at the same time. Define
$E_\sqcup = (\mathrm{pre}_1 \vee \mathrm{pre}_2,\ (\mathrm{pre}_1 \Rightarrow \mathrm{post}_1) \wedge (\mathrm{pre}_2 \Rightarrow \mathrm{post}_2))$,
with the preconditions evaluated in the initial state. (i) Prove that a program meets $E_\sqcup$ if, and only if, it meets $E_1$ and $E_2$. (ii) Conclude that $E_\sqcup$ is the least demanding of the specifications that refine both. (iii) Show that $E_\sqcup$ may be impossible to meet even when $E_1$ and $E_2$, on their own, are possible.
:::
::: solucao
**(i)** Suppose $P$ meets $E_1$ and $E_2$, and that $\mathrm{pre}_1(s) \vee \mathrm{pre}_2(s)$. One of the two holds, so $P$ finishes, in some $t$. If $\mathrm{pre}_1(s)$ holds, $\mathrm{post}_1(s,t)$ holds; the same goes for 2. Those are the two implications, so $P$ meets $E_\sqcup$. The other way, suppose $P$ meets $E_\sqcup$ and that $\mathrm{pre}_1(s)$. The disjunction holds, $P$ finishes in $t$, and the first implication gives $\mathrm{post}_1(s,t)$. So $P$ meets $E_1$. By symmetry, it meets $E_2$.

**(ii)** By (i), the programs that meet $E_\sqcup$ are exactly the intersection of those that meet $E_1$ with those that meet $E_2$. A specification $E$ refines both when its programs are contained in both sets, that is, in the intersection, that is, when it refines $E_\sqcup$. So $E_\sqcup$ refines both and is refined by any other that does.

**(iii)** Let $E_1$ be "you may always call, and the result is 0" and $E_2$ be "you may always call, and the result is 1". Each is possible. Together they ask for $0 = 1$. The example is from Leavens and Naumann [@leavens2015, p. 46], who also show that this construction is what languages such as JML do when a subclass inherits the superclass's specification [@leavens2015, p. 12].

Item (iii) turns up in real life when a class implements two interfaces that contradict each other. No isolated test of either interface is wrong. What does not exist is the class.
:::

## A small research plan
**Question.** How many classes in Python's standard library, registered as `Mapping` or `Sequence`, disagree with `dict` or `list` on some common operation?

**Method.** List the classes that the `collections.abc` module recognises. For each pair, generate scripts of operations allowed by the abstract type's documentation, in phases, as the simulation showed, with a fixed seed. Compare results and exceptions. Reduce each disagreement to the smallest script and classify it by hand: a violation of what is documented, a promise nobody wrote down or an announced difference.

**What is measured.** Disagreements per class, the size of the smallest script and how many are already described in the documentation.

**Threats to validity.** The reference is an implementation and may have quirks that nobody promised. The generator defines what can be found. Classification by hand depends on the reader; ask a second person to classify a part and report the agreement. The standard library is better cared for than the average project.

**What would already be a result.** A list of unwritten promises on which many classes diverge. It would serve as a proposal for improving the documentation.

# lembrar
## Where serious people disagree
::: debate Should the subclass inherit the contract or answer for it?
**Inherit.** In JML, the subclass's effective specification is the combination of its own with the inherited ones, the construction in the last exercise. Substitution is then guaranteed by definition, and it is the implementation that has to cope [@leavens2015, p. 12].

**Answer.** Findler and colleagues argue that combining in silence hides the mistake of whoever wrote a harsher condition. The tool should compare the two and report the hierarchy [@findler2001, p. 2-4].

**When each side is right.** For *proving* a program, the combination is comfortable: if the implementation does not meet it, the proof fails and nobody is deceived. For *monitoring* a running program, you see only the case that happened, and the combination erases precisely the clue. The two groups solve different problems with the same formula.
:::

::: debate Is so demanding a relation any use?
The authors themselves raise the objection: the requirement is strong and might rule out useful relations. After examining examples, they conclude that it captures what people want from a hierarchy, with some surprises [@liskov1994, p. 1830]. The data from later years show a lot of real code outside the rule. There are two readings. One says that the rule is good and the practice is bad. The other says that the contracts people have in their heads are looser than those researchers infer from the superclass's code. The studies we read do not separate the two, because none asked the code's authors what the promise was.
:::

## What is still open
| Question | How to investigate | Data | Main threat |
|---|---|---|---|
| How can you speak of an interface's history without knowing the state of whoever implements it? | proof methods based on the sequence of calls | collection libraries | the effort of specifying |
| How many detected violations become defects? | follow each case to a report or a fix | projects with a defect history | many defects are never reported |
| What do people promise when they override a method? | interview whoever wrote the pairs that diverge | the pairs published by Dietrich and by Maddox | memory of old decisions |
| How can you assess whether a case generator covers the contract? | measure which situations of the precondition were exercised | existing property-based tests | covering situations is not covering errors |

The first row is active. Jinting Bian's thesis, defended in Leiden in 2024, starts from the difficulty of verifying Java methods that take an interface as a parameter, and proposes describing an object by its history of calls and returns [@bian2024]. The work that followed, in 2026, defines substitution as a relation between sets of histories and proposes a proof method for it [@bian2026]. We read the abstracts of both. The idea speaks to the editable route: if a type is the set of possible histories, an extra method that alters the object creates histories the original did not have.

The last row comes from the interviews on property-based testing, in which evaluating the tests' effectiveness and writing generators were the weaknesses reported [@goldstein2024, p. 1].

This lesson's theorem also has a border worth remembering. Leavens and Naumann left concurrency out of their model [@leavens2015, p. 4]. With several threads, the state may change between checking the precondition and making the call, and "holds before" no longer has a single meaning. The lesson [aula:corrida] shows that gap open.

**What would change this lesson's conclusion.** The logical part does not depend on data: it changes only if the definition of a swap changes. The practical recommendation does. If a study followed thousands of violations and showed that almost none becomes a defect, it would make sense to spend less on contract tests and more on documentation. If it showed that most defects come from unwritten promises, the priority would be the same for another reason.

## What to take to the next review
In front of a class that is going to take another's place, four questions:

1. What is the sentence of the agreement, and where is it written?
2. Is there a call that the original accepted and this one refuses?
3. Is there an answer that this one gives and the original never would?
4. Does what you could assume between one call and the next still hold?

The last three questions are the theorem in plain words. The first is the one most often missing.
