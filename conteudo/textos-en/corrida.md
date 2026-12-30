# ideia
## A data race and a race condition are different faults
The first pass said that the result depends on who gets there first. That describes the symptom. To diagnose it, you need to separate two things that the trade calls by the same name. One is a property of the **accesses to memory**. The other is a property of the **result**. A program can have the first without the second, the second without the first, both or neither.

::: definicao Conflict and data race
Two accesses are in **conflict** when they touch the same memory location, come from different threads and at least one of them writes. There is a **data race** when two conflicting accesses are not ordered by the "happened before" relation and at least one of them is not a synchronising operation. The "happened before" relation is defined in the Line by line part. This form follows the text of the Go memory model [@gomem2022].
:::

::: definicao Race condition
Let $E$ be the set of possible executions of a program for a fixed input, and $\Phi$ what is expected of the result. There is a **race condition** when two executions in $E$ differ only in the relative order of the concurrent actions, one satisfies $\Phi$ and the other violates $\Phi$. (This wording belongs to this lesson, to fix the meaning of the term in the text.)
:::

The difference lies in what each definition asks. The first looks at the program and the language, and a tool can check it without knowing what the program is for. The second needs $\Phi$. Unless somebody says that "the board must go down by one for each coat handed out", no tool knows that 9 is wrong.

```svg alt="A table of four cases: a correct program with no data race; a tolerated race in x86 code; the board in this lesson, with no data race and a wrong result; and the classic case, with both" legenda="The columns ask about the accesses. The rows ask about the result. The board in this lesson sits at the bottom left: each access is atomic and the sum still comes out wrong."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="140" y="22" text-anchor="middle" font-size="15" fill="#a9b7c6">no data race</text><text x="305" y="22" text-anchor="middle" font-size="15" fill="#a9b7c6">with a data race</text><rect x="58" y="34" width="164" height="104" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="140" y="60" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Correct program</text><text x="140" y="88" text-anchor="middle" font-size="15" fill="#a9b7c6">one lock covers</text><text x="140" y="110" text-anchor="middle" font-size="15" fill="#a9b7c6">read and write</text><rect x="228" y="34" width="164" height="104" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="310" y="60" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Tolerated race</text><text x="310" y="88" text-anchor="middle" font-size="15" fill="#a9b7c6">stop flag,</text><text x="310" y="110" text-anchor="middle" font-size="15" fill="#a9b7c6">in x86 code</text><rect x="58" y="146" width="164" height="104" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="140" y="172" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">This board</text><text x="140" y="200" text-anchor="middle" font-size="15" fill="#a9b7c6">atomic accesses,</text><text x="140" y="222" text-anchor="middle" font-size="15" fill="#a9b7c6">split sum</text><rect x="228" y="146" width="164" height="104" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="310" y="172" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">The classic case</text><text x="310" y="200" text-anchor="middle" font-size="15" fill="#a9b7c6">plain balance,</text><text x="310" y="222" text-anchor="middle" font-size="15" fill="#a9b7c6">no lock at all</text><text transform="translate(24 88) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">result</text><text transform="translate(43 88) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">always right</text><text transform="translate(24 198) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">result</text><text transform="translate(43 198) rotate(-90)" text-anchor="middle" font-size="15" fill="#a9b7c6">can be wrong</text></svg>
```

## The name has changed hands since 1992
Netzer and Miller wrote the paper that put the vocabulary in order because, in their view, the literature used "race condition" with no agreement on what it was [@netzer1992, report, p. 1]. They proposed two kinds. A **general race** breaks determinism, and is a fault in a program that should always give the same result. A **data race** makes a critical section stop being atomic, and is a fault in a program that protects its data with critical sections. A footnote in the paper records that other people preferred the names "atomicity race" and "determinacy race" [@netzer1992, report, p. 1].

The most common meaning today is another one. It came out of the study of memory models and speaks only of unordered accesses, with no mention of critical sections. That is why a sentence from 1992 and one from 2022 can both say "data race" and mean different things. The table shows how each source carves up the subject.

| Source | Term | What it requires | What it leaves out |
|---|---|---|---|
| Netzer and Miller [@netzer1992] | general race | a conflict whose order could have been different | whether the program was meant to be deterministic |
| Netzer and Miller [@netzer1992] | data race | a conflict that could happen at the same time | serialised conflicts, even in arbitrary order |
| Savage and others [@savage1997, pp. 392-393] | data race | a conflict with no explicit mechanism to prevent simultaneity | whether the sum is right |
| Flanagan and Freund [@flanagan2009] | race condition | a conflict with no "happened before" order | whether the sum is right |
| Go memory model [@gomem2022] | data race | an unordered conflict, with at least one ordinary access | a conflict between two atomic accesses |
| CWE-362 [@cwe362] | race condition | a window of time in which other code alters a resource that should be exclusive | whether the window is in memory, a file or a network |

Look at Flanagan and Freund: the paper on the FastTrack detector uses "race condition" for what the Go model calls a data race. CWE, the catalogue of software weaknesses used in security, uses race condition for a breach of exclusivity or atomicity in any resource. When you read a report, look for the definition before the number. In this lesson, "data race" always has the Go meaning and "race condition" the meaning of the second definition.

::: debate Does "fearless" Rust have data races?
The Rust documentation promises that safe code has no data races, and warns on the same page that the language does not prevent race conditions in general [@rustonomicon]. Yu, Song and Zhang studied 18 concurrency bugs in three Rust projects and reported three data races in safe code [@yu2019].

The two statements seem to contradict each other. The way out is in the definition. All three cases use atomic variables, and the example the paper works through is an atomicity violation: check a flag, then act on it. Under the Rust and Go definitions, atomic accesses do not form a data race. The study found real race conditions and used the older name for them. This reading belongs to the lesson, not to the study.
:::

## The board from the first pass has no data race in Python
It is worth applying the definitions to the program you have already run. The Python documentation says that reading `d[key]` is atomic, that writing a key is safe across threads and does not corrupt the dictionary, and that `d[key] = d[key] + 1` is **not** atomic, because it takes several accesses [@pythreads]. The dictionary is never broken. The board is wrong. It is a pure race condition, from the family that Lu and others call an **atomicity violation**: a stretch of code that should count as a whole was cut in the middle [@lu2008].

That page describes the build of Python without the global interpreter lock, called *free-threaded*, which has existed since 3.13 [@pyfree]. With the global lock on, most internal operations already queue up [@pythreads]. Neither build promises that your two-part sum will run in one piece. Anyone who says "I don't need locks in Python" is mixing up the column and the row of the table: the interpreter looks after the accesses, and the result is still up to you.

The program below takes the idea to its limit. It is in C, a language in which a data race leaves the program with no defined meaning. Every access to the board is atomic, so there is no data race. The wait in the middle plays the part of the `Barrier`.

```c rodar
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

atomic_int coats = 10;
atomic_int have_read = 0;

void *hand_out(void *unused) {
    int seen = atomic_load(&coats);
    atomic_fetch_add(&have_read, 1);
    while (atomic_load(&have_read) < 2) { }
    atomic_store(&coats, seen - 1);
    return NULL;
}

int main(void) {
    pthread_t iara, bento;
    pthread_create(&iara, NULL, hand_out, NULL);
    pthread_create(&bento, NULL, hand_out, NULL);
    pthread_join(iara, NULL);
    pthread_join(bento, NULL);
    printf("On the board: %d\n", atomic_load(&coats));
    return 0;
}
```

The board says 9 on every run. Changing the ordinary type to an atomic type removed the data race and left the whole fault in place. Keep this case for the day somebody suggests "make the variable atomic" as a fix: the operation that has to be atomic is the **hand-out**, and the hand-out has two parts. In C, `atomic_fetch_sub` would do both at once.

## A single thread can race too
If a data race needs two threads, a program with one thread is safe from it. It is not safe from a race condition. In JavaScript on Node, an `async` function runs without interruption until the next `await`. At the `await` it gives up its turn, and another function can run. The cut in the middle of the sum is back, now in a place you can point to with your finger.

```js rodar
let coats = 10;
const pause = () => new Promise((carryOn) => setTimeout(carryOn, 0));

async function handOut(person) {
  const seen = coats;
  await pause();
  coats = seen - 1;
  return `${person} read ${seen}`;
}

const notes = await Promise.all([handOut("Iara"), handOut("Bento")]);
console.log(notes.join("\n"));
console.log("On the board:", coats);
```

There is no weak memory here, no lock and no luck: each line runs whole, and the result is wrong every time. The same goes for `asyncio` in Python, the subject of the next lesson. This changes the usual advice. Using an event loop instead of threads cuts the **switching points** from "anywhere" to "every `await`". Code review gets shorter, because you can search for every `await` that falls between a read and the write that depends on it. The fault is still possible.

## Atomic with respect to what
"A single step" was the phrase in the first pass. It has a precise version. A stretch of code is **atomic** when every result the program can produce is equal to that of some execution in which the stretch runs with nobody in the middle. The stretch may even be interrupted. What must not happen is that the interruption shows in the result.

Three neighbouring properties are often taken for one another:

- **Sequential consistency**: the result is the same as if all the operations of all the processors had been executed in some single order, with those of each processor in the order of its program. The definition is Lamport's [@lamport1979]. It speaks of loose reads and writes.
- **Linearisability**: each operation on an object seems to happen all at once, at some instant between the call and the reply. The definition is Herlihy and Wing's [@herlihy1990, p. 463]. It speaks of an object's operations, such as "hand out" or "enqueue".
- **Serialisability**: a set of transactions, each with several accesses, is equivalent to some execution one at a time [@berenson1995]. It speaks of groups of operations over several objects.

Herlihy and Wing proved that linearisability is **local**: if each object is linearisable, so is the whole system [@herlihy1990, p. 470]. That guarantee is good for composing objects and misleading for composing **actions**. The board in C has linearisable reads and writes. The sequence "read, then write" is not. So a whole library of "thread-safe" structures can be put together into a program full of race conditions.

::: exemplo Two hand-outs, two records
Suppose `hand_out()` returns the number left on the board. Iara's call and Bento's overlap in time. If one returns 9 and the other 8, the record is linearisable, whoever got the 9: there is an instant for each call that explains both replies. If both return 9, no instant explains them, because in any queue the second hand-out starts from 9 and returns 8.

Now suppose that Iara's call **finished** before Bento's began. Then only 9 for her and 8 for him will do. Linearisability respects real time between operations that do not overlap. Serialisability, in its usual definition, accepts any queue. So a serialisable system may, in principle, reply with an old past without breaking the definition, which surprises anyone who expected to see their own write.
:::

## Close relatives that need a different remedy
Not every concurrency fault is a race, and not every race is cured by a lock. The table helps to separate them.

| Fault | What you see | Does a lock fix it? |
|---|---|---|
| Atomicity violation | a stretch cut in the middle, as on the board | yes, if it covers the whole stretch |
| Order violation | B uses something A has not prepared yet | in general no: B must wait for A |
| Deadlock | each part waits for the other and nothing moves | no: it usually comes from the locks |
| Check, then use (*TOCTOU*) | the condition held at the check and no longer holds at the use | only if check and use are both inside it |
| Stale read through reordering | the write exists, but the other thread cannot see it yet | yes, because the lock also orders memory |

Lu and others examined 74 real bugs that were not deadlocks. In 24 of them there was an order violation, and the authors note that a lock does not guarantee that A happens before B [@lu2008]. Anyone who knows only one remedy tends to get a third of the cases wrong. The lessons **Transaction: all or nothing**, **Reading and writing at the same time** and **Distributed locks** deal with the remedies for the database and for several machines. Here they appear only where they help to understand the race.

# imagine
## The board is right about the old copy and misleads you about time
The analogy is right on the central point: the mistake is born between looking and writing, and each person acts properly on the information they have. It also shows why the fault is silent. Nobody sees an error message on a board.

It misleads in three places. The first is the **single board**. In the square, anyone who looks sees what is written now. In a computer with several cores, a write can spend some time in a private queue before it appears to the others. The Line by line part shows a result that no wooden board would allow: both people write, both look afterwards, and both see an empty board.

The second is **"at the same time"**. The scene suggests a clock on the wall that everyone can see. Lamport showed that, in a system with separate parts, there is sometimes no answer to "which event came first": what exists is a partial order, given by the messages exchanged [@lamport1978, pp. 558-559]. Two actions are concurrent when neither can have influenced the other, whatever time each clock shows.

The third is **rarity**. Iara and Bento cross paths once per campaign. A service handles thousands of requests a second, and a one-in-a-million coincidence becomes routine. The analogy hides the scale, and it is scale that turns a curiosity into a loss.

# preveja
## The most common mistake is to protect a piece of it
Predicting 8 is the answer of someone who runs the program in their head one line at a time. That habit works for a sequential program and fails here for a reason that has been studied. Strömbäck, Mannila and Kamkar analysed 137 exam answers from an introductory concurrency course in Sweden, over two years. About 55% were right in the first year and 56% in the second. Among the wrong ones, one of the categories found in both questions was the **critical section that is too small** [@stromback2021, pp. 697-698]. It is the same mistake as in the Break it on purpose part: the lock around the write, and the read left outside.

The authors offer a useful explanation. For each wrong answer, they looked for a rule under which it would be right. Several would be right if using a lock inside a function stopped the whole function from running in parallel [@stromback2021, p. 698]. If you have ever thought so, your reasoning was consistent. It was the rule that was different: a lock protects what lies between taking and releasing it, and only against those who take the **same** lock.

The study has limits that the authors state: a single university, written answers and no measure of how hard each idea is. Work by Traversaro, Delzanno and Guerrini, with 184 participants in Italy, used a musical environment in which you can hear the lack of synchronisation, and also concluded that the misconceptions need targeted intervention [@traversaro2024]. The two studies agree on one point: practising by trial and error teaches little, because a wrong program usually looks right.

## Three intuitions that fail even experienced people
- **"I ran it a hundred times, so it is right."** Repeating without controlling the order visits nearly always the same orders. The next part does this sum.
- **"I added a pause and the error went away."** The pause changes the chance, and the possibility is still there. Lu and others found the pattern in real fixes: of the 23 faulty patches they examined at Mozilla, 6 had only lowered the probability of the error [@lu2008].
- **"This is too rare to matter."** Engineers at AWS wrote that human intuition is poor at estimating the probability of "extremely rare" combinations in systems that handle millions of requests a second [@newcombe2015]. It is a report from practice, with no measurement, and the sum in the next part shows why it makes sense.

# rodar
## How many orders there are, and how many are right
The `Barrier` forced one order. How many others were there? The cleanest model has $n$ people, and each does two things: reads, and then writes what they read minus 1. An execution is a queue of the $2n$ actions in which each person reads before writing.

::: teorema Counting the orders
With $n$ people there are $(2n)!/2^n$ possible orders. A board that starts at $c$ ends at $c-n$ in exactly $n!$ of them: those in which nobody reads between another person's read and write.
:::

::: demonstracao
*Total.* There are $(2n)!$ queues of $2n$ distinct actions. For each person, half of the queues put the read before the write, and the $n$ conditions are independent, because swapping one person's two actions does not touch anyone else's. That leaves $(2n)!/2^n$.

*Right ones.* Say that one person's write **comes from** another write when the value read was written by that other one, and that it comes from the start when the value read is $c$, the initial one. Each write puts down 1 less than what was read. So the value of a write is $c$ minus the length of the chain that leads from it back to the start. The final value is that of the last write. It equals $c-n$ if, and only if, its chain has all $n$ writes. In that chain, each person reads after the previous write and, of course, before their own. The $n$ pairs then come one after another, without mixing. Conversely, if the pairs do not mix, each read sees the previous write and the chain has length $n$. The number of ways to queue up $n$ whole pairs is $n!$.
:::

The program walks through every order and checks the sum.

```python rodar
from collections import Counter
from math import factorial


def final_values(people):
    """Goes through every order of 'read' and 'write' and counts each final value."""
    count = Counter()

    def walk(board, seen, step):
        if all(p == 2 for p in step):
            count[board] += 1
        for i in range(people):
            if step[i] == 0:
                walk(board, seen | {i: board}, step[:i] + (1,) + step[i + 1 :])
            elif step[i] == 1:
                walk(seen[i] - 1, seen, step[:i] + (2,) + step[i + 1 :])

    walk(10, {}, (0,) * people)
    return count


for n in range(2, 6):
    count = final_values(n)
    total = sum(count.values())
    assert total == factorial(2 * n) // 2**n and count[10 - n] == factorial(n)
    print(
        f"{n} people: {total} orders, {count[10 - n]} right ({count[10 - n] / total:.4f})",
        dict(sorted(count.items())),
    )
```

With two people, 2 of 6 orders are right. With five, 120 out of 113,400. The right fraction is $n!\,2^n/(2n)!$, and it plummets. Look at the rest of the distribution too: with five people, the typical error is to lose two or three hand-outs, not one.

```svg alt="A grid with Iara's actions across and Bento's upwards; two paths go round the central point, marked with an X, where both have already read 10" legenda="Each execution is a path from the bottom corner to the top corner, moving right or up. Only the two paths along the edge give 8. The other four go through the centre, where both people have read and neither has written. A lock around the pair closes the centre."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="100" y="60" width="200" height="180" rx="0" fill="#17202c"/><path d="M100 60V240" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M200 60V240" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 60V240" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 240H300" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 150H300" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 60H300" fill="none" stroke="#3a4a5e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="200" cy="150" r="16" fill="#4a2230" stroke="#fb8b8b" stroke-width="2.5"/><path d="M193 143L207 157M207 143L193 157" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 240H300V60" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 240V60H300" fill="none" stroke="#6aaeff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="9 7"/><circle cx="100" cy="240" r="6" fill="#e6edf3"/><circle cx="300" cy="60" r="6" fill="#e6edf3"/><text x="150" y="262" text-anchor="middle" font-size="15" fill="#a9b7c6">reads</text><text x="250" y="262" text-anchor="middle" font-size="15" fill="#a9b7c6">writes</text><text x="200" y="284" text-anchor="middle" font-size="15" fill="#e6edf3">Iara →</text><text x="88" y="200" text-anchor="end" font-size="15" fill="#a9b7c6">reads</text><text x="88" y="110" text-anchor="end" font-size="15" fill="#a9b7c6">writes</text><text x="52" y="40" text-anchor="middle" font-size="15" fill="#e6edf3">Bento ↑</text><text x="312" y="150" text-anchor="start" font-size="15" fill="#34d399">Iara first</text><text x="200" y="46" text-anchor="middle" font-size="15" fill="#6aaeff">Bento first</text><text x="312" y="176" text-anchor="start" font-size="15" fill="#fb8b8b">both</text><text x="312" y="196" text-anchor="start" font-size="15" fill="#fb8b8b">read 10</text></svg>
```

::: limite The scheduler does not draw orders at random
The fraction in the theorem is **not** the chance of the fault showing up in production. It treats every order as equally likely. A real computer lets each thread run thousands of instructions before switching, so the orders along the edge are far more common than the model suggests. The model counts possibilities. To talk about chance, you have to talk about time.
:::

## The chance depends on the width of the window and on the traffic
Suppose requests arrive at random, $\lambda$ per second on average, independently of one another (a Poisson process). Each one reads on arrival and writes $w$ seconds later. Two requests collide when they arrive less than $w$ apart. A given request escapes when there is no other arrival in the $w$ seconds before it or in the $w$ seconds after it. The chance of no arrivals in a window of size $2w$ is $e^{-2\lambda w}$. So:

$$ \Pr[\text{a request collides with another}] = 1 - e^{-2\lambda w} $$

The simulation uses random numbers with a fixed seed and is there to check the formula. The request and window figures are made up for the lesson.

```python rodar
import math, random


def measure(per_second, window, requests=200_000, seed=7):
    dice = random.Random(seed)
    arrivals, now = [], 0.0
    for _ in range(requests):
        now += dice.expovariate(per_second)
        arrivals.append(now)
    together = 0
    for before, this, after in zip(arrivals, arrivals[1:], arrivals[2:]):
        together += this - before < window or after - this < window
    return together / (requests - 2)


print("requests/s  window  formula  simulated")
for per_second, window in [(1, 0.005), (20, 0.005), (200, 0.005), (200, 0.0005)]:
    formula = 1 - math.exp(-2 * per_second * window)
    print(
        f"{per_second:10}  {window * 1000:4.1f} ms  {formula:.4f}   {measure(per_second, window):.4f}"
    )
for chance in (0.01, 0.0001):
    print(
        f"chance {chance}: {math.ceil(math.log(0.05) / math.log(1 - chance))} runs for a 95% chance of seeing it once"
    )
```

Three readings come out of the table. At 1 request a second, 1 request in 100 already crosses another. At 200 a second, nearly nine in ten cross, without a line of the program having changed: **the fault grows with the success of the product**. And cutting the window to a tenth has the same effect as cutting the traffic to a tenth, because only the product $\lambda w$ matters.

The model assumes a single counter that everyone competes for. If each person touches their own row in the database, $\lambda$ is the rate of requests **for that row**. It also assumes independent arrivals, which fails when somebody arranges the meeting on purpose. The Break it on purpose part shows shops attacked in this way. And the window grows with load, because a busy server takes longer between reading and writing.

## A lock trades the error for waiting, and the sum is the same
A lock around the hand-out brings the error to zero. The requests that would have collided now queue. The length of that queue comes out of the same two numbers, $\lambda$ and $w$. The lock is busy for a fraction $\lambda w$ of the time. If $\lambda w$ goes past 1, more work arrives than the lock lets through, and the queue grows without end. The simulation shows what happens before that, again with made-up numbers.

```python rodar
import random


def mean_wait(per_second, inside, requests=200_000, seed=7):
    """One lock, one person at a time. Returns the mean wait at the door, in milliseconds."""
    dice = random.Random(seed)
    now = free = total = 0.0
    for _ in range(requests):
        now += dice.expovariate(per_second)
        enters = max(now, free)
        total += enters - now
        free = enters + inside
    return 1000 * total / requests


print("requests/s  inside the lock      busy  mean wait")
for per_second, inside in [(20, 0.005), (100, 0.005), (160, 0.005), (190, 0.005), (190, 0.0005)]:
    busy = per_second * inside
    print(
        f"{per_second:10}  {inside * 1000:12.1f} ms  {busy:8.1%}  {mean_wait(per_second, inside):8.2f} ms"
    )
```

From 100 to 190 requests a second the traffic does not even double, and the mean wait goes up almost twenty times. That is why "keep only what you need inside the lock", the advice from the first pass, has such a large effect: with a tenth of the time spent inside, the wait all but disappears. The advice has a limit that this lesson has already shown. The read is part of what you need. Anyone who shrinks the lock until the read is left out trades the wait for the error. The lesson **Little's law in a service** goes further into the relation between arrivals, waiting and load.

## Why repeating the test helps little and controlling the order helps a lot
The last lines of the simulation answer a tester's question. If each run has a chance $p$ of showing the fault, $r$ runs show it at least once with chance $1-(1-p)^r$. To reach 95%, it takes 299 runs when $p$ is 1 in 100 and 29,956 when it is 1 in 10,000. And nobody knows $p$ beforehand. Passing a thousand runs says little.

The alternative is to take the decision away from chance. CHESS, from Microsoft, controls the scheduler and forces each run of the test through a different order, starting with those that have the fewest forced thread switches; when it finds the error, it can repeat it [@musuvathi2008]. Burckhardt and others showed that even random choice can carry a guarantee, if it is done well. Their method, called **PCT**, draws priorities for the threads instead of drawing each step.

::: definicao Depth of a bug
The depth $d$ is the smallest number of demands of the form "action $a$ before action $b$" that guarantee the bug will appear. An order violation usually has depth 1. An atomicity violation, like the one on the board, usually has depth 2 [@burckhardt2010].
:::

::: teorema The PCT guarantee [@burckhardt2010]
In a program with at most $n$ threads and $k$ steps, each run of PCT finds a bug of depth $d$ with a chance of at least $\dfrac{1}{n\,k^{\,d-1}}$.
:::

The paper proves the general case. The case $d=1$ fits here and shows the idea.

::: demonstracao The depth 1 case
The bug appears when $a$ happens before $b$. Let $B$ be the thread that executes $b$. Suppose, as in the paper's formal definition, that the demand can be met: whenever $B$ is about to execute $b$ and $a$ has not happened yet, there is another thread ready to run. With $d=1$, PCT draws the priorities at the start and does not change them. It always lets the ready thread with the highest priority run.

With chance $1/n$, thread $B$ gets the lowest priority. In that case, whenever $B$ is about to execute $b$ and $a$ has not happened, there is another thread ready, with a higher priority, and that is the one that runs. So $b$ does not happen before $a$. The program ends with $a$ before $b$, and the bug appears. The chance is at least $1/n$.
:::

Compare it with the naive draw, which tosses a coin at each step to choose between two threads. If $a$ comes after $m$ steps of its thread and $b$ is the first step of the other, the coin has to land on the same side $m$ times: chance $2^{-m}$. With $m=20$, that is less than one in a million. PCT gets it right with a chance of at least 1/2. The example comes from the paper [@burckhardt2010]. The lesson holds outside the laboratory: **scattering pauses at random is the bad draw; holding one part back until the other finishes is the good draw**. The `Barrier` in the first pass is the version with no draw at all.

The guarantee has a price. For the board, with $d=2$, two threads and a test of a thousand steps, the minimum chance per run is 1 in 2,000. That is about 6,000 runs for 95%. The paper reports that in practice the chance is usually much higher than the minimum, because there are several good places for the switch.

## "It doesn't happen here": two people, both right about the same defect
That sum explains a common quarrel. The ferry company, the people and the numbers in this scene are fictional. Each crossing carries 30 cars, and spaces are sold by phone app. Josué organises boarding at six in the morning. Twice this month he had 31 cars on the ramp, the last two with valid receipts, and he was the one who chose who stayed behind.

Mirela maintains the booking service. She ran the test a hundred times and saw nothing. She replied on the ticket: "not reproduced here; may have been a double click". Josué read that as "you are making it up".

Suppose the defect shows up in 1 out of every 300 contests for the last space, and there are 600 full crossings a month.

```python rodar
p = 1 / 300
for where, times in [("Mirela's test", 100), ("a month on the ramp", 600)]:
    saw = 1 - (1 - p) ** times
    print(f"{where}: {times} contests, {saw:.0%} chance of seeing it")
print(f"extra cars a month, on average: {600 * p:.0f}")
```

The same chance gives two opposite experiences. Mirela had more than a 70% probability of seeing nothing. Josué had almost 90% of seeing it. **His report is a longer test than hers.** And the double click hypothesis can be checked too: the two receipts belonged to different people.

### What gets promised by Friday
Anselmo looks after sales. Bookings for the bank holiday open on Friday, and he has already announced it. Each of them defends something fair. Anselmo answers for the quarter's revenue. Mirela does not want to rush a change to the part that takes money. Josué wants to stop breaking bad news to a family sitting in a car, with no power to put it right.

| Path | What it solves | What it costs |
|---|---|---|
| One lock around the whole sale, payment included | the extra car | each purchase waits for the previous card; when holiday sales open, the queue stretches to minutes |
| Take the space in a single command, with the condition inside it, and test with a forced order | the defect, with no queue | three days; it will not make Friday |
| Sell 29 spaces until the fix goes in | almost every extra car fits on the ferry | up to 600 unsold spaces a month; at £38, £22,800 at most |

Mirela told Anselmo: "I can't promise the fix for Friday. I can open on Friday with 29 spaces and deliver the fix on Wednesday. If three people go for the last one at the same instant, there could still be a car left over. Shall I go ahead?".

It is a "no" in three parts: what does not fit, what does, and what can still fail. Anselmo lost sales on the most expensive weekend of the year, and had reason to complain. The holiday lasts five days; the space held back cost a fraction of that ceiling. As for the first row of the table, it looked the safest, and would have traded one extra car for an empty ramp.

That left Josué, who was not in the conversation. Mirela rang him: "The defect is real, and I was wrong to close your ticket. Until Wednesday, if there is a car too many, ring me, and not the help desk. The company pays for their next crossing". Whoever bears the failure on the ramp needs someone who picks up and something to offer.

### What is known about "not reproduced"
Mona Erfani Joorabchi and colleagues gathered 32 thousand reports with that label in six repositories, one of them from a company. They were 17% of all reports, on average, and stayed open three months longer. Among those that ended up fixed, the authors examined 120: in 66%, the defect had in fact been reproduced [@joorabchi2014]. We read the abstract.

Mohammad Masudur Rahman, Foutse Khomh and Marco Castelluccio looked at 576 such reports in Firefox and Eclipse. In Firefox, up to 26% were about defects that come and go [@rahman2021, p. 6]. Developers described what they do with them: the priority is low and, if the defect stays away for a period, for example twelve weeks, the report is closed [@rahman2021, p. 8].

That is not laziness. The same study lists among the causes the report that was never a defect. Nobody who maintains a system can chase them all. The trouble is the criterion: "I haven't seen it again" measures luck, as the sum showed, and not the size of the damage. These are mostly open source projects, and nobody in them was standing on the ramp. This reading is the lesson's.

::: exercicio Answer the ticket
A receptionist at a clinic writes: "two people booked the same slot again". You ran the test 50 times and saw nothing. Write the reply, in up to five sentences.
:::
::: solucao
One version: "Thank you, Lúcia. I ran it 50 times and did not see it, but a rare defect slips past 50 attempts, so the ticket stays open. Send me the time and the two booking names, and I will look for both requests in the log. Until Friday, the system will hold back the last slot of each session for you to release by hand. If it happens before then, ring the on-call number, which is me this week."

**Marking, from 0 to 5.** Does not treat lack of proof as proof of a mistake (1). Asks for the missing data, and only that (1). Offers containment for now and says what it costs the person at the desk (2: one for each). Says who answers if it happens again (1). Promising "it's fixed" after 50 green runs scores zero for the whole question. The version above loses a point: it does not recognise that releasing slots by hand makes work for Lúcia.
:::

**One step up.** A principal changes the rule for tickets: before closing one, estimate how often the situation occurs in production and compare that with the size of the test. A director asks who had been paying for the defect until then. It was Josué and the families, and the cost was on no dashboard. While a failure hurts only people who have no say in what gets fixed, it will keep its low priority.

## An experiment for your computer: the detector depends on luck too
::: experimento Two unordered writes and a race detector
Copy the C program from the Idea part. Make a second version in which `coats` is an ordinary `int`, read and written without an atomic function. Compile both with ThreadSanitizer, the detector that comes with Clang and GCC, and run each one 200 times:

`clang -std=c17 -g -O1 -fsanitize=thread -pthread board.c -o board`

Count how many runs show `WARNING: ThreadSanitizer: data race`.
:::

On the computer where this lesson was checked (arm64 processor, macOS 27.2.1, Apple Clang 21), the atomic version had 0 warnings in 200, as predicted: there is no data race to warn about, although the board always ends up wrong. The ordinary version has a data race on **every** run. Even so, there was a warning in only 34 of the 200 runs, and in 30 of 200 when we repeated it. A third version, with a pause of 2 milliseconds before the second write, had a warning in 200 out of 200.

This is a small measurement, on one machine, and your number will be different. The detector's documentation does not promise to find every race. Our hypothesis, not verified, is that two almost simultaneous writes sometimes trample the detector's own notes. What the numbers do support is a recommendation about method: a test with a detector that passes once is a sample, and forcing the order improves the sample.

# linhas
## "Happened before" replaces the clock with a relation
The step-by-step run in the first pass showed lines in sequence. To reason about two threads, you have to say which lines are in sequence and which are loose. Lamport solved this in 1978 for processes that exchange messages [@lamport1978, p. 559]. Race detectors use the same idea with locks in place of messages [@flanagan2009].

::: definicao Happened before
In an execution, $a \to b$ ("$a$ happened before $b$") is the smallest transitive relation such that:

1. if $a$ and $b$ are in the same thread and $a$ comes first, then $a \to b$;
2. if $a$ releases a lock and $b$ is a later acquisition of the same lock, then $a \to b$;
3. if $a$ creates a thread and $b$ belongs to that thread, or if $a$ belongs to it and $b$ waits for it to end, then $a \to b$;
4. if $a$ is someone's arrival at a meeting point and $b$ is any participant's departure, then $a \to b$.

If neither $a \to b$ nor $b \to a$, the actions are **concurrent**.
:::

The relation is a partial order: it leaves some pairs unordered, and those pairs are where the data race lives. "Concurrent" here does not mean "at the same instant". It means that nothing in the program obliges one to come before the other.

```svg alt="Timelines for Iara and Bento: both read 10, pass the meeting point, and then Iara takes the lock, writes 9 and releases it, and only then does Bento take it, write 9 and release it" legenda="The program from the Break it on purpose part, with the order it guarantees. The reads come before the meeting point, and the meeting point comes before the writes. The lock puts one write after the other. Every conflicting pair is ordered, and the result is wrong."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="100" y="24" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Iara</text><text x="300" y="24" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Bento</text><path d="M100 34V318" fill="none" stroke="#3a4a5e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 34V318" fill="none" stroke="#3a4a5e" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="58" r="7" fill="#6aaeff"/><text x="86" y="63" text-anchor="end" font-size="15" fill="#e6edf3">reads 10</text><circle cx="300" cy="58" r="7" fill="#6aaeff"/><text x="314" y="63" text-anchor="start" font-size="15" fill="#e6edf3">reads 10</text><rect x="92" y="92" width="216" height="30" rx="8" fill="#2a3646" stroke="#c084fc" stroke-width="2"/><text x="200" y="112" text-anchor="middle" font-size="15" fill="#e6edf3">meeting point</text><circle cx="100" cy="152" r="7" fill="#facc15"/><text x="86" y="157" text-anchor="end" font-size="15" fill="#e6edf3">locks</text><circle cx="100" cy="182" r="7" fill="#f472b6"/><text x="86" y="187" text-anchor="end" font-size="15" fill="#e6edf3">writes 9</text><circle cx="100" cy="212" r="7" fill="#facc15"/><text x="86" y="217" text-anchor="end" font-size="15" fill="#e6edf3">unlocks</text><circle cx="300" cy="242" r="7" fill="#facc15"/><text x="314" y="247" text-anchor="start" font-size="15" fill="#e6edf3">locks</text><circle cx="300" cy="272" r="7" fill="#f472b6"/><text x="314" y="277" text-anchor="start" font-size="15" fill="#e6edf3">writes 9</text><circle cx="300" cy="302" r="7" fill="#facc15"/><text x="314" y="307" text-anchor="start" font-size="15" fill="#e6edf3">unlocks</text><path d="M109 214L289 239" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M281.5 234.0L289 239L280.4 241.8" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M109 214L289 239"/></circle><text x="196" y="172" text-anchor="middle" font-size="15" fill="#34d399">writes</text><text x="196" y="192" text-anchor="middle" font-size="15" fill="#34d399">in order</text><text x="192" y="272" text-anchor="middle" font-size="15" fill="#fb8b8b">but the 10</text><text x="192" y="292" text-anchor="middle" font-size="15" fill="#fb8b8b">was stale</text></svg>
```

The figure explains what the first pass called "protecting half of the path". The lock on the write did real work: in C, it removes the data race that existed between the two writes. What it does not do is refresh the 10 that each person is carrying in their head.

## A shared lock removes the data race
::: teorema Locking discipline
If every thread holds the lock $\ell$ on every access to the variable $v$, no execution has a data race on $v$.
:::

::: demonstracao
Let $a$ and $b$ be two conflicting accesses to $v$, in different threads. Each happens between an acquisition and a release of $\ell$: $p_1 \to a \to s_1$ and $p_2 \to b \to s_2$, by rule 1. The lock has only one owner at a time, so the two sections do not overlap. One was released before the other was acquired. Say that $s_1$ came before $p_2$. By rule 2, $s_1 \to p_2$. By transitivity, $a \to s_1 \to p_2 \to b$. So $a \to b$, and the pair is ordered. The other case is symmetrical.
:::

Read the theorem with an eye to what it does **not** say. It does not speak of the result. A program can follow the discipline to the letter, with one section for reading and another for writing, and lose hand-outs. Nor does it work backwards: there are programs with no data race and no shared lock, such as those that use a meeting point.

## Two detectors, and what each one sees
The theorem inspired **Eraser**, from 1997. For each variable, it keeps the set of candidate locks and, at each access, removes those the thread is not holding. An empty set becomes a warning [@savage1997, p. 396]. The other family uses the definition: it records in **vector clocks** what each thread already "knows" about the others, and warns when an access arrives that does not know about the previous one.

A vector clock is a list with one counter per thread. When a thread releases a lock, it leaves a copy of its clock there. Whoever takes the lock merges that copy into their own clock, keeping the larger number in each position. In this way rule 2 becomes a matter of taking a maximum. An earlier access by `Bento`, made when his counter was 3, happened before now if my clock has 3 or more in Bento's position.

The program below runs both analyses over five histories. It is a teaching version, written for this lesson. Real tools watch the program as it runs and handle many other cases.

```python rodar
from collections import defaultdict


def analyse(trace):
    """Vector clocks ('happened before') and locksets, side by side."""
    clock = defaultdict(lambda: defaultdict(int))
    released, written, read = {}, {}, defaultdict(dict)
    holds, candidates = defaultdict(set), {}
    order, locks = [], []

    def join(t, other):
        for who, n in other.items():
            clock[t][who] = max(clock[t][who], n)

    for t, action, target in trace:
        clock[t][t] = clock[t][t] or 1
        if action == "lock":
            holds[t].add(target)
            join(t, released.get(target, {}))
        elif action == "unlock":
            holds[t].discard(target)
            released[target] = dict(clock[t])
            clock[t][t] += 1
        elif action == "meet":
            for other in target:
                clock[other][other] = clock[other][other] or 1
            everyone = {q: max(clock[o][q] for o in target) for q in target}
            for other in target:
                join(other, everyone)
                clock[other][other] += 1
        else:
            before = dict(written.get(target, {}))
            if action == "write":
                for who, n in read[target].items():
                    before[who] = max(before.get(who, 0), n)
            if any(n > clock[t][who] for who, n in before.items()):
                order.append(f"{action} by {t} to {target}")
            (written.setdefault(target, {}) if action == "write" else read[target])[t] = clock[t][t]
            candidates[target] = candidates.get(target, holds[t]) & holds[t]
            if not candidates[target]:
                locks.append(target)
    return order or "nothing", sorted(set(locks)) or "nothing"


I, B = "Iara", "Bento"


def section(t, *actions):
    return [(t, "lock", "m"), *[(t, *a) for a in actions], (t, "unlock", "m")]


reading, writing = ("read", "board"), ("write", "board")
traces = {
    "lesson, no lock": [
        (I, *reading),
        (B, *reading),
        (I, "meet", (I, B)),
        (I, *writing),
        (B, *writing),
    ],
    "lock on the write only": [
        (I, *reading),
        (B, *reading),
        (I, "meet", (I, B)),
        *section(I, writing),
        *section(B, writing),
    ],
    "two locks in a row": [
        *section(I, reading),
        *section(B, reading),
        *section(I, writing),
        *section(B, writing),
    ],
    "one lock over it all": [*section(I, reading, writing), *section(B, reading, writing)],
    "lucky order": [
        (I, "write", "y"),
        *section(I, writing),
        *section(B, writing),
        (B, "write", "y"),
    ],
}
for name, trace in traces.items():
    order, locks = analyse(trace)
    print(f"{name}\n   order: {order}\n   locks: {locks}")
```

Each history teaches something:

1. **Lesson, no lock.** Both warn. This is the program from the first pass, written as if the accesses were ordinary ones, in C.
2. **Lock on the write only.** Ordering finds nothing to report, because the meeting point orders the reads. The lockset does report, because the read was made without a lock. The warning is false as a data race and, by chance, points to the real fault.
3. **Two locks in a row.** Nobody warns, and a hand-out was lost. This is the pure race condition, invisible to data race detectors.
4. **One lock over it all.** Nobody warns, and the sum is right.
5. **Lucky order.** There is a variable `y` with no protection at all. In this execution, the lock for the other variable happened to order the two accesses to `y`, and the ordering detector keeps quiet. The lockset one notices. The case is Figure 2 in the Eraser paper [@savage1997, p. 395].

Cases 2 and 5 sum up decades of discussion. Lock analysis generalises from one execution, and so it invents warnings. Order analysis speaks only of what it saw, and so it misses things. Flanagan and Freund implemented both in the same system, with Java programs. Eraser gave 27 warnings and FastTrack gave 8, all of them real data races; in one of the programs Eraser also missed two races that the other found [@flanagan2009]. FastTrack showed as well that precision did not have to be expensive. For most accesses, a pair "counter and thread" replaces the whole clock. Programs ran 8.5 times slower on average, against 89.8 times with full clocks on every operation [@flanagan2009].

ThreadSanitizer was born at Google as a mixture of the two families, after the team tried ready-made tools and saw too many false reports in one mode and too many missed races in the other [@serebryany2009]. The current version, built into the compiler, costs 5 to 15 times in running time and 5 to 10 times in memory, according to the documentation [@clangtsan].

## Why the vector clock gets it right
The sentence "if my clock has 3 or more in Bento's position, it happened before" deserves a proof. It is what separates a precise detector from a guess. The rules are those of the program: each thread starts with 1 in its own position; when it releases a lock, it leaves a copy of its clock there and **then** adds 1 to its own position; when it acquires one, it merges by taking the maximum.

::: teorema Clock and order agree
Let $e$ be an action of thread $u$, made when $u$'s position in $u$'s clock was $k$. Let $f$ be a later action of thread $t \ne u$. Then $e \to f$ if, and only if, $t$'s clock at the time of $f$ has at least $k$ in $u$'s position.
:::

::: demonstracao
*Forwards.* If $e \to f$, there is a chain of steps from rules 1 and 2 that leaves $e$ and reaches $f$. Since $t \ne u$, the chain leaves $u$ through some release $s$, which comes after $e$ in $u$. The copy left by $s$ has at least $k$ in $u$'s position, because that position never goes down. From then on, each acquisition merges by maximum and each release copies. The new copy left in a lock includes the previous one, because whoever releases it merged the previous one when acquiring it. So the value never falls below $k$ along the chain. At the time of $f$, $t$'s clock has at least $k$.

*Backwards.* Only $u$ itself increases $u$'s position. Any other thread receives that number through a chain of releases and acquisitions that starts at a release by $u$. If $t$ has at least $k$, the chain started at a release $s$ by $u$ made when the position was at least $k$. The copy is taken before adding 1. So the release that exports $k$ closes the period in which the position was $k$, and $e$ belongs to that period. Those that export larger values come later still. In every case $e$ comes before $s$ in $u$, and then $e \to s \to \cdots \to f$.
:::

FastTrack saves work with an observation that can be stated briefly. As long as there has been no race on `x`, all the writes to `x` are in a single queue. If the **last** write happened before me, so did all the earlier ones, by transitivity. Keeping the last one, with the pair "counter and thread", gives the same answer as keeping the whole clock. With reads the trick fails, because several reads can be concurrent with one another without any fault, and in that case the algorithm goes back to the full clock [@flanagan2009].

There is a subtlety in what a warning proves. The first warning in an execution points to a real data race. The following ones may be a consequence of it, because after a race the program may have taken a path that would not exist without it. Netzer and Miller were already pointing this out in 1992: what matters most are the parts of the execution not affected by earlier races [@netzer1992, report, p. 9]. In practice, fix the first one on the list and run it again.

## What memory promises to those who do not synchronise
So far we have assumed that a write shows up at once for everyone. Lamport warned in 1979 that each processor may respect the order of its own program and, even so, the whole may not act like a single order [@lamport1979]. The best-known test has two variables, `A` and `B`, which start at 0. Iara sets `A = 1` and then looks at `B`. Bento sets `B = 1` and then looks at `A`. Can both of them see 0?

```svg alt="Iara writes A equals 1 and Bento writes B equals 1; each write waits in its own buffer and memory still holds zero for both" legenda="Each processor notes the write in a buffer of its own and moves on. The buffers are emptied later. Anyone who looks at memory in the meantime still sees 0."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="20" y="14" width="160" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100" y="37" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Iara</text><text x="100" y="60" text-anchor="middle" font-size="15" fill="#a9b7c6">A = 1; reads B</text><rect x="28" y="104" width="144" height="38" rx="8" fill="#2a3646" stroke="#facc15" stroke-width="2"/><text x="100" y="128" text-anchor="middle" font-size="15" fill="#e6edf3">buffer: A = 1</text><path d="M100 74L100 101" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M103.9 92.9L100 101L96.1 92.9" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="220" y="14" width="160" height="58" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="300" y="37" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Bento</text><text x="300" y="60" text-anchor="middle" font-size="15" fill="#a9b7c6">B = 1; reads A</text><rect x="228" y="104" width="144" height="38" rx="8" fill="#2a3646" stroke="#facc15" stroke-width="2"/><text x="300" y="128" text-anchor="middle" font-size="15" fill="#e6edf3">buffer: B = 1</text><path d="M300 74L300 101" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M303.9 92.9L300 101L296.1 92.9" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="20" y="196" width="360" height="50" rx="8" fill="#1f3b32" stroke="#34d399" stroke-width="2"/><text x="200" y="227" text-anchor="middle" font-size="15" fill="#e6edf3">memory: A = 0, B = 0</text><path d="M60 144V186" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 6"/><path d="M340 144V186" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="5 6"/><text x="66" y="172" text-anchor="start" font-size="15" fill="#facc15">later</text><text x="334" y="172" text-anchor="end" font-size="15" fill="#facc15">later</text><text x="200" y="272" text-anchor="middle" font-size="15" fill="#fb8b8b">both look and both see 0</text></svg>
```

The program lists every possible result under two models. **SC** is sequential consistency. **TSO**, *total store order*, gives each processor a write buffer.

```python rodar
from itertools import permutations


# Each person raises their own sign and then looks at the other sign.
def sc():
    """Sequentially consistent memory: every write shows up at once."""
    seen = set()
    for order in set(permutations("IIBB")):
        sign, saw, step = {"I": 0, "B": 0}, {}, {"I": 0, "B": 0}
        for t in order:
            other = "B" if t == "I" else "I"
            if step[t] == 0:
                sign[t] = 1
            else:
                saw[t] = sign[other]
            step[t] += 1
        seen.add((saw["I"], saw["B"]))
    return sorted(seen)


def tso():
    """Each person has a write buffer. 'i' and 'b' are the buffer being emptied."""
    seen = set()
    for order in set(permutations("IIiBBb")):
        sign, buffer, saw, step, valid = {"I": 0, "B": 0}, set(), {}, {"I": 0, "B": 0}, True
        for t in order:
            if t.islower():
                valid = valid and t.upper() in buffer
                sign[t.upper()] = 1
            elif step[t] == 0:
                buffer.add(t)
                step[t] = 1
            else:
                saw[t] = sign["B" if t == "I" else "I"]
        if valid:
            seen.add((saw["I"], saw["B"]))
    return sorted(seen)


print("SC :", sc())
print("TSO:", tso())
```

The pair `(0, 0)` exists only with the buffer. Batty and others summarise what is known about processors: on x86, the model is the one with the buffer, and this result is allowed; on Power and ARM more reorderings are possible [@batty2015]. Compilers make similar swaps. When they merge two identical reads into one, for example, they bring the second one forward.

If you had to think about buffers all the time, nobody would write a concurrent program. The way out was a contract. In 1990 Adve and Hill proposed seeing weak memory as an agreement between program and machine: those who follow a synchronisation rule are given the appearance of sequential consistency [@adve1990]. The rule that won is the absence of data races.

::: teorema The DRF-SC contract
If no sequentially consistent execution of a program has a data race, then every execution the language allows is sequentially consistent. (This holds for programs that use locks and sequentially consistent atomic operations. Batty and others checked the proof for C/C++11 in a proof assistant, for programs without loops or recursion [@batty2015].)
:::

The practical value is enormous. You look for data races while imagining a plain computer, one action at a time. If you find none, you can forget the buffers. That is why a data race matters even when it "looks harmless": it breaks the contract. What happens after that depends on the language.

| Language | What holds when there is a data race |
|---|---|
| C and C++ | nothing is guaranteed: the whole program loses its meaning [@batty2015] |
| Go | single-word reads return some value that was really written, and the implementation may stop the program when it detects the race [@gomem2022] |
| Java | it has a semantics of its own, which forbids optimisations that compilers make [@batty2015] |
| Rust without `unsafe` | the compiler rejects the program [@rustonomicon] |
| Python | internal operations documented as atomic do not corrupt the objects [@pythreads] |

### Publishing data without a lock
The most common use of atomic accesses, apart from counters, is to **publish**: one thread prepares some data and raises a flag; the other waits for the flag and uses the data. The C fragment below is for reading and is not run on this page.

```c
/* the one who prepares */
recipe = work_out();
atomic_store_explicit(&ready, 1, memory_order_release);

/* the one who uses */
while (!atomic_load_explicit(&ready, memory_order_acquire)) { }
use(recipe);
```

`recipe` is an ordinary variable. The program has no data race because the *release* and *acquire* pair creates a "happened before" arrow: everything that came before the write of the flag is visible to whoever read the raised flag. If `ready` were an ordinary variable, there would be two possible breakages. The compiler could read the flag once only and spin for ever [@boehm2011]. And on Power or ARM processors, the user could see the new flag and the old recipe [@batty2015].

Replacing *release* and *acquire* with `memory_order_relaxed` mends the first breakage and leaves the second. It is the mistake that remains after someone learns that "it has to be atomic": the flag becomes atomic and still does not order what is around it. When in doubt, use the lock. It comes with the ordering built in, and the DRF-SC contract spares you from thinking about this.

::: debate Are weak models worth what they cost?
The argument for weak memory has always been performance. Zhang, in a doctoral thesis at MIT, built a processor and measured. In the programs measured, a careful implementation of TSO matched weaker models in performance, power and area, and in programs with a lot of synchronisation it was sometimes faster [@zhang2019]. The thesis conjectures that the gain does not exist in large out-of-order processors, and leaves the case of small, low-energy ones open.

On the other side, Batty and others record the position of people who write operating system kernels: Linux makes heavy use of weak ordering, and sequential consistency does not match the way those people think [@batty2015]. The two positions live side by side because they speak of different things. Zhang measures a processor design with portable programs. Kernel developers write for machines that already exist.
:::

## In the database, the same race has a catalogue
Replace "thread" with "transaction" and "variable" with "table row". The fault on the board is phenomenon **P4**, the lost update, in the paper in which Berenson and others criticised the definitions of the SQL standard [@berenson1995]. In their notation, `r1[x]` is transaction 1 reading `x`, `w` is a write and `c` is a commit:

`r1[x=100] r2[x=100] w2[x=120] c2 w1[x=130] c1`

The standard described the isolation levels through three forbidden phenomena. The paper showed that forbidding all three does not guarantee serialisability, and that the lost update is possible at the *read committed* level. That level is the default in PostgreSQL [@pgiso].

This explains a detail of the exercise in the first pass. `UPDATE ... SET remaining = remaining - 1 WHERE remaining > 0` works at *read committed*, and the version with a `SELECT` followed by an `UPDATE` with a value worked out in the program does not. According to the manual, when the row has been changed by another transaction, the `UPDATE` waits, re-evaluates the `WHERE` and applies the sum to the **new** version [@pgiso]. The value worked out in the program is still the old one.

Many databases offer the **snapshot** (*snapshot isolation*). Each transaction reads the committed state at its start. If two concurrent transactions write the same row, the second is refused. That rule puts an end to the lost update [@fekete2005, p. 496]. A quieter fault remains.

::: exemplo Write skew
A health centre requires at least one person on call. Iara and Bento are on call and ask to leave at the same time. Each request checks that there are two people and removes **its own**. No row was written twice, so the snapshot rule does not object. The centre is left empty. The example follows the one about doctors on call that Ports and Grittner use [@ports2012].
:::

The program runs on DuckDB, a database that documents its isolation as *snapshot* [@duckdbtx]. The generator moves one transaction forward at a time, so that the order is always the same. At the end, the board comes back to show what the snapshot prevents.

```python rodar
import duckdb


def on_call(database, name):
    """Leaves the rota if at least two people are on it. A function in stages, so we can interleave it."""
    database.execute("BEGIN")
    how_many = database.execute("SELECT count(*) FROM team WHERE on_duty").fetchone()[0]
    yield f"{name} sees {how_many} on call"
    if how_many >= 2:
        database.execute("UPDATE team SET on_duty = false WHERE name = ?", [name])
    yield f"{name} asks to leave"
    database.execute("COMMIT")
    yield f"{name} committed"


database = duckdb.connect()
database.execute("CREATE TABLE team (name TEXT, on_duty BOOLEAN)")
database.execute("INSERT INTO team VALUES ('Iara', true), ('Bento', true)")
iara, bento = on_call(database.cursor(), "Iara"), on_call(database.cursor(), "Bento")
for stage in (iara, bento, iara, bento, iara, bento):
    print(next(stage))
print("On call:", database.execute("SELECT count(*) FROM team WHERE on_duty").fetchone()[0])

database.execute("CREATE TABLE board (coats INTEGER)")
database.execute("INSERT INTO board VALUES (10)")
a, b = database.cursor(), database.cursor()
for c in (a, b):
    c.execute("BEGIN")
    c.execute("SELECT coats FROM board").fetchone()
a.execute("UPDATE board SET coats = 9")
try:
    b.execute("UPDATE board SET coats = 9")
except duckdb.TransactionException:
    print("Second write to the same row: refused")
```

Neither transaction was wrong on its own. One after the other, in either order, the second would see 1 and stay. The pair produces a state that no queue would produce. That is the definition of a serialisability violation.

## Every snapshot error has two red arrows in a row
To find out whether a set of transactions is serialisable, you draw a graph. There is an arrow $T \to U$ when $U$ has to come after $T$ in any equivalent queue. There are three cases: $U$ read what $T$ wrote (**wr**); $U$ wrote over $T$ (**ww**); or $T$ read a version that $U$ later replaced (**rw**, called an antidependency). A cycle means that no queue is possible. This way of defining isolation, through graphs, was developed in Adya's thesis [@adya1999].

::: teorema No cycle, there is a queue
Suppose that every committed transaction read only committed versions. A queue with the same reads and the same version order for each row exists if, and only if, the graph has no cycle.
:::

::: demonstracao
*With a cycle there is no queue.* Each arrow $T \to U$ forces $T$ to come before $U$ in any queue with those reads and versions. For wr and ww this is immediate. For rw, if $U$ came before $T$, the version that $T$ read would already have been replaced. A cycle would force a transaction to come before itself.

*Without a cycle there is a queue.* A graph with no cycle can be put in a queue that respects every arrow. It remains to see that each read gives the same value. Let $T$ be a transaction that read the version of $x$ written by $U$. The wr arrow puts $U$ before $T$. Let $W$ be another transaction that wrote $x$. If $W$'s version is earlier than $U$'s, ww arrows lead from $W$ to $U$, and $W$ is before $U$. If it is later, there is an rw arrow from $T$ to the version after $U$'s and ww arrows from there to $W$, and $W$ is after $T$. In both cases, the last write of $x$ before $T$ in the queue is $U$'s. The reads agree, so each transaction works out and writes the same values.
:::

```svg alt="Two transactions, Iara and Bento, joined by two arrows in a cycle: each one read the row that the other changed" legenda="The on-call rota seen as a graph. Iara read Bento's row before the change, so she would come before him. Bento read Iara's row before the change, so he would come before her. No queue satisfies both arrows."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><rect x="20" y="66" width="130" height="76" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="85" y="94" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Iara</text><text x="85" y="116" text-anchor="middle" font-size="15" fill="#a9b7c6">reads both rows</text><text x="85" y="134" text-anchor="middle" font-size="15" fill="#a9b7c6">changes hers</text><rect x="250" y="66" width="130" height="76" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="315" y="94" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">Bento</text><text x="315" y="116" text-anchor="middle" font-size="15" fill="#a9b7c6">reads both rows</text><text x="315" y="134" text-anchor="middle" font-size="15" fill="#a9b7c6">changes his</text><path d="M100 62Q200 6 296 58" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M286 48L297 59L282 63" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 146Q200 202 104 150" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M114 160L103 149L118 145" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 62Q200 6 296 58"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 146Q200 202 104 150"/></circle><text x="200" y="24" text-anchor="middle" font-size="15" fill="#fb8b8b">read what Bento changed</text><text x="200" y="196" text-anchor="middle" font-size="15" fill="#fb8b8b">read what Iara changed</text><text x="200" y="100" text-anchor="middle" font-size="15" fill="#e6edf3">each must</text><text x="200" y="120" text-anchor="middle" font-size="15" fill="#e6edf3">come first</text></svg>
```

::: teorema Dangerous structure [@fekete2005, p. 506]
If an execution under snapshot isolation is not serialisable, then the graph has a cycle, and in every cycle there are three consecutive transactions $T_1 \to T_2 \to T_3$ in which both arrows are antidependencies (rw), $T_1$ is concurrent with $T_2$ and $T_2$ is concurrent with $T_3$. $T_1$ and $T_3$ may be the same.
:::

::: demonstracao
Write $i(T)$ and $f(T)$ for the instants at which $T$ starts and commits. First, two facts about snapshots.

*Fact A.* If $T \to U$, then $i(T) < f(U)$. For wr, $U$ sees only what was committed before it started, so $f(T) < i(U)$. For ww, the snapshot rule forbids concurrent transactions from writing the same row, so again $f(T) < i(U)$. In both cases $i(T) < f(T) < i(U) < f(U)$. For rw, if $f(U) < i(T)$, $T$'s snapshot would already contain $U$'s version or a newer one, and $T$ would not have read the earlier one. So $i(T) < f(U)$.

*Fact B.* If $T \to U$ and the two are concurrent, the arrow is rw. We have seen that wr and ww require $T$ to finish before $U$ starts.

An execution that is not serialisable has a cycle in the graph. Take any cycle and call $T_3$ the transaction in it that commits **first**. Let $T_2$ be the one before $T_3$ in the cycle and $T_1$ the one before $T_2$.

$T_2$ and $T_3$ are concurrent. If $T_2$ finished before $T_3$ started, it would have committed before $T_3$, against the choice. If $T_3$ finished before $T_2$ started, we would have $f(T_3) < i(T_2)$, against Fact A.

$T_1$ and $T_2$ are concurrent. If $T_2$ finished before $T_1$ started, Fact A would be violated. If $T_1$ finished before $T_2$ started, we would have $f(T_1) < i(T_2) < f(T_3)$, where the last inequality is Fact A applied to $T_2 \to T_3$. Then $T_1$ would have committed before $T_3$, against the choice. (If $T_1$ is $T_3$ itself, concurrency has already been proved.)

By Fact B, both arrows are rw.
:::

The theorem became a product. Since version 9.1, PostgreSQL runs the *serializable* level with snapshots, watches the antidependencies between concurrent transactions and aborts one when the dangerous pattern may appear. Ports and Grittner measured a cost of less than 7% compared with the plain snapshot in their tests [@ports2012]. The price is a different one: since the database does not check the whole cycle, it sometimes aborts an innocent transaction. **The program has to know how to try again**, the subject of the lesson **Retry without making things worse**.

In Brazil, Almeida, in a master's dissertation at Unesp, took another path: a mechanism he calls *Daemon Snapshot*, which watches only what transactions write. In the test built to provoke write skew, the cost was about 1.5 percentage points more aborted transactions; in a relational version of the test, up to six points [@almeida2014]. These are numbers from a prototype and from workloads put together by the author himself. What matters is the design question: watching reads is expensive, so how much can you guarantee by watching writes alone?

### Six fixes in the database, and what each one charges
| Fix | Closes the board? | Closes the rota? | What it charges |
|---|---|---|---|
| One command with a condition in the `WHERE` | yes | no, if the condition looks at another row | the rule has to fit in one command on the row itself |
| `SELECT ... FOR UPDATE` on the rows read | yes | yes, if it locks **all** the rows that decide | waiting, risk of deadlock, and it does not lock a row that does not exist yet |
| Version number checked on writing | yes | no | repetition when there is contention |
| Constraint in the database (unique, `CHECK`) | only prevents a forbidden value | no, in general | handling the refusal in the program |
| Serialisable level | yes | yes | repeating aborted transactions |
| A row that sums up the rule, changed by all | yes | yes | everyone competes for the same row |

Two rows deserve a comment. The constraint does not save the board: 9 is an allowed value. It prevents negative stock, not the forgotten hand-out. And the last row, which Fekete and others describe as keeping the value the rule depends on in a separate item [@fekete2005, p. 497], works for a curious reason. It **creates** a write conflict on purpose, so that the snapshot rule, which watches only writes, can see the problem. The rest of the table is this lesson's reasoning from the definitions above.

::: debate Defining by symptoms or by graphs
Berenson and others corrected the SQL standard by giving a broader reading to the forbidden phenomena [@berenson1995]. Adya replied that this reading goes too far: it forbids perfectly serialisable executions that optimistic and multi-version databases produce, because deep down it describes locks under another name [@adya1999, pp. 28-31]. The 1995 paper itself admits that its phenomena are a disguised way of talking about locks. For buying or configuring a database, the consequence is direct: the **name** of the level does not say which races it prevents. Warszawski and Bailis expected *repeatable read* in MySQL 5.5 to prevent the lost update, and managed to provoke it all the same [@warszawski2017]. Ask about write skew.
:::

## When a race needs no order at all
Not all concurrency needs a queue. Adding 1 and adding 1 gives 2 in any order. Bailis and others turned this observation into a question about the business **rule**: if two valid branches always merge into a valid state, you can run without coordination and without breaking the rule; if not, no implementation can [@bailis2014]. They examined TPC-C, a classic database test about sales, and concluded that ten of its twelve rules need no coordination. The two that remain ask for order numbers in sequence. The prototype that exploited this handled 25 times more orders than the best previous result, on 200 servers [@bailis2014].

The gain belongs to a prototype and holds for that test. The method holds for your own list of rules. "The e-mail address is unique" needs coordination. "The order has a customer who exists" usually does not, as long as nobody deletes customers. "Stock never goes negative" does, unless you divide the stock into quotas. One of the exercises proves the last two steps. The lesson **Simultaneous editing** shows data structures made to merge without conflict.

## Proving instead of testing
If the number of states is small, a program can visit **all** of them. This is called model checking. The example has 2 coats and explores the three designs in this lesson. The breadth-first search guarantees that the error shown is one of the shortest.

```python rodar
from collections import deque


def explore(steps, people=("Iara", "Bento")):
    """Visits every reachable state. Returns how many there are and the shortest path to an error."""
    start = (2, "", tuple((0, None) for _ in people))
    came, queue = {start: None}, deque([start])
    while queue:
        state = queue.popleft()
        coats, lock, locals_ = state
        if all(p == len(steps) for p, _ in locals_) and coats != 2 - len(people):
            path = []
            while came[state]:
                state, step = came[state]
                path.append(step)
            return len(came), path[::-1]
        for i, (p, seen) in enumerate(locals_):
            if p == len(steps):
                continue
            action, c, t, v = steps[p], coats, lock, seen
            if action == "locks":
                if t:
                    continue
                t = people[i]
            elif action == "unlocks":
                t = ""
            elif action == "reads":
                v = c
            else:
                c = v - 1
            new = (c, t, locals_[:i] + ((p + 1, v),) + locals_[i + 1 :])
            if new not in came:
                came[new] = (state, f"{people[i]} {action}")
                queue.append(new)
    return len(came), None


designs = {
    "no lock": ["reads", "writes"],
    "lock on the write only": ["reads", "locks", "writes", "unlocks"],
    "lock over it all": ["locks", "reads", "writes", "unlocks"],
}
for name, steps in designs.items():
    states, error = explore(steps)
    print(f"{name}: {states} states;", " > ".join(error) if error else "no error")
print("lock over it all, 5 people:", *explore(designs["lock over it all"], tuple("ABCDE")))
```

The tool found both faults on its own, with the exact order of each, and covered every state of the third design without finding an error. "No error" here is a proof, with one caveat: it holds for **this model**, with this number of people. With five people there are 1,301 states. That growth, called state explosion, is the limit of the method.

To cover **any** number of people, you need an argument that does not list states. It is usually an **invariant**: a sentence that is true at the start and preserved by every step.

::: teorema One lock over it all is right for any group
With the design "lock, read, write, unlock", if the board starts at $c$ and $n$ people hand out once each, it ends at $c-n$.
:::

::: demonstracao
Let $k$ be how many people have already written. The invariant has two parts: (1) the board holds $c-k$; (2) if someone has read and not yet written, that person holds the lock and the number they read is the one on the board now.

*Start.* $k=0$, the board holds $c$ and nobody has read. Both parts hold.

*Locking and unlocking* do not touch the board or $k$. Whoever unlocks has already written, so part 2 still holds.

*Reading.* Only the holder of the lock reads. The number read is the one on the board now, which makes part 2 true for that person. Nobody else can be between reading and writing, because they would need the lock too.

*Writing.* By part 2, the number read is the current one, which by part 1 is $c-k$. The person writes $c-k-1$, and $k$ becomes $k+1$. Part 1 holds again. Nobody else was between reading and writing, so part 2 does too.

At the end, $k=n$ and the board holds $c-n$.
:::

Look for the place where the proof breaks with the lock on the write only. Part 2 stops holding: the person who read does not hold the lock, and someone else can change the board first. The point where the proof fails is the point where the program fails. That is the everyday use of a proof, even with no tool: when you review code with a lock, ask **which sentence the lock keeps true** and look for the step that contradicts it.

In real projects, the description is written in a language of its own. Below is the design with no lock in TLA+, for reading. This fragment is not run on this page.

```tla
---- MODULE Board ----
EXTENDS Integers, FiniteSets
CONSTANTS People, Start
VARIABLES coats, seen, stage

Init == /\ coats = Start
        /\ seen = [p \in People |-> 0]
        /\ stage = [p \in People |-> "read"]

Read(p) == /\ stage[p] = "read"
           /\ seen' = [seen EXCEPT ![p] = coats]
           /\ stage' = [stage EXCEPT ![p] = "write"]
           /\ UNCHANGED coats

Write(p) == /\ stage[p] = "write"
            /\ coats' = seen[p] - 1
            /\ stage' = [stage EXCEPT ![p] = "done"]
            /\ UNCHANGED seen

Next == \E p \in People : Read(p) \/ Write(p)

Right == (\A p \in People : stage[p] = "done")
            => coats = Start - Cardinality(People)
====
```

You write what each step does, and the property `Right`. The checker looks for an execution that violates it. Newcombe and others report the use of TLA+ on ten AWS systems up to 2014. In DynamoDB there were three bugs, some with paths of 35 steps to the error [@newcombe2015]. Thirty-five steps in the right order is something no repeated test finds by luck. The report comes from people who adopted the method and does not compare them with a group that did not. It also notes a case in which a bug got through because the matching property had not been written. A proof covers only what you asked.

The other way is to prove the **code**. Concurrent separation logic treats memory as something you own: a thread may touch only what belongs to it, and ownership passes from hand to hand through the locks. Brookes proved that every program that can be proved in this logic is free from races, in the sense of one process changing data while another uses it [@brookes2007]. The idea of ownership reached programming languages. Rust checks it at compile time, and Jung's thesis brought a formal proof that the promise stands even with libraries that use `unsafe` parts inside [@jung2020]. In Brazil, Santos defended in 2025, at PUC-Rio, a thesis that revisits monitors, the classic mechanism that joins data and lock. He proposes a small language, with pointers and threads, and proves in a proof assistant that no program in it has a data race [@santos2025].

### How a compiler can rule out data races
The rule it applies is stronger than necessary, and that is deliberate. A race needs three ingredients at once: the data is shared, someone writes and there is no order. The compiler cannot prove order in general. So it forbids the first two together, unless the access goes through a type that guarantees the third.

In Rust, a piece of data can have several references for reading **or** a single one for writing, and never both at the same time. Types such as the lock wrap the data and hand over the writing reference only to whoever took the lock [@rustonomicon]. In Santos's language there are three kinds of reference: the read-only one, which can be shared; the writeable one, which belongs to one thread; and the monitored one, which opens only in mutual exclusion [@santos2025, p. 9]. His proof follows the same design as the invariant for the board: at every instant, each address has one owner, which is a thread or a monitored reference, and only one thread at a time is inside each of those [@santos2025, pp. 10-11].

The cost shows in rejected programs that would have been right, such as those that order themselves at a meeting point with no lock. For them there is an emergency exit: in Rust, the word `unsafe`, which hands the duty of proof to whoever writes the code. Jung's thesis deals precisely with what a library with `unsafe` has to prove in order to count as safe from the outside [@jung2020].

Between testing and proving there is a middle ground that Brazilian research has explored. Brito, in a dissertation at USP, injected faults into eight message-passing concurrent programs and compared test criteria. According to the abstract, the criteria complement one another, and the combination was used to build an incremental strategy with a good balance of cost and effectiveness [@brito2011]. Alves, at UFAM, started from the other side: he used bounded model checking to obtain a path to the error and reproduced it in a sequential version of the C program, in order to point to the faulty lines [@alves2018]. The two ideas fit together in daily work: the test chooses where to look, and the checker explains what was found.

Note what all these proofs give you for free: the absence of **data races**. The absence of race conditions still requires somebody to write $\Phi$.

# quebre
## Therac-25: a race between the hand and the machine
The most studied case is that of a radiotherapy accelerator from the 1980s. Leveson and Turner reconstructed the accidents from public documents [@leveson1993]. In Tyler, Texas, the operator typed the prescription, noticed a mistake, moved the cursor up, corrected it and went back to the command line in under 8 seconds. Setting the magnets took about 8 seconds. The routine that set them did not notice edits made after its first pass, and the shared variable that signalled "data entry complete" said only that the cursor **had reached** the command line, not that it was still there.

Read that sentence again with the board in mind. One part read a state, another changed it, and the first carried on with the old copy. Anyone who worked at a calm pace never saw the fault. Anyone who had become quick with practice fell into the window. **Human time is part of the scheduler too.**

In the next accident, in Yakima, the mechanism was different. A 1-byte variable had 1 added to it at each pass of a routine and, every 256 passes, went back to zero. Zero meant "everything checked". If the button was pressed at that instant, the position check was skipped [@leveson1993]. The fix was to write a fixed non-zero value instead of adding.

The authors also show what the word "race" does not explain. They list vague warnings to hospitals, missing documentation and test plans, too much confidence in the software and the removal of physical safeguards. The previous model had the same software fault, and its mechanical interlocks held back the consequences. For them, blaming an accident on a "software error" is almost as unhelpful as blaming it on "human error" [@leveson1993]. Reducing the case to "a lock was missing" would be that kind of explanation.

## What five studies of real bugs tell us
| Study | What was examined | Finding that matters here |
|---|---|---|
| Lu and others [@lu2008] | 105 bugs in MySQL, Apache, Mozilla and OpenOffice | 72 of the 74 that were not deadlocks are atomicity or order violations |
| Tu and others [@tu2019] | 171 bugs in six Go projects | swapping shared memory for messages did not remove the bugs |
| Yu, Song and Zhang [@yu2019] | 18 bugs in three Rust projects | atomicity violations remain in safe code |
| Chabbi and Ramanathan [@chabbi2022] | 1,011 data races fixed at Uber, in Go | missing or partial locking got 470 labels, the largest group |
| Leesatapornwongsa [@leesatapornwongsa2017] | 104 concurrency bugs in distributed systems | the order that fails is that of messages, crashes and reboots |

The study by Lu is the most useful one for testers. In 101 of the 105 bugs, forcing an order between at most two threads was enough to cause the error. In 97 of the 105, about 92%, four accesses or fewer in the right order were enough. This is the empirical basis for methods that explore few switches, such as CHESS and PCT. And 34% of the bugs that were not deadlocks involved more than one variable, a case in which looking at each variable separately does not help.

The study is eighteen years old, covers four programs in C and C++ and starts from reports chosen by keywords such as "race" and "lock". Only bugs that somebody noticed, reported clearly and fixed get in. The authors themselves ask readers not to generalise to every concurrent program [@lu2008]. The other studies have the same filter. Tu and others say that bugs that were never reproduced may have been left out [@tu2019]. At Uber, it was the detector that chose the sample: race conditions with no data race do not appear in it. **The percentages describe the bugs that let themselves be found.**

There is one point on which the studies really do pull apart. Go culture recommends passing messages instead of sharing memory. Tu and others counted, and found that 58% of the blocking bugs came from misused messages. Among the non-blocking bugs, shared memory caused the great majority [@tu2019]. So the recommendation is right about races and charges for it in deadlocks. Since each project uses the two mechanisms in different proportions, the count does not say which of them is safer per use.

## The "harmless" race in C does not exist
For years people tried to separate good races from bad ones, to shorten the list of warnings. Boehm answered type by type and showed, for each "benign" race in the literature, a reasonable compiler transformation that turns it into a bug [@boehm2011].

The most surprising case is that of two threads that write **the same value**. It seems impossible for that to go wrong. Suppose `count` holds 17. Each thread sets `count` to zero and calls a function that adds to it only in certain cases, which do not occur. Since there is a definite write nearby, and the language promises that there is no race, the compiler may copy `count` into a register before the loop and put it back afterwards. In the unlucky order, one thread copies 17, the other sets zero, and the first puts the 17 back. Both ordered a reset, and the counter ends at 17.

The argument is not that compilers in 2011 did this. The author says he knew of none that made the transformation in that case alone. The argument is that the permission is in the contract, and the next compiler may use it. He limits the claim to source code: in x86 machine language, a race has a defined meaning, and locks themselves are made with them [@boehm2011]. That is the "tolerated race" cell in the first drawing.

Eraser gives an example from life. In the AltaVista search engine there was a deliberate race, to avoid the cost of a lock. The code was right. After the warning, the programmer rewrote it all the same, so that the argument for its correctness would be shorter [@savage1997, p. 405].

## Online shops: the transaction was there and did not cover the sum
Warszawski and Bailis played the adversary. They recorded the SQL commands of 12 e-commerce platforms, looked for stretches that could interleave and attacked installations of their own with simultaneous requests. They confirmed 22 flaws: spending the same gift card several times, taking items without paying, corrupting the stock [@warszawski2017]. The paper recalls that a bitcoin exchange closed in 2014 after an attack of this kind: thousands of requests at the same time, with transfers accepted before the balance was updated.

```svg alt="Twenty-two small squares, seventeen marked with a stroke and five with a dot, stand for the confirmed flaws" legenda="Each square is a flaw. The 17 with a stroke came from a missing or misplaced transaction and would survive the strongest isolation level. The 5 with a dot disappear at the serialisable level."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="20" y="26" text-anchor="start" font-size="15" fill="#e6edf3">22 confirmed flaws in 12 online shops</text><rect x="20" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M27 47L40 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M60 47L73 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="86" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M93 47L106 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="119" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M126 47L139 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="152" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M159 47L172 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="185" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M192 47L205 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="218" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M225 47L238 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="251" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M258 47L271 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="284" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M291 47L304 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="317" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M324 47L337 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="350" y="40" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M357 47L370 60" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="20" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M27 80L40 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M60 80L73 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="86" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M93 80L106 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="119" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M126 80L139 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="152" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M159 80L172 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="185" y="73" width="27" height="27" rx="5" fill="#fb8b8b"/><path d="M192 80L205 93" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><rect x="218" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="231.5" cy="86.5" r="5" fill="#0f1419"/><rect x="251" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="264.5" cy="86.5" r="5" fill="#0f1419"/><rect x="284" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="297.5" cy="86.5" r="5" fill="#0f1419"/><rect x="317" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="330.5" cy="86.5" r="5" fill="#0f1419"/><rect x="350" y="73" width="27" height="27" rx="5" fill="#facc15"/><circle cx="363.5" cy="86.5" r="5" fill="#0f1419"/><rect x="20" y="122" width="20" height="20" rx="4" fill="#fb8b8b"/><path d="M25 127L35 137" fill="none" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><text x="50" y="138" text-anchor="start" font-size="15" fill="#e6edf3">17: the transaction missed the sum</text><text x="50" y="158" text-anchor="start" font-size="15" fill="#a9b7c6">no isolation level fixes these</text><rect x="20" y="176" width="20" height="20" rx="4" fill="#facc15"/><circle cx="30" cy="186" r="4" fill="#0f1419"/><text x="50" y="192" text-anchor="start" font-size="15" fill="#e6edf3">5: the default isolation was weak</text><text x="50" y="212" text-anchor="start" font-size="15" fill="#a9b7c6">a stronger level fixes these</text></svg>
```

The proportion is the lesson for architecture. Asking the database for "serialisable isolation" would fix 5 cases. The other 17 read in one transaction and wrote in another, or opened none. The database cannot protect a sum that nobody told it is a single one.

The Magento case repeats, at scale, the Break it on purpose part of this lesson. The code used `SELECT ... FOR UPDATE`, which is a row lock. But the read used to decide whether there was stock was made **outside** the transaction [@warszawski2017]. The lock worked, and the sum used an old number. The same flaw, with a different tool's name on it.

The rule also goes missing from the right layer by design choice. Bailis and others studied 67 Ruby on Rails applications and saw that validations in the code were more than 37 times more common than transactions. By their analysis, up to 86.9% of those uses are safe even without coordination. Validation of a **unique value** is not. In a test with 100 rounds of 64 simultaneous requests for the same key, 6,300 duplicates were left with no validation. With validation and one process, none; with two processes, 70; at the worst point, fewer than 700. With a unique index in the database, zero [@bailis2015]. Validation reduced the damage and did not remove it. The lesson **The rule lives in the database** shows the constraint that shuts the door.

Seven years later, Tang and others looked at "hand-made transactions", in which the program coordinates with its own locks and checks. According to the abstract of the paper, of the 91 they examined in 8 applications, 53 had correctness problems, and 33 were confirmed by the people who maintain the code. The abstract also records the other side: this style may perform better under contention, because it uses knowledge of the application [@tang2022]. A team that chooses this path buys performance and takes on the duty of proving what the database used to prove.

## In the kernel, the window becomes a way in
In security, a race is an attack technique. The record CVE-2016-5195, nicknamed *Dirty COW*, describes a race condition in the Linux kernel, from versions 2.x until before 4.8.3. It let a person with an ordinary account write to memory that should have been read-only and gain privileges. The record says that the flaw was exploited in the wild in October 2016 [@cve20165195].

The difference from the board lies in who controls the timing. In an ordinary service, the meeting is bad luck, and the formula in the Watch it run part estimates how often. With an adversary, the chance of each attempt can be small, because they try as many times as they like. **When you assess risk, replace the question "how often does it happen?" with "what does someone gain by making it happen?"**

## Between services, the network is the scheduler
Replace threads with services and memory with messages, and the board appears again: two services read the same record through an API, work something out and write. No data race detector sees this, because there is no memory in common. Leesatapornwongsa, in a thesis at the University of Chicago, gathered 104 bugs from systems like these. The abstract attributes them to the non-deterministic order of messages, crashes and reboots, and points out that the possible combinations go beyond what developers can anticipate [@leesatapornwongsa2017].

Two things change compared with threads. A message can be lost or arrive twice, so the fix has to put up with repetition. And a local lock loses its meaning, because its owner can crash without releasing it. The lessons **Do it twice with a single effect** and **Distributed locks** start from here. What carries over unchanged is the diagnosis: find the read-and-act pair, write $\Phi$ and put the decision in a place that everyone shares.

## Fixing a race goes wrong too
What do people do after they find the fault? In Lu and others, only 20 of the 74 bugs that were not deadlocks were fixed by adding or changing a lock. The rest changed the order of commands, added a check or redesigned the data, for example by no longer sharing a variable that did not need to be shared. At Mozilla, 17 of the 57 bugs had at least one faulty patch along the way [@lu2008].

Automation has come in at this point. Dr.Fix, from Uber, joins program analysis and a language model to propose fixes for races in Go. In 18 months, it produced a fix for 224 of 404 reproducible races, and 193 were accepted in review. The mean time to close a case was 3 days, against 11 for the others [@behrang2025]. Three cautions when reading this. The comparison of times did not assign the cases at random, and those the tool solves may be the less difficult ones. The authors work for the company itself. And "accepted in review" measures the opinion of the reviewer. The paper admits that passing the tests with no new warning is a necessary condition and not a sufficient one.

The same company left a useful account of **where** to put the detector. It did not become a condition for accepting changes: the same race shows up in one run and vanishes in the next, and blocking someone over a warning that does not repeat wears away trust in the tool. The team took to running the tests with the detector separately, merging repeated warnings and opening a task for the likely owner of the code [@chabbi2022]. A warning that does not repeat is still proof of a data race. It is only that it does not work as a turnstile.

Put this together with what this lesson has shown: a fix that silences the detector may have turned a data race into a silent race condition. That is what happened when `int` was replaced with `atomic_int`.

::: limite What a silent detector means
Tu and others reproduced 20 non-blocking bugs and ran each one up to 100 times with Go's race detector. It found 10. One of the reasons given is that not every bug is a data race [@tu2019]. FastTrack guarantees at least the first race on each variable **in the execution observed** [@flanagan2009]. RacerD, Facebook's static analyser, was designed to give few false reports, and its authors admit that you can construct cases that it misses [@blackshear2018]. None of the three claims that the program is right.
:::

## An analyser that is wrong on purpose
RacerD deserves a pause, because it turned one of the field's values upside down. For decades, a good static analysis was one that let nothing through. The price was false reports, and teams that stop reading reports are left unprotected. RacerD examines each code change within minutes and would rather keep quiet than be wrong. In a little over a year, more than 2,500 problems it pointed to were fixed before reaching production [@blackshear2018].

Gorogiannis, O'Hearn and Sergey asked afterwards whether there was a theory behind the good result. They proved a **true positives theorem**: under certain assumptions, an idealised version of the analyser never gives a false report. The assumptions matter, among them that `if` and loop decisions are treated as random. The version that obeys the theorem gives 10% to 57% fewer reports than the one used in the company, and the authors make it clear that the theorem does not hold for the original RacerD [@gorogiannis2019].

Compare this with PCT and with model checking, and choose the guarantee by its use. In code review, a false report costs attention: prefer the tool that keeps quiet. In a core that decides a payment or a dose, a missed fault costs more: prefer the one that proves.

# agora
## Exercises
::: exercicio Classify before you fix
For each case, say whether there is a data race, whether there is a race condition and which remedy covers the cause.

1. Two threads in C add 1 to an ordinary `int`, with no lock.
2. A service asks the database "does this e-mail address exist already?" and, if the answer is no, inserts the row. Each command runs in its own transaction.
3. A thread creates a list, fills it and sends a message on a channel to say it has finished. The other waits for the message and reads.
4. A Python program does `if queue: item = queue.pop()` in several threads.
:::

::: solucao
1. A data race, because ordinary accesses are unordered. A race condition, because an addition can vanish. Remedy: an atomic addition or a lock around the whole addition.
2. No data race: the accesses happen inside the database, which synchronises them. There is a race condition, because two requests can both hear "no" and insert. Remedy: a unique index, handling the refusal.
3. Neither. Sending and receiving the message create the "happened before" order between filling and reading. There is no shared lock, and a lockset-only detector would warn for nothing.
4. The list is not corrupted, according to the Python documentation, which gives this very pattern as an example that is not atomic [@pythreads]. There is a race condition: the list can become empty between the question and the removal. Remedy: try to remove and handle the exception, or use `queue.Queue`.
:::

::: exercicio No lock and nothing lost: the row's version
Rewrite the hand-out so that each person reads the number **and the version** of the board, works out the sum outside the database and writes only if the version is still the same. Whoever misses their turn reads again. Force the worst case with a `Barrier` on the first try and show how many tries each person needed.
:::

::: solucao
```python rodar
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

owner = sqlite3.connect("board.db")
owner.execute("CREATE TABLE board (coats INTEGER, version INTEGER)")
owner.execute("INSERT INTO board VALUES (10, 1)")
owner.commit()
both_read = Barrier(2)


def hand_out(person):
    con = sqlite3.connect("board.db", timeout=5, isolation_level=None)
    tries = 0
    while True:
        tries += 1
        coats, version = con.execute("SELECT coats, version FROM board").fetchone()
        if tries == 1:
            both_read.wait(timeout=5)
        changed = con.execute(
            "UPDATE board SET coats = ?, version = version + 1 WHERE version = ?",
            (coats - 1, version),
        ).rowcount
        if changed:
            con.close()
            return tries


with ThreadPoolExecutor(max_workers=2) as team:
    print("Tries:", sorted(team.map(hand_out, ["Iara", "Bento"])))
print("Board and version:", *owner.execute("SELECT * FROM board").fetchone())
owner.close()
```

One person succeeds first time and the other needs two tries, whatever the order, which is why the list is sorted. The board ends at 8. The version is there for a reason: if the comparison used the number of coats, a hand-out followed by a return would bring the number back, and the check would pass without noticing the two changes. This is known as the **ABA problem**. The technique suits low contention. With many people on the same row, the repetitions pile up, and a lock or the direct `UPDATE` does less work.
:::

::: exercicio How much does the window need to shrink?
A counter receives 40 requests a second, and the read is 25 ms away from the write (made-up numbers). Use the model from the Watch it run part. (a) What is the chance of a request colliding with another? (b) What window would bring that chance down to 1 in 10,000? (c) Is that window worth pursuing?
:::

::: solucao
(a) $2\lambda w = 2 \times 40 \times 0.025 = 2$. The chance is $1-e^{-2} \approx 0.865$.

(b) We want $1-e^{-2\lambda w} = 10^{-4}$. So $w = -\ln(1-10^{-4})/(2\lambda) \approx 10^{-4}/80 = 1.25 \times 10^{-6}$ seconds, or 1.25 microseconds.

(c) No. A round trip to a database over the network usually takes far longer than that and, even if you reached the target, 40 requests a second make 3,456,000 a day and about 346 colliding requests a day. Shrinking the window changes the frequency. Closing the window, with a single command, changes the possibility.
:::

::: exercicio Why the pair (0, 0) is impossible under sequential consistency
In the test with the two buffers, prove without listing cases that the two people cannot both see 0 in a sequentially consistent execution. Then say why the proof fails with the write buffer.
:::

::: solucao
Suppose both saw 0. Under sequential consistency there is a single order of the four actions that respects each person's order. Write $g_A$, $g_B$ for the writes and $l_A$, $l_B$ for the reads of `A` and `B`.

Iara saw `B = 0`, so $l_B$ comes before $g_B$. Bento saw `A = 0`, so $l_A$ comes before $g_A$. Iara's order gives $g_A$ before $l_B$. Bento's gives $g_B$ before $l_A$. Linking them: $g_A, l_B, g_B, l_A, g_A$. The action $g_A$ would come before itself, which is absurd.

With the buffer, Iara's order guarantees only that she **noted** the write before reading. The instant at which `A = 1` reaches memory may be later than $l_B$. The step "$g_A$ before $l_B$" no longer holds, and the cycle comes apart.
:::

::: exercicio A race the vector clock does not see
Consider this history: Iara writes `x`; Iara takes and releases the lock `m`, doing nothing inside; Bento takes and releases `m`, doing nothing inside; Bento writes `x`. (a) Does the ordering detector warn? (b) Does the program have a data race in some execution? (c) What does this teach about "no warning"?
:::

::: solucao
(a) No. Iara's release comes before Bento's acquisition, and the chain write, release, acquisition, write orders the two writes.

(b) Yes, as long as what Bento does does not depend on Iara, as in this history, where he reads nothing of hers. Let Bento run first: he takes and releases `m` and is about to write `x`. Iara, who has not taken `m` yet, is also about to write `x`. The two writes are ready at the same time, with no order between them.

(c) The detector respects the order of the locks it saw. This race appears when Iara's section is left out. The example is the first figure in Mathur, Pavlogiannis and Viswanathan, who define **sync-preserving races** and show how to predict them in time almost linear in the length of the history [@mathur2021].
:::

::: exercicio When can you hand out without coordinating?
Two copies of the service go for a while without talking and then merge their changes by adding up the differences. The rule is "coats never below zero". Say that a set of operations is **confluent** with the rule if, starting from a valid state, two valid branches always merge into a valid state. (a) Are donations confluent with the rule? (b) Are hand-outs? (c) Propose a way of handing out without coordinating on each request, and prove that it works.
:::

::: solucao
Let $c \ge 0$ be the common state, and $d_1$, $d_2$ the changes in the two branches. The merge is $c + d_1 + d_2$.

(a) Yes. For donations $d_1, d_2 \ge 0$, and so $c+d_1+d_2 \ge c \ge 0$.

(b) No. With $c = 1$, each branch hands out 1 and is left with 0, which is valid. The merge gives $-1$.

(c) Divide the stock into quotas: copy $i$ receives $q_i \ge 0$, with $q_1 + q_2 = c$, and accepts hand-outs only while the total it has handed out, $r_i$, satisfies $r_i \le q_i$. The merge is $c - r_1 - r_2 \ge c - q_1 - q_2 = 0$. Coordination has not vanished: it has moved to the moment when quotas are set or reset. The price is turning someone away at one copy while the other still has coats.

The definition is a reduced version of **invariant confluence**. Bailis and others proved that it is necessary and sufficient for running without coordination while keeping the rule, with availability and convergence [@bailis2014]. This answers a design question before any code: if the rule is not confluent, no implementation trick removes the need to coordinate.
:::

::: exercicio Qualifying level: the anomaly of the one who only reads
In a database with snapshot isolation, `X` is the current account and `Y` the savings account, both at 0. $T_1$ deposits 20 in `Y`. $T_2$ withdraws 10 from `X` and charges a fee of 1 if the sum it sees would become negative. $T_3$ only reads both, to print a statement. The execution is:

`r2[X=0] r2[Y=0] r1[Y=0] w1[Y=20] c1 r3[X=0] r3[Y=20] c3 w2[X=-11] c2`

(a) Prove that the execution is not serialisable. (b) Show that, without $T_3$, it would be. (c) Point out the dangerous structure of the theorem. (d) Which fix would you choose if the statement can wait? And if it cannot?
:::

::: solucao
(a) $T_3$ read `Y = 20`, which $T_1$ wrote: $T_1 \to T_3$ (wr). $T_3$ read `X = 0`, and $T_2$ later wrote `X`: $T_3 \to T_2$ (rw). $T_2$ read `Y = 0`, and $T_1$ later wrote `Y`: $T_2 \to T_1$ (rw). The cycle $T_1 \to T_3 \to T_2 \to T_1$ rules out any queue. In business terms: the statement shows the deposit without the withdrawal, so the withdrawal would have seen a balance of 20 and there would be no fee. But the fee was charged.

(b) Without $T_3$, only $T_2 \to T_1$ remains. The queue $T_2, T_1$ produces the same values: $T_2$ sees 0 and 0, charges the fee, `X` ends at $-11$, and $T_1$ deposits 20.

(c) In the cycle, the first to commit is $T_1$. The one before it is $T_2$ and the one before that is $T_3$. The arrows $T_3 \to T_2$ and $T_2 \to T_1$ are rw and join concurrent transactions, as the theorem requires. Here the first of the three only reads.

(d) The anomaly exists because the statement was taken while $T_2$ was open. If it can wait, a deferrable read transaction, which waits for a safe snapshot, avoids the problem without aborting anyone; PostgreSQL offers this mode [@ports2012]. If it cannot, use the serialisable level for all three and handle the repetition, or make $T_2$ lock the row `Y` that it uses to decide. The last option turns the antidependency $T_2 \to T_1$ into waiting, and charges every deposit for it.

The example comes from Fekete and others, who record the surprise: until then it was assumed that read-only transactions were always safe at this isolation level [@fekete2005, pp. 497-498].
:::

## A research plan: how much does forced order improve a detector?
The experiment in the Watch it run part left a question that fits a course project or a short chapter of a master's dissertation.

- **Question.** How does the chance that a dynamic detector warns vary with the distance, in time, between the two racing accesses?
- **Hypothesis.** The chance grows with the distance up to a plateau, and is low when the accesses almost coincide.
- **Material.** From 10 to 15 short C programs with a known race: addition, publishing without a lock, double initialisation, queue. Corrected versions serve as controls, and any warning on them counts as an error.
- **Factors.** Pause before the second access (0, 10, 100 and 1,000 microseconds), number of threads (2, 4 and 8) and optimisation level. Randomise the order of the combinations.
- **Measure.** Proportion of runs with a warning in 200 runs, with a Wilson confidence interval. This lesson's first measurement, 34 in 200, gives a 95% interval from 12% to 23%. The second, 30 in 200, goes from 11% to 21%. With this sample the two cannot be told apart, and differences of a few points should not become a conclusion.
- **Analysis.** Logistic regression with a random effect for the program, because runs of the same program resemble one another.
- **Threats.** The pause changes the program being measured. Small programs do not represent systems. The result holds for one version of the detector and one processor: repeat it on x86 and ARM.
- **What would change the conclusion.** If the chance does not depend on the distance, the hypothesis falls, and the explanation should be sought in how much history the detector can hold.

Publish the programs, the versions and the raw data. Before claiming novelty, do a systematic search: this lesson has not checked whether the measurement already exists.

# lembrar
## Which guarantee to look for at each moment
| The question you have | Tool | What its silence guarantees |
|---|---|---|
| Was any access left unordered in this execution? | dynamic detector | nothing about other executions |
| Did this change create a likely race? | static analyser with few false reports | that no known pattern appeared |
| Does the fault appear with few thread switches? | controlled scheduler | that it does not appear up to that limit, with that input |
| Is the **design** right? | model checking | that it is right at the size explored and for the property written |
| Is no program in this language able to have a data race? | type system with a proof | absence of data races, and nothing about your rule |
| Does the business rule survive simultaneous requests? | constraint in the database, single command or serialisable level with repetition | the rule you wrote, where it was applied |

The last row is the only one that speaks of the result. All the others look after the means. So the first task when you suspect a race is to write, in one sentence, what should be true at the end.

## Open problems
::: aberto Giving meaning to programs with weak accesses
Languages such as C++ offer "relaxed" atomic accesses, cheap and with almost no ordering. On paper, the official model allows executions in which a value appears out of thin air: two threads justify each other. In 2015, Batty and others called this a major open problem and proved that no rule that judges one execution at a time solves it without restricting compilers [@batty2015]. Lahav and others proposed a corrected model that keeps the DRF-SC contract and excludes these cases, at the price of demanding more ordering when compiling for some architectures [@lahav2017].

Ten years on, a paper submitted to the C++ committee describes the problem as having been open for more than 20 years. The authors argue that traditional implementations already avoid it with no change at all, and ask only for a note in the standard [@stern2025]. *How to investigate it:* formalise "dependency" in such a way that real compilers respect it, and check it with small tests on several architectures. *Threat:* no case has been observed in real implementations, according to the same paper, so the lack of a counterexample says little. *What would change the conclusion:* a compiler that produces a value out of thin air in useful code.
:::

::: aberto How far can races be predicted from one execution?
A predictive detector receives a history and asks whether another order of the same actions would show a race. The proof that this is intractable is often attributed to Netzer and Miller. Mathur, Pavlogiannis and Viswanathan showed that the 1992 problem was a different one, with more powerful synchronisation and more restricted executions, and then proved that today's problem is hard: it is NP-hard, and not even treating the number of threads as a fixed parameter makes it tractable in the usual sense [@mathur2020].

```svg alt="Four steps: happens-before, linear; keeps lock order, near linear; optimistic swap, quadratic; any reordering, intractable" legenda="Each step up finds more races and costs more, in terms of the length of the history. Current research looks for useful steps between the two in the middle and the top."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="206" width="372" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="229" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Happens-before</text><text x="26" y="249" text-anchor="start" font-size="15" fill="#a9b7c6">obeys every lock seen</text><text x="374" y="239" text-anchor="end" font-size="15" fill="#34d399">linear</text><rect x="32" y="144" width="354" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="167" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Keeps lock order</text><text x="44" y="187" text-anchor="start" font-size="15" fill="#a9b7c6">may drop sections</text><text x="374" y="177" text-anchor="end" font-size="15" fill="#6aaeff">near linear</text><rect x="50" y="82" width="336" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62" y="105" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Optimistic swap</text><text x="62" y="125" text-anchor="start" font-size="15" fill="#a9b7c6">reverses some locks</text><text x="374" y="115" text-anchor="end" font-size="15" fill="#facc15">quadratic</text><rect x="68" y="20" width="318" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="80" y="43" text-anchor="start" font-size="15" fill="#e6edf3" font-weight="700">Any reordering</text><text x="80" y="63" text-anchor="start" font-size="15" fill="#a9b7c6">the whole problem</text><text x="374" y="53" text-anchor="end" font-size="15" fill="#fb8b8b">intractable</text></svg>
```

The same group found a sharp boundary. Predicting races that preserve the order of the locks is almost linear, and allowing **one** reversal already makes the problem NP-complete [@mathur2021]. In 2024, Shi, Mathur and Pavlogiannis isolated a class of reversals that can be solved in quadratic time. The matching lower bound depends on a widely accepted conjecture about complexity [@shi2024]. *Open question:* which other classes, common in real programs, fall on the tractable side? *Data:* long histories from real systems. *Threat:* the field's test sets recur from paper to paper, and a tool may become tuned to them.
:::

::: aberto Do language models understand interleaving?
The evidence is still scarce and ages quickly. Chen and others tested models from 2023 on short OpenMP snippets. The best, GPT-4, reached an F1 of 0.757 and the traditional tool 0.762; when asked which variables were racing, the models fell far behind [@chen2023]. Jain and Purandare saw good performance with sequentially consistent memory and difficulty with relaxed memories, even in small programs [@jain2025].

A 2026 study evaluated 23 models generating concurrent programs in Java and checked the answers with model checking. The most instructive finding lies in the errors that **got through**: programs in which each thread worked on an object of its own, sharing nothing. There was no race, and the request had not been met. The authors treat the lack of properties specific to each task as an open challenge [@huang2026]. It is the distinction that opened this lesson: without $\Phi$, "no race found" may reward the program that does not do the job.

*How to investigate it:* new tasks, to reduce the chance that the model has already seen them; properties written beforehand; forced order in place of repetition. *What would change the conclusion:* steady performance on large programs and on weak memory, with an explanation that a checker accepts.
:::

::: aberto Checking whether the database delivers the isolation it promises
In 2015 Bailis and others found a bug in PostgreSQL's serialisable level while they were studying Rails validations [@bailis2015]. New databases keep failing: Elle, by Kingsbury and Alvaro, found anomalies in four distributed databases [@kingsbury2020]. The theoretical limit is hard. Biswas and Enea proved that checking an execution against *read committed* or causal consistency is tractable, and that against snapshot isolation it is NP-complete, as was already known for serialisability [@biswas2019].

Elle gets round the wall by choosing operations that leave a trail, such as appending items to a list: a read reveals the history of the versions. *Open question:* how can you check a company's **real** workload, in which nobody chose convenient operations, without stopping the service? *Threat:* incomplete logs may hide the anomaly or invent one.
:::

::: aberto Discovering what the programmer intended
Lu and others were already pointing out in 2008 that tools look at one variable at a time, although a third of the bugs involved several, and that it is hard to infer which variables belong together [@lu2008]. The 2022 study of hand-made transactions shows the same gap at the database layer [@tang2022]. Manual annotation solves it where it exists, and hardly anyone annotates. *How to investigate it:* extract candidate rules from database constraints, tests and the history of fixes, and measure how many the team confirms. *Threat:* the most frequent rule in the code may be the bug itself, repeated.
:::

## What to take to your next code review
Look for the pair **read, then act**, at any layer: memory, file, database, API. Ask what can change in the middle and who guarantees that it does not. If the answer is "it is too quick to happen", you have found a race condition with its date already set.

Ask for the sentence $\Phi$ in writing, prefer the single command or the constraint to the lock, and the lock to the pause. And be wary of the fix that only made the warning go away.
