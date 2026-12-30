# ideia
## A read model is a calculation, a result and a position
The table behind the screen has three parts, and teams usually name only one. Naming all three tells the defects apart.

::: definicao Read model
Let $h_n$ be the history with the first $n$ records of the source, and $Q$ a function that takes a history to a table. A read model is a triple $(Q, M, p)$: the **calculation** $Q$, the stored **result** $M$ and the **position** $p$, with $p \le n$.

The model is **faithful** when $M = Q(h_p)$. Its **lag** in records is $n - p$. Its lag in time is the age of the oldest record still waiting to be applied.
:::

The lesson's board showed 1 for class 7A with $p = 2$ and $n = 3$. It was faithful and behind. The board with the fault showed 3 at position 2: it was unfaithful, with zero lag. These are different illnesses. The first goes away by itself when the projection works. The second never goes away, and no lag alarm notices it.

## Forty years of the same problem
Databases call the table a materialised view. Gupta and Mumick, in a 1995 survey, compare it to a cache: a copy with fast access that gets dirty when the base changes. They call working out only the change to the view incremental maintenance, and warn that it rests on a heuristic, that of inertia, by which little changes at a time. When a lot changes, rebuilding may be cheaper [@gupta1999, p. 3 of the 1995 version].

CQRS reached the same table by another road. Young started from the code: building the screen from the objects that protect the rules forces you to load too much, and a thin read layer, connected straight to the database, solves that. Only then does he propose two data models, synchronised by events [@young2010, p. 20-24]. In event sourcing, the function that builds the table is called a projection, and the table can be rebuilt from the events at any time [@overeem2021, p. 9].

The three traditions divide the work differently:

| | Who writes $Q$ | Who works out the change | Who stores $p$ |
|---|---|---|---|
| View maintained by the database | The team, in SQL | The database | The database |
| Projection | The team, in code | The team | The team |
| Application cache | The team, in code | Nobody: delete and recalculate | Nobody |

The third row explains why a cache is hard work. Without a position, the question "up to where is this copy right?" doesn't exist. Gjengset describes the price in his thesis: the application takes on the logic of invalidating, of stopping everyone from querying the database at once when an answer is missing, and of handling simultaneous access [@gjengset2021, p. 17-18]. He quotes a 2016 survey in which cache code takes up 0.3% to 3% of the lines and accounts for 1% to 5% of the recorded issues [@gjengset2021, p. 87]. The pattern with expiry and invalidation is in [aula:cache].

## An index is a read model too
An index is a copy of part of the table, in another order, maintained to answer faster. It fits the definition, with an enormous advantage: the database updates it in the same transaction, so $p = n$ always. That is why the lesson tells you to try the index first. You gain a faster read without gaining a lag.

The index stops helping when the answer requires you to **join or add up** many rows. It finds the class's 300 attendances quickly, and they still have to be counted. A summary table, updated in the same transaction as the write, is the next step up: it has no lag either, and charges its price on every write. Only the third step, a model updated afterwards, brings $p < n$. Climb one step at a time.

Kleppmann puts these devices on a single line. An index, a view and a cache move the boundary between the work done when the data arrives and the work done when someone asks [@kleppmann2017, p. 510-511]. The boundary has no right place. It depends on how often each side happens, and that is the sum that follows.

## When the model pays for itself
You can estimate this before building. Each opening of the screen saves the difference between reading from the source, $c_f$, and reading from the model, $c_m$. Each new record costs $a$ to apply. With $q$ openings and $w$ records in the same period, the database works less when
$$ q\,(c_f - c_m) > w\,a $$

Take the lesson's school, with invented figures: 40 ms to count at the source, 1 ms to read the board, 1 ms to apply each attendance and 12 thousand attendances in the morning. Maintaining the board costs 12 seconds of database time. With 9 thousand openings, the saving is 351 seconds. With 200 openings, it is 7.8 seconds, and the model uses more than it saves.

The sum forgets two things that don't show in the database. One is a human cost: code, alarm and rehearsal exist even if nobody opens the screen. The other is a benefit it can't see either, taking the heavy read away from the time when people are writing. Use the inequality to rule out the bad cases, not to approve the good ones.

The sum treated the whole board as a single decision. It can be redone **per key**. Some classes are opened all day, and others once a month. Silberstein and co-authors studied the extreme case, that of screens where each person follows several sources, and proved that the choice can be made pair by pair.

::: teorema Deciding per pair is deciding well
For each pair of source $j$ and reader $i$, choose between **pushing**, at cost $H$ per new event, and **pulling**, at cost $L$ per read. If the costs add up and the choice of one pair doesn't restrict that of another, the lowest total cost is obtained by choosing, for each pair, the cheaper option. With $\varphi_i$ reads and $\varphi_j$ events per hour, push when $\varphi_i / \varphi_j \ge H / L$.
:::

::: demonstracao
The total cost is the sum of the costs of the pairs. For each pair, pushing costs $H\varphi_j$ per hour and pulling costs $L\varphi_i$. The lower is pushing exactly when $H\varphi_j \le L\varphi_i$, which is the condition given. Take any choice with a pair on the dearer option. Switching that pair lowers its cost and changes no other, by hypothesis. So only the choice in which every pair is on its cheaper option can't be improved.
:::

The result comes from [@silberstein2010, lemma 1 and theorem 1], here in a simplified version. The program compares the local rule with an attempt at every combination:

```python rodar
from itertools import product

PUSH, PULL = 1, 2
pairs = [
    ("Ana", "notices", 30, 2),
    ("Ana", "sensors", 30, 900),
    ("Bia", "notices", 1, 2),
    ("Bia", "sensors", 1, 900),
]


def cost(choices):
    return sum(
        events * PUSH if c == "push" else reads * PULL
        for c, (_, _, reads, events) in zip(choices, pairs)
    )


local = ["push" if r / e >= PUSH / PULL else "pull" for _, _, r, e in pairs]
best = min(product(["push", "pull"], repeat=4), key=cost)
for (who, source, *_), choice in zip(pairs, local):
    print(f"{who} and {source}: {choice}")
print("Local rule:", cost(local), "| best of 16:", cost(best))
print("Push only:", cost(["push"] * 4), "| pull only:", cost(["pull"] * 4))
```

The same source is treated differently depending on who reads it. The notices are worth pushing to Ana, and for Bia, who opens the screen once an hour, the two options tie. In the paper's experiments, the mixture lowered the load compared with the two pure strategies, by 14% to 30% depending on how concentrated the accesses were [@silberstein2010, p. 10]. The limit of the theorem is in the hypothesis: when one model feeds another, the choices are no longer independent, and the authors warn that the proof stops holding [@silberstein2010, p. 7].

# imagine
## What the coach station board doesn't show
The analogy gets the main point right: the board is a copy made for one question. It misleads by suggesting that every notice replaces a whole line. Replacing the line "bay 4" with "bay 7" can be repeated without harm. Adding one attendance can't. Most projection defects come from treating an addition as if it were a replacement.

The board also has a polite way of failing, the blank screen, which everyone sees. A stopped projection carries on showing handsome numbers. Picture a board frozen at 9 o'clock, lit up, in a station with no clock. That is the case the time on the screen prevents.

# preveja
## Behind, out of order and impossible are different things
People who predict the lesson's board usually think of a single error: "it's old". It is worth separating three guarantees, which the data warehouse literature ranks from weakest to strongest. Agner describes them like this in her master's dissertation at UFPR, in Brazil [@agner2000, p. 11 of the text]:

- **Convergence.** When the source stops changing, the view ends up agreeing with it.
- **Strong consistency.** In addition, every state shown matches a state the source had, and in the same order.
- **Complete consistency.** In addition, every state of the source appears in the view.

In our definition, strong consistency is being faithful all the time, with a $p$ that only grows. Convergence promises much less. It allows the screen, along the way, to show numbers that **never existed**. In the example, a pupil moves from class 7A to 7B, and two workers update the board, one for each class.

```python rodar
from itertools import permutations

move = [("7A", -1), ("7B", +1)]
for order in permutations(move):
    board = {"7A": 15, "7B": 15}
    seen = [sum(board.values())]
    for class_name, delta in order:
        board[class_name] += delta
        seen.append(sum(board.values()))
    print("first", order[0][0], "-> school total:", seen)
```

The school always had 30 pupils, and the screen showed 29 or 31 for an instant. Both routes converge. Neither is faithful in the middle. Gjengset documents the same kind of effect in a research system with several parallel paths: a read may see some of the effects of a change and not the rest [@gjengset2021, p. 34-36].

This matters little for a counter of likes and a great deal for closing the till. The design question is: **may the screen show a total that never happened, or only a total that has already passed?** If the answer is the second, the two halves of the change have to enter the read model in the same transaction.

# rodar
## Applying only the change gives the same as counting everything
Why can the projection add 1 instead of counting again? The answer has a general form. Represent a table by weights: each row has a number, 1 if it is present, and a change may have negative weights, to remove. With that, inserting and removing become the same operation, addition. Budiu and co-authors build a whole theory on this idea, in which maintaining a view means computing $Q^{\Delta} = D \circ Q \circ I$: accumulate the changes, apply the query and take the difference [@budiu2023, p. 1602-1604].

::: teorema Calculations that add up are maintained without rereading the base
Let $Q$ be a function between weighted tables such that $Q(a + b) = Q(a) + Q(b)$. If $M = Q(T)$ and the change $\delta$ arrives, then $M + Q(\delta) = Q(T + \delta)$.
:::

::: demonstracao
It is the property applied with $a = T$ and $b = \delta$: $Q(T + \delta) = Q(T) + Q(\delta) = M + Q(\delta)$. The calculation uses $M$ and $\delta$, and $T$ doesn't appear.
:::

The short statement hides a design criterion. Counting per class adds up. Summing amounts per month adds up. So does filtering rows. An average doesn't, and the solution is to store two calculations that do, the total and the count, and divide when displaying. The **maximum** is the case that catches teams out:

```python rodar
from collections import Counter

arrivals = [("Ana", 3), ("Bruno", 12), ("Caio", 7)]
total = sum(m for _, m in arrivals)
largest = max(m for _, m in arrivals)
weights = Counter(m for _, m in arrivals)

name, minutes = arrivals.pop(1)
total -= minutes
weights[minutes] -= 1
print(f"{name}'s record cancelled")
print("total maintained:", total, "| rebuilt:", sum(m for _, m in arrivals))
print("largest maintained:", largest, "| rebuilt:", max(m for _, m in arrivals))
print("largest from weights:", max(m for m, weight in weights.items() if weight > 0))
```

The total corrected itself. The longest delay stayed at 12 minutes, from a record that no longer exists, and nothing in the screen's table lets you find out that the new longest is 7. Gupta and Mumick show the same impossibility in a view of expensive parts: with the view alone, no algorithm handles the removal, and the way out they describe is to store how many derivations support each row [@gupta1999, p. 5 and 7-8 of the 1995 version]. That is what the weights do in the program. The price is extra state, which the screen doesn't show and which someone has to maintain.

## What each kind of calculation costs
The DBSP paper gives the cost of maintaining each operation, per change received. Below, $\Delta$ is the size of the change and $B$ that of the base [@budiu2023, p. 1607].

| Operation | Work per change | State it has to store |
|---|---|---|
| Filter, project, sum | Proportional to $\Delta$ | None, beyond the result |
| Remove duplicates | Proportional to $\Delta$ | The whole input, with counts |
| Join two tables | Up to $B \times \Delta$ | Both inputs in full |

The maximum stays out of the table because it doesn't add up. By brute force, it costs a reread of everything at each change. With a well-kept tree of values, it costs on average something proportional to the logarithm of the base [@budiu2023, p. 1610].

The right-hand column is more surprising than the middle one. A view that joins attendances and pupils needs both tables within reach, even if the screen shows ten rows. That is the state that fills the memory of a stream processor, the subject of [aula:estadofluxo].

The same paper gives a composition rule that justifies writing projections in stages: the incremental version of a query made of parts is the composition of the incremental versions of the parts. And it gives an operational warning: the incremental plan has state, and changing it means rebuilding that state, for example by delivering the current base as a single enormous change [@budiu2023, p. 1604 and 1607]. That is the rebuild, under another name.

## Storing the change of the change as well
A school wants the total value of its supply orders: quantity times price, added over every item. Two tables change. When a price changes, the change in the total is the price difference times the quantity ordered of that item. Working out that quantity means sweeping the orders. The way out is to **maintain** the quantity per item too.

```python rodar
orders = [("pencil", 200), ("notebook", 50), ("pencil", 100)]
prices = {"pencil": 2, "notebook": 15}

total = sum(q * prices[item] for item, q in orders)
quantity = {}
for item, q in orders:
    quantity[item] = quantity.get(item, 0) + q


def new_order(item, q):
    global total
    orders.append((item, q))
    total += q * prices[item]
    quantity[item] = quantity.get(item, 0) + q


def new_price(item, price):
    global total
    total += quantity[item] * (price - prices[item])
    prices[item] = price


new_order("notebook", 10)
new_price("pencil", 3)
print("Maintained:", total, "| rebuilt:", sum(q * prices[i] for i, q in orders))
```

Neither function goes through the orders. Ahmad and co-authors generalised the trick in DBToaster: the change of a query is a query too, which can be stored and maintained, and so on. The process ends, because each step lowers the degree of the query by one, like the derivative of a polynomial, until what remains doesn't depend on the database [@ahmad2012, p. 969 and theorem 1]. A join of two tables has degree 2: the first change depends on one table, and the second on none.

The price is the auxiliary views. The authors themselves show cases in which storing everything is too much, and propose choosing by cost what to materialise and what to recalculate [@ahmad2012, p. 969]. For anyone writing by hand, the useful question is: **which intermediate sum turns this sweep into a lookup by key?**

## When the view depends on itself
"Who reports, directly or indirectly, to the board of directors?" is a recursive view: the answer for one person depends on the answer for another. Here the counting of derivations, which saved the maximum, fails.

```python rodar
links = {("directors", "north"), ("north", "classes"), ("classes", "north")}


def reached(links):
    seen, queue = set(), ["directors"]
    while queue:
        source = queue.pop()
        for a, b in sorted(links):
            if a == source and b not in seen:
                seen.add(b)
                queue.append(b)
    return seen


view = reached(links)
support = {b: sum(1 for a, x in links if x == b and (a == "directors" or a in view)) for b in view}
print("Support before:", dict(sorted(support.items())))
links.remove(("directors", "north"))
support["north"] -= 1
print("By counting:", sorted(b for b, n in support.items() if n > 0))
print("Rebuilt:", sorted(reached(links)))
```

North and classes support each other and keep a positive count, although nothing links them to the directors any more. Hu, Motik and Horrocks record this limitation: counting doesn't handle recursive rules. The DRed algorithm does, in two stages: it deletes everything that **might** depend on what has gone and then looks for another proof for each deleted item. That second search may cost more than calculating everything from scratch, and they propose combining the two ideas [@hu2018, p. 1, 3 and 4].

In the practice of projections, hierarchies and inherited permissions are the common cases. Prefer rebuilding the affected part, for example the tree of the unit that changed, to maintaining counts that a cycle can fool.

## A join needs the right past
Suppose the screen lists each enrolment with the time of the activity. The result depends on two tables. If both change, the change in the result has three parts, where $\bowtie$ is the join [@budiu2023, p. 1604]:
$$ \Delta(A \bowtie B) = \Delta A \bowtie B + A \bowtie \Delta B + \Delta A \bowtie \Delta B $$

The third term tends to be forgotten. Kleppmann compares the join to the product rule for derivatives and writes only the first two [@kleppmann2017, p. 475]. The comparison holds when the changes come in **one at a time**: join $\Delta A$ to the old $B$, then $\Delta B$ to the $A$ already updated. The third term appears inside the second, because $(A + \Delta A) \bowtie \Delta B = A \bowtie \Delta B + \Delta A \bowtie \Delta B$. In a batch, with both old states, it has to be added separately. A new enrolment in a new activity, in the same batch, is the row that vanishes.

The $A$ and the $B$ in the formula are the states **before** the change. A classic defect lives here. A projection receives the enrolment event and queries the source for the time. The source is already ahead of the projection.

```python rodar
events = [("enrolment", "Davi", "choir"), ("timetable", "choir", "Tuesday")]


def join(enrolments, timetable):
    return [(who, a, day) for who, a in enrolments for b, day in timetable if a == b]


def project(query_the_source):
    source = {
        "enrolment": [e[1:] for e in events if e[0] == "enrolment"],
        "timetable": [e[1:] for e in events if e[0] == "timetable"],
    }
    own = {"enrolment": [], "timetable": []}
    screen = []
    for kind, *row in events:
        side = source if query_the_source else own
        if kind == "enrolment":
            screen += join([tuple(row)], side["timetable"])
        else:
            screen += join(side["enrolment"], [tuple(row)])
        own[kind].append(tuple(row))
    return screen


print("Querying the source:", project(True))
print("With its own state:", project(False))
```

Davi appears twice. The first event found a time that, for the projection, hadn't happened yet, and the second found the enrolment again. Agner's dissertation shows another version of the same defect, in which a removal arrives while the query is on its way, and the view ends with a row the source no longer has. She goes through the families of algorithms created to compensate for this and proposes one more [@agner2000, p. 3-7 of the text].

For anyone writing projections, the rule that avoids the defect is short: **a projection reads only its own state and the current event**. If it needs the timetable, it keeps its own copy of the timetable, fed by the same stream, in the same order.

## The lag after a stoppage lasts longer than the stoppage
The projection was down for ten minutes. How long before the screen is back to normal? Intuition answers "ten minutes". Call $\lambda$ the records arriving per second and $\mu$ those the projection can apply. A stoppage of duration $D$ piles up $\lambda D$ records. On the way back, the queue shrinks by $\mu - \lambda$ per second, because new ones keep arriving:
$$ T = \frac{\lambda D}{\mu - \lambda} $$

```python rodar
def simulate(arrive, apply, stoppage):
    queue = arrive * stoppage
    peak, seconds = queue, 0
    while queue > 0:
        queue += arrive - apply
        seconds += 1
    return peak, seconds / 60


for apply in [220, 250, 400, 1000]:
    peak, minutes = simulate(200, apply, 600)
    print(f"applies {apply:>4}/s: peak {peak}, recovers in {minutes:.1f} min")
```

```svg alt="Chart of the queue over one hour. The queue is at zero until minute 10, rises in a straight line to 120 thousand at minute 20, during the stoppage, and falls slowly to zero at minute 60." legenda="The climb is the stoppage, 10 minutes long. The descent is the recovery, 40 minutes long, when the projection applies 250 records per second and 200 arrive. The gap between the two numbers decides how steep the descent is."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="105" y="40" width="55" height="190" fill="#3a1d24"/><path d="M50 30V230H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 230H105L160 80L380 230" fill="none" stroke="#facc15" stroke-width="3.5"/><text x="132" y="58" font-size="15" fill="#fb8b8b" text-anchor="middle">down</text><circle cx="160" cy="80" r="6" fill="#facc15"/><text x="172" y="78" font-size="16" fill="#e6edf3">120 thousand queued</text><text x="338" y="134" font-size="15" fill="#34d399" text-anchor="middle">recovery</text><text x="105" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="160" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="378" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="219" y="272" font-size="16" fill="#e6edf3" text-anchor="middle">minutes</text></svg>
```

With 10% to spare, a ten-minute stoppage costs an hour and forty. The figures are invented, and the shape of the sum isn't. It assumes constant rates, and in a morning peak the recovery is even worse. Two decisions follow. Size the projection for the **recovery** you accept, not for average arrivals. And write in the operations runbook how long the screen will be behind, so that nobody restarts yet again a projection that was recovering.

The same sum gives the time of a rebuild. Redoing 50 million records at 20 thousand per second, with 200 arriving, takes $50\,000\,000 / 19\,800$, about 2,525 seconds or 42 minutes.

## The projection came back at 10.25, and the screen only at 12.30
The recovery the formula works out is not an abstract number. All that time, the screen is lit, handsome and old, and somebody is reading it aloud to a customer. The cooking gas supplier, the people and the numbers here are fictional.

It is Saturday. Delivery changes arrive at 30 a minute: left, delivered, cancelled, changed route. The projection that feeds the call centre screen applies 36. It stops at 10.00.

| Time | The projection | Age of the screen | Who knows |
|---|---|---|---|
| 10.00 | stops | 0 | nobody |
| 10.25 | comes back, with 750 changes in the queue | 25 min | Tércio, who looks after it, closes the incident as "resolved" |
| 11.15 | still has 450 to go | 15 min | Marilda, on the phone, has her doubts |
| 12.30 | catches up with the source | 0 | nobody |

In those two and a half hours, four agents took 220 calls. Marilda said "it is on its way" to a man who had cancelled at 10.40. She said "it has not left yet" to a woman with the gas bottle in her kitchen. Both sentences were on the screen. On Monday her rating fell, with the comment "badly informed", and Gilda, the manager, booked her on a refresher course.

### Three people who are right by their own clocks
**Tércio** measures the projection, and it really did come back at 10.25. His target is downtime: that was 25 minutes. The queue left behind appears on no dashboard he has to look at.

**Gilda** answers for the ratings and for the length of the calls. She saw four bad ratings on one day and assumed the nearest cause.

**Marilda** noticed at 10.50 that something did not add up. She said nothing, because the system notice read "back to normal", and anyone who tells a customer "my screen may be wrong" hears that they should know their own job.

Madeleine Elish gave a name to the place where Marilda ended up. In a car, the crumple zone absorbs the crash to protect the driver. In the accidents with automated systems that she analysed, the nearest person, with little control, absorbs the blame and protects the image of the **system** [@elish2019, p. 40 and 41]. She also says when this does not happen: in one case where the investigations came before the news, responsibility landed on the manufacturer [@elish2019, p. 50 and 51]. Those are serious accidents, in aviation and energy, read through documents and the press. Taking the idea to a gas supplier's call centre is our inference. We draw one question from it: who finds out first, and with what proof in hand?

### What to change, and who pays for each change
Tércio redoes this section's sum with Gilda beside him. To recover from 25 stopped minutes in another 25, the projection would have to apply 60 a minute, and not 36. That costs a bigger machine every day, because of a few Saturdays. The alternatives:

1. **Blank the screen** when its age passes 10 minutes. Nobody repeats old information, and nobody answers anything.
2. **Show the age above the data** and, past 10 minutes, unlock a button that queries the source for **that** delivery. Each call gets about 40 seconds longer. On a Saturday like this one, that is almost two and a half more hours of talking, shared by four people.
3. **Buy the headroom**, and go on telling nobody at the next fault of another kind.

They chose the second. The button has a usage limit, so that the old screen does not bring down the source, which is the reason the screen exists. The cost falls on the number Gilda answers for, so she set a condition: a call handled with a late screen counts neither towards average length nor towards the agent's rating.

The word "resolved" changed too. An incident now closes only when the age drops below 2 minutes, and the call centre is the one to confirm it. Tércio lost a handsome statistic. The same Saturday, measured this way, goes from 25 to 140 minutes.

::: exercicio Speak for a screen you do not trust
The screen you read from is 15 minutes behind, and a customer asks whether the order has left. Write what you say to them, in up to three sentences, and the notice you would have liked from the technical team at 10.25, in up to three sentences.
:::
::: solucao
To the customer: "The last record I can see is from 11 o'clock, and it says the order has not left yet. That may have changed, so I am going to check with deliveries directly; it takes less than a minute. If we get cut off, I will ring you back on this number."

From the technical team: "The screen started moving again at 10.25, but it is showing what was true at 10.00. It should be up to date at about 12.30; until then, use the query button before confirming a delivery or a cancellation. I will write again at 11.30, with the age of the screen."

**Marking, from 0 to 5.** Gives the time of the data, without blaming "the system" or feigning certainty (2). Offers a next step with a time attached (1). The notice separates "working again" from "up to date" (1) and says how long the caution lasts and what to do meanwhile (1).
:::

**One step up.** In the design of every read model, a principal adds a line that is almost always missing: **who talks to customers using this screen, and what can that person do when it falls behind**. A director notices that she bought the projection to relieve the database and never asked the call centre how much delay fits in a phone call. The saving appeared in the technology report. The cost went to Marilda's rating, where nobody recognised it as a cost of architecture.

## When rebuilding everything is cheaper
Applying changes costs more per row than sweeping in bulk, because each one looks for its place. If updating a row costs $a$ and rebuilding costs $b$ per row of the base, with $n$ rows in the base and $d$ changes, the incremental route wins when $a\,d < b\,n$, that is:
$$ \frac{d}{n} < \frac{b}{a} $$

If the individual update is twenty times dearer, an invented figure, the turning point comes at 5% of rows changed. The paper on Enzyme, the Databricks engine for refreshing views, shows the effect on a standard benchmark. Six of the eight tables gained from incremental maintenance. The one that did worse had a column with each customer's most recent date, and more than 95% of the rows changed in every batch [@yadav2026, p. 11]. The system's cost model picked the better route in 7 of the 8. This is the vendor's own report, and the figures serve as an illustration, not as a comparison between products.

The design lesson is in that column. **A column that changes in every row destroys the gain of incremental maintenance.** A per-row "updated at" is the common example. Store the time in one place, for the whole table.

There is a middle way. Winter and co-authors split the work: part of the calculation is done at each write, and the rest when someone queries. They report up to an order of magnitude more writes per second than the maintenance techniques they compared it with [@winter2020, p. 2620]. The idea also suits anyone writing by hand: sum per minute on writing, and let the screen add up the sixty minutes.

## The age of a screen rebuilt every hour
The option turned down in the lesson, rebuilding from time to time, deserves a fair sum. Suppose the table is rebuilt every $T$ minutes and each job takes $b$ minutes, reading the source at the instant it starts. When the result appears, it is already $b$ old. It stays on the screen until the next one appears, at age $T + b$. The average age is
$$ \frac{b + (T + b)}{2} = \frac{T}{2} + b $$

Every hour, with a 10-minute job, the screen is on average 40 minutes old, and gets to 70. Anyone who reads "updated hourly" imagines 60 at most. The length of the job goes whole into the age, so speeding up the job is worth more than it seems.

The sum also shows when a continuous projection is too much. If the decision made on the screen tolerates two hours, a scheduled job keeps the promise with room to spare and needs no position, no repeats and no queue alarm.

## Batches: a little lag buys a lot of throughput
Committing a transaction is expensive compared with adding 1. If the commit takes $c$ seconds and each record takes $a$, a batch of $k$ records applies $k / (c + a\,k)$ per second.

```python rodar
commit, each_one = 0.020, 0.001
for batch in [1, 5, 20, 100]:
    duration = commit + each_one * batch
    print(
        f"batch of {batch:>3}: {batch / duration:>4.0f} records/s, one commit every {duration * 1000:.0f} ms"
    )
```

With these invented values, committing one by one doesn't keep up with the 200 records per second of the previous example: the queue grows for ever. Five per batch break even. Twenty give two and a half times the need, and the commit goes from 21 to 40 milliseconds, which nobody notices on a screen. The batch doesn't threaten the single effect, as long as the $k$ records and the new position go into the same transaction: the proof in the next part holds with blocks in place of records.

Let the size vary. Take whatever is in the queue, up to a ceiling. On a quiet day the batch has one record and the screen is quick, and during a recovery it grows by itself and the throughput rises when it matters most.

## Dividing the projection runs into the busiest key
When batches aren't enough, the work is divided by key: each class always goes to the same worker, which preserves the order within the class. Each worker stores its own position.

The gain has a ceiling. If one key holds the fraction $s$ of the records, some worker receives at least that fraction, and the whole finishes, at best, $1/s$ times faster, with any number of machines. A shop with 25% of the sales limits the gain to four. Measure the largest key before buying the tenth machine.

The division also has a price in consistency: a change that touches two keys goes through two workers, and the impossible total from the prediction part returns. If the screen adds up the keys, either it accepts that, or the two halves have to travel together.

# linhas
## The position in the same transaction, and why that proves something
The lesson's repair put total and position in the same transaction. What you gain can be stated.

::: teorema A single effect with repeated delivery
Suppose that (1) the projection reads from $p + 1$, in order and without skipping; (2) each transaction takes $M$ from $Q(h_p)$ to $Q(h_{p+1})$ and stores $p + 1$ as the new position; and (3) an interrupted transaction leaves no effect. Then $M = Q(h_p)$ at every committed instant, with any number of crashes and repeats.
:::

::: demonstracao
By induction on the number of committed transactions. At the start, $p = 0$ and $M = Q(h_0)$. Assume $M = Q(h_p)$. The next committed transaction applies record $p + 1$, by (1), and leaves $M = Q(h_{p+1})$ with position $p + 1$, by (2). Between the two, there may have been interrupted attempts. By (3), they changed neither $M$ nor $p$, and the reread starts from the same place.
:::

When $M$ and $p$ live in different places, hypothesis (2) is impossible, and two routes remain. If the position is stored first, a crash skips a record. If it is stored afterwards, a crash repeats one. Choose to repeat and make the repeat harmless: instead of adding 1, store the value along with the number of the record that produced it, and ignore any record whose number is less than or equal to the one already stored in the row. Kleppmann and co-authors reach the same requirement for systems built on logs: since an event may be processed more than once, the update has to be idempotent [@kleppmann2019, p. 4 of the PDF].

Storing the number beside the value has three conditions that go unnoticed: the repeat delivers the same records in the same order, the calculation is deterministic, and nobody else writes to that value at the same time [@kleppmann2017, p. 478]. The third fails when machines change over. A worker given up for dead wakes and writes alongside its replacement. Who has to refuse it is the subject of [aula:lockdist].

## The record that the position skips for ever
The same gap threatens anyone who publishes notices, and [aula:outbox] deals with it on the write side. Here it appears on the side of the reader.

Hypothesis (1) looks innocent: read in order and without skipping. In a relational database, it fails with the commonest way of numbering. The sequence hands out the number **before** the transaction commits. Two simultaneous transactions receive 5 and 6, and the one with 6 may commit first.

```python rodar
committed = [1, 2, 3, 4]
position = 4
applied = list(committed)


def project(limit):
    global position
    for n in sorted(committed):
        if position < n <= limit:
            applied.append(n)
            position = n


committed.append(6)
project(limit=6)
committed.append(5)
project(limit=6)
print("Without care:", applied, "| missing:", set(committed) - set(applied))

committed, position, applied = [1, 2, 3, 4], 4, [1, 2, 3, 4]
committed.append(6)
project(limit=4)
committed.append(5)
project(limit=6)
print("Waiting for 5:", applied)
```

Record 5 never reaches the board. There is no error in the log, the lag measured by the position is zero, and the total stays wrong by one until the next rebuild. In tests the defect hardly ever shows, because it needs two overlapping writes with a read in between.

Waiting for the gap to close doesn't solve it alone either. The PostgreSQL documentation warns that a transaction that is rolled back doesn't return its number, and that the sequence may therefore have permanent gaps [@pgseq2026]. A projection waiting for 5 may wait for ever. The ways out in use have a known price:

- **Read only up to the safe point**, below the oldest transaction still open. One forgotten transaction holds up every screen.
- **Number under a lock**, so that the order of the numbers is the order of commitment. Writes go through that point one at a time.
- **Read the database log**, which is already in commit order. It is one more piece to run.

If your projection asks "give me the records numbered above the last one", find out today which of the three is in use. When nobody can answer, it is usually none.

Khononov states the same condition: once you have read up to 10, nothing new may appear with a lower number. For databases with no ready-made column for this, he suggests a counter [@khononov2021, p. 131-132]. The program above shows that the counter alone doesn't meet the condition when writes overlap.

## Synchronous projection means two things
In Kleppmann, updating the view synchronously is writing it in the same transaction as the event. There is no lag, and the two have to live in the same store or share a distributed transaction [@kleppmann2017, p. 462]. In Khononov, the synchronous projection queries the base from the last position and applies what is missing. The asynchronous one receives messages from a queue [@khononov2021, p. 130-132]. His synchronous one does lag, with $p < n$. Two people can approve the same adjective with opposite promises in mind. Write the position and the transaction on the design.

Read that way, his advice makes sense: always start with the one that queries and, if you need to, add the queue on top. Repeated or out-of-order messages spoil the view, and rebuilding it becomes harder [@khononov2021, p. 132-133]. He also clears up a misunderstanding about CQRS: a command may return data, as long as it comes from the write model [@khononov2021, p. 133]. Whoever records an attendance sees it confirmed in the response itself, without waiting for the board.

## What it costs to copy a name
To open with a single lookup, the head's screen wants the teacher's name beside each class. Copying the name into the model avoids the join on reading and creates a debt on writing: when the name changes, every row that copied it has to change. Helland recalls that normalisation exists to avoid this kind of update anomaly, and that it loses its reason when the data never changes [@helland2015, p. 3].

The criterion follows from that. Copy what changes little or appears in few rows. Store by reference what changes a lot and appears in many. A name repeated in 10 thousand rows, changed once a year, is cheap. The status of a flight repeated in 300 tickets, changed twenty times in an afternoon, means 6 thousand updates.

Before deciding by cost, decide by meaning. Should the March receipt show the teacher's name **in March** or today's name? In the first case, the copy is the right data, and shouldn't be corrected. In the second, the copy is a cache. Projections that don't record this choice produce rebuilds that "correct" the past.

## Testing the projection against its own definition
The opening definition is also a test: for any history, maintaining little by little must give the same as calculating everything. A program can go through the short histories and look for the first difference.

```python rodar
from collections import Counter
from itertools import product


def maintain(history, tidy):
    board = {}
    for class_name, delta in history:
        board[class_name] = board.get(class_name, 0) + delta
        if tidy and board[class_name] == 0:
            del board[class_name]
    return board


def rebuild(history):
    counts = Counter()
    for class_name, delta in history:
        counts[class_name] += delta
    return {class_name: total for class_name, total in counts.items() if total != 0}


def first_difference(tidy):
    for length in range(6):
        for history in product([("7A", 1), ("7A", -1), ("7B", 1)], repeat=length):
            if maintain(history, tidy) != rebuild(history):
                return history
    return "none in 364 histories"


print("Without tidying:", first_difference(False))
print("Tidying up zeros:", first_difference(True))
```

The test found a defect that nobody would write on purpose: after an attendance is cancelled, the class stays on the board with a total of zero, and the rebuild doesn't show it. The difference looks cosmetic until the screen divides by that total. Gupta and Mumick's survey describes the rule that was missing from the code: a row whose count reaches zero is deleted [@gupta1999, p. 8 of the 1995 version].

Run the same test with repeated messages, with a crash in the middle and with batches of different sizes. Those are the three variations that example-based tests usually leave out.

## Rebuild alongside, catch up and switch
The lesson built the new table next to the old one. With records arriving during the work, the procedure gains an order that can't be changed:

1. Create the new table, empty, at position zero.
2. Apply the history with the new projection, while the old one keeps serving the screen.
3. When the new one's lag gets small, compare the two **at the same position**.
4. Switch the name or the pointer in a single transaction.
5. Keep the old one until you are sure, and go on feeding it if you want to be able to go back.

The switch in step 4 has a condition that is rarely written down: the position of the new one has to be **greater than or equal to** that of the old one. If the old one is at 1,040 and the new one at 1,000, a person who has seen 1,040 refreshes the screen and sees the past. Each table is faithful on its own, and the sequence goes backwards. It breaks a session guarantee, monotonic reads, and [aula:lerescrita] shows how to protect the person with a version number. The same care applies to going back to the old one in step 5: it only serves if it has gone on being fed.

Step 3 is the most forgotten. Comparing the new one at position 1,000 with the old one at position 1,040 reports differences that aren't defects. Stop both at the same position, or compare only the rows that didn't change in between.

```svg alt="Two horizontal bands. The top one is the old table, at position 1040, connected to the screen. The bottom one is the new table, with a bar advancing from zero to close to 1040. A dashed arrow shows that the screen will read the new one after the switch." legenda="The top band serves people while the bottom one is being built. The switch only happens when both reach the same position and someone has read the comparison."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3" font-weight="700">Old table</text><rect x="20" y="46" width="250" height="34" rx="6" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="258" y="69" font-size="16" fill="#e6edf3" text-anchor="end">position 1040</text><path d="M270 63H306" stroke="#6aaeff" stroke-width="2.5"/><path d="M316 63l-11-6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M270 63H306"/></circle><rect x="316" y="36" width="70" height="54" rx="8" fill="#0b0f14" stroke="#facc15" stroke-width="3"/><text x="351" y="69" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">screen</text><text x="20" y="142" font-size="16" fill="#e6edf3" font-weight="700">New table</text><rect x="20" y="154" width="250" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="22" y="156" width="190" height="30" rx="5" fill="#173a30"/><text x="116" y="177" font-size="16" fill="#e6edf3" text-anchor="middle">rebuilding</text><path d="M270 171H351V104" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M351 93l-6 11h12z" fill="#34d399"/><text x="334" y="194" font-size="15" fill="#34d399" text-anchor="middle">switch at the end</text><path d="M20 226H380" stroke="#475569" stroke-width="2"/><text x="20" y="250" font-size="15" fill="#a9b7c6">0</text><text x="270" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1040</text><path d="M270 220V232" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="276" font-size="16" fill="#e6edf3" text-anchor="middle">position in the history</text></svg>
```

When the view belongs to the database, part of this comes ready made. In PostgreSQL 19, refreshing a materialised view rebuilds its whole content. The `CONCURRENTLY` option lets reads carry on during the switch, requires a unique index and accepts one refresh at a time for each view [@postgres2026]. The name misleads anyone expecting incremental maintenance. The view is still rebuilt, and the difference lies in how the new result goes in.

Changing the format of the model with the code running calls for the same care as changing the format of an event. The protocol of F1, the database used by Google AdWords, starts from a limit worth remembering: servers may be on different versions of the schema, as long as none is more than one version behind [@rae2013].

## Storing only what someone asks for
A complete model also stores what nobody opens. Gjengset's thesis, at MIT, proposes views with gaps. A missing entry is marked as absent, and the first query sends a request up the path of the data, which recalculates only that entry and leaves it ready. Little-used entries can be evicted. In the thesis's experiments, this cut memory by up to two thirds compared with complete views [@gjengset2021, p. 3 and 20]. Counting only the data held by the operators, in a copy of the Lobsters site, it took 214 MB instead of 16.2 GB [@gjengset2021, p. 83].

The difficulty lies in a detail that applies to any cache. A change that arrives for an absent entry may be discarded, because the recalculation will include it. A change that arrives **during** the recalculation can't be lost or counted twice. Anyone who has seen a cache hold an old value for ever knows this race.

The thesis organises the defence into three rules. Each change to the base appears at most once in a read. Whoever sees a change also sees the earlier ones on the same path. And, if a change is discarded for lack of state, everything that depends on it further down has to be evicted too [@gjengset2021, p. 55-57]. The third is the least intuitive, and it can be proved for a row of views.

::: teorema Discarding is safe when absence travels down
Take views in a row, $V_1, V_2, \dots, V_m$, each worked out by key from the previous one, with calculations that add up. Suppose that, for every key, if it is present in $V_i$, it is present in all the earlier ones. Then a change discarded at $V_i$, for lack of the key, leaves no present entry wrong.
:::

::: demonstracao
Let $k$ be the key absent from $V_i$. By the hypothesis read backwards, $k$ is absent from every $V_j$ with $j > i$: if it were present in $V_j$, it would be in $V_i$. The discarded change would only alter entries for key $k$ in $V_i$ and the following ones, and none of them is present. Those before $V_i$ have already applied it. When someone asks for $k$, the recalculation starts from an earlier view, which contains the change.
:::

The hypothesis breaks on eviction. If memory runs short and someone removes the key only from the middle view, the next one is still present, and the following change is discarded halfway. The number on the screen freezes for ever, with the projection running. There is a second way of breaking it, more discreet: a join in which the screen is organised by story and the lookup is by author. Story 7 is present, changes author, and the new author is absent. The thesis deals with that case separately, by evicting what depends on the row [@gjengset2021, p. 67-69]. The theorem above doesn't cover it, because there the key is the same along the whole row. Anyone who keeps two levels of cache has the same duty: when you remove from one level, remove from those derived from it.

Eviction trades memory for tail latency. The more aggressive it is, the more requests hit an absence and wait for the recalculation [@gjengset2021, p. 89-90]. And there is a point at which the trade stops being worth it: at one million operations per second, the system had to keep 28% of the keys, while the thesis's theoretical model predicted 1.4% [@gjengset2021, p. 103]. One of the causes given is random eviction, which throws popular keys away. The gain also depends on concentration. If every key is equally in demand, storing a tenth of them gets it right a tenth of the time.

## Two views on the same page
The head's screen shows the total number of attendances and, beside it, the list of the last ten. They are two models, at different positions. The list shows Davi's attendance, and the total doesn't count it yet. Each model is faithful. The page isn't.

::: definicao Consistent page
A read of several models $(Q_1, M_1, p_1), \dots, (Q_m, M_m, p_m)$ is consistent when there is a single position $p$ with each answer equal to $Q_i(h_p)$.
:::

```svg alt="A row with four numbered records. The model for the total covers records 1 and 2. The model for the list covers all four. A dashed vertical line marks position 2, common to both." legenda="Each bar goes as far as its model has got. Both are right, and together they tell different stories. At the dashed line, the position of the one furthest behind, they agree."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g font-size="16" fill="#e6edf3" text-anchor="middle"><rect x="40" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="75" y="47">1</text><rect x="125" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="160" y="47">2</text><rect x="210" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="245" y="47">3</text><rect x="295" y="24" width="70" height="34" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="330" y="47">4</text></g><rect x="40" y="92" width="155" height="38" rx="7" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="52" y="117" font-size="16" fill="#e6edf3">total: 2</text><rect x="40" y="150" width="325" height="38" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="212" y="175" font-size="16" fill="#e6edf3">list: Caio, Davi</text><path d="M202 66V204" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="202" y="230" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">common position: 2</text></svg>
```

If each model stores only the latest version, the page is consistent when the positions coincide. If each one keeps the earlier versions back to the position of the one furthest behind, there is always a way out: read them all at $p = \min(p_1, \dots, p_m)$. They have all been through that position, and none has to wait.

```python rodar
records = ["Ana", "Bruno", "Caio", "Davi"]
total = {p: p for p in range(3)}
latest = {p: records[:p][-2:] for p in range(5)}

print("Most recent:", max(total), "attendances,", latest[max(latest)])
common = min(max(total), max(latest))
print(f"At position {common}:", total[common], "attendances,", latest[common])
```

Bailis and co-authors call the general case a fractured read: seeing some of the effects of a transaction and not the rest. Their algorithm blocks nobody. The reader compares marks stored with the data, notices that something is missing and fetches the missing version [@bailisramp2014, p. 1 and 3-4]. View maintenance is one of the uses they mention.

The choice has three price levels. Accept the difference and show the time of each block. Update both models in the same transaction, when they live in the same database. Or keep versions and read at the common position. The first is enough for most screens, as long as the time really is there.

## A limit that holds for any code
Until now, a slow view looked like a lack of ingenuity. For some queries, there is reason to believe that ingenuity isn't enough. Berkholz, Keppeler and Schweikardt divide join queries into two classes [@berkholz2017, p. 6-8].

::: definicao Hierarchical query
In a query that only joins tables and returns every variable, let $\text{tab}(x)$ be the set of tables in which the variable $x$ appears. The query is hierarchical when, for any $x$ and $y$, one of the sets $\text{tab}(x)$ and $\text{tab}(y)$ contains the other, or they have no table in common.
:::

If the query is hierarchical, after a preparation in linear time each change costs constant time, and the count is available at once. If it isn't, there is no algorithm that maintains the count with change and answer in time $O(n^{1-\varepsilon})$, assuming two conjectures are true [@berkholz2017, theorems 3.2 and 3.5]. Here, $n$ is the number of different values in the database.

The smallest hard example is $S(x) \wedge E(x, y) \wedge T(y)$: active people, enrolments and open activities. $\text{tab}(x) = \{S, E\}$ and $\text{tab}(y) = \{E, T\}$ overlap without either containing the other. The difficulty comes from a problem about matrices, and the bridge fits in a paragraph.

::: demonstracao If it were fast, we would multiply matrices too fast
Suppose an algorithm answers "is there any pair?" with changes in time $n^{1-\varepsilon}$ and answers in time $n^{2-\varepsilon}$. Take a matrix $M$ of zeros and ones, $n \times n$, and store in $E$ the pairs $(i, j)$ with $M_{ij} = 1$: up to $n^2$ changes, time $n^{3-\varepsilon}$. Then $n$ pairs of vectors $(u, v)$ arrive, one at a time. For each one, set $S$ to the positions where $u$ is 1 and $T$ to those of $v$: up to $2n$ changes. Ask. The answer is "yes" exactly when there are $i, j$ with $u_i = M_{ij} = v_j = 1$, that is, when $u^{\top} M v = 1$. Each round costs $2n \cdot n^{1-\varepsilon} + n^{2-\varepsilon}$, and the $n$ rounds, of the order of $n^{3-\varepsilon}$. An earlier result shows that solving this problem in that time would bring the conjecture down.
:::

The reduction is from the paper [@berkholz2017, lemma 5.3]. Notice what it supports. The text itself remarks that this conjecture doesn't have the standing of P different from NP, and that bringing it down would mean a major advance in matrix multiplication [@berkholz2017, p. 11]. It is a conditional limit: while nobody brings it down, a team shouldn't make plans that count on doing so.

# quebre
## Four defects that the lag alarm doesn't see
The lag alarm is necessary and covers little. Compare what each defect does to $M$ and to $p$:

| Defect | Position | Result | What gives it away |
|---|---|---|---|
| Stopped projection | Frozen | Faithful and old | The lag, if measured from outside |
| Skipped record | Moves on | Unfaithful | Comparing with the source |
| Repeated record | Moves on | Unfaithful | Comparing with the source |
| Wrong projection code | Moves on | Unfaithful to the intention | People, or a second implementation |

"Measured from outside" is the part that fails. When the projection itself reports its lag, a dead projection reports nothing, and the chart goes flat. The lag has to be worked out by another process, which compares the last record of the source with the stored position, and a missing measurement has to set off the alarm.

For the next three, only comparison works. Choose a sample of keys each day, redo the calculation on the source up to position $p$ and compare. The Enzyme team reports the same on a larger scale: besides generated tests, a check compares the contents of the views with the query that defines them [@yadav2026, p. 9]. If even a dedicated engine needs that safety net, a hand-written projection does too.

## The read that became a write
Maintaining a view moves work from the read to the write, and the write has less room to grow. Reads of a ready result spread over many machines. Changes to a single view go in order along a single path.

Gjengset's thesis shows where this gave way. On the simulated site, the notifications view needed to know when each person last saw each story. So **opening a page** came to store a record that fed the view. About 55.8% of the requests produced that change, and the path became saturated at around 4,300 per second, with processors and memory to spare on the server [@gjengset2021, p. 104-105].

The trap is common on screens with "unread", "last seen" and "recommended for you". The request looks like a read, and the model treats it as a new fact. Before modelling, count how many changes each screen **produces**, not only how many it consumes. If the screen opened most also feeds the most expensive view, store the last visit outside it and make the comparison when displaying.

## The query that doesn't give the same result twice
A projection that stores "processed now" or draws a random code produces a different table at each rebuild. The damage shows up far from the cause. Yadav and co-authors give an example with a random draw: to remove a row, the system recalculates what it had inserted, the draw returns another value, and the old row stays. They note that the literature on incremental maintenance has largely overlooked non-determinism [@yadav2026, p. 5].

The practical rule is the same as in [aula:sourcing]. Time, random draws and answers from another service come in as data in the record. The projection only transforms.

## The history that is no longer there
Rebuilding assumes that the source keeps everything. Three situations break the assumption silently: the queue expires records, an old migration loaded data without producing events, and a correction was made directly in the screen's table. In all three, the table in use is **more** right than the rebuilt one.

So before switching, explain every difference. A difference without an explanation is a reason to stop, even when the new table looks better. And the rebuild rehearsal has to happen while the old one still exists. The study by Overeem and co-authors lists slow rebuilds among the difficulties reported. One of the people interviewed prefers to schedule them for the weekend rather than spend effort on optimising them [@overeem2021, p. 12]. It is a legitimate choice if the business is willing to wait until Saturday.

## One person's data on five screens
Every read model is another copy. When someone asks for their data to be deleted, the source is only the beginning. Schwarzkopf and co-authors imagine a database in which withdrawing a person's data produces removals that travel through every derived view. They acknowledge that not every calculation can undo itself, and give as an example a machine learning model trained on that data [@schwarzkopf2019, p. 6].

Here the theorem about calculations that add up returns in another role. A projection that only adds knows how to forget: it applies the change with a negative weight. One that stores a maximum or a copied text has to be rebuilt. Keep a list of the models with the answer to one question: **how does this table forget a person?**

## What the published figures let you say
::: limite Gains measured under chosen conditions
Gjengset's thesis reports up to 20 times more load than MySQL in read-heavy applications [@gjengset2021, p. 3]. "Up to" is the best case, under a load that favours the idea, with a few keys attracting most of the reads. The same thesis says clearly that reads are only eventually consistent, and that a saturated write path increases the lag [@gjengset2021, p. 117].

In this search we found no independent measurement of the gain from separating reads and writes in ordinary business systems. Before quoting a figure from a paper in a proposal, measure your own query with a good index. That is the comparison that decides.
:::

# agora
Work these out on paper before opening them. The difficulty rises.

::: exercicio Faithful, behind or both
The source has 10 records. Give the state of each counting model: **(a)** position 10, total 10; **(b)** position 7, total 7; **(c)** position 10, total 9; **(d)** position 7, total 8. Which of them does a lag alarm notice?
:::

::: solucao
**(a)** faithful, with no lag. **(b)** faithful, with a lag of 3. **(c)** unfaithful, with no lag: a record was skipped. **(d)** unfaithful and behind: something was counted twice. The alarm notices (b) and (d), and in (d) it only notices the lag. When (d) reaches position 10, the total will be 11, and the alarm will be quiet.
:::

::: exercicio The headroom you need
500 records arrive per second. The team wants a 15-minute stoppage to be recovered in 30 minutes at most. How many records per second does the projection have to apply? And if arrivals double during the recovery?
:::

::: solucao
From $T = \lambda D / (\mu - \lambda)$ comes $\mu = \lambda (1 + D/T) = 500 \cdot (1 + 15/30) = 750$ per second.

If arrivals go up to 1,000 during the recovery, the 750 don't even keep up: the queue grows by 250 per second. The accumulated queue is $500 \cdot 900 = 450\,000$. To clear it in 1,800 seconds with 1,000 arriving, you need $1000 + 450\,000/1800 = 1250$ per second. Headroom should be worked out from arrivals at the worst time of day.
:::

::: exercicio Which calculations maintain themselves
For each screen, say whether it can be maintained with only the screen's table and the change, when records may be cancelled: **(a)** amount sold per shop; **(b)** average mark per course; **(c)** distinct people who visited the museum in the month; **(d)** the three largest orders of the day. Give the extra state that is missing.
:::

::: solucao
**(a)** Yes: it is a sum. **(b)** With the average alone, no. Store the sum and the count. **(c)** No: when a visit is cancelled, you don't know whether the person had another. Store how many visits each person has, and count those with more than zero. **(d)** No: when one of the three is cancelled, the fourth is unknown. Store all the day's orders in sequence, or store a few extra and rebuild when the reserve runs out. Noria stores twice what it shows, and the thesis warns that the reserve runs out if many at the top are removed [@gjengset2021, p. 121].

In (c) and (d), the extra state may end up the size of the base. Then it is worth asking whether the screen accepts an approximate value or one rebuilt every hour.
:::

::: exercicio The join formula with the wrong state
Use the formula $\Delta(A \bowtie B) = \Delta A \bowtie B + A \bowtie \Delta B + \Delta A \bowtie \Delta B$, counting rows. **(a)** Prove it from distributivity. **(b)** A projection processes $\Delta A$ and then $\Delta B$, and both times queries the source, which has already applied both changes. Show which term is counted once too often. **(c)** What if it uses the old $B$ in the first step and the new $A$ in the second?
:::

::: solucao
**(a)** The join distributes over addition on both sides. So $(A + \Delta A) \bowtie (B + \Delta B) = A \bowtie B + A \bowtie \Delta B + \Delta A \bowtie B + \Delta A \bowtie \Delta B$. Subtracting $A \bowtie B$ leaves the formula.

**(b)** The first step computes $\Delta A \bowtie (B + \Delta B) = \Delta A \bowtie B + \Delta A \bowtie \Delta B$. The second computes $(A + \Delta A) \bowtie \Delta B = A \bowtie \Delta B + \Delta A \bowtie \Delta B$. The sum has $\Delta A \bowtie \Delta B$ twice. That is Davi's repeated enrolment: nothing existed before, and the whole result comes from that term.

**(c)** The first step gives $\Delta A \bowtie B$, and the second gives $A \bowtie \Delta B + \Delta A \bowtie \Delta B$. The sum is exactly the formula. This is what happens when the projection reads its own state and applies one event at a time.
:::

::: exercicio A limit no code can beat
Use the definition of a hierarchical query. **(a)** Consider "how many pairs (person $x$, activity $y$) exist in which $x$ is active, $x$ enrolled in $y$ and $y$ is open". Explain why opening an activity may be expensive. **(b)** Say why this doesn't stop your system from working. **(c)** Propose a change to the screen that avoids the bad case.
:::

::: solucao
**(a)** The query is $R(x) \wedge I(x, y) \wedge S(y)$, the same form as the hard example in the text. When $y$ opens, the enrolments in $y$ whose people are active enter the count. If we store, per activity, how many active people enrolled, opening $y$ becomes cheap. But then activating a person forces an update to the counter of every activity they enrolled in. Each summary that makes one side cheaper makes the other dearer. It isn't hierarchical because $x$ and $y$ appear together in $I$, and each also appears in a table where the other doesn't. Take away the filter on active people, and $I(x, y) \wedge S(y)$ remains: the tables of $x$ are contained in those of $y$, and the query becomes hierarchical.

**(b)** The limit is about the worst case, with tables that grow and any sequence of changes. If each person enrols in ten activities at most, activating someone costs ten updates. Real data has limits that the theory doesn't assume, and they are worth writing down, because performance depends on them.

**(c)** Show enrolments per activity without filtering by active person, with the count of active people rebuilt every hour. Or leave the expensive part to the query, for the activity that someone has opened, in the spirit of split maintenance.
:::

::: exercicio Push or pull
Pushing an event costs 3, and pulling from a source costs 12 per read. **(a)** A person opens the screen 5 times a day and follows three sources, with 2, 20 and 400 events a day. What should be done with each? **(b)** What is the daily cost of the mixture, and of the two pure strategies? **(c)** The screen now has to answer in 100 ms, and each pulled source adds 60 ms, one after the other. What changes?
:::

::: solucao
**(a)** Push when reads over events is at least $3/12 = 0.25$. The ratios are $5/2 = 2.5$, $5/20 = 0.25$ and $5/400 = 0.0125$. Push the first. The second ties. Pull the third.

**(b)** In the mixture: $2 \cdot 3 = 6$, plus $60$ for the second under either option, plus $5 \cdot 12 = 60$ for the third, a total of **126**. Push only: $(2 + 20 + 400) \cdot 3 = 1266$. Pull only: $3 \cdot 60 = 180$.

**(c)** With one pulled source, the wait is 60 ms, within the limit. If the second were pulled too, it would be 120 ms. The tie is broken: push the second. The cost doesn't change, and the wait fits. When the switch does cost money, choosing which pairs to move becomes a knapsack problem, and the authors use a greedy approximation [@silberstein2010, p. 6-7].
:::

::: exercicio The eviction that freezes the screen
Three views in a row: votes per story, points per author and a screen that shows the points. They all hold the author Jane, with 7 points. **(a)** The system evicts Jane from the second view only. A vote arrives. What does the screen show from then on? **(b)** Which hypothesis of the theorem was broken? **(c)** Give two repairs and the cost of each.
:::

::: solucao
**(a)** The vote finds Jane absent from the second view and is discarded. The screen stays at 7, now and for ever, because the third view has the key and never asks for the recalculation.

**(b)** The key is present in the third and absent from the second. The absence didn't travel down.

**(c)** Evict in a cascade: when removing Jane from the second, remove her from the third. The cost is one more absence on the next read. Or recalculate at once: on finding the absence during a change, fetch the state before going on. The cost falls on the write, and the eviction loses its purpose, because the key returns to memory without anyone having asked for it. The thesis takes the first way out [@gjengset2021, p. 60].
:::

## A small research plan
**Question.** In an ordinary application, from what volume does an asynchronous read model beat an index and a summary table in the same transaction?

**Method.** Use an open database, a synthetic data set in five sizes and three designs: index, transactional summary and projection. Vary the proportion of reads to writes. Measure the median and the 99th percentile of reads and writes, the lag of the projection and the lines of code of each design. Repeat each point at least ten times, in random order, and publish the scripts.

**Threats to validity.** A single machine hides the network. Synthetic data without concentrated access favours or harms caches. Whoever implements the three designs may take better care of their favourite, so it is wise to have someone else review the queries.

**What the result lets you say.** Where the turning point lies in **that** database and under **that** load, and whether the summary table, usually forgotten in the debate, covers a good part of the range.

# lembrar
## Who should work out the difference: the team or the database?
::: debate Two answers for the same table
**The database.** Budiu and co-authors show that the incremental version of a composite query is obtained by making each part incremental, with a mechanical procedure and machine-checked proofs [@budiu2023, p. 1601-1602 and 1604]. Gjengset argues that the database can offer built-in caching, instead of leaving each application to reinvent it [@gjengset2021, p. 3]. In this view, hand-written projections are a solved problem that teams insist on solving again.

**The team.** Overeem and co-authors find in the projection written in code the main source of flexibility: each one chooses the technology, the data and the format that serve its purpose, whether a text search or a graph [@overeem2021, p. 9]. A view in SQL doesn't update a search index. Choosing between a view, a table and an incremental model inside a data platform is the subject of [aula:material].
:::

The two sides are talking about different cases. If the input, the output and the calculation fit in SQL, in the same database, responsibility for the difference should stay with it, and your team stops maintaining code exposed to the four defects of the previous part. If the output lives in another technology, or the calculation uses a rule that SQL expresses badly, the projection pays for itself. The boundary is moving in the database's favour: DBToaster, as early as 2012, reported tens of thousands of complete view refreshes per second, by also maintaining views of the changes themselves [@ahmad2012, p. 1].

## When a separate model is the wrong answer
Gjengset lists the conditions under which his own system helps, and they serve as a filter for any read model: far more reading than writing, tolerance of a lag, concentrated accesses and a calculation that takes some work [@gjengset2021, p. 113-114]. Read the other way round, they give four reasons not to build one:

1. **There is as much writing as reading.** The inequality at the start of the lesson fails, and each write carries a weight that nobody benefits from.
2. **The decision needs the value as of now.** The lag doesn't go away with more machines. Read from the source.
3. **Nobody repeats the question.** Reports made once a month, each with its own filter, have no hot key. A query on a copy serves better, as in [aula:replica].
4. **The calculation is a plain lookup.** If there is no sum and no join, an index is the read model, and the database already maintains it.

On data platforms, the scheduled version of this choice is in [aula:cachepainel], and the age alerts are in [aula:frescor].

## How many models to maintain
Twenty screens don't call for twenty models. Mistry and co-authors studied the maintenance of a set of views, and gain by finding the calculations they share, some stored only during the update and others for good [@mistry2000]. The manual equivalent is an intermediate model, for example attendance per class and per day, from which several screens take their own sum. Formiga's master's dissertation, at the Federal University of Paraíba, in Brazil, followed a similar road in 1999: it separates the new movements according to the definition of each view and keeps a table of dependencies, which says which view can be obtained from another instead of from the fact table [@formiga1999, p. 100-104 of the text]. The cost is a chain of dependency: a defect in the intermediate model reaches them all.

A list with four columns keeps this governable: the question the model answers, the person responsible, the last rebuild rehearsed and the date someone last opened it. The last column is the one that lets you delete.

## What is still open
::: aberto Choosing alone between applying and rebuilding
**Why it is open.** In 2026, the Enzyme paper gets 7 of 8 choices right on a standard benchmark and leaves the full treatment of its cost model to future work [@yadav2026, p. 8 and 11].

**How to investigate.** Record, for a few weeks, the time of both routes for the same views and evaluate simple rules, such as the proportion of rows changed, against a trained model. **Data:** refresh histories. **Threat:** loads from a single company. **What would change the conclusion:** if the proportion rule makes few mistakes, the complexity of the model isn't justified.
:::

::: aberto Strong reads over several models
**Why it is open.** A screen that reads two models may see one ahead and the other behind. Kleppmann and co-authors write that the log-based approach offers no isolation for reads made directly on the databases, and hope that research will bring it [@kleppmann2019, p. 6 of the PDF].

**How to investigate.** Implement a read that receives a position and waits until every model reaches it. Measure the wait as a function of the lag of the slowest. **Threat:** the wait depends on the tail, which test environments show badly. The case of a person who reads what they have written is in [aula:lerescrita].
:::

::: aberto Changing the calculation without rereading the world
**Why it is open.** Gjengset shows that views with gaps make some changes almost immediate, and leaves open whether the system never does more work than a team would do by hand in a relational database [@gjengset2021, p. 97 and 119-120].

**How to investigate.** Collect real query changes in open repositories and classify how many could reuse the old model. **Threat:** the repository shows the query and rarely shows the volume.
:::

If an ordinary database comes to maintain any query incrementally, with a visible position and a switch without downtime, much of this lesson becomes history. The question that remains will still belong to whoever designs: **for this screen, how much lag is acceptable, and who will know when it goes beyond that?**
