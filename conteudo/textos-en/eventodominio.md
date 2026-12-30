# ideia
## Four communities arrived at the same place
The domain event was not in the 2004 book that gave DDD its name. It appears in the summary Eric Evans published in 2015, marked as a new term [@evans2015, p. iii, 13]. The idea, though, was already circulating elsewhere, each place with its own concern.

**Accounting** wanted the fact, and not the account. In 1982 William McCarthy proposed storing resources, economic events and the people involved, so that accountants and non-accountants could use the same data [@mccarthy1982]. Traditional entries are a view taken from those facts.

**Programming tools** wanted to work together without knowing each other. In the early 1990s this became known as *implicit invocation*: a component announces, and the mechanism calls whoever has registered. Kevin Sullivan and David Notkin showed, with three designs of the same system, that joining tools through direct calls makes evolution harder [@sullivan1992].

**Distributed systems** wanted to separate the parts. Patrick Eugster and colleagues described three separations: in space, the publisher does not know the subscribers; in time, the two need not be running together; in synchronisation, nobody stands still waiting [@eugster2003, p. 116].

**DDD** wanted the *cause*. Evans notes that an entity keeps its state and its rules, and does not explain how it got there. Audit trails allow tracing, but they are not usually suited to the program's own logic [@evans2015, p. 13].

Together, these origins explain why two people say "event" and misunderstand each other. One is thinking of a business fact; the other, of a way of delivering messages.

::: definicao Domain event
An immutable record of an occurrence that **has already finished**, that **matters to people who know the business**, and that carries its own identity, the instant of the occurrence and the identity of the things involved.
:::

The second condition separates a domain event from a system event. "Button clicked", "connection opened" and "row 512 changed" are real occurrences, and nobody at the school office would use them to describe their day. A quick test: read the name aloud to someone in that area. If they ask "so what?", it is something else.

## Input or output: where Fowler and Evans part ways
Fowler's draft from 2005 is often cited next to Evans as if they said the same thing. Read closely, the two place the event at opposite ends of the program.

For Fowler, the event captures something that may **trigger** a change in the system. It comes in, is stored, and a processor reads it and alters the state. His example is a purchase at a restaurant, which arrives through the card company [@fowler2005]. For Evans, the event is part of the model and represents something that happened in the domain, often associated with a state change in the *other* objects of the model [@evans2015, p. 13]. In this lesson's challenge, it **results** from the aggregate's decision.

The difference settles who may say no. A fact that arrives from outside has already occurred, and the system only chooses how to react: the purchase was made, like it or not. A request to enrol is not yet a fact, and the course may refuse it. Only after the decision is "enrolment made" born. If you mix the two roles, you end up with an "enrolment made" event that some reaction tries to reject.

## What kind of thing is an event
The lesson [aula:agregado] separated entity and value. The event fits in neither box, and there is a theory about this, much of it made in Brazil. Giancarlo Guizzardi's group, at the Federal University of Espírito Santo, formalised the difference between things that *are* in time and things that *happen* in time [@guizzardi2013, p. 2-3].

A person is wholly present at every instant and can change: they weighed 80 kilos and now weigh 68. A party stretches out: at each instant only part of it is present. An event also depends on those who take part. There is no enrolment without a student and a course. The student exists without the enrolment.

| | Entity | Value | Event |
|---|---|---|---|
| Has identity? | yes | no | yes |
| Changes? | yes | no | no |
| Depends on others to exist? | usually not | no | yes, on its participants |
| Example at the school | student | number of hours | enrolment made |

João Paulo Almeida, Ricardo Falbo and Guizzardi draw a consequence that changes modelling. If the model contains past events, and those are immutable and tied to their participants, then the participants accumulate as well. The end of a thing stops being a removal and becomes a change of phase [@almeida2019, p. 474]. In practical terms: if you store events, you cannot delete the student who left the school without deciding what to do with her enrolments. Fabrício Rodrigues, in a thesis at the Federal University of Rio Grande do Sul, deals with another point of the same theory: current ontologies place few restrictions on which sequence of situations makes up an event [@rodrigues2023].

## What gets confused with it
Martin Fowler described a meeting where experienced people realised that they were using "event-driven" for quite different things [@fowler2017]. Separating them helps:

- **Command.** It asks for something and can be refused. Fowler warns about the command in disguise: the sender expects a specific action, and should ask for it, but writes the request as if it were a fact [@fowler2017].
- **Notification.** It says that something changed and carries little more than an identifier. The receiver asks for the rest.
- **State transfer.** The event carries enough data for the receiver not to ask anything.
- **Events as the source of truth.** The state is worked out from them. See [aula:sourcing].
- **Row change.** A technical record from the database: "column `status` went from 1 to 2". The reason is missing.

The middle three are decisions about *delivery and storage*. A domain event is a decision about *meaning*. The same fact, "enrolment made", can live in a list in memory, travel as a notification or carry the whole state. Comparing these between systems is the subject of [aula:eventos].

Khononov draws the line elsewhere: for him, domain event, notification and state transfer are three types, separated by *intent* [@khononov2021, p. 236-241]. The last two are born to integrate. A domain event is born to describe the business, and is worth having even if nobody outside listens [@khononov2021, p. 239]. The difference shows when one is used in place of another. "Enrolment made" tells everything about that fact and is no use for keeping a copy of the student's record, because other events change the same fields [@khononov2021, p. 240].

# imagine
The family group gets the main thing right: the message tells, it does not order. Each reader decides. And a cousin who joined the group yesterday does not make anyone change the way they write.

The analogy hides three things. The first is **order**. In the group, everyone reads the messages in the same sequence. In a program, the neighbour may receive "the soup has arrived" before "Lina was born", as the next part shows. The second is **silence**. If the grandmother does not reply, the family notices. When a reaction fails to happen in a system, nobody does, because whoever announced it did not know it existed. The third is **privacy**. The baby's weight went to everyone in the group, including those who only needed to know that she was born.

# preveja
## "Zero lines changed" is true, and it misleads
The right guess, zero, tends to lead to a hasty conclusion: "so the parts no longer depend on each other". They do. Before, the enrolment knew about the badge. Now the badge knows about `event.student`. Rename that field and two reactions break, without the enrolment knowing. The dependency did not vanish: it **turned round** and now points at the format of the event. It is the same movement as in [aula:inverter].

```svg alt="Two panels. On the left, enrolment has three arrows going out to badge, clay and charge. On the right, enrolment, badge, clay and charge have arrows pointing at the event enrolment made, in the centre" legenda="The dot marks the head of the arrow. Count them: three on one side, four on the other. The gain is not in the number. It is in where they point: on the right, none goes from the enrolment to a reaction."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M196 20V250" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><text x="96" y="28" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">direct call</text><text x="298" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">event</text><rect x="10" y="122" width="78" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="49.0" y="144.0" font-size="15" fill="#e6edf3" text-anchor="middle">enrolment</text><rect x="116" y="62" width="72" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="152.0" y="84.0" font-size="15" fill="#e6edf3" text-anchor="middle">badge</text><path d="M88 139L114 79" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="112" cy="79" r="5" fill="#fb8b8b"/><rect x="116" y="122" width="72" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="152.0" y="144.0" font-size="15" fill="#e6edf3" text-anchor="middle">clay</text><path d="M88 139L114 139" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="112" cy="139" r="5" fill="#fb8b8b"/><rect x="116" y="182" width="72" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="152.0" y="204.0" font-size="15" fill="#e6edf3" text-anchor="middle">charge</text><path d="M88 139L114 199" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="112" cy="199" r="5" fill="#fb8b8b"/><rect x="254" y="44" width="88" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="298.0" y="66.0" font-size="15" fill="#e6edf3" text-anchor="middle">enrolment</text><rect x="230" y="112" width="136" height="50" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="298" y="133" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">enrolment</text><text x="298" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">made</text><path d="M298 78V110" stroke="#34d399" stroke-width="2.5"/><path d="M292 101L298 110L304 101" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round"/><rect x="204" y="206" width="60" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="234" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">badge</text><path d="M234 206L250 166" stroke="#34d399" stroke-width="2.5"/><circle cx="250" cy="167" r="5" fill="#34d399"/><rect x="268" y="206" width="60" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">clay</text><path d="M298 206L298 166" stroke="#34d399" stroke-width="2.5"/><circle cx="298" cy="167" r="5" fill="#34d399"/><rect x="332" y="206" width="60" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="362" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">charge</text><path d="M362 206L346 166" stroke="#34d399" stroke-width="2.5"/><circle cx="346" cy="167" r="5" fill="#34d399"/></svg>
```

Turning the arrow is worth it when the fact is more stable than the reactions. "Someone enrolled" will still be true ten years from now; the colour of the badge will not. If the fact itself still changes shape every week, the arrow is pointing at sand.

## The order nobody predicts
Now a guess that experienced people get wrong. The enrolment has two reactions, in this order: finance, which creates a charge and *announces* it, and a dashboard, which shows everything that happens. In which order does the dashboard see the two facts?

```python rodar
from collections import deque


def run(queued):
    listeners, seen, queue = {}, {"dashboard": []}, deque()

    def announce(event):
        if queued:
            queue.append(event)
        else:
            deliver(event)

    def deliver(event):
        for react in listeners[event]:
            react(event)

    def finance(event):
        announce("charge created")

    def dashboard(event):
        seen["dashboard"].append(event)

    listeners["enrolment made"] = [finance, dashboard]
    listeners["charge created"] = [dashboard]
    announce("enrolment made")
    while queue:
        deliver(queue.popleft())
    return seen["dashboard"]


print("delivered at once:", run(queued=False))
print("delivered by queue:", run(queued=True))
```

With immediate delivery, the dashboard sees the charge first, and then the enrolment that caused it. The explanation lies in how functions call each other. Announcing the enrolment calls finance; finance announces; that announcement calls the dashboard *before* returning. Only then is it the dashboard's turn to hear about the enrolment. The consequence was delivered before the cause.

```svg alt="Numbered steps from top to bottom. 1, enrolment announces. 2, finance reacts. 3, inside it, the charge is announced and the dashboard receives it. 4, only then does the dashboard receive the enrolment" legenda="Read by the numbers. The indentation shows what is inside what: step 3 happens inside step 2, and so it gets ahead of step 4."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="14" width="376" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="36" cy="35" r="13" fill="#6aaeff"/><text x="36" y="40" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="58" y="40" font-size="15" fill="#e6edf3" text-anchor="start">enrolment is announced</text><rect x="44" y="72" width="344" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="68" cy="93" r="13" fill="#facc15"/><text x="68" y="98" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="90" y="98" font-size="15" fill="#e6edf3" text-anchor="start">finance reacts and announces</text><rect x="76" y="130" width="312" height="42" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="100" cy="151" r="13" fill="#fb8b8b"/><text x="100" y="156" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="122" y="156" font-size="15" fill="#e6edf3" text-anchor="start">dashboard gets the charge</text><rect x="44" y="188" width="344" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><circle cx="68" cy="209" r="13" fill="#34d399"/><text x="68" y="214" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="90" y="214" font-size="15" fill="#e6edf3" text-anchor="start">dashboard gets the enrolment</text><path d="M26 56V209H42M58 114V151H74" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="251" font-size="15" fill="#a9b7c6" text-anchor="middle">the consequence arrived before the cause</text></svg>
```

The second line keeps the announcements in a queue and delivers one at a time, completely, before the next. A few more lines, and the order makes sense again. Kevin Sullivan and colleagues ran into a relative of this problem while building a radiotherapy planning system: one change notified the other side, which changed and notified back. The way out was an "update in progress" flag, which makes the second round stop [@sullivan1996, p. 565].

## What was measured about understanding this code
Guido Salvaneschi and colleagues asked 127 students to answer questions about programs. About half read the version with the *Observer* pattern, which is this lesson's list of functions. The others read a version in which the dependencies are written down, reactive programming. Those who read the second gave more correct answers, a statistically significant difference [@salvaneschi2017, p. 8]. The group points to causes: dynamic registration, side effects inside the reactions, and inverted control [@salvaneschi2017, p. 1].

Take the result in measure. These are students at one university, with small programs, read and not modified. The study compares two styles of *reacting*, not events with direct calls. It supports a caution: the list of reactions charges a price to the reader.

# rodar
## The cost of reacting at once
Telling each interested part "one after another, in the same process" has a cost that grows with the number of reactions. Suppose the enrolment takes 30 ms, each reaction takes 40 ms and succeeds 99.5% of the time, independently. The numbers are made up for the lesson. If all of them must succeed for the enrolment to count, the overall chance is $0.995^n$.

```python rodar
print("reactions  all succeed  total wait")
for reactions in [1, 3, 5, 10, 20]:
    success = 0.995**reactions
    wait = 30 + 40 * reactions
    print(f"{reactions:9}  {success:11.1%}  {wait:7} ms")
```

With 20 reactions, one enrolment in ten fails because of something that *is not* the enrolment, and the person enrolling waits almost a second. Nobody decided this. Each team added a line, and no line looked expensive. The design that makes it painless to add reactions also makes it painless not to notice the total.

The assumption of independence is optimistic in one sense and pessimistic in another. If ten reactions use the same e-mail service, they fail together: the chance that any fails is lower than the sum says, and the damage, when it comes, is greater.

## Three moments to react, and what a crash leaves behind
The "Break it" part shows that the fact comes before the announcement. We still have to choose where the reaction goes in relation to the **commit** of the transaction. There are three designs. The program brings each one down at every possible point and compares the enrolment with the badge, a reaction that acts outside the database. In the third design, someone rereads the notes when the program comes back.

```python rodar
def execute(design, stops_at):
    enrolment = badge = noted = False
    pending = {"enrolment": False, "noted": False}
    steps = {
        "react before committing": ["change", "react", "commit"],
        "react after committing": ["change", "commit", "react"],
        "note it together, react later": ["change", "note", "commit", "react"],
    }[design]
    for n, step in enumerate(steps):
        if n == stops_at:
            break
        if step == "change":
            pending["enrolment"] = True
        elif step == "note":
            pending["noted"] = True
        elif step == "commit":
            enrolment, noted = pending["enrolment"], pending["noted"]
        else:
            badge = True
    if noted and not badge:
        badge = True
    return enrolment, badge


for design, n in [
    ("react before committing", 3),
    ("react after committing", 3),
    ("note it together, react later", 4),
]:
    print(design)
    for stop in [*range(1, n), None]:
        e, b = execute(design, stop)
        warning = "" if e == b else "  <- mismatch"
        when = "no crash" if stop is None else f"crash after {stop}"
        print(f"  {when:13} enrolment {e!s:5} badge {b!s:5}{warning}")
```

```svg alt="Three timelines with a vertical bar marking the commit. In the first, the reaction comes before the bar: risk of a badge without an enrolment. In the second, it comes after: risk of an enrolment without a badge. In the third, a note comes before the bar and the reaction after it: the two match" legenda="The vertical bar is the commit in the database. What is to its left can be undone along with it; what is to its right may never happen."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="214" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">commit</text><text x="12" y="54" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">reacts before</text><path d="M12 74H388" stroke="#a9b7c6" stroke-width="2"/><path d="M214 60V88" stroke="#e6edf3" stroke-width="5"/><circle cx="110" cy="74" r="8" fill="#facc15"/><text x="110" y="100" font-size="15" fill="#facc15" text-anchor="middle">reacts</text><text x="388" y="100" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">badge, no enrolment</text><text x="12" y="138" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">reacts after</text><path d="M12 158H388" stroke="#a9b7c6" stroke-width="2"/><path d="M214 144V172" stroke="#e6edf3" stroke-width="5"/><circle cx="310" cy="158" r="8" fill="#facc15"/><text x="388" y="184" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">enrolment, no badge</text><text x="12" y="222" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">notes it together</text><path d="M12 242H388" stroke="#a9b7c6" stroke-width="2"/><path d="M214 228V256" stroke="#e6edf3" stroke-width="5"/><circle cx="310" cy="242" r="8" fill="#facc15"/><rect x="102" y="234" width="16" height="16" rx="3" fill="#c084fc"/><text x="110" y="268" font-size="15" fill="#c084fc" text-anchor="middle">notes</text><text x="388" y="268" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">they match</text></svg>
```

Each of the first two has a point where a crash leaves the sides in disagreement, and the disagreements are opposite. The third has none, because the note is committed *together* with the enrolment. The price is repetition: if the crash comes after reacting and before crossing out the note, the reaction happens again. That design has a lesson of its own, [aula:outbox].

The first design looks different when the reaction only changes the *same* database. Then it joins the transaction, and everything holds or nothing does. Microsoft's documentation shows the two options side by side, and warns that the second means dealing with delay and with corrective actions [@mseventos].

| The reaction... | Where it belongs |
|---|---|
| must hold together with the fact and uses the same database | before the commit, in the same transaction |
| can be lost without harm, such as updating a counter on a screen | after the commit |
| cannot be lost and acts on another system | noted together and carried out later |

# linhas
## When a new reaction really is harmless
"Adding a reaction does not touch the enrolment" is the central promise of the pattern. It is true of the *code*. For the *behaviour* it needs conditions, and we can say which.

::: lema Reactions that do not interfere
Let $M$ be the state of the announcer and $H_1, \dots, H_n$ the states of the reactions, all separate. Suppose that each reaction $h_i$:

1. reads only the event and $H_i$, and writes only to $H_i$;
2. finishes, and its errors are contained by the caller;
3. does not announce events that another reaction listens to.

Then, for any order of execution, the final state of $M$ is the same as it would be with no reactions at all, and the final state of each $H_i$ does not depend on the other reactions.
:::

::: demonstracao
By condition 1, running $h_i$ is a function $f_i$ that takes the event $e$, which is immutable, and $H_i$, and returns a new $H_i$. It leaves $M$ and every $H_j$, with $j \ne i$, as they were. By condition 2, every reaction reaches its end, with success or with a noted failure, and the next one is called. By condition 3, no calls appear beyond the $n$ expected.

In any order, each $f_i$ is applied once to $H_i$. No other reaction changed $H_i$ before or changes it afterwards. The result is $f_i(e, H_i)$, with no mention of the order or of the others. As no function writes to $M$, it stays the same.
:::

Notice what the lemma does **not** promise: time. The announcer still waits for all of them to finish. And notice where the immutability of the event came in. If a reaction could change `event.course`, the next one would read something else, and the proof would fall at its first sentence. That is the reason for `frozen=True`.

The conditions can be tested by brute force: run the reactions in every order and count the final states.

```python rodar
from itertools import permutations


def badge(state):
    state["badges"] += 1


def clay(state):
    state["clay"] += 2


def place(state):
    state["places"] -= 1


def waiting(state):
    if state["places"] == 0:
        state["waiting list"] = "open"


def endings(reactions):
    seen = set()
    for order in permutations(reactions):
        state = {"badges": 0, "clay": 0, "places": 1, "waiting list": "closed"}
        for react in order:
            react(state)
        seen.add(tuple(sorted(state.items())))
    return seen


for group in [[badge, clay, place], [badge, clay, place, waiting]]:
    names = ", ".join(r.__name__ for r in group)
    print(f"{names}: {len(endings(group))} final state(s)")
```

The first three are independent. The fourth reads `places`, which another reaction writes, and breaks condition 1. Now the result depends on which was registered first, that is, on the order in which the modules were loaded. This kind of defect disappears when someone investigates it and returns after an unrelated change. The remedy is not to fix the order. It is to see that "open the waiting list" reacts to *another* fact, "course full", which the aggregate knows and nobody announced.

Reasoning about these systems is an old problem. In 1998 David Garlan, Somesh Jha, David Notkin and Jürgen Dingel listed questions that are hard to answer by looking at one component at a time: what happens when this event is announced? Will a new component break what exists? They proposed dividing the system into independent groups, proving each one and joining the results [@garlan1998, p. 1-2]. The lemma above is the most modest case of that idea: groups of size one.

## What goes inside the event
Evans suggests the description of the fact, the instant when it occurred, the identity of the entities involved and, often, a second instant: when the fact was *recorded*, and by whom [@evans2015, p. 13]. An enrolment made on paper on Friday and typed in on Monday has two instants. Working out the deadline for withdrawal needs the first. Investigating why the badge was late needs the second. Fowler also recommends giving the fields names that leave no doubt about which is which [@fowler2005].

With both instants, a question that seemed to have one answer gains several. "How many enrolments were there up to Sunday 8 March?" depends on the day you ask.

```sql rodar
create table events (student text, kind text, occurred date, recorded date);
insert into events values
  ('Iara',  'enrolment made',       '2026-03-05', '2026-03-05'),
  ('Davi',  'enrolment made',       '2026-03-06', '2026-03-09'),
  ('Noemi', 'enrolment made',       '2026-03-06', '2026-03-06'),
  ('Noemi', 'enrolment cancelled',  '2026-03-07', '2026-03-10');

select known_on,
       count(*) filter (kind = 'enrolment made') as made,
       count(*) filter (kind = 'enrolment cancelled') as cancelled
from (values (date '2026-03-08'), (date '2026-03-09'), (date '2026-03-10')) d(known_on)
join events on recorded <= known_on and occurred <= '2026-03-08'
group by known_on order by known_on;
```

On Sunday, the school office knew of two. On Monday, of three, because Davi's form was typed in. On Tuesday, a cancellation from Saturday appeared. No report was wrong: each showed what was known. Keeping only the recording date would turn Davi into a Monday student. Keeping only the date of occurrence would make Sunday's report look like a lie when someone ran it again.

For travelling between systems there is an open specification, CloudEvents. It requires an identifier, a source, a type and the version of the specification, and asks that the pair of source and identifier be unique. The receiver may treat two events with the same pair as duplicates [@cloudevents]. Inside one program this looks excessive. On the day the event leaves it, having had an identity from birth saves a migration.

The hard choice is the rest: only the identifier of the course, or the price as well? Pat Helland offers a better criterion than "little" or "a lot". Data sent outside should be **stable**: it should have the same interpretation in any place and at any time. Anything called "current" is not stable [@helland2005, p. 5]. See the difference when the price list changes between the fact and the charge.

```python rodar
price_list = {"pottery": 90}
thin = {"type": "enrolment made", "course": "pottery"}
full = {**thin, "agreed_price": price_list["pottery"]}

price_list["pottery"] = 120
print("charge from the thin event:", price_list[thin["course"]])
print("charge from the event with the price:", full["agreed_price"])
```

The thin event charged today's price, and the student had agreed another. The agreed price *is part of the fact*, and so it goes in the event. The student's phone number is not part of the fact: whoever needs it should ask at that moment, precisely to get the current one. The rule this lesson proposes: **carry what was true because of the fact; leave out what is true today.**

This also settles a good part of the privacy question. A piece of personal data copied into an event is copied to every reaction, present and future. If someone asks for deletion, you will have to find them all. Among 25 engineers interviewed by Michiel Overeem and colleagues, privacy appeared as one of the five challenges of systems that store events. One of the reported ways out is to keep personal data outside the event [@overeem2021, p. 1, 12-13]. The legal duty is in [aula:lgpd].

It remains to decide **who may listen**. Khononov separates *private* events, for use inside the context, from *public* events, designed for others, and advises using domain events sparingly to talk to those outside [@khononov2021, p. 140, 246]. The reason is the arrow that turned round. If another system listens to everything enrolment announces, every internal detail becomes a contract. At the school, finance hears "enrolment made", with the discount and the rule that produced it. The city council, which pays for some of the bursaries, receives another event, "place taken", with class and date. One function translates the first into the second, and it alone knows both. It is [aula:acl] seen from the side of whoever publishes.

## Thirty-three complaints, twelve events
There is a third criterion for what goes inside an event, and it does not show in the format. An announced fact tells one area what happened in another. Sometimes what happened was a mistake. The scene is composite and fictional, with made-up numbers.

At a regional airport, the ramp's program announces `BagNotLoaded` when a flight leaves without a bag. Customer service reacts and sends the person a message before they land. A dashboard for the directors reacts too: it counts by shift.

In the first month there were 31 events and 31 complaints. Three months later, 12 events and 33 complaints.

Perla, who maintains the events, looks for the fault in the code. The queue is intact, nothing was lost. It is the facts that **were no longer being recorded**.

### What the event was carrying
```json
{"type": "BagNotLoaded", "flight": "417", "bag": "B-2209",
 "occurred": "14:12", "shift": "afternoon",
 "closed_the_hold": "staff no. 3381", "reason": "loading failure"}
```

Each field had a good reason on the day it went in. Together, they do something else. The message on the passenger's phone said: "your bag was not loaded because of a loading failure". The person writing "loading failure" was the ramp crew itself, from a list of four options, with the aircraft's doors closed and the next one already on the apron. And the dashboard opened Monday's meeting with the afternoon shift in red.

**Wandson** runs the afternoon ramp, the shift with the most tight connections. He did not tell anybody to hide anything. He said "before you record it, have a good look". Looking takes forty minutes, and by then the bag has either turned up or become tomorrow's business.

**Irene** runs customer service. To her, each missing event is a person standing at an empty carousel, shouting at somebody in her team who did not know either.

Irene's first idea is to have the directors order the ramp to record. That would work for a few weeks.

### Why more pressure would bring fewer facts
Tahira Probst and Armando Estrada asked 425 people in five high-risk industries about accidents at work. For every accident reported to the company there were, on average, 2.48 that were not. The gap was wider where the safety climate was poorer or supervisors enforced the rules inconsistently [@probst2010]. We read the abstract. Those are accidents to people's own bodies, counted from memory, and a bag is another matter. The direction helps: **the number of recorded facts also measures what happens to those who record.** A dashboard that falls from 31 to 12 may be excellent news or the worst kind, and only the count from outside, the complaints, tells the two apart.

### Splitting one fact in two
This lesson's rule says to carry "what was true because of the fact". A reason picked in a hurry does not pass. At 14:12 nobody knew why the bag stayed behind; there was a guess shaped like data. The staff number is true, and no reaction needs it.

Perla proposes:

- `BagNotLoaded` carries flight, bag, instant and the **next flight planned** for the bag. It is public, and Irene listens.
- `CauseEstablished` is another fact. It happens up to two days later, with ramp and maintenance at the table, and only operations listens.
- The staff number leaves both. It stays in the access log, for 90 days, for an inquiry with a written reason.
- The dashboard stops counting bags by shift. It now shows how many minutes it took for the passenger to know.

The last line changes who looks good on Monday. Recording early, which used to be a confession, becomes what the dashboard praises.

Irene does not win on every count. At the counter, the question "what happened?" now has an honest and unsatisfying answer: "I don't know yet; the bag is on the 18:40 flight". The director loses the chart she liked best. And Perla knows that one person's repeated failure will take longer to show. After two months there are 29 events for 30 complaints, and the most common cause was not among the four options: the conveyor at gate 3 stopped when it rained.

::: exercicio Which fields, and what message
In a laundry that serves hotels, the event `LinenReturned` carries hotel, batch, time, item, "stain not removed" and the name of whoever ironed the item. Sales listens to the event and tells the hotel. Recorded returns have halved, and complaints have not. Say which fields stay, go or become another event, and write three sentences for the head of the ironing room.
:::
::: solucao
Hotel, batch, time, item and the date of the new delivery stay. "Stain not removed" describes the item and may stay, if whoever records it can see the stain; if the list mixes state and blame ("wrong wash"), the cause goes into another event, once it has been established. The name goes.

To the head of the room: "The notice to the hotel carried the name of whoever ironed the item, and that was never needed to do the item again. From Monday, it carries only what the hotel has to know. I need your help with one thing: the cause, you tell us on Friday, without rushing, and it stays between us and maintenance."

**Marking, from 0 to 5.** Uses the complaints to show that the fact disappeared, and not the problem (1). Separates an observed state from a supposed cause (1). Removes the name without losing the possibility of an inquiry (1). Adds what helps the receiver, such as the new date (1). The message admits the effect of the old design, without hinting that anybody was hiding things (1).
:::

**One step up.** A principal reads the list of who listens to an event as a list of who learns about whose mistakes, and decides that before the format. The airport's director asked for the dashboard by shift to help the ramp improve. In Monday's meeting, her first question was always "what went wrong with the afternoon?". The dashboard did exactly what she had taught everyone it was for.

## Who creates, who keeps and who delivers
Between the aggregate's decision and the reaction there are three roles, and libraries hand them out in different ways.

| Design | What the aggregate looks like | What happens in a test |
|---|---|---|
| calls a global publisher at once | knows the publisher | testing the enrolment sends e-mails |
| keeps the events in a list | knows nobody | the test looks at the list |
| returns the events as its result | keeps nothing | the test compares the returned value |

The first is the oldest in the DDD community. It is the one Vernon uses in his 2011 essay [@vernon2011b, p. 9]. Microsoft's documentation describes what is awkward about it: the reactions, with their effects, run in the middle of testing a class that has nothing to do with them, and so it prefers the second [@mseventos]. The third takes the idea to its end. The decision becomes a pure function, which takes the state and the request and returns facts.

The last two have an advantage beyond testing. An aggregate that keeps or returns events *does not publish* them, so there is a single point, after the decision, where you choose between the three moments of the "Run it" part. In the first design that choice has already been made, inside the aggregate, and it is always "now".

## The format changes, the fact does not
An event stored yesterday will be read by a program from tomorrow. Overeem and colleagues studied 19 systems and gathered five tactics: version the event, accept a loose format, convert on reading, change in place, and copy everything while converting. They recommend starting with versions and a loose format, and leaving the others for when they are needed [@overeem2021, p. 1-2]. In 8 of the 19 systems, no event is ever changed [@overeem2021, p. 7].

Converting on reading (*upcasting*) preserves the original and keeps the change in one place. Each function goes up *one* version, and the program knows only the newest.

```python rodar
def from_1_to_2(event):
    first, _, last = event["student"].partition(" ")
    return {"version": 2, "first": first, "last": last, "course": event["course"]}


def from_2_to_3(event):
    return {**event, "version": 3, "origin": event.get("origin", "unknown")}


lift = {1: from_1_to_2, 2: from_2_to_3}


def upgrade(event):
    while event["version"] in lift:
        event = lift[event["version"]](event)
    return event


stored = [
    {"version": 1, "student": "Iara Lima", "course": "pottery"},
    {"version": 2, "first": "Davi", "last": "Reis", "course": "pottery"},
    {"version": 3, "first": "Noemi", "last": "Sá", "course": "dance", "origin": "site"},
]
for event in stored:
    new = upgrade(event)
    print(new["version"], new["first"], "|", new["last"], "|", new["origin"])
```

Two things to notice. "Unknown" is an honest answer: nobody recorded the origin at that time, and making up "site" would falsify a fact. And the conversion of the name is a guess. Splitting "Maria da Penha Souza" at the first space gives the last name "da Penha Souza", which may be wrong. Version 1 did not have that information, and no converter can create it.

## The flow nobody wrote down
Fowler points to the larger risk: when a logical sequence runs across several events, it does not appear in any program text, and often it is discovered only by watching the live system [@fowler2017]. A cheap remedy is to declare, next to each reaction, what it announces. With that, the map can be computed.

```python rodar
reactions = {
    "enrolment made": {"charge": ["charge created"], "badge": []},
    "charge created": {"send e-mail": [], "check discount": ["discount given"]},
    "discount given": {"redo charge": ["charge created"]},
    "course full": {"open waiting list": []},
}


def follow(event, path=()):
    if event in path:
        loop = path[path.index(event) :] + (event,)
        print("CYCLE:", " -> ".join(loop))
        return
    for reaction, outputs in reactions.get(event, {}).items():
        print("  " * len(path) + f"{event} => {reaction}")
        for output in outputs:
            follow(output, path + (event,))


follow("enrolment made")
announced = {o for r in reactions.values() for outputs in r.values() for o in outputs}
print("no origin on the map:", sorted(set(reactions) - announced))
```

The program found a real design loop: the charge leads to the discount, which redoes the charge, which may lead to a new discount. Each team sees only its piece, and each piece is right. It also found a line to check: "course full" has a reaction and nobody announces it. Either an announcer is missing, or there is code left over.

A cycle on the map is not always an endless loop, because the second round may decide not to announce. It is a question someone has to answer in writing: *what guarantees that this stops?*

## The same map, taken from people
The computed map shows what the code does. What it *should* do is missing, and that is with the people. *Event Storming* is a workshop in which the team sticks facts on a wall, in order, before talking about screens or tables. Marcos Santos sums up the grammar: events in orange, with a subject and a verb in the past; commands in blue, in the infinitive; in lilac, the policies, which link an event to the command it sets off [@santos2025, p. 20].

The grammar is useful outside the workshop, because it forces you to separate three things that code tends to mix. "The course filled up" is a fact. "Open a waiting list" is a command. "Whenever a course fills up, open the list" is the **policy**, and it has an owner: someone at the school may change it next week. In the program, the policy is the line that registers the reaction. One more reason to keep it somewhere visible.

Compare the two sources. An arrow that exists only on the wall is work still to be done. An arrow that exists only in the code is a rule nobody remembers asking for.

# quebre
## A catalogue of known defects
Ingo Maier and Martin Odersky wrote a critique of the *Observer* pattern in 2012 that is still useful as a checklist. The items closest to our school: reactions work through side effects; the lifetime of each registration has to be managed by hand; and there is no guarantee of consistency when a reaction reads something that another has not yet updated [@maier2012, p. 1-2]. The last is the waiting-list case you saw.

The text also quotes a claim that half of the defects reported in a product cycle at Adobe were in event-handling code, which made up a third of the total. Treat the number as an illustration. It comes from a company presentation, from 2008, about desktop programs, and not from a study published with a described method.

Four defects are frequent in business systems:

- **The command dressed as a fact.** `WelcomeEmailNeeded` looks like the past and is an order. If only one part can react, and the process stops without it, call that part.
- **The anaemic event.** `StudentUpdated` covers a change of address, of name and of course. Whoever reacts has to compare before and after to guess what happened.
- **The early announcement.** The object announces in the middle of the method, and the transaction is undone afterwards. That is why the aggregate *keeps* the event and whoever saves it publishes, as in this lesson's challenge.
- **The swallowed failure.** This lesson's repair notes the failure in a list. If nobody reads the list, it only hides. A noted failure needs an owner and a deadline.

## What was measured, and under which conditions
Luan Lazzari and Kleinner Farias, from Unisinos in Brazil, built the same ordering application in two ways, with events and with REST calls, and added five features, one at a time. With events, each feature was spread over fewer classes: on average 3.2 against 5.4. Yet the average number of dependencies entering and leaving the packages was *higher*: 5.4 in each direction, against 0.8 and 1.6 [@lazzari2023, p. 346]. The study confirms both halves of what you predicted: the features separate better, and the dependencies do not vanish.

::: limite What this study does not settle
It is a single application. The version with events came ready made, from a public example, and the other was written by one of the authors, who had more experience with REST [@lazzari2023, p. 345-346]. It uses Kafka and separate services, far more than a list of functions in memory. And it pays to read the tables beyond the abstract. The abstract says that the version with events also lost on cohesion; the table shows a *higher* cohesion value for it, and the text acknowledges that this result favours it [@lazzari2023, p. 338, 348].
:::

At the same university, Hebert Cabane and Farias compared an application with events and the same application in a single program. According to the abstract, the single program used fewer resources and answered faster [@cabane2024, p. 1]. On response time, however, the manuscript's abstract and conclusion do not agree, so only the use of resources counts as evidence here. Again, these are events between processes. The result is an argument in favour of this lesson's design: start with events *inside* the program and pay for the network only when there is a reason.

In favour of the pattern, the most concrete account we read is that of Prism, a radiotherapy planning system in clinical use at research hospitals. The authors report that separating the links into components of their own eased the development and evolution of the system, and warn that the method takes experience and effort to learn [@sullivan1996, p. 563]. It is an account by the people who proposed the method, about one case.

## Where to wire the reactions
Prism brings a design lesson. The authors separate four ways of integrating and criticise even the one that looks like ours: when the interested part registers *directly* with the announcer, it has to know the announcer, and the code for the link gets mixed with the code for the task. Their proposal is a third component, the **mediator**, which knows both sides and looks after the link only [@sullivan1996, p. 564-565].

At the pottery school, this means that `reactions.append(...)` should not live in the badge module or in the enrolment one. It should live in a wiring file, read from top to bottom, that says "when an enrolment is made, do this and this". That file gives back the view of the whole that was lost in the exchange.

# agora
## Exercises
::: exercicio Fact, order or noise
Classify: (a) `PaymentDeclined`; (b) `SendInvoice`; (c) `RowChanged`; (d) `PlaceReleased`; (e) `NotificationNeeded`.
:::
::: solucao
(a) Fact. The refusal happened and matters to the business, even though it is bad news. (b) Command, in the imperative: it asks for something that may not happen. (c) System event. It occurred, but it says nothing to the people running the school. (d) Fact, with many possible interested parties. (e) Command in disguise. "Needed" expresses the wish of the announcer. Find the fact behind it, such as `DeadlinePassed`, and announce that.
:::

::: exercicio How many reactions fit
Each reaction, carried out at once and compulsory, succeeds 99.9% of the time, independently. The school accepts that at most 1% of enrolments fail because of reactions. How many fit? What changes if the reactions move to after the commit?
:::
::: solucao
We need $0.999^n \ge 0.99$, that is, $n \le \ln 0.99 / \ln 0.999 \approx 10.05$. Ten fit.

After the commit, no enrolment fails because of reactions, whatever $n$ is. In exchange, on average $n \times 0.1\%$ of enrolments produce a reaction that failed and has to be redone. With 10 reactions, about 1 pending item per 100 enrolments. The problem did not shrink: it moved away from the person enrolling and into a list with an owner.
:::

::: exercicio Fix the order without a queue
In the program from the "Predict" part, reverse the order of registration: dashboard first, finance second. The dashboard now sees the cause first. Why is this a weak repair?
:::
::: solucao
The dashboard receives the enrolment, then finance announces and the dashboard receives the charge. The order is right *for these two*. But the correction depends on the order in which the registration lines run, which is not written down as a rule anywhere. Besides, a third reaction, registered before the dashboard and announcing something, brings the defect back. The queue fixes it for any order of registration: an event is delivered only after the previous one has been delivered to every reaction, and a caused event joins the queue after the one that caused it.
:::

::: exercicio The queue respects causes
Prove the last sentence of the previous solution. An event $b$ is *caused* by $a$ if it was announced by a reaction during the delivery of $a$. Show that, with a single queue and one delivery at a time, every reaction that listens to both receives $a$ before $b$. Extend this to indirect causes.
:::
::: solucao
During the delivery of $a$, it has already left the queue and is being delivered to each reaction. Announcing $b$ only places it at the end of the queue. The loop takes the next event only after delivering $a$ to *every* reaction that listens to it. So, when the first delivery of $b$ begins, all deliveries of $a$ have finished. In particular, the reaction that listens to both has already received $a$.

For indirect causes, use induction on the length of the chain $a \to c_1 \to \dots \to b$. The one-step case is proved. If all deliveries of $a$ finish before the first of $c_k$ begins, and all those of $c_k$ finish before the first of $c_{k+1}$ begins, then those of $a$ finish before those of $c_{k+1}$.

The proof uses *one* queue and *one* delivery at a time. With several queues or several copies of the program it no longer holds, and the order between causes becomes a problem for [aula:relogio].
:::

::: exercicio Cancelling is another fact (qualifying level)
The school allows withdrawal within 7 days, and reactions may receive events **out of order**. A reaction keeps the set of active badges. (a) Show a sequence in which the rule "made, add; cancelled, remove" ends up wrong. (b) Propose a state for the reaction that reaches the same result in any order, even with repeats, and prove it. (c) What changes if the same student can enrol again?
:::
::: solucao
(a) "Cancelled(17)" arrives, and then "made(17)". The removal finds nothing, the addition puts it in, and badge 17 stays active for ever.

(b) Keep two sets that only grow: $F$, of enrolments made, and $C$, of cancelled ones. "Made($m$)" does $F \leftarrow F \cup \{m\}$; "cancelled($m$)" does $C \leftarrow C \cup \{m\}$. The active ones are $F \setminus C$. Union is commutative, associative and unaffected by repetition. So the final $F$ and $C$ depend only on *which* events arrived, and not on their order or on how many times, and the same goes for $F \setminus C$.

(c) If the event identifies only the student, the second enrolment never becomes active, because the name is still in $C$. The event has to identify the *enrolment*, which is new each time. This is the definition from the start of the lesson at work: the fact has an identity of its own, different from that of whoever takes part. The construction is called a two-phase set, and it reappears in [aula:crdt].
:::

## A small research plan
**Question.** In the system you work on, how many people can say everything that happens after an event?

**Method.** Choose three events. Ask five people to write down, without looking at the code, all the consequences. Extract the real map, with a program like the one in this lesson or from execution logs. Compare: what was forgotten and what was imagined.

**Variation.** Repeat after creating the single wiring file. Use an *Event Storming* workshop as a second comparison too. The three facilitators interviewed by Marcos Santos, in a dissertation at the Federal University of Sergipe in Brazil, reported initial resistance from teams, so set aside time to explain the exercise [@santos2025, p. 48].

**Threats.** Five people do not represent the company. Whoever wrote the reaction remembers it. And the second round may improve only because it is the second.

# lembrar
## What is still debated
::: debate React in the same transaction or afterwards
The rule "one transaction, one aggregate" leads to reacting afterwards. Vernon recommends it, and asks the people in the business how much delay they accept [@vernon2011b, p. 9]. Microsoft's documentation treats the question as controversial and shows an example in which events are delivered before the commit, in the same transaction [@mseventos].

The two positions answer different constraints. With a single database and reactions that change it, the same transaction removes a whole class of disagreements. The price is added competition and the impossibility of separating the modules later. The common mistake is choosing without knowing that you chose, because the library came with one of the two switched on.
:::

::: debate Thin event or full event
Fowler describes the two ends and their costs: notification forces you to ask back; state transfer spreads copies [@fowler2017]. Helland moves the question to the stability of what is sent [@helland2005, p. 5]. In this lesson's reading, the argument about size is secondary. An event full of "current" data ages badly, and a thin one without the agreed price loses the fact. Khononov uses the reader's yardstick: if the last value written is needed, a short notice and a query; if a delay will do, the state in the event [@khononov2021, p. 246]. The two yardsticks complete each other. The agreed price is stable and goes in the event. The number of places left changes every minute, and whoever is about to promise one should ask.
:::

## Open problems
::: aberto The cost of understanding
The experiment we read compares styles of reaction with small programs and students [@salvaneschi2017, p. 6]. We did not find, in this search, an experiment that compares direct calls with internal events in *change* tasks. **How to investigate:** give two groups the same system in both forms and ask for two changes, one that adds a reaction and another that alters the whole flow. **Hypothesis:** the first favours events, the second favours calls. **Threat:** the quality of the wiring file may decide the result by itself.
:::

::: aberto Which sequences make up an event
Rodrigues's thesis points out that criteria are lacking for saying which sequence of situations characterises an event [@rodrigues2023]. The problem reaches the code when a business fact is composite. Is "change of course" one event or two, "left" and "joined"? **How to investigate:** collect composite events from open systems and check in how many of them a reaction treats the halves as separate facts. **What would change the conclusion:** showing that the split causes no defects as long as the halves carry a common identifier.
:::

::: aberto Changing the format safely
Overeem and colleagues describe tactics from interviews, and do not measure which one fails less [@overeem2021, p. 1]. **How to investigate:** in the history of open projects, find changes of format and check whether old events can still be read by the current version. **Threat:** public repositories hardly ever include the stored data, and it will have to be generated.
:::

## Three sentences to take away
A domain event is a finished fact, with an identity, that someone in the business recognises. Adding a reaction is harmless when it neither reads nor writes what belongs to the others. Decoupling turns the arrow round, and the format of the event becomes the contract.
