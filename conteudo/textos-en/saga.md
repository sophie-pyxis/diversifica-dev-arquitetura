# ideia

## The promise is about the shape of the history

The short definition says what a saga does. The formal one says what it **promises**, and the promise is smaller than it looks. The 1987 paper starts from a long operation that can be broken into smaller transactions, interleaved in any way with other people's transactions [@garciamolina1987, p. 2]. Each piece is a real transaction in its own database. What the whole loses is the property of looking like a single step.

::: definicao Saga and admissible history
A saga is a sequence of transactions $T_1, T_2, \dots, T_n$ with compensating transactions $C_1, \dots, C_{n-1}$. The system guarantees that execution ends in one of these histories:

$$ T_1\, T_2 \cdots T_n \qquad\text{or}\qquad T_1 \cdots T_j\, C_j \cdots C_1 \quad (0 \le j < n) $$

Operations from outside the saga may appear between any two symbols.
:::

The definition is the authors' own [@garciamolina1987, p. 3]. Three things in it tend to go unnoticed.

- **There is no $C_n$.** If the last step committed, the saga is over. Only a design that separates "last step" from "end of the saga" needs to compensate the last one [@garciamolina1987, p. 5].
- **The guarantee doesn't mention the final state.** It says which transactions ran and in what order. Whether the balance is right after $C_1$ is the responsibility of whoever wrote $C_1$.
- **Interleaving is part of the definition.** One saga may see another's partial results, and the authors say so when they distinguish a saga from a nested transaction [@garciamolina1987, p. 4].

The paper also allows longer histories. With a save-point after $T_1$, a crash can produce $T_1\,T_2\,C_2\,T_2\,T_3$: it goes back a little and moves forward again [@garciamolina1987, p. 5]. The authors call the path of compensations **backward** recovery, and running whatever is missing **forward** recovery [@garciamolina1987, p. 7]. The pivot from your first pass is the place where the design swaps the first for the second.

```svg alt="Four histories of a three-step saga, one per line: the first has T1, T2 and T3 in blue; the others stop at T2, at T1 or before the start and go back with C2 and C1 in pink" legenda="A three-step saga allows four histories. Read each line from left to right. Blue is a completed step, pink is a compensation. No line ends with an unmatched step except the first, where all of them were completed."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3"><rect x="14" y="16" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="42" y="41">T1</text><rect x="84" y="16" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="112" y="41">T2</text><rect x="154" y="16" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="182" y="41">T3</text><rect x="14" y="78" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="42" y="103">T1</text><rect x="84" y="78" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="112" y="103">T2</text><rect x="154" y="78" width="56" height="38" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2" stroke-dasharray="5 3"/><text x="182" y="103">C2</text><rect x="224" y="78" width="56" height="38" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2" stroke-dasharray="5 3"/><text x="252" y="103">C1</text><rect x="14" y="140" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="42" y="165">T1</text><rect x="84" y="140" width="56" height="38" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2" stroke-dasharray="5 3"/><text x="112" y="165">C1</text></g><g font-size="15" fill="#a9b7c6"><text x="222" y="41">all completed</text><text x="290" y="103">T3 refused</text><text x="152" y="165">T2 refused</text><text x="14" y="227">nothing happened: T1 refused</text></g><path d="M14 200H386" stroke="#334155" stroke-width="1.5"/></svg>
```

## The idea came from bookkeeping long before microservices

Jim Gray described compensation in 1981, six years before the name "saga". He starts from ledgers: a wrong entry isn't altered, it is annotated and followed by a new compensating entry, which is why the books are a complete history [@gray1981, p. 7]. It is the same rule as the fix in your first pass, where the refund goes in as an entry.

In the same text, Gray uses a travel agent who deals with airlines, car hire firms and hotels. Each organisation sees one complete transaction. The traveller sees only one overall. The agent can't unilaterally cancel what the hotel has confirmed, so needs a transaction that reverses the earlier one [@gray1981, p. 17]. He also sets apart **real actions**, which can be deferred but not undone [@gray1981, p. 18]. That category is the reason a pivot exists.

A timeline shows what each group added:

| Work | What it brought | What changes for a designer |
|---|---|---|
| Gray, 1981 | Compensation as a new entry; real actions | Separate what can be reversed from what can only be deferred |
| Garcia-Molina, 1983 | Application knowledge used to accept non-serialisable orders, with countersteps | Those who know the business say what may be mixed |
| Garcia-Molina and Salem, 1987 | The saga, and a component that runs and recovers it | There is a log, and someone who reads it after a crash |
| Korth, Levy and Silberschatz, 1990 | A formal model of good compensation | The right question is what happens to whoever read the middle |
| Zhang and others, 1994 | Semi-atomicity across autonomous databases | The commit order between steps becomes a design rule |
| Frank and Zahle, 1998 | Countermeasures for missing isolation, in use at a bank | Isolation becomes the application's job |

The rows for 1983, 1994 and 1998 restate only what the abstracts of those works say [@garciamolina1983; @zhang1994; @frank1998]. The last one deserves a note: the authors report that Denmark's largest bank built all its applications with the methods they describe [@frank1998]. The technique was running in production banking long before the word microservice.

## The authors disagree about what good compensation is

Garcia-Molina and Salem say that compensation undoes **from a semantic point of view** and need not return the database to its earlier state [@garciamolina1987, p. 2-3]. That is a definition by intent. It gives you no test for whether a particular compensation is right.

Korth, Levy and Silberschatz supply the test. They call the transactions that read something written by $T$ its **dependents**, and ask whether the final result equals that of a world in which $T$ never existed and only the dependents ran [@korth1990, p. 96-97]. When it does, the history is **sound**. They then show that demanding this every time would be too much, and propose approximate versions [@korth1990, p. 102-103].

Bruni, Melgratti and Montanari treat the subject as a programming language: they build a hierarchy of calculi that starts with sequence alone and gains parallelism, nesting, programmable compensation and exceptions [@bruni2005]. Schuldt and co-authors look at the whole set of concurrent processes and propose a single model for concurrency and recovery [@schuldt2002].

A current architecture book goes back to the idea the 1987 paper avoided. Ford and co-authors describe compensation as reversing the write, even deleting the inserted row, to try to bring the data back to its earlier state [@ford2022, p. 327]. On a statement, deleting the row is the one thing you can't do.

::: debate Three different questions under one name
**Garcia-Molina and Salem** ask whether the saga reaches an end. **Korth and co-authors** ask whether those who read the middle came out unharmed. **Schuldt and co-authors** ask whether many processes behave well together. A saga can pass the first and fail the other two. When someone says "the saga guarantees consistency", ask which of the three was checked. This comparison belongs to the lesson; the authors don't frame it this way.
:::

Design books don't use the word in the same way either:

| Book | What it calls a saga |
|---|---|
| Richards and Ford, 2020 | a mediating service that calls the others and orders an undo when one fails [@richardsford, p. 261-262] |
| Ford and others, 2022 | eight combinations of communication, consistency and coordination; the traditional one is among them [@ford2022, p. 324-325] |
| Khononov, 2021 | a simple flow that matches each event with a command [@khononov2021, p. 150] |

Khononov takes away from the name anything that decides: if there is an `if` to choose the next step, he calls it a process manager [@khononov2021, p. 151]. On this lesson's reading, the code in your first pass, which chooses between undoing and repeating, would already fall under that second name. We follow the 1987 definition, which doesn't make the cut.

## Four neighbours that are not compensation

| Mechanism | When it acts | Did others see the middle? | Who writes the way back |
|---|---|---|---|
| Database rollback | Before commit | No, at the usual isolation | The database itself, from its log |
| Two-phase commit | Before everyone commits | No; those who depend on it wait | The protocol |
| Try, confirm, cancel | Between reservation and confirmation | They see the reservation, by name | The application, with a state of its own |
| Compensation | After commit | Yes | The application, with a business rule |

The third row is Pat Helland's **tentative** operation: one party asks for a commitment and leaves the possibility of cancelling open, and the uncertainty is recorded as reserved stock or allocated credit [@helland2007, p. 9-10 of the PDF]. The difference from pure compensation lies in what other people see. A visible reservation says "this may change". A visible debit says nothing.

Kakugawa's doctoral thesis at the University of São Paulo shows the same preference in another setting. Reviewing a proposal in which each service keeps a list of prior writes, it notes that giving up becomes a matter of removing the item from the list, with no compensating activity [@kakugawa2016, p. 40 of the PDF]. The cost appears straight afterwards: with stages of this kind, a request can suffer starvation, meaning that it waits for a resource for ever [@kakugawa2016, p. 41 of the PDF].

# imagine

## The party hides the people who already have an invitation

The analogy gets the main point right: phoning the hall is a new action, and the statement keeps both. It misleads in three places.

**The party has one organiser.** You remember whom you have booked. A program that crashes halfway remembers nothing that isn't on disk. The list of calls still to make is the central piece of a saga, and the party story takes it for granted.

**The calls get answered.** At the party, the caterers reply "cancelled". On a network, the line can drop after the caterers wrote it down and before you heard. You don't know whether you cancelled. Phoning again is only safe if the caterers can tell that it is the same party.

**The guests drop out of the sums.** Someone bought a train ticket because they received the invitation. Cancelling the hall doesn't refund that ticket. In the vocabulary of Korth and co-authors, that person is a dependent transaction, and their own example is similar: a purchase that is later undone may already have triggered an order to the supplier and put the customer on a mailing list [@korth1990, p. 96]. Undoing the purchase doesn't settle what to do about the order and the list.

# preveja

## The likeliest wrong predictions share a root

I found no experiment that measures how people go wrong when predicting a saga's behaviour. The list below is this lesson's inference from the warnings that technical texts repeat. Repeated warnings suggest a common mistake; they don't measure how common.

**"If it compensated, it went back to the start."** The classic example against this is a flight with 100 seats, 95 already reserved. $T$ reserves 5. Someone else asks for 3 and is refused, because the flight has filled up. Then $T$ is compensated. The count of reservations returns to 95, but the refusal is still counted, and the person who was refused has gone [@korth1990, p. 102]. The authors consider the result acceptable, although it doesn't match a world without $T$.

```python rodar
def reserve(s, n):
    if s["reserved"] + n <= 100:
        return {**s, "reserved": s["reserved"] + n}
    return {**s, "refusals": s["refusals"] + 1}


def cancel(s, n):
    return {**s, "reserved": s["reserved"] - n}


start = {"reserved": 95, "refusals": 10}
with_saga = cancel(reserve(reserve(start, 5), 3), 5)
without_saga = reserve(start, 3)
print("with the compensated saga:", with_saga)
print("if it had never existed:  ", without_saga)
```

Predict before you look: did compensation erase the saga's effect? On the counter it touched, yes. On the other person, no.

**"A failure means it didn't happen."** A step that didn't answer may have happened, may not have happened or may still be happening. [aula:falhaparcial] deals with that state. In a saga it has a consequence of its own: the list of things to compensate must include the **doubtful** step, not only the confirmed ones.

**"Reverse order is compulsory."** It comes from the definition for sequential sagas. In sagas with parallel branches, only the order within each branch and the fork and join points constrain compensation [@garciamolina1987, p. 12]. Azure's documentation also says that undo steps may run in another order or in parallel, and suggests dealing first with the data most sensitive to inconsistency [@azurecompensa]. The part "Line by line" gives an exact condition.

**"Calling the compensation again is dangerous."** That depends on who runs it. The WS-BPEL language settles it in the specification: trying to compensate a scope whose compensation has already run, or was never installed, amounts to an empty activity [@wsbpel2007]. Outside an engine like that, the protection is up to you, with the key per saga and step from the challenge.

# rodar

## Where the refusal sits changes the cost, and you can work out by how much

The code in your first pass shows that the place of the failure decides the direction. The designer's question is still open: in what order should the steps that can be refused go?

Suppose there are $m$ steps before the pivot, with no dependencies between them. Step $i$ is refused with probability $f_i$, independently of the others, and doing plus undoing it costs $w_i$. That cost is wasted only when step $i$ worked and **some later step** refused. A refusal itself costs nothing but the wait. The expected waste is:

$$ E = \sum_{j=1}^{m} \left(\prod_{k<j}(1-f_k)\right) f_j \sum_{i<j} w_i $$

::: teorema Least-waste order
With independent refusals and $0 < f_i < 1$, expected waste is lowest when the steps are in increasing order of the index

$$ r_i = \frac{w_i\,(1-f_i)}{f_i} $$
:::

::: demonstracao
Swap two neighbouring steps, $a$ and then $b$. Let $Q$ be the probability of reaching the pair and $K$ the cost built up so far. Whatever comes after the pair doesn't change, because the probability of getting past both is $(1-f_a)(1-f_b)$ and the accumulated cost is $K+w_a+w_b$ in either order.

With $a$ first, the pair contributes $Q\,[f_a K + (1-f_a) f_b (K + w_a)]$. With $b$ first, it contributes $Q\,[f_b K + (1-f_b) f_a (K + w_b)]$. The terms in $K$ add up to $f_a+f_b-f_af_b$ in both cases and cancel. What remains is that $a$ first is no worse exactly when $(1-f_a) f_b w_a \le (1-f_b) f_a w_b$. Divide by $f_a f_b$, which is positive: $r_a \le r_b$.

An order with a neighbouring pair out of place can therefore be swapped without getting worse. Repeat this and you reach increasing order without ever raising $E$. So that order is the lowest.
:::

The result and proof are this lesson's; swapping neighbours is a common technique in sequencing problems. The index puts an intuition into numbers: what comes first is whatever is **cheap to undo and likely to refuse**. Check it by brute force, with invented numbers:

```python rodar
from itertools import permutations

steps = {
    "check details": (1, 0.10),
    "reserve limit": (4, 0.05),
    "charge fee": (6, 0.02),
    "assess credit": (9, 0.30),
}


def waste(order):
    chance, done, total = 1.0, 0, 0.0
    for name in order:
        cost, refusal = steps[name]
        total += chance * refusal * done
        chance *= 1 - refusal
        done += cost
    return total


def index(name):
    cost, refusal = steps[name]
    return cost * (1 - refusal) / refusal


every = sorted(permutations(steps), key=waste)
for name in sorted(steps, key=index):
    print(f"{name}: index {index(name):.1f}")
print("best: ", round(waste(every[0]), 3), every[0])
print("worst:", round(waste(every[-1]), 3), every[-1])
print("the index found the best:", tuple(sorted(steps, key=index)) == every[0])
```

The best order wastes 0.753 per saga and the worst 4.325, almost six times as much, with the same four steps. Notice that the fee goes last. It costs less to undo than the assessment, but it is hardly ever refused, so moving the person's money early doesn't help you find anything out.

```svg alt="Two horizontal bars compare expected waste per saga: 0.753 in the best order and 4.325 in the worst" legenda="Same steps, opposite orders. Length is the expected waste per saga, in the example's invented unit of cost. The lower order charges and reserves before asking what is most often refused."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><g fill="#e6edf3" font-size="16" font-weight="700"><text x="14" y="30">Best order</text><text x="14" y="126">Worst order</text></g><g fill="#a9b7c6" font-size="15"><text x="14" y="52">details, credit, limit, fee</text><text x="14" y="148">fee, limit, credit, details</text></g><rect x="14" y="62" width="52" height="28" rx="5" fill="#34d399"/><rect x="14" y="158" width="300" height="28" rx="5" fill="#fb8b8b"/><g font-size="17" font-weight="700" fill="#e6edf3"><text x="76" y="82">0.753</text><text x="324" y="178">4.325</text></g></svg>
```

::: limite Where the sum stops holding
Refusals were assumed to be independent. Someone who fails the details check also tends to fail the assessment, and that changes the numbers. Steps may also depend on each other: you can't reserve a limit without knowing what it is. In that case, use the index to order only what is free to move. And $w_i$ must include what no server records: the shock of seeing a charge and then a refund.
:::

## The visible window grows with duration, not with the number of steps

Between a step and its undo, other operations can touch the same data. If they arrive at a rate of $\mu$ per hour, without coordinating (a Poisson process), and the window lasts $W$, the chance of at least one landing inside is:

$$ P = 1 - e^{-\mu W} $$

With two operations an hour on the account, a 5-minute window gives $1-e^{-1/6} \approx 0.154$. A 3-hour window gives $1-e^{-6} \approx 0.998$. The practical conclusion goes against habit: cutting quick steps barely lowers the risk. What lowers it is taking the **waiting** out of the window, by putting the slow assessment before the first visible step.

The model is coarse. People's accounts have peak hours and bursts, and the rate that matters is that of operations that **conflict**, not of all of them.

## Pressing on or going back is a bet on the kind of failure

Before the pivot, a saga faces a choice at every failure: try the step again or compensate. Your first pass assumed that failing means "a definite refusal". In practice the coordinator doesn't know whether the error is transient or permanent, and each new failure is a clue.

Let $\pi$ be the belief that the failure is transient, $q$ the chance of success per attempt in that case, $c$ the cost of an attempt and $G$ the gain from completing: the sale kept plus the compensation avoided. After a failure, Bayes' rule updates the belief:

$$ \pi' = \frac{\pi(1-q)}{\pi(1-q) + (1-\pi)} $$

::: teorema When to stop pressing on
If attempts are independent and costs are constant, the best rule is to try while $\pi\, q\, G > c$ and to compensate the first time that stops being true.
:::

::: demonstracao
Since $0<q<1$, each failure lowers the belief: $\pi' < \pi$ whenever $0<\pi<1$. If $\pi q G > c$, one attempt followed by giving up already has a positive expected gain, $\pi q G - c$, so stopping now isn't best. If $\pi q G \le c$, the current attempt has no positive expected gain, and future ones have even less, because the belief only falls with further failures. Any plan that carries on adds up terms that aren't positive. Stopping is best.
:::

```python rodar
def attempts(belief, success, gain, cost):
    n = 0
    while belief * success * gain > cost:
        n += 1
        failed = belief * (1 - success)
        belief = failed / (failed + 1 - belief)
    return n, belief


for initial in (0.99, 0.90, 0.50):
    n, final = attempts(initial, success=0.6, gain=40, cost=1)
    print(f"initial belief {initial:.2f}: up to {n} attempts, final belief {final:.3f}")
```

The numbers are invented, but the shape of the result is useful. Even someone 99% sure that the error will pass shouldn't press on for ever. The cost $c$ includes the open window: each attempt gives someone else time to read data that may be reversed. The proof and the model are this lesson's.

After the pivot the sum changes in nature. There is no compensation to compare with, so the choice becomes one between retrying and calling a person.

## What has been measured in the laboratory

Psarakis's doctoral thesis, at Delft, implemented sagas and two-phase commit on the same engine and compared them on transfers between accounts [@psarakis2025, p. 60-62 of the PDF]. Three findings matter here.

- With few accounts (100 and 2,000), sagas had much higher throughput. The author gives two reasons: they can batch calls, since they don't require isolation, and the other protocol's locks limit throughput.
- With 5,000 to 10,000 accounts, the two were **comparable**, although two-phase commit gives stronger guarantees. There was less competition for the same account.
- With 5,000 accounts and transfers only, going from 25% to 75% of operations rolled back cut saga throughput by 18%. Even so, it stayed 20% above the alternative in the worst case.

The second finding is the one most often ignored. A saga's speed advantage depends on contention. Without contention, you pay for the missing isolation and get little in return.

::: limite How far these numbers go
Keys were drawn uniformly, and the author warns that real loads may concentrate on a few accounts [@psarakis2025, p. 61 of the PDF]. Each saga had two participants on the same engine, within milliseconds. The experiment says nothing about steps that wait hours for a person, which is the case sagas were proposed for.
:::

Tikir's master's dissertation, at Tallinn's university of technology, compares three versions of the same ordering system: two-phase commit, a saga with a coordinator and a choreographed saga. Each version received 100 simulated people for a minute, in ten repetitions, on a single computer [@tikir2024, p. 50-53].

| Measure | Two-phase | Saga with coordinator | Choreographed saga |
|---|---|---|---|
| Orders per second | 48.9 | 53.6 | 74.6 |
| Response on success, under load | 70 ms | 67 ms | 40 ms |
| Response when the last step fails, under load | 32 ms | 85 ms | 30 ms |
| Total processor use | 10.5% | 14.4% | 12.1% |

The third row shows the price of compensation: in the version with a coordinator, failing at the end takes longer than completing. The design of the experiment limits what you can read into it. Both sagas use asynchronous messages and the two-phase version uses synchronous calls, so style and means of communication vary together. All the services share one machine, with no real network. The gain is also worked out on the larger value: the text says the choreographed version processes 34% more than two-phase commit, while the usual sum, $74.6/48.9$, gives 53% more.

The result also goes against a prediction. Ford and co-authors expect the error path to be slower without a coordinator, because the services have to settle matters among themselves [@ford2022, p. 332-333]. Here it was 30 ms against 85 ms. That isn't a refutation: the prediction is about synchronous calls. It is a reminder that the book's ratings are judgement, with no measurement in those pages.

The two studies don't contradict each other. In Delft, with little contention, the saga's advantage vanishes. In Tallinn it appears, but together with a change in the means of communication. Neither measures the cost this lesson considers central: how many people decided on the strength of data that was later reversed.

# linhas

## The history on disk must be written before the effect

In your first pass, the history receives a step after it has worked. In memory, that is fine. On disk there is a dangerous moment: the effect has happened and the record hasn't. A crash there leaves an effect that nobody knows to compensate.

The component described in 1987 writes each saga command to the log **before** acting, along with the compensation's parameters. After a crash, it reads the log, finds the sagas with no end record and carries on from there [@garciamolina1987, p. 7-8]. The paper also describes what we would now call a library: routines that write to ordinary tables and an always-active process, the *saga daemon*, that scans those tables [@garciamolina1987, p. 11]. The modern coordinator is a direct relative of that process.

The program below crashes the saga at **every** possible moment and shows what is left after recovery.

```python rodar
class Crash(Exception):
    pass


STEPS = ["reserve", "charge"]


def run(note_first, crash_at):
    effects, log, clock = set(), [], [0]

    def moment():
        clock[0] += 1
        if clock[0] == crash_at:
            raise Crash

    try:
        for step in STEPS:
            if note_first:
                log.append(("about to", step))
                moment()
            effects.add(step)
            moment()
            log.append(("done", step))
            moment()
        return "completed"
    except Crash:
        mark = "about to" if note_first else "done"
        for kind, step in reversed(log):
            if kind == mark:
                effects.discard(step)
        return "clean" if not effects else "left over: " + ", ".join(sorted(effects))


for note_first, moments in ((False, 4), (True, 6)):
    print("notes before the effect:", note_first)
    for k in range(1, moments + 1):
        print("  crash at moment", k, "->", run(note_first, k))
```

Noting only afterwards, two of the four crashes leave something behind. Noting the intention first, none of the six does. The price is in one word of the code: `discard`. It accepts removing what isn't there. Recovery now also compensates steps that **may never have happened**, so every compensation has to respond well to "there is nothing to undo".

```svg alt="Timeline with three marks: note about to, effect and note done. The band between the effect and the second note is red, with the text the log doesn't know" legenda="Time runs to the right. A crash in the red band leaves an effect with no record of completion. Only the note on the left, made beforehand, warns you to check."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><rect x="190" y="70" width="110" height="50" fill="#4a2327"/><path d="M20 95H380" stroke="#a9b7c6" stroke-width="2.5"/><path d="M382 95l-12 -7v14z" fill="#a9b7c6"/><circle cx="70" cy="95" r="9" fill="#34d399"/><circle cx="190" cy="95" r="9" fill="#facc15"/><circle cx="300" cy="95" r="9" fill="#6aaeff"/><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="70" y="50">about to</text><text x="190" y="50">effect</text><text x="300" y="50">done</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="70" y="146">in the log</text><text x="190" y="146">in the service</text><text x="300" y="146">in the log</text></g><text x="245" y="186" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">here, the log doesn't know</text><path d="M245 168V124" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/></svg>
```

## The undo can arrive before the do

Compensating what may not have happened opens a new race. The reservation request got stuck in the network. The coordinator gave up and sent a cancellation. The cancellation arrives first, finds nothing and replies that all is well. Then the late reservation arrives, and the service accepts it. The saga ended as compensated, and there is a limit on hold that nobody will release.

```python rodar
def service(remembers_cancelled):
    reservations, cancelled = set(), set()

    def cancel(saga):
        if remembers_cancelled:
            cancelled.add(saga)
        if saga not in reservations:
            return "nothing to cancel"
        reservations.remove(saga)
        return "cancelled"

    def reserve(saga):
        if saga in cancelled:
            return "refused, saga already cancelled"
        reservations.add(saga)
        return "reserved"

    return reserve, cancel, reservations


for remembers in (False, True):
    reserve, cancel, reservations = service(remembers)
    print("remembers cancelled:", remembers)
    print("  1st, cancel:", cancel("s1"))
    print("  2nd, reserve:", reserve("s1"))
    print("  held at the end:", sorted(reservations))
```

The protection is to store the cancellation even when there is nothing to cancel. The MicroProfile LRA specification has a neighbouring rule: a participant that knows it will never be able to compensate must remember that until it is told it may forget, because message delivery isn't guaranteed [@lra2023]. Remembering has a cost and a time limit. The record can be deleted only once the longest possible delay in the network and the queues has passed, and that maximum is a decision you make.

One case isn't convincing. Suppose each message can arrive twice and in any order. That is two reservations and two cancellations for the same saga, which makes six different orders. Since the saga was cancelled, none of them should leave a reservation.

```python rodar
from itertools import permutations


def stays_held(messages, remembers_cancelled):
    reserved = cancelled = False
    for message in messages:
        if message == "cancel":
            reserved, cancelled = False, True
        elif not (remembers_cancelled and cancelled):
            reserved = True
    return reserved


orders = set(permutations(["reserve", "reserve", "cancel", "cancel"]))
for remembers in (False, True):
    bad = sum(stays_held(order, remembers) for order in orders)
    print(
        "remembers cancelled:",
        remembers,
        "->",
        bad,
        "of",
        len(orders),
        "orders leave a reservation held",
    )
```

Without the memory, half the orders end badly: all those whose last message is a reservation. With it, none does. This is a good test for any saga participant, and it takes few lines because the number of orders is small. Listing them all is stronger than drawing a few at random.

## A compensation is sound when it commutes with what came in between

Now the question from Korth and co-authors, in a version small enough to prove here. Treat each operation as a function that takes a state and returns another. Two operations **commute** when the order doesn't change the result.

::: teorema Sound compensation by commutativity
Let $T$ be a step and $C$ its compensation, with $C(T(s)) = s$ for every state $s$. Let $d_1, \dots, d_m$ be operations from other transactions, run between $T$ and $C$. If $C$ commutes with each $d_i$, and if the same $d_i$ would have run without the saga, then the final state equals that of a world in which $T$ and $C$ never existed.
:::

::: demonstracao
The history is $T, d_1, \dots, d_m, C$. Since $C$ commutes with $d_m$, the history $T, d_1, \dots, C, d_m$ leads to the same state. Repeat with $d_{m-1}$ and carry on to $d_1$. After $m$ swaps the history is $T, C, d_1, \dots, d_m$. By hypothesis, $T$ followed by $C$ returns the initial state $s$. What remains is $d_1, \dots, d_m$ applied to $s$, which is the history without the saga.
:::

The general form is Theorem 1 of the 1990 paper [@korth1990, p. 101]. The second hypothesis, "the same $d_i$ would have run", looks like a detail and is the weakest point. A program with an `if` chooses its operation according to what it read. The authors insist on this: it is why they treat transactions as programs, not as lists of reads and writes [@korth1990, p. 97 and 101].

The four cases below test both hypotheses.

```python rodar
def add(n):
    return lambda s: {**s, "balance": s["balance"] + n}


def set_to(n):
    return lambda s: {**s, "balance": n}


def interest(s):
    return {**s, "balance": round(s["balance"] * 1.10, 2)}


def withdraw_90(s):
    if s["balance"] >= 90:
        return {**s, "balance": s["balance"] - 90}
    return {**s, "refusals": s["refusals"] + 1}


start = {"balance": 100, "refusals": 0}
fee = add(-20)
cases = [
    ("deposit of 30", add(30), "add 20", add(20)),
    ("deposit of 30", add(30), "back to 100", set_to(100)),
    ("interest of 10%", interest, "add 20", add(20)),
    ("withdrawal of 90, with a test", withdraw_90, "add 20", add(20)),
]
for name, other, undo, compensate in cases:
    with_saga = compensate(other(fee(start)))
    without_saga = other(start)
    print(
        f"{name} + {undo}: {with_saga['balance']} against {without_saga['balance']},",
        "sound" if with_saga == without_saga else "not sound",
    )
```

The first case is the fix from your first pass: additions commute. The second is the old-snapshot mistake. The third is a surprise: giving back the 20 leaves the person with 108 instead of 110, because the 2 of interest on the fee were never paid. The fourth breaks the other hypothesis, since without the saga the withdrawal would have been accepted.

Notice what the proof doesn't ask for: it doesn't require $T$ to commute with anything. The authors prefer to place the demand on $C$ because compensation is less exposed to the people who use the system [@korth1990, p. 101]. That is useful design advice. When you can't change the product, change the form of the undo.

## The order of undoing matters only between steps that don't commute

The same reasoning answers the doubt about reverse order. If $C_1$ and $C_2$ commute, either order will do. If they don't, reverse order is the one that keeps each $C_i$ acting on the state its own $T_i$ left.

With parallel branches, replace "sequence" with "dependency". Draw an arrow from $A$ to $B$ when $B$ needed $A$. Compensate in any order that respects the arrows backwards. The 1987 paper gives the particular case: all the compensations in a child process come before the compensations of what the parent did before creating it. It adds that, if $T_2$ read data from $T_1$ in a parallel process, compensating $T_1$ doesn't oblige you to compensate $T_2$ first [@garciamolina1987, p. 12].

One trap hides inside the tools. The LRA specification calls participants in reverse order, but warns in a note that this doesn't guarantee strictly sequential compensation: a participant may reply that it is still compensating and finish later [@lra2023]. If your rule depends on order, wait for each undo to **complete**, not for the reply to the call.

## Compensatable, pivot, repeatable is the only shape that always ends well

Your first pass recommends putting everything that can be refused before the pivot. You can prove that this shape is necessary, not a preference. Classify each step:

- **C**, compensatable: it can be refused, and it has an undo that completes one day.
- **P**, pivot: it can be refused, and it has no undo.
- **R**, repeatable: it completes one day if repeated, and it has no undo.

The three roles and the order between them come from the model of Frank and Zahle. In a 2004 paper, Frank describes the pivot as the part that decides the fate of the global transaction, with the compensatable ones always before it and the retriable ones after [@frank2004, p. 224]. Azure's page uses the same names [@azuresaga]. Frank shows that the order works. The wording below adds the converse: outside it, there is always an execution that ends badly. That proof is this lesson's.

::: teorema The shape that always ends
A sequential saga ends, for every combination of refusals, in "all done" or "all compensated" if and only if its sequence of types has this shape: zero or more C, at most one P, zero or more R.
:::

::: demonstracao
**The shape is sufficient.** Consider the first definite refusal. It doesn't occur in an R, by definition. If it occurs in a C or in the P, every earlier step is a C, because the shape puts no P or R before them. All of them have an undo that completes, and the saga ends compensated. If there is no refusal, it ends done.

**Outside the shape, something can be left over.** If the sequence doesn't have the shape, there is a step that can be refused (C or P) after a step with no undo (P or R). Choose the execution in which everything works up to that step and it is refused for good. The step with no undo is done and can't be compensated. The refused step won't be done. The saga is in neither of the two endings.
:::

```python rodar
from itertools import product


def always_ends(types):
    for refusals in product([False, True], repeat=len(types)):
        done = []
        for kind, refused in zip(types, refusals):
            if refused and kind != "R":
                if any(earlier != "C" for earlier in done):
                    return False
                break
            done.append(kind)
    return True


good = ["".join(t) for t in product("CPR", repeat=3) if always_ends(t)]
print(len(good), "of 27 sequences:", good)
```

Of the 27 three-step sequences, seven will do, and they are exactly the ones with the shape. No coordinator, however reliable, repairs the other twenty. It is a property of the **business**, which is why the conversation about order happens with those who know the product.

The theorem also shows where the hard part is. "Completes one day" is a strong assumption. The 1987 paper puts it in a footnote: for purely forward recovery, you must assume that every step will eventually succeed if it is retried enough times [@garciamolina1987, p. 9]. "Break it on purpose" begins where that assumption falls.

## Money in the middle needs a place of its own

A saga releases each database early, so an audit can run between two steps. If the amount has left one account and hasn't reached the other, the total doesn't add up. The 1987 solution is to keep the amount in transit **in the database itself**, in a relation created for it, and to tell whoever needs to see the total [@garciamolina1987, p. 15]. The authors recommend designing that place from the start.

```sql rodar
create table entries (step int, account text, amount int);
insert into entries values
  (0, 'source', 100), (0, 'target', 40),
  (1, 'source', -50), (1, 'in transit', 50),
  (3, 'in transit', -50), (3, 'target', 50);

select p.step,
       sum(e.amount) filter (where e.account <> 'in transit') as accounts_only,
       sum(e.amount) as with_transit
from range(0, 4) as p(step)
join entries e on e.step <= p.step
group by p.step
order by p.step;
```

At steps 1 and 2, anyone adding up only the accounts loses 50. Anyone who includes the transit sees 140 throughout. The intermediate state is still visible, but now it has a **name** and it counts. The same device works for reserved credit, orders being picked and places awaiting confirmation.

## Countermeasures trade isolation for information

Azure's documentation lists three common anomalies: lost updates, dirty reads and reads that change between two steps. It also lists countermeasures [@azuresaga]. The abstract by Frank and Zahle already treated isolation as something the application implements through countermeasures [@frank1998]. The table joins that list to what this lesson has proved.

| Countermeasure | What it does | Which hypothesis it protects | What it charges |
|---|---|---|---|
| Semantic lock | Marks the data as "in progress" | Readers know it may change | Someone waits or is refused; deadlock is possible |
| Commutative update | Adds and subtracts, never sets a value | $C$ commutes with the middle | Not every rule is an addition |
| Pessimistic view | Removes options early, in the compensatable steps, and gives options back late, in the repeatable ones | Whoever reads the middle sees less than there is, never more | Changes the order of the business and turns away possible sales |
| Reread the value | Checks before writing | The decision uses current data | Restarts under contention |
| Version file | Stores operations and applies them in the right order | Do and undo swapped | Space and a retention period |
| Choice by risk | Saga for low value, transaction for high | Caps the loss | Two paths to maintain |

The rule for the pessimistic view is Frank's: for stock, the reduction goes in a compensatable step and the increase goes in a retriable one, so that nobody uses information that is too optimistic [@frank2004, p. 225]. The paper is blunt about the starting point: in databases like these, classical consistency isn't a useful property, because the database is almost always inconsistent [@frank2004, p. 224].

No row gives isolation back. Each protects one hypothesis and leaves the others exposed. A badly designed semantic lock also brings deadlock back, which is the subject of the last exercise.

# quebre

## A compensation that fails is a state, not an exception

The 1987 paper already asked what happens when the compensation hits an error in its own code. The answer is blunt: the system is stuck, because it can neither abort nor complete. The authors offer two ways out. One is to have an alternative block of code. The other is manual intervention, which they call inelegant and practical, with one advantage: while someone makes the repair, the saga holds no locks [@garciamolina1987, p. 10].

Korth and co-authors are stricter in their model: once started, compensation must finish, and aborting it makes no sense [@korth1990, p. 96]. LRA sits in between. It tries again periodically and, if the participant declares that it can't, there is a final state by that name, `FailedToCompensate` [@lra2023]. Azure states that compensation doesn't always work and that sometimes only manual intervention solves it, with an alert and a recorded reason [@azurecompensa].

Compare the three positions with a sum. **Transient** failures yield to repetition: if each attempt works 90% of the time, independently, three attempts reach 99.9%. **Permanent** failures, such as a closed account or a program error, never yield. Suppose 200,000 sagas a day, 2% compensated and 0.5% of those with a permanent failure, all invented numbers. That is 20 cases a day for a person to resolve. It defines a queue, a deadline and a named owner, and it belongs in the project's budget.

There is an earlier choice: not to compensate. Ford and co-authors compare compensation with recording the state the saga is in, answering the person at once and correcting behind the scenes, at the price of data out of step for a while [@ford2022, p. 351-352, 356]. If the loan's welcome message fails, undoing the credit would be absurd. The saga stops at `contracted, message pending`. In this lesson's vocabulary, the message was a repeatable step that someone had placed among the compensatable ones.

::: exemplo More attempts make the permanent case worse
A team sets up endless retries to "guarantee" compensation. The account has been closed. The undo fails for ever, occupies the consumer and hides the alert among thousands of identical attempts. The right design classifies the error: transient goes back to the queue with growing waits; permanent becomes a state with an owner. Where those messages go is the subject of [aula:dlq].
:::

## A documented case: refunds in Pix, under today's rules

Pix, Brazil's instant payment system, offers compensation on a national scale, with public rules and public results. The transfer is the step with no undo. The refund is another transaction. I use the regulation in the consolidated version that the central bank displayed on 26 December 2026, and version 4.4 of the implementation guide. Reading the mechanism as a saga is this lesson's choice; the rules don't use the term.

| Design question | Rule in force | What has changed since 2021 |
|---|---|---|
| Can the undo fail? | Yes: it presupposes a balance in the recipient's account (art. 41-A) | Since 2024, for errors in Pix Automático (recurring payments), the payer's bank refunds from its own funds and then tries to recover them |
| Can it be partial? | Yes, in several parts, up to the total (art. 40) | The same |
| Is there a semantic lock? | Funds are blocked as soon as the notice arrives, and topped up whenever money comes in (art. 41-D) | In 2021 the block was immediate and could be partial; the automatic top-up applies since 1 July 2026 |
| Is there a time limit? | The refund starts within 90 days (art. 41-A) | The same for the general case |
| Are those who read the middle reached? | Yes: the recovery of funds traces later transactions (arts. 78-F and 78-N) | It didn't exist; it was created in August 2025 |
| Does the undo have an undo? | Whoever was debited contests the refund as a suspicious transaction, within 80 days | The 30-day cancellation request, in art. 41-G, was revoked with effect from 1 July 2026 |
| What is left out? | Disputes about the deal behind the payment (art. 41-B) | The same |

The rules and the date of each wording are in the consolidated text [@bcb1]. Tracing came with Resolução BCB No. 493 of 28 August 2025 [@bcb493]. The block that tops itself up and the end of the 30-day cancellation came with Resolução BCB No. 559 of 23 April 2026 [@bcb559]. The 80-day limit is in the guide [@guiamed, p. 14 and 33]. The consolidated text already lists amendments taking effect in 2027, so check the version before applying it.

Three choices deserve a saga designer's attention.

**The reach now extends to dependent transactions.** The guide requires notices to go also to the banks of the other people identified in the tracing, and the notice states which layer the transaction is in, counting from the root [@guiamed, p. 15]. That is the set of dependents from Korth and co-authors, drawn as a graph. If the analysis of a transaction in the middle is rejected, the system cancels the notices that have lost their path to the root [@guiamed, p. 15]. Compensation follows the arrows of dependency.

**The lock has a time limit.** The recipient's bank analyses the case within 7 calendar days. If the payer's bank doesn't request the refund within 72 hours of the analysis, the system closes the process and the funds are released [@guiamed, p. 15-16]. A semantic lock without that limit would hold an innocent person's money indefinitely.

**The final state gives the reason.** Each request ends as fully accepted, partly accepted or rejected, and a rejection states the cause: no balance, closed account or other [@guiamed, p. 16-17]. That is why statistics exist.

## How many compensations fail, measured across a whole country

The central bank publishes, month by month, what became of the accepted claims [@bcbdados]. I added up the 36 months available, from November 2023 to October 2026, in three periods of twelve. The query dates from 26 December 2026. The total printed is the sum of the outcomes; in the last period it exceeds the published total of accepted claims by 33.

```python rodar
periods = {
    "Nov 23 to Oct 24": (919999, 564081, 2812482, 99867, 174617),
    "Nov 24 to Oct 25": (739666, 767203, 2416691, 95569, 180043),
    "Nov 25 to Oct 26": (486193, 697492, 1994827, 138364, 170439),
}
amounts = {
    "Nov 23 to Oct 24": (6.365, 0.544),
    "Nov 24 to Oct 25": (7.506, 0.665),
    "Nov 25 to Oct 26": (7.922, 0.969),
}
outcomes = ("in full", "in part", "no balance", "account closed", "other reason")
for period, counts in periods.items():
    total = sum(counts)
    shares = ", ".join(f"{o} {100 * c / total:.1f}%" for o, c in zip(outcomes, counts))
    accepted, returned = amounts[period]
    print(f"{period}: {total} accepted")
    print(f"  {shares}")
    print(f"  of the amount in reais, {100 * returned / accepted:.1f}% came back")
```

In the latest period, out of every 100 accepted claims, 14 came back in full, 20 in part and 66 didn't come back. The dominant cause is the lack of a balance: the money had already moved on. By value, about 12% came back.

```svg alt="Bar split into five parts for 100 accepted claims between November 2025 and October 2026: 14 in full, 20 in part, 57 with no balance, 4 with a closed account and 5 for another reason" legenda="Each band is a share of 100 accepted claims, from November 2025 to October 2026. Green and yellow came back, in full or in part. The pink band is the compensation that arrived after the money had left."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><g stroke="#0f1419" stroke-width="2"><rect x="14" y="30" width="52" height="54" fill="#34d399"/><rect x="66" y="30" width="74" height="54" fill="#facc15"/><rect x="140" y="30" width="213" height="54" fill="#f472b6"/><rect x="353" y="30" width="15" height="54" fill="#c084fc"/><rect x="368" y="30" width="18" height="54" fill="#a9b7c6"/></g><g font-size="17" font-weight="700" fill="#0f1419" text-anchor="middle"><text x="40" y="63">14</text><text x="103" y="63">20</text><text x="246" y="63">57</text></g><g font-size="15" fill="#e6edf3"><rect x="14" y="104" width="14" height="14" fill="#34d399"/><text x="36" y="117">back in full</text><rect x="200" y="104" width="14" height="14" fill="#facc15"/><text x="222" y="117">back in part</text><rect x="14" y="136" width="14" height="14" fill="#f472b6"/><text x="36" y="149">no balance</text><rect x="200" y="136" width="14" height="14" fill="#c084fc"/><text x="222" y="149">account closed: 4</text><rect x="14" y="168" width="14" height="14" fill="#a9b7c6"/><text x="36" y="181">other reason: 5</text></g><text x="14" y="212" font-size="15" fill="#a9b7c6">100 accepted claims</text></svg>
```

::: limite What this series lets you say
The share of value that came back rose from 8.9% to 12.2% between the last two periods, and tracing arrived in the middle. Coinciding in time doesn't prove cause. Over the same interval the claims channel changed, so did the number of claims and, perhaps, the type of scam. The proportion of full refunds even fell, from 17.6% to 13.9%. The series counts suspected fraud, where someone is racing to withdraw. An ordinary commercial saga faces less haste on the other side. Use the figure as a reminder that "the undo always completes" is a hypothesis, not as the rate to expect in your system.
:::

## When the other party refuses the undo

On 11 August 2020, Citibank was due to process 7.8 million dollars of interest on a loan and sent the entire principal, almost 894 million, from its own money. The person operating the system ticked one of the three boxes required, and two people who checked didn't see the error. The next day, the bank asked for the money back. Those managing about half the amount returned it promptly. The rest, more than 500 million, went to court [@citibank2022, p. 2-5].

The bank lost the first trial. Only in September 2022 did the appeal court conclude that it was entitled to seek the money back [@citibank2022, p. 1-2]. The account comes from the opinion of one of the judges, who agreed with the outcome.

Read the case in this lesson's vocabulary. The step was a pivot and was treated as compensatable. The undo depended on the will of third parties, and "completes one day" took two years and a lawsuit. No automatic retry would have helped. What would have helped lies **before** the pivot: the amount sent was more than a hundred times the one expected, and a range check would have refused the step.

## Whoever has already worked on top of the step that was undone
Dan Ariely, Emir Kamenica and Dražen Prelec paid students to build Lego figures, at a price that fell with each unit. For some, the finished figures piled up on the desk. For others, the person running the experiment took each figure apart while the next was being built. The pay was the same. The first group built 10.6 on average; the second, 7.2 [@ariely2008, p. 674-675].

The other experiment in the paper brings the surprise. Students marked letters on sheets of paper. Some sheets were examined and filed with the name of whoever had done them. Others went on a pile, with nobody looking. Others went straight into the shredder. People did 9.03 sheets in the first case, 6.77 in the second and 6.34 in the third. The difference between being **ignored** and being **shredded** wasn't statistically significant [@ariely2008, p. 673].

Keep both numbers in mind. A saga shreds work by design, and sometimes it has to. Ignoring is another decision, and almost always one that nobody took.

### Eighty-four minutes of film
The scene is composite and fictional, with invented figures. A subtitling studio serves production companies. The order is a saga: reserve the translator, reserve the revision, confirm the film's licence with the client. If the licence doesn't come through, the system compensates and returns the translator's diary to its earlier state.

Marisol translated 61 of the 84 minutes over two nights. On Thursday, at 8.10 am, the film is no longer on her list. There is no message. Her diary shows two free days. She asks in the group whether she has lost a file.

Nobody has lost anything. Caetano wrote the compensation as requested: "release the reservation". On his dashboard, the month is perfect: 140 orders, 21 compensated, 21 compensations completed. In 8 of them work had started, adding up to 46 hours of translation. The dashboard has no such column.

Neusa, in sales, starts orders before the licence is signed. She has a reason: competitors start on the same day, and in 119 of the 140 orders it worked out. She assumed that the translator was told "by the system". Caetano assumed that she was told by sales. Both assumed it in good faith, and the message fell between them.

### A person's hours don't come back with a write
The technical reading helps. The diary is data, and it goes back. The two nights are a **real action**, in Gray's sense, and they don't. Once someone starts to work, the reservation stops being a step that can be undone for free. The design didn't record that passage.

| Route | Gains | Costs |
|---|---|---|
| Reserve the translator only after the licence | no lost hours | two more days on **every** order, and some clients |
| Keep the order; when undoing, say why and pay for the hours worked | the speed stays | about £1,150 a month, at £25 an hour |
| Only say so | costs next to nothing | the translator knows why she worked for nothing |

They choose the second, with a rule: after eight hours of work, the saga doesn't go back on its own. It stops and calls Neusa, who decides whether to press the client. What the contract and the law require to be paid for work done is a question for the legal team, and not one of Caetano's parameters. The price of the choice is Neusa's: the cost of haste, which never showed, now comes out of the sales budget.

### What these studies don't allow
The two experiments of 2008 have 104 and 40 participants, in universities, with tasks of no importance. Dana Chandler and Adam Kapelner took the idea to about 2,500 people in a real online market for small tasks. One group knew that the work would be thrown away. Compared with those who were given no explanation at all, they didn't do less: they did it **worse**, with precision about 7 points lower. And when asked afterwards, those people didn't say they had seen less meaning in the task [@chandler2013, p. 12-15]. For your team, this suggests not waiting for a complaint: the effect may show in the quality first.

These are tasks of a few minutes, done by strangers. A translator who comes back every month has more to lose, and also more ways to respond. That extension is this lesson's.

**One step up.** A principal adds one question to the table of steps: between the step and its undo, **who** has already started to work, and how do they find out? A director notices the word "completed". She asked for a dashboard that showed compensations without failures, and she got 100%. If she wants to know what the haste of starting before the licence costs, she has to ask for the column that will give her a worse number.

::: exercicio Write the message the saga sends
The compensation has taken a job already under way off someone's list. Write the automatic text, in up to five sentences.
:::
::: solucao
One version: "Marisol, the order for film 311 was cancelled today at 8.10 am, because the client didn't obtain the licence. The reason has nothing to do with your translation. The file with the 61 minutes you finished has been kept, and the hours logged so far will be paid at the end of this month. If your log of hours is incomplete, reply by Friday. The person who decided and can explain is Neusa, in sales."

**Marking, from 0 to 5.** Says what was undone and when (1). Gives the true reason, and separates it from the quality of the work (1). Says what happens to what had already been done: file and payment (2). Gives a person's name, and not "the system" (1). A "we apologise for any inconvenience" that takes the place of the reason loses a point. And the payment may only be promised if it has really been agreed.
:::

## Sagas in production, told by those who ran them

**Halo 4, match statistics.** Caitie McCaffrey, who worked on the service, describes sagas in production for writing each match's result to every participant's record. The talk's example uses **forward** recovery: if writing one person's result fails, the write is repeated, which is why each one must be idempotent [@mccaffrey2015, p. 80-87]. There is no compensation, because deleting the other people's statistics would make sense to nobody. It is the R R R case of the theorem on shape.

The talk sums up the delivery rule like this: the forward step, at most once; the compensation, at least once. If the log has the start of a step and no end, the state isn't safe, and the saga aborts and compensates [@mccaffrey2015, p. 74-76]. It is the field version of the log experiment.

**Danske Bank, foreign exchange.** Dragoni and co-authors followed the replacement of a critical system with microservices. The team chose message-based choreography, to decouple the services, with at-least-once delivery [@dragoni2017, p. 10-11]. The study describes the architecture and its scaling, and reports neither compensations nor failure rates. That is a common limit in these accounts: they tell you about the building, not about what broke.

**What the tools leave to you.** Dürr, Lichtenthäler and Wirtz implemented the same saga in four technologies. In one of them there is a single failure workflow for the whole saga, so unnecessary compensations may run. In another, carrying on after the coordinator crashes is the developer's responsibility [@durr2022, p. 144-145]. Both situations call for a compensation that tolerates "there is nothing to undo". The assessment is qualitative and covers 2021 versions.

## The law writes compensations too

In a commercial system, some of the undo actions aren't the team's to choose. Brazil's consumer protection code lets a person withdraw within 7 days from a contract made away from business premises, and orders the immediate return of the amounts paid, adjusted for inflation [@cdc1990, art. 49]. For the design, that brings three requirements: the purchase stays compensatable for at least 7 days after delivery, the refund isn't equal to the original amount, and the rule has an outside source that may change.

Compare it with the commutativity theorem. "Adjusted for inflation" is the third case in the experiment, the one about interest: giving back 20 isn't enough to match the position of someone who went without the money. The law noticed what an addition with the opposite sign doesn't.

## What studies of sagas don't yet support

Read the work that compares tools with care. Here are some possible criticisms, using the studies' own data.

**Štefanko, Chaloupka and Rossi (2019)** implemented the same order in four Java tools. In the scenario with 10,000 orders, one completed 5,657 and another produced 19,791 orders, almost twice the number requested, because the same events were redelivered [@stefanko2019, p. 489]. That is the most valuable finding: without idempotency, repetition duplicates. The timing comparison, on the other hand, is weak. The scenario ran three times and the table shows the **best** run [@stefanko2019, p. 489]. There is no measure of variation, and the versions tested date from 2019.

**Daraghmi, Zhang and Yuan (2022)** propose running the steps on an in-memory copy and writing to the main database only when all of them succeed, and they report better performance than an ordinary saga [@daraghmi2022, p. 1 and 7]. The design leaves a question open: if the memory fails between the reservation and the write, what happens? The window has moved. The text also has a sum that doesn't add up. In the test with 70% errors, it gives 63% of one kind and 17% of another, which makes 80%, whereas the announced ratio of 9 to 1 would give 7% [@daraghmi2022, p. 21-22]. It looks like a typing error and doesn't change the authors' conclusion, but it shows why you redo other people's sums.

**Padilha (2018)**, at the University of São Paulo, builds a language with transactional support for processes and states the limit: the engine catches the exception, interrupts the instance and leaves recovery to external tools [@padilha2018, p. 66 of the PDF]. The candour is useful. When a tool promises sagas, ask whether it **runs** the undo or only announces that someone ought to.

::: limite What I didn't find
The Pix series gives the proportion of compensations that fail in a payment scheme. In this search we didn't find the equivalent for sagas inside a company: proportion of failures, time to manual resolution and cost of each case. Accounts by those who run them, such as Halo's and Danske Bank's, describe the design and are silent about those numbers. This describes our search and doesn't prove that no such study exists.
:::

## When a saga is the wrong answer

Your first pass gave three situations. The theory and the design books add three more.

**The other transactions decide with an `if` on your data.** Credit limits, single places and minimum balances are like this. The commutativity theorem doesn't protect someone who was refused while the saga held the resource. Korth and co-authors conclude that data still open to reversal should be exposed only to transactions that meet the conditions, while the others should wait [@korth1990, p. 105]. In practice: either a named reservation or a transaction.

**Contention is low and the participants are yours.** The Delft experiment showed comparable throughput with thousands of accounts [@psarakis2025, p. 61 of the PDF]. If the data can live together, a local transaction is cheaper to write, to test and to explain.

**The services were cut too fine.** Richards and Ford give the hardest advice: don't run transactions across services, repair their size and keep the saga for the exceptions [@richardsford, p. 260, 263]. Khononov says the equivalent from the inside: a saga is no remedy for a badly cut aggregate [@khononov2021, p. 150]. The sign is frequency. If nearly every operation of the day crosses the same two services, the line is in the wrong place. All three speak from experience, with no measurement cited.

# agora

## Exercises, from the basics to a qualifying paper

::: exercicio Count the histories
A saga has 5 steps and no save-points. How many admissible histories are there? In how many of them does step 3 appear?

::: solucao
There are 5 ways to stop and compensate, for $j = 0, 1, 2, 3, 4$, plus the complete history: 6. Step 3 appears when $j \ge 3$, that is, for $j=3$ and $j=4$, and in the complete history: 3 histories. In two of them $C_3$ appears as well.
:::
:::

::: exercicio Classify and order
A library sells tickets for a workshop. The steps are: send the ticket by message, check that the person meets the minimum age, reserve the place, charge the card. Sending may take a while, but it goes out one day. The charge can be refused and can be refunded. Classify each as C, P or R and propose an order.

::: solucao
Checking the age is a read: it can refuse and leaves nothing to undo, so it counts as a C with zero cost. Reserving the place is C, with the undo "release". Charging is C, with the undo "refund". Sending the ticket is R: it doesn't come back, but it completes.

One valid order is C C C R: check age, reserve, charge, send. By the index $r_i$, the check has $w=0$ and comes first. Between reserving and charging there is a dependency: you don't charge for a place that may not exist. Sending can't come before any step that refuses, by the theorem on shape. There is no P here, and the shape allows that.
:::
:::

::: exercicio Work out the order
Three steps are free to move before the pivot: $A$ with $w=10$ and $f=0.5$; $B$ with $w=2$ and $f=0.1$; $C$ with $w=30$ and $f=0.6$. Find the best order and the expected waste.

::: solucao
The indices are $r_A = 10 \cdot 0.5/0.5 = 10$, $r_B = 2 \cdot 0.9/0.1 = 18$ and $r_C = 30 \cdot 0.4/0.6 = 20$. The order is $A, B, C$.

The waste adds two terms. Refusal at $B$ after $A$: $0.5 \cdot 0.1 \cdot 10 = 0.5$. Refusal at $C$ after $A$ and $B$: $0.5 \cdot 0.9 \cdot 0.6 \cdot 12 = 3.24$. Total: $3.74$. Notice that $C$ has the highest chance of refusal and still goes last, because undoing it is expensive.
:::
:::

::: exercicio Repair the compensation for interest
In the commutativity experiment, the fee of 20 left before interest of 10%, and giving back 20 left 108 instead of 110. Write a compensation that gives 110. Is it still right if there is also a deposit of 30 after the interest?

::: solucao
The undo has to give back $20 \cdot 1.10 = 22$: the amount adjusted for all the interest applied since the fee. With the deposit of 30 after the interest, the history is $100 \to 80 \to 88 \to 118 \to 140$. Without the saga: $100 \to 110 \to 140$. They match.

The general rule: keep the accumulated interest factor $F$ between the fee and the refund and give back $20F$. It works because each operation in between has the form $x \mapsto ax + b$, and the difference between the two worlds is multiplied only by the factors $a$. If the middle contains a test, like the withdrawal of 90, the rule fails again.
:::
:::

::: exercicio Find the hole in the log
A coordinator notes "about to" before and "done" after. On recovery, for each step with "about to" and no "done", it asks the service whether the step happened and compensates only if the answer is yes. Show an execution that leaves an effect behind.

::: solucao
The step's request is delayed in the network. The coordinator crashes, comes back and asks. The service answers "it didn't happen", which is true at that moment. The coordinator doesn't compensate and closes the saga. The delayed request arrives and is accepted. An effect is left over.

Asking doesn't close the case, because the answer is about the past. You need an action that blocks the future: the remembered cancellation, as in the experiment where the undo arrives before the do.
:::
:::

::: exercicio Qualifying level: semantic locks and deadlock
Several sagas use semantic locks: they mark each resource as "in progress" and, if they meet another saga's mark, they wait. A mark is removed only when the saga completes or compensates.

(a) Give an execution with two sagas and two resources in which neither moves. (b) Prove that, if all resources have a total order and every saga marks them in increasing order, there is no deadlock. (c) What changes if a repeatable step, after the pivot, also needs a new mark?

::: solucao
(a) $S_1$ marks $x$. $S_2$ marks $y$. $S_1$ asks for $y$ and waits for $S_2$. $S_2$ asks for $x$ and waits for $S_1$.

(b) Suppose there is a deadlock: a cycle $S_1, S_2, \dots, S_k, S_1$ in which each saga waits for a resource marked by the next. Let $r_i$ be the resource that $S_i$ is waiting for, marked by $S_{i+1}$. Saga $S_{i+1}$ has already marked $r_i$ and is now waiting for $r_{i+1}$. Since it marks in increasing order, $r_i < r_{i+1}$. Going round the cycle, $r_1 < r_2 < \dots < r_k < r_1$, which is impossible.

(c) Before the pivot, a deadlocked saga has a way out: compensate and release its marks. After the pivot it doesn't, because it can't go back. If it asks for a new mark out of order, the cycle may contain nobody who is allowed to give way. There are two solutions: require every mark to be obtained before the pivot, which makes the later steps truly repeatable, or keep the same increasing order after it too, and then the proof in (b) holds. The first is quicker to check in a review, because it looks only at the position of the pivot.
:::
:::

## A research plan that fits in a term

**Question.** In what proportion of an online shop's compensations had someone already read the data that was reversed?

**Why it matters.** The theory says that the problem lives in dependent transactions. The experiments cited measure throughput and latency, not dependents.

**Method.** Use Online Marketplace, a benchmark for data management in microservices that includes transactions across services and criteria for atomicity and invariants [@laigner2024, p. 2-3 and 7]. Implement checkout as a saga. For each compensation, record the reads made by other transactions between the do and the undo. Vary three factors: length of the window, concentration of keys and refusal rate.

**Measure.** The fraction of compensations with at least one dependent and, among them, the fraction in which the dependent would have decided differently. The second requires rerunning the dependent without the saga, which is the test from Korth and co-authors.

**Threats to validity.** The load is synthetic, and the key concentration you choose decides much of the result. So publish the whole curve, not one point. Compare the measured fraction with $1-e^{-\mu W}$: if they differ a lot, the Poisson model won't do, and that is a result too.

# lembrar

## The current debate is about who should carry the weight

Helland argued in 2007 that, at very large scale, managing uncertainty ends up in the hands of whoever writes the application, as reserved stock and allocated credit. He describes this as more complicated than using distributed transactions and closer to how businesses actually work [@helland2007, p. 9-10 of the PDF].

A recent line of work rejects that resignation. Laigner and co-authors heard from more than 120 practitioners and researchers, conclude that several challenges can't be solved by engineering practices alone, and call for support from data systems [@laigner2021, p. 1]. Psarakis describes teams going to extremes to keep workflows transactional and points out that compensation becomes difficult when changes are concurrent [@psarakis2025, p. 45 of the PDF]. That work and the Beldi system bring transactions inside the platform. Beldi offers *opacity*: not even a transaction that is going to be aborted sees an inconsistent state [@zhang2020, p. 4 and 11 of the PDF].

::: debate Who is right, and under what condition
**Helland** is right when the participants have different owners. No platform will merge a shop's database with a hotel's, and the cancellation rules are already in the contract. **Laigner and Psarakis** are right when all the services belong to one company and run on one platform: there, writing compensation by hand repeats work the system could do. What decides is the boundary of ownership, not the number of services. This synthesis is the lesson's.
:::

## Open problems, and how to approach each

::: aberto Atomicity at an acceptable cost
**Question.** How much of the cost of atomicity across services is unavoidable? In Online Marketplace, guaranteeing all-or-nothing and controlling concurrency appeared as dominant costs on both platforms tested, and the authors list new algorithms for them as a necessary direction [@laigner2024, p. 12-13].
**Method.** The same load, three versions: a saga, a saga with semantic locks and a platform transaction.
**Data.** Throughput, latency at the 99th percentile and the **number of invariants broken**, which is often missing.
**Threat.** Comparing a well-tuned version with a default one. State the tuning effort spent on each.
**What would change the conclusion.** If a saga with no countermeasures hardly ever breaks invariants under realistic contention, the case for the platform weakens.
:::

::: aberto Compensating when programs make decisions
**Question.** Which classes of dependent program tolerate compensation? The 1990 theorems ask for programs without branches or for other conditions that the authors themselves call severe [@korth1990, p. 104]. The difficulty with concurrent changes is still on record in 2025 [@psarakis2025, p. 45 of the PDF].
**Method.** Write down the acceptable relation between the two worlds, such as "nobody ended up overdrawn", and use property-based testing to look for counterexamples.
**Data.** Real rules from one domain, with the acceptable relation written by those who know the business.
**Threat.** Testing isn't proof: the absence of a counterexample depends on the cases generated.
**What would change the conclusion.** An analysis that decided tolerance from the code, for a useful class of programs.
:::

## What to take into a design review

- Ask for the sequence of types. If there is a refusal after a step with no undo, no coordinator will solve it.
- Ask who reads the data between the do and the undo, and whether they decide on the strength of it.
- Ask what happens when the undo arrives before the do.
- Ask for the name of the state in which compensation has failed, and the name of the person who looks after it.
- Ask whether a local transaction would do. Sometimes the best saga is the one that was never written.
