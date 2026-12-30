# ideia
## A replica is free to change, and only what grows can be merged without agreement

The first pass said that a CRDT is a piece of data whose merge always gives the same result. It left open what counts as data, what counts as a merge and what the promise leaves out. The paper that named the idea answers with an object made of five parts: a set of possible states, an initial state, queries that only read, updates that change the local copy, and a function that merges another copy's state into mine [@shapiro2011]. Each **replica** (each copy of the data) serves its user at once, without asking anyone. The conversation with the others happens later, when it can.

What makes that freedom safe is an order. Imagine the possible states arranged so that, for some pairs, you can say "this one knows everything that one knows, and perhaps more". We write $x \sqsubseteq y$. Not every pair can be compared: if Ana has noted compost and Beto has noted seeds, neither knows everything the other knows. An arrangement like this is called a **partial order**.

::: definicao Join-semilattice
A partial order $(S, \sqsubseteq)$ is a join-semilattice when every pair $x, y$ has a **least upper bound** $x \sqcup y$: a state that knows everything $x$ and $y$ know, and that is smaller than or equal to any other state with that quality. Three laws follow from the definition:
$$ x \sqcup y = y \sqcup x \qquad (x \sqcup y) \sqcup z = x \sqcup (y \sqcup z) \qquad x \sqcup x = x $$
These are the three properties from the lesson: order, grouping and repetition don't matter.
:::

**The road runs both ways.** Given a function that obeys the three laws, the order appears by itself: say that $x \sqsubseteq y$ when $x \sqcup y = y$. So it makes no formal difference whether you begin by drawing the order or by writing the merge function. In practice, beginning with the order helps more, because it forces the right question: *what does it mean for one copy to know more than another?*

::: definicao State-based CRDT
A replicated object is a state-based CRDT when three conditions hold together: the states form a join-semilattice; the merge function computes exactly $x \sqcup y$; and every update $u$ only moves the state upwards, that is, $x \sqsubseteq u(x)$ [@shapiro2011, definition 4].
:::

**The third condition is the one most often forgotten.** It explains why "take the gloves off the list" has to be written as an addition. A removal that wiped the word would move the state down, and the next merge would push it back up.

```svg alt="Diagram with three levels: empty at the bottom, then compost only and seeds only side by side, and both together at the top; lines rise from each side to the top" legenda="Read from the bottom up. Each line is a gain in knowledge. The two states in the middle can't be compared, and the merge is the first point above both."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M176 222 L112 164M224 222 L288 164M112 124 L176 66M288 124 L224 66" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M112 124 L176 66"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M288 124 L224 66"/></circle><rect x="130" y="222" width="140" height="36" rx="8" fill="#222c38"/><text x="200" y="246" font-size="16" fill="#e6edf3" text-anchor="middle">nothing written</text><rect x="30" y="126" width="140" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="100" y="151" font-size="16" fill="#e6edf3" text-anchor="middle">Ana: compost</text><rect x="230" y="126" width="140" height="38" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="300" y="151" font-size="16" fill="#e6edf3" text-anchor="middle">Beto: seeds</text><rect x="110" y="26" width="180" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="52" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">compost and seeds</text><text x="200" y="110" font-size="15" fill="#34d399" text-anchor="middle">merge</text><text x="200" y="184" font-size="15" fill="#a9b7c6" text-anchor="middle">can't be</text><text x="200" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">compared</text></svg>
```

## The promise has a name, and the name misleads

What those conditions buy is called **strong eventual consistency**. The definition has two parts. The first is about delivery: a change known to one working copy ends up known to all of them. The second is about convergence: two copies that have received the same set of changes are in equivalent states, now, with nothing more to wait for and regardless of the order of arrival [@shapiro2011, definitions 2 and 3].

Compare that with ordinary eventual consistency, as the same paper words it: copies that have received the same changes *end up* in the same state. Between receiving and agreeing there may be a period in which the system discovers a conflict, rolls back and does the work again. The strong version removes that interval.

::: debate Does the word "strong" help or hinder?
Paulo Sérgio Almeida, co-author of several of the variants below, considers the term an unfortunate choice. "Strong" brings to mind models such as linearisability, in which the system behaves as though there were a single copy, and strong eventual consistency comes nowhere near that. He also recalls that the original definition of eventual consistency, from the Bayou system, already required servers holding the same set of writes to have the same contents; the loose sense, "it will converge one day if people stop writing", would have come later [@almeida2024, p. 5].

The people who coined the term wanted to mark something else: the absence of rollback and of consensus [@shapiro2011]. The two readings agree about the mechanism and differ about the history. For a designer there is one consequence: when a product leaflet says "strong", ask in relation to what.
:::

**What the promise does not say is longer than what it does.** It doesn't say when the copies will meet. It doesn't say that the value you read now is up to date. It doesn't say that anyone will like the result. And it doesn't say that a rule spanning all the copies will be respected. Each of these silences turns into a kind of failure in the part where we break the code.

## The idea is half a century old, and what changed is who writes the merge

In January 1975, two researchers at BBN described in an RFC how to keep copies of a user register on several ARPANET computers. Each entry carried a pair as its timestamp: the time and the identifier of the machine that made the change. Between two writes, the larger timestamp won, with the machine of origin as the tie-break [@johnson1975, p. 5]. Today we call this a last-write-wins register, and it is a semilattice: the set of (timestamp, value) pairs, with the larger timestamp as the merge.

The same document already contains the problem of the gloves. If one machine deletes an entry and another modifies it unaware, the entry can be reborn on a third. The proposed solution was to mark the entry as deleted instead of removing it, and to discard the mark only once every machine was known to have heard about the deletion [@johnson1975, p. 6-8]. The text ends with an honest admission: with clocks out of step, someone may write a value, write another one later and find that the first one stayed. We'll reproduce that.

Three steps separate 1975 from today:

- **Making the programmer write the merge.** Amazon's Dynamo stored divergent versions of the shopping cart and let the application merge them. The merge it adopted never lost an "add to cart", but removed items could reappear, and the paper itself says so [@decandia2007, p. 6].
- **Saying which merges are safe.** In 2011, Shapiro, Preguiça, Baquero and Zawirski gave the conditions above and showed that counters, sets and graphs fit them [@shapiro2011].
- **Wrapping the merge in a data type.** The caller uses `add` and `remove`, as with an ordinary set, and the conflict policy comes built in. Almeida sees the main novelty there: conflicts are resolved by a specification that is part of the type, and the programmer's effort becomes choosing the right type [@almeida2024, p. 6].

## The same question allows different answers, and all of them converge

Ana removes the gloves and, at the same time, Beto adds the gloves. "At the same time" has a precise meaning: neither knew about the other's action. We say the operations are **concurrent**. If one had seen the other, there would be a **happened before** relation, written $a \prec b$ (the lesson on clocks shows how to record it).

An ordinary set has no answer for the concurrent case, because nothing in it happens at the same time. Whoever designs the CRDT has to invent one. Bieniusa and colleagues propose a principle to limit the invention: if every possible order of executing the operations gives the same state, concurrent execution must give that state too [@bieniusa2012, p. 3]. The principle settles almost everything about a set. The one pair it leaves open is adding and removing the *same* item, and at least four policies fit there: adding wins, removing wins, the larger timestamp wins, or the item is flagged as in conflict.

| Type | Rule for a concurrent add and remove | Fits when | Hurts when |
|---|---|---|---|
| Two-phase set | Removing wins, for ever | The item never returns, like a cancelled invitation | The gloves need to go back on the list |
| Add wins | Removing reaches only what was seen | Losing an addition is worse than seeing an extra item | Removing is a security act, such as revoking access |
| Remove wins | A concurrent addition is cancelled | The removal protects someone | Work vanishes from people who hadn't heard of the removal |
| Last write wins | The timestamp decides | The older value is of no interest | Clocks are wrong or both changes matter |

All these options converge. None is the right one. Preguiça gives an example in which no single rule will do: in a chat room, if the connection drops while the person reconnects through another server, she should stay in the room; if she asked to leave, she should leave even when a stray reconnection is still on its way. The proposal he describes has two removal operations, a weak one and a strong one, and he treats the general case as an open research problem [@preguica2018, p. 16].

```svg alt="A timeline with Ana removing the gloves and Beto adding them, unseen by each other; on the right, three results: add wins shows gloves, remove wins doesn't, last timestamp depends on the time" legenda="The two actions on the left are the same in all three answers. What changes is the rule built into the type."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="16" y="60" font-size="16" fill="#6aaeff" font-weight="700">Ana</text><path d="M16 78H176" stroke="#6aaeff" stroke-width="3"/><circle cx="110" cy="78" r="8" fill="#fb8b8b"/><text x="104" y="108" font-size="15" fill="#e6edf3" text-anchor="middle">removes gloves</text><text x="16" y="160" font-size="16" fill="#facc15" font-weight="700">Beto</text><path d="M16 178H176" stroke="#facc15" stroke-width="3"/><circle cx="96" cy="178" r="8" fill="#34d399"/><text x="96" y="208" font-size="15" fill="#e6edf3" text-anchor="middle">adds gloves</text><path d="M180 78 L212 118M180 178 L212 138" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M180 78 L212 118"/></circle><rect x="218" y="24" width="170" height="60" rx="8" fill="#173a30"/><text x="303" y="48" font-size="15" fill="#a9b7c6" text-anchor="middle">add wins</text><text x="303" y="72" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">gloves stay</text><rect x="218" y="98" width="170" height="60" rx="8" fill="#43262a"/><text x="303" y="122" font-size="15" fill="#a9b7c6" text-anchor="middle">remove wins</text><text x="303" y="146" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">gloves go</text><rect x="218" y="172" width="170" height="60" rx="8" fill="#222c38"/><text x="303" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">last timestamp wins</text><text x="303" y="220" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">depends on time</text></svg>
```

One detail surprises people who come from databases. Suppose Ana adds compost and removes seeds, while Beto adds seeds and removes compost. Under the "add wins" rule both items stay. No order of execution, one action after another, produces that result, because the last action in the queue would be a removal. The founding paper uses a scenario like this to prove that strong eventual consistency isn't a weaker version of sequential consistency: each allows things the other forbids [@shapiro2011, section 3.3]. For a shopping list, the result is excellent. For reasoning such as "the last line of the log says how things ended", it is a trap.

## Who chose that adding wins?
The table above looks like a menu. In many projects, nobody ever gets to read it: the rule comes inside the library. The nursery network, the people and the numbers in this scene are fictional.

Each nursery has a list of adults authorised to collect each child, on tablets that work without internet. One Thursday, at 14:05, a mother hands in a written request: the uncle may no longer collect her daughter. Marlúcia, in the office, removes the name. At 14:07, on the tablet at the gate, still offline, Benta corrects the same uncle's phone number. The program records the correction as "remove the old one, add the new one".

At 15:00, the two tablets meet. Benta's addition is a new dot, which Marlúcia's removal hadn't seen. Adding wins. The uncle is back on the list, on every copy, and no screen gives any warning.

At 17:20 he appears at the gate. Benta checks the name, it is there, and she only holds the child back because the girl herself mentions the change. Nobody did anything wrong, and neither did the system: it followed the rule. Tobias, who built it, had never read that there was one.

### Changing the rule changes who waits
The first reaction was to ask for "remove wins". Tobias counted three months of history before answering.

| If the rule is | What it gets wrong | Times in three months |
|---|---|---|
| Add wins | puts back on the list someone removed for **protection** | 3 |
| Remove wins | wipes an addition made at the same time as a tidying of the list | 14 |

Marlúcia looks at the first row: three times is three times too many. Benta looks at the second. That is fourteen people stopped at the gate, such as a grandmother the mother has recently added. About 25 minutes each, with a child watching the others go home and a teacher who should already have left. The two of them defend the same child, at different hours of the day.

Comparing 3 with 14 would be a mistake, because the harms aren't the same size. But calling the second row "a detail" would be one too. Whoever says that doesn't stand at the gate.

### What comes already chosen is seldom reviewed
Tianyin Xu and colleagues examined real configurations and requests for help from four systems. Among the configuration errors, from 17.5% to 53.3%, depending on the program, came from leaving the factory value where it didn't suit [@xu2015, p. 311 and 312]. Many people left it alone because they didn't know what it did [@xu2015, p. 311].

These are options in databases, servers and storage, reported by those who asked for help, and a CRDT's policy doesn't always appear as an option. The article itself warns that it hasn't shown that fewer options would mean fewer errors [@xu2015, p. 312]. For this lesson, it offers a modest warning: a silent default isn't a decision that someone made, and whoever uses it tends to think it is.

### Two removals, with two names
The way out resembles the one for Preguiça's chat room, a little further up. The screen came to have two gestures. **Tidying the list** is weak: any concurrent addition wins. **Barring** is strong: it beats everything, today and later, until the office undoes it with the family present.

That has its price. In the first month, someone used "bar" to clear a repeated name, and a grandmother had to go to the office. And no merge rule solves the tablet that **hasn't received** the bar yet. Between 14:05 and 15:00, the gate had no way of knowing. So the list now says "received at 11:10". If it is more than two hours old, Benta rings the office before handing the child over. That is about four calls a day, at the worst hour, and she accepted it because she helped to choose the number.

Marlúcia wanted every removal to be strong. She gave way when she saw the 14. Benta wanted no calls at all. She gave way when she heard about the three.

::: exercicio Show the case to the people who use it
A warehouse keeps dangerous tools. A list on tablets says who may take them out. The coordinator removes a person's name at the same time as the storekeeper updates that person's training. Write the question you would put **to both of them**, without mentioning CRDTs, in up to five sentences.
:::
::: solucao
One version: "Sometimes the two of you will change the same name without seeing each other. Suppose coordination took Lia off the list and, in the same minute, the store recorded her course. When the tablets come together, should she be able to take the saw or not? Does it make any difference if she left the list because she changed departments, and not because of a risk? And, when in doubt, would you rather stop someone who was allowed or let through someone who wasn't?"

**Marking, from 0 to 5.** Tells a case with people and a time (1). Makes both answer the same question (1). Looks for more than one reason for removing (2). Shows that each answer errs towards one side (1). Asking "which policy do you want?" scores zero: it hands them your job.
:::

**One step up.** A principal includes, in the choice of any synchronisation library, a compulsory line: "in a clash, X wins, and Y approved it". A director rereads the call for tenders she signed. It required the system to "work without internet and never lose data". Nobody told Tobias that forgetting an authorisation is, at times, what the system is for.

## Different authors, different objects

The acronym appears in texts that aren't talking about the same thing. It pays to know which lens each statement comes from.

| Who | What a CRDT is | What this lens sees well | What it hides |
|---|---|---|---|
| Shapiro and others, 2011 | An object that meets sufficient conditions for convergence | When equality between copies is guaranteed | The cost and the meaning of the result |
| Burckhardt and others, 2014 | A specification over visible events, separate from the code | Whether the implementation delivers the promised policy | The network and deployment in practice |
| Almeida, 2024 | A data type with its own semantics for concurrency | Why operations that don't commute also fit | What to do with rules between objects |
| Laddad and others, 2022 | A semilattice to which someone puts questions | That a read can be wrong even when the merge is right | The comfort of a ready-made library |
| Sun and others, 2018 | An indirect way of transforming positions in a text | The hidden work of turning identity into position | Uses that aren't text |

The sources, in order, are [@shapiro2011; @burckhardt2014; @almeida2024; @laddad2022; @sun2018]. The second row deserves a comment. Burckhardt, Gotsman, Yang and Zawirski describe a replicated type by a function that receives the visible events and the relation between them, and returns the answer to the query. This separates two questions that usually arrive glued together: *what answer do we want?* and *what state do we store to give that answer?* The separation makes it possible to prove that a structure delivers the policy and, as we'll see, that no smaller structure would.

A common mistake, which Almeida corrects, is to define a CRDT as "a type whose operations commute". The advance over earlier work was precisely to accept operations that do **not** commute, such as adding and removing [@almeida2024, p. 2]. What commutes is the *effect* of concurrent operations, once the design has given them enough information.

## What looks like a CRDT and isn't

**Consensus.** A group of machines that votes before accepting each change also keeps copies equal. The difference is who waits. Under consensus, an isolated minority stops. With a CRDT, even a lone copy keeps accepting changes, and so nobody can promise it that the change respects a global rule.

**Git's merge.** Git merges histories and, when two people touch the same line, it stops and asks. A CRDT never asks. It always answers, with a rule decided beforehand. Kleppmann and colleagues compare the two families when discussing software that works on the person's own device first, and point out that merge tools were designed for line-based text files and serve other formats poorly [@kleppmann2019local, p. 4-5].

**An event log.** Storing every event and replaying them is another technique, the subject of a later lesson. A set of events that only grows is a CRDT; the value computed from it will be equal everywhere only if the replay function doesn't depend on the order of arrival.

**Operational transformation.** OT reaches the same equality by another road. Instead of choosing a state that accepts any order, it rewrites each operation for the context where it will be applied. The two families touch more than their names suggest: Weidner, Miller and Meiklejohn show a way of composing CRDTs, the semidirect product, in which one operation acts on concurrent ones before they are applied, and they describe it as a restricted kind of operational transformation [@weidner2020, p. 1]. The next lesson deals with text, where this border is most disputed.

# imagine
## The sisters' papers are right about merging and misleading about crossing out

The analogy of the two papers gets the essential point right. Merging lists is an operation that doesn't care who was read first, and the crossed-out word has to remain visible for the crossing-out to survive.

It misleads in three ways. The first is **identity**. On paper, a crossed-out "salt" on one sheet and a written "salt" on the other look like the same word, and a person would turn to the sisters and ask: did you cross out yesterday's salt or today's? The program doesn't ask. Either it treats the word as the identity, and salt never comes back, or it gives a number to each writing of salt, and then it knows which one was crossed out.

The second is **growth**. The shopping paper goes in the bin on Saturday. A volunteers' digital list lasts for years, and the crossings-out pile up.

The third is **the end of the conversation**. The sisters know there are two of them. Once the two sheets are joined, it's over. In an open system, nobody knows whether there is a third sheet in a drawer, with a salt that was never crossed out. That is why throwing away the crossings-out is the hard part, rather than merging them.

# preveja
## The commonest mistake is to think that order is the only danger

People who hear "CRDT" tend to keep one word: commutative. So they check whether changing the order changes the result, see that it doesn't, and approve the function. The program below tests the three laws for six candidates, in every case of a small universe.

```python rodar
from itertools import product

states = {
    "sum": (range(4), lambda a, b: a + b),
    "average": (range(4), lambda a, b: (a + b) / 2),
    "larger": (range(4), max),
    "union": ([frozenset(c) for c in ("", "a", "b", "ab")], lambda a, b: a | b),
    "last, no tie-break": (list(product((1, 2), "xy")), lambda a, b: b if b[0] >= a[0] else a),
    "last, with tie-break": (list(product((1, 2), "xy")), max),
}
for name, (E, f) in states.items():
    order = all(f(a, b) == f(b, a) for a, b in product(E, E))
    group = all(f(a, f(b, c)) == f(f(a, b), c) for a, b, c in product(E, E, E))
    repeat = all(f(a, a) == a for a in E)
    print(f"{name:<21} order {order!s:<6} grouping {group!s:<6} repetition {repeat}")
```

Each rejected candidate fails in its own way. The sum fails only on repetition, and that was the case of the seedlings. The average fails only on grouping: averaging 0 with 0, and then with 3, gives 1.5; averaging 0 with the average of 0 and 3 gives 0.75. Anyone who tests the average with two copies will never see the defect, because grouping only means something from three upwards. Last write without a tie-break fails only on order, and only when two timestamps are equal, which almost never happens in a manual test.

The test is a proof for these small states and a hint for larger ones. It also doesn't check the third condition in the definition, that updates only move upwards. `max` passes all three laws and still can't count seedlings.

## Moving up is not the same as preserving the order

A second mistake appears even in technical texts: saying that updates have to be *monotonic* functions. Almeida shows that the term is wrong [@almeida2024, p. 18]. A function is monotonic when it preserves comparisons: if $x \sqsubseteq y$, then $f(x) \sqsubseteq f(y)$. The requirement is something else, that the function be an **inflation**: $x \sqsubseteq f(x)$. Taking 1 away from a number preserves comparisons and never moves up. It is monotonic and forbidden. What does become monotonic is the history of each replica, which only ever goes up.

## Specialists don't predict well either

In 2020 Martin Kleppmann, who has designed these algorithms for years, wrote a 24-line replicated map for a lecture and had no doubt that it was right. Only when he tried to prove it did he discover that it wasn't. He published the pseudocode and challenged his followers to find the fault. Over eleven hours, 16 people replied with attempts, many of them practising software engineers. The first correct answer came from Sreeja Nair, and another person came close; both were doing doctorates on replicated types [@kleppmann2022bug, p. 3-8].

The table of answers in that report is a portrait of wrong intuitions. The most frequent guess was that removal marks were missing, and the corrected version uses none. Others suspected message delivery, which was fine. Almost everyone looked for the problem in *one* operation. It appears only when three operations combine.

Before going on, have a try. The map stores, for each key, a triple with a timestamp and a value. Writing sends `(write, timestamp, value)`, and the receiver accepts it only if the timestamp is larger than the stored one. Deleting sends `(delete, timestamp)`, with the timestamp of the value the person saw, and the receiver removes the triple with that timestamp. Messages arrive exactly once and never before the ones that caused them. Where can two copies end up different? The answer is in the part where we break the code.

::: limite What this case proves
It is an account of one episode on a social network, with whoever chose to reply, no comparison group and no measure of individual time. The author himself calls it an informal experiment. It shows that the error is possible among experienced people; it doesn't measure how often it happens.
:::

# rodar
## The price of merging is paid on the network

The three identical lines in the first pass hide a question about cost: how much data travelled to make them equal? There are three ways of carrying a change from one copy to another, and that choice weighs more in daily life than the choice of type.

- **Send the whole state.** It withstands loss, repetition and reordering, because the next state contains everything the previous one did. It becomes expensive as the data grows.
- **Send the operation.** It is small, but it has to arrive exactly once and, as a rule, after the ones that caused it. Someone has to guarantee that.
- **Send a delta.** It is a piece of state, of the same type as the whole state, merged with the same function. Almeida, Shoker and Baquero define it by the equality $m(x) = x \sqcup m^{\delta}(x)$: merging the delta into the copy gives the same as executing the change [@almeida2018].

The experiment puts ten copies in a circle. Each talks only to its two neighbours and adds one item per round for twenty rounds. We count how many items cross the network, repetitions included. The second half loses about 30% of the letters, drawn with a fixed seed.

```python rodar
import random


def run(mode, loss, seed, n=10, writing=20):
    r = random.Random(seed)
    state = [set() for _ in range(n)]
    outbox = [set() for _ in range(n)]
    sent = rounds = 0
    while rounds < writing or len({frozenset(s) for s in state}) > 1:
        for i in range(n):
            if rounds < writing:
                state[i].add((i, rounds))
                outbox[i].add((i, rounds))
        letters = []
        for i in range(n):
            for j in ((i - 1) % n, (i + 1) % n):
                load = {"state": state[i], "delta": outbox[i]}[mode]
                sent += len(load)
                if r.random() >= loss:
                    letters += [(j, frozenset(load))]
        if mode == "delta":
            outbox = [set() for _ in range(n)]
        r.shuffle(letters)
        for j, load in letters:
            outbox[j] |= load - state[j]
            state[j] |= load
        rounds += 1
        if rounds > 200:
            return sent, "never matched"
    return sent, f"matched in round {rounds}"


for loss in (0.0, 0.3):
    for mode in ("state", "delta"):
        print(f"loss {loss:.0%} {mode:<6}", *run(mode, loss, 7))
```

With no loss, the delta figure has an exact explanation. There are 200 items. Each copy passes every item it learns to its two neighbours, once: $200 \times 10 \times 2 = 4000$. The last ten items learned in the final round were never passed on, and would have made 20 sends. That leaves 3980. The conceivable minimum would be 1800, one send of each item to each of the nine copies that lacked it. The gap between 1800 and 3980 is the price of not knowing what your neighbour already knows.

The whole state cost twelve times more. The reason is that the letter in round $t$ carries again everything written so far. If $u$ is the number of new items per round across the system, $n$ the number of copies, $g$ the number of neighbours and $T$ the number of rounds, the total grows close to
$$ n\,g \sum_{t=1}^{T} u\,t \;\approx\; \frac{n\,g\,u\,T^2}{2} $$
Doubling the time in use quadruples the bill. With deltas, it grows in proportion to what was written.

The last line matters most. With loss, **the delta never matched**. The program empties the outbox after sending, without waiting for a receipt. A lost letter takes with it an item that nobody will repeat. The whole state survived the same network because each round repairs the one before. The tolerance to faults didn't come from the merge. It came from repeating.

```svg alt="Horizontal bars: whole state 48,000 items, delta 3,980 items, conceivable minimum 1,800 items; a note that with loss the delta without receipts never matches" legenda="Items that crossed the network in the run without loss. The bottom bar is the floor: each item arrives once at every copy that lacked it."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3">whole state</text><rect x="20" y="42" width="360" height="26" rx="4" fill="#fb8b8b"/><text x="370" y="61" font-size="16" fill="#14181d" text-anchor="end" font-weight="700">48,000</text><text x="20" y="98" font-size="16" fill="#e6edf3">delta</text><rect x="20" y="106" width="30" height="26" rx="4" fill="#34d399"/><text x="60" y="125" font-size="16" fill="#34d399" font-weight="700">3,980</text><text x="20" y="162" font-size="16" fill="#e6edf3">conceivable minimum</text><rect x="20" y="170" width="13.5" height="26" rx="4" fill="#6aaeff"/><text x="44" y="189" font-size="16" fill="#6aaeff" font-weight="700">1,800</text><text x="380" y="226" font-size="15" fill="#facc15" text-anchor="end">with lost letters, delta without receipts fails</text></svg>
```

## What the published experiments found

The defect in our delta has a known cure: number the deltas, keep each one until the neighbour confirms it, and fall back on the whole state when the neighbour has been away too long. The algorithm by Almeida, Shoker and Baquero goes a step further and requires an interval of deltas to be merged only into a copy that already knows everything that came before it. Under that condition, exchanging deltas preserves the causal consistency of exchanging states [@almeida2018, p. 10-11].

There is a second defect, less visible, which our program already avoids. Look at the line `outbox[j] |= load - state[j]`: only what was new goes into the outbox. Enes, Almeida, Baquero and Leitão observed that the published algorithms passed on the whole received packet whenever *some* part of it was new. In a network with cycles there is almost always some new part. The result was that, on 15 machines in a partial mesh, exchanging deltas transmitted as much as exchanging states, and used more processor time as well [@enes2019, p. 1-7]. With two corrections (don't return things to whoever sent them, and strip from the packet what is already known), deltas became worthwhile again.

The same study measures what people tend to forget, the **metadata**: clocks, sequence numbers, identifiers. With 32 machines, they made up 97% of what the operation-based version transmitted, against 7.7% for the corrected deltas [@enes2019, p. 8]. Read this with care: the operations in the test were tiny, an increment or a single item. The larger the content, the smaller the share taken by metadata.

At Unioeste, a state university in Cascavel, Brazil, Leonardo Galesky attacked another side of the problem: not every copy needs all the data. His master's dissertation proposes VCube-Sync, which arranges the machines in a virtual hypercube and sends each change only to those who subscribed to the topic. With a single publisher and 200 nodes, average latency was 270 ms, against 854 ms for the protocol it was compared with. When every node was publishing, the latency advantage remained, 272 ms against 426 ms, but total traffic was 7.39% *higher*, because of the metadata that records each message's causes [@galesky2023, p. 41-45 of the file]. It is a good example of an honest result: the technique wins on one axis and pays on another.

Recent work returns to the case of our circle, where nobody knows what the neighbour knows. ConflictSync treats synchronisation as the problem of finding the difference between two sets by exchanging digests, with no history kept per neighbour. The authors report up to 18 times less data than sending the whole state, and warn that the advantage depends on how similar the copies are [@gomes2025sync, p. 1-2].

| Form | What the network must guarantee | After a week offline | The cost that grows |
|---|---|---|---|
| Whole state | That some letter arrives now and then | One letter settles it | Size of the data, at every send |
| Operations | Each one exactly once, causes before effects | Resend everything left in the queue | A queue kept for whoever is absent |
| Deltas | Receipts, or whole state as a fallback | Probably the whole state | Memory per neighbour |
| Digests | A few round trips | An exchange in proportion to the difference | Computation to find the difference |

Almeida sums up the choice this way: operations for a known, well-connected group; states for open groups, poor networks and long periods apart [@almeida2024, p. 27].

## What the crossings-out weigh: a sum for the volunteers

"CRDTs take up a lot of space" and "that isn't a problem these days" are sentences without a number. Let's do the sum with figures invented for the lesson. The group has 40 people and creates 60 items a day for three years. At any moment, some 150 items are alive. Each dot takes 20 bytes: 16 for the device's identifier and 4 for the counter. Each person replaces, reinstalls or restores the device three times, and gains a new identity each time.

```python rodar
people, days, items_per_day, live = 40, 3 * 365, 60, 150
dot_bytes = 16 + 4
identities = people * 3
created = days * items_per_day

marks = created * dot_bytes
vector = (live + identities) * dot_bytes
print("items created in three years:", created)
print("one mark per item created:   ", round(marks / 1e6, 2), "MB")
print("live items plus seen vector: ", round(vector / 1e3, 1), "kB")
print("one sync an hour, whole state, 40 devices, 1 day:")
for name, size in (("with marks", marks), ("with vector", vector)):
    print(f"  {name}: {size * 24 * 40 / 1e6:.1f} MB")
```

A little over a megabyte of marks fits on any tablet. The trouble is in the last sum: whoever sends the whole state pays for that megabyte in every conversation, and the mark of an item from three years ago travels more than the item ever did. With the vector, the same conversation fits through a bad connection. The sum also shows what to watch. With the vector, what grows is the identities. A web application that creates a new identity for every open tab would have thousands a month, and the advantage would shrink until it disappeared.

## The same merge fits in an SQL query

The counter that repaired the seedlings needs no library. Store each report received as a row and let `max` do the merging.

```sql rodar
create table received (tablet text, who text, seedlings int);
insert into received values
  ('ana', 'ana', 5), ('ana', 'beto', 0),
  ('beto', 'ana', 0), ('beto', 'beto', 3), ('beto', 'beto', 3);
with merged as (
  select who, max(seedlings) as seedlings from received group by who
)
select sum(seedlings) as total from merged;
```

Beto's repeated row didn't alter the answer. `max`, `min`, `bool_or` and set union are aggregates that form semilattices: you can compute them in pieces, in any order, with repetition. `sum` and `count` don't, and that is why processes that reprocess files count twice. Anyone who has repaired a duplicated table with "keep the most recent row for each key" has written, without using the name, a last-write-wins register.

# linhas
## Why merging makes the copies equal: the proof

The program's fifth line does the merging. Let's prove that the three conditions in the definition guarantee equality for any type, and not only for sets. The result is theorem 1 of Shapiro and colleagues, who refer the proof to a report [@shapiro2011]; the proof that follows is this lesson's own.

Call $c_i$ the set of updates that copy $i$ already knows: those it executed itself and those that came embedded in the states it received. For each update $u$, call $r(u)$ the state of the copy where it was born, right after executing it.

::: teorema State-based convergence
If the states form a join-semilattice, if merging computes $\sqcup$ and if every update is an inflation, then two copies that know the same set of updates are in the same state.
:::

::: demonstracao
We show, by induction on the number of steps, that the state $s_i$ of copy $i$ is always
$$ s_i = s_0 \sqcup \bigsqcup_{u \in c_i} r(u) $$
*Start.* Nothing has been done, $c_i$ is empty and $s_i = s_0$.

*The copy executes $u$.* The new state is $r(u)$, by definition. The right-hand side becomes $s_i \sqcup r(u)$. Since the update is an inflation, $s_i \sqsubseteq r(u)$, and therefore $s_i \sqcup r(u) = r(u)$. The two sides agree.

*The copy merges the state of $j$.* The new state is $s_i \sqcup s_j$. By hypothesis, that is the join of $s_0$ with all the $r(u)$ from $c_i$ and all those from $c_j$. Associativity and commutativity let us regroup; idempotence removes the repeated ones, including the second $s_0$. What remains is the join over $c_i \cup c_j$, which is the new known set.

So $s_i$ depends only on $c_i$. If $c_i = c_j$, then $s_i = s_j$.
:::

**The proof shows where each law works.** Inflation is used when the copy itself changes. Commutativity and associativity, when states meet. Idempotence, when two states that meet have a part in common, which on a real network is the normal case rather than the exception. It also shows that the proof says nothing about time: if an update never leaves the tablet, it never enters $c_j$, and the theorem remains true and useless.

## Why the operation-based version matches too

When operations travel, there is no join to absorb problems. The requirement moves elsewhere: concurrent operations have to commute, and the network has to respect causes. The design splits each change into two phases. **Preparation** runs once, at the copy of origin, looks at the state and builds the message. The **effect** runs at every copy [@shapiro2011, section 2.4].

::: teorema Operation-based convergence
Suppose each copy applies each operation exactly once, in an order that respects $\prec$, and that the effects of concurrent operations commute in every reachable state. Then two copies that have applied the same set of operations are in the same state.
:::

::: demonstracao
Let $X$ and $Y$ be the two orders of application, with the same operations. Induction on the length. If they are empty, there is nothing to prove.

Let $y$ be the first operation of $Y$. It appears somewhere in $X$. Take any operation $x$ that comes before it in $X$. It can't be that $x \prec y$, because then $x$ would come before $y$ in $Y$ as well, and $y$ is the first. It can't be that $y \prec x$, because then $y$ would come before $x$ in $X$. So $x$ and $y$ are concurrent, and their effects commute.

We can therefore swap $y$ with its left-hand neighbour, one at a time, until it reaches the beginning of $X$, without changing the final state. The two orders now begin in the same way, and what remains of each has one operation fewer and still respects $\prec$. The induction hypothesis finishes the job.
:::

**The argument looks too short to hide errors, and that is where the danger lies.** Gomes, Kleppmann, Mulligan and Beresford checked it with a proof assistant and note a subtlety: an operation may work in one state and fail in another, such as deleting an item that doesn't exist yet [@gomes2017, p. 9]. The word "reachable" in the statement carries that weight. That is why they included a model of the network in the proof, instead of assuming the network does the right thing. Earlier proofs of editing algorithms, some of them checked by machine, fell because they started from false assumptions about the environment [@gomes2017, p. 22-23].

## The set that forgets the word and remembers the crossing-out

The volunteers' list keeps the gloves for ever. We can do better. The "add wins" set can be built like this: whenever someone adds an item, they create a **dot**, a pair made of who added it and a counter belonging to that person. The state has two parts: the live dots, each with its item, and the **seen** ones, every dot this copy has ever heard of. Removing takes the dot out of the live ones and leaves it among the seen.

On merging, a copy that lacks a live dot can tell two cases apart. If the dot is among the seen, the copy once knew it and someone removed it. If it isn't, the dot is news. The rule is
$$ V'' = (V \cap V') \cup (V \setminus S') \cup (V' \setminus S) \qquad S'' = S \cup S' $$
where $V$ are the live dots and $S$ the seen ones [@almeida2024, p. 21-22].

```python rodar
from functools import reduce


def merge(a, b):
    (va, sa), (vb, sb) = a, b
    live = (va & vb) | {p for p in va if p[1:] not in sb} | {p for p in vb if p[1:] not in sa}
    return frozenset(live), sa | sb


def add(state, who, item):
    live, seen = state
    n = 1 + max([k for q, k in seen if q == who], default=0)
    old = {p for p in live if p[0] == item}
    return (live - old) | {(item, who, n)}, seen | {(who, n)}


def remove(state, item):
    live, seen = state
    return frozenset(p for p in live if p[0] != item), seen


base = add((frozenset(), frozenset()), "ana", "gloves")
ana = add(remove(base, "gloves"), "ana", "gloves")
beto = remove(base, "gloves")
caio = base

for name, order in (
    ("A B C", (ana, beto, caio)),
    ("C B A", (caio, beto, ana)),
    ("B C B A", (beto, caio, beto, ana)),
):
    live, seen = reduce(merge, order)
    print(name, sorted(live), "seen:", sorted(seen))
print("only B and C:", sorted(merge(beto, caio)[0]))
```

Ana removed the gloves and put them back. Beto removed the old gloves. Caio heard nothing. In all three orders the gloves stay, with Ana's new dot: Beto's crossing-out reached only the gloves he saw. When Ana takes no part, the gloves go, because the old dot is among Beto's seen ones.

The merge rule looks made to measure. We have to prove that it is a join.

::: lema The set of dots is a union in disguise
Associate with each state $(V, S)$ the pair $(S, R)$, where $R = S \setminus V$: the dots seen and the dots removed. Then the rule above corresponds to uniting seen with seen and removed with removed.
:::

::: demonstracao
Since $V \subseteq S$, the pair $(S, R)$ determines $V = S \setminus R$, and nothing is lost in the exchange. It remains to see that $V''= (S \cup S') \setminus (R \cup R')$. Take a dot $p$ from $S \cup S'$.

*If $p$ is in both $S$ and $S'$*, it stays outside $R \cup R'$ exactly when it is in both $V$ and $V'$. That is the first term of the rule. The other two don't include it.

*If $p$ is only in $S$*, it isn't in $R'$, because $R' \subseteq S'$. It stays outside $R$ exactly when it is in $V$. That is the second term.

*If $p$ is only in $S'$*, the same holds with the roles swapped.

The union of pairs of sets is commutative, associative and idempotent, and the rule inherits all three laws. Adding increases $S$ and may increase $R$; removing increases $R$. Both are inflations.
:::

**The lemma reveals that the removal marks haven't vanished.** They have become *implicit* in the difference between the seen and the live. The gain is compression: if Ana created dots 1 to 4000 and the copy has seen them all, Ana's part of $S$ fits in one number, 4000. A vector with one counter per person replaces thousands of marks. This is the improvement made by Bieniusa and colleagues, who eliminated explicit marks from the set [@bieniusa2012]. The price is that the size now depends on how many *people* have ever written, and not on how many items were removed.

```svg alt="Two overlapping sets of seen dots; in the shared part only what both hold live survives; in the exclusive parts whatever is live on that side survives" legenda="A dot in the middle band was seen by both copies: if either removed it, it goes. At the ends only one copy knows it, and its word stands."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="16" y="50" width="250" height="140" rx="16" fill="#16273d" stroke="#6aaeff" stroke-width="2.5"/><rect x="134" y="50" width="250" height="140" rx="16" fill="#3a3213" fill-opacity=".55" stroke="#facc15" stroke-width="2.5" stroke-dasharray="8 5"/><text x="20" y="36" font-size="16" fill="#6aaeff" font-weight="700">seen by Ana</text><text x="380" y="36" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">seen by Beto</text><circle cx="74" cy="100" r="13" fill="#34d399"/><text x="74" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">news</text><text x="74" y="158" font-size="15" fill="#34d399" text-anchor="middle">stays</text><circle cx="326" cy="100" r="13" fill="#34d399"/><text x="326" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">news</text><text x="326" y="158" font-size="15" fill="#34d399" text-anchor="middle">stays</text><circle cx="174" cy="92" r="13" fill="#34d399"/><text x="174" y="126" font-size="15" fill="#34d399" text-anchor="middle">live in 2</text><text x="174" y="144" font-size="15" fill="#34d399" text-anchor="middle">stays</text><circle cx="234" cy="92" r="13" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M225 83L243 101M243 83L225 101" stroke="#fb8b8b" stroke-width="3"/><text x="226" y="164" font-size="15" fill="#fb8b8b" text-anchor="middle">if removed</text><text x="222" y="182" font-size="15" fill="#fb8b8b" text-anchor="middle">by one, goes</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">in the middle band, absence means something:</text><text x="200" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">I knew it and no longer have it</text></svg>
```

## Can we spend less? There is a floor

Does a counter that only grows really need one number per person? It looks wasteful. Burckhardt and colleagues proved that there is no escape. The reasoning is worth seeing, because it serves any type: if a copy has to behave differently in $N$ situations, its state needs at least $N$ values, and one of them takes at least $\log_2 N$ bits.

::: teorema Floor for the state-based counter
For a counter that exchanges states over a network that may lose, repeat and reorder letters, with $n$ copies and up to $k$ increments at each of the others, some situation forces a copy to store at least $(n-1)\log_2 k$ bits [@burckhardt2014, theorem 15].
:::

::: demonstracao
A condensed version of the authors' construction. Copies $2$ to $n$ make $k$ increments each and send a letter after every one. Copy 1 receives exactly one letter from each: letter number $\alpha(r)$, coming from copy $r$. There are $k^{\,n-1}$ choices for $\alpha$.

Two different choices lead to different states. To discover $\alpha(r)$, read the value at copy 1, deliver to it the *last* letter from $r$ and read again. A correct counter now counts all $k$ increments of $r$, of which it was already counting $\alpha(r)$. The value rises by $k - \alpha(r)$, and the difference reveals $\alpha(r)$. Since the same procedure recovers every $\alpha(r)$ from the state, equal states would have equal choices.

So there are at least $k^{\,n-1}$ distinct states, and one of them needs at least $\log_2 k^{\,n-1} = (n-1)\log_2 k$ bits.
:::

```python rodar
from math import ceil, log2

print("copies    up to  bits of value  bits of state")
for n in (2, 5, 20, 100):
    largest = 1000 * (n - 1)
    print(f"{n:>6} {largest:>8} {ceil(log2(largest + 1)):>14} {ceil((n - 1) * log2(1000)):>14}")
```

With a hundred copies, a value that fits in 17 bits forces you to store 987. The vector with one number per person is, in order of magnitude, the best there is. The same paper shows that the set of dots without marks is also optimal in the worst case, on the order of $n \log m$ for $m$ operations, while the version with explicit marks spends on the order of $m \log m$ [@burckhardt2014, figure 10].

Floors belong to their hypotheses. This one holds for exchanging states over a network with no guarantees. When someone delivers each operation exactly once, the counter goes back to being a single number, and the cost changes address: it falls on whoever guarantees delivery. When there is a server that hands out and collects identifiers, the number of people that counts is the number active now, and not the number who have ever passed through [@almeida2024, p. 27-29].

## A real document is a type inside another

Nobody replicates a lone set. People replicate a task list in which each task has a title, an owner, a status and comments. The good news is that semilattices compose. A pair of them, merged part by part, is another. A map from keys to a semilattice, merged key by key, is another too [@almeida2024, p. 17]. We have used both constructions already: the counter is a map from people to numbers, and the set of dots is a pair of sets.

The bad news arrives when you delete a key that has something inside. Ana marks the task "buy a hose" as done. Beto, unaware, deletes the whole task. Preguiça describes three answers, all of them convergent [@preguica2018, p. 9-12]:

- **Deleting resets what was there.** Everything Beto saw goes, and only what Ana did in parallel remains.
- **Deleting wins.** Nothing remains, not even the parallel work.
- **Changing wins.** Ana's change brings the whole task back.

The first is the commonest in nested maps and produces the strangest result. In Kleppmann and Beresford's JSON data type, a task deleted on one side and marked as done on the other ends up as an item that has a "done" mark and no title. The authors acknowledge the surprise and remark that it might be better to discard one of the changes to preserve the expected shape, something they leave for future work [@kleppmann2017json, p. 6].

The program reproduces the case with the first policy. Each field stores its dots; deleting the task removes the dots that were seen.

```python rodar
def merge(a, b):
    (va, sa), (vb, sb) = a, b
    live = {c for c in va | vb if (c in va or c[0] not in sa) and (c in vb or c[0] not in sb)}
    return live, sa | sb


def write(state, dot, field, value):
    live, seen = state
    return {c for c in live if c[1] != field} | {(dot, field, value)}, seen | {dot}


def read(state):
    return {field: value for _, field, value in sorted(state[0])}


empty = (set(), set())
task = write(write(empty, "caio1", "title", "buy a hose"), "caio2", "done", "no")
ana = write(task, "ana1", "done", "yes")
beto = (set(), task[1])
print("Ana sees: ", read(ana))
print("Beto sees:", read(beto))
print("merged:   ", read(merge(ana, beto)))
```

The program that reads this task has to be ready for a missing title, even if no screen allows a task to be created without one. It is the concrete version of a general warning: **composition preserves convergence and doesn't preserve shape**. There are three usual ways out. Mark the task as deleted in a field of its own, instead of removing it. Treat the whole task as a single value, when its fields always change together. Or validate on reading and hide whatever is incomplete.

So the decision that weighs most when adopting a library is where the boundaries of the values lie, and it comes before the algorithm. An address with street, number and city in three independent fields may join one person's street to another's city. The same address in a single register loses one of the edits, but never invents a place that doesn't exist.

## Where this already runs

Almeida's survey lists databases that offer these types ready-made, such as Riak and Redis, the Akka library for actor systems, SoundCloud's Roshi event index, and gaming and betting applications built on top of them. For text editing, it names Automerge and Yjs [@almeida2024, p. 29-31]. It is a portrait of the time of the paper, with products that may have changed. Notice the pattern: they are nearly always counters, sets and maps in databases spread across regions, or documents edited by people. Those are the two places where waiting for the network costs more than explaining a conflict policy.

## Test every short conversation

The proofs talk about the design. The code you wrote may be something else. A cheap technique compares the implementation with a **naive model**: a second program, slow and plain to check, that stores every event and answers by applying the specification to the letter. The specification of "add wins" fits on one line: the item is present if there is a known addition that no known removal had seen [@preguica2018, p. 6].

The program generates every script of up to five steps between two copies, with three actions each: add, remove and merge the other's state. Then it checks both implementations against the model.

```python rodar
from itertools import product

actions = [(who, what) for who in "AB" for what in ("add", "remove", "merge")]


def disagrees(script, uses_seen):
    live = {"A": set(), "B": set()}
    seen = {"A": set(), "B": set()}
    knows = {"A": set(), "B": set()}
    events = {}
    for n, (me, what) in enumerate(script):
        other = "B" if me == "A" else "A"
        if what == "merge":
            if uses_seen:
                live[me] = (
                    (live[me] & live[other]) | (live[me] - seen[other]) | (live[other] - seen[me])
                )
            else:
                live[me] = live[me] | live[other]
            seen[me] = seen[me] | seen[other]
            knows[me] = knows[me] | knows[other]
        else:
            events[n] = (what, set(knows[me]))
            knows[me] = knows[me] | {n}
            live[me] = {n} if what == "add" else set()
            seen[me] = seen[me] | ({n} if what == "add" else set())
        removed = {p for e in knows[me] if events[e][0] == "remove" for p in events[e][1]}
        model = any(events[e][0] == "add" and e not in removed for e in knows[me])
        if bool(live[me]) != model:
            return True
    return False


def check(uses_seen):
    total, found = 0, []
    for size in range(1, 6):
        for script in product(actions, repeat=size):
            total += 1
            if disagrees(script, uses_seen):
                found.append(script)
    return total, found


for name, uses_seen in (("with the seen set", True), ("unites live only", False)):
    total, found = check(uses_seen)
    print(f"{name}: {len(found)} of {total} scripts disagree with the model")
    if found:
        print("  the shortest:", ", ".join(f"{q} {a}" for q, a in found[0]))
```

The wrong implementation passes more than 98% of the scripts, and that is what makes it dangerous: a hand-written test with one attractive example would probably approve it. The shortest script that defeats it is the story of the gloves. In larger projects, property-based testing libraries draw long scripts at random and shorten the failing ones by themselves. The principle is the same, and the proof tools we'll meet below carry on from where enumeration stops.

## State and operation are equivalent, with small print

The founding paper shows that each form can imitate the other [@shapiro2011, section 3.2]. From state to operation, the message is the new state and the effect is the join. From operation to state, the state is the set of known operations, and merging means uniting sets and applying whatever has become ready.

For over a decade this was cited to carry proofs from one side to the other. In 2025, Liittschwager, Castello, Tsampas and Kuper observed that the word "emulate" had never been defined precisely in this context, given that the two forms ask different things of the network. They formalised it as a simulation between transition systems and marked out which properties pass from one side to the other [@liittschwager2025, p. 1]. For someone choosing a library, the practical lesson is that "equivalent" speaks of what you observe when you query. Memory, traffic and tolerance to lost messages aren't preserved.

Between the two poles there is also the purely operation-based form, by Baquero, Almeida and Shoker. The message carries only the operation, with nothing computed from the state, and the delivery layer reports two things: the causal relation between messages, and when a message has become **causally stable**, that is, when nothing concurrent with it can still arrive. At that moment its timestamps can be discarded, and the data becomes an ordinary set [@baquero2017, p. 8-9].

# quebre
## Each part respects the rule, and the whole breaks it

The double counting of seedlings is a defect in the merge. The next one isn't. Here the merge is perfect, the copies end up equal and the result is forbidden.

The garden has 10 bags of compost. Each tablet checks the stock before withdrawing 8.

```python rodar
def value(s):
    return s["base"] + sum(s["plus"].values()) - sum(s["minus"].values())


def merge(a, b):
    sides = {c: {k: max(a[c][k], b[c][k]) for k in a[c]} for c in ("plus", "minus")}
    return {"base": a["base"], **sides}


def new():
    return {"base": 10, "plus": {"A": 0, "B": 0}, "minus": {"A": 0, "B": 0}}


a, b = new(), new()
for state, who in ((a, "A"), (b, "B")):
    if value(state) >= 8:
        state["minus"][who] += 8
print("each one sees:", value(a), value(b), "| merged:", value(merge(a, b)))

quota = {"A": 5, "B": 5}
a, b = new(), new()
for request in (8, 4):
    for state, who in ((a, "A"), (b, "B")):
        allowed = quota[who] - state["minus"][who] >= request
        if allowed:
            state["minus"][who] += request
        print(who, request, "withdrew" if allowed else "refused")
print("merged:", value(merge(a, b)))
```

In the first half, both sides checked and both were right given what they knew. The stock went to −6. Bailis and colleagues gave a name to the property that was missing.

::: definicao Confluence with respect to a rule
A set of transactions is confluent with respect to a rule $I$ when, starting from a common state that respects $I$, any two sequences of transactions that keep $I$ on each side can be merged into a state that also respects $I$ [@bailis2014].
:::

::: teorema Without confluence, someone waits
If a system accepts transactions at each copy without talking to the others, converges and never shows a state that violates $I$, then the transactions are confluent with respect to $I$. The converse also holds [@bailis2014, theorem 1].
:::

::: demonstracao
We show the first direction by contradiction. Suppose there is no confluence: there are a valid initial state and two sequences, $P$ and $Q$, each valid on its own side, whose merge violates $I$.

Put the initial state on two copies and cut the network. The requests of $P$ arrive at the first; those of $Q$, at the second. What the first copy observes is identical to what it would observe if $Q$ had never existed. In that other world, accepting $P$ is correct, and a system that doesn't wait has to accept. The same goes for the second copy. Both accept.

Reconnect the network. Convergence forces the copies to reach the merge, and the merge violates $I$. To avoid this, one of the copies would have had to wait, refuse a valid request or never match.

In the other direction, if there is confluence, each copy checks the rule locally and merges at will: by definition, no merge of valid states with a common origin is invalid.
:::

**The theorem is useful because it replaces a vague discussion ("do we need strong consistency?") with a check, rule by rule.** The table summarises part of the authors' classification and adds examples from this lesson.

| Rule | Operation | Confluent? | Example in the garden |
|---|---|---|---|
| Unique value, chosen by the person | insert | No | Two beds christened "Sun" |
| Unique value, generated by the system | insert | Yes | An identifier that includes the tablet's name |
| Sequential numbering, with no gaps | insert | No | Receipts 1, 2, 3 |
| Reference to something that exists | insert | Yes | A task linked to a bed |
| Reference to something that exists | delete the target | No | Deleting the bed while someone creates the task |
| Balance above a floor | increase | Yes | Compost has arrived |
| Balance above a floor | decrease | No | Withdrawing compost |

The authors applied the analysis to TPC-C, a standard database benchmark. Ten of its twelve consistency rules are confluent. The two that remain require sequential numbering [@bailis2014, section 6]. The result weakens two extreme positions: that every business system has to coordinate everything, and that CRDTs do away with coordination.

## Quotas buy autonomy in advance

The second half of the program shows the classic way out for numeric limits. The 10 bags become rights, shared out beforehand: 5 for each tablet. Each spends only what it has. The stock never goes negative, and nobody had to ask anything.

Notice the cost. Both tablets refused a request for 8 with 10 bags in the shed. The rule is protected, and a possible withdrawal was lost. Balegas and colleagues turned the idea into a CRDT, the bounded counter: a matrix records rights created and transferred, a vector records rights spent, and transfers happen in the background, off the path of the request [@balegas2015, p. 3-4]. Coordination hasn't disappeared. It has moved to a moment when nobody is waiting.

```svg alt="Ten bags split into two groups of five, one per tablet; each tablet spends its own; an arrow between the groups shows rights being transferred" legenda="Each bag is a right to withdraw. The rights never add up to more than the stock, so no combination of withdrawals can take it below zero."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="16" y="40" width="164" height="112" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><rect x="220" y="40" width="164" height="112" rx="10" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="98" y="30" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">tablet A: 5</text><text x="302" y="30" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">tablet B: 5</text><g fill="#34d399"><rect x="30" y="56" width="24" height="34" rx="6"/><rect x="60" y="56" width="24" height="34" rx="6"/><rect x="90" y="56" width="24" height="34" rx="6"/><rect x="120" y="56" width="24" height="34" rx="6"/></g><rect x="30" y="102" width="24" height="34" rx="6" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="66" y="125" font-size="15" fill="#a9b7c6">spent</text><g fill="#34d399"><rect x="234" y="56" width="24" height="34" rx="6"/><rect x="264" y="56" width="24" height="34" rx="6"/><rect x="294" y="56" width="24" height="34" rx="6"/><rect x="324" y="56" width="24" height="34" rx="6"/><rect x="234" y="102" width="24" height="34" rx="6"/></g><path d="M216 178 H184" stroke="#c084fc" stroke-width="3"/><path d="M184 178l10-6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M216 178 H184"/></circle><text x="200" y="206" font-size="15" fill="#c084fc" text-anchor="middle">passing rights: only this needs a conversation</text></svg>
```

## The merge is right and the question was asked too soon

Laddad and colleagues tell the story of the potato and the car. Someone puts a potato and a sports car in the basket, removes the car and checks out. The sets of added and removed items converge without fault. If the checkout reaches a copy before the removal, the order goes out with the car [@laddad2022, p. 1].

The program goes through every order of arrival and looks for answers the system would have to take back.

```python rodar
from itertools import permutations

messages = [("added", "potato"), ("added", "car"), ("removed", "car")]


def answer(arrived):
    added = {item for kind, item in arrived if kind == "added"}
    removed = {item for kind, item in arrived if kind == "removed"}
    return added - removed, len(added) + len(removed) >= 2


basket_retracts = limit_retracts = 0
for order in permutations(messages):
    views = [answer(order[:k]) for k in range(4)]
    pairs = list(zip(views, views[1:]))
    basket_retracts += any(not before[0] <= after[0] for before, after in pairs)
    limit_retracts += any(before[1] and not after[1] for before, after in pairs)
print("orders in which the basket takes back what it showed:", basket_retracts, "of 6")
print("orders in which the limit takes back what it showed: ", limit_retracts, "of 6")
```

The question "what is in the basket?" uses a subtraction, and each new removal may shrink the answer. The question "have there been at least two actions?" can only go from no to yes. There, whoever says yes with partial information is already right.

A theorem lies behind the difference. CALM says that a program has a consistent, coordination-free distributed implementation if and only if it is monotonic: more input never withdraws anything from the output [@hellerstein2020, p. 3]. Laddad and colleagues apply it to reads of CRDTs. Any copy can answer monotonic queries, at once. The others have to coordinate or accept an answer that may change [@laddad2022, p. 3-4]. Their summary of the current state of affairs is blunt: the guarantee holds as long as nobody looks.

For design, the consequence is to separate what is **shown** from what is **decided**. Showing the list with the latest information is excellent. Issuing an invoice, charging a card and granting access are decisions, and they call for a closing point: a message that says "I closed having seen these changes", or a single place that closes.

## The last write wins, but who decides which was last?

Beto reads "Saturday", talks to the team and corrects it to Sunday a minute later. His tablet's clock is five minutes slow.

```python rodar
drift = {"ana": 0, "beto": -300}


def write(who, second, value):
    return (second + drift[who], who, value)


def write_after(read, who, second, value):
    return (max(second + drift[who], read[0] + 1), who, value)


first = write("ana", 1000, "work party on Saturday")
print("time alone:            ", max(first, write("beto", 1060, "work party on Sunday"))[2])
print(
    "time and what was read:",
    max(first, write_after(first, "beto", 1060, "work party on Sunday"))[2],
)
```

Beto's correction vanished, silently, from every copy. It is the anomaly the 1975 RFC foresaw [@johnson1975, p. 9]. The second line shows the defence: the new timestamp is always larger than any timestamp already read. This protects people who correct something they saw. It doesn't protect two concurrent writes, one of which is discarded even with perfect clocks. That discarding is the type's policy, and not an accident. If both matter, the wrong choice was the type.

## The restored tablet counts too few

Counters and dots depend on one name per copy. What happens if a name is reused?

```python rodar
def merge(a, b):
    return {k: max(a.get(k, 0), b.get(k, 0)) for k in a | b}


monday = {"tablet1": 40, "tablet2": 12}
wednesday = {"tablet1": 55, "tablet2": 20}

restored = dict(monday)
restored["tablet1"] += 9
print("same name:", sum(merge(restored, wednesday).values()))

restored = monday | {"tablet1b": 9}
print("new name: ", sum(merge(restored, wednesday).values()))
```

Tablet 1 broke and came back with Monday's backup. It counted 9 more seedlings on top of 40, reached 49 and met its own 55 in the cloud. The larger is 55, and the 9 seedlings evaporated. With a new name, the total is 84. The rule holds for any CRDT that uses names: restoring a disk, cloning a virtual machine or copying the application folder to another phone creates **two copies with the same identity**. The proofs assume that this doesn't happen. Whoever runs the system has to guarantee it: a new identity at every restore.

## The 24-line map

Back to the challenge in the prediction part. Two concurrent writes to the same key, with timestamps 1 and 2. Someone sees the second and deletes it. The program goes through the orders that respect cause: deleting 2 always comes after writing 2.

```python rodar
from itertools import permutations


def old(state, op):
    kind, stamp, value, _ = op
    if kind == "delete":
        return {pair for pair in state if pair[0] != stamp}
    if all(pair[0] < stamp for pair in state):
        return {(stamp, value)}
    return state


def corrected(state, op):
    kind, stamp, value, seen = op
    kept = {pair for pair in state if pair[0] not in seen}
    return kept | {(stamp, value)} if kind == "write" else kept


w1, w2 = ("write", 1, "tea", set()), ("write", 2, "coffee", set())
delete = ("delete", 2, None, {2})

for name, effect in (("old", old), ("corrected", corrected)):
    for order in permutations([w1, w2, delete]):
        if order.index(delete) > order.index(w2):
            state = set()
            for op in order:
                state = effect(state, op)
            print(f"{name:<10}", " ".join(f"{o[0]}{o[1]}" for o in order), "->", sorted(state))
```

In the old map, a copy that receives `write2` first throws `write1` away, because its timestamp is smaller. If the deletion of 2 arrives before `write1`, there is nothing larger left in store, and the tea is accepted. Two copies with the same three messages end up different, one empty and the other with tea.

The fault lies in **forgetting that something was discarded**. The corrected version stores both concurrent writes and shows the larger; each write carries the list of those it replaces [@kleppmann2022bug, p. 6]. In his thesis, Kevin De Porre redid the case with VeriFx, a language that tries to prove convergence and returns a counterexample when it can't. The tool found the same counterexample and proved the corrected version [@deporre2022, p. 190-191]. He also found a published set whose definition was incomplete: one of the two possible readings diverges [@deporre2022, p. 184-189]. Of the 37 types in the study, only one was left without an automatic verdict, and it was a sequence, because of its recursive insertion.

The lesson in method is modest and effective: before trusting a new type, write the program that goes through every order of three or four operations. It proves nothing for large cases. It would have found this error in a second.

## Moving is more than removing and adding

Ana moves folder B into A. At the same time, Beto moves A into B. Each move is valid on its own.

```python rodar
from itertools import permutations


def above(parent, folder):
    while folder in parent:
        folder = parent[folder]
        yield folder


def apply(moves, check):
    parent = {"A": "root", "B": "root"}
    for _, folder, target in moves:
        if not (check and (folder == target or folder in above(parent, target))):
            parent[folder] = target
    return dict(sorted(parent.items()))


moves = (1, "B", "A"), (2, "A", "B")
for order in permutations(moves):
    print("without checking:", apply(order, False))
for order in permutations(moves):
    print("checking:        ", apply(order, True))
for order in permutations(moves):
    print("redone in order: ", apply(sorted(order), True))
```

Without checking, A is in B and B is in A: a loose loop, away from the root. Checking on arrival, each copy refuses a different move, and they diverge. The solution by Kleppmann, Mulligan, Gomes and Beresford is to keep a log with timestamps: on receiving an old move, the copy undoes the newer ones, applies the old one and redoes the rest, refusing again any that would create a loop. The result is the same as applying everything in timestamp order [@kleppmann2022move, p. 5-6].

The authors tried the scenario on two commercial file services. Moving the same folder to two places made one of them duplicate it, and crossing A with B led the other to an error message [@kleppmann2022move, p. 2-3]. These tests are years old, on products that change; what ages slowly is the kind of defect. The solution has a price too: across three continents, state machine replication had about four times the throughput, while the algorithm had latency up to a hundred thousand times lower [@kleppmann2022move, p. 2].

## Two versions of the program, two merges

Every proof in this lesson assumes that the copies run **the same** merge function. On devices that spend weeks switched off, that stops being true at the first release. If version 2 treats priority as a number and version 1 as text, or if version 2 changes the policy of a list, two copies with the same changes may show different documents without a single message having been lost.

Litt, van Hardenberg and Henry studied the problem in a collaborative issue tracker and propose lenses: two-way translations between formats, applied on reading, so that different versions can edit the same document [@litt2020]. The authors present the work as a research prototype. While the idea matures, three rules reduce the risk. Treat the merge function as a file format, which doesn't change without a version number. Add fields instead of changing the type of existing ones. And make an old copy clearly refuse a document it doesn't understand, instead of merging half of it.

## Two changes that only make sense together

Beto transfers 3 bags from the North bed to the South: he decreases one counter and increases another. Each counter is a correct CRDT. If a copy receives only the first half, it shows, for a while, 3 bags fewer in the garden.

Convergence doesn't help, because it deals with each object. What's missing is **atomicity**: either both changes appear, or neither does. SwiftCloud, by Zawirski and colleagues, shows that this is compatible with copies that don't wait: transactions read from a causally consistent snapshot, the changes in each become visible together, and concurrent ones are merged instead of aborted [@zawirski2013, p. 3-6 of the file]. The system pays in freshness. To survive the loss of a data centre, it prefers to serve a slightly old version, already copied to several places, over a new one that might vanish [@zawirski2013, p. 13-14 of the file].

In a document library, the home-made version is to put whatever changes together in the same document and apply the changes in a single block. If the two halves live in separate documents, the screen has to admit the gap. And atomicity still isn't a business rule: two concurrent transfers can drain the North bed below zero, each of them perfectly atomic.

## When it is safe to throw the crossing-out away

Removal marks can be discarded when no message older than they are can still arrive. The 1975 RFC already gave the method: each machine reports how far it has heard each of the others, and a deleted entry goes once all of them have confirmed something newer [@johnson1975, p. 8]. It is the same idea as causal stability.

The weak point is the word *all*. A tablet forgotten in a drawer blocks disposal for ever. Shapiro and colleagues note that this clean-up needs no consensus, but only makes progress if no process has stopped, and they consider that acceptable because the clean-up doesn't affect correctness [@shapiro2011, section 4.2]. In practice, someone sets a deadline: after ninety days, the absent tablet is expelled and has to start again from a fresh copy. That decision trades a guarantee for space, and it should appear in the design with a name and an owner. If the expelled tablet comes back and is accepted as though nothing had happened, the gloves reappear.

Jim Bauwens, in his thesis, uses delivery receipts to discover earlier that an operation has become stable, and adapts the mechanism to networks where copies join during execution [@bauwens2024, p. 4-5 of the file]. Copies leaving still appear there as a case that may call for explicit coordination [@bauwens2024, p. 170 of the file].

## A participant who lies breaks the premise

The proofs assume that everyone follows the protocol. A malicious copy, or merely a faulty one, can send two different changes under the same identifier: one to Ana, another to Beto. Their version vectors come out identical, each believes she already knows everything, and they diverge without ever noticing [@kleppmann2022bft, p. 3].

The correction Kleppmann proposes is to identify each change by the cryptographic hash of its content and of the changes it depends on, as Git does. Changing the content changes the name. With that, convergence holds with any number of dishonest participants, unlike consensus, which requires fewer than a third [@kleppmann2022bft, p. 1-5]. The author presents the sufficiency of the method for CRDTs in general as a conjecture. Sanjuán and colleagues reach the same structure by another road, that of synchronising very large and unstable networks [@sanjuan2020].

Kleppmann and Howard close the circle with confluence. A peer-to-peer database can keep its rules with any number of dishonest participants if and only if the transactions are confluent with respect to them [@kleppmann2020bec, theorem 3.1]. The same property separates what can do without waiting and what can do without trust. A digital currency fails the test, because spending isn't confluent. And converging with someone who lies doesn't mean obeying whoever is in charge: access control is still a separate problem.

## Equal copies, senseless text

Two gardeners rewrite the same instruction. One changes "water in the morning" to "water in the evening"; the other adds "before the strong sun". The copies converge on a sentence nobody wrote. We call this a **semantic conflict**: the structure is intact and the meaning isn't.

There is little measurement of it. A recent study set artificial intelligence agents to program in parallel on a CRDT document, in 600 runs of six tasks. All converged, and an inspection the author calls preliminary suggests 5% to 10% of semantic conflicts [@pugachev2025, p. 1]. It is the work of a single author, deposited without peer review, with quality judged by another model and no human comparison. It serves to show that the phenomenon exists even with full convergence, and not to estimate its frequency among people.

Product design answers better than the algorithm: show who else is editing, highlight what changed while the person was away, keep versions. Data that never asks for help needs a screen that tells people what it decided.

# agora
## Exercises, from a warm-up to a qualifying exam

::: exercicio Which of these functions can merge copies?
For each, say which of the three laws hold and, if all do, which updates would be allowed: (a) the smaller of two numbers; (b) the intersection of two sets; (c) gluing one text to the end of another; (d) logical "and"; (e) the greatest common divisor of positive integers.
:::

::: solucao
(a) All hold. "Knowing more" means being smaller, and values may only decrease. It suits "the lowest price seen so far".

(b) All hold. Knowing more means having fewer items. Updates may only remove. It suits "times when everyone is still free", as long as the initial list is the same at every copy.

(c) Only associativity. "ab" and "ba" differ, and "aa" differs from "a".

(d) All hold. False sits above true, and the only change is from true to false. It suits "still valid".

(e) All hold. The order is divisibility reversed: $x \sqsubseteq y$ when $y$ divides $x$. Updates replace the number with one of its divisors. Nobody needs this in the garden, and the example is a reminder that semilattice isn't a synonym for set.
:::

::: exercicio The counter that resets
The volunteers want to reset the count at the end of the week, without losing seedlings planted by people who were offline. Why does resetting with a third counter, "value at the time of reset", fail when two people reset at the same time? Propose a design that works.
:::

::: solucao
Suppose the count is 8. Ana and Beto reset at the same time, and each records "deduct 8" on their own line. Merging deducts 16, and the count goes to −8.

The deduction has to say *what* was deducted, and not how much. Give each planting a dot and use the structure of live and seen. Resetting removes from the live ones the dots the person sees. Two people resetting remove the same dots, once only. A planting done elsewhere has a dot nobody has seen, and survives.

```python rodar
def merge(a, b):
    (va, sa), (vb, sb) = a, b
    live = {
        p: q for p, q in (va | vb).items() if (p in va or p not in sa) and (p in vb or p not in sb)
    }
    return live, sa | sb


def plant(state, dot, seedlings):
    return state[0] | {dot: seedlings}, state[1] | {dot}


def reset(state):
    return {}, state[1]


start = plant(plant(({}, set()), ("ana", 1), 5), ("beto", 1), 3)
ana, beto = reset(start), reset(start)
caio = plant(start, ("caio", 1), 4)
final = merge(merge(ana, beto), caio)
print("two people reset, Caio planted 4:", sum(final[0].values()))
```

Almeida calls these semantics observed-cancel, and points to the reset as the example that best shows their value: you can harvest the count from time to time without losing a single increment [@almeida2024, p. 9].
:::

::: exercicio Two writes with the same timestamp
Show that (timestamp, value) pairs, with the larger pair as the join, form a semilattice when the values have a total order. Then say what happens when two devices generate the same timestamp with different values and the code compares only the timestamp.
:::

::: solucao
Comparing pairs by the first element and, on a tie, by the second is a total order. In a total order, the least upper bound of two elements is the larger of them, which always exists. So there is a join.

If the code compares only the timestamp, ties are settled by whoever arrived first or last. Two copies that receive the two values in opposite orders stay different for ever, because no future message with that timestamp will reopen the question. It is the fifth line in the test of the laws: order false, grouping and repetition true. Including the device's identifier in the timestamp avoids the tie.
:::

::: exercicio Rule by rule
Classify each rule as confluent or not, and propose the cheapest coordination for those that aren't: (a) every bed has at least one person in charge; (b) the month's budget doesn't exceed a ceiling; (c) no completed task becomes open again; (d) each person has at most one locker; (e) every photo belongs to a bed already registered, and beds are never deleted.
:::

::: solucao
(a) No. With two people in charge, each copy may remove a different one while seeing the other. Cheap coordination: only the tablet that "holds" the bed may remove the last but one.

(b) No, by the compost argument. Quotas per device, with transfers.

(c) Yes. Completing is a logical "or", which only moves up.

(d) No, if each copy may hand out a locker. The confluent version changes the rule: allow two and show the excess for someone to resolve. Many business rules accept that exchange, when an apology is possible.

(e) Yes. Inserting with a reference is confluent if nothing is deleted, as long as the reference arrives with or after the registration. Forbidding deletion did all the work.
:::

::: exercicio The set doesn't go back to the beginning
Prove: in any "add wins" set that exchanges states, over a network that may repeat and delay letters, the state after adding and removing an item differs from the initial state. Draw a conclusion about memory.
:::

::: solucao
Let $s_0$ be the initial state and $x$ the state of a copy that added the gloves; it sent $x$ in a letter. The same copy removes the gloves and is left in $s$. Suppose, for contradiction, that $s = s_0$.

Deliver the delayed letter $x$ to that copy. The specification says that the removal saw the addition, so the gloves must not appear. The state is $\mathrm{merge}(s, x)$.

Deliver the same letter to a new copy, which never heard of anything. The specification says it must show the gloves. The state is $\mathrm{merge}(s_0, x)$.

If $s = s_0$, the two states are equal and can't give different answers. Contradiction.

Conclusion: the empty set of someone who once had items carries memory. With $k$ additions already seen and removed, the argument repeats by delivering letters from different histories, and the amount of memory grows at least as the logarithm of the number of histories that have to be told apart. It is the same technique as the counter's floor. The seen vector is an almost maximally compact way of paying that bill [@burckhardt2014].
:::

::: exercicio The quotas never leak (qualifying exam level)
In the bounded counter with floor $K$, copy $i$ keeps $R_{ii}$ (rights it created), $R_{ij}$ (rights it passed to $j$) and $U_i$ (rights it spent). The value is $K + \sum_i R_{ii} - \sum_i U_i$. It spends or transfers $q$ rights only if the balance computed from what it knows is at least $q$. Prove that the value never falls below $K$, taking every executed operation into account. Then discuss what a copy with partial information sees.
:::

::: solucao
Define the true balance of copy $i$:
$$ d_i = R_{ii} + \sum_{j \ne i} R_{ji} - \sum_{j \ne i} R_{ij} - U_i $$
*The balances add up to the slack.* In $\sum_i d_i$, each transfer $R_{ij}$ appears once added, in $d_j$, and once subtracted, in $d_i$. They cancel, leaving $\sum_i R_{ii} - \sum_i U_i$, which is the value minus $K$. It remains to prove that each $d_i \ge 0$.

*The known balance is cautious.* Only copy $i$ writes $R_{ii}$, $R_{ij}$ and $U_i$, so it knows them exactly. The entries $R_{ji}$ are written by others, only grow, and $i$ may be out of date. The balance it computes is therefore less than or equal to $d_i$.

*No step makes $d_i$ negative.* Creating rights increases $d_i$. Receiving rights increases $d_i$. Spending or passing on $q$ requires a known balance of at least $q$, so $d_i \ge q$ before and $d_i \ge 0$ after. Since the balances start at zero, all of them stay non-negative, and the value is never below $K$.

*Partial information.* Can a copy know of a withdrawal by $j$ without knowing of the transfer that funded it? When complete states are exchanged, no: the state in which $j$ spent already contained the transfer received, and it travels whole. What the copy knows is a set closed backwards under cause, and the same argument, applied only to the operations in that set, gives a value greater than or equal to $K$. If someone replaces states with deltas that ignore causes, this second guarantee falls, although the first still stands.

*A hidden hypothesis.* The proof assumes that two operations of the same copy don't run at the same time on the same balance. The authors require exactly this from the database: that each copy execute the operations on a counter in series [@balegas2015, p. 5].
:::

## A research plan that fits in two months

**Question.** In shared lists, how often does the chosen policy (add wins, remove wins, last write wins) change what the person sees?

**Why it matters.** Policies are discussed through examples. If they almost never disagree, the choice can be made for simplicity. If they disagree in recognisable situations, the screen should warn people in those situations.

**Method.** Write a generator of histories with three parameters: how many people, how long they stay offline, how often they remove something that has recently been added. Run the same histories under the three policies and count the items on which they diverge. Then replace the generator with real histories from a list in your own group, with consent and without names.

**Analysis.** Decide before looking at the data what difference you would consider relevant. Report the distribution, and not only the average: a few lists probably concentrate most cases.

**Threats to validity.** The generator invents the behaviour it measures. A list among friends doesn't represent a stockroom. And "the policies disagree" isn't "the person was unhappy"; for that, you'd have to ask.

**What would change the conclusion.** If disagreement in real data falls outside the range obtained with the generator, the model of behaviour is wrong, and that becomes the interesting result.

# lembrar
## CRDTs and OT pay the same bill in different currencies

The two families solve the same problem: operations conceived in one context have to make sense in another. The difference is when and where the work happens.

| Question | CRDT | OT |
|---|---|---|
| What makes the copies equal? | The state or the effect was designed to accept any order | The operation is rewritten for the order in which it will be applied |
| What extra data is stored? | Identities, vectors, marks, alongside the data | Recent operations, until nobody can contradict them |
| Who has to be present? | Nobody | Nearly always a server that queues the operations |
| Where does the difficulty live? | Designing the type and containing the metadata | Writing correct transformations for each pair of operations |
| Who reads the content? | Only the endpoints, if you wish | Whoever transforms |

The defenders of each side look at different rows. Sun and colleagues argue that text CRDTs transform too, when they convert identities into positions, and that many advertised advantages don't survive an examination of real systems [@sun2018, p. 1-3]. Gomes and colleagues answer with the record: several transformations published for use without a server turned out to be wrong, including some with a proof [@gomes2017, p. 22]. The two criticisms hit different targets. The first is about cost and adoption; the second, about correctness without a server. A third road appeared in 2024: Gentle and Kleppmann store the history of operations with positions, as OT does, and build a CRDT structure only when merging concurrent stretches, discarding it afterwards [@gentle2024, p. 2]. The next lesson examines all three in a text.

## The account balance, with the full answer

The interview question from the first pass calls for three distinctions. Recording movements is confluent: each entry has an identity, and the union of entries converges. Showing the balance is a read that may change, and the screen should say how recent it is. Preventing the balance from going negative isn't confluent, and requires a place that decides, a quota per channel, or accepting that the limit is sometimes exceeded, with a rule for collecting later. Whoever answers "CRDTs are no use to a bank" and whoever answers "they are" are talking about different lines on that list.

Six questions help you decide before adopting a CRDT:

1. Do people need to write while apart? If not, a version per record is usually cheaper.
2. Which conflict policy does each field call for? Write the concurrent case in one sentence and show it to the people who use it.
3. Which rules involve more than one copy? For each, apply the confluence test.
4. Which reads turn into decisions? They need a closing point.
5. Who creates identities, and what happens when a backup is restored?
6. When is an absent copy expelled, and who tells the person?

## Open problems, and how to begin investigating them

::: aberto Discarding metadata in an open group
Safe clean-up depends on knowing who everyone is. In networks where copies come and go, there is no such list. *Question:* how much guarantee is lost per megabyte saved when expulsion is by deadline? *Method:* simulate arrivals, departures and returns with measured distributions, and count items that come back to life or full state exchanges. *Data:* presence records from a real application. *Threat:* one application's pattern of absence doesn't hold for another. *Status:* Bauwens leaves distributed collection with background synchronisation as future work [@bauwens2024, p. 172 of the file]; Gomes, Rodrigues and Baquero avoid history per neighbour, at the price of more round trips [@gomes2025sync]. *Would change the conclusion:* an algorithm with bounded memory and no list of participants, or a proof that none exists.
:::

::: aberto Safe reads that ordinary programmers can write
We know which queries can do without coordination, but the library says nothing when someone writes one that can't. *Question:* does a tool that flags non-monotonic queries reduce wrong decisions? *Method:* an experiment with two groups of programmers, same task, with and without the warning. *Data:* planted defects and how many are found. *Threat:* an artificial task and learning effects. *Status:* Laddad and colleagues propose the query language and treat it as a research agenda [@laddad2022, p. 4-5]. *Would change the conclusion:* both groups making the same number of errors.
:::

::: aberto Proving without being a specialist
VeriFx gave an automatic verdict on 36 of 37 types and stopped at a recursive sequence [@deporre2022, p. 184-185]. Katara takes another direction: it receives the ordinary type and a rule for conflicts, and synthesises a CRDT that is already verified [@katara2022, p. 1-2]. *Question:* how far do automated proof and synthesis go when there are sequences and rules between objects? *Method:* extend a public collection of types, including faulty versions. *Threat:* choosing only types the tool accepts. *Would change the conclusion:* an automatic proof of a complete sequence without human help.
:::

::: aberto Stability and fairness
If new concurrent operations keep arriving, one person's action may be reordered and lose its effect time and again. Kuznetsov, Perion and Tucci-Piergiovanni formalise this risk and propose reconciliation functions in which a prefix of the history becomes stable and nobody is left behind indefinitely [@kuznetsov2025, p. 1]. *Question:* how much does fairness cost in waiting, and who notices its absence? *Method:* measure, in real histories, how many times each person's action is undone by a merge. *Threat:* confusing a bad policy with bad luck. *Would change the conclusion:* finding that the losses spread evenly with no mechanism at all.
:::

::: aberto Understanding what the type decided
Kleppmann says he knows of no controlled study of how well people understand these algorithms [@kleppmann2022bug, p. 4]. Nor do we know whether the people who use the product can predict the result of a merge. *Question:* faced with a concurrent edit, what do people expect to see? *Method:* present short scenarios and ask for a prediction before showing the result, as in this lesson. *Data:* answers from different audiences, including people who use screen readers. *Threat:* the wording of the question suggests the answer. *Would change the conclusion:* a nearly unanimous expectation, which would become a requirement.
:::

**If you keep one sentence from this lesson, let it be this:** the merge proves that the copies will be equal, and only the design can promise that they will be right.
