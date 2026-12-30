# ideia
## A text is a queue in which everyone keeps changing places

The previous lesson dealt with sets, counters and maps. In those, each thing has a name, and order doesn't matter. A text is different: the order is the content. The same letter appears many times, and the natural way to speak of one of them is to say where it is. The problem in this lesson is born there. "Where" is a piece of information that ages with every key someone else presses.

The operation `put S at position 5` looks complete. It hides a context: the text Davi had on his screen when he counted to 5. Outside that text, the 5 may point somewhere else. The two families of solution are two ways of not losing the context. **Operational transformation** (OT) keeps what has happened since and works the number out again. **Sequence CRDTs** never write the number in the message: they use the name of the neighbouring letter.

## What is required of a group editor

The founding literature of the field set three requirements, which Sun and colleagues summarise like this [@sun2018, p. 3]:

- **Cause before effect.** If Davi replied to something Ana wrote, nobody sees the reply first.
- **Convergence.** Whoever has received the same edits sees the same text.
- **Preservation of intention.** The effect of an edit on the other screens is the same as it had on the screen of whoever made it.

The first two are precise. The third uses the word "intention", and for over twenty years each paper read it in its own way. In 2016, Attiya, Burckhardt, Gotsman, Morrison, Yang and Zawirski proposed a specification that can be checked [@attiya2016, p. 3-4].

::: definicao Strong list specification
There is a single total order among all the letters ever inserted, including the deleted ones, such that: (a) each screen shows exactly the letters whose insertion it knows and whose deletion it doesn't; (b) they appear in that order; (c) a letter inserted at position $k$ appears at position $k$ on the screen of whoever inserted it.
:::

**The weak specification asks for less:** the order only has to be coherent among letters that some screen has shown together. The difference appears when the letter separating two others is deleted. Ana puts `a` before the `x`; Beto puts `b` after the `x`; Caio deletes the `x`. By the strong version the result is `ab`, because `a` came before `x`, which came before `b`. By the weak one, `ba` is accepted too, since the `x` is no longer there as a witness. The authors show that a CRDT protocol, RGA, meets the strong version. They conjectured that the Jupiter protocol, the basis of Google Docs, meets the weak one; Wei, Huang and Lu proved the conjecture [@wei2018, p. 1].

Notice what neither of them says. They don't say whether two words typed at the same point stay whole. They don't mention bold, comments or undo. Each of these silences became a field of research.

## Three decades in five movements

**1989: editing without asking permission.** Ellis and Gibbs describe an editor in which people see their own edits at once, with no lock, and in which other people's edits are transformed before being applied [@ellis1989]. OT is born, with no server to set the order.

**1995: a server in the middle.** The Jupiter system connects each client to a central server [@nichols1995; @wei2018, p. 2]. Each pair of client and server has only two sides, and transformation becomes much simpler. This is the lineage that reaches Google Docs: in 2010 the team publicly described a protocol with revision numbers, a log on the server and a single pending change per client [@google2010].

**1996 to 2005: the hunt for counterexamples.** To do without the server, transformations have to obey a second property. One function after another was published as correct and later brought down [@gomes2017, p. 22].

**2006 onwards: naming the letters.** WOOT opens the family of text CRDTs, and the acronym makes a joke of it: without operational transformation [@sun2018, p. 1]. Treedoc, Logoot, RGA, LSEQ and YATA follow, along with libraries such as Automerge and Yjs [@almeida2024, p. 31]. They pay in memory and prove more.

**2019 onwards: meaning, formatting and cost.** It turns out that nearly all of them can shuffle words together [@kleppmann2019inter]; algorithms appear for formatted text [@litt2022], and hybrids that store positions and build identities only when they need them [@gentle2024].

```svg alt="Three ways of saying here: position 5 with a history for working it out again; after the letter named base 5, which doesn't change; and position 5 plus the version of the text where it was counted" legenda="All three messages describe the same edit by Davi to PLATE. The difference is which information travels and who does the sum again."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14" y="16" width="372" height="72" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="28" y="42" font-size="16" fill="#6aaeff" font-weight="700">OT</text><text x="110" y="42" font-size="16" fill="#e6edf3">put S at position 5</text><text x="110" y="70" font-size="15" fill="#a9b7c6">the receiver recounts: 5 becomes 6</text><rect x="14" y="99" width="372" height="72" rx="10" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="28" y="125" font-size="16" fill="#c084fc" font-weight="700">CRDT</text><text x="110" y="125" font-size="16" fill="#e6edf3">put S after the letter base.5</text><text x="110" y="153" font-size="15" fill="#a9b7c6">the name is valid on any screen</text><rect x="14" y="182" width="372" height="72" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="28" y="208" font-size="16" fill="#34d399" font-weight="700">Hybrid</text><text x="110" y="208" font-size="16" fill="#e6edf3">position 5, counted in version v1</text><text x="110" y="236" font-size="15" fill="#a9b7c6">names only when merging</text></svg>
```

## The same calculation seen from two sides

::: debate Do text CRDTs transform too?
Sun, Sun, Agustina and Cai maintain that they do. A person types at a position and sees letters at positions. A CRDT converts position into identity at the origin and identity into position at the destination. The arriving position differs from the departing one by exactly the effect of the concurrent edits. That is what OT calculates directly; a CRDT would do it indirectly, and the literature would be hiding the cost of the conversions [@sun2018, p. 2-7].

Gentle and Kleppmann, coming from the other camp, agree with the technical part: they describe the round trip between position and identity as being, in effect, an operational transformation, and build an algorithm on top of it [@gentle2024, p. 4-5].

What remains in dispute is what to conclude. For Sun and colleagues, the advertised gains of CRDTs don't hold up in real editors. For Gentle and Kleppmann, the equivalence lets you choose, at each moment, the cheaper representation. One fact helps in reading the debate: the authors of the first text include people linked to a company that does co-editing with OT, and those of the second include authors of CRDT libraries. That doesn't invalidate the arguments. It calls for checking each measurement.
:::

# imagine
## A ticket with a number, a ticket with a name, and what the theatre leaves out

The theatre in the first pass is right about the central exchange: a number is short and ages; a name is long and lasts.

The analogy misleads when it suggests that someone knows all the numbers. In the theatre there is a member of staff who sees the whole room. In an editor without a server, each person sees a room with different seats, and the tickets are exchanged between rooms.

It also hides the seat that was removed. If someone asks for "a place after the Eva seat" and the Eva seat has been carried off, the request makes sense only if the room still keeps a mark of where Eva used to be. An editor keeps such marks by the hundred thousand, because writing is, to a large extent, deleting.

And the theatre has no sentences. Two families who ask to sit together at the same point accept sitting one after the other, in either order. Nobody would accept alternate seats, one from each family. An algorithm that thinks only of isolated seats may do that and be formally correct.

# preveja
## Three predictions that tend to fail

**"It's rare for two people to touch the same place."** In part, it's true. Nguyen and Ignat examined logs of 108 documents written in groups by engineering students in a shared editor. They looked for edits by different people less than 30 seconds and 10 characters apart. There were few: around 2% of the cases considered, for insertions inside the other person's stretch. But when they did occur, they almost always became an actual conflict, about 97% of the time [@nguyen2020, p. 13]. The rare is concentrated at the worst moment. Hoai Le Nguyen's thesis, which includes this study, concludes in the same direction and points out that long divergence raises the chance of conflict [@nguyen2021].

**"There's always room for a number between two numbers."** The challenge in the first pass used places such as 0.5. In mathematics, there is always another number between two numbers. On a computer, an ordinary number has 64 bits.

```python rodar
def fit(choose):
    left, right, letters = 5.0, 6.0, 0
    while True:
        new = choose(left, right)
        if not left < new < right:
            return letters
        left, letters = new, letters + 1


print("always halfway:       ", fit(lambda a, b: (a + b) / 2), "letters")
print("a tenth of the space: ", fit(lambda a, b: a + (b - a) / 10), "letters")
```

Typing a sentence at the same point exhausts the space in 50 letters. Dividing more carefully postpones the end and doesn't avoid it. The algorithms in this family use identifiers of variable size, paths in a tree, and then the problem changes shape: the names get longer and longer [@almeida2024, p. 31].

**"If everyone receives the same edits, the server makes no difference."** It does, and the reason takes up the part about the lines. With two people, a careful adjustment function is enough. With three, the same function may give different results depending on the order in which it is applied, even if it is right for every pair.

# rodar
## What the server does for everyone

The program in the first pass had two screens and one edit from each. A real editor has people typing without a pause while messages are on their way. The most widely used solution puts a server in the middle and gives it one task: numbering.

The protocol described by the Google Docs team fits into a few rules [@google2010]. The server keeps a numbered log of changes. Each client knows the last revision it has seen, which of its changes is on its way and which are queueing. Only one travels at a time. When someone else's change arrives, the client adjusts it against its own pending ones, and adjusts its pending ones against it. When a change arrives at the server, the server adjusts it against everything logged after the revision it was based on, and appends it.

The program simulates three people typing and deleting at random moments. Each session has 60 steps. We repeat 500 sessions.

```python rodar
import random


def apply(text, op):
    kind, p, letter = op
    if kind == "nothing":
        return text
    return text[:p] + letter + text[p:] if kind == "put" else text[:p] + text[p + 1 :]


def pair(mine, official):
    """Adjusts each to the other. On a tie, the one already on the server goes first."""
    (a, p, x), (b, q, y) = mine, official
    if "nothing" in (a, b):
        return mine, official
    if a == b == "cut":
        if p == q:
            return ("nothing", 0, ""), ("nothing", 0, "")
        return (a, p - (q < p), x), (b, q - (p < q), y)
    if a == b == "put":
        return ((a, p + 1, x), official) if q <= p else (mine, (b, q + 1, y))
    if a == "put":
        return ((a, p - 1, x), official) if q < p else (mine, (b, q + 1, y))
    return ((a, p + 1, x), official) if q <= p else (mine, (b, q - 1, y))


def session(seed, people=3, steps=60):
    r = random.Random(seed)
    log, post, official = [], [], ""
    screens = [{"n": n, "text": "", "seen": 0, "sent": None, "queue": []} for n in range(people)]

    def send(s):
        if s["queue"] and not s["sent"]:
            s["sent"] = s["queue"].pop(0)
            post.append((s["n"], s["seen"], s["sent"]))

    def receive(s):
        author, op = log[s["seen"]]
        s["seen"] += 1
        if author == s["n"]:
            s["sent"] = None
            return
        if s["sent"]:
            s["sent"], op = pair(s["sent"], op)
        for i, mine in enumerate(s["queue"]):
            s["queue"][i], op = pair(mine, op)
        s["text"] = apply(s["text"], op)

    def server():
        author, base, op = post.pop(0)
        for _, other in log[base:]:
            op, _ = pair(op, other)
        log.append((author, op))
        return apply(official, op)

    for _ in range(steps):
        s, action = r.choice(screens), r.choice(("type", "type", "send", "server", "receive"))
        if action == "type":
            text = s["text"]
            cuts = text and r.random() < 0.3
            op = (
                ("cut", r.randrange(len(text)), "")
                if cuts
                else ("put", r.randint(0, len(text)), "abc"[s["n"]])
            )
            s["text"] = apply(text, op)
            s["queue"].append(op)
        elif action == "send":
            send(s)
        elif action == "server" and post:
            official = server()
        elif action == "receive" and s["seen"] < len(log):
            receive(s)
    while post or any(s["queue"] or s["sent"] or s["seen"] < len(log) for s in screens):
        for s in screens:
            send(s)
            while s["seen"] < len(log):
                receive(s)
        if post:
            official = server()
    return {s["text"] for s in screens} == {official}


print("sessions in which every screen ended the same:", sum(map(session, range(500))), "of 500")
```

All 500 ended the same. This is a test, and not a proof; the proof comes in the next part, and explains why two well-chosen rules, `pair` and the server's queue, cope with any number of people. Look at `send`: holding back the next changes until the previous one is confirmed guarantees that every change reaching the server is based on a revision the server knows.

The cost appears in the same design. The server has to read the content in order to adjust. If it goes down, nobody receives anyone else's changes. And the order of arrival decides ties: people with a worse connection lose their place more often. That rarely matters within a word; on a sign-up list, it would.

## What it costs to be away

With everyone connected, each change meets few concurrent ones. Sun and colleagues estimate no more than ten in normal sessions [@sun2018, p. 13]. The sum changes when someone spends the day offline. If each side made $n$ edits, each of the $n$ on one side has to be adjusted against the $n$ on the other: $n^2$ adjustments.

```python rodar
from math import log2

print("edits per side   n x n adjustments   proportional to n log n")
for n in (10, 100, 1000, 10000):
    print(f"{n:>14} {n * n:>19} {round(2 * n * log2(2 * n)):>25}")
```

The third column is the shape of growth that Gentle and Kleppmann obtain by replacing pairwise adjustments with a structure of identities built on the spot [@gentle2024, p. 2]. Don't compare the columns as times: each step costs something different. Compare how they grow.

The same authors measured the effect on seven editing histories derived from real documents. The extreme case has 299 authors and many parallel branches. Some figures, all with the entire history merged in one go [@gentle2024, p. 11-13]:

| Measure | Hybrid (Eg-walker) | OT in the comparison | Reference CRDT | Automerge |
|---|---|---|---|---|
| Merging the history with many branches | 23.5 ms | 61 minutes | 26.2 ms | 520 ms |
| Merging a sequential history (S1) | 1.8 ms | 2.4 ms | 17.9 ms | 620 ms |
| Memory with that sequential document open | 597 KiB | 597 KiB | 11.7 MiB | 294 MiB |

Three readings. With no concurrency, OT and the hybrid pay almost nothing, and the CRDT always pays. With a great deal of divergence, the OT in the comparison becomes unworkable. And the difference between two CRDTs, in the first row, is twentyfold: the quality of the implementation weighs as much as the family.

Now the reservations. The OT measured was written by the authors themselves, with an algorithm that works without a server; the server version, the most used in industry, was left out because it doesn't support the branches in the test. Merging a whole history is the worst case, and not daily use. Library versions change quickly. What survives these reservations is the shape: quadratic on one side, a permanent memory cost on the other.

## Delay changes people, and not only the text

Convergence promises that the text will be the same. While it isn't, people work with different versions. Ignat, Oster, Fox, Shalin and Charoy simulated delay in a group note-taking task. The delay harmed performance, through the difficulty of managing redundancy and errors across the document. The authors' interpretation is that people lose track of what the others are doing and go back to working alone. Less experienced groups tried to compensate by talking more; experienced ones didn't change their communication and remained sensitive to the delay [@ignat2015].

It is a laboratory study, with an artificial task, in French. Even so, it suggests a design criterion that performance tables don't show: an algorithm that hides delay perfectly may make the work worse, if the screen doesn't say that edits are on their way.

# linhas
## What the adjustment function has to promise

Call $T(x, y)$ the operation $x$ rewritten to come after $y$. The program's fifth line is a piece of it. The first promise deals with two operations.

::: definicao First transformation property (TP1)
For any concurrent operations $x$ and $y$ made on the same text, applying $x$ and then $T(y, x)$ gives the same text as applying $y$ and then $T(x, y)$.
:::

**Draw it as a diamond.** At the top, the common text. You go down on the left through $x$ and then through the adjusted $y$; on the right, through $y$ and then the adjusted $x$. TP1 says that both paths reach the same point. The defect in the part that breaks the code, `PLATES!` against `PLATE!S`, is a diamond that doesn't close.

```svg alt="Diamond: PLATE at the top; 3PLATE on the left; PLATES on the right; 3PLATES at the bottom; the edges carry the operations and their adjusted versions" legenda="Two paths from the same text to the same text. The lower edges carry the adjusted operations: only the S changed its number."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M168 50 L96 112M232 50 L304 112M96 152 L168 216M304 152 L232 216" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 50 L96 112"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M96 152 L168 216"/></circle><g font-size="18" font-weight="700" text-anchor="middle"><rect x="145" y="14" width="110" height="36" rx="8" fill="#222c38"/><text x="200" y="38" fill="#e6edf3">PLATE</text><rect x="32" y="114" width="120" height="36" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="92" y="138" fill="#e6edf3">3PLATE</text><rect x="248" y="114" width="120" height="36" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="308" y="138" fill="#e6edf3">PLATES</text><rect x="134" y="218" width="132" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="243" fill="#e6edf3">3PLATES</text></g><text x="112" y="76" font-size="15" fill="#6aaeff" text-anchor="end">Ana: 3 at 0</text><text x="288" y="76" font-size="15" fill="#facc15">Davi: S at 5</text><text x="112" y="198" font-size="15" fill="#facc15" text-anchor="end">S at 6</text><text x="288" y="198" font-size="15" fill="#6aaeff">3 at 0</text></svg>
```

The second promise is needed only when three operations can be combined in any order.

::: definicao Second transformation property (TP2)
For three concurrent operations, adjusting $z$ against $x$ and then against $T(y, x)$ gives the same operation as adjusting $z$ against $y$ and then against $T(x, y)$.
:::

**TP1 compares texts; TP2 compares operations.** Randolph, Boucheneb, Imine and Quintero gather the definitions and the best-known functions in a common notation, which makes it possible to test them side by side [@randolph2013, p. 5-8]. We do so with the function that adjusts positions and breaks ties by author, along the lines proposed by Ressel and colleagues. The program examines every possible trio on a three-letter text.

```python rodar
from itertools import product


def adjust(x, y, marks):
    if x is None or y is None:
        return x
    p, q = x[1], y[1]
    if y[0] == "put":
        stays = p < q or (p == q and x[0] == "put" and x[2] < y[2])
        return x if stays else (x[0], p + 1, x[2])
    if x[0] == "cut" and p == q:
        return None
    if marks or p <= q:
        return x
    return (x[0], p - 1, x[2])


def operations(size, letter):
    return [("put", p, letter) for p in range(size + 1)] + [("cut", p, letter) for p in range(size)]


def check(marks):
    bad = total = 0
    example = None
    for trio in product(*(operations(3, letter) for letter in "xyz")):
        for i in range(3):
            x, y, z = trio[i - 2], trio[i - 1], trio[i]
            total += 1
            via_x = adjust(adjust(z, x, marks), adjust(y, x, marks), marks)
            via_y = adjust(adjust(z, y, marks), adjust(x, y, marks), marks)
            if via_x != via_y:
                bad += 1
                example = example or (x, y, z, via_x, via_y)
    return bad, total, example


for name, marks in (("deleted letter vanishes", False), ("deleted letter leaves a mark", True)):
    bad, total, example = check(marks)
    print(f"{name}: {bad} of {total} trios disagree")
    if example:
        x, y, z, via_x, via_y = example
        print(
            f"  {x[0]} {x[2]} at {x[1]}, cut {y[1]}, {z[0]} {z[2]} at {z[1]}: becomes {via_x[1]} or {via_y[1]}"
        )
```

That makes 18 trios in 1029, less than 2%. Anyone testing a few cases by hand would think the function works, and that is what happened in the literature.

## The tie that never existed

The printed example tells the whole story. In the text `abc`, someone puts `y` before the `a`. Someone deletes the `a`. Someone puts `x` after the `a`. The desired order is clear: `y`, then `x`.

One path adjusts `x` against the insertion of `y` first. The positions are 1 and 0, there is no tie, and all goes well. The other path adjusts against the deletion first. Without the `a`, the position of `x` drops from 1 to 0. Now both insertions are at position 0. The function sees a tie and settles it by the author's name. Only nobody had tied: the tie was manufactured by the deletion. The literature calls it a **false tie** [@sun2018, p. 14].

```svg alt="Text a b c with y before the a and x after the a; when the a is deleted, the arrows of y and x point to the same spot" legenda="At the top, y and x are on different sides of the a. Below, without the a, both numbers become 0, and the information about who came first is lost."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g font-size="22" font-weight="700" text-anchor="middle"><rect x="130" y="60" width="44" height="44" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="152" y="90" fill="#e6edf3">a</text><rect x="194" y="60" width="44" height="44" rx="6" fill="#222c38"/><text x="216" y="90" fill="#e6edf3">b</text><rect x="258" y="60" width="44" height="44" rx="6" fill="#222c38"/><text x="280" y="90" fill="#e6edf3">c</text><rect x="194" y="200" width="44" height="44" rx="6" fill="#222c38"/><text x="216" y="230" fill="#e6edf3">b</text><rect x="258" y="200" width="44" height="44" rx="6" fill="#222c38"/><text x="280" y="230" fill="#e6edf3">c</text></g><path d="M120 34V104" stroke="#6aaeff" stroke-width="3"/><text x="112" y="30" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">y at 0</text><path d="M184 34V104" stroke="#facc15" stroke-width="3"/><text x="192" y="30" font-size="16" fill="#facc15" font-weight="700">x at 1</text><path d="M120 108 L178 190" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M184 108 L184 190" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M184 108 L184 190"/></circle><path d="M182 194V248" stroke="#fb8b8b" stroke-width="4"/><text x="172" y="220" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">both at 0</text><text x="172" y="240" font-size="15" fill="#a9b7c6" text-anchor="end">who came first?</text><text x="330" y="150" font-size="15" fill="#fb8b8b" text-anchor="middle">cut the a</text></svg>
```

This isn't a lack of ingenuity. The information is no longer in the operation.

::: teorema Position, letter and author can't settle the false tie
No adjustment function that receives only the kind, position, letter and author of each operation can, at the same time, converge in any order and keep each letter on the side where it was written.
:::

::: demonstracao
The proof is this lesson's own and uses the requirement of keeping the side, which is stronger than converging alone. Take the text `a` and two situations.

*Situation 1.* One person puts `x` at position 1, after the `a`. Another puts `y` at position 0, before the `a`. A third deletes the `a`. The result has to be `yx`.

*Situation 2.* The same people and letters with the places swapped: `x` at position 0 and `y` at position 1. The result has to be `xy`.

Look at a copy that receives the deletion first. The text becomes empty, and the only possible position for an insertion is 0. In both situations, the adjusted `x` is "put x at 0", and the adjusted `y` is "put y at 0". The copy applies `x` and has to adjust `y` against `x`. The function receives exactly the same arguments in the two situations and returns the same position. If it returns 0, situation 2 ends in `yx`, which is wrong. If it returns 1, situation 1 ends in `xy`, which is wrong.
:::

**The published result is stronger.** Randolph and colleagues don't assume that the side is kept. Using controller synthesis, a technique that searches exhaustively for a winning strategy, they conclude that there are functions satisfying TP1 with these simple signatures and that none satisfies TP1 and TP2 together [@randolph2013, p. 1]. There are two ways out: put more information in the operation or in the text, or never need TP2.

## First way out: leave the deleted letter in place

The second line printed by the program shows the first way out. If the deleted letter goes on occupying its place, invisible, deleting shifts nobody. The position of `x` is still 1, that of `y` is still 0, and no false tie is born. In 1029 trios, none disagrees. The idea was published as transformation functions with marks, and Gomes and colleagues record that, up to 2017, it was the only OT claiming TP2 for which no counterexample was known [@gomes2017, p. 22].

Notice what has happened. To rescue the positions, we kept the deleted letters, exactly the cost attributed to CRDTs. The families meet in the same place.

## Second way out: a single place to decide the order

::: teorema With a central order, TP1 is enough
Suppose a server puts every operation into a single sequence; that each client exchanges messages only with it, in order; and that TP1 holds. Then, when no messages are on their way, every screen shows the server's text.
:::

::: demonstracao
Fix a client. At any moment, its screen shows the server's text at some revision $r$, followed by the local changes not yet confirmed, $m_1, \dots, m_k$, each written to come after the previous one. We call this the **invariant** and show that every step preserves it.

*The person types.* The new change is written on top of what is on the screen and goes to the end of the list. The invariant holds.

*Someone else's change $s$ arrives, number $r+1$.* It was written to come after revision $r$, as was $m_1$. They are concurrent on the same text. TP1 guarantees that applying $m_1$ and then $T(s, m_1)$ gives the same as applying $s$ and then $T(m_1, s)$. Repeat with $m_2$ and the adjusted version of $s$, and so on up to $m_k$: it is a row of diamonds side by side. At the end, the screen shows revision $r+1$ followed by the adjusted $m_i$.

*The confirmation of $m_1$ arrives.* The server logged it as revision $r+1$, adjusted against what came before. The client has already processed those same changes, in the same order and with the same function, so its adjusted $m_1$ equals the logged one. The screen doesn't change; $m_1$ moves from the list to the confirmed prefix.

When there are no messages and no pending changes, $k = 0$ and the screen shows the last revision, which is the same for everyone.
:::

**Every diamond has the server on one side.** Three operations from three clients are never combined in different orders, and the question TP2 answers is never asked. The program in the previous part is this argument in code. Sun and colleagues insist on a related and correct point: avoiding TP2 is the job of the control algorithm, and there are controls that avoid it without a transforming server [@sun2018, p. 14].

## Third way out: the letter says next to whom it was born

Sequence CRDTs take the mark to its ultimate consequences. Fugue, by Weidner and Kleppmann, is one of the plainest to explain. The text is a tree. Each letter is the child of another, on the left or on the right. Reading the text means walking the tree: first the left children, then the letter itself, then the right children [@weidner2023, p. 4-5].

To insert between two neighbouring letters: if the left one has no right children yet, the new letter is born there; if it has, the new letter is born as a left child of the next one. The receiver doesn't have to calculate any position. It hangs the letter where the message says, and siblings on the same side are ordered by identifier.

```python rodar
import copy


class Text:
    def __init__(self, author):
        self.author, self.n = author, 0
        self.nodes = {None: ("", None, "R", True)}

    def order(self, node=None):
        children = {
            side: sorted(i for i, x in self.nodes.items() if i and x[1] == node and x[2] == side)
            for side in "LR"
        }
        for c in children["L"]:
            yield from self.order(c)
        yield node
        for c in children["R"]:
            yield from self.order(c)

    def visible(self):
        return [i for i in self.order() if not self.nodes[i][3]]

    def __str__(self):
        return "".join(self.nodes[i][0] for i in self.visible())

    def put(self, position, letter):
        left = self.visible()[position - 1] if position else None
        parent, side = left, "R"
        if any(i and x[1] == left and x[2] == "R" for i, x in self.nodes.items()):
            everyone = list(self.order())
            parent, side = everyone[everyone.index(left) + 1], "L"
        self.n += 1
        self.nodes[(self.author, self.n)] = (letter, parent, side, False)

    def cut(self, position):
        i = self.visible()[position]
        self.nodes[i] = (*self.nodes[i][:3], True)

    def merge(self, other):
        for i, x in other.nodes.items():
            self.nodes[i] = (*x[:3], x[3] or self.nodes.get(i, x)[3])


def copy_for(text, author):
    new = copy.deepcopy(text)
    new.author, new.n = author, 0
    return new


base = Text("base")
for k, letter in enumerate("milk."):
    base.put(k, letter)
ana, davi = copy_for(base, "ana"), copy_for(base, "davi")
for k, letter in enumerate(" eggs"):
    ana.put(4 + k, letter)
for letter in reversed(" bun"):
    davi.put(4, letter)
davi.cut(0)
only_ana = copy.deepcopy(ana)
ana.merge(davi)
davi.merge(only_ana)
print("Ana: ", ana)
print("Davi:", davi)
print("letters stored:", len(ana.nodes) - 1, "| visible:", len(ana.visible()))
```

Davi wrote ` bun` from back to front, always at the same position, and deleted the `m`. The words stayed whole, and the two screens are the same.

```svg alt="Tree in which the full stop has two branches on the same side: one with eggs in a chain to the right, the other with bun in a chain to the left" legenda="Both words are born to the left of the full stop (the dash is the space). Each fills a whole branch, and the walk finishes one branch before entering the other."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M200 46 L84 96 L112 124 L140 152 L168 180 L196 208" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M200 46 L352 96 L322 128 L292 160 L262 192" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><g font-size="18" font-weight="700" text-anchor="middle"><circle cx="200" cy="38" r="17" fill="#222c38" stroke="#e6edf3" stroke-width="2"/><text x="200" y="42" fill="#e6edf3">.</text><g fill="#6aaeff"><circle cx="84" cy="96" r="15"/><circle cx="112" cy="124" r="15"/><circle cx="140" cy="152" r="15"/><circle cx="168" cy="180" r="15"/><circle cx="196" cy="208" r="15"/></g><g fill="#facc15"><circle cx="352" cy="96" r="15"/><circle cx="322" cy="128" r="15"/><circle cx="292" cy="160" r="15"/><circle cx="262" cy="192" r="15"/></g><g fill="#14181d"><text x="84" y="102">_</text><text x="112" y="130">e</text><text x="140" y="158">g</text><text x="168" y="186">g</text><text x="196" y="214">s</text><text x="352" y="102">n</text><text x="322" y="134">u</text><text x="292" y="166">b</text><text x="262" y="198">_</text></g></g><text x="16" y="170" font-size="15" fill="#6aaeff">Ana,</text><text x="16" y="190" font-size="15" fill="#6aaeff">forwards</text><text x="384" y="170" font-size="15" fill="#facc15" text-anchor="end">Davi,</text><text x="384" y="190" font-size="15" fill="#facc15" text-anchor="end">backwards</text><text x="200" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">read: all of Ana's branch, then all of Davi's</text></svg>
```

The paper proves that the algorithm meets the strong list specification [@weidner2023, p. 6]. The argument is short. The total order required is that of the walk over the tree of all the letters. Adding a node doesn't change the relative order of those already there. And the new letter is born, on the screen of whoever is typing, exactly between its two neighbours: as the first stop after the left one, in the first case, or as the last stop before the right one, in the second.

## The text as a function of the history

We still have to open up the third family. Eg-walker starts from an idea that serves all three: separate the **history** from the **algorithm**. The history is a graph in which each change stores the position as it was typed and the names of the changes the author already knew. Merging histories means uniting sets, a trivial CRDT from the previous lesson. The text is the result of replaying the graph with a function that doesn't depend on the order of arrival [@gentle2024, p. 3-4].

The program does the most naive version of that function. To interpret a position, it rebuilds the text the author was seeing, finds out next to which letter she wrote, and hangs the new letter there.

```python rodar
def known(history, names):
    everything = set()
    stack = list(names)
    while stack:
        name = stack.pop()
        if name not in everything:
            everything.add(name)
            stack += history[name][0]
    return everything


def read(history, names):
    """Returns the letters, in order, of a set of changes."""
    children = {}
    for name in sorted(names):
        children.setdefault(neighbour(history, name), []).insert(0, name)

    def walk(name):
        for child in children.get(name, []):
            yield child
            yield from walk(child)

    return list(walk(None))


def neighbour(history, name):
    parents, position, _ = history[name]
    before = read(history, known(history, parents))
    return before[position - 1] if position else None


def text(history):
    return "".join(history[name][2] for name in read(history, set(history)))


base = {"1": ([], 0, "S"), "2": (["1"], 1, "U"), "3": (["2"], 2, "N")}
ana = base | {"4a": (["3"], 0, "*")}
davi = base | {"4d": (["3"], 3, "!"), "5d": (["4d"], 4, "!")}
print("Ana:   ", text(ana))
print("Davi:  ", text(davi))
print("merged:", text(ana | davi), "|", text(davi | ana))
```

The messages carry positions, as in OT. Nobody adjusts position against position. The identities exist only while reading and are thrown away afterwards. The names have to grow with cause (`5d` after `4d`), because the program reads the sibling with the larger name first. This version deals only with insertions and does everything again at each letter, which makes it useless for a large document. The work in the paper lies in avoiding that: walking the graph once, retreating and advancing changes within a single structure, and skipping the stretches in which nobody wrote in parallel, where the original position is already right [@gentle2024, p. 5-8].

## There is a floor for the marks

Keeping deleted letters looks wasteful, and the natural question is whether a better algorithm would avoid it. Attiya and colleagues answer for a broad class. If each copy propagates its changes as soon as it can and applies those it receives as soon as they arrive, then, with three copies or more, there are histories with $D$ deletions in which the metadata grows at least in proportion to $D$, even when the visible text is minute. It holds even for the weak specification, and it holds for the clients of a system with a server [@attiya2016, theorems 4 and 5, corollary 11].

The idea of the proof is the same as for the floor in the previous lesson: hide a sequence of bits in the decisions about insertion and delete everything; if the state were too small, two different secrets would give the same state, and messages still on their way couldn't be put in the right place.

How, then, can there be editors in which nobody carries all the deleted letters in memory? They step outside the hypotheses. A protocol with confirmations discovers that no old message can arrive any more, and discards. Eg-walker keeps the history on disk, compact, and brings it into memory only when something concurrent arrives [@gentle2024, p. 5-8]. The floor still stands; the cost has moved to a cheaper place.

# quebre
## Converging on an unreadable sentence

The tie in the first pass diverged. The next case converges, meets the strong specification and delivers rubbish. Ana and Davi are offline and complete the same list, at the same point. Each letter receives a number between its neighbours, with a little randomness to reduce clashes.

```python rodar
import random


def type_in(word, left, right, draw):
    letters = {}
    for letter in word:
        left += (right - left) * draw.uniform(0.05, 0.3)
        letters[left] = letter
    return letters


base = {place: letter for place, letter in zip((1, 2, 3, 4, 9), "milk.")}
draw = random.Random(4)
ana = base | type_in(" eggs", 4, 9, draw)
davi = base | type_in(" buns", 4, 9, draw)
text = lambda letters: "".join(letters[place] for place in sorted(letters))
print("Ana wrote:   ", text(ana))
print("Davi wrote:  ", text(davi))
print("both screens:", text(ana | davi))
```

The two screens agree, letter by letter, on a text nobody wrote. Kleppmann, Gomes, Mulligan and Beresford documented the anomaly in 2019, with tests on open implementations of two published algorithms, Logoot and LSEQ. The cause is in plain sight: each person spreads their letters over the same interval, unaware of the other [@kleppmann2019inter, p. 3].

The case is a warning about specifications. The algorithms had been studied for years with the question "does it converge?". The question "is the result any good?" wasn't written down anywhere. Weidner and Kleppmann later examined thirteen algorithms that came before theirs, from both families. For only two did they find no example of interleaving, and neither of those had a paper or a proof; all five OTs in the table interleave in some case [@weidner2023, p. 3].

## Not even the correction was correct

The next story is a gift to anyone who reviews papers. The 2019 article proposed a definition of "not interleaving" and a corrected algorithm. Four years later, one of its own authors published that both were wrong: the definition can't be satisfied by any algorithm, and the corrected algorithm doesn't converge [@weidner2023, p. 3-4].

::: teorema Never interleaving anything is impossible
No algorithm guarantees that, for any two groups of letters $X$ and $Y$ inserted in parallel at the same point, the whole of group $X$ lies on one side of the whole of group $Y$ [@weidner2023, p. 3-4].
:::

::: demonstracao
Begin with the empty text. Four people, unseen by one another, insert one letter each. Together, the four letters end up in some order. Call them, in that order, $a$, $b$, $c$ and $d$. Take $X = \{a, c\}$ and $Y = \{b, d\}$. Both groups were inserted in parallel, at the same point. But $a$ is before $b$, and $c$ is after it. Neither side will do. Since some order always exists, the algorithm used doesn't matter.
:::

**The way out was to ask for the maximum possible.** The new definition first protects sequences typed forwards, then those typed backwards, and allows exceptions only when the two protections contradict each other. The FugueMax algorithm meets it; Fugue, which is plainer, differs in rare cases [@weidner2023, p. 6-7]. The current version of that paper dates from 2025, and backward interleaving in libraries used in production is one of the points in its table.

## The letter that separated the others has gone

Back to the weak specification. Davi puts `b` after the `x`, Ana puts `a` before the `x`, and someone deletes the `x`. We use the adjustment function with a server that receives the deletion first. We swap who wrote before and who wrote after.

```python rodar
def adjust(x, y, marks):
    p, q = x[1], y[1]
    if y[0] == "cut":
        return x if marks or p <= q else (x[0], p - 1, x[2])
    return x if p < q or (p == q and x[2] < y[2]) else (x[0], p + 1, x[2])


def server(before, after, marks):
    text = ["(x)"] if marks else []
    cut = ("cut", 0, "")
    second = adjust(("put", 1, after), cut, marks)
    text.insert(second[1], after)
    first = adjust(adjust(("put", 0, before), cut, marks), second, marks)
    text.insert(first[1], before)
    return "".join(letter for letter in text if letter != "(x)")


for marks in (False, True):
    print("with marks:   " if marks else "without marks:", end=" ")
    print("a before and b after ->", server("a", "b", marks), end=" | ")
    print("b before and a after ->", server("b", "a", marks))
```

Without marks, the answer is always `ab`. In the second case, `b` was written before the `x` and appeared after `a`. Every screen agrees, because the server decides. The order people saw has been reversed. The weak specification allows this and the strong one forbids it.

Does it matter? In a sentence, almost never: a deleted letter between two simultaneous insertions is rare, and someone puts it right. In a list of numbered instructions, a reversed step is another matter. Attiya and colleagues add a fact that cools the discussion about cost: accepting the weak version may bring no savings, since the floor on metadata holds for both [@attiya2016, p. 10].

## A paragraph dragged, a bold that grows

**Moving.** None of the operations in this lesson is "move". Editors that implement dragging as delete and insert inherit two defects. If Ana drags a paragraph and Davi corrects a word in it, the correction lands in the deleted paragraph. If both drag it, it appears twice. The previous lesson showed the problem with folders; in lists, the known solution is to store the position as a value belonging to the item, in which the last write wins.

**Formatting.** Ana makes the sentence bold while Davi inserts a word in the middle of it. Is the new word bold? Litt, Lim, Kleppmann and van Hardenberg propose that it is, and propose more: the answer depends on the kind of mark. Text typed at the end of a bold stretch usually inherits the bold. Text typed at the end of a link usually stays outside it. Two comments may overlap; two colours may not [@litt2022, p. 8-12]. To do this, the Peritext algorithm stores formatting outside the text, tied to the identifiers of the first and last letters. Treating formatting as deleting and rewriting the stretch duplicates words.

The authors say clearly that the model is subjective, supported by the behaviour of popular editors, and that it covers only formatting within a paragraph [@litt2022, p. 2-8]. It is a specification of meaning, and specifications of meaning are discussed with people, not with proofs.

**Undoing.** Ana paints it red, Davi paints it green, Ana undoes. What comes back: the colour before anyone's last change, or the one before Ana's last change? Stewen and Kleppmann tested six spreadsheet, presentation and drawing products. Five undo the person's own last action, even if that wipes out the effect of someone else's; one blocks undo when someone has made a later change [@stewen2024, p. 1-2]. History has stopped being a line, and the button with the arrow goes on promising one.

## The number nobody wrote, and what vanished without warning
This case brings the failures of this part together in one afternoon. The city hall, the people and the numbers are fictional.

The call for tenders to repair footbridges said "deadline of 30 days" for delivering the design. Solano, in engineering, selects "30" and types 60. In the same minute, Iracema, in legal, selects "30" and types 90. A little later, she takes the whole of item 8 to the end of the document, by cutting and pasting, while he is there correcting "12 footbridges" to 13.

The program replays the two merges with letters that have names, as in the CRDT family.

```python rodar
def fresh(text, who):
    return [[c, (who, i), True] for i, c in enumerate(text)]


def swap(doc, old, new, who):
    alive = [x for x in doc if x[2]]
    a = "".join(x[0] for x in alive).index(old)
    span = [x[1] for x in alive[a : a + len(old)]]
    return set(span), span[-1], fresh(new, who)


def merge(doc, changes):
    doc = [list(x) for x in doc]
    for deleted, neighbour, letters in changes:
        for x in doc:
            x[2] = x[2] and x[1] not in deleted
        i = [x[1] for x in doc].index(neighbour)
        doc[i + 1 : i + 1] = letters
    return "".join(x[0] for x in doc if x[2])


deadline = fresh("deadline of 30 days", "base")
solano = swap(deadline, "30", "60", "Solano")
iracema = swap(deadline, "30", "90", "Iracema")
print(merge(deadline, [iracema, solano]))

item = fresh("8. Repair 12 footbridges.", "base")
cut = swap(item, "8. Repair 12 footbridges.", "", "I")
correct = swap(item, "12", "13", "S")
print("where item 8 used to be:", merge(item, [cut, correct]))
print("at the end of the document: 14. Repair 12 footbridges.")
```

The deadline became 6090 days. With the other tie-break, it would be 9060. That mistake shouts. The second one whispers: Solano's correction ended up in the place the item had left, as a lone "13" in the middle of the page. The person proofreading thought it was a stray mark and deleted it.

Every screen was the same, and the call went out like that. Seven companies asked about the deadline. Only in the second week did anyone count the footbridges. Publishing it again took 12 working days.

### The document was where the argument lived
In the inquiry, each of them said "I wrote it correctly", and the history confirmed it. It showed more: over the previous three weeks, the deadline had gone from 30 to 60, to 90, to 60 and back to 30. Nobody left a comment.

Solano wanted 60 because the rains start in October, and works that stop halfway leave people crossing the avenue on foot. Iracema wanted 90 because, the year before, a short deadline had been challenged by companies from elsewhere, and everything went back to the start. Those are two real risks, and the wrong number wasn't born in the algorithm. The algorithm only took a photograph of two people who disagreed **without speaking**.

### The etiquette that fades as the deadline nears
Ida Larsen-Ledet and Henrik Korsgaard held 23 interviews with 32 people who write in groups at university. Many avoided touching other people's text: they left a comment, so that the author could decide. One of them said she didn't find it acceptable to delete what someone wrote without explaining why [@larsenledet2019, p. 25]. Close to the deadline, that etiquette loosened [@larsenledet2019, p. 28].

The same study has the other side. One participant asked people to "change it directly", and her colleagues insisted on commenting, which gave her more work [@larsenledet2019, p. 27]. Courtesy costs something too. These are academic texts, with no tender and no public loss, and the page numbers are those of the version the authors left open. A tool that shows everything live doesn't create that etiquette by itself, and the deadline undoes it at the hour when it would be most missed.

### Taking the numbers out of the running text
Locking the document paragraph by paragraph would stop both teams in their busiest week. Requiring suggestions for everything would drown everyone in notices. The agreement was narrower: the nine numbers that bind city hall, such as deadline, quantity and penalty, went into a table at the front, each with **two** sets of initials. The text points to the table. If a number changes, both initials fall, and the call doesn't go out without them. In the last 24 hours, nobody edits, and two people read the table aloud.

Iracema lost the freedom to correct a deadline at eleven at night, and that had saved her before. The ritual adds two days to every call. And one risk remains uncovered: a sentence with no number that vanishes in a cut. For that, what exists is comparing the versions before publishing.

::: exercicio Someone changed your number
For the second time, a colleague from another department has changed a value you had written in a shared document, with no comment. You think yours is right. Write the message, in up to five sentences.
:::
::: solucao
One version: "Hi, Iracema. I saw that the deadline has gone back to 90, and I had put 60. I put 60 because the works need to start before the October rains. What happens on your side if it stays at 60? If we don't find a number that serves us both, I'll take the two reasons to Dalila by Thursday, with your text beside mine, and until then I'll leave the field as 'under discussion'."

**Marking, from 0 to 5.** Describes the fact without attributing intent (1). Gives the reason for the writer's own number (1). Asks about the other side's risk in a way that could change the writer's mind (1). Proposes who decides and when, taking both reasons (1). Stops editing meanwhile, and leaves the doubt in view (1).
:::

**One step up.** A principal reads a document's history the way she reads a program's: a value that changes four times in three weeks is a decision without an owner. Dalila, the director of both departments, had been approached twice, once from each side, and answered "sort it out between you". She thought she was giving autonomy. She let the deadline for public works be decided by whoever saved last.

## The scoreboard of published functions

In 2022, Kevin De Porre used an automatic verifier to check again five published transformation functions [@deporre2022, table 6.2].

| Function | Does the diamond close (TP1)? | Does it work in any order (TP2)? |
|---|---|---|
| Ellis and Gibbs, 1989 | No | No |
| Ressel and others, 1996 | Yes | No |
| Sun and others, 1998 | No | No |
| Suleiman and others, 1997 | No | No |
| Imine and others, 2003 | Yes | No |

Read it with due fairness. The table judges the function in isolation, in any combination. Some of these works were published with a control algorithm that restricts the combinations, and Sun and colleagues protest against judgements that ignore it [@sun2018, p. 14]. Even after that allowance, the lesson remains: the last function in the list was published with a machine-checked proof, and the proof started from a wrong assumption [@gomes2017, p. 22]. A proof guarantees what is written in it.

## Deleting from the screen isn't deleting from the document

A credit proposal circulated with a wrong figure, and someone deleted it. Where did the figure go? It depends on the format. In Gentle and Kleppmann's comparison, Automerge keeps the full history, including the deleted text. Yjs keeps the text that remains and what is needed to merge changes, without the deleted content or the full relation between changes [@gentle2024, p. 13]. An OT server with a revision log keeps everything it has numbered.

Neither choice is right in general, because two legitimate demands pull in opposite directions. Audit wants to know what was written and by whom. Personal data protection wants erased data to stop existing. Treat the question as a requirement: what does the exported file take with it? Who can open the history? What happens to the deleted text after the deadline? A document sent to a client with its history inside is a leak in which no algorithm failed.

## The server that isn't allowed to read

The case of Banco Alameda chose a server that orders and reads. If the content is encrypted end to end, the server can still **order** sealed packets. What it can't do is adjust positions. The screens would have to make every adjustment, each against the ordered log, and whoever opened the document would need to process everything since the last complete text that someone encrypted and published.

This analysis is the lesson's own, and not taken from a study. It shows that "there is a server" bundles three different roles: ordering, storing and transforming. It is worth separating them before deciding, because each new requirement usually knocks out only one.

# agora
## Exercises, from adjusting by hand to proving

::: exercicio Adjusting by hand
The text is `BOAT`. At the same time, Ana deletes the letter at position 0, Bia puts `S` at position 4 and Caio puts `!` at position 4. The server receives Caio, then Ana, then Bia, and on a tie the change already on the server goes first. What is in the server's log, and what is the final text?
:::

::: solucao
Caio arrives first: `put ! at 4`. Text: `BOAT!`.

Ana: `cut 0`, adjusted against the insertion at 4. Position 0 comes before it and doesn't change. Text: `OAT!`.

Bia: `put S at 4`, adjusted against Caio. A tie at 4, the server's goes first, and Bia moves to 5. Then against the deletion at 0: 5 becomes 4. Text: `OAT!S`.

Bia wanted the plural before the exclamation mark. The algorithm has no way of knowing. If Bia had arrived before Caio, the text would be `OATS!`.
:::

::: exercicio The cursor is a position too
Davi's cursor is at position 3 of `PLATE`, between the `A` and the `T`. Write the function that adjusts it when other people's edits arrive. What should happen when someone inserts exactly at the cursor's position?
:::

::: solucao
An insertion before the cursor pushes it; a deletion before the cursor pulls it. On a tie there is a choice: if the cursor stays still, the other person's text appears on its right, and the sentence Davi is typing isn't interrupted. That is the behaviour adopted below.

```python rodar
def move_cursor(cursor, op):
    kind, position = op
    if kind == "put":
        return cursor + 1 if position < cursor else cursor
    return cursor - 1 if position < cursor else cursor


cursor = 3
for op in (("put", 0), ("put", 4), ("cut", 1), ("cut", 5)):
    cursor = move_cursor(cursor, op)
    print(op, "-> cursor at", cursor)
```

The same care applies to selections, comments and search markers. Each has two ends, and each end needs a rule for ties. In a CRDT, you store the neighbouring letter and the side, and no sum is needed.
:::

::: exercicio Close the diamond
Prove TP1 for two insertions, with ties broken by author: $T(x, y)$ keeps the position of $x$ if it is smaller than that of $y$, or if they tie and the author of $x$ comes first; otherwise it adds 1.
:::

::: solucao
Let $x$ be the insertion of the letter $\ell_x$ at position $p$ and $y$ that of $\ell_y$ at position $q$. The authors are different. Suppose $x$ comes first: $p < q$, or $p = q$ and the author of $x$ comes first. The other case is the same with the names swapped. The text is $u\,v\,w$, with $u$ of length $p$ and $v$ of length $q - p$.

*Path 1.* Applying $x$ gives $u\,\ell_x\,v\,w$. Since $y$ doesn't come before $x$, $T(y, x)$ inserts at $q+1$, right after $v$. Result: $u\,\ell_x\,v\,\ell_y\,w$.

*Path 2.* Applying $y$ gives $u\,v\,\ell_y\,w$. $T(x, y)$ keeps $p$. Result: $u\,\ell_x\,v\,\ell_y\,w$.

They are equal, including when $v$ is empty. The proof uses the fact that exactly one of the two "comes first". Without the tie-break, at $p = q$, both would add 1, and the diamond wouldn't close: that is the defect in the first pass.
:::

::: exercicio What a document with history weighs
A report has 60 thousand visible letters. Over its life, 540 thousand were typed and deleted. Compare storing each letter with a 12-byte identifier and storing runs: suppose the letters group into consecutive blocks of 30, on average, and that each block needs 24 bytes of metadata. The figures are invented for the exercise.
:::

::: solucao
There are 600 thousand letters in all. Letter by letter: $600\,000 \times 12 = 7.2$ MB of metadata for 60 kB of visible text, 120 times more.

In blocks: $600\,000 / 30 = 20\,000$ blocks, times 24, gives 480 kB, or 8 times the visible text.

The same information in a fifteenth of the space, because people type in sequence and consecutive identifiers can be described by the first one and the count. The gain depends on habit: a document filled in by a program that inserts letters at random positions would lose it all. Attiya and colleagues' floor isn't contradicted, because it speaks of the worst case, and human text is far from it [@attiya2016].
:::

::: exercicio Why typing backwards deceives RGA
In RGA, each letter is a child of the letter on its left, and siblings are read from the newest to the oldest [@attiya2016, p. 4-5]. Show that two words typed forwards at the same point don't interleave, and give an example of interleaving when they are typed back to front.
:::

::: solucao
*Forwards.* The first letter of each word is a child of the same letter $e$. The second is a child of the first, the third of the second, and so on. Each word is a whole branch of the tree. The walk finishes one branch before beginning the other.

*Backwards.* Now every letter is inserted right after $e$, and all are children of $e$. Ana types `n`, then `o`, with timestamps 1 and 2, to write `on`. Davi types `p`, then `u`, with the same timestamps 1 and 2, to write `up`. Reading the siblings from the largest timestamp to the smallest, the two with timestamp 2 come first, then the two with timestamp 1: `o`, `u`, `n`, `p` or `u`, `o`, `p`, `n`, depending on the tie-break. The words interleave. Fugue avoids this by hanging the second letter to the left of the first, which recreates one branch per person.
:::

::: exercicio Whole words in Fugue (qualifying exam level)
Two people start from the same text, without communicating. Each types a word forwards, at the same point, between the neighbouring letters $e$ and $d$. Prove that, in Fugue, the two words appear whole, one after the other.
:::

::: solucao
Let $a_1 \dots a_m$ and $b_1 \dots b_n$ be the words.

*Where the first letters are born.* The two people have the same tree and apply the same rule. If $e$ has no right children, $a_1$ and $b_1$ are both right children of $e$. If it has, both are left children of $d$, the next letter in the walk, counting deleted ones. In both cases they are siblings, on the same side of the same parent.

*Where the others are born.* On the first person's screen, $a_1$ has only now been born and has no children. So $a_2$ is a right child of $a_1$. By induction, $a_{k+1}$ is a right child of $a_k$. The same goes for the $b$s. Thus the word $a$ lies entirely in the branch of $a_1$, which contains nothing else, and the word $b$ in the branch of $b_1$.

*Reading.* The walk visits siblings on the same side one at a time and moves to the next only after finishing the whole branch. If the identifier of $a_1$ comes first, it reads $a_1$, then the branch on its right, which is $a_2 \dots a_m$, and only then $b_1 \dots b_n$. Other siblings already present on the same side may fall before, after or between the two branches, but never inside one of them.

*Where the proof uses the hypotheses.* "Without communicating" guarantees that nobody hung anything on the other's branch. "Forwards" guarantees the chain of right children. For words typed backwards, the chain is of left children, and the argument is symmetrical.
:::

## A research plan that fits in two months

**Question.** When two people revise the same paragraph unseen by each other, what fraction of automatic merges produces a sentence that a reader accepts without correction?

**Why it matters.** We know how to measure whether the text converged and whether the words stayed whole. What we lack is a measure of whether the result will do. Nguyen and Ignat counted when edits come close in time and position, and recommend warnings in those cases [@nguyen2020, p. 15].

**Method.** Choose 20 paragraphs in the public domain. Ask 20 people to revise 4 paragraphs each, with an instruction ("shorter", "more formal"). Merge pairs of revisions of the same paragraph with an existing library. Ask other people, who don't know the origin, to classify the sentences: accepted, accepted with a correction, meaningless.

**Analysis.** Report the agreement between classifiers before reporting the average. Compare with the original revisions, unmerged, to know how many sentences were already poor.

**Threats to validity.** Revising to order isn't revising your own text. Twenty people don't represent a language. The chosen library may have an unusual policy.

**What would change the conclusion.** If the type of instruction explains more than the distance between edits, the problem is one of agreement between people, and no merging algorithm solves it.

# lembrar
## A table for deciding, row by row

| Question | OT with a server | Sequence CRDT | Hybrid |
|---|---|---|---|
| Editing for hours offline | Possible, with costly merging | Good | Good |
| Working without an ordering server | Requires TP2 or a special control | Yes | Yes |
| Memory with the document open | Low | Higher, and depends heavily on the library | Low, with a peak when merging |
| Server without access to the content | Loses transformation on the server | Yes | Yes |
| Official order for audit | Comes free | Has to be added | Has to be added |
| Words whole in parallel | Depends on the function | Depends on the algorithm | Follows the internal CRDT |
| Maturity in products | More than a decade at large scale | Libraries in use | Recent |

The rows summarise sources already cited [@gentle2024; @sun2018; @weidner2023]; the last one and the audit row are this lesson's own assessment, as of the date it was written. Banco Alameda's decision rests on rows 1 and 5: everyone connected, an official order required. If row 1 turns, the choice turns with it.

## The third answer: perhaps it isn't a text editor

In 2019, Figma explained why it used neither of the two families in its pure state. Its document is a tree of objects with properties. The server keeps the last value received for each property, and two people who edit the same text at the same time end up with the version of one of them. The team considered OT too complex for the case, took inspiration from CRDTs and removed what was needed only without a server. The loop between folders from the previous lesson reappears there, and it is the server that refuses it [@figma2019].

It is a description by the company itself, with no measured comparison. It is valuable as an example of method: they first asked what people edit at the same time. A form, a task board or a drawing rarely needs to merge letters. It needs to merge fields.

And there is a fourth answer, an older one. Jon Preston, in his 2007 thesis, proposed dynamic locks at several levels of the document, combined with transformation inside each section, to reduce communication and computation [@preston2007, p. 3-4 of the file]. The option "lock the paragraph", turned down in the bank's case, isn't naive. It trades waiting for clarity, and in legal texts the trade may be worthwhile.

## A one-day trial before choosing the library

Published measurements use the authors' documents. The decision uses yours. A small trial answers almost everything:

1. Take a real, large document from your own case, or generate one with the same size and the same amount of rewriting.
2. Open it and measure time and memory, on the weakest device people use.
3. Separate two copies, edit both for the equivalent of a day's work and merge. Measure again.
4. Make both copies insert a sentence at the same point, one typing forwards and the other pasting lines at the top. Read the result.
5. Undo in one copy something the other has already altered. Show the screen to the people who will use it and ask what they expected.
6. Kill the process in the middle of a synchronisation and open it again.

Steps 1 to 3 are usually done. Steps 4 to 6 are the ones that change decisions.

## The interview answer, with the reasoning

"OT or CRDT?" calls for four questions in return. How long are people apart? Who may read the content? What do they edit at the same time: letters, fields or objects? And who will maintain the code five years from now? After those, the choice is usually one of library, and the criterion becomes concrete: open a large document from your own case, measure memory and time, and test a merge after a day apart.

One sign of experience is talking about what the library doesn't solve: cursors, undo, comments, permissions, and what people see when they come back.

## Open problems, and how to begin investigating them

::: aberto A transformation without a central order that people can check
In 2024 Takeichi proposed an OT-based replication without coordination, arguing that CRDTs such as the two-phase set behave in counterintuitive ways [@takeichi2024, p. 1]. *Question:* does the proposal satisfy TP1 and TP2 for sequences, or avoid needing them? *Method:* write the functions in a verifier like the one used by De Porre and, before that, in this lesson's program of trios. *Threat:* verifying a simplification. *Would change the conclusion:* a counterexample with three operations, or an automatic proof that covers deletion.
:::

::: aberto The space between the floor and the ceiling
The floor on metadata is proportional to the number of deletions, $D$. The protocol examined spends on the order of $D \log k$, with $k$ operations. The authors leave open closing that gap and studying systems with a server more closely [@attiya2016, p. 10]. *Method:* build worse histories or more compact structures. *Threat:* a structure that is compact only for human texts doesn't close the theoretical question, although it may close the practical one. *Would change the conclusion:* any algorithm in the class with a cost proportional to $D$.
:::

::: aberto Structured text
Peritext covers marks within a paragraph and leaves headings, lists and tables for later [@litt2022, p. 2]. *Question:* what should happen when one person splits a list item and another changes its level? *Method:* repeat the authors' procedure, with small scenarios judged by people, and only then the algorithm. *Data:* the behaviour of popular editors and the preference of the people who use them. *Threat:* copying the habits of products and calling them intention. *Would change the conclusion:* scenarios in which people split down the middle, a sign that the system should ask.
:::

::: aberto Undoing without surprises
Stewen and Kleppmann's principles hold for a single value [@stewen2024, p. 1-2]. *Question:* what does a person expect when undoing a word that someone else has already edited from within? *Method:* the same as before, with a prediction ahead of the result. *Threat:* answering out of habit with a single product. *Would change the conclusion:* a plain rule that matches most people's prediction in cases they haven't seen.
:::

::: aberto Warning at the right moment
Close conflicts are rare and nearly always real [@nguyen2020]. Delay harms people's awareness of what the others are doing [@ignat2015]. *Question:* does a discreet warning, when someone comes within a few words, reduce rework without disturbing the writing? *Method:* compare versions with and without the warning in the same group, in alternating order. *Data:* passages rewritten in the following half hour and the opinion of the writers. *Threat:* novelty, which makes any warning work for a week. *Would change the conclusion:* no gain after the first month.
:::

**The sentence to take away is short:** a number says where the letter was, a name says which letter it was, and only a conversation between people says what the text meant to say.
