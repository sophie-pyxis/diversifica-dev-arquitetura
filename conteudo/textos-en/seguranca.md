# ideia
## What it did yesterday becomes the right answer
Every test compares what came out with what should have come out. The part that knows the expected answer is called an **oracle**. In an ordinary test, the oracle is the rule: someone has read the contract and knows that 15 minutes are free. In old code, nobody knows the rule. This lesson's way out is to change oracles: the program itself gives the answer, in the version from before.

::: definicao Characterisation test
Let $f$ be a function in use, $X$ a finite set of inputs and $O$ a way of observing what happens when $f$ runs. The **photo** is the set of pairs $(x, O(f, x))$ for $x \in X$. A **characterisation test** runs the new version $g$ on the same inputs and fails if $O(g, x) \ne O(f, x)$ for some $x \in X$.
:::

The definition, worded for this lesson, lays bare the three choices that decide whether the net holds: **which inputs** ($X$), **what to observe** ($O$) and **what counts as equal** (the sign $\ne$). The first pass dealt with the first choice. The other two cause a good share of the trouble in real systems.

## Who named it
In 2002, Michael Feathers published a twelve-page text on legacy code. In it, what sets legacy code apart from the rest is not age but the lack of tests [@feathers2002, p. 1]. He proposes a *test covering*: a set that creates an invariant over a small area of the system. Correct behaviour comes to be defined by what the code did yesterday, not by an outside standard. If the covering reveals a result that the system should not give, that is dealt with later, separately [@feathers2002, p. 2].

The book he published next changed the name to *characterization test* and defines it, in the glossary, as a test written to document current behaviour and preserve it while the code changes [@feathers2004]. Other communities reached the same idea by their own routes:

| Name | What it keeps | Where it is used most |
|---|---|---|
| Characterisation test | chosen answers from one part of the code | before touching code with no tests |
| *Golden master* | a whole output, approved once | reports, files, compilers |
| *Snapshot* | an output recorded by the test tool | screens and API responses |
| Regression test | any old test that should still pass | at every release |

## Where it sits on the map of oracles
Barr, Harman, McMinn, Shahbaz and Yoo organised the research on oracles in a 2015 survey. They separate the **specified** oracle, which comes from a formal description, the **derived** one, which comes from another source such as an earlier version or a set of runs, the **implicit** one, which recognises evident failures such as a crash, and the case in which it is left to a **person** to decide. Comparison between versions appears among the derived ones [@barr2015, p. 7, 13].

The classification explains a limit. A derived oracle knows whether something changed. It does not know whether it is right, and no amount of care in choosing inputs will give it that knowledge. As early as 1982, Elaine Weyuker dealt with programs for which no oracle exists, or for which checking the answer takes an extraordinary amount of time [@weyuker1982]. Inherited code with no documentation tends to be of that kind.

## Neighbours it is confused with
**Unit test of the rule.** It says what *should* happen and serves as a document. The photo says what *does* happen. If you know the rule, write the first one.

**Property-based test.** It checks a general claim, such as "the charge never falls as time goes by". It can report a mistake that the photo preserves. The two complete each other.

**Running side by side in production.** Both versions receive the real requests, and the answers are compared. It is the same definition, with $X$ chosen by the customers. It is part of gradual replacement, the subject of [aula:paralela].

# imagine
The restorer teaches the hardest rule to follow: recording the stone that looks wrong *without correcting it*. Whoever repairs and dismantles at the same time no longer knows what changed by decision and what changed by accident.

The analogy misleads because the whole mosaic fits in one photo. A program does not. The car park function has an answer for every possible minute, and the lesson's photo keeps six of them. It is like photographing six stones and hoping for the rest. Almost everything that is difficult in this lesson lies in choosing the stones.

It also hides what does not show on the surface. The photo of the mosaic does not show the glue. A photo of a function does not show the email it sent, the row it wrote to the database or the order in which it did the two things, unless you decide to look there.

# preveja
## "It went through every line" does not mean "protected"
There is a common guess: if the tests run 100% of the lines, the net is closed. The program below takes two photos of the lesson's function. Each of them goes through the five lines inside. Then it swaps `<=` for `<`, the mistake from the "Break it on purpose" part, and asks who noticed.

```python rodar
import sys


def charge(minutes):
    if minutes <= 15:
        return 0
    if minutes > 120:
        return 20
    return 5 + minutes // 60 * 3


def swapped_charge(minutes):
    if minutes < 15:
        return 0
    if minutes > 120:
        return 20
    return 5 + minutes // 60 * 3


def lines_visited(function, inputs):
    seen = set()

    def watch(frame, event, _):
        if frame.f_code is function.__code__ and event == "line":
            seen.add(frame.f_lineno - function.__code__.co_firstlineno)
        return watch

    sys.settrace(watch)
    for m in inputs:
        function(m)
    sys.settrace(None)
    return len(seen)


for photo in ([10, 60, 200], [15, 16, 120, 121]):
    changed = [m for m in photo if charge(m) != swapped_charge(m)]
    print(photo, "lines:", lines_visited(charge, photo), "of 5, flags:", changed)
```

The coverage is the same, and one of the nets has a hole exactly the size of the defect. Coverage measures where the run *went*. It does not measure whether anyone would *look* at a different result. It can be trusted in one direction: a line that was not visited is a line with no net.

## What the data say about coverage
Laura Inozemtseva and Reid Holmes built 31,000 test suites for five Java systems, the largest with 724,000 lines, by drawing at random from the tests that already existed. They measured coverage and the ability to notice planted defects [@inozemtseva2014, p. 1, 4]. Without controlling for the size of the suite, the relationship looked strong. In one of the systems, the correlation was between 0.80 and 0.85, and it fell to practically zero when suites with the same number of tests were compared. In another, the fall was smaller, to somewhere between 0.46 and 0.85 [@inozemtseva2014, p. 7]. Their conclusion: low coverage may point to an insufficient net, high coverage does not point to an effective one, and setting a value as a target is unlikely to produce good tests [@inozemtseva2014, p. 8].

It is the size trap you saw in [aula:cheiro], now on the side of the tests: a larger suite covers more *and* notices more.

## Twelve years later, the answer depends on the question
In 2026, Zhao, Zhou and Cohen repeated the study with more than 100,000 tests written by eleven language models. They reached another result: size explained almost none of the relationship, and coverage and mutation helped to predict the discovery of real defects, *provided* the code given to the model could be taken as correct. When the code might already have the defect, coverage could no longer be trusted [@zhao2026, p. 18].

Who is right? The authors point at the difference in method. The 2014 study drew tests from a large pool, and a larger draw gathers more pieces. In the 2026 one, each suite was born for a single method, and size followed need [@zhao2026, p. 18-19]. Characterisation is closer to the second case: few tests, made for one piece of code, taking the present as correct *by decision*. Here coverage is informative. It assesses your net, and still says nothing about the system being right.

# rodar
## What each input is worth
The lesson says that six well-chosen inputs are worth more than a thousand in the middle. That can be measured. A **mutant** is a copy of the program with one small, deliberate alteration: a `<=` that becomes `<`, a 15 that becomes 16, an addition that becomes a subtraction. A photo notices the mutant when at least one answer changes. The program creates every mutant from a list of swaps and compares four photos.

```python rodar
import ast
import random

SOURCE = """
def charge(minutes):
    if minutes <= 15:
        return 0
    if minutes > 120:
        return 20
    return 5 + minutes // 60 * 3
"""
SWAPS = {
    ast.LtE: [ast.Lt, ast.Gt],
    ast.Gt: [ast.GtE, ast.LtE],
    ast.Add: [ast.Sub],
    ast.Mult: [ast.Add],
    ast.FloorDiv: [ast.Mult],
}


def build(tree):
    space = {}
    exec(compile(ast.fix_missing_locations(tree), "charge", "exec"), space)
    return space["charge"]


def mutants():
    total = sum(1 for _ in ast.walk(ast.parse(SOURCE)))
    for i in range(total):
        node = list(ast.walk(ast.parse(SOURCE)))[i]
        if isinstance(node, ast.Constant):
            options = [node.value - 1, node.value + 1]
        elif isinstance(node, ast.Compare):
            options = SWAPS[type(node.ops[0])]
        elif isinstance(node, ast.BinOp):
            options = SWAPS[type(node.op)]
        else:
            continue
        for new in options:
            tree = ast.parse(SOURCE)
            target = list(ast.walk(tree))[i]
            if isinstance(target, ast.Constant):
                target.value = new
            elif isinstance(target, ast.Compare):
                target.ops = [new()]
            else:
                target.op = new()
            yield build(tree)


def measure():
    original = build(ast.parse(SOURCE))
    found = list(mutants())
    draw = random.Random(5)
    photos = {
        "six at the limits": [15, 16, 59, 60, 120, 121],
        "six random": draw.sample(range(1441), 6),
        "a hundred random": draw.sample(range(1441), 100),
        "all 1,441": range(1441),
    }
    for name, photo in photos.items():
        caught = sum(any(original(m) != g(m) for m in photo) for g in found)
        print(f"{name:17} notices {caught} of {len(found)} mutants")


measure()
```

Six inputs at the limits notice all 21. Six random ones notice 4. A hundred random ones still let 7 through. Chance is not to blame: a limit shifted by 1 minute alters the answer in **one** minute out of 1,441, and you have to hit that one.

Feathers was already recommending both halves of this in 2002: start with the boundary values, then *change the code on purpose* to see what moves in the output, which gives ideas for new tests [@feathers2002, p. 10]. A mutation tool automates the second half.

## The arithmetic of chance
If the new version differs in a proportion $p$ of the inputs, the chance that $n$ random inputs notice nothing is $(1 - p)^n$. To notice with 95% confidence:

$$ n \ge \frac{\ln 0.05}{\ln (1 - p)} \approx \frac{3}{p} $$

The approximation comes from $\ln 0.05 \approx -3$ and $\ln(1 - p) \approx -p$ for small $p$. Read backwards, it answers the question people ask after comparing versions on real requests: if $n$ requests gave equal answers, what can be claimed? That the proportion of differing requests is, with 95% confidence, at most about $3/n$.

```python rodar
import math


def how_many(proportion, confidence=0.95):
    return math.ceil(math.log(1 - confidence) / math.log(1 - proportion))


for name, p in {
    "1 in 20": 1 / 20,
    "1 in 1,000": 1 / 1000,
    "1 minute of the 1,441": 1 / 1441,
}.items():
    print(f"difference in {name}: {how_many(p)} random inputs")
for n in [100, 1000, 100_000]:
    print(f"{n} matches: difference of up to {1 - 0.05 ** (1 / n):.4%}")
```

```svg alt="A curve that climbs slowly from zero to 95 per cent at 4,316 random inputs. A green dot at the top left marks two inputs at the limits, which always notice" legenda="The chance of noticing a difference in a single minute out of 1,441. The green dot uses the two inputs either side of the shifted limit. The blue curve depends on luck."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M56 30V190H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 47.5H376" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><polyline points="56,190.0 72,166.1 88,146.0 104,129.1 120,114.9 136,103.0 152,92.9 168,84.5 184,77.4 200,71.5 216,66.4 232,62.2 248,58.7 264,55.7 280,53.2 296,51.1 312,49.3 328,47.8 344,46.6 360,45.5 376,44.7" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="332" cy="47.5" r="6" fill="#facc15"/><text x="326" y="76" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4,316</text><circle cx="59" cy="40" r="7" fill="#34d399"/><text x="72" y="32" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2 at the limits</text><text x="48" y="54" font-size="15" fill="#a9b7c6" text-anchor="end">95%</text><text x="48" y="195" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="160" y="115" font-size="15" fill="#6aaeff" text-anchor="start">randomly drawn inputs</text><text x="56" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="216" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">2,500</text><text x="366" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">5,000</text><text x="216" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">number of inputs</text></svg>
```

Compare: 4,316 random draws for what two well-placed inputs settle. Chance wins in another situation, when you do not know where the limits are. And the $3/n$ guarantee has a condition that is often forgotten: the test requests must come from the same mixture as the future ones. A hundred thousand requests from a Tuesday say nothing about the month-end close.

## If you can photograph everything, do it
Notice the last line of the table of mutants. The function's entire domain has 1,441 inputs, and walking through it takes an instant. Before you choose with care, count how many inputs exist. Seven days of the week times three kinds of customer times two currencies makes 42 cases. There is no reason to sample 42.

What forces you to choose is combination: continuous values, free text, sequences of operations. That is when it pays to cross the methods: limits for what you can read in the code, chance for what you do not know, real requests for what nobody would imagine.

## Where to find the real inputs
A record of the calls the system already receives is the richest source. In 2002, the suggestion was to intercept calls without altering the code, save the results, reorganise and compare again [@feathers2002, p. 12]. Gabriel Darbord's doctoral thesis, defended at the University of Lille in December 2025, turns that idea into a tool. Each observed run, with input and output, becomes a test that repeats the input and checks the output, written as readable code. The industrial partner was migrating Java systems with no tests, and the approach was evaluated in Java and in Pharo [@darbord2025, abstract].

The thesis makes a criticism that holds for any generator that chases coverage: tests made that way may preserve incidental behaviour that nobody uses [@darbord2025, p. 13]. And it states its own limits: storing complex objects and dealing with outside state remain difficult, and readability was judged from informal comments by the partner team [@darbord2025, p. 74, 78].

There is one precaution the technique does not remove. Production records contain people's data. Replace names, documents and amounts before you store the photo in the repository, and confirm that the replacement has not erased the case that mattered. How to treat such data is the subject of [aula:lgpd].

# linhas
## What a photo can and cannot prove
Start with what is impossible, because the proof is short and prevents promises.

::: teorema No finite photo is enough on its own
Let $f$ be a function over a domain with more inputs than the photo $X$. There is a $g \ne f$ that passes the characterisation test.
:::

::: demonstracao
Choose an input $z$ outside $X$. Define $g(x) = f(x)$ for every $x \ne z$, and let $g(z)$ be any value other than $f(z)$. On $X$ the two coincide, and the test passes. Outside $X$ they differ at $z$.
:::

Someone may suggest a checker that analyses the two programs and decides whether they are equivalent. For arbitrary programs, it does not exist. This follows from Rice's theorem, from 1953: no non-trivial property of what programs compute can be decided by a general procedure [@rice1953]. "Computes the same as $f$" is one of those properties.

So why does the net work? Because the new version is not an arbitrary function. It was written by someone trying to do the same thing. If we know something about the *shape* it can take, a small photo becomes enough again.

## When a few inputs prove everything
The car park charge is a step function: it stays still and, now and then, jumps. Say that there is a **jump** at $m$ when $f(m) \ne f(m + 1)$.

::: teorema The photo of the jumps
Let $f$ and $g$ be functions on the integers from $0$ to $N$. Suppose $f$ has exactly $k \ge 1$ jumps, and $g$ has at most $k$. If $g$ and $f$ agree on the two inputs either side of each jump of $f$, then $g = f$ on the whole domain.
:::

::: demonstracao
At each jump $m$ of $f$, we have $g(m) = f(m) \ne f(m+1) = g(m+1)$, so $g$ also jumps at $m$. These are $k$ distinct jumps, and $g$ has at most $k$, so the jumps of $g$ are exactly those of $f$. Between two consecutive jumps, before the first and after the last, both functions are constant. Each of those stretches contains an input next to a jump, where the two agree. Constant functions that agree at one point of a stretch agree on all of it.
:::

With $k$ jumps, $2k$ inputs are enough, however large $N$ may be. The hypothesis about $g$ is the part you need to defend in a review: "the new version has not invented any steps". By looking at it, you can check.

## The lesson's photo has a hole
Now apply the theorem to the photo we used. It has six inputs, and the function has more jumps than the numbers written in the code suggest.

```python rodar
def charge(minutes):
    if minutes <= 15:
        return 0
    if minutes > 120:
        return 20
    return 5 + minutes // 60 * 3


def from_table(minutes):
    if minutes <= 15:
        return 0
    if minutes < 60:
        return 5
    if minutes < 90:
        return 8
    return 11 if minutes <= 120 else 20


def find_jumps(function, up_to):
    return [m for m in range(up_to) if function(m) != function(m + 1)]


photo = [15, 16, 59, 60, 120, 121]
print("the photo flags:", [m for m in photo if charge(m) != from_table(m)])
jumps = find_jumps(charge, 1440)
print("jumps after:", jumps)
full = sorted({x for m in jumps for x in (m, m + 1)})
print("photo of the jumps:", full)
print("it flags:", [m for m in full if charge(m) != from_table(m)])
```

There are four jumps, not three. The code shows 15, 60 and 120, but the division `minutes // 60` jumps at *every multiple* of 60, and 120 is one of them. The photo has 120 and lacks 119. So a version that charges 11 from 90 minutes onwards, instead of 120, passes through the net and overcharges anyone who stays between an hour and a half and two hours.

```svg alt="Steps of the charge with six yellow dots at the inputs of the photo. Between 90 and 119 minutes, a red band shows the wrong version, charging 11 instead of 8, with no yellow dot inside. An empty circle marks 119" legenda="The blue line is the old function, the dashed red one is the wrong version. No solid dot falls in the band, which is why the photo stays silent. The empty circle, at 119, is the missing input."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M46 24V196H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="244" y="97" width="64" height="99" fill="#fb8b8b" fill-opacity=".22"/><path d="M46 196H79" stroke="#6aaeff" stroke-width="4"/><path d="M81 156H176" stroke="#6aaeff" stroke-width="4"/><path d="M178 132H308" stroke="#6aaeff" stroke-width="4"/><path d="M310 108H314" stroke="#6aaeff" stroke-width="4"/><path d="M312 36H376" stroke="#6aaeff" stroke-width="4"/><path d="M244 108H310" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="7 4"/><circle cx="79" cy="196" r="6" fill="#facc15"/><circle cx="81" cy="156" r="6" fill="#facc15"/><circle cx="176" cy="156" r="6" fill="#facc15"/><circle cx="178" cy="132" r="6" fill="#facc15"/><circle cx="310" cy="108" r="6" fill="#facc15"/><circle cx="312" cy="36" r="6" fill="#facc15"/><circle cx="308" cy="132" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="322" y="138" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">119</text><text x="266" y="89" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">wrong band</text><text x="38" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="38" y="161" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="38" y="137" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><text x="38" y="113" font-size="15" fill="#a9b7c6" text-anchor="end">11</text><text x="38" y="41" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="79" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">15</text><text x="178" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="244" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">90</text><text x="310" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">120</text><circle cx="60" cy="240" r="6" fill="#facc15"/><text x="72" y="245" font-size="15" fill="#e6edf3" text-anchor="start">inputs in the photo</text><text x="384" y="245" font-size="15" fill="#a9b7c6" text-anchor="end">minutes</text></svg>
```

The case teaches two things. The first: in the previous part, this same photo noticed 21 of 21 mutants. Full marks in mutation mean that it notices *those* alterations. Whoever rewrites in another way errs in another way. The second: look for the limits in the **behaviour**, and not only in the text of the code. If the function is cheap, do as the program does and ask it for its own jumps.

Finding limits by measurement is an active line of research. Dobslaw, Feldt and Gomes de Oliveira Neto propose looking for pairs of inputs that are very close with outputs that are very far apart, and showing them to the tester. On four programs, a broad search with a fast measure already found useful candidates [@dobslaw2023, p. 1-2]. They also summarise an old dispute: an early study favoured random draws, and later works, among them Reid's on a real project, saw limits find more defects [@dobslaw2023, p. 3]. The mutant program shows how both sides can be right. Everything depends on whether defects live at a point or in a wide region.

## Choosing what to observe
The `return` is the visible part of behaviour. A function that charges a card does things that matter more than the value it returns. The photographer below keeps three kinds of observation: what came out, the error that was raised and the calls made to the outside, in order.

```python rodar
def take_payment(card, amount, send, notify):
    if amount <= 0:
        raise ValueError("invalid amount")
    if send(card, amount):
        notify("paid")
        return True
    notify("declined")
    return False


def photograph(function, cases):
    photo = {}
    for name, (card, amount, answer) in cases.items():
        calls = []

        def send(c, v):
            calls.append(("send", c, v))
            return answer

        def notify(text):
            calls.append(("notify", text))

        try:
            outcome = ("returned", function(card, amount, send, notify))
        except Exception as error:
            outcome = ("failed", type(error).__name__, str(error))
        photo[name] = [outcome, *calls]
    return photo


cases = {"accepted": ("A1", 50, True), "declined": ("A1", 50, False), "zero": ("A1", 0, True)}
for name, seen in photograph(take_payment, cases).items():
    print(name, seen)
```

Without the list of calls, a version that announces "paid" before charging would give the same photo. With it, the swapped order shows. The price is rigidity: the more you observe, the more harmless changes knock the test over. Observe what someone outside would notice. The order between charging and notifying, yes. The order between two reads of the same data, in general, no.

## When the answer depends on what came before
So far, each input was an isolated call. A lot of code keeps state: a balance, a basket, a counter. For that code, the input in the definition is not a call but a **sequence** of calls. The example is a turnstile. In the old program, each top-up adds 2 journeys. In the new version, someone replaced the addition with an assignment. The program compares every sequence, from short to long.

```python rodar
from itertools import product


class Old:
    def __init__(self):
        self.balance = 0

    def use(self, action):
        if action == "top up":
            self.balance += 2
        elif self.balance > 0:
            self.balance -= 1
            return "opens"
        return "ok" if action == "top up" else "refuses"


class New(Old):
    def use(self, action):
        if action == "top up":
            self.balance = 2
            return "ok"
        return super().use(action)


def first_difference(up_to):
    for length in range(1, up_to + 1):
        for steps in product(["top up", "pass"], repeat=length):
            a, b = Old(), New()
            if [a.use(s) for s in steps] != [b.use(s) for s in steps]:
                return length, steps
        print(f"sequences of {length}: equal")


print(first_difference(6))
```

All sequences of up to four steps give equal answers. The difference appears only at the fifth action: topping up twice and passing three times. Whoever photographs each operation "with balance" and "without balance" covers every line and sees nothing.

Can you know how long a sequence to look for? For a machine with a finite number of states, yes, and the argument is a pretty one. Run the two versions together and follow the *pair* of states. If the old version has $a$ states and the new one has $b$, there are at most $a \cdot b$ pairs. A shortest sequence that reveals the difference never repeats a pair, because the stretch between the two visits could be cut out, leaving a shorter sequence with the same ending. So, if a difference exists, it appears within $a \cdot b$ steps. The turnstile's balance has no ceiling, and so the theorem does not apply to it as it stands. Cap the balance at ten journeys and it holds again.

## What counts as equal
The third choice in the definition remains. With fractional numbers, demanding exact equality produces alarms over differences in the last digit, and the usual way out is a tolerance: accept if the distance is at most $\varepsilon$. It hides a trap.

::: lema Tolerance does not carry over
"Being at most $\varepsilon$ apart" is not transitive. If each of $n$ successive versions is at most $\varepsilon$ from the previous one, the last may be up to $n\varepsilon$ from the first.
:::

::: demonstracao
By the triangle inequality, the distance between the first and the last is at most the sum of the $n$ distances, that is, $n\varepsilon$. The bound is reached when all of them move in the same direction: take the answers $0, \varepsilon, 2\varepsilon, \dots, n\varepsilon$.
:::

```python rodar
def version(n):
    return lambda amount: round(amount * (1.10 + 0.004 * n), 4)


TOLERANCE = 0.5


def close(f, g, inputs):
    return all(abs(f(x) - g(x)) <= TOLERANCE for x in inputs)


photo = [10, 50, 100]
original = version(0)
for n in range(1, 5):
    previous, current = version(n - 1), version(n)
    print(
        f"version {n}: close to the previous? {close(previous, current, photo)}, "
        f"close to the original? {close(original, current, photo)}, "
        f"at 100 it gives {current(100):.2f}"
    )
```

Each version passes when compared with the previous one. The second already fails against the original, and the fourth charges 1.60 more on every 100. The consequence is a rule of process: always compare with the *original* photo, and not with last week's. With money, prefer to store whole pennies and demand equality. Tolerance is for physical measurements and calculations in which the last digit has no meaning, with the reason written beside the number.

## The place where the net is fastened
Feathers defines a *seam* as a place where you can alter the program's behaviour without editing in that place [@feathers2005]. In the lesson's challenge, the line that writes the time was left intact, and the swap happens in the call.

```svg alt="A box called receipt with a yellow socket on its side. A solid line joins the socket to a clock with hands, in production. Another, dashed, joins it to a clock stopped at 9 o'clock, in the test" legenda="The box is the same in both cases. What changes is what gets plugged into the yellow socket: the real clock or a stopped one."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="20" y="74" width="150" height="92" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="95" y="110" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">receipt</text><text x="95" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">does not change</text><circle cx="184" cy="120" r="13" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="170" y="58" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">seam</text><path d="M184 66V102" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><path d="M198 114C232 96 240 62 280 58" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M198 126C232 146 240 182 280 186" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><circle cx="318" cy="58" r="34" fill="#2a3139" stroke="#a9b7c6" stroke-width="2.5"/><path class="move" d="M318 58V36" stroke="#e6edf3" stroke-width="3" stroke-linecap="round"/><path d="M318 58H334" stroke="#e6edf3" stroke-width="3" stroke-linecap="round"/><circle cx="318" cy="180" r="34" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="318" y="186" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">09:00</text><text x="318" y="112" font-size="15" fill="#a9b7c6" text-anchor="middle">in production</text><text x="318" y="236" font-size="15" fill="#34d399" text-anchor="middle">in the test</text></svg>
```

In Python, three forms are common. Passing the dependency as a parameter is the most visible, and makes the signature longer. Replacing the name in the module during the test does not touch production code, but ties the test to the *place* where the name was imported. Inheriting and overriding the method that creates the dependency is useful when the class builds for itself the thing you want to swap, and it is the device the 2002 text shows in detail [@feathers2002, p. 7-8]. Prefer the first when you can edit safely, and use the others as scaffolding that will be taken down. Inverting the dependency for good is the subject of [aula:inverter].

An honest doubt remains: creating the seam already means touching code with no net. That is why it should be the smallest possible edit, of the kind where comparing the two versions on screen is convincing. And it pays to choose the place well. Feathers calls an **inflection point** a narrow interface through which every effect of the area to be changed must pass [@feathers2002, p. 3]. A net fastened there saves you ten seams. He notes an agreeable paradox: these points are more common in poorly structured code, which reuses little, and they vanish as you improve it [@feathers2002, p. 12].

Global state is the enemy of that choice. If the answer depends on a variable that another test altered, the photo records the order in which the tests ran [@feathers2002, p. 10]. Before photographing, list everything the function reads and does not receive.

# quebre
## A recent case, from start to finish
In December 2026, a Dutch team published the replacement of a Visual Basic 6 tool that sizes machines for quotations. There were no tests and no written requirements, and few people could still explain the rules. The team had the code and ten old reports. The ten became characterisation tests, and AI agents generated the new version under supervision [@dovdon2026, p. 6-7, 9]. Two accidents from the case are worth more than any advice.

**The photo in which two values coincided.** The old program received a requested temperature and printed, in the report, the temperature *reached*. The team classified that as a defect and made the new version print the requested one. The tests passed, because in all ten reports the two temperatures were equal. The customer noticed, and asked for the old behaviour back. The decision was written down, was not carried out, and slipped into the next release. Only after that did someone create a test in which the two values were different [@dovdon2026, p. 8].

**The rule deduced from few examples.** The capacities of the equipment were inferred from the values that appeared in the ten reports. One band came out undersized, and only nineteen cases kept back for the end, which nobody had used in development, revealed the mistake [@dovdon2026, p. 8].

Both lessons have a technical name. The first: an input separates two behaviours only if their answers *differ* on it. When you assemble the photo, look for inputs in which similar quantities have distinct values: ordered and delivered, gross and net, date of purchase and date of payment. The second: keep part of the examples back without looking. What was used to build cannot be used to check. The mutation analysis done at the end showed that more than 1,500 green tests still let both mistakes through [@dovdon2026, p. 8-9]. It is a single case, told by those who did it, and the team states that effort was not measured.

## When the photo lies
**The clock, the draw and the order.** A photo that changes without the code changing teaches the team to ignore the alarm. Shamshiri and colleagues generated tests automatically for 357 real defects in Java projects, and 15.2% of all the generated tests were flaky: they passed or failed depending on the environment [@shamshiri2015, p. 1]. The remedy is to fix whatever varies at the seam. If that is not possible, normalise before comparing: sort the list, replace the identifier with a label. Each normalisation is a piece of behaviour you have declared irrelevant. Write that down in the test.

**The photo that is too large.** A file of two thousand lines notices everything and explains nothing. When it fails, the person sees thirty differences and accepts them all.

**The photo updated without reading.** *Snapshot* tools rewrite the reference with one command. It is convenient and dangerous. If the new version rewrites the photo in the same delivery that changes the code, the comparison ceases to exist. The rule that works is a social one: a change of photo is a change of behaviour, and needs someone to say "yes, that is it".

## The green tick beside the wrong number
A photo can record an error on purpose and still trouble, with good reason, whoever answers for the result. The scene is composite and fictional, and the numbers are made up.

A soil analysis laboratory is going to rewrite the calculation that recommends lime. Ademir prepares the photo with 48 old samples. In four of them, all with more than 60% clay, the program recommends 1.5 tonnes per hectare. The laboratory's manual asks for 3. Ademir does what this lesson teaches: he records 1.5 as the expected value and moves on.

Ivone, the agronomist, opens the review and sees four green ticks beside a number she knows to be wrong. She writes: "you are signing off the mistake". Ademir replies: "the test doesn't say it is right, it says it hasn't changed". They repeat the two sentences three times, shorter each time.

### What each one is protecting
Ivone signs the reports with her professional registration. If a farmer loses a harvest, hers is the name that comes up. To her, "expected" means "approved".

Ademir has seen a rewrite that fixed errors along the way. When the total changed, nobody could say whether it was a fix or a fresh mistake. He wants one change at a time, and he has a three-week deadline.

Socorro, who manages the laboratory, went to the records and counted 212 reports issued for soils like these in two years. She didn't say so in the review. She told the two of them in the corridor, afterwards.

### Leaving things as they are is a choice too
"It was like that before" sounds neutral. A meta-analysis by Yeung, Yay and Feldman, with 21 samples, found that harm by omission tends to be judged less harshly than the same harm by action. The average effect was 0.45, with an interval from 0.14 to 0.77, larger in judgements of blame than in decisions, and with some sign of publication bias [@yeung2022]. We read the abstract. These are judgements about described situations, and not software teams. The bridge is this lesson's, and it calls for vigilance: before the photo, nobody there knew about the error. After it, every new report with 1.5 goes out **with** knowledge.

| Path | Gains | Loses |
|---|---|---|
| Correct it inside the rewrite | the right number sooner | knowing which difference is a fix and which is a mistake |
| Record 1.5 and open a ticket | Ademir's deadline | three weeks of reports the team knows to be bad |
| Record 1.5 named as a known error, and take these soils out of the automatic calculation | one change at a time, with no new bad report | manual work for Ivone |

They choose the third. Nine of these reports arrive each week, and Ivone spends 15 minutes on each. Over three weeks that is 27 reports, or 6 hours and 45 minutes, taken from her time in the field. The test gets a new name: the four cases move to a separate group, "known error", with the date, the manual's value and the name of whoever decides. The green is still there, and no longer passes for approval.

In the second week, something turns up that neither of them expected. A note from 2017 explains the half: in very clayey soil, the dose was split over two years. The program worked out the **first** application, and a change of report template had wiped the sentence "repeat next year". The calculation had a reason. It was the document that lied. Had Ademir doubled the number on the first afternoon, the report would have started ordering 3 tonnes in one go, against the laboratory's practice.

The 212 reports remain. Ivone wants to tell everyone. Socorro fears losing clients, and tells them anyway. Two move to another laboratory. The photo didn't cause that loss. It made it impossible to go on without knowing.

::: exercicio Write what the test cannot say
Your photo recorded a result that looks wrong, and you are not the person who answers for the rule. Write the message to that person, in up to six sentences.
:::
::: solucao
One version: "Ivone, the photo of the calculation showed 1.5 tonnes for clay above 60%, and the manual asks for 3. I recorded 1.5 because I need to know whether the rewrite changes anything, and I marked it as a known error. That is not approval. There may be an old reason I haven't found; do you know of one? Until you decide, I suggest these reports leave the automatic route, and there are about nine a week. Who should decide about the ones already delivered?"

**Marking, from 0 to 5.** Shows both numbers and where each comes from (1). Separates "recorded" from "approved" (1). Admits that the odd value may have a reason (1). Says what happens to new cases until the decision comes (1). Asks about what has already been delivered, instead of hiding the subject (1). Lose a point for correcting it alone and saying so later.
:::

**One step up.** A principal asks for every expected value to say what it is: a checked rule, recorded behaviour, or a known error with an owner. A director looks at the corridor where Socorro spoke. In January she had asked for "no surprises until the end of the season". She wanted calm, and she taught the laboratory to give bad news in a low voice.

## What has been measured about *snapshots*
Fujita and colleagues studied 340 JavaScript repositories and heard from 60 professionals. In the 249 where coverage could be measured, ordinary tests had a median of 69.9%, *snapshot* tests 59.6%, and the two together 86.7% [@fujita2026, p. 9]. In the 51 where mutation could be measured, the two kinds noticed similar numbers of mutants, only *different* mutants: 9.5% by *snapshot* alone, 9.9% by ordinary tests alone, 12.4% by both [@fujita2026, p. 10]. Among the difficulties, 28.3% mentioned reviewing the results, 21.7% false alarms, and 16.7% how little it takes to ignore a problem and update the photo by mistake [@fujita2026, p. 18].

These are repositories with more than 500 stars, in one language, and only 5.2% of the people invited replied [@fujita2026, p. 2, 14]. The study supports using the photo *together with* tests of the rule. It does not support swapping one for the other.

## Does a mutant stand in for a defect?
A good part of this lesson's argument uses mutants, so it is fair to ask whether they represent real defects. A group from three universities checked this with 357 fixed defects in five Java programs and 230,000 mutants. Noticing mutants correlated with noticing real defects, even after accounting for coverage. For 73% of the defects there was a mutant tied to them [@just2014, p. 654-655].

The other 27% are more interesting. In 63 of the 357 defects, no known mutation operator would do, and in 37 of those the reason was the same: the algorithm was wrong, and the fix was to redo it [@just2014, p. 660]. It is the hole at 119 on another scale. Another kind that escapes is familiar to anyone who reorganises code: someone creates a function that handles the empty case and forgets one place that goes on using direct access [@just2014, p. 661]. Whoever rewrites errs in the structure, and swapping one sign does not imitate that.

## Generating the net with a tool
Feathers wrote in 2002 that he was eager to try automatic generation, since the aim is to record what exists [@feathers2002, p. 10]. Today there are data on this, and they call for caution. In Shamshiri's study, three generators together noticed 55.7% of the defects, but only 19.9% of the runs, taken one by one, noticed any, and no tool alone went past 40.6%. Of the defects that escaped, 63.3% were in code that the tests *executed* [@shamshiri2015, p. 1, 5]. What was missing was looking, not passing through.

Indy Silva's master's dissertation at UFCG, in Brazil, went straight to this lesson's use. She planted 120 faults in method extractions carried out on three Java systems and generated tests with two tools. One noticed 50.8% of the faults and the other 64.2%. Almost a third, 31.7%, escaped both [@silva2018, p. 24-28]. Among the obstacles were non-public methods and complex parameters, in other words, the ordinary code of any system [@silva2018, p. 31].

Liu and colleagues tested language models on changes to eight programs that read structured formats. In under two minutes, on average, the prototype did better than a specialised searcher at reproducing defects and slightly worse at finding them. Used as a starting point for the searcher, it beat it. Without knowing what the change was, it fell from 20 defects to 4 [@liu2025, p. 17]. The ground favoured the model: readable inputs, in well-known formats. Your internal commission rule is not on that list. The lesson that travels is the last one: tell the tool *what is going to change*.

::: limite What the net does not cover
The photo compares answers. It does not notice a new version that has become ten times slower, that uses more memory, that fails only with two simultaneous requests or that opens a security hole. If the change may affect any of these, measure it separately.
:::

# agora
## Exercises, from the first to a qualifying one
::: exercicio Counting before choosing
A function receives the day of the week, whether it is a bank holiday and one of four plans. How many inputs exist? Is it worth choosing limits?
:::

::: solucao
$7 \times 2 \times 4 = 56$. Photograph them all. Choosing would take more work and give less of a guarantee.
:::

::: exercicio Finding the jumps on paper
`postage(weight)` returns `4 + weight // 5 * 2` for whole weights from 0 to 20. How many jumps are there, and what is the smallest photo the theorem guarantees?
:::

::: solucao
`weight // 5` changes on going from 4 to 5, from 9 to 10, from 14 to 15 and from 19 to 20: four jumps. The photo is 4, 5, 9, 10, 14, 15, 19 and 20. Eight inputs, provided the new version has at most four jumps.
:::

::: exercicio Telling apart values that coincide
A receipt shows "amount". The code uses `paid`, and someone wants to replace it with `charged`. In every example in the photo the two are equal. What is missing, and how do you look for other pairs like this?
:::

::: solucao
What is missing is an example with `paid` different from `charged`: a part payment, change given or a discount at the till. To find other pairs, list the variables of the same type that the function uses and, for every two, ask whether some example tells them apart. This can be automated: swap one for the other in the code and run the photo. If nothing fails, the pair is not separated. It is a mutant that common tools do not usually generate.
:::

::: exercicio What silence guarantees
You compared the two versions on 12,000 real requests and saw no difference. The system receives 400,000 requests a month. How many may come out different, in the worst case compatible with 95% confidence?
:::

::: solucao
$3 / 12000 = 0.025\%$, and $400000 \times 0.00025 = 100$ requests a month. If each one is a penny of rounding, perhaps you accept it. If it is a double charge, you do not. The figure holds only if the 12,000 represent the whole month.
:::

::: exercicio Photographing the mistake
The photo shows that `discount(-10)` returns 3. Nobody thinks this makes sense. Write down what you do, in order.
:::

::: solucao
Keep the 3 in the photo, with a comment: "observed behaviour, in doubt". Look for whoever calls with a negative value, in the code and in the records. If nobody does, agree with the product owner that a negative value becomes an error. Make the change in another delivery, with a test that describes the new rule, and remove the line from the photo in that same delivery. If someone does, find out what they do with the 3 before you take it away from them.
:::

::: exercicio Qualifying
The theorem of the jumps assumes that $g$ has at most $k$ jumps. Show that the hypothesis is necessary. Then, without it, say how many inputs are needed to guarantee $g = f$ when all you know is that each constant stretch of $g$ has length at least $L$.
:::

::: solucao
**Necessity.** Take $f$ with one jump at 10, on the domain from 0 to 100. The photo is $\{10, 11\}$. Let $g$ equal $f$, except at 50, with another value. It has three jumps, passes the photo and differs from $f$.

**With long stretches.** Call a stretch a maximal piece on which the function does not change. Photograph the $2k$ neighbours of the jumps of $f$ and, inside each stretch of $f$, also every $L$-th input counting from its start. Suppose $g(z) \ne f(z)$ for some $z$, and let $T$ be the stretch of $g$ that contains $z$, with at least $L$ consecutive inputs.

If $T$ fits entirely within a stretch of $f$, it contains an input of the grid, because $L$ consecutive inputs always include one step of size $L$. At that input, $g$ equals $g(z)$ and $f$ equals $f(z)$: the photo flags it. If $T$ does not fit, it crosses a jump of $f$, and $g$ has the same value on both sides of that jump, where $f$ has different values: one of the neighbours flags it.

The total is at most $2k + (k + 1) + (N + 1)/L$ inputs. The price of not knowing the number of steps is the term $N/L$.
:::

## A one-month research plan
**Question.** In your team, which kind of net notices more real rewriting mistakes: limits, chance or real requests?
**Method.** Choose fifteen pure functions from the system. Ask colleagues, or a model, for new versions of each, without showing the tests. Assemble three photos per function, with the same number of inputs.
**Data.** Use exhaustive comparison, or millions of random inputs, to find out which versions are really wrong. Count how many each photo noticed.
**Threats.** Pure functions are the ones that give the least trouble. Whoever chooses the limits must not have seen the new versions.
**What would change the conclusion.** If the mistakes cluster in wide regions, chance will be enough, and careful choosing will have been a waste.

# lembrar
## Today's debate
**The net before anything else, or not always?** The popular version of the advice is absolute: never touch code without tests. The 2002 version is finer. For systems in use, the covering has to be careful, because there are people who depend on what exists. For a system that has never been released, Feathers accepts reorganising with some freedom, since nobody knows whether that code is correct and the defects introduced may be few next to those that will be discovered [@feathers2002, p. 2]. The difference between the two cases is the existence of someone who would notice.

**Keep the photos for ever?** One position says they are scaffolding: once the rule is understood, replace the photo with tests that say why. Another says that removing them throws away cheap protection. Feathers himself warns of a risk in keeping them: over time, people come to believe that they test things they do not [@feathers2002, p. 11]. The data on *snapshots* pull the other way, because these notice mutants that ordinary tests let through [@fujita2026, p. 10]. A criterion that respects both: keep the photo that still reports something clearly, and delete the one nobody can read.

**Do language models write the net?** They read the old code and produce tests in seconds. The risk lies in where the expected value comes from. If the model *deduces* the value by reading the code, the photo is a guess. If the test *runs* the old code and saves what came out, it is a record. Insist on the second form. In the case of the Visual Basic tool, the rule was that no model graded its own work and no test was weakened to get a pass [@dovdon2026, p. 5].

## Open problems
::: aberto Measuring the net against rewriting mistakes
Mutation alters a sign. Whoever rewrites alters the structure, and the 63 defects beyond the reach of mutants already pointed in that direction [@just2014, p. 660]. **Question:** do versions written by models serve as more realistic mutants? **Method:** compare, on the same test suite, the score against common mutants, against model rewrites and against historical defects. **Threat:** the model may have seen the project during training. **What would change the conclusion:** the three scores ranking the nets in the same way.
:::

::: aberto When to trust generated tests
Zhao and colleagues ask for evaluations that measure what matters, the discovery of defects in the code under test, and recall that their result comes from Java and from a single kind of instruction to the model [@zhao2026, p. 19-20]. **Question:** do the factors Silva identified for method extraction, such as visibility and complex parameters [@silva2018, p. 31], also get in the way of generators based on language models? **Data:** pairs of versions, before and after, with a known defect. **Threat:** defects planted by researchers look like one another.
:::

::: aberto Fewer false alarms without losing the net
People who use *snapshots* complain about reviewing and about false alarms [@fujita2026, p. 18]. **Question:** does showing only what changed *in meaning*, ignoring formatting and irrelevant order, raise the reviewer's attention? **Method:** draw lots for the form of presentation and plant real differences. **Data:** the proportion of real differences accepted by mistake. **Threat:** knowing it is an experiment makes everyone more attentive.
:::

## What to take to the next inherited code
Before you write the first test, answer four questions aloud. *What would someone outside notice if it changed?* That settles what to observe. *Where does the answer jump?* That settles the inputs. *Which values coincide in my examples by chance?* That finds the holes. *Who can say that a difference is welcome?* That settles what to do when the net sounds the alarm. The next lesson, [aula:passos], uses the finished net to change the shape without fear.
