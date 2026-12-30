# ideia
## A default is what happens when nobody decides
The lesson's sentence has two halves, and the second is in charge: **until someone authorises it**. Nobody is saying that production does not change. It says what holds in the minutes when nobody thought about it, which are almost all of them.

::: definicao Read by default
An environment is **read by default** when every identity people use from day to day can query and cannot change, and when changing requires a separate act, which names who, what, why and until when.
:::

Each piece of the definition rules out a common arrangement. "Every identity from day to day" rules out the team where three long-serving people have permanent write access. "Cannot" rules out the agreement not to touch. "Separate act" rules out the "edit mode" button that is always on. "Until when" rules out the March authorisation that is still valid in December.

The lesson [aula:menorpriv] deals with shrinking permissions that already exist. This one deals with a single boundary, the most important of all for those who operate systems: the one between **looking** and **touching**.

## Why between reading and writing
There are many possible boundaries. Why this one? In 1987, David Clark and David Wilson wrote the paper that explains it. The computer security of the time came from the military, and the military question was who may **read**. The two argued that in companies the main question is another: how to stop data from being changed wrongly, by mistake or by fraud, including by people who are authorised [@clark1987, p. A-1-6].

They took the answer from accounting, which is a good deal older than the computer. There are two mechanisms [@clark1987, p. A-1-7].

- **The well-formed transaction.** Nobody changes data freely. They change it through operations that preserve consistency, and everything is written down. The ledger was filled in with ink, and a mistake was corrected with another line, never with an eraser.
- **Separation of duty.** The operation is divided, and each part belongs to one person. Whoever authorises the purchase does not record the arrival, and does not pay.

The authors state a rule that many technology teams know without knowing where it came from: whoever creates an operation that changes data may not be the one who runs it, at least **against production data** [@clark1987, p. A-1-8]. It is this lesson's sentence, almost forty years earlier.

Notice the consequence. In the military model, whoever may write to a piece of data writes whatever they like in it. In the commercial model, a person is not given a right over the data. They are given the right to run certain programs on it [@clark1987, p. A-1-8]. Write access to the database, with an open command line, is the first model. A "move work to another room" button, which asks for the old room and the new one, is the second. Keep the difference in mind, because half the lesson lives in it.

## Two keys, and the reason almost nobody quotes
The second person comes from another principle. Saltzer and Schroeder, in 1975, recommended mechanisms that need two keys, and credited the observation to Roger Needham. Their reason is precise: once the keys are separated, **no single accident, deception or breach of trust** compromises what is protected [@saltzer1975].

The word "single" carries the condition. Two keys in the same pocket are one key. Two people who look at the same screen, with the same haste and the same explanation given by the first, come close to that. The section "Break it on purpose" shows what medicine has measured on this point, and the result is uncomfortable.

The NIST standard separates the two ideas, and it is worth doing the same. AC-6(2) asks those with power to use **another account** for ordinary tasks: one person, two identities. AC-5 asks for duties to sit with **different people** [@nist80053, p. 36-37]. The first protects from slips and from a stolen credential. The second also protects from someone acting alone with bad intent. You can have one without the other, and small teams start with the first.

## Three things with the same name
"Read-only" appears on screens, in manuals and in contracts with very different meanings. The question that tells them apart is: **who can switch it off?**

| kind | example | who switches it off | what it protects against |
|---|---|---|---|
| **notice** | red banner, "careful: production" | anyone, without noticing | almost nothing after the second week |
| **mode** | session opened in read mode | the same person, with one command | slips |
| **identity** | user who received only the right to query | another person, with another credential | slips and a stolen credential |

The difference between the second and third rows has an exact form, which holds for any lock.

::: teorema A lock you can open yourself is no barrier to you
Let $A$ be the set of actions an identity can perform, and suppose that one of them, $d$, switches off the lock. Then every action that would be possible without the lock is possible with it, in one more step.
:::

::: demonstracao
Let $x$ be an action that only the lock prevents. The identity performs $d$, which is in $A$ by assumption. The lock no longer exists. Now $x$ is allowed, and the identity performs it. The sequence "$d$, then $x$" reaches the same state that $x$ alone would reach.
:::

The theorem does not say that the mode is useless. Nobody types $d$ by accident. Against a slip, one more step is excellent protection. Against a stolen credential or a faulty program that insists, it is nothing. The PostgreSQL team answered a question like this in 2007, without hedging: setting the session to read by default is "completely insecure" as a control, because the person changes the value with one command [@lane2007].

## What a separate identity guarantees, and on what condition
Now the good side. If the query identity received only operations that change nothing, you can prove that it changes nothing, however many commands it runs.

::: teorema Reading plus reading is still reading
Let $R$ be a set of operations such that none of them changes the state of the system. Then no finite sequence of operations from $R$ changes the state.
:::

::: demonstracao
By induction on the length of the sequence. An empty sequence changes nothing. If a sequence of $n$ operations left state $s$ intact, the next operation starts from $s$ and, by assumption, ends in $s$. So the sequence of $n+1$ also changes nothing.
:::

It is the same reasoning Clark and Wilson use for well-formed transactions, with "does not change" replaced by "preserves validity" [@clark1987, p. A-1-11]. The proof fits in four lines, and all the work is in the assumption: **none of them changes the state**. In a real database, that phrase hides traps. A query may call a function that writes. A table created tomorrow may be born open. The section "Line by line" goes through the list.

The assumption also marks the boundary. The theorem speaks of the state of the system. It does not speak of what the person **takes away** in memory, or of the weight a query puts on the server. We will come back to both.

## What stays with the neighbouring lessons
How Kubernetes, the cloud and the pipeline write these identities is in [aula:rbac8s], [aula:awsiam] and [aula:oidc]. The trail that proves who changed what belongs to [aula:iacbanco]. Masking what is read is in [aula:protecao]. Emergency access was covered in [aula:menorpriv], and here we only connect to it.

# imagine
## In the museum, the rope holds nobody back
**Where it is right.** The conservator is the same person on both days. The museum has not changed its mind about her. What changed is what she came to do, and each purpose has its own procedure. That is exactly what two identities say: write access is not a compliment, and read access is not a sign of distrust.

**Where it misleads.** The museum's rope is a **notice**. Anyone who wants to can duck under it. It works because people are watching, and because almost nobody wants to. The read identity looks like a rope and is a glass case. Swapping one for the other is the most common mistake in this lesson, and in conversation both are called "read-only".

**What it hides.** In the museum, looking costs the painting nothing. In a database, looking has weight: one enormous query slows everybody down. And looking also takes away. Whoever photographs a canvas does not damage it, but whoever copies the visitors' register has caused an incident without touching a single row.

# preveja
## "We are careful" has an expiry date
Every team with permanent write access tells the same story: it has never been a problem. Suppose that each command run in production has a small chance of going badly wrong. How long does the care last?

```python rodar
def some_slip(chance, commands):
    return 1 - (1 - chance) ** commands


print("commands  1 in 1,000  1 in 10,000")
for commands in [100, 1000, 5000]:
    a = some_slip(1 / 1000, commands)
    b = some_slip(1 / 10000, commands)
    print(f"{commands:8} {a:11.0%} {b:12.0%}")
```

The chances are invented, and the sum assumes that the commands are independent. The shape does not depend on that. A person who slips once in ten thousand is extraordinary. Ten people like that, with two commands each per working day, pass five thousand commands in a year. The chance of at least one disaster is close to four in ten.

"It has never been a problem" is compatible with that. It is the same trap of silence that the lesson [aula:menorpriv] measured with the rule of three. The read identity changes the sum by another route: instead of lowering the chance of a slip, it lowers the **number of commands that can go wrong**. If nine in ten commands are queries, and queries run without being able to write, exposure falls tenfold without asking anyone to pay more attention.

## Those who slip are those who know
The next prediction is that the danger lies with beginners. Research on error says otherwise.

Donald Norman studied a class of failure he called a **slip**: the intention was right, and the result did not match it. In a 1983 paper he drew design rules from that analysis, to reduce both the occurrence of the error and its effects, and noted that many systems invite slips [@norman1983]. Two kinds from his list matter here: doing the right action on the wrong object, and the **mode error**, in which the action would be right in one situation and is done in another [@nascimento2009, p. 7]. Typing a clean-up command in the production terminal, thinking it was the test one, is both at once.

Slips belong to people with practice. The hand does by itself what it has done a thousand times.

A Brazilian thesis shows this in a place that has nothing to do with office computers. José Alves do Nascimento Neto, at the Federal University of Campina Grande, studied ten years of failure reports from the substations of an electricity company. He picked out 35 stoppages that involved an operating error. In **15 of them**, the person carried out the **right procedure on the wrong object**: the switch beside it, the neighbouring panel [@nascimento2009, p. 2, 66]. It was the most frequent kind of failure in execution.

```svg alt="Thirty-five circles, one per stoppage. Fifteen are yellow: right action on the wrong object. Twenty are grey: other failures" legenda="Each circle is a stoppage in substations, over ten years of reports. Data from Nascimento Neto, 2009."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">35 stoppages with an operating error</text><circle cx="38" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="67.4" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="96.8" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126.2" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="155.6" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="185" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="214.4" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="243.8" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="273.2" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="302.6" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="332" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="361.4" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="38" cy="84" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="67.4" cy="84" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="96.8" cy="84" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126.2" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="155.6" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="185" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="214.4" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="243.8" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="273.2" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="302.6" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="332" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="361.4" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="38" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="67.4" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="96.8" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="126.2" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="155.6" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="185" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="214.4" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="243.8" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="273.2" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="302.6" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="332" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="36" cy="154" r="8" fill="#facc15"/><text x="52" y="159" font-size="15" text-anchor="start" fill="#facc15">15: right action on the wrong object</text><circle cx="36" cy="182" r="8" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="187" font-size="15" text-anchor="start" fill="#a9b7c6">20: other failures or another stage</text></svg>
```

The same thesis leaves a warning for anyone who thinks of solving this with signs. The site already used tape, cards and barriers. The author notes that putting up a sign is also a task, and that one can put the sign on the wrong panel. He also notes that the highlight loses its force over time and comes to be ignored [@nascimento2009, p. 67]. The same goes for the red banner at the top of the terminal.

The same author tested the remedy, and the result deserves more attention than the remedy itself. In a simulator, the substation's operators carried out procedures with and without help: highlighted panels, lit switches and a script that moved forward step by step. Adding up the thesis's table of errors gives **seven with help and seven without**. The author separates them by type of task and points to a gain in two: complex tasks done all the time and simple ones done seldom. In tasks that were complex **and** rare, there was no gain [@nascimento2009, p. 105-106].

With seven errors on each side, nobody proves anything, either for or against. The addition is ours. What is uncomfortable is where the gain was missing. A complex and rare task is a description of an incident in the small hours. If your protection depends on the person seeing a highlight, count on it less on that very day.

## The experienced do what is hardest
There is also an experiment with computers. Kiran Nagaraja and colleagues set up an auction service, called in 21 people of varying levels and gave them maintenance and repair tasks. In 43 sessions, they observed **42 mistakes** [@nagaraja2004]. The most experienced people made mistakes in a considerable share of their sessions, and the authors explain: almost all the hardest tasks went to them.

That is what happens in real work. The dangerous command, at two in the morning, goes to the hands of whoever knows. Trusting production "only to the seniors" concentrates the risk instead of removing it.

The study has limits. The service was in a laboratory, the tasks were chosen and the group was small. It does not measure how often people slip. It shows **who** slips and **at what**, and in that it goes against intuition.

# rodar
## Four doors to the same file
The lesson's program showed one refusal. This one shows four attempts on the same file, in order of strength. Before running it, bet on which of them change the data.

```python rodar
import sqlite3


def attempt(name, db, command):
    try:
        with db:
            db.execute(command)
        print(f"{name}: written")
    except sqlite3.Error as error:
        print(f"{name}: {error}")


owner = sqlite3.connect("collection.db")
with owner:
    owner.execute("create table works (id integer, room text)")
    owner.execute("insert into works values (1, 'A')")
CHANGE = "update works set room = 'B' where id = 1"

notice = sqlite3.connect("collection.db")
notice.execute("pragma query_only = on")
attempt("1. query mode", notice, CHANGE)
notice.execute("pragma query_only = off")
attempt("2. mode switched off by the user", notice, CHANGE)

door = sqlite3.connect("file:collection.db?mode=ro", uri=True)
door.execute("pragma query_only = off")
attempt("3. read-only connection", door, CHANGE)
door.execute("attach 'collection.db' as back")
attempt(
    "4. the same file, by another entrance", door, "update back.works set room = 'C' where id = 1"
)
print("room of work 1:", owner.execute("select room from works").fetchone()[0])
```

**The first refuses, and the second writes.** SQLite's query mode prevents changes and can be switched off by whoever is in the session. The documentation warns that, with it on, the database is "not truly" read-only [@sqlitepragma]. It is the theorem of the lock, in two lines.

**The third refuses, even with the mode off.** The connection was born unable to write to that file.

**The fourth writes.** The same file, attached through another entrance in the same session, was opened for writing. The documentation says that the choice of "read-only" is not carried over to databases attached later [@sqliteuri]. Whoever controls the connection controls how it is opened.

The conclusion is not that SQLite has a fault. It has no users: it is a library inside your program, and a program does not protect itself from itself. The short part of the lesson uses `mode=ro` to show the refusal without installing anything, and it protects very well against the `DELETE` in the wrong window. For a real barrier, the decision has to live **on the other side**: in the file's permission, which belongs to the operating system, or in a database server, which checks who is asking.

```svg alt="At the top, command and lock sit in the same box, with the data outside: the user can open the lock too. Below, the lock sits in the box with the data, apart from the command: the user can only ask" legenda="Look for the box that holds the lock. If it is the command's box, the lock is a mode. If it is the data's box, it is a barrier."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">the lock lives in your program</text><rect x="14" y="36" width="250" height="76" rx="9" fill="#2b1a1f" stroke="#fb8b8b" stroke-width="2"/><rect x="28" y="52" width="92" height="44" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="74" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">command</text><rect x="160" y="52" width="90" height="44" rx="9" fill="#3b1d22" stroke="#fb8b8b" stroke-width="2"/><text x="205" y="79" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">lock</text><path d="M122 74L149.0 74.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M158 74L149.0 68.5L149.0 79.5z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M122 74L158 74"/></circle><path d="M266 74L297.0 74.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M306 74L297.0 68.5L297.0 79.5z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 74L306 74"/></circle><rect x="308" y="48" width="80" height="52" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="348" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">data</text><text x="139" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">the user can open it too</text><path d="M10 146H390" stroke="#334155" stroke-width="2"/><text x="14" y="172" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">the lock lives on the other side</text><rect x="14" y="186" width="120" height="70" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="74" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">command</text><path d="M136 221L167.0 221.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M176 221L167.0 215.5L167.0 226.5z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M136 221L176 221"/></circle><rect x="178" y="184" width="212" height="74" rx="9" fill="#142a24" stroke="#34d399" stroke-width="2"/><rect x="192" y="199" width="86" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="235" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">lock</text><path d="M280 221L295.0 221.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M304 221L295.0 215.5L295.0 226.5z" fill="#34d399"/><rect x="306" y="199" width="72" height="44" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="342" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">data</text><text x="200" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">the user can only ask</text></svg>
```

## The request that is good for one thing only
Suppose the barrier is in place. A legitimate request arrives, and someone is given write access for an hour. During that hour, the person can do anything. The approval said "you may move work 3 to another room", and the credential says "you may change the museum".

The lesson's fix counted the rows. You can go further and tie the approval to the **content**. The request is a closed document. The approver receives the document and returns a seal, worked out from every letter of it. The execution checks the seal.

```python rodar
import hashlib, json, sqlite3

db = sqlite3.connect(":memory:")
with db:
    db.execute("create table works (id integer, room text)")
    db.executemany("insert into works values (?, ?)", [(1, "A"), (2, "A"), (3, "B")])


def digest(request):
    text = json.dumps(request, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def run(request, approved, minute, expires):
    if digest(request) != approved:
        return "refused: this is not what was approved"
    if minute >= expires:
        return "refused: the approval has expired"
    try:
        with db:
            for number, before, after in request["changes"]:
                changed = db.execute(
                    "update works set room = ? where id = ? and room = ?", (after, number, before)
                ).rowcount
                if changed != 1:
                    raise ValueError(f"work {number} is not in {before}")
    except ValueError as error:
        return f"undone: {error}"
    return "done"


right = {"reason": "building work", "changes": [[3, "B", "C"]]}
seal = digest(right)
swapped = {"reason": "building work", "changes": [[1, "A", "C"]]}
print(run(swapped, seal, 10, 60))
print(run(right, seal, 75, 60))
print(run(right, seal, 10, 60))
print(run(right, seal, 11, 60))
print(db.execute("select * from works").fetchall())
```

```svg alt="The request goes to a rehearsal that shows one work, then gets a seal from the approver. On execution the seal is checked: if it matches, it runs once; if not, it refuses" legenda="Follow from left to right and then down. What was shown, what was approved and what runs are the same text."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="12" y="28" width="112" height="62" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="68" y="54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">request</text><text x="68" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">from B to C</text><rect x="144" y="28" width="112" height="62" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="54" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">rehearsal</text><text x="200" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">shows 1 work</text><rect x="276" y="28" width="112" height="62" rx="9" fill="#2c1f40" stroke="#c084fc" stroke-width="2"/><text x="332" y="54" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">seal</text><text x="332" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">Davi approves</text><path d="M126 59L133.0 59.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M142 59L133.0 53.5L133.0 64.5z" fill="#6aaeff"/><path d="M258 59L265.0 59.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M274 59L265.0 53.5L265.0 64.5z" fill="#facc15"/><path d="M332 92V122H206" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M200 136l-6 -11h12z" fill="#c084fc"/><path d="M206 122H200V127" stroke="#c084fc" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M332 92V122H200V134"/></circle><rect x="96" y="138" width="208" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="169" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">does the seal match?</text><path d="M140 190L103.3 216.7" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M96 222L106.5 221.2L100.0 212.3z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 190L96 222"/></circle><text x="94" y="212" font-size="15" text-anchor="end" fill="#34d399">yes</text><rect x="20" y="224" width="150" height="40" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="95" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">runs once</text><path d="M260 190L296.7 216.7" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M304 222L300.0 212.3L293.5 221.2z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M260 190L304 222"/></circle><text x="306" y="212" font-size="15" text-anchor="start" fill="#fb8b8b">no</text><rect x="230" y="224" width="150" height="40" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="305" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">refuses</text></svg>
```

Read the four answers.

1. A request different from the approved one is refused, even if the person, the time and the reason are the same.
2. The right request, after the deadline, is refused.
3. The right request, at the right time, is carried out.
4. The **same** request, repeated a minute later, is undone: work 3 is no longer in B.

The fourth case did not cost one extra line. It comes from the request stating the value **before**, and not only the one after. If someone else changed the work in the meantime, the correction also stops, and it is right to stop, because the approver was looking at a state that no longer exists.

::: teorema What runs is what was approved
If the execution runs request $q$ only when $h(q) = a$, where $a$ is the seal returned by whoever approved $p$, and if $h$ does not give the same seal to two different requests, then $q = p$.
:::

::: demonstracao
The approved seal is $a = h(p)$. The execution requires $h(q) = a$, so $h(q) = h(p)$. Since $h$ does not repeat a seal between different requests, $q = p$.
:::

Two caveats. The example cuts the seal to 12 letters so that it fits on the screen. A real system uses the whole seal, because the assumption "does not repeat" depends on its length. And the seal does not say **who** approved: that has to come from the platform, and never from a field the requester fills in, as the lesson has already warned.

This is the spirit of Clark and Wilson's well-formed transaction. The person was not given the right to write to the table. They were given the right to carry out **this** change.

## Counting is not checking
The rule of stating the size of the change catches the `UPDATE` with no `WHERE`. What does it miss?

```python rodar
things = {101: "app", 102: "app", 901: "customer", 902: "customer"}


def delete(items, expected, kind=None):
    found = [n for n in items if n in things]
    if len(found) != expected:
        return "stopped: different quantity"
    for n in found:
        if kind and things[n] != kind:
            return f"stopped: {n} is a {things[n]}"
    return f"would delete {len(found)}: " + ", ".join(sorted({things[n] for n in found}))


right, swapped = [101, 102], [901, 902]
print("right list, count only:  ", delete(right, 2))
print("swapped list, count only:", delete(swapped, 2))
print("swapped list, with kind: ", delete(swapped, 2, "app"))
```

The swapped list has the same length as the right one, and every number exists. The count approves. What changed was the **kind** of thing: the numbers belonged to whole customers, and not to an app installed on their sites.

The example looks silly until you learn that it happened, in April 2022, with 883 items. The story is in "Break it on purpose". For now, keep the rule: a well-written request says **how many**, **of what kind** and **what they were like before**.

::: exemplo What each check catches
Count: a forgotten filter, a filter that is too wide. Kind: the wrong list, the wrong column. Value before: the wrong row, a repeated request, a change that arrived late. None of the three: the wrong reason. If work 3 should not change rooms, all three approve, and only a person who knows the museum notices.
:::

## How many people on the rota
Reading by default creates a dependency: someone has to authorise. If nobody answers, the protection becomes a stoppage. The sum for setting up the rota is short.

```python rodar
def someone_answers(chance, people):
    return 1 - (1 - chance) ** people


for chance in [0.5, 0.7, 0.9]:
    row = [f"{someone_answers(chance, k):6.1%}" for k in [1, 2, 3, 4]]
    print(f"each one answers {chance:.0%}:", *row)
```

If each person answers seven times in ten, one alone leaves three requests in ten without a reply. With three on the list, fewer than three in a hundred are left. The sum assumes that absences are independent, and they are not: a bank holiday, the office party and a phone outage take everybody out together. That is why the list should cross teams, and why the emergency access exists.

The cost shows up on the other side. Each person on the rota is woken by requests that are not theirs. If there are many requests in the small hours, a longer rota spreads the tiredness. The number to look at first is another one: **how many requests needed to exist?**

## When the second person pays for themselves
Approval costs. The second person stops what they are doing, understands, answers and takes time to get back. When is that worth it?

Let $p$ be the chance that a request has an error, $q$ the chance that the second person catches it, $L$ the damage from an error in production and $w$ the cost of an approval, counting the wait.

::: teorema The sum for the second key
Requiring approval lowers the expected cost if, and only if, $p\,q\,L > w$.
:::

::: demonstracao
Without approval, the expected cost per request is $pL$. With it, it is $w + p(1-q)L$. The difference, $pL - w - p(1-q)L$, equals $p\,q\,L - w$. It is positive exactly under the condition stated.
:::

The formula is short and changes the conversation, because it puts the quality of the check, $q$, as a multiplier of everything. With $p = 2\%$, damage of 5,000 and an approval that costs 20, a second person who catches nine errors in ten saves $0.02 \times 0.9 \times 5{,}000 = 90$, and pays for themselves with room to spare. One who catches one in ten saves 10, and costs twice that. The same process, on the same form, is worth having or not depending on what the person **sees** when approving.

It also shows that treating every request the same is wrong. Moving one work to another room and deleting a collection have very different $L$. Approval for the second, a log for the first. The numbers are invented, and $L$ is hard to estimate. The order of magnitude usually decides.

## A gap between ordering and happening
Not every protection needs another person. Many slips are noticed by whoever made them, within seconds. The engineer in the GitLab case stopped the command a second or two later. Too late, because the command was already running.

Suppose that the realisation arrives at random, on average $\tau$ seconds after the command. If execution waits $D$ seconds, the chance that the person notices in time is $1 - e^{-D/\tau}$. With $\tau$ of 10 seconds, waiting 30 catches 95% of the slips **that the person would notice**. The wait does not catch the mistake of someone who is convinced, or the error nobody notices.

The model is ours and serves only for the shape: the first seconds are worth a lot, and the following ones less and less. Half a minute before a manual change costs almost nothing. For deletion, the wait can be days: the data disappears from the screen, stays stored and is destroyed only later. A long gap turns a disaster into an apology.

# linhas
## The same idea in a real database
The lesson's example runs on a file. On a server, the separation is written with users and rights. The excerpt below is PostgreSQL. It is here to be read and **is not executed** on this page. The names are ours, and no password appears, because a password is not written in a file.

```sql
create role enquiry nologin;
grant connect on database collection to enquiry;
grant usage on schema museum to enquiry;
grant select on all tables in schema museum to enquiry;
alter default privileges for role owner in schema museum
  grant select on tables to enquiry;
revoke execute on all functions in schema museum from public;
grant enquiry to rute;
alter role rute set statement_timeout = '30s';
alter role rute set default_transaction_read_only = on;
```

**Line 1.** A role that does not log in by itself. People log in with their own identity and receive this role. That way the log says "Rute", and not "enquiry".

**Lines 2 to 4.** Enter the database, see the schema, read the tables. These are three different rights, and whatever was not given stays denied.

**Lines 5 and 6.** The most common trap. Line 4 applies to the tables that exist **today**. Tomorrow's are born outside it. This statement says what applies to future objects, and does not touch those that already exist [@pgdefault]. There is also a catch: it applies to what **that** owner creates. If someone else creates the tables, they are the one who needs the rule.

**Line 7.** By default, any user can call the database's functions [@pgpriv]. And a function can run with the power of whoever **created** it, and not of whoever called it [@pgfuncao]. Put the two sentences together: a user who only reads, by calling such a function, writes. That is why the theorem of the identity asked for **no** operation to change the state.

**Line 8.** Rute receives the role. On the day she changes team, she leaves with one line.

**Line 9.** A forgotten query does not bring the service down. The number is ours. Choose yours by what the slowest screen needs. Notice that the setting was placed on **Rute**, and not on the role. Settings of this kind apply only to the identity that logged in, at login time [@pgpapel]. Placed on the role `enquiry`, which does not log in by itself, they would do nothing, and nobody would be told. Rights are inherited from the role. Settings are not.

**Line 10.** The mode, on top of the identity. On its own it is no barrier, as the lesson explained. Together, it catches the slip earlier and returns a clear message.

The order of the layers matters. First the identity, which does not depend on anyone remembering. Then the mode, which improves the message. Last, the colour of the terminal.

## Who keeps the key that makes the keys
Someone created the role, gave the permission and can undo everything. That identity does not obey the lesson: it owns the objects. In PostgreSQL, the right to change or destroy an object belongs to its owner, and cannot be granted or taken away separately [@pgpriv].

So reading by default has an upper floor. Three measures cover it.

- **The owner is not a person.** It is an identity of the pipeline, which applies only reviewed changes. Nobody logs in with it.
- **Whoever administers uses two accounts.** The everyday one, for queries, and the administration one, opened with a request. This is AC-6(2) applied to those who need it most.
- **The log lives somewhere else.** If whoever administers the database can also delete the database's log, the trail proves little. AC-5 asks for exactly this separation: those who administer access do not administer the audit [@nist80053, p. 36].

A **shared** identity takes all three apart at once. If five people log in as `support`, the log says that `support` changed work 3. The investigation starts with a meeting.

## Reading writes too
Anyone setting up a query identity finds out that "changes nothing" is less sharp than it seems. PostgreSQL's own manual calls the read mode a high-level notion, which does not prevent every write to disk [@pgtrans]. Some cases, from harmless to serious:

- **Temporary table.** The session creates a draft of its own. Allowed, and usually harmless.
- **Access log.** The system notes that you read. It is a write, and a wanted one.
- **Function with an effect.** A query that calls a function that writes. Closed by line 7.
- **Page that changes when opened.** An internet address that deletes something when someone visits it. The chat's link previewer visits too.

The last case comes from outside databases, and the internet standard deals with it with a precision that helps here. A request is **safe** when the person asking neither asks for nor expects a change. Side effects, such as a line in the access log, do not make it unsafe, because they are not what the person asked for [@rfc9110, section 9.2.1]. The definition looks at the intention of the request, and not at the disk. An address that deletes when visited is lying about that. The test question is: **if a robot did this a thousand times, would anything change?** If it would, it is not reading, whatever the name on the button.

There is a mirror-image problem. To read comfortably, sometimes the system needs to write. SQLite, in one of its working modes, requires extra conditions to open a database without write permission: either the auxiliary files already exist, or they can be created, or the file is declared immutable [@sqlitewal]. A team that removes write permission from the folder and sees queries stop usually gives it all back. The way out is to understand which file needs to be written, and not to reopen the collection.

## The test lives in another house
Reading by default in production loses its point if the test environment holds the same credential, or the same data.

**Different credentials, always.** A test program that points at production by mistake has to be **refused** at the door. If the same password works in both places, the only thing between a test and a disaster is an address in a configuration file. The same goes for a developer's machine: the production credential does not live on it.

**Different data.** Copying the production database into the test one gives a realistic environment and takes along every visitor's phone number, to a place where everyone writes and nobody keeps a log. Generate invented data, or mask it **before** copying.

**Names that cannot be confused.** Barrett and colleagues describe the steps that large data centres kept in 2004: a free space with no data, a test one with samples, a staging one that replicates production, and production, with highly restricted access [@barrett2004, p. 390]. Give each one a name that does not differ by a letter. `collection-prd` and `collection-prv` are a slip with an appointment.

The steps serve reading by default in another way. Whoever has somewhere to experiment freely asks for less write access in production. A good deal of permanent access was born from the lack of a place to test.

## The query that brings things down
The second kind of damage that reading can do is still missing. A question such as "every movement of every work, with every photograph" takes up disk, memory and processor, and whoever is at the box office waits. Nothing was changed, and the museum stopped.

Three limits solve almost everything, and none depends on care.

- **Time.** A query that passes the deadline is cancelled. This is line 9 of the example.
- **Quantity.** A ceiling on connections for the query identity. If it fills up, it gets in its own way, and not in the box office's.
- **Place.** What is heavy goes to the copy.

Set all three on the day you create the identity. Adding them later means finding out who depended on there being no limit.

## Query the copy, and not the original
The strongest barrier is not being in the place. A read replica is a copy that follows the original. In PostgreSQL, while the server is in that role, connections are strictly read-only, and the parameter that controls this **cannot be changed** [@pgstandby]. You cannot even create a temporary table. Switching it off is beyond the reach of whoever queries, which is the criterion in the table at the start.

It brings three costs.

- **The data arrives late.** The same question to both may give different answers. Whoever has corrected a work and queries the copy sees the old value. The lesson [aula:lerescrita] is entirely about this.
- **A long query may be cancelled.** When it stops the copy from catching up, the server waits for a time and drops the query [@pgstandby].
- **The copy holds the same personal data.** Two places to leak from, with the same sensitivity. The "read-only" copy usually has looser rules, and that is where the register disappears.

To investigate an incident, the copy is sometimes no use: what you want to see is the state of the original **now**. Keep the query identity in both places, and send to the copy what is heavy.

## Leave "everybody writes" behind without stopping anyone
The design is clear. The path is missing, and it has an order that avoids a revolt. It is our proposal.

**Week 1: count.** Switch on the log of who changes what in production, by hand. Change nothing. Most teams find that manual changes are few and very repetitive.

**Week 2: give reading.** Create the query identity and hand it to everyone, **including those who had no access at all**. The project starts by giving something.

**Week 3: switch the default.** The connection that opens by itself, with the usual shortcut, becomes the query one. The write one still exists, under another name, and takes one more step. Nobody has lost anything yet.

**Weeks 4 to 6: turn repetition into a button.** Take the three most common changes in the log and make a program for each. This is the stage where most people stop needing write access.

**Week 7: close.** Remove permanent write access. Whoever needs it, asks. The emergency door has already been rehearsed.

**Afterwards: read the log every week.** Each repeated request goes back to the button stage.

Closing in the first week looks brave and tends to last until the first incident. The order above trades power for convenience, one thing at a time.

## Take the person out of the path
The next step is for the person not to talk to the database. They talk to a small program, which checks who is asking, requires the second approval, limits the pace, logs and only then runs. The team at Google describes one like this. Operators no longer open a session on the servers: they write the usual command with a prefix, and it goes through the go-between [@warmuz2020].

The account gives a number: about 13% of the outages the company evaluated could have been prevented or reduced if every production change were made by automation, checked by a program or triggered through a monitored emergency door [@warmuz2020]. Treat it with care. It is the company's own estimate, with no published method, and it refers to the measures as a whole. The go-between is one of them.

The authors' list of flaws is more useful than the number. The go-between costs money to maintain. It becomes a single point of failure. Its policy can also be wrong. It is an attractive target. And people resist, because they want the direct connection. For the first two, several instances. For the fourth, it acts on behalf of whoever asked and has no power of its own. For the last, work with the users and an emergency door.

A small version fits any team: an internal page with five buttons, one for each correction that keeps coming back. It is the well-formed transaction, dressed as a form.

## When the change comes from the pipeline
The best manual write is the one that no longer exists. If the correction becomes code, goes through the review the team already does, runs by itself and leaves a trail, the human write identity loses most of its reasons. That is what [aula:iacbanco] develops.

There is a debate here, with data. The DORA research, a Google Cloud programme, studied ways of approving changes. Approval by a board outside the team appeared alongside **worse** delivery, and they found no support for the idea that it reduces failures. The recommendation is for the second person to come from the team itself, during development, with automated tests. That meets the requirement of separation of duty [@dora2025].

The data comes from questionnaires, with association and not cause, and the publisher sells cloud services. The direction, though, agrees with the rest of the lesson: the second person is worth what they **know** about the change, and not how far away they sit on the chart.

## What the Brazilian rule looks at
The National Monetary Council's resolution on cyber security, in its December 2025 wording, does not use the phrase "read by default". It asks for two things that this default makes simpler to deliver. Audit trails of processing, which allow unusual behaviour to be identified. And tools to deal with unusual events in production, with a specific example: attempts at privileged access, above all at night and on non-working days [@cmn4893, art. 3].

Think about what is "unusual" in each design. If eight people have permanent write access, a write at 11 p.m. is routine, and the alarm does not know what to do with it. If writing exists only with a request, an access at 11 p.m. **without a request** is, by itself, an alarm. Reading by default does not serve only to prevent. It cleans up the signal. This reading of the rule is ours, and whoever answers for compliance needs to make their own.

# quebre
## Three hundred gigabytes in a second or two
Close to midnight on 31 January 2017, someone on the GitLab.com team was trying to repair a copy of the database that had stopped following the original. The procedure said to delete the copy's data folder and start again. They deleted it. They realised, a second or two later, that they were on the **main** server. About 300 gigabytes had already gone [@gitlab2017].

The lessons [aula:replica] and [aula:reversivel] tell what came afterwards, including the backups that did not exist. What matters here is the second of the error. It is the textbook case of what the substation thesis measured: the right action, on the wrong object, late at night, in the middle of another problem.

Which closed door would have helped? The honest answer is uncomfortable: the read identity, on its own, would **not** have helped. The task required writing. The person needed to delete a folder. What was missing was for the write access to belong to **one place only**. A credential that deletes on the copy and does not get into the main server turns the same command into an error message.

Hence a correction to the lesson's sentence. "Read-only until authorised" protects from the command that should not exist. For the command that should exist somewhere else, the authorisation has to say **where**.

## Eight hundred and eighty-three sites, with review and all
In April 2022, Atlassian needed to remove an old app from the accounts of several customers. There was a program for it, already used. There was a peer review process, and it was followed. There was a test in another environment, and it was done. There was even a first run in production, with 30 sites, which worked [@atlassian2022].

In the second run, the list of identifiers was swapped. The team that made the request sent the numbers of the whole **sites**, instead of the numbers of the app installed on them. The program accepted both kinds and assumed that the input was right. In 23 minutes, it deleted 883 sites, belonging to 775 customers. Some were without service for up to 14 days [@atlassian2022].

```svg alt="Two lists of the same length. The one on the left holds apps. The one on the right holds whole sites. The question how many approves both; the question what kind would stop the second" legenda="Both lists have 883 lines. The difference is in the drawing to the left of each line, and nobody showed it to the reviewer."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="102" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">right list</text><rect x="14" y="38" width="176" height="112" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="30" y="53" width="18" height="18" rx="4" fill="#34d399"/><path d="M64 62h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="30" y="81" width="18" height="18" rx="4" fill="#34d399"/><path d="M64 90h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="30" y="109" width="18" height="18" rx="4" fill="#34d399"/><path d="M64 118h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><text x="102" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">apps</text><text x="298" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">list that was sent</text><rect x="210" y="38" width="176" height="112" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="227" y="59" width="16" height="12" fill="#fb8b8b"/><path d="M223 59l12 -9l12 9z" fill="#fb8b8b"/><path d="M260 62h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="227" y="87" width="16" height="12" fill="#fb8b8b"/><path d="M223 87l12 -9l12 9z" fill="#fb8b8b"/><path d="M260 90h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="227" y="115" width="16" height="12" fill="#fb8b8b"/><path d="M223 115l12 -9l12 9z" fill="#fb8b8b"/><path d="M260 118h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><text x="298" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">whole sites</text><rect x="14" y="188" width="372" height="34" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="211" font-size="15" text-anchor="middle" fill="#e6edf3">how many? 883 and 883: approved</text><rect x="14" y="230" width="372" height="34" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="253" font-size="15" text-anchor="middle" fill="#facc15">what kind? different: would stop here</text></svg>
```

Check each protection in the lesson against this case, because it is a hard test.

- **Separate identity?** It existed, in the sense that matters: this was an authorised task.
- **Second person?** There was one. The review looked at **which operation** was being called and how. It did not check whether the numbers were those of a site or of an app [@atlassian2022].
- **Counting the rows?** It would have approved. The list had 883 items, and 883 things were deleted.
- **Testing first?** The test could not catch it: those numbers did not exist in the test environment.
- **Alarm?** It did not ring, because the removal used a normal route. A customer raised it, eight minutes after the start.

What would have caught it? The **kind**. A request that said "delete 883 apps" and a program that refused to delete anything else. The company pointed precisely to the lack of a warning that confirmed the type of what would be deleted. And it decided that real deletion would come to require an earlier stage, in which the data drops out of sight and can still come back [@atlassian2022].

The two general lessons: an approval is worth what was **shown** to the approver, and no approval replaces the possibility of going back.

## The right person, with the right playbook, and one wrong number
On the morning of 28 February 2017, an authorised person on the team of S3, the AWS storage service, was looking into slowness in the billing system. They were following an established playbook. The playbook said to take some servers out of operation. One of the values typed was wrong, and far more servers went out than intended. Two central systems had to be fully restarted, which had not happened for years. The service was back to normal only after more than four hours [@aws2017].

Look at what was **not** wrong. The identity was the right one. The authorisation existed. The procedure was known. Every question this lesson asks about "who" would have a satisfactory answer.

The company repaired the tool. It now takes capacity out more slowly and refuses when the removal would leave a system below its minimum [@aws2017]. This is a third kind of protection, beside identity and approval: the **limit inside the operation**. It does not ask who you are. It asks whether the result is still acceptable.

Translate it to the museum. The "move work to another room" button refuses more than ten works at a time, for anyone at all. Whoever needs to move the whole collection uses another route, slower, with two people. The limit does not get in the way of an ordinary day, because almost every legitimate request moves one or two. And it is the only one of the three protections that works when the authorised person, with the approved request, gets a number wrong.

## What medicine has measured about the second person
Double-checking seems obvious. Hospitals have required it for decades for dangerous medicines, and so there is research. Alain Koyama and colleagues reviewed 13 studies and concluded that evidence is lacking that double-checking reduces errors. Only three studies were good, and only one of them found a link [@koyama2019].

A year later, the same group published its own study, with direct observation. In a children's hospital, they followed 298 nurses and 5,140 doses. For 3,563 of them, the double-check was mandatory. The result: no association between double-checking and making fewer errors, with an odds ratio of 0.89 and an interval from 0.65 to 1.21 [@westbrook2021].

The likely explanation is in another number. Among the doses with a mandatory check, only **36, or 1%**, had an independent one. In 92.5%, one person told the other what they expected to find [@westbrook2021]. The second one looked in order to confirm. The authors are careful: since there was hardly any independent checking, the study cannot say whether it would work.

Translate that to the write request. "Davi, can you approve this? It's only the room of work 3." Davi sees what Rute said, and not what the command does. Without meaning to, her sentence switched off the second key.

There is one more effect. In an experiment with 36 people watching over an automatic process, those told that a colleague was watching at the same time checked **less** than those who worked alone [@domeinski2007]. The existence of the second person relaxes the first. Of this study we read the abstract.

The sum shows the size of the damage. Suppose 2% of requests contain an error.

| the second person lets through | errors that reach production |
|---|---|
| 1 in 10, checking on their own account | 0.2% |
| 5 in 10 | 1.0% |
| 9 in 10, confirming what they were told | 1.8% |

The numbers are invented. The last row is almost the same as having nobody, with the cost of having someone.

**How to make the second key a key.** The system shows Davi the **effect**: which rows, values before and after, quantity and kind. Rute's text appears afterwards. For rare and serious changes, Davi writes down what he expects to happen before seeing the result of the rehearsal. And "no" has to be cheap: if refusing the boss's request has consequences, the second person is decoration. The Google book gives the same warning, and recommends not building the mechanism before making sure that people are able to refuse [@barrett2020].

## Five cases against six protections
Put this lesson's cases in one table. "Yes" means that the protection would have stopped the error, from what the accounts say. "Perhaps" means that it depends on how it is done. The judgement is ours, and not that of the authors of the accounts.

| case | read identity | second person | count | check the kind | limit in the operation | gap |
|---|---|---|---|---|---|---|
| `DELETE` in the wrong window | yes | was never asked | no | no | yes | perhaps |
| folder deleted on the wrong server (GitLab) | no | perhaps | no | yes, if it says where | no | perhaps |
| 883 sites instead of the app (Atlassian) | no | no, and there was one | no | yes | yes | no |
| too many servers (S3) | no | perhaps | yes | no | yes | perhaps |
| neighbouring line in the scheduled backup | no | perhaps | no | yes | no | yes, and it did |

Three readings of the table.

**No column has "yes" in every row.** Whoever buys a single protection chooses which disasters to accept. The read identity, which gives the lesson its name, fully solves one of the five. It is a very common error, and the identity is cheap, so it comes first. It does not come alone.

**The kind column is the most underrated.** It catches three cases, costs little and is almost never on the form.

**The second-person column has only "perhaps" and "no".** Its value depends on what they are shown. It is the only one in the table that gets worse as the number of requests goes up.

Draw the same table with your team's last five incidents. The column with the most "yes" is the next investment, and it is often not the one that was in the plan.

## Closing reading as well also breaks things
The opposite mistake gets less attention. The frightened team closes everything, and nobody can see production any more.

A field study shows the price. Rob Barrett and colleagues at IBM followed systems administrators in large data centres. In one of the cases, an administrator, whom the paper calls George, spends hours looking for a fault with the help of **seven people**. Only he has access to the troubled system. The others ask, he answers, they suggest commands. George had misunderstood a setting. And his mistake **passed on to everyone**, because everyone was seeing through his eyes. The cause was found by the only other person with independent access to the machines [@barrett2004, p. 390-391].

Read that again with identities in mind. If the seven people could **look** for themselves, there would be seven independent readings of the same problem. It is the independent check of the earlier section, now on the side of diagnosis. Broad reading is what makes restricted writing bearable.

The same study brings a classic slip. An administrator schedules a backup of the database with the service running. On saving, she realises that she has activated the neighbouring line, which would run the backup with the database **switched off**. The two lines differed by one character. She had a minute before the command ran, because she always left some slack for this kind of mistake, and managed to undo it [@barrett2004, p. 391]. A gap between ordering and happening is a cheap protection, and it fits any write request.

## And reading, whom does it harm?
Giving broad reading has a limit, and it is people's data. The Google book warns that, from a security point of view, reading sensitive data can be as damaging as changing it, and that reading that is too broad leads to mass leaks [@barrett2020].

The museum has works and it has **visitors**. The two tables do not deserve the same rule.

- **Collection data.** Reading for the whole team, all day.
- **People's data.** Masked reading by default. The full value asks for a reason and a time limit, like writing. The technique is in [aula:protecao].
- **Secrets.** Nobody reads them. A program uses them. If a person can query a key in the configuration table, the read identity has become the identity for everything.

The third item deserves a search today. A write credential stored in a table that everyone reads is the shortest route around this entire lesson.

## The request nobody refuses
After six months, a fictional team has 340 write requests, all approved, in 40 seconds on average. On paper, the control is perfect.

Three questions show what it is. **How many were refused or corrected?** Zero, in 340, means that either the requests were perfect or nobody read them. **How many repeat?** If 210 are the same correction, it should be a button, or a repair at the source. **What would happen if the approval did not exist?** If the answer is "nothing", it costs 340 interruptions and buys a signature.

The sign of health is not a short time. It is the number of requests **falling**, because what kept repeating was solved, and the ones that remain being read.

## Who gains and who loses power
An access design distributes power, and it is worth looking at who gets it.

**Whoever authorises becomes a bottleneck, and sometimes enjoys it.** The person without whom nothing moves is consulted, remembered and feared. If the list of approvers has not changed for two years, someone is overloaded, or someone is defending territory. Rotate.

**Beginners stop learning.** Writing in production is frightening and it teaches. If only three long-serving people do it, in two years it will be the same three, more tired. Making the request in pairs solves part of the problem: the beginner writes the request, the one who knows checks it, and the knowledge passes on.

**Suspicion finds a target.** "So-and-so asked for access three times this month" can turn into gossip, and So-and-so may be on call. Compare with the rota before comparing people. The log exists to rebuild what happened to the data. Used as a scoreboard, it teaches everyone to ask through a colleague.

**Those outside the area wait without knowing.** The customer desk waiting for a correction does not see the queue. Show them the progress. It costs little and changes what they tell the public.

None of this is a reason to go back to open writing. These are costs of the design, and whoever hides them loses the trust the design needs.

## "Your privilege has been revoked"
One person is missing: the one who had write access and no longer does. The earlier cases are about people who ask. This one is about somebody who loses. It is composite and fictional, with invented numbers.

The automatic e-mail went out on a Friday, at 6.02 pm:

::: exemplo The notice Osvaldo received
"Dear user, your write privilege on database WEIGHING has been revoked for non-compliance. If in doubt, open a ticket."
:::

Osvaldo works at a sugar mill. He had held that access for ten years, since the night he fixed the lorry scales in the middle of the harvest and the director said "leave it with him". On Monday, at 5.10 am, a lorry comes in with its number plate mistyped, and the weighing jams. He opens the screen, sees the refusal, and only then understands the e-mail. In all, 38 lorries stand still for 2 hours and 20 minutes. That is almost 89 lorry-hours, with the cane losing quality in the sun.

"Ten years without getting a record wrong," he tells Noêmia, who looks after the platform. "And I am the non-compliant one."

### Both had been right before Friday
Noêmia has 14 people who can write in production and an audit finding with a date on it. Last year a command with no filter changed 212 weighings in one go. It was not Osvaldo. She does not remind him of it, because she knows how it would sound.

Osvaldo is not thinking about standards. To him, that access was the only thing the company had given him on merit, with no ceremony and no pay rise. Losing it by automatic message was being told that the merit had run out.

She pulls the log for the last 90 days, which she should have done earlier. Of the 14 people, nine had never used their write access. There were 117 changes, 96 of them by Osvaldo. Of those, 71 were the same one: a number plate mistyped on entry. The data said two things at once. Taking write access from nine people would cost nothing. And Osvaldo had been, for ten years, **the missing button**.

### Give it back, hold firm, or something else
Giving the access back that morning would calm the scales. Before lunch, two colleagues would ask for theirs, with the same argument, and the audit would find everything as it was. Holding firm, and putting somebody on call at 5 am, would satisfy the rule. The person on call does not know what a weighing is.

Noêmia takes a third path, and it has flaws. Osvaldo can write again for 30 days, only in the entry table, with the before and after values, and with the scales operator as second person. In that month, the two of them build the program "correct number plate", which any shift can use. The audit finding stays open for one more month, with her name and the reason.

What the path does not solve: on day 31, Osvaldo loses the access all the same. He gains his name on the program's screen and the task of teaching three shifts. He says he is fine. Noêmia is not sure, and does not pretend to be.

### Does explaining change anything?
Jerald Greenberg studied a loss with a similar shape: a smoking ban at a company, announced to 732 clerical workers. The announcements varied in how much information they gave about the reason and in how much care they showed for each person's inconvenience. Information helped acceptance. Care helped. The two together helped even more. Heavy smokers were the ones who accepted it **least**, and also the ones who gained most from a well-made announcement. For non-smokers, the form of the announcement made no difference [@greenberg1994].

We read the abstract. The questionnaires were filled in straight after the announcement, and say nothing about the following Monday. Even so, the pattern fits here. The nine people who had never used their write access could have received any e-mail at all. Osvaldo could not. And a good explanation raises acceptance in the person who loses **without turning the loss into a gain**.

The study carries a risk, which ought to be said. If care produces acceptance, it can also be used to get a bad decision through. The test is the order of events: had Noêmia talked to him before Friday, she would have found the 71 number plates, and **the decision** would have changed. A conversation that cannot change anything is an announcement.

::: exercicio Rewrite the notice
You are Noêmia, one week before that Friday, with the log already in hand. Write to Osvaldo, in eight sentences at most, by whatever means you think best. Say which you chose.
:::
::: solucao
One version, spoken at the scales at 6 am and confirmed in writing: "I am going to remove direct write access from everybody by the end of the month, mine included. Last year one wrong command changed 212 weighings, and today I could not stop another. I saw that you made 96 of the 117 corrections in the last three months, and 71 were number plates. That is a program we should have written years ago. I need you to design it with me. Until it works on your early shift, your access stays. What else do you fix that does not show in this log? And what am I not seeing?"

**Marking, from 0 to 5.** Gives the reason with a fact, without pointing at Osvaldo (1). Shows that his work was looked at (1). Does not take away before a replacement exists (1). Asks at least one question that could change the plan (1). Says clearly that write access will end, without hiding it inside the praise (1).
:::

**One step up.** A principal reads the usage log before cutting, and treats the person with the most changes as the best source of requirements in the building. A director notices who created the situation. "Leave it with him" was a management decision, spoken on a harvest night, with no end date and no recognition in his post. For ten years the mill paid Osvaldo with an access right. When it took that away, nobody noticed that it was taking away a payment.

## A program that acts on its own takes no care
Everything the lesson said about people holds with more force for an assistant that writes and runs commands. It does not get tired and it does not hesitate either. An instruction in plain words, "do not change production", is a **notice**, in the sense of our table: it depends on the program reading, understanding and obeying. The read identity depends on none of that. The lesson [aula:menorprivagente] develops the subject. The short rule is not to give a program that decides a credential you would not give a person on their first day.

## When not to use it
- **On the day of an incident, with the whole process.** Use the emergency door, which makes a noise and asks no questions.
- **When one person looks after the system alone.** There is no second key to require. Keep the two identities, the gap before running and the backup you have already tested restoring. Ask someone from outside to read the log once a month.
- **In an environment you throw away.** A test database with no real data, rebuilt every night, can be open. Reading by default, there, teaches people to go round it.
- **Instead of repairing the cause.** If the team corrects the same data every week, the problem is not who has write access.

# agora
## One hour on Monday
**Ten minutes: count.** How many identities of people can change the production database right now? Count the personal ones, the shared ones and the one written into the program. If the answer takes more than ten minutes, that delay is the first finding.

**Ten minutes: test yours.** Open the connection you use every day. Ask to start a transaction, try to change a harmless row and **undo it**. If the change was accepted, your reading by default is a notice. Arrange the test with someone first, and do it outside production first.

**Twenty minutes: read the last month.** What manual changes were there? Group them by type. Mark the three most repeated.

**Ten minutes: write a request.** Take a change from last month and fill in the form below as if it were today. The field you cannot fill in is what was missing at the time.

**Ten minutes: choose one thing.** A query identity that does not exist yet, a button for the most common change, or a search for credentials stored in a table that everyone reads. Only one.

## The write request, filled in
| field | example |
|---|---|
| who is asking | Rute |
| why | work 3 was moved during the building work; ticket 418 |
| where | collection, production database, table `works` |
| what changes | `room` of work 3: from `B` to `C` |
| how many rows | 1 |
| of what kind | a work (not a collection, not a loan) |
| how to undo | the same request, from `C` to `B` |
| what confirms it | the query for work 3 shows `C`, and the total per room adds up |
| who approves | Davi, who saw the work in room C |
| valid until | today, 3 p.m. |

Compare it with "I need write access for an hour, urgent". The second asks for a power. The first asks for a change. Whoever approves the first can disagree with something.

The kind field looks like excessive zeal. It costs three words and it is what was missing in 883 cases.

## Six questions for an access tool
There are products that promise everything this lesson describes. Take the questions to the demonstration and ask to be shown on the screen.

1. "Log in with the query identity and try to write. Who refused: the tool or the database?" If it was the tool, ask what happens to someone who connects from outside it.
2. "Approve a request and change one letter of the command before running it." It has to be refused.
3. "What appears on the approver's screen?" Look for affected rows, kind and values before. A text field with the reason will not do.
4. "The tool is down and so is the database. How do I get in?" The answer has to exist and to have been rehearsed.
5. "Can whoever administers the tool delete its log?"
6. "I want to leave. In what format do the identities and the log come out?"

The first separates a barrier from a notice in one minute.

## Exercises
::: exercicio 1. Notice, mode or identity?
Classify each and say who can switch it off. (a) The production terminal has a red background. (b) The query tool opens in read mode, with a padlock you click. (c) The dashboard's user received only the right to query. (d) The contract says the supplier "will not alter data". (e) The team queries a replica that refuses any write.
:::

::: solucao
(a) Notice. Anyone ignores it without noticing. (b) Mode. The same person switches it off, with one click. (c) Identity. Only whoever administers the database. (d) Notice, with legal effect: it does not prevent, and it changes who answers afterwards. (e) Identity, and one of the strongest: whoever queries has no way to change the server's role. It remains to check whether the same credential also gets into the original.
:::

::: exercicio 2. The new table
A team created the query role and gave it reading on every table in the schema. A month later, Rute complains that she cannot see the table `restorations`. Someone proposes giving her the owner role, "only to sort it out". What happened, what is the repair and what is wrong with the proposal?
:::

::: solucao
The command gave reading on the tables that existed that day. The new table was born outside it. The repair has two parts: give reading on `restorations` now, and set the default for future tables, in the name of **whoever creates** the tables.

The proposal swaps a missing read for total power. That is how permanent writing is reborn: each small shortfall is solved with a large permission. The fault, by the way, is a good sign. The default was to deny, and the failure appeared as a shortfall, with someone complaining. In the opposite design, the new table would be born open and nobody would say anything.
:::

::: exercicio 3. Complete the protection
The request "delete the closed loans from before 2015" was approved, with an expected quantity of 1,200. It ran, deleted 1,200 rows, and among them were 40 loans still open. How did the quantity match? What check would have caught it?
:::

::: solucao
The expected quantity was measured with the **same** wrong filter that did the deleting. If the person runs the query, notes 1,200 and asks to delete 1,200, the two agree by construction. It is the second person who was told by the first.

An independent check would catch it: "how many open loans exist before and after?". The number must not change. General rule: besides saying what changes, the request says **what must not change**, measured another way. It is Clark and Wilson's integrity verification.
:::

::: exercicio 4. Where the induction breaks
The reading theorem says that no sequence of operations from $R$ changes the state. Give three real examples in which a "read" identity changes the state, and say which part of the assumption each one violates.
:::

::: solucao
(1) It calls a function that runs with the owner's power. The operation "query" went into $R$ without anyone looking at what it runs. (2) The new table was born writable by all. $R$ changed after the proof: the assumption held for the old set. (3) The person reads the write credential in a configuration table, and logs in with it. The sequence left $R$: reading gave access to another identity.

The third is the most important. The proof speaks of what the identity does. It does not speak of what it **learns**.
:::

::: exercicio 5. The sum for approval
A team receives 200 requests a year. One in fifty has an error. The average error costs 3,000, and an approval costs 15. (a) What minimum $q$ justifies the approval? (b) The requests divide up: 180 are room changes, with an error of 200; 20 are deletions, with an error of 28,200. What changes?
:::

::: solucao
(a) $p\,q\,L > w$ gives $0.02 \times q \times 3{,}000 > 15$, so $q > 0.25$. A check that catches one error in four already pays for itself.

(b) The average has not changed: $(180 \times 200 + 20 \times 28{,}200)/200 = 3{,}000$. The decision changes. For room changes, $0.02 \times q \times 200 = 4q$, which never reaches 15, not even with $q = 1$. For deletions, $564q > 15$ asks for $q > 0.03$. Drop the approval for 180 requests, put in a log and a button, and use the attention left over so that Davi really reads the other 20.
:::

::: exercicio 6. The second key in the same pocket
Give two situations in which there are two approvals in the log and only one decision in practice. For each one, propose a change that costs little.
:::

::: solucao
First: the requester and the approver use the same credential, or one of them can approve on the other's behalf. Change: the platform reads who each one is and refuses a repeat. Second: Davi approves on his phone, reading the title, while he runs a meeting. Change: the approval screen shows the affected rows, with before and after, and releases the button only after them.

This one also counts: the boss asks, and the approver reports to her. Two people, one will. The change is for approval to come from outside the line of command, or for a share of the requests to be read again later by someone else.
:::

::: exercicio 7. Design for a team of two
A fictional sewing cooperative has an orders system and two technology people. One goes on holiday in January. Design the reading by default, the writing and the emergency. What do you drop from the lesson?
:::

::: solucao
Keep: two identities per person; the everyday connection in reading; a written request with kind and quantity; a rehearsal that shows the effect; a gap of half a minute; a backup really restored once a month.

Drop: a mandatory second person. In January that person does not exist, and an impossible rule teaches people to disobey. In its place, a review **afterwards**: on her return, the colleague reads January's log. For deletions, the second key can be someone from the coordination, who does not understand databases and can say whether those orders should disappear. Often that is the right question.
:::

## A qualifying case: the database everyone could touch
Banco Alameda, a fictional bank, has 60 people with write access to the accounts database. In May, a wrong correction changed the address of 4,100 customers. The audit department demanded "zero access to production". You have these facts.

1. In the quarter there were 520 manual changes. Of these, 390 are the same adjustment to the register, requested by the customer desk.
2. The May correction was approved by a second person in 25 seconds. The screen showed the reason and the requester's name.
3. In the last serious incident, the diagnosis took 50 minutes. The team estimates that it would have taken 15 if more people could see the data.
4. The read replica contains name, identity document and balance, unmasked, and 210 people query it.
5. The customer desk promises to correct the register within a day. Today it takes 40 minutes.

The director of operations says zero access will stop the bank. The auditor says that anything else is unacceptable.

**Task.** In up to three pages: what "zero access" solves and what it makes worse; the design you propose, with dates; what to do about facts 2 and 4; what you answer to each of the two; and three measures for the next quarter.

::: solucao
**What "zero access" does.** It solves the wrong change made by hand. It worsens diagnosis (fact 3), breaks the promise to the customer (fact 5) and does not touch the greatest exposure in the set, which is fact 4. The auditor asked for something that does not cover the risk that would worry them most.

**The design.** First month: a query identity for the 60 people, with masking on personal data; the default connection becomes this one. Second month: a program for the register adjustment, used by the customer desk itself, with values before and after. That removes 390 of the 520, or 75%. Third month: permanent write access removed; the remaining 130, by request with a time limit; emergency rehearsed. It is also defensible to close earlier the write access of those who changed nothing in the quarter.

**Fact 2.** The second person existed and did not check, because the screen did not show what to check. Changing the person does not solve it. The screen comes to show quantity, kind, values before and what must not change. The May one would have appeared as "4,100 rows" on a request that spoke of one.

**Fact 4.** It is the most urgent, and nobody had asked about it. Masking on the replica, the full value only with a reason, and a list of who really needs it, among the 210. The decision on the legal basis and on notification belongs to whoever answers for data protection at the bank.

**The answers.** To the director: the register adjustment will be faster than it is, and so will diagnosis. To the auditor: nobody changes anything without a request, a time limit, a second person and a trail, and they gain a control they did not ask for. "Zero access" for those who **change** is feasible in the third month. For those who **look**, it would be a risk.

**Three measures.** Manual changes per month, which should fall. The share of requests refused or corrected at approval, which cannot be zero. Time to diagnosis in incidents.

**Marking criteria.** Separating changing from looking (25%). Seeing that fact 1 is a missing program (20%). Explaining why the May approval failed without blaming the approver (20%). Finding fact 4 (20%). Answering both without giving in to what is wrong in each demand (15%).
:::

## A research project that fits in one term
**Question.** Does showing the effect of the change first, and only then the requester's explanation, make the second person catch more errors?

**Method.** Build 24 change requests on a fictional database. Plant errors in 6: wide filter, swapped kind, out-of-date value before, neighbouring object. Draw participants between two screens: explanation first, or effect first. Measure the errors caught, the right requests refused and the time.

**Data.** The decisions and the time per request. About 40 people who already work with databases.

**Threats to validity.** A quarter of requests with an error is far more than in real life, and it keeps people alert. Include a group with one error in 24. Participants know they are being observed. And catching an invented error does not prove that a real one would be caught.

**Why it is worth it.** The hospital studies hardly observed any independent checking. Here it can be created on purpose.

# lembrar
## What is firm and what is a bet
**Firm.** A lock you can switch off yourself protects from a slip, and not from a stolen credential. An identity with no operations that change does not change anything, and the assumption has to be watched. Doing the right action on the wrong object is what experienced people do.

**Likely.** Tying the approval to the content, showing the effect and requiring the kind catch errors that counting misses. The support comes from cases and from reasoning, and not from an experiment.

**Contested.** That a second person reduces errors. In medicine, where it was measured, the gain did not appear, and the check that was measured was almost never independent. In software, we did not find an equivalent study in this search.

## Prevent, check or undo
::: debate Where should the next effort go?
**Prevent.** Clark and Wilson want data to change only through certified operations, carried out by separate people [@clark1987]. It is the tradition of accounting, and the oldest one.

**Check before it counts.** Nagaraja and colleagues propose running the change in a slice of the system that receives real traffic, out of the public's sight, and only then bringing it in. Their prototype would have caught 28 of the 42 mistakes observed, two thirds. Testing outside the system would have caught 17 [@nagaraja2004].

**Undo.** Atlassian came out of its case promising that nothing would be destroyed without an earlier, reversible stage [@atlassian2022]. Whoever defends this line accepts that the error will get through.

**When each one is right.** Prevent, when the change is known and repeats. Check, when the error shows up quickly and can be seen in a slice. Undo, when nobody knows beforehand what may go wrong, and the data allows a way back. Money that has left and a message that has been read do not come back. The lesson starts with the first and does not trust it alone.
:::

## Open problems
::: aberto Does independent checking work?
Westbrook and colleagues hardly observed any and so could not measure its effect [@westbrook2021]. The question holds for medicines and for databases.

**How to investigate.** Create the independence on purpose, as in the project above. **Threat:** it is expensive, and people turn it into copying as soon as nobody is looking.
:::

::: aberto How much does broad reading speed up diagnosis?
George's case is strong and it is only one [@barrett2004]. We did not find, in this search, a study that compares teams with much and with little reading on the time to resolve an incident.

**How to investigate.** Simulate the same fault for groups in which only one person can see, and in which everyone can. Measure time and the number of different hypotheses raised. **Threat:** many people looking may also get in the way.
:::

::: aberto What is "read-only" for a program that decides?
An assistant with broad reading does not change the database. It can, however, send what it read somewhere else, or persuade a person to make a change. The lesson's proof speaks of the state of the system, and not of the effect on the world. [aula:agenteseg] goes into this territory.

**How to investigate.** Describe what the program can **cause**, and not only what it can write, and test with tasks in which reading is already enough to do harm. **Threat:** the list of harms comes from the tester's imagination.
:::

## What would make this lesson change its advice
If a team's manual changes fell to zero, human writing could cease to exist, and the whole lesson would fit in the emergency door. If waiting for authorisation were shown to cause more harm than the errors it prevents, in a specific sector, the right default there would be writing with a gap and a guaranteed way back. And if one day undoing is as cheap as doing, preventing loses its appeal.

## To take away
- Ask of every protection: who can switch it off?
- Give reading to many people and writing to almost nobody.
- Ask for a change, and not for a power.
- Say how many, of what kind, what they were like before and what must not change.
- The approver needs to see the effect before the explanation.
- The authorisation says **where**, and not only for how long.
- A request that repeats is a missing button.
- People's data is not the collection: reading asks for a reason too.
- Wait half a minute before changing, and a few days before destroying.
