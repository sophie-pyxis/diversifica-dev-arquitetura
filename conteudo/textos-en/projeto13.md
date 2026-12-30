# ideia
## Reworking without changing is a claim you can test
The sentence "I reworked it and changed nothing" has a hidden part: nothing *for whom*. The response time changed. The database file changed. The text of the internal error may have changed too. The project in this lesson promises something narrower, and that promise is worth writing down before the first new line.

::: definicao Observable equivalence
Let $O$ be the set of operations a client can request and $V$ the set of what it can see in reply. Two implementations $A$ and $B$ are **equivalent for** $(O, V)$ when, starting from corresponding initial states, every finite sequence of operations from $O$ produces in $A$ and in $B$ the same replies in $V$, in the same order.
:::

The definition has three dials, and each one changes the work.

- **Who the client is.** For the rule `mark_absence`, the client is the route. For the route, it is the dashboard. Two adapters can be equal for the rule and different for whoever reads the database from outside, through an old report nobody remembered to list.
- **What it sees.** The 404 status is in. The text of the Python exception is not. Time is in if somebody is waiting for it.
- **Sequences, not isolated calls.** A register that answers each isolated request correctly can get the third one wrong because of the first. The "Watch it run" part finds such a case.

Whatever is left out of $V$ is free to change. Writing that list is half of the safety net; the other half is the subject of [aula:seguranca].

## Five people around a change nobody is supposed to notice
Jatobá School is the one from [aula:projeto7], a year later. It is fictional, like the people, and the numbers are made up. It is February, and the database will be replaced in July. You are the technical reference for four systems and manage nobody.

| Who | What they do | What they want | What they fear |
|---|---|---|---|
| **Marina** | wrote the API and looks after it, 20 hours a week | a new database that does not wake her up | hearing that her work was the problem |
| **Cauê** | arrived five months ago, to share the API with her | to change things without asking permission | breaking the register in front of everyone |
| **Joana** | maintains the dashboard, in another team | nothing changing without notice | a repeat of the empty dashboard people still mention |
| **Otávio** | runs the school | to know what the money was spent on | paying for something he cannot show |
| **Selma** | coordinates the school office | the right register at 7:00 | ringing a family with false news |

Your plan goes to the team's channel under the title "Rework the class API". Marina answers in one line: "I didn't know it was that bad".

The title speaks of the code, and the code has an author. Go back to the definition: the change is invisible **to** the dashboard. For Marina, the file she knows by heart, even in the dark, disappears. You change two things that day. The title becomes "Prepare the API for the new database", which is the true reason. And the first conversation moves out of the channel: "what has this route learned over these two years that isn't written down anywhere?". She brings six answers. One of them, writing the total and the receipt together, comes back in "Break it on purpose" as the fault nobody can see.

## Three kinds of work share one word
Teams say "rework" for things with very different risks.

| Work | What stays the same | What is new | Evidence it calls for |
|---|---|---|---|
| Refactoring | behaviour and technology | the shape of the code | the tests that already exist, at every step |
| Swapping an adapter | what the port promises | the technology behind it | the same contract against both |
| Rewriting | what the business needs, if anyone can list it | almost everything | comparison with the old system in real use |

The confusion has been measured. In a survey of 328 professionals at Microsoft, 46% defined refactoring without mentioning that behaviour should be preserved, and 78% described it as a change that improves some quality, such as readability or performance [@kim2012, p. 3]. One participant sums up the practice: on paper the behaviour does not change, and in real life refactoring arrives together with a new feature or a fix. When somebody on your team says "it is only refactoring", the useful question is which row of the table describes the plan.

This project does the first two, in order. First it moves the rule out of the route, swapping nothing. Then it writes the second adapter. Whoever does both at once loses the ability to say which of them caused the difference.

## Where the test that runs against both comes from
Back in 2005, Alistair Cockburn was already writing that an application should be developed and tested away from its real databases and devices, with a fake in-memory database standing in for the real one [@cockburn2005]. The design was ready. One question was missing: who guarantees that the fake behaves like the real thing? Three answers appeared, and they are not the same.

| Author | Who is compared | When it runs | If it fails |
|---|---|---|---|
| Fowler, 2011 | the double and an external service | at the pace of the service's changes, for example once a day | it becomes a task and a conversation with the supplier, without blocking the release |
| Trenk and Bly, in the Google book | the fake and the real implementation from the same team | with the rest of the team's tests | the fake is wrong and must be fixed |
| Bornholt and colleagues, at Amazon | a reference model and the storage system | tens of millions of random sequences before each deployment | either the model or the system is wrong, and someone has to decide |

Fowler deals with the case where you have no authority over the other side, and that is why the failure cannot stop your release [@fowler2011]. In Google's software engineering book, the fake needs tests of its own, written against the public interface and run on both implementations, because without them its behaviour drifts over time [@trenk2020]. The team behind ShardStore, part of Amazon S3, turned the hierarchy upside down: the small in-memory model is the *specification*, and it is the real system that has to conform to it [@bornholt2021, p. 2 and 6].

This project is closer to the last two: both adapters are yours. A failure stops the release.

## The reference model is your in-memory adapter
The Amazon case deserves a pause, because it is this lesson's design in a system of more than 40 thousand lines [@bornholt2021, p. 4]. The real index is a tree on disk, with concurrent writes and recovery after a crash. The reference model of the same index is a dictionary. The models add up to about 1% of the size of the implementation and serve twice: as a specification, in the comparison, and as a double, in the unit tests of the other parts [@bornholt2021, p. 2].

The second use keeps the first alive. Anyone who adds a feature has to update the dictionary for their own tests to pass, and so the specification does not grow old in a drawer [@bornholt2021, p. 5]. The authors count 16 issues stopped before production, some of them in concurrency and recovery, which ordinary tests were missing [@bornholt2021, p. 1]. The number comes from the team itself, with no comparison group. What it allows us to say is that the method found real bugs, not how many another method would have found.

The lesson's `MemoryRegister` has the same role. Treat it as the official text of the agreement, not as a toy that makes the test fast.

# imagine
The theatre company is right on the central point: there is one script, there are many stages, and the short rehearsal is the same on all of them. It is also right to rehearse on the poor stage and on the rich one, not only on the new one.

It misleads when it suggests that the rehearsal covers the play. The short rehearsal runs through the scenes somebody chose. If nobody thought of the scene where the lights fail, both stages pass, and the difference shows on opening night. The "Predict" part shows how many scenes were left out of this lesson's contract.

And it hides the wrong script. If the play has a mistaken line, it comes out mistaken on every stage, and the rehearsal applauds. Two adapters that agree prove agreement. Correctness needs another source: the school's rule, a person, a document.

# preveja
## Three tests visit every line and leave three faults alive
The challenge's contract has three tests and runs every line of the rule and of the SQLite adapter. It looks complete. One way to check is to damage the code on purpose, one piece at a time, and see whether any test complains. Each damaged version is called a **mutant**. If a test fails, the mutant has been killed. If they all pass, it survived, and you have found a change your contract does not notice.

Before you run it, place your bet: of the eight faults in the `MUTANTS` list, how many do the three tests catch?

```python rodar
import sqlite3

RULE = """
def mark_absence(name, key, register):
    receipt = register.receipt(key)
    if receipt is not None:
        return receipt
    total = register.absences(name) + 1
    register.save(name, total, key)
    return total
"""

ADAPTER = """
class Register:
    def __init__(self, absences):
        self.database = sqlite3.connect(":memory:")
        self.database.execute("CREATE TABLE student (name, absences)")
        self.database.execute("CREATE TABLE receipt (key, total)")
        self.database.executemany("INSERT INTO student VALUES (?, ?)", absences.items())
    def receipt(self, key):
        row = self.database.execute("SELECT total FROM receipt WHERE key = ?", (key,)).fetchone()
        return row[0] if row else None
    def absences(self, name):
        row = self.database.execute("SELECT absences FROM student WHERE name = ?", (name,)).fetchone()
        if row is None:
            raise LookupError(name)
        return row[0]
    def save(self, name, total, key):
        with self.database:
            self.database.execute("UPDATE student SET absences = ? WHERE name = ?", (total, name))
            self.database.execute("INSERT INTO receipt VALUES (?, ?)", (key, total))
"""

MUTANTS = {
    "rule: adds 2": ("absences(name) + 1", "absences(name) + 2"),
    "rule: ignores the receipt": ("is not None", "is None"),
    "rule: receipt 0 counts as empty": ("receipt is not None", "receipt"),
    "database: wrong total in receipt": ("(key, total))", "(key, total + 1))"),
    "database: receipt not stored": ("INSERT INTO receipt VALUES (?, ?)", "SELECT ?, ?"),
    "database: updates every student": (
        "SET absences = ? WHERE name = ?",
        "SET absences = ? WHERE ? != ''",
    ),
    "database: no transaction": ("with self.database:", "if True:"),
    "database: unknown becomes zero": ("raise LookupError(name)", "return 0"),
}


def repeated_counts_once(mark, d):
    return mark("Davi", "b-1", d) == mark("Davi", "b-1", d) == 5


def new_key_adds(mark, d):
    mark("Davi", "b-1", d)
    return mark("Davi", "b-2", d) == 6


def unknown_is_refused(mark, d):
    try:
        mark("Zoe", "b-1", d)
    except LookupError:
        return d.receipt("b-1") is None
    return False


def other_student_unchanged(mark, d):
    mark("Davi", "b-1", d)
    return d.absences("Lia") == 2


def passes(code, contract):
    world = {"sqlite3": sqlite3}
    exec(code, world)
    try:
        return all(
            t(world["mark_absence"], world["Register"]({"Davi": 4, "Lia": 2})) for t in contract
        )
    except Exception:
        return False


def survivors(contract):
    code = RULE + ADAPTER
    assert passes(code, contract)
    assert all(old in code for old, _ in MUTANTS.values())
    return [n for n, (old, new) in MUTANTS.items() if passes(code.replace(old, new), contract)]


three = [repeated_counts_once, new_key_adds, unknown_is_refused]
for contract in [three, three + [other_student_unchanged]]:
    alive = survivors(contract)
    print(len(contract), "tests kill", len(MUTANTS) - len(alive), "of", len(MUTANTS))
    for name in alive:
        print("   alive:", name)
```

Three escape. Look at the middle one: an adapter that writes the new total on **every student** passes the contract published in this lesson's challenge. The reason is that the class in the test has a single student. A fourth test, with Lia next to Davi, solves it. Nobody would find this by looking at the percentage of lines covered, which was already 100%.

The other two survivors teach different things.

- **"receipt 0 counts as empty"** would only matter if a receipt worth zero existed. Since the rule always stores the total after adding 1 to a number that is not negative, that receipt is never born. Through the port, the mutant is *equivalent* to the original, and no test in the contract can kill it. Writing a test that stores a zero receipt by hand would kill the mutant and demand something the system does not promise.
- **"no transaction"** is a real fault, invisible while nothing crashes. The "Break it on purpose" part brings the machine down halfway.

## What is known about mutants and real faults
The technique rests on an old hypothesis: tests that notice small faults also notice large ones. It has been measured.

A 2014 study took 357 real faults, already fixed, from five Java programs with 321 thousand lines in total. For 73% of them, the test that revealed the real fault also killed mutants the other tests left alive [@just2014, p. 2]. The relation held after allowing for line coverage. The remaining 27% split up: 10% would call for better mutation operators, and 17% do not resemble any mutant, almost always because the fix changed the algorithm or deleted code [@just2014, p. 8].

Seven years later, at Google, Petrović and colleagues repeated the question with 1,502 high-priority bugs. In 1,043 of them, 70%, the change that introduced the bug would have shown a surviving mutant linked to it. All those changes were already covered by tests [@petrovic2021, p. 8]. Two very different contexts, open-source Java and a company with four main languages, arrived at neighbouring numbers.

::: debate Is the number of killed mutants a grade?
On the *link* between mutants and faults there is reasonable agreement. On using the percentage of killed mutants as a grade, there is none. Some studies found a strong correlation with faults found; others saw the correlation almost vanish when comparing test sets of the same size. Chen and colleagues, in a team that included authors of studies that seemed to contradict each other, re-examined the quarrel with 2,311 real faults and traced the conflict to the design of the experiments: the size of the set is not an external factor to control for, nor something to be held fixed by force [@chen2020, p. 1-2]. In their comparison, the best order was to cover the lines first and then chase the surviving mutants [@chen2020, p. 9].
For your project, the consequence is practical. Read a surviving mutant as a question about one line. Do not promise "80% of mutants killed" to anyone.
:::

## Why listing every mutant tires more than it helps
In a small file, eight hand-picked mutants are readable. A tool generates hundreds. At Google, people judged 85% of the first mutants they were shown to be useless, for example the ones that changed the initial capacity of a list [@petrovic2021b, p. 2]. Killing them would take tests that repeat the implementation, the same ones that break at the next refactoring.

The team reversed the proportion: after six years of feedback from more than 20 thousand people, 89% of the mutants shown were useful [@petrovic2021b, p. 3]. The rules fit any project: mutate only the lines the change touched, at most one mutant per line, and skip code nobody would write a test for, such as log messages. One mutant per line loses little, since on more than 90% of lines either all the mutants died or all survived [@petrovic2021, p. 10].

For a port with three operations, start with the questions that produced this lesson's list: what if the save reaches more rows than it should? What if it reaches none? What if half of it happens? What if the error becomes a value?

## "If nothing changes, nobody will mind"
This guess shows up in no test, and it fails with three people in the same week.

**Joana** asks for the date of the swap. You answer "nothing changes for you", and she hears the sentence that came before the empty dashboard. What reassures her is the list $V$, with the replies the dashboard reads, and the invitation to add a line. She adds two.

**Marina** is quick to accept the contract test and the second adapter. She digs in when it is time to take the SQL out of the route: "that works". Markus Baer and Graham Brown observed something like it in experiments with ideas. People who felt an idea was theirs welcomed whatever extended it and resisted whatever took a piece away [@baer2012]. We saw the university's note, and not the article; the subject returns in [aula:versaodesign]. The observation has an honest use: say early **what is going to come out**, so that she can argue it with you, instead of discovering it in review. And listen, because resistance carries information. Marina points out that the in-memory adapter will be a second thing to look after in 20 hours a week. Together you cut from it everything the contract does not ask for.

**Otávio** does the sums. That is 72 hours, six weeks of Marina at 12 hours each. "And what will I see that's different at the end?" Nothing. That is the project's promise.

Nelson Repenning and John Sterman studied why improvements that work get abandoned. Whoever puts out a fire is seen. Whoever prevented the fire has nothing to show, and the organisation goes on promoting the first kind [@repenning2001, p. 81]. These are cases from factories and product development, and the argument comes from interviews and a model. Otávio's scene fits it without forcing.

The answer that serves him takes a few sentences: "In July the database will be replaced. If we swapped it as things are, four routes would be open at the same time, in report-card week. With the preparation, it is one setting, with a way back in minutes". He accepts, on one condition: being able to stop after each release. Notices in other languages, which eleven families asked for, are put off until August. Otávio rings them. It was his choice.

# rodar
## The shortest sequence that tells two registers apart
Hand-picked examples inherit the blind spots of whoever picked them. The opposite route is to go through **every** short sequence of requests, from the shortest up, and compare the replies. The first difference found is already the shortest possible.

The `Lazy` register has a plausible fault: to save space, it keeps only the last receipt.

```python rodar
from itertools import product


class Unknown(Exception):
    pass


class Memory:
    def __init__(self):
        self.total, self.receipts = {"Davi": 4}, {}

    def receipt(self, key):
        return self.receipts.get(key)

    def absences(self, name):
        if name not in self.total:
            raise Unknown
        return self.total[name]

    def save(self, name, total, key):
        self.total[name], self.receipts[key] = total, total


class Lazy(Memory):
    """Keeps the last receipt and forgets the earlier ones."""

    def save(self, name, total, key):
        self.total[name], self.receipts = total, {key: total}


def mark_absence(name, key, register):
    receipt = register.receipt(key)
    if receipt is not None:
        return receipt
    total = register.absences(name) + 1
    register.save(name, total, key)
    return total


def answers(Adapter, requests):
    register, output = Adapter(), []
    for name, key in requests:
        try:
            output.append(mark_absence(name, key, register))
        except Unknown:
            output.append("unknown")
    return output


def search(limit):
    requests = list(product(["Davi", "Zoe"], ["b-1", "b-2"]))
    for length in range(1, limit + 1):
        for seen, seq in enumerate(product(requests, repeat=length), 1):
            if answers(Memory, seq) != answers(Lazy, seq):
                return seq, answers(Memory, seq), answers(Lazy, seq)
        print(f"length {length}: {seen} sequences, no difference")


seq, right, wrong = search(5)
print("smallest difference:", *[f"{name}/{key}" for name, key in seq])
print("memory:", right)
print("lazy:  ", wrong)
```

A request repeated straight away works. It is the case everybody tests, including the first test of this lesson's contract. The fault needs three steps: mark, mark another, repeat the first. Davi's family would have lost a day to a slow network.

The price of the full search grows quickly. With $k$ possible requests there are $k^n$ sequences of length $n$. Here $k = 4$, and length 3 costs 64. With 10 possible requests and length 8 it would be 100 million. That is why property-based testing tools *draw* long sequences at random and, when one fails, cut pieces off it until a small case remains. The ShardStore team uses this scheme, with the draw tilted towards what matters, such as asking for keys that have already been stored [@bornholt2021, p. 6-7].

The draw has a blind spot too, and the same account describes one. A bug on the path where the cache misses got through because the tests configured a huge cache, which never missed. Human review found it. Once the cache was made smaller, the automatic test began to find it as well [@bornholt2021, p. 11]. The lesson for your contract is to use small limits in the test: a class of two students, a cache with one slot, a page of one item.

## Ten million equal comparisons still leave a doubt, and the doubt has a size
In 2015, GitHub replaced the code that joins two branches when somebody presses the merge button. It is this lesson's adapter swap, at scale: the old implementation called a Git script; the new one used a library, `libgit2`. Both were given the same signature. In production, a fraction of requests ran both, always returned the old answer and recorded the differences [@marti2015]. The pattern has a lesson of its own, [aula:sombra]. Here the arithmetic is what matters.

At the end, 24 hours with 100% of requests, without one difference, and tens of millions of merges checked [@marti2015]. What does the silence prove?

::: teorema Ceiling for a failure never seen
If each comparison fails independently with probability $p$ and $n$ comparisons came out equal, then, with 95% confidence, $p \le 1 - 0.05^{1/n}$, a value close to $3/n$ when $n$ is large.
:::

::: demonstracao
The chance of seeing no failure in $n$ comparisons is $(1-p)^n$. The values of $p$ that would make this silence rare, with less than a 5% chance, are those satisfying $(1-p)^n < 0.05$, that is, $p > 1 - 0.05^{1/n}$. They are rejected; the ceiling remains. For the approximation, $0.05^{1/n} = e^{\ln(0.05)/n} \approx 1 + \ln(0.05)/n$, and $-\ln(0.05) \approx 2.996$.
:::

```python rodar
import math


def ceiling(observations, confidence=0.95):
    return 1 - (1 - confidence) ** (1 / observations)


for n in [100, 10_000, 10_000_000]:
    p = ceiling(n)
    print(f"{n:>10,} equal comparisons: the rate may be as high as 1 in {1 / p:>9,.0f}")


def chance_of_seeing(rate, observations):
    return 1 - (1 - rate) ** observations


print(f"a 1 in 1 million case, 1% of 5 million requests: {chance_of_seeing(1e-6, 50_000):.0%}")
print(f"the same case, with every request: {chance_of_seeing(1e-6, 5_000_000):.0%}")
```

Ten million equal results still allow one error every 3.3 million operations. For a service with millions of merges a day, that is not zero. And the sum assumes independence: ten million similar requests are worth far less than they seem.

The last two lines explain why the sample grows step by step. With 1% of requests, a one-in-a-million case almost never shows up in 5 million. With all of them, it almost always does. It was with the sample growing that GitHub found a file with exactly 768 conflicts. The old script returned the count as its exit code, the terminal keeps only the remainder of the division by 256, and 768 became 0, meaning "no conflicts" [@marti2015]. The bug lived in the **old** code.

## Swapping the adapter raises the number of dependencies
Anyone who measures the project before and after may get an unpleasant surprise. Here are four routes that used to talk to the database, and the same system after the work.

```python rodar
def reached(arrows, changed):
    """Who may need to change when `changed` changes, following dependencies backwards."""
    found, queue = set(), [changed]
    while queue:
        target = queue.pop()
        fresh = {who for who, uses in arrows if uses == target} - found
        found |= fresh
        queue += fresh
    return found


routes = ["mark", "query", "correct", "report"]
before = [(route, "database") for route in routes]
after = [(route, "core") for route in routes]
after += [("sqlite_register", "core"), ("memory_register", "core"), ("sqlite_register", "database")]
after += [("start", part) for part in ["sqlite_register", *routes]]

for name, arrows in {"before": before, "after": after}.items():
    print(
        name,
        "| dependencies:",
        len(arrows),
        "| if the database changes:",
        len(reached(arrows, "database")),
        "| if the core changes:",
        len(reached(arrows, "core")),
    )
```

Counting arrows, the project got worse: there were 4, now there are 12. Counting who can be reached by a change of database, it improved from 4 to 2, and those 2 are the adapter and the assembly point. A new cost appeared: a change in the core reaches everything. The design did not remove the risk. It moved it from the place that will change next term to the place that ought to change little.

The choice of measure decides the conclusion, and it has to be made before the work. For this decision, the measure is "how many files does the change of database touch". The theory of reach measures is in [aula:coesao]. What matters to the project is not changing rulers after seeing the result.

## Before and after lies when you pick the worst module
Suppose the team picks the modules with the most defects this year, reworks them all, and next year the defects fall. Did the refactoring work?

Part of the fall would come anyway. A module gets on the list of the worst by being bad **and** by having had an unlucky year. The badness stays; the bad luck does not repeat. The phenomenon is called **regression to the mean**. The statistician Martin Bland gives an example from medicine: in an Australian trial with people chosen for having high blood pressure, the group that took a placebo fell from 100.4 to 93.9 mm Hg [@bland]. The program invents 200 modules, sets aside the 40 worst and reworks half of them, chosen by lot. The other half stays in the queue.

```python rodar
import random


def experiment(effect, rng, modules=200, worst=20):
    severity = [rng.gammavariate(4, 2) for _ in range(modules)]

    def year(factor):
        return [
            sum(rng.random() < g * factor[i] / 100 for _ in range(100))
            for i, g in enumerate(severity)
        ]

    before = year([1] * modules)
    order = sorted(range(modules), key=lambda i: -before[i])[: worst * 2]
    rng.shuffle(order)
    reworked, waiting = order[:worst], order[worst:]
    after = year([1 - effect if i in reworked else 1 for i in range(modules)])
    fall = lambda group: 1 - sum(after[i] for i in group) / sum(before[i] for i in group)
    return fall(reworked), fall(waiting)


def mean(effect, runs=300):
    rng = random.Random(13)
    pairs = [experiment(effect, rng) for _ in range(runs)]
    return [sum(column) / runs for column in zip(*pairs)]


for effect in [0, 0.3]:
    reworked, waiting = mean(effect)
    print(
        f"real effect {effect:.0%}: reworked ones fall {reworked:.0%}, "
        f"those left in the queue fall {waiting:.0%}"
    )
```

```svg alt="Four bars. With no real effect, reworked modules and the queue each fall by 15%. With a real effect of 30%, reworked modules fall by 41% and the queue falls by 15%" legenda="Always compare the blue bar with the yellow one beside it. On the left they tie: the fall came from the luck of the selection. On the right, the gap between them is what the work earned."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="60" y="149.0" width="54" height="51.0" fill="#6aaeff" fill-opacity=".85"/><text x="87" y="141.0" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">15%</text><rect x="126" y="149.0" width="54" height="51.0" fill="#facc15" fill-opacity=".85"/><text x="153" y="141.0" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">15%</text><text x="120" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">no real effect</text><rect x="230" y="60.6" width="54" height="139.4" fill="#6aaeff" fill-opacity=".85"/><text x="257" y="52.6" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">41%</text><rect x="296" y="149.0" width="54" height="51.0" fill="#facc15" fill-opacity=".85"/><text x="323" y="141.0" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">15%</text><text x="290" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">real effect of 30%</text><path d="M46 30V200H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="60" y="28" width="12" height="12" fill="#6aaeff"/><text x="78" y="39" font-size="15" fill="#e6edf3" text-anchor="start">reworked modules</text><rect x="60" y="50" width="12" height="12" fill="#facc15"/><text x="78" y="61" font-size="15" fill="#e6edf3" text-anchor="start">modules in the queue</text><text x="217" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">fall in defects the following year</text></svg>
```

With zero effect, the reworked modules improve by 15%. So do the ones nobody touched. Only the comparison with the queue shows how much of the gain belongs to the work. In the data with a real effect of 30%, whoever looks only at before and after announces 41%.

Microsoft's study of Windows 7 took a precaution of this kind: it compared the most refactored binaries with the most modified ones, and not only with their own past. The refactored ones cut their post-release defects by 12.2% more than the others [@kim2012, p. 2]. Even so, the authors write that this is a correlation, with factors they did not control, such as the experience of whoever made the changes [@kim2012, p. 9].

In your project, the queue is cheap: if six routes need the change, draw the order by lot and measure all of them from the start.

# linhas
## Why the route does not notice the swap
Lines 2, 5 and 6 of the rule are the three places where it talks to the register. If at those three points the two adapters answer the same, the rule has nowhere to notice the difference. The sentence convinces, but it hides a condition: "answer the same" has to hold after *any* history of saves. The way to prove that without going through every history is to look for a **relation** between the states of the two sides.

For the registers in this lesson, the relation $R$ is: the memory $m$ and the database $b$ are related when, for every name and every key, the `_absences` dictionary and the `student` table say the same, and so do the `_receipts` dictionary and the `receipt` table.

::: teorema The swap is invisible when the relation is preserved
Let $A$ and $B$ be two deterministic adapters of the same port and $R$ a relation between their states. Suppose that:
1. the initial states are in $R$;
2. if $(a, b) \in R$ and the same operation is requested of both, the replies are equal and the new states are in $R$.
Then any deterministic client that talks to the adapter only through the port receives the same replies, makes the same calls and produces the same result with $A$ and with $B$.
:::

::: demonstracao
By induction on the number $n$ of calls the client has made to the port. Claim: after $n$ calls, the client has received the same $n$ replies in both cases, and the adapters' states are in $R$.
For $n = 0$ there has been no reply, and condition 1 holds.
Suppose the claim for $n$. The client is deterministic and everything it has seen was equal, so either it finishes with the same result in both cases, or it makes the same next call. By condition 2, the reply is equal and the states stay in $R$. The claim holds for $n + 1$.
:::

The technique is classic in the theory of state-based systems. For finite deterministic machines, the existence of such a relation amounts to producing the same outputs for every sequence of inputs [@vaandrager2025, p. 25]. ShardStore uses the testable version: after each operation, it compares the replies *and* checks that the set of keys and values on the two sides still coincides [@bornholt2021, p. 5].

```svg alt="A square: memory and database linked by relation R; the save operation takes each to a new state, and the new states are also linked by R; in the centre, same answer" legenda="Read from left to right. If the square closes for every operation of the port, it closes for any sequence of them, and the client has no way of knowing who answered."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="18" y="48" width="148" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="92" y="78" font-size="16" fill="#e6edf3" text-anchor="middle">memory</text><rect x="18" y="168" width="148" height="50" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="92" y="198" font-size="16" fill="#e6edf3" text-anchor="middle">database</text><path d="M92 98V168" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="104" y="138" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">R</text><rect x="234" y="48" width="148" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="308" y="78" font-size="16" fill="#e6edf3" text-anchor="middle">new memory</text><rect x="234" y="168" width="148" height="50" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="308" y="198" font-size="16" fill="#e6edf3" text-anchor="middle">new database</text><path d="M308 98V168" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="320" y="138" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">R</text><path d="M166 73L222 73" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(222 73) rotate(0)"/><path d="M166 193L222 193" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(222 193) rotate(0)"/><text x="194" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">save</text><text x="194" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">save</text><text x="200" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">same</text><text x="200" y="148" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">answer</text><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Relation R survives every operation</text></svg>
```

The proof also says where to look for the fault, because each hypothesis can fail.

- **Initial states.** Data migration is condition 1. One record that did not arrive breaks the promise before the first request.
- **Same reply.** This is Zoe's case in the lesson: `None` on one side, an exception on the other. An exception is a reply.
- **New states in $R$.** The mutant that changes every student answers correctly at the time and violates the relation. The failure only shows when someone asks about Lia.
- **Talks only through the port.** A report that reads the table directly is not a client of this theorem.
- **Deterministic, one call at a time.** Two people marking an absence at the same moment are outside the proof. They are the business of [aula:corrida].

## Two small machines tell themselves apart early
If the states are finite, the proof can be replaced by a search that is guaranteed to end. And there is a limit to the size of the search.

::: teorema Bound on the shortest difference
Let $A$ and $B$ be deterministic machines with $n$ and $m$ states and the same inputs. If some sequence of inputs produces different outputs, then there is one with at most $n + m - 1$ inputs.
:::

::: demonstracao
Put the states of both into a single set of $N = n + m$ states. Write $s \sim_k t$ when no sequence of up to $k$ inputs distinguishes $s$ from $t$. The relation $\sim_0$ puts everyone in the same group, and each $\sim_{k+1}$ refines $\sim_k$: it can split groups, never join them.
If at some step nothing splits, that is, $\sim_{k+1}$ equals $\sim_k$, then nothing ever splits again. Indeed, $s \sim_{k+2} t$ means that every input gives the same output in both and leads to states related by $\sim_{k+1}$, which is $\sim_k$; and that is the definition of $s \sim_{k+1} t$.
While there is splitting, the number of groups grows by at least 1 per step. It starts at 1 and does not exceed $N$, so there are at most $N - 1$ steps with splitting. After $k = N - 1$ steps the relation is already the final one. Hence two states that some sequence distinguishes are distinguished by one of length up to $N - 1 = n + m - 1$. Apply this to the two initial states.
:::

The program walks through the pairs of reachable states, breadth first. The first three comparisons are queues with limited places. The last two compare a correct service with another that fails on the fifth or on the fiftieth request.

```python rodar
from collections import deque


def shortest_difference(a, b, inputs):
    """a and b: (initial state, function state, input -> (state, output))."""
    start = (a[0], b[0])
    queue, seen = deque([(start, ())]), {start}
    while queue:
        (ea, eb), path = queue.popleft()
        for x in inputs:
            (na, sa), (nb, sb) = a[1](ea, x), b[1](eb, x)
            if sa != sb:
                return path + (x,), len(seen)
            if (na, nb) not in seen:
                seen.add((na, nb))
                queue.append(((na, nb), path + (x,)))
    return None, len(seen)


def bounded_queue(limit):
    def step(state, x):
        if x == "in":
            return (state + 1, "ok") if state < limit else (state, "full")
        return (state - 1, "ok") if state > 0 else (state, "empty")

    return 0, step


print("limits 3 and 3:", shortest_difference(bounded_queue(3), bounded_queue(3), ["in", "out"]))
for limit in [4, 6]:
    print(
        f"limits 3 and {limit}:",
        shortest_difference(bounded_queue(3), bounded_queue(limit), ["in", "out"]),
    )


def bad_counter(turn):
    def step(state, x):
        new = (state + 1) % turn
        return new, "fault" if new == 0 else "ok"

    return 0, step


right = (0, lambda state, x: (0, "ok"))
for turn in [5, 50]:
    path, pairs = shortest_difference(right, bad_counter(turn), ["request"])
    print(f"fault hidden until request {turn}: length {len(path)}")
```

The case of the 50 requests hits the exact limit: 1 state against 50, and the shortest difference has length 50. The bound cannot be improved.

The theory brings bad news. The theorem requires knowing how many states the implementation has, and a real database has more states than anyone can count. Without that information, **no** finite set of tests proves equivalence: if the longest test has $L$ inputs, there is always an implementation that behaves well up to $L$ and fails afterwards [@vaandrager2025, p. 2]. Whoever accepts the assumption of at most $e$ states more than the specification can get a complete set, and its size grows exponentially in $e$ [@vaandrager2025, p. 1].

A 2025 result improves what can be assumed. Instead of counting extra states, it assumes that every state of the implementation is reached by a known path followed by up to $k$ arbitrary inputs. Vaandrager and Melse proved that two classic methods of generating tests are already complete under that assumption, which covers many more faults, and that three other methods not always are [@vaandrager2025, p. 1]. Translated to your port: take the register to each situation you can name (empty, one absence, repeated key, two students) and, from each one, try *everything* for one or two steps. It pays better than one long, handsome sequence.

## The boundary is code too, and can be tested
The contract proves that the adapters are equivalent. It does not stop somebody, next week, from writing `import sqlite3` inside the core to get out of a hurry. For that there is **conformance checking**: comparing the architecture that was agreed with the one the code shows. The comparison has three possible results [@passos2010, p. 3].

- **Convergence:** the agreed dependency exists.
- **Divergence:** there is a dependency nobody agreed.
- **Absence:** the agreed dependency does not appear.

The lesson [aula:bordafina] shows a test that reads the structure of an edge. Here the target is the whole project, with the four parts this lesson created and two planted faults, plus one the checker does not see.

```python rodar
import ast

RULES = {
    "core": {"dataclasses", "typing"},
    "memory": {"core"},
    "sqlite_register": {"core", "sqlite3"},
    "routes": {"core", "fastapi"},
}
REQUIRED = {("sqlite_register", "core"), ("routes", "core")}

FILES = {
    "core": "from dataclasses import dataclass\nimport sqlite3\n",
    "memory": "from core import UnknownStudent\n",
    "sqlite_register": "import sqlite3\n",
    "routes": "import fastapi\nimport core\ndatabase = __import__('sqlite3')\n",
}


def imports(code):
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Import):
            yield from (name.name.split(".")[0] for name in node.names)
        elif isinstance(node, ast.ImportFrom):
            yield node.module.split(".")[0]


seen = {(who, target) for who, code in FILES.items() for target in imports(code)}
for who, target in sorted(seen):
    if target not in RULES[who]:
        print("divergence:", who, "->", target)
for who, target in sorted(REQUIRED - seen):
    print("absence:   ", who, "->", target)
```

The divergence is the familiar case. The absence is subtler and equally useful: the SQLite register imports nothing from the core, so it cannot be raising `UnknownStudent`. The checker found, without running anything, a clue to Zoe's fault.

The third fault got through. `routes` opens the database with `__import__('sqlite3')`, and the analysis reads only `import` statements. The comparative study by Passos and colleagues warns about this: static techniques miss what was not written in the rules and have no control over dependencies created at run time [@passos2010, p. 7-8]. In languages such as Python the problem grows. Sergio Miranda Júnior's master's dissertation, at UFMG in Brazil, tackled the case of Ruby with a tool that tries to guess types. In three real systems, it found 48 violations the architects themselves did not know about; the guessing of types, on its own, recovered on average 44% of what running the program revealed [@miranda2017].

There are two ways to obtain the rule. Either someone writes it, as in `RULES`, or it is inferred from the history. Cristiano Maffort's doctoral thesis, also at UFMG, followed the second path and found hundreds of violations in large systems, with precision between 51.2% and 62.7% in the four systems assessed with the heuristics [@maffort2014]. Almost half of the warnings, then, were false. For a project with four parts, write the rule: it takes six lines.

## The fix that comes undone
A rule checked once is worth little. João Brunet Monteiro, in a thesis at UFCG in Brazil, followed violations in four open-source systems, version by version. Some of those that had been fixed reappeared: 11% in ArgoUML, 20% in Lucene, 23% in SweetHome3D and 94% in Ant, in this last one because a version was rolled back [@monteiro2014, p. 43]. The fixes were also concentrated in a few classes, which received objects from the whole system [@monteiro2014, p. 42].

This changes where the check belongs. It is not the closing party of the refactoring. It is a test that runs on every push, next to the others, and that someone has to change on purpose when the exception is legitimate. The exception has a form of its own in [aula:dividaregistro].

## You write it in four days; Cauê, in nine
The rule has seven lines and the adapter about twenty. You have done this before. Writing it all yourself, in four days, is the most efficient proposal on the table, and it would leave the school with an API that two people maintain and only you understand.

Erik Arisholm and colleagues hired 295 consultants for a day and compared people working alone and in pairs, on the same changes. On average, the pairs were no more often correct, and spent 84% more effort to reach correct solutions. On the more complex system, the share of correct solutions was 48% higher, and the gain went mainly to those who were starting out [@arisholm2007]. We read the abstract. The study measured one day's work, and not what each person could still do months later, which is the bet here. It contradicts anyone who says that working in pairs is free.

You agree on this: **whoever will maintain it types**. Cauê writes, Marina sits beside him, and you ask questions. It takes nine days. On the second, he calls the port `logbook`, and you would have called it `register`. The name is good, only it is not yours. You keep quiet. On the fourth, he writes the total and the receipt in two separate commands. There you do not keep quiet, and you do not take the keyboard either: "what happens if the power goes between these two lines?". Marina answers before he does, with the story of a night in June.

The difference between the two days is the same as in a good review: what is taste goes through, and what is a promise stops. The five extra days are the price of not becoming indispensable. If the database were being swapped next week, the choice would be another, and the right thing would be to say so to Cauê, instead of taking the work from him in silence.

# quebre
## Two adapters, equal and wrong
The challenge's explanation warns that Zoe, with the key Davi used, gets his receipt. See what that does to your proof.

```python rodar
def mark_absence(name, key, register):
    receipt = register["receipts"].get(key)
    if receipt is not None:
        return receipt
    register["absences"][name] += 1
    register["receipts"][key] = register["absences"][name]
    return register["absences"][name]


register = {"absences": {"Davi": 4, "Zoe": 0}, "receipts": {}}
print("Davi:", mark_absence("Davi", "b-1", register))
print("Zoe: ", mark_absence("Zoe", "b-1", register))
print("in the register, Zoe has", register["absences"]["Zoe"])
```

Run the contract, the search over every sequence or the comparison in production: everything passes. The two adapters do the same thing, because the error lives in the rule. The school answers "5 absences" for a student who has none, and does not record hers.

Comparing implementations answers "did it change?". The question "is it right?" needs a source from outside. GitHub lived through both sides: of the differences the comparison flagged, two were old Git bugs, which nobody had noticed in years, and one was a step missing from the new library [@marti2015]. If both implementations had shared the same fault, the graph would have been clean.

A cheap defence is to write into the contract properties that mention no implementation. For the register: *the reply given to one student never depends on another student's requests*. Zoe alone gets 1; Zoe after Davi, with the same key, should get 1 or a refusal. The property fails on both adapters, and points at the rule.

## Marina already knew
Cauê writes the property into the contract, runs it, and it fails on both adapters. Marina says nothing during the call. An hour later, she sends a message to you alone: "I saw this in October. I thought it almost never happened. Then it got too late to say".

Before you answer, look at what led to it. In October she was looking after the API on her own, and the last fault she had reported in a meeting became the talk of the week. In one company, Repenning and Sterman heard a team's motto: never reveal that you have a problem until you also have the solution [@repenning2001, p. 80]. Marina followed that rule without anybody having written it.

Three bad answers are within reach. Scolding teaches that telling costs more than keeping quiet. Saying "never mind, it happens" wipes out the fact that a student may have an absence nobody recorded. And telling Otávio without her turns a confession into a denunciation.

One possible answer: "Thank you for telling me. We need to know today whether anybody was affected, and Otávio needs to hear about it today as well. Would you rather tell him yourself, with me there, or shall I tell him and say that you were the one who found it? Both are true".

The query shows three receipts used by two students. That is three absences nobody recorded, and one of them is from an afternoon when the family was not told. Selma rings all three. Otávio is annoyed, and he has reason to be. Marina tells him herself, and he asks why only now. She says why.

The technical part changes too. Correcting the rule means **changing what the API answers**, and the project promised not to change that. You do not use the building work to hide the repair inside it. It goes live first, by itself, with the date noted and Joana told. Only then are the photographs from release 1 taken again.

## The crash no test of replies can see
The "no transaction" mutant survived every test. The program now brings the machine down between the two writes and lets the client repeat the request, as the repetition key tells it to.

```python rodar
import sqlite3


class Register:
    def __init__(self, together):
        self.together = together
        self.database = sqlite3.connect(":memory:", isolation_level=None)
        self.database.execute("CREATE TABLE student (name PRIMARY KEY, absences)")
        self.database.execute("CREATE TABLE receipt (key PRIMARY KEY, total)")
        self.database.execute("INSERT INTO student VALUES ('Davi', 4)")

    def receipt(self, key):
        row = self.database.execute("SELECT total FROM receipt WHERE key = ?", (key,)).fetchone()
        return row and row[0]

    def absences(self, name):
        return self.database.execute(
            "SELECT absences FROM student WHERE name = ?", (name,)
        ).fetchone()[0]

    def save(self, name, total, key, crash):
        if self.together:
            self.database.execute("BEGIN")
        try:
            self.database.execute("UPDATE student SET absences = ? WHERE name = ?", (total, name))
            if crash:
                raise ConnectionError("the machine went down here")
            self.database.execute("INSERT INTO receipt VALUES (?, ?)", (key, total))
            if self.together:
                self.database.execute("COMMIT")
        except ConnectionError:
            if self.together:
                self.database.execute("ROLLBACK")
            raise


def mark_absence(name, key, register, crash=False):
    receipt = register.receipt(key)
    if receipt is not None:
        return receipt
    total = register.absences(name) + 1
    register.save(name, total, key, crash)
    return total


for together in [True, False]:
    no_crash = [mark_absence("Davi", "b-1", d) for d in [Register(together)] for _ in range(2)]
    d = Register(together)
    try:
        mark_absence("Davi", "b-1", d, crash=True)
    except ConnectionError:
        pass
    print(
        "with transaction" if together else "no transaction",
        "| no crash:",
        no_crash,
        "| after the crash and the retry:",
        mark_absence("Davi", "b-1", d),
    )
```

Without a crash, the two are identical. With a crash, the version with no transaction counts the absence twice, and the promise of the repetition key falls apart in the very case it was invented for. The crash has to become an operation in the contract, or the contract says nothing about it.

The in-memory adapter also lies here, in another way. When the process dies, it loses everything, and a test against it can never flag half a save. The ShardStore team had to extend the reference model to say *which* data may be lost in a crash, and then check a weaker equivalence [@bornholt2021, p. 5]. Perfect fidelity is not the goal. The goal is to have written down where it ends.

## Doubles nobody compares
Many teams never get as far as the contract. A study with four systems and 105 professionals showed that databases and network services are what gets replaced by doubles most often, and that the difficulty people mention most is precisely keeping the double compatible with the original [@spadini2017, p. 1 and 6].

The pressure has grown with agents that write code. Hora and Robbes analysed more than 1.2 million commits from 2025 in 2,168 repositories. Among test commits, 36% of those made by agents added doubles, against 26% of the others [@hora2026, p. 2]. Agents stayed almost always with a single kind of double, the *mock* (95%), while the others also turned often to working fakes (57%), such as `MemoryRegister` [@hora2026, p. 2]. The study counts doubles and does not measure bugs that escaped. This lesson's inference is that the contract test has become more important, because a double is now cheaper to create than to check.

## At 6:52, the kitchen has no number
In the fifth release, you move the SQLite file to another folder, and only the port knows the new address. It is a test: if nobody else uses the file, nothing happens. At 6:52, Selma rings: the kitchen does not know how many lunches to cook.

Nestor, in the school office, has a spreadsheet that opens that file every day at 6:40, counts the previous day's attendance and prints the forecast. It has worked for two years. That day they cooked from the old list, and 38 meals were left over.

Your list $V$ had the route, the dashboard and the tests. It was made by reading code, and Nestor's spreadsheet is not in the code. "Nobody asked," he says, and it is true. You asked the team who *calls* the API. He calls nothing. He reads.

The first sentence that comes to mind is "he shouldn't have access". That is true as well: there are students' names in there, and the port was made so that this would not happen. But the spreadsheet exists because, two years ago, the kitchen needed a number and the API had no way to give it.

| Way out | In favour | What it costs |
|---|---|---|
| close the file today | protects the students' data | the kitchen gets it wrong until somebody builds something else |
| keep the file, copied from the new database | nobody notices the swap | the old database never dies, and the names stay exposed |
| a new operation on the port, `present(day)`, which returns only the count | Nestor receives less data and the same answer | a week's delay, and one more line in the contract |

You choose the third. The file comes back for ten days, read-only, with a removal date agreed with Nestor. Every morning he tests the new number against the old one, and he finds a difference: the API was counting those who had left early.

The rule that remains holds for any swap: **the code shows who calls; only people show who reads.** Before the next one, go to the school office at 6:30 and ask what each person opens first.

## What the large swaps allow us to conclude
The cases below turn up often in presentations. The last column is the one that tends to disappear.

| Case | What was done | Reported result | What weakens it |
|---|---|---|---|
| Windows 7, 2012 | a dedicated team refactored system binaries | defects fell 12.2% more than in the other modified binaries | correlation, one company |
| Brightsquid, 2018 | refactoring guided by dependency analysis | lines per fix from 102 to 34 | code cut together with features |
| GitHub, 2015 | one part swapped with comparison in production | about 5 days of part-time work | the team's own account |
| Dropbox, 2020 | sync engine rewritten from scratch | new engine delivered to everyone | the team's own account, cost not stated |
| Google, 2025 | 39 migrations assisted by a language model | half the time, as estimated by those who did it | three people, no stopwatch |

The Brightsquid case shows how to read that column. It is one of the few with measurements before and after a large refactoring, at a healthcare communications company [@nayebi2018, p. 1]. The refactoring generated 106 change requests and 563.8 hours of work [@nayebi2018, p. 6]. The average time to fix fell from 10.74 to 7.31 days, and the code changed per bug, from 102 to 33.9 lines [@nayebi2018, p. 6].

Now the other side, which the authors also publish. The number of files fell from 1,713 to 711, because features and tables were retired by business decision [@nayebi2018, p. 6-7]. A system with 58% fewer files would have smaller changes in any case. And the bugs opened rose from 157 to 310, which the team puts down to the amount of new functionality [@nayebi2018, p. 6-7]. The authors say in so many words that they make no claim of cause [@nayebi2018, p. 8]. The case supports "refactoring and pruning coincided with cheaper fixes". It does not support "refactoring reduces bugs".

Andrei Akaikine's master's dissertation, at MIT, tried a more direct measurement: it followed engineers' effort on fixes in two versions of a mature product that had gone through a major redesign, and used the difference to argue for the economic return on the investment [@akaikine2010].

## When rewriting is the answer
The Dropbox team rewrote, and published the list of questions it asked first. The opening ones are about *not* rewriting: have you tried refactoring into modules? Have you tuned the hot spots? Can you deliver value along the way? Ugly code, on its own, was not considered a reason [@jayakar2020]. What decided it was the data model. The old engine accepted too many states for anyone to be able to test them [@goldberg2020], and refactoring, on its own, does not change the data model [@jayakar2020].

The list has another question that fits into a sum: can you accept delivering fewer features in the meantime? Every change to the old system pushed the new one's finish line further away [@jayakar2020]. Let $B$ be the number of rules in the old system, $v$ how many the team rebuilds per month and $g$ how many the old one gains per month. The new one catches up with the old in

$$ T = \frac{B}{v - g}, \qquad v > g $$

```python rodar
import math


def months_to_catch_up(length, delivered, growth):
    if delivered <= growth:
        return math.inf
    return length / (delivered - growth)


for growth in [0, 2, 4, 6, 8]:
    months = months_to_catch_up(120, 8, growth)
    time = f"{months:.0f} months" if months < math.inf else "never catches up"
    print(f"old system gains {growth} rules a month: {time}")
```

```svg alt="Line chart. The new system climbs by 8 rules a month and meets the frozen old one at 15 months; if the old one gains 4 a month, they meet at 30 months" legenda="Follow the blue line until it crosses each of the others. The team works at the same pace in both cases. What doubles the time is the moving target."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M52 30V212H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52.0 212.0L234 38" stroke="#6aaeff" stroke-width="3"/><path d="M52.0 138L374 138" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><circle cx="130" cy="138" r="6" fill="#34d399"/><path d="M130 146V212" stroke="#34d399" stroke-width="1.5" stroke-dasharray="3 4"/><text x="130" y="230" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">15</text><path d="M52.0 138L260 38" stroke="#facc15" stroke-width="3" stroke-dasharray="none"/><circle cx="208" cy="63" r="6" fill="#facc15"/><path d="M208 71V212" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="208" y="230" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">30</text><text x="376" y="157.6" font-size="15" fill="#34d399" text-anchor="end">old one frozen</text><text x="388" y="104" font-size="15" fill="#facc15" text-anchor="end">old one gains 4 a month</text><text x="66" y="50" font-size="15" fill="#6aaeff" text-anchor="start">new system:</text><text x="66" y="70" font-size="15" fill="#6aaeff" text-anchor="start">8 a month</text><text x="220" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">months of work</text></svg>
```

The numbers are invented; the shape of the curve is not. With the old one frozen, 15 months. With 6 new rules a month, 60. When the two speeds match, the project never ends, and nothing in the team's daily life gives warning, because it goes on delivering 8 rules a month. Late rewrites are usually told as a lack of discipline. This sum suggests another cause, which can be checked in the first month: measure $g$.

And the benefit? Khadka and colleagues went back to five completed modernisations to check whether the business goals had been met. In every case they had, at least in part, with gains nobody had planned and also some detrimental effects [@khadka2015]. These are five projects that *finished*. The ones that were cancelled have no "after" to visit, and the sample does not represent them. Swapping a whole system on a single date is the subject of [aula:bigbang].

## When the machine writes the adapter
Changing repeated calls across hundreds of files is the work language models promise to shorten. At Google, three people carried out 39 identifier migrations in a year: 595 changes, 74.45% of them with code generated by the model, 69.46% of the edits made by it [@ziftci2025, p. 1]. The 50% saving in time is the people's own estimate, and the paper warns that there was no measurement and no comparison group [@ziftci2025, p. 9].

For this lesson, notice what did not change. The model generates the new part, and the proof that it fits where the old one was is still the contract, the compiler, the tests and the review. Without a contract, generating the adapter faster only brings the surprise forward.

# agora
## The project in six releases, each with a way back
The lesson's solution shows the destination. The way there, in a system the dashboard uses every day, fits into small releases. Each row of the table goes live on its own.

| Release | What changes | Evidence before moving on | How to go back |
|---|---|---|---|
| 1. Photograph | nothing; only tests on the current API | the tests pass on the current code | delete the tests |
| 2. Extract the rule | `mark_absence` leaves the route, still with the old SQL behind it | the photographed replies have not changed | revert the release |
| 3. Create the port | the SQL that already existed becomes the first adapter | the contract passes on it | revert the release |
| 4. Write the whole contract | in come Zoe, the second student, the crash and the key repeated by someone else | the chosen mutants die | nothing went live |
| 5. Second adapter | it exists, answering nobody | contract, short sequences and comparison with real requests | switch the comparison off |
| 6. Swap who answers | one setting | no unexplained difference in the agreed period | put the setting back |

Two details of the order matter. The full contract comes *after* the old adapter exists, because that is where you discover what the system does today, including what nobody decided. And release 6 only has a cheap way back while both databases receive the writes. When the old one stops receiving them, going back means bringing the data back, and that is another project, covered in [aula:fonteverdade].

## The same six releases, in each person's diary
The table above says how to prove it and how to go back. This one says who decides to go on, who does the work and what each release asks of somebody.

| Release | Who types | Who says "go ahead" | What is asked of a person |
|---|---|---|---|
| 1. Photograph | Cauê | Joana, owner of the replies the dashboard reads | that she read the list and point out what is missing |
| 2. Extract the rule | Marina | Marina | that she remove her own SQL |
| 3. Create the port | Cauê, with Marina beside him | Marina | that you do not correct the name |
| 4. Whole contract | Cauê | Selma, who knows the register's odd cases | that she tell the cases nobody likes to tell |
| 5. Second adapter | Marina | you | that somebody go and ask those who read, and not only those who call |
| 6. Swap who answers | Cauê | Otávio, who accepts that morning's risk | that he be awake at 6:30 |

Notice the second row. Marina could have been spared from taking apart what she wrote, and she asked to do it: "if it's coming out, I'll take it out". In another team, the author may prefer that somebody else does it. Ask.

Notice too who does **not** appear in the third column: you, in most rows. Your signature sits on the release where the knowledge is yours. If every one of them went through you, the school would have swapped one indispensable person for another.

## Exercises, from the contract to the viva

::: exercicio 1. The list of what may change
The school is going to replace SQLite with another database. Write three things the contract must keep the same and three that are free to change. For one of the free ones, say who could be hurt by the change.
:::
::: solucao
The same: the total returned for each sequence of requests; the receipt returned for the repeated key; the `UnknownStudent` exception for a name that does not exist. Free: the time each call takes, the internal order of the rows, the file where the data lives. Who could be hurt: a monthly report that reads the SQLite file directly. It does not go through the port, so no test in the contract speaks of it. Before the swap, either it gets an operation on the port, or it joins the list of those who must be warned.
:::

::: exercicio 2. Kill the right mutant
One mutant replaces `raise UnknownStudent(name)` with `return -1`. Does the third test in the contract kill it? And a mutant that changes the exception's message?
:::
::: solucao
The first one dies: `mark_absence` would save total 0 and return 0, with no exception, and the test demands the exception. The second survives, because the test checks only the type. Do not write a test for it, unless someone reads that message. If the edge passes it on to the dashboard, it is part of $V$, and then the test belongs to the route.
:::

::: exercicio 3. What a night without differences is worth
A team compared 20 thousand requests between the old adapter and the new one, with no difference. It receives 1 million requests a month. With 95% confidence, how many requests a month may still come out different? What would make you trust that number less?
:::
::: solucao
The ceiling is close to $3/20\,000 = 0.00015$. In 1 million requests, up to about 150 a month. I would trust it less if the 20 thousand came from a single night, because enrolment, end-of-term closing and the return from holidays generate requests that did not appear. The sum assumes that the future resembles the sample. The remedy is to choose the days, not only to raise the number.
:::

::: exercicio 4. The director's report
The technology director picked the 5 modules with most support tickets in 2025, had them all reworked and showed: tickets fell by 35%. What three questions do you ask before repeating the recipe? Design next year's version.
:::
::: solucao
1. How much did the modules in positions 6 to 10, which nobody reworked, fall? 2. Did the number of people using the system change? 3. Was any feature removed at the same time? For next year: pick the 10 worst, draw 5 by lot to rework now and leave 5 for the following term. Measure tickets and changes per module in both groups, with the same ruler, defined beforehand. The gap between the falls of the two groups estimates the effect. With 10 modules it will be imprecise, and the report must say so.
:::

::: exercicio 5. The missing check
Extend the conformance checker to flag `__import__("x")` and `importlib.import_module("x")` with fixed text. Which case still escapes? Can they all be closed?
:::
::: solucao
As you walk the tree, handle `ast.Call` nodes too: if the name called is `__import__`, or the attribute is `import_module`, and the first argument is a text constant, return that text as the target. What escapes is `__import__("sql" + "ite3")`, or a name read from a file. They cannot all be closed by reading the code: knowing which text reaches the function would require knowing what an arbitrary program computes, and that has no general solution. The practical answer is another rule: forbid dynamic imports outside the assembly point. It swaps an impossible question for one the checker can answer.
:::

::: exercicio 6. A qualifying question
A colleague claims: "the contract has 200 tests, the longest with 30 requests, and both adapters passed; therefore they are equivalent". (a) Build an adapter that passes any finite set of tests and is different. (b) What hypothesis would make the sentence true? (c) With the hypothesis, are the 200 tests enough?
:::
::: solucao
**(a)** Let $L$ be the length of the longest test. The adapter counts how many calls it has received. Up to $L$ times the maximum number of calls to the port per request, it passes everything on to the correct adapter. After that, it always returns 0 in `absences`. Each test starts with a new register and never reaches the point of failure, so they all pass. A sequence with enough requests to cross the point reveals the difference.
**(b)** A limit on the states. If both are deterministic, with at most $n$ and $m$ states for the inputs considered, a difference, when there is one, appears within $n + m - 1$ inputs.
**(c)** Not necessarily. The hypothesis guarantees that a short distinguishing sequence *exists*; it does not guarantee that it is among the 200. You have to go through every pair of reachable states, or generate the tests by a method with a proof of completeness. And the hypothesis itself needs defending: "the database has at most $m$ states" is only reasonable with class, keys and values limited in the test, which hands back the question of whether the large case behaves like the small one.
:::

::: exercicio 7. The report on what did not happen
The swap was on a Tuesday, at 6:30, and nobody noticed. Otávio wants to know what the 72 hours, which became 86, were spent on. Write him the report, in seven sentences at most, with the credit in the right places.
:::
::: solucao
One version: "On Tuesday we replaced the API's database, and the 7:00 register came out the same. We spent 86 hours, 14 more than planned: most of that was the kitchen's count, which nobody had mapped and which Nestor helped us to rebuild. Along the way, Marina found an error that had left three absences unrecorded; it is fixed, and Selma has spoken to the families. Cauê wrote most of the code and can now look after the API without Marina. A similar swap, from here on, should take days, and not weeks; we will only know when there is another. What stayed behind is notices in other languages, which start in August. What I would do differently: ask the school office before looking at the code."

**Marking, from 0 to 5.** Says what was avoided without inventing a disaster that would have happened (1). Reports the overrun in hours and its cause (1). Reports the error of the three absences, with who found it (1). Gives credit by name and by thing done, Nestor included (1). Separates what is known from what is hoped for (1). Anyone who writes "I reworked the API" loses two marks.
:::

::: exercicio 8. The viva about people
The end of release 3. Four pieces of news arrive on the same day. The supplier postpones the new database by three months. Otávio wants to use that time to move Cauê to another project. Marina writes: "then let's stop here, it's already much better". Joana asks whether the whole contract, in release 4, is still coming, because she stopped writing her own tests and was counting on it. Propose what to do, whom to talk to first and what is lost.
:::
::: solucao
Stopping at release 3 can be defended: the rule is separate, the SQL lives in one place, and the reason for the swap has been postponed. So can going on: the contract is useful today, with a single database, and it catches the repeated-key error. Releases 5 and 6 can wait, because a second adapter standing idle grows old.

One proposal: do 4, in two weeks, and freeze 5 and 6 with a written trigger, the date confirmed by the supplier. Talk to Marina first, because the hours in question are hers, and because "let's stop here" may be tiredness, or a better technical judgement than yours. Then to Joana, who made a decision relying on the promise. Only then to Otávio, taking him an option: Cauê stays until the end of 4, or leaves now and the API depends on one person again. The one who chooses between the two is Otávio, knowing the risk.

Momentum is lost: in three months, part of what was learned will have to be read again. And, if Cauê leaves, the nine days of teaching brought little to the school, though not to him.

**Marking, from 0 to 5.** Does not treat the original plan as an obligation (1). Chooses a stopping point with a technical reason (1). Notices the promise made to Joana (1). Takes Otávio a choice with a risk, instead of a cry for help (1). Asks Marina before interpreting her sentence (1).
:::

## A research plan that fits into a month
**Question.** In open-source projects that have an in-memory double and a real implementation of the same interface, how often do the two answer differently to short sequences of calls?

**Data.** Between 15 and 20 Python projects with one fake class and one real class under the same protocol. Record how they were searched for and which were discarded.

**Method.** For each pair, list the operations, limit the values to two or three per type and go through every sequence up to length 4. Keep the shortest difference for each pair. Classify each one with two people, neither seeing the other's answer: fault in the fake, fault in the real one, permitted difference or doubt. Report agreement after allowing for chance.

**Comparison.** Separate the projects that already have a test shared by both. The hypothesis is that they have fewer differences of the first kind. The design is observational: projects with a contract may be more careful in everything, and the report has to say so.

**What would bring the study down.** Interfaces with equal names and different intentions; projects where the fake is simplified on purpose and the documentation says so. Decide how to treat both cases before looking at the results.

# lembrar
## What is firm and what is a bet

| Claim | Status |
|---|---|
| A relation preserved by every operation makes the swap invisible to a deterministic client | proved, under the hypotheses of the "Line by line" part |
| No finite set of tests proves equivalence without limiting the states | proved |
| About 7 in every 10 real faults are linked to common mutants | measured in two contexts, open-source Java and Google |
| Targeted refactoring reduces defects | association measured in a few cases; cause not established |
| Swapping little by little is better than rewriting | consensus among those who tell the story, with no controlled comparison that we found |
| Migration with a language model halves the time | an estimate by three people |

The fifth row deserves honesty. The GitHub and Dropbox accounts come from people for whom it worked and who wanted to tell. In this search we did not find a study comparing rewrites and gradual swaps in similar systems.

## Today's debate
::: debate Should the double exist?
**Prefer the real thing.** Trenk and Bly recommend using the real implementation whenever it is fast, predictable and has few dependencies to set up, and only then thinking about a fake [@trenk2020]. With a database that runs inside the test's own process, the argument gains strength: perhaps `MemoryRegister` does not need to be born.
**The fake is the specification.** For Bornholt and colleagues, the small model is worth having in itself, even if the real system were fast, because that is where you read what the system should do [@bornholt2021, p. 5].
**When each is right.** If the port has three operations and no difficult state, the real database in the test covers almost everything, and the second adapter is maintenance with no return. If the real implementation has crashes, concurrency and a cache, a short description of the correct behaviour pays its own way. This reading is the lesson's.
:::

Another open point is the price. The initial work at ShardStore took nine months from two specialists, plus three months from a third, before the team took over [@bornholt2021, p. 11]. The account gives no estimate of what the 16 issues would have cost in production. Without both sides, "it is worth it" remains an opinion.

## Open problems
::: aberto From diagnosis to remedy
A 2026 review of 284 studies on architectural degradation counted 277 ways of measuring, 357 metrics and 238 tools, and concluded that the field is far better at diagnosing than at connecting the diagnosis with an effective remedy [@ahmad2026, p. 1 and 9].
**Question.** Does fixing the violations a rule points out reduce the cost of later changes in that region?
**Method.** In an organisation with many teams, draw by lot the order in which regions are fixed and compare, month by month, the ones already fixed with the ones waiting.
**Data.** Hours per change and files touched, collected before the draw.
**Threat.** Whoever fixes a region also learns it, and the gain may come from the person rather than from the structure.
:::

::: aberto Violations that come back
Monteiro showed that fixed architecture violations reappear, and warned that the data did not reveal who reintroduced the problem or why [@monteiro2014, p. 43-44]. Checking on every push should prevent the return. What remains is to measure the side effect: the rule that blocks may produce exceptions recorded in a hurry, or dynamic imports that deceive it. The data exists in the history of projects that adopted a checker on a known date; compare before, after and similar projects that did not adopt one.
:::

::: aberto A contract for what does not repeat
This lesson's contract assumes determinism. Real services choose among acceptable replies: the order of a list, which replica answered, the text of a language model. Hughes and colleagues created a technique for testing file synchronisers without seeing the choices they make inside, and found surprising behaviour in two of the three tested [@hughes2016, p. 1 and 10]. Defining "equally good replies" for your port is specification work, and is still done case by case.
:::

## One step up
A **principal** notices that the project nearly failed in three places, and none of them was in the adapter's code: a title, a silence of four months and a spreadsheet at 6:40. She writes that in the decision record, beside the mutants, and takes the question to the other three systems: who reads without calling?

A **director**, in Otávio's place, has two sums to do again. For two years, the school paid for 20 hours a week and called it courage when it was one person alone. And the meeting where Marina's fault became the talk of the week was chaired by him. October's silence began there. The sentence that does most to make the next project cheaper is not about architecture. It is the one he said to Marina the following week, in front of the others: "you brought me bad news on the same day you found it again. Always do that".

## What to take to the next swap
1. Write $V$: what the client sees. Show the list to someone who uses the system.
2. Make the change of shape and the change of technology in separate releases.
3. Write the contract before the second adapter, and damage the code on purpose to see what the contract does not notice.
4. Go through every short sequence, with small values.
5. Include in the contract one property that comes from neither implementation.
6. In real use, compare the replies before swapping who answers, and translate silence into a ceiling.
7. Choose the measure of success beforehand, and leave a part in the queue for comparison.
8. Turn the boundary into a test on the same day it becomes clean.
9. Name the plan after its reason, and not after the defect, and talk to whoever wrote the code before publishing it.
10. Ask who **reads** the data, and not only who calls. Go there, at the hour the work begins.
11. Leave the keyboard with whoever will maintain it, and tell whoever paid what was avoided, with names.

What would change this lesson: a study with random allocation showing that teams with a contract between adapters have no fewer swap incidents than teams that test directly on the real database. In that case, the recommendation would stay with the shorter option. The theory behind the port is in [aula:hexagonal], and the agreement between versions of a class, in [aula:substituir].
