# ideia
## The original intent fits in one sentence, and half of it is usually left out
In 2005, Alistair Cockburn wrote that the aim was to let an application be driven equally by people, programs, automated tests or batch scripts, and to be developed and tested away from the devices and databases it will run on [@cockburn2005]. There are two halves here. The famous half is the lower one: swapping the database. The forgotten one is the upper: the *same* application serves a screen, a test and another program, without knowing which of them called.

The text grows out of an observation. Business rules that leak into the screen and those that tie themselves to the database looked like two problems. Cockburn saw only one: the mixture between the inside and the outside. Hence the symmetry the drawing wants to show. Screen and database are, for the application, the same sort of thing: something out there, with which you talk through an agreement.

::: definicao Port, adapter and application
A **port** is a conversation with a purpose, described in the application's language: the set of operations, what each one promises and what happens when it does not work out. An **adapter** translates between a port and a technology. The **application** is the code that knows only ports.

The design holds when two conditions are true. The application runs in full with test adapters in every port. And not one line of it mentions an outside technology.
:::

The first condition is a test you run; the second, a rule you check by reading the imports, as in [aula:camadas]. A project with folders called `ports` and `adapters` that fails the first has the names and does not have the architecture.

## The two sides are equal in the drawing and different in the code
Cockburn warns that the symmetry is a useful pretence. When it comes to implementing, there are two kinds of port [@cockburn2005].

```svg alt="Hexagon with the rule; on the left, screen and test with arrows going in; on the right, SQLite and memory with arrows coming out of the rule" legenda="Follow the arrows: they say who starts the conversation. On the left the adapter calls the rule; on the right the rule calls the adapter."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="70" y="28" font-size="16" text-anchor="middle" fill="#6aaeff">who drives</text><text x="330" y="28" font-size="16" text-anchor="middle" fill="#c084fc">who is driven</text><path d="M142 125L170 66H230L258 125L230 184H170z" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="200" y="131" font-size="16" text-anchor="middle" fill="#e6edf3">rule</text><rect x="10" y="50" width="104" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="62.0" y="78.5" font-size="16" text-anchor="middle" fill="#e6edf3">screen</text><rect x="10" y="154" width="104" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="62.0" y="182.5" font-size="16" text-anchor="middle" fill="#e6edf3">test</text><rect x="286" y="50" width="104" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="338.0" y="78.5" font-size="16" text-anchor="middle" fill="#e6edf3">SQLite</text><rect x="286" y="154" width="104" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="338.0" y="182.5" font-size="16" text-anchor="middle" fill="#e6edf3">memory</text><path d="M114 80L140 108M114 170L140 142M258 112L278 86M258 138L278 164" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(138 106) rotate(47)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(138 144) rotate(-47)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(276 89) rotate(-52)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(276 161) rotate(52)"/><text x="70" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">calls the port</text><text x="330" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">meets the port</text><text x="200" y="262" font-size="16" text-anchor="middle" fill="#facc15">the talk always starts on the left</text></svg>
```

On the side that **drives**, the port is what the application offers: `lend(person, toy)`. The screen calls it. On the **driven** side, the port is what the application needs: `how_many` and `note`. The adapter is what meets it. The difference lies in who starts the conversation, and it decides which kind of test suits each side: on the left, a script that drives; on the right, a substitute that answers.

The lesson's program has both, but only one has a name. The `for` loop plays the part of the left-hand adapter. That is how it usually goes: the incoming port is an ordinary function, and nobody notices it until a second way of driving appears. [aula:bordafina] starts from that point.

## How many ports
Cockburn answers that it is a matter of taste, with two bad extremes: one port per use case, and the project has hundreds; or one on each side, and the word loses its use. He prefers two, three or four [@cockburn2005]. The example he gives teaches more than the number. A weather alert system listed its interfaces *by technology*: the wire feed, the answering machine, the screen, the database. When HTTP and e-mail came along, the combinations exploded. The turning point was to list them *by purpose*: receiving alerts, notifying subscribers, administering, keeping subscribers. The answering machine and the e-mail became two adapters of the same port.

That leaves a test for a port's name. If it mentions a technology, it is being defined from the outside. `PostgresPort` is an adapter wearing the wrong badge.

## Where the idea came from and what it resembles
The port has an ancestor from 1981. At the United States Naval Research Laboratory, Britton, Parker and Parnas were rewriting the flight software of an aircraft with 21 devices connected to the computer. Replacing one device spread changes through the program. The solution was a *virtual device*: the rest of the software asks for the altitude, and one module translates the sensor's bits [@britton1981, p. 196].

The contribution that most present-day explanations have lost is in the definition. For them, the interface between two programs is the **set of assumptions** that each needs to make about the other in order to be correct [@britton1981, p. 197]. The list of functions is only one part. Units, limits, the permitted order and what happens when something fails are all in it. That is why they wrote the interface twice: in sentences, so that hardware engineers could disagree, and in functions, so that programmers could use it.

| Author | What it adds | What changes for you |
|---|---|---|
| Britton, Parker and Parnas, 1981 | the interface is a list of assumptions | write the promise, not only the signature |
| Cockburn, 2005 | the two sides are the same problem | treat the screen as you treat the database |
| Palermo, 2008 | every dependency points to the centre | the database stops being the foundation |
| Fowler, 2015 | it is a variation on the three layers | the separation by kind of work remains |

Palermo called his version the onion architecture and set a restriction that tends to vanish from the quotations: it is *not appropriate for small websites*; it suits long-lived applications with complex behaviour [@palermo2008]. Fowler sees less novelty: for him, it is the layered arrangement with a translator between the domain and the data source, so that the domain does not depend on it [@fowler2015]. Cockburn himself also draws his application in three layers, with the adapters above and below. What he refuses is the picture of the stack, because it suggests two ends, and people stop taking the lines between the boxes seriously.

What truly changes from the previous lesson's stack is one arrow. There, the rule uses the data. Here, the data meets a contract that belongs to the rule. The mechanism of that inversion is in [aula:inverter]; the version with concentric circles, in [aula:limpa].

# imagine
The sound desk gets the essential right: the connector was designed before anyone chose the microphone. The technician swaps the singer for a recording, and the desk does not notice.

It misleads because the audio connector is a worldwide standard, and your application's port is not. You invent it. If you invent it while looking at one particular microphone, you will have a connector that only that one fits, with the generic name of "input".

And it hides what the connector does not say. Two devices with the same plug may use different signal levels, and one of them distorts. The plug guarantees that the cable goes in. The sound depends on what was agreed about the signal: it is the part made of assumptions, which nobody sees in a photograph of the desk.

# preveja
## "It passed in memory, so it passes on the database"
If you predicted 3, you understood the rule. The next guess, almost automatic, is that the SQLite ledger will do the same, since it has the same operations. It is true if the two adapters *answer* alike, and having methods with the same name does not guarantee that.

Suppose that someone, when creating the table, declares the natural key: person and toy. It looks like a nicety from a person who knows databases. The program below tries every short script of use against both ledgers, from the shortest upwards, and stops at the first whose answers differ.

```python rodar
import sqlite3
from itertools import product


class Memory:
    def __init__(self):
        self.rows = []

    def how_many(self, person):
        return sum(p == person for p, t in self.rows)

    def note(self, person, toy):
        self.rows.append((person, toy))


class SQLite:
    def __init__(self):
        self.database = sqlite3.connect(":memory:")
        self.database.execute("""create table loan
            (person text, toy text,
             primary key (person, toy))""")

    def how_many(self, person):
        return self.database.execute(
            """select count(*) from loan
            where person = ?""",
            (person,),
        ).fetchone()[0]

    def note(self, person, toy):
        self.database.execute("insert into loan values (?, ?)", (person, toy))


STEPS = [
    ("how_many", "Caio"),
    ("how_many", "Lúcia"),
    ("note", "Caio", "top"),
    ("note", "Caio", "dominoes"),
    ("note", "Lúcia", "top"),
]


def answers(ledger, script):
    output = []
    for operation, *data in script:
        try:
            output.append(getattr(ledger, operation)(*data))
        except sqlite3.Error as error:
            output.append(type(error).__name__)
    return output


def compare(longest):
    tested = 0
    for size in range(1, longest + 1):
        for script in product(STEPS, repeat=size):
            tested += 1
            a = answers(Memory(), script)
            b = answers(SQLite(), script)
            if a != b:
                return tested, script, a, b
    return tested, None, None, None


tested, script, a, b = compare(4)
print("scripts tested:", tested)
for step, x, y in zip(script, a, b):
    print(*step, "| memory:", x, "| SQLite:", y)
```

The 18th script already shows the difference, and it has two steps. Caio borrows two identical tops. The list accepts; the table refuses. Which is right? *Neither*, because the port never said whether the same person may borrow two toys with the same name. The question belongs to the toy library. The experiment did not find an SQL error: it found an assumption that was missing from the page.

Notice that the lesson's test, with three different toys, passes on both. It was written by someone who already had the answer in mind.

## What people mock, and what they lose by it
Spadini and colleagues analysed the tests of three open projects and one Brazilian teaching system. Databases and web services were the most mocked dependencies, at about 70% of occurrences each; for domain objects, it was 36% [@spadini2017, figure 2]. Among 105 people who answered the questionnaire, about 71% said they mocked the database always or almost always. The reason given in the interviews is concrete: in one of the teams, the integration tests with the database took 40 minutes.

The same study records the cost. One participant sums it up: whoever mocks is always *supposing* that the real object will go on behaving that way [@spadini2017, p. 11]. It is this section's wrong prediction, spoken by someone who has already paid for it.

Agents that write code accentuate the habit. Hora and Robbes examined 2,168 repositories from 2025: 36% of the commits by agents that touched tests added mocks, against 26% of the others. And, among the kinds of double, agents used almost only the *mock*, present in 95% of the repositories, while the double that really works, like the ledger in memory, appeared in 32%, against 57% among non-agents [@hora2026, p. 8]. If you ask a tool for tests, say which double you want.

# rodar
## Which defect each test is able to see
"Testing the rule without a database" sounds like a trade: more speed, less confidence. You can be more exact than that. The program plants four defects, one at a time, and runs three checks: the contract against memory, the same contract against SQLite, and a test that saves, closes the database and opens it again.

```python rodar
import sqlite3
import tempfile


def rule(ledger, person, item, limit=2, saves=True):
    if ledger.how_many(person) >= limit:
        return False
    if saves:
        ledger.note(person, item)
    return True


class Memory:
    def __init__(self):
        self.rows = []

    def how_many(self, person):
        return sum(p == person for p, i in self.rows)

    def note(self, person, item):
        self.rows.append((person, item))

    def reopen(self):
        return self


class SQLite:
    def __init__(self, filters=True, commits=True, file=None):
        self.options = filters, commits
        self.file = file or tempfile.mkstemp()[1]
        self.database = sqlite3.connect(self.file)
        self.database.execute("create table if not exists e (person text, item text)")

    def how_many(self, person):
        where = "where person = ?1" if self.options[0] else "where ?1 = ?1"
        return self.database.execute("select count(*) from e " + where, (person,)).fetchone()[0]

    def note(self, person, item):
        self.database.execute("insert into e values (?, ?)", (person, item))
        if self.options[1]:
            self.database.commit()

    def reopen(self):
        self.database.close()
        return SQLite(*self.options, self.file)


def contract(ledger, **defect):
    r = [rule(ledger, "Caio", i, **defect) for i in "abc"]
    return r + [rule(ledger, "Lúcia", "a", **defect)] == [1, 1, 0, 1]


def persists(ledger, **defect):
    rule(ledger, "Caio", "a", **defect)
    return ledger.reopen().how_many("Caio") == 1


cases = {
    "no defect": ({}, {}),
    "rule: limit of 3": ({"limit": 3}, {}),
    "rule: does not save": ({"saves": False}, {}),
    "SQL: counts everyone": ({}, {"filters": False}),
    "SQL: does not commit": ({}, {"commits": False}),
}
print("contract in memory, in SQLite, and reopening SQLite")
for name, (in_rule, in_sql) in cases.items():
    r = [
        contract(Memory(), **in_rule),
        contract(SQLite(**in_sql), **in_rule),
        persists(SQLite(**in_sql), **in_rule),
    ]
    print(f"{name:22}", *["passes" if x else "CAUGHT" for x in r])
```

Read row by row. Both defects of the rule are seen in memory already: for them, the database adds nothing. Counting everybody's rows is an SQL error, which memory has no way of making. And failing to commit the save escapes even the contract run on the real SQLite, because the same connection sees what it has itself written. It appears only when somebody closes and reopens.

The last row deserves attention. The adapter was the true one, the database was the true one, and the test passed with the defect inside. "Use the real database in your tests" is good advice and incomplete: the contract needed to say that *noting survives closing*. A promise nobody wrote is tested by no adapter at all.

## How much the port saves
Suppose $R$ test cases for the rule, $A$ adapters and $K$ contract cases for the port. Without the port, each case of the rule has to run against each technology. With it, the rule is tested once, and each adapter goes through the contract:
$$ \text{without a port: } R \cdot A \qquad \text{with a port: } R + K \cdot A $$
The port wins when $K < R\,\dfrac{A - 1}{A}$. With 30 rule cases, 3 adapters and 8 contract cases, it is 90 against 54. With 6 rule cases, 2 adapters and 5 contract cases, it is 12 against 16: the port costs more.

The formula says in numbers what the lesson says in words. A record-keeping app that only saves and reads has $R$ almost equal to $K$, because the rule *is* the contract. With a single adapter, the right-hand side is zero, and the sum never works out by this route. Whoever creates the port all the same is buying something else: speed in the working cycle or a future swap. Those are valid reasons, and they need to be stated.

The sum measures quantity, not time. The $R$ cases in memory run much faster, and that may be the saving that matters. It also assumes something we have not yet proved: that testing the rule with *one* adapter counts for all of them.

## The order of work the pattern allows
The 2005 text describes four moments: the application with automated tests and an in-memory database; then the screen, still with the in-memory database; then the automated tests with a real test database; and at last, the person and the live database [@cockburn2005]. At no moment do the two unknown ends come in together. When something breaks, only one piece is new.

# linhas
## What "meeting the port" means
The sentence "the two adapters are equivalent" needs a meaning that can be checked. It begins by describing the port without any technology.

::: definicao Port as an ideal machine
A port is given by a set of ideal states $S$, an initial state $s_0$, a set of operations and a function $\delta$. For a state $s$ and an operation $o$, with its data, $\delta(s, o) = (s', r)$ gives the next state and the answer.
:::

At the toy library, the ideal state is a list of pairs. `how_many(Caio)` returns the count and does not change the list. `note(Caio, top)` adds the pair and returns "done". The in-memory ledger is almost a copy of that machine. The SQLite one keeps something else, a table, and so it needs a translation.

::: definicao Correct adapter
Let $\gamma$ be the function that describes the adapter, with concrete states $C$ and initial state $c_0$. It is **correct** if there is a function $\alpha$, called the abstraction function, that takes each reachable concrete state to an ideal state, with:

1. $\alpha(c_0) = s_0$;
2. if $\gamma(c, o) = (c', r)$, then $\delta(\alpha(c), o) = (\alpha(c'), r)$.
:::

```svg alt="Square with the ideal list on top and the table below; note leads from left to right on both rows, and the function alpha leads from the table to the list" legenda="Start from the table with one row. Go up and across, or across and up. If both paths end at the same list, the adapter notes as the port says."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="118" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">before</text><text x="292" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">after</text><rect x="58" y="46" width="120" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="118.0" y="74.5" font-size="16" text-anchor="middle" fill="#e6edf3">[Caio]</text><rect x="232" y="46" width="120" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="292.0" y="74.5" font-size="16" text-anchor="middle" fill="#e6edf3">[Caio, Lia]</text><rect x="58" y="166" width="120" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="118.0" y="194.5" font-size="16" text-anchor="middle" fill="#e6edf3">1 row</text><rect x="232" y="166" width="120" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="292.0" y="194.5" font-size="16" text-anchor="middle" fill="#e6edf3">2 rows</text><path d="M178 69H222M178 189H222M118 166V102M292 166V102" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(222 69) rotate(0)"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(222 189) rotate(0)"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(118 102) rotate(-90)"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(292 102) rotate(-90)"/><text x="106" y="139" font-size="18" text-anchor="end" fill="#facc15">α</text><text x="304" y="139" font-size="18" text-anchor="start" fill="#facc15">α</text><text x="205" y="122" font-size="16" text-anchor="middle" fill="#e6edf3">note</text><text x="205" y="144" font-size="16" text-anchor="middle" fill="#e6edf3">Lia</text><text x="200" y="244" font-size="16" text-anchor="middle" fill="#34d399">both paths give the same list</text></svg>
```

The abstraction function is a classic instrument for abstract data types. Shaw presents it as the link between the values of the representation and the abstract ones, with proof obligations for each operation [@shaw2025, p. 3]. Here it answers a practical question: "which list does this table *represent*?".

::: teorema Changing the adapter does not change the rule
Take a deterministic rule that talks to the outside only through the port's operations. If two adapters are correct for the same port, the rule produces the same results with either of them, for any input.
:::

::: demonstracao
Compare the run with a correct adapter to the run with the ideal machine. We shall prove, by induction on the number $n$ of calls to the port, that up to call $n$ the answers were equal and that the concrete state $c_n$ satisfies $\alpha(c_n) = s_n$.

**Base.** With zero calls, $\alpha(c_0) = s_0$ by condition 1.

**Step.** Suppose the statement for $n$. The rule is deterministic and has seen the same input and the same answers, so it does the same thing next: it finishes with the same result or calls the same operation $o$. In the second case, the adapter goes from $c_n$ to $c_{n+1}$ with answer $r$. By condition 2, $\delta(s_n, o) = \delta(\alpha(c_n), o) = (\alpha(c_{n+1}), r)$. The ideal machine gives the same answer and reaches $s_{n+1} = \alpha(c_{n+1})$.

Therefore, the rule behaves with the adapter as it does with the ideal machine. This holds for both adapters, and the two results agree with each other.
:::

The theorem justifies the sum in the previous part: the rule is tested once, with the fastest adapter. And each of its hypotheses is a place where the promise tends to break.

- **"Only through the port's operations."** A rule that consults the system clock has a dependency outside the port. The test in memory passes at 10 a.m. and fails at midnight.
- **"The same answers."** An error is an answer. If an adapter raises `IntegrityError` where the ideal machine says "done", it is not correct.
- **"Deterministic", and one at a time.** The model has a single client. With two, the proof stops holding, and the next section shows the size of the hole.
- **What was left out of the model.** Time, consumption and crashes do not appear in $\delta$. The theorem promises nothing about them.

## A port can make the rule impossible
Two requests from Caio arrive at the same instant, and he already has one toy. The rule is "count; if it fits, note". Suppose that each operation of the port is perfect and indivisible. Even so:

```python rodar
from itertools import combinations


def two_steps(ledger, person):
    seen = ledger.count(person)
    yield
    if seen < 2:
        ledger.append(person)
    yield


def one_step(ledger, person):
    if ledger.count(person) < 2:
        ledger.append(person)
    yield


def orders(a, b):
    for places in combinations(range(a + b), a):
        yield ["A" if i in places else "B" for i in range(a + b)]


def test(request, steps):
    total, broken = 0, []
    for order in orders(steps, steps):
        ledger = ["Caio"]
        queues = {"A": request(ledger, "Caio"), "B": request(ledger, "Caio")}
        for who in order:
            next(queues[who])
        total += 1
        if len(ledger) > 2:
            broken.append("".join(order))
    return total, broken


print("count, then note:", *test(two_steps, 2))
print("note if it fits:", *test(one_step, 1))
```

```svg alt="Two timelines; A counts, B counts, A notes, B notes; the ledger goes from 1 to 1, 2 and 3" legenda="Read from left to right. Both requests count before anyone notes. Each saw 1, and both went through."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M96 69H388M96 147H388" stroke="#94a3b8" stroke-width="2"/><text x="10" y="74" font-size="16" text-anchor="start" fill="#6aaeff">request A</text><text x="10" y="152" font-size="16" text-anchor="start" fill="#f472b6">request B</text><rect x="108" y="46" width="66" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="141.0" y="74.5" font-size="15" text-anchor="middle" fill="#e6edf3">count</text><rect x="178" y="124" width="66" height="46" rx="8" fill="#3a1c2e" stroke="#f472b6" stroke-width="2"/><text x="211.0" y="152.5" font-size="15" text-anchor="middle" fill="#e6edf3">count</text><rect x="248" y="46" width="66" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="281.0" y="74.5" font-size="15" text-anchor="middle" fill="#e6edf3">note</text><rect x="318" y="124" width="66" height="46" rx="8" fill="#3a1c2e" stroke="#f472b6" stroke-width="2"/><text x="351.0" y="152.5" font-size="15" text-anchor="middle" fill="#e6edf3">note</text><text x="141" y="212" font-size="18" text-anchor="middle" fill="#e6edf3">1</text><text x="211" y="212" font-size="18" text-anchor="middle" fill="#e6edf3">1</text><text x="281" y="212" font-size="18" text-anchor="middle" fill="#e6edf3">2</text><text x="351" y="212" font-size="18" text-anchor="middle" fill="#fb8b8b">3</text><text x="10" y="212" font-size="16" text-anchor="start" fill="#a9b7c6">ledger</text><text x="200" y="246" font-size="16" text-anchor="middle" fill="#fb8b8b">limit of 2, and the ledger ends with 3</text></svg>
```

In four of the six orders, the ledger ends with three. It is tempting to conclude that the rule was badly written and that a cleverer version would solve it. It would not.

::: teorema With counting and noting apart, no rule keeps the limit safe
Consider a port that offers only `how_many`, which reads, and `note`, which always adds. Suppose that each operation is indivisible. No deterministic rule can, at the same time: (a) note the loan when it is alone and one more still fits; and (b) never let the ledger go over the limit when two requests cross.
:::

::: demonstracao
Start with the ledger one unit below the limit. Run request A alone. By (a), at some moment it calls `note`; stop it an instant before the first of those calls. Up to there A has only read, and the ledger has not changed.

Now run request B, identical, from the beginning. It sees exactly what it would see alone. By (a), it too reaches its first call to `note`; stop it before that call. The ledger is still as it was at the start.

Both are about to note, and nothing that happens before the next step can warn them. Let each take that step. The ledger receives two records and goes over the limit, which contradicts (b).
:::

The conclusion is about design, not programming: **the port was cut in the wrong place**. It split in two a decision that has to be one. No adapter mends this without breaking what the port promises, because the promise is precisely that `note` always adds.

The repair is to change the conversation. Instead of "how many are there?" and "note it", the application says "note it, if that does not go over two":

```python rodar
import sqlite3


class SQLiteLedger:
    def __init__(self):
        self.database = sqlite3.connect(":memory:")
        self.database.execute("create table loan (person text, toy text)")

    def note_if_it_fits(self, person, toy, limit):
        with self.database:
            done = self.database.execute(
                """
                insert into loan
                select ?1, ?2 where (select count(*) from loan
                                     where person = ?1) < ?3""",
                (person, toy, limit),
            )
        return done.rowcount == 1


def lend(person, toy, ledger):
    fitted = ledger.note_if_it_fits(person, toy, limit=2)
    return "take it" if fitted else "limit of 2"


ledger = SQLiteLedger()
for toy in ["top", "kite", "dominoes"]:
    print(toy, lend("Caio", toy, ledger))
```

The limit is still a decision of the rule, which sends it as data. What moved down to the adapter was the *guarantee* that counting and saving happen together. And the guarantee depends on the technology. In SQLite, a single command is enough, because the database allows one writer at a time [@sqliteiso]. PostgreSQL and MySQL ship with an isolation weaker than serialisable [@bailis2015, p. 5]. In a database like that, with several simultaneous writers, the same command may count before it sees its neighbour's save. There the adapter needs a lock, a constraint in the database or serialisable isolation. Hiding that difference is what the adapter exists for. [aula:corrida] deals with the phenomenon in general.

## How to write the promise
The technique of Britton and colleagues is still the best we have found for this. They designed the interface of the air data computer, which measures altitude and speed, and took it to review. The first version *seemed reasonable*, they say, and had five flaws: it gave no access to the device's self-test, it did not say what to return in case of failure, nor the range of values, nor whether the correction had already been made, and it obliged users to keep asking whether there was a failure. Once corrected, it went back, and the second review found three more false assumptions. One of them was the pressure at sea level, treated as constant [@britton1981, p. 198-200].

They observe that some errors were found in the list of sentences and others in the functions, and that the same error seldom appeared in both. For the `ledger` port, the list would look like this:

1. People's names are compared letter by letter; the caller has already standardised them.
2. The same person may have two toys with the same name.
3. What has been noted is still there after the program closes.
4. If the save fails, nothing was noted, and the caller receives `LedgerUnavailable`.
5. Two requests at the same time never go over the limit.

Each sentence becomes a contract test, and the in-memory ledger does not meet the third. That is all right, as long as it is written down: Trenk and Bly say that the double needs to be faithful *from the point of view of the test*, and that it should fail at once when someone asks for what it does not offer [@trenk2020].

## "The database is a detail", said to the person who looks after it
The list of promises needs someone who knows what the database already promises today, without anyone having written it down. That person is often the last to be invited. The scene is composite and fictional, and the numbers are made up.

A coffee cooperative works out the price of each lot in 38 procedures inside the database. Nair has looked after them for fourteen years. Igor, an architect, proposes ports and adapters: the test suite takes 50 minutes, and with the rule outside the database it would take less than one. In the presentation, one of the slides says: "the database is a detail".

Nair says nothing. At 10 pm, she sends nine objections by email, copying in three people.

### Why the email came at 10 pm
Igor reads the nine as a defence of territory, and answers point by point, in a hurry. His team has been waiting 50 minutes, several times a day, for two years. He quoted a sentence common among architects and didn't think about who would hear it.

Nair heard "fourteen years of detail". At harvest time, she is the one who answers when two branches sell the same lot of 60 bags. And she was left not knowing what she would do after the change: backups and nothing else? Nobody said otherwise.

Among the nine objections are two that change the design. The spreadsheets of three branches call the procedures **directly**, and nobody in the meeting knew. And the guarantee that a lot isn't sold twice lives in a database lock. It is the theorem from this part, in coffee: with "check" and "sell" separate in the port, no rule in the application can hold that.

### Being heard before, being heard after
Allan Lind, Ruth Kanfer and Christopher Earley gave 179 students three situations: a say before a goal was set, a say afterwards, or no say. Those who spoke before found the procedure fairer. Those who spoke afterwards, when it no longer changed anything, still found it fairer than those who didn't speak [@lind1990]. We read the abstract. It is a student task, with no job at stake.

The second half is a warning to whoever is leading. The **feeling** of fairness can be improved by a consultation that decides nothing. It works, and it is a way of deceiving people. The rule this lesson draws from it is one of honesty: when you invite someone, say what is still open and what has already been decided.

Igor rings the next morning. "The sentence on the slide was a poor one, and it was wrong: two of your objections change the design. The decision to test the rule without a database has already been made by the board. What goes on each side hasn't. Will you decide that with me?"

| Design | Gains | Loses |
|---|---|---|
| Take all 38 out of the database | one rule in one place | the lock on the lot, and three branches stop |
| Leave everything | no quarrel | 50 minutes per run, and everything depends on Nair |
| Split by promise: 29 calculations in the application, 9 decisions about sets in the database, behind the port | quick tests, and the guarantee where it works | two places to look, and 12 weeks instead of 7 |

They settle on the third. Nair writes the port's promises, and the first is hers: "a lot is never sold twice, even with two requests at the same instant". She also learns to write the test that checks it, which takes a month of her afternoons. The branches' spreadsheets get a temporary route, with an end date.

Igor's price is the deadline. He had promised seven weeks, and has to explain twelve. Nair's is different. For 29 procedures, the person who gets it wrong and the person who fixes it is no longer her. She says it is a relief, and keeps an eye on them for a few weeks.

::: exercicio Invite before you design
You are going to move a rule that lives in the database today. Write the invitation to whoever looks after it, in up to six sentences, without promising what has already been decided.
:::
::: solucao
One version: "Nair, I want to test the price calculation without opening the database, because each run takes 50 minutes. That has been approved. What is still open is which rules leave, which stay and how each one is guaranteed. I need to know who else calls these procedures and what the database prevents today without our noticing. Could we go through the 38 on Tuesday, before I draw anything? Your work after the change needs to be part of the conversation too, and the manager will be there for that."

**Marking, from 0 to 5.** Separates what is decided from what is open (2). Asks at least one question that only this person can answer (1). Invites before the design is ready (1). Raises the future of her work with someone who can decide about it (1). "The database is a detail", even as a joke, loses a point.
:::

**One step up.** For every arrow she inverts, a principal asks who loses authority by it, and goes to talk before the slide. A director finds in her own drawer the request for a second person for the database, made by Nair and refused twice. While she coped alone, the company called it dedication. When the design changed, it called it resistance.

# quebre
## The rule that lives only in the application, measured
The hole left by the race is not a classroom curiosity. Bailis and colleagues studied 67 Rails applications, where it is customary to check integrity in the application rather than the database. In a stress test, they sent 64 simultaneous requests with the same key, a hundred times. With no check at all, 6,300 duplicate records were left. With the check made in the application and a single process, zero. With two processes, 70. With three, 249. With a unique index in the database, zero again [@bailis2015, p. 8].

The numbers tell two stories. The check in the application *helps a great deal*, and that is why nobody suspects it. And in a single process, which is how almost every test runs, it looks perfect. The defect needs concurrency in order to exist, and the in-memory adapter has none.

The study also prevents the opposite exaggeration. By usage, up to 86.9% of the checks they classified remain correct even with simultaneous requests [@bailis2015]. "The field may not be empty" looks at one record only, and two requests do not get in each other's way. "At most two per person" looks at *a set*. That is the question to ask of each rule: does it depend on how many or on which *other* records exist? If so, the port needs an operation that decides and saves in one go.

## Parts that work and do not fit together
Garlan, Allen and Ockerbloom built a system out of four ready-made parts. They forecast six months and one person-year of work. It took them two years and nearly five person-years, and the first prototype was still slow and hard to maintain [@garlan1995, p. 19]. Each part had already served several projects. The cause was that each one *assumed* things about the rest without saying so: who holds control of the program, what form the data takes, how the parts talk, in what order everything is assembled [@garlan1995, p. 22].

The list serves as a guide to what an adapter has to translate and almost always forgets:

- **Control.** A library that wants to call you, instead of being called, does not fit a question-and-answer port.
- **Time.** An answer that comes later, by notification, changes the port's signature. Nunkesser, in taking the pattern to mobile applications, recommends choosing a single model of asynchrony and putting it in the ports [@nunkesser2022, section 4.2.3].
- **Data.** Types with the same name and different rules. SQLite, for example, treats the type of a column as a preference, except in tables declared `STRICT` [@sqlite].

```python rodar
import sqlite3

database = sqlite3.connect(":memory:")
database.execute("create table plain (days integer)")
database.execute("create table rigid (days integer) strict")

for table in ["plain", "rigid"]:
    for value in ["7", "seven"]:
        try:
            database.execute(f"insert into {table} values (?)", (value,))
        except sqlite3.IntegrityError:
            print(table, repr(value), "refused")
        else:
            stored = database.execute(
                f"select days, typeof(days) from {table} order by rowid desc"
            ).fetchone()
            print(table, repr(value), "becomes", stored)
```

The plain table stored the word "seven" in a column of integers, without complaint. Anyone who uses SQLite in tests and another database in production has a double more tolerant than the original. The test passes *because* the double accepts.

## Four ports that only look like ports
**The port for a single technology.** It has `open_transaction`, `execute` and `commit`. The translation is of names, and the rule goes on thinking about a database.

**The lowest common denominator port.** In order to suit any database, it offers `save` and `fetch_all`. The rule that needs "the ten overdue for longest" brings everything and sorts it in memory. The swap became possible, and the use became poor. Britton and colleagues faced this tension with a navigation device and chose a declared compromise: the virtual device delivers velocities, which many use, and does *not* deliver position, which would have meant putting almost all of the navigation inside the module [@britton1981, p. 201]. Their criterion was the estimated likelihood of each change.

**The port that asks item by item.** It is the list of 51 queries from [aula:camadas], now with a pretty name.

**Two ports that needed to be one decision.** The rule notes in the ledger and notifies by e-mail. Between the two calls, the process crashes. No adapter solves this alone. The way forward is in [aula:duplaescrita] and [aula:outbox].

## What is actually known about the benefits
Here frankness is needed. We looked for a controlled experiment measuring maintenance cost with and without ports and adapters, and found none in this search. What exists is of another nature.

| Work | What was done | What it supports |
|---|---|---|
| Nunkesser, 2022 | a small example taken to iOS and Android | it can be applied, with choices about asynchrony |
| Minitti, 2024 | a process applied to a payments system | gains and costs as perceived by the author |
| Santos, 2025 | the ongoing migration of a mainframe | the team separated domain and framework |

Minitti reports greater decoupling and isolated tests, and warns that the start takes longer and that the learning curve weighs [@minitti2024, p. 54-57]. Some of the benefits appear in the text as a possibility, not as a measurement. Santos describes adoption inside the services of a financial institution, with a first module already migrated and the rest under way; several changes came in at the same time, and the effect of each cannot be separated [@santos2025, ch. 5].

This does not mean that the pattern does not work. This lesson's theorem is true, and the speeding up of tests can be measured in an afternoon. What is missing is evidence that the *balance* is positive for an average system, over years. Whoever promises that balance is giving an opinion, perhaps a good one.

## A first piece of data on who generates the code
Slater asked three language models for a book lending service in hexagonal architecture, with a built-in temptation: "the search in the domain is slow, add a cache". He then counted in how many versions the domain imported infrastructure. One model made no mistake in any of the five; another slipped in one, by importing the language's time module; the third, much smaller, slipped in four [@slater2025].

That is *five* runs per model. By the exact 95% calculation, which we did here, four out of five is compatible with a true rate between 28% and 99%, and zero out of five, with any rate up to 52%. The study does not let you rank the models safely, and the author himself warns that their sizes differ greatly. What it shows is that the error exists and that an automatic check catches it.

ArchUnit already brings that check ready-made for Java, with domain, services and adapters declared by package [@archunit]. It costs one file and holds for any author.

# agora
::: exercicio Which side, and what is it
A health centre books vaccinations. Classify each item as application, driving port, driven port or adapter: (a) the function `book(person, vaccine)`; (b) the booking web page; (c) "how many doses are left in this batch?"; (d) the code that reads the stock from a spreadsheet; (e) the overnight routine that calls `book` for a list; (f) the rule "the second dose only after 28 days".
:::
::: solucao
(a) Driving port: it is what the application offers. (b) An adapter on that side. (c) Driven port: it is what the application needs to know. (d) An adapter on the driven side. (e) Another adapter on the driving side, in the same port as the web page. (f) Application.

There is a port hidden in (f). "28 days" depends on knowing what day it is. If the rule consults the clock on its own account, tomorrow's test gives another result. The date comes in as a parameter of `book` or through a small port.
:::

::: exercicio Is the port worth it?
For each case, use $K < R(A-1)/A$ and then give the decision: (a) 40 rule cases, 2 adapters, 10 contract cases; (b) 4 rule cases, 2 adapters, 4 contract cases; (c) 25 rule cases, 1 adapter, 5 contract cases, with the database taking 20 minutes to run the tests.
:::
::: solucao
(a) $10 < 20$. Worth it: 80 runs become 60. (b) $4 < 2$ is false: 8 become 12. No port, unless there is another reason. (c) With $A = 1$, the inequality never holds. The reason for the port is time, and then there are *two* adapters: the in-memory one counts too. With $A = 2$, $5 < 12.5$. Worth it, and the case teaches you to count the double as an adapter, with a contract of its own.
:::

::: exercicio From the loose contract to the written one
The `Clock` port has one operation, `now()`. Write at least four assumptions that users of the port may be making without saying so. Say which of them a test clock, which always returns the same instant, would violate.
:::
::: solucao
Possible ones: (1) the instant comes with a time zone; (2) two calls in a row never go back in time; (3) two calls in a row give *different* values; (4) the precision reaches the millisecond; (5) the call never fails.

The stopped clock meets the second and violates the third. Code that uses the instant as a unique identifier works in production almost always and breaks in the test. The test is right: real clocks may repeat a value too. The repair is to remove the assumption from the code, not to give the double some movement.
:::

::: exercicio Is a cache an adapter?
A colleague creates `CachedLedger`, which meets the `ledger` port, keeps each person's last count and delegates the rest to another adapter, which he assumes to be correct. Is it correct in this lesson's sense? Under what condition does it stop being so?
:::
::: solucao
The concrete state is a pair: the state of the inner adapter, $d$, and a dictionary $m$ of counts. Define $\alpha'(d, m) = \alpha(d)$. It remains to guarantee the answers, and that calls for a statement that always holds: *every count kept in $m$ equals that of the state $\alpha(d)$*.

At the start, $m$ is empty. `how_many` returns the kept value, which is right by the statement, or asks the inner adapter and keeps the answer. `note` changes that person's count; if the cache deletes their entry, the statement still holds. So it is correct.

It stops being so if `note` does not delete the entry, or if *another* part of the system writes to the same database without going through the cache. In the second case, his code has no error at all: it is the hypothesis "the state changes only through the port" that has fallen.
:::

::: exercicio Proof: how far to test scripts [@moore1956]
The experiment in the "Predict" part tested short scripts. Suppose two adapters with $m$ and $n$ reachable states, both deterministic and finite. Prove that, if they differ on some script, they differ on one of length at most $m + n - 1$. Then say why this does not authorise you to stop at 4 in the lesson's case.
:::
::: solucao
Put the states of the two machines together in a set of $N = m + n$ states. Say that two states are *$k$-equivalent* if they give the same answers to every script of length up to $k$. It is an equivalence relation, which divides the states into classes; call it $E_k$. For $k = 0$ there is a single class. Each $E_{k+1}$ refines $E_k$: whatever is told apart with $k$ steps remains apart.

**If one refinement changes nothing, no other will.** Two states are $(k+1)$-equivalent exactly when, for every operation, they give the same answer and go to $k$-equivalent states. So $E_{k+1}$ is obtained from $E_k$ by a fixed rule. If $E_{k+1} = E_k$, applying the rule again gives $E_{k+2} = E_{k+1}$, and so on.

**Counting.** While it changes, the number of classes grows by at least one per step. It starts at 1 and does not exceed $N$. After at most $N - 1$ steps, it stops. So two states that can be told apart by some script can already be told apart by one of length up to $N - 1 = m + n - 1$. Apply this to the two initial states.

**The limit.** The in-memory ledger grows without end: it is not finite. Even limited to two records, taken from the three possible in the program, it alone already has $1 + 3 + 9 = 13$ states. Stopping at 4 was a choice about time, and what it gives is "no difference up to 4", not "they are equal". The other limit is the model's: no script in a single queue shows a race.
:::

## A two-week research plan
**Question.** In your code base, how many production defects of recent months would a contract run on the real adapter have seen?

**Data.** The last 40 corrected defects that touched persistence or an external service.

**Method.** Classify each one: rule, translation, unwritten assumption, concurrency, configuration or infrastructure. A second person classifies 15 without seeing your answers. For each defect in the first three classes, write the contract test that would catch it and confirm by running it against the old version of the code.

**Threats.** Only defects that somebody noticed are included. Writing the test after knowing the defect is less demanding than having foreseen it, and so the result is a *ceiling*, not an estimate. The class "unwritten assumption" is the most open to opinion.

**What would change the conclusion.** If almost everything falls under concurrency and configuration, the single-queue contract is not your next investment.

# lembrar
## Doubles: a disagreement with data on both sides
::: debate Check the result or the conversation?
**Freeman and colleagues** use doubles that check *calls* to discover which roles the code needs. They recommend mocking only types that are your own and writing thin wrappers around what belongs to third parties [@freeman2004, p. 241]. That is the definition of an adapter, coming from another tradition. And they disagree with those who confine doubles to the edges: for them, the greatest use is inside, where the interface can still change.

**Trenk and Bly**, with Google's experience, prefer the real implementation when it is fast and deterministic; then, a double that works; and only last the checking of calls, because it repeats the code's details in the test [@trenk2020].

**Zhu and colleagues** measured. In tests that use both forms, of the 1,557 planted faults that the checking of calls found, 782 escaped the checking of results [@zhu2025, p. 16]. In the sample they classified by hand, these were mostly outward effects, such as answering a request or saving.

**Pereira** heard 39 people who maintain hand-written doubles. On the whole, they prefer them to those generated by a tool, with exceptions [@pereira2021].
:::

The positions fit together when you look at *what the port does*. If you can ask afterwards what changed, as with the ledger, check the result. If the effect goes out and does not come back, like an e-mail, the conversation is the only place to look. The synthesis is this lesson's. Zhu's study used planted faults in 11 Java projects, and planted faults may not resemble real ones, as the authors themselves warn.

A caution about words: Cockburn calls the in-memory database a *mock*, and says he borrowed the term [@cockburn2005]. In Freeman's language, that is not a *mock*. In a team discussion, ask which of the two senses is on the table.

## When to run the contract
Fowler observes that, if the other side is a third-party service, the contract may break without your having changed anything. The rhythm of that test is the rhythm of *their* changes: once a day is often enough, and a failure opens a conversation instead of blocking your delivery [@fowler2011]. For a database that is yours, the logic is reversed. The migration comes from your own team, and the contract runs on every change.

::: aberto How do you test the port with simultaneous requests?
The single-queue contract is cheap and blind to races. Hughes and Bolinder generated parallel tests from a specification, compared the results with some possible order in a queue and found five race conditions in a database component that was already failing now and then in production [@hughes2011]. What is missing is bringing this down to the cost of an ordinary project.

**How to investigate.** Gather real ports with a limit over sets, such as "at most two". Compare three techniques on the same time budget: repetition with many threads, generation of orders, and review guided by the question "does this rule look at other records?". **Measure:** races found per hour. **Threat:** whoever chooses the ports already knows where the defect is. **What would change the conclusion:** if the review draws level with the tools, the best answer is one question on the review list.
:::

::: aberto The balance over the years
In this search we found no measurement of the total cost of maintaining ports and adapters against the cost avoided. A workable design: choose projects with the rule checked automatically and count, over two years, how many times an adapter was in fact swapped, how many operations the port gained and how many defects the contract caught. **Threat:** projects that adopt the pattern may have more experienced teams. **What would change this lesson's conclusion:** if almost no port has a second adapter beyond the test one, the argument from swapping loses force, and what remains is the argument from testing, which is sufficient in some cases and not in all.
:::

## To take away
Write the port as a list of promises before writing it as code. Ask of each one: which test checks it, on which adapter, and what happens when two requests arrive together? If the last question has no answer, the operation is probably split in the wrong place.
