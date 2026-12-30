# ideia
## A useful name says what a piece may do and what it may not
Calling a box "integration" helps nobody review a design. Calling it a router does, because the name carries a promise: it reads the message, chooses a destination and hands the message on unchanged. If someone finds a sum in there, either the design is wrong or the name is.

Hohpe presented part of this vocabulary in 2002, at a conference for pattern authors. His paper wanted to record collective experience and to establish a common vocabulary for integration architects [@hohpe2002, p. 1]. It put the patterns into three groups: message routing, transformation and management. Each pattern had a name and a symbol, so that the whiteboard drawing would speak the same language as the text [@hohpe2002, p. 6]. The book with Bobby Woolf came later and arranged the set in six sections, in the order of a message's life: it is created, placed on a channel, routed, transformed and consumed, with systems management around it [@zimmermann2016, p. 15].

::: definicao Message, channel, router, translator and aggregator
A **message** is a pair $m = (h, b)$: a header $h$, with data about the delivery, and a body $b$, with the fact.

A **channel** holds messages between the sender and the receiver. It computes nothing about $b$.

A **router** is a function $r$ that takes each message to an output channel. The message leaves unchanged.

A **translator** is a function $t$ that takes each message in a format $A$ to a message in a format $B$. It looks at one message at a time.

An **aggregator** is a machine with state. It receives several messages, remembers what is missing and emits a new message when a condition becomes true.
:::

**This definition belongs to the lesson, not to the book.** The book describes the patterns in prose and drawings. The definition helps you see a division that the four names hide: here, three pieces treat each message on its own, and one has to remember the earlier ones.

The book is broader on one point. For its authors, a router is defined by not altering the content, and memory is optional. Some routers decide by looking at earlier messages, such as one that discards repeats, and some decide by the state of the environment, such as one that steers around a destination that is down [@hohpewoolf2003, p. 80, 82]. The aggregator, by contrast, always keeps state [@hohpewoolf2003, p. 269]. The proofs in this lesson use the router without memory. If yours keeps anything, they don't cover it.

## Separate by what changes, not by the steps
In 1972, Parnas compared two divisions of the same program. The first put each processing step into a module: read, shift, sort, print. He supposed that most programmers would propose something like it. The second gave each module one decision to hide from the others. He then listed likely changes. Changing how the lines were stored touched **every** module in the first division, and a single one in the second [@parnas1972, p. 1054-1055].

His conclusion is uncomfortable for this lesson. Channel, router, translator and aggregator look like the steps of a flowchart, and the flowchart is the criterion Parnas criticises: the order in which processing happens shouldn't guide the division [@parnas1972, p. 1056-1057]. An integration design can fall into this error. If every piece knows the format of the bank slip, there are four steps and one scattered decision.

The names are worth what they promise only when each piece hides something. The channel hides where the receiver is. The router hides the rule for choosing a destination. The translator hides the outside format. The aggregator hides who is missing. The reading is the lesson's own, as the two works don't mention each other. It gives you a test: for each box in the design, write down the hidden decision. A box without a decision is a step in a flowchart.

## An architecture from 1993 already had nearly everything
The Information Bus was born in chip factories and on trading floors, which could not stop. When the paper came out, its authors reported more than 150 sites in production and more than ten thousand workstations [@oki1993, p. 58]. Four principles held the project up: the communication core understands as little as possible of what it carries, objects describe themselves, new classes come in while the system is running, and communication is anonymous [@oki1993, p. 60-61].

The first principle was a deliberate refusal. The bus offered neither complex orderings nor transactions, because no answer is right for every application, and most didn't need them [@oki1993, p. 59]. In return, the promise was clear: with no crash and no long partition, each message arrives once, in its sender's order; with a crash, it arrives at most once. Whoever needed more asked for guaranteed delivery, written down before sending, which arrives at least once [@oki1993, p. 61]. It is the distinction that today's products still make.

The paper also had translators, under the name of adapters. One of them connected a COBOL system that had only a terminal interface: the adapter pretended to be a person typing [@oki1993, p. 63]. And it had the gain the short lesson promises. A new service, which extracted keywords from news stories, was connected to the bus, and the other programs began to receive its results without knowing who produced them [@oki1993, p. 64-65].

## A catalogue, a language and a standard are three things
People who use the names tend to treat them as a closed list. The authors disagree. In the 2016 interview, Hohpe says the book is a pattern language, not a catalogue: one pattern leads to the next, and the set works as an ecosystem [@zimmermann2016, p. 14-15]. He also refuses to see the book used as a feature checklist for comparing products. Woolf is more tolerant here and sees an advantage in products that implement the patterns and use the same names [@zimmermann2016, p. 16].

The line of research led by Ritter and colleagues wants more than a language: it wants semantics. The argument is that vendors use the patterns inside languages of their own, with no formal basis. Finding a design error becomes manual work, and nothing guarantees that a composition is correct [@ritter2021, p. 1]. The group's survey reached 166 patterns, adding later catalogues to the original book [@ritter2023, p. 2].

| View | What the name is | What it allows | What it doesn't guarantee |
|---|---|---|---|
| Pattern language, by Hohpe and Woolf | Advice with a context | Talking and deciding in order | That two teams will build the same thing |
| Product feature | An option on the tool's screen | Building quickly | That it behaves as the book says |
| Formal semantics, by Ritter and colleagues | A model that can be run and checked | Proving that a swap preserves the result | That someone models every real detail |

All three views are right at different moments. At the whiteboard, the first one serves. When you want to swap two pieces in a flow that moves money, only the third can answer.

## The neighbours each name is confused with
- **Channel and queue.** A queue is one kind of channel, in which each message goes to one reader. The lesson [aula:canal] deals with that choice.
- **Router and orchestrator.** The router decides the next destination of a message. The orchestrator remembers which step a process has reached. If the router has begun to store steps, it has changed profession.
- **Translator and enricher.** The translator uses only what came in the message. The enricher fetches data from somewhere else. The difference looks small until somewhere else goes down.
- **Aggregator and batch.** A batch joins messages because they are close in time. The aggregator joins them because they belong to the same matter.

# imagine
## The restaurant is right about the division and misleading about memory
The kitchen shows four different jobs well. It misleads in three places.

The first is that everyone can see. In the kitchen, anyone looks at the rail and spots the slip that hasn't moved. In a messaging system, nobody sees anything without a dashboard. Researchers who examined developers' questions found exactly this complaint: how hard it is to observe disruptions in the flow of events and to find their cause [@laigner2024, p. 32].

The second is repetition. A paper slip exists once. A message may arrive twice, because the sender didn't know whether the first one got there.

The third is the memory of the person assembling the plates. They know table 4 ordered three plates because they saw the whole ticket. The aggregator knows how many parts to expect only if someone tells it. In the 2002 paper, this is already the question that opens the pattern: how many messages are there, and how long should we wait for them [@hohpe2002, p. 13-14]?

# preveja
## The most common wrong prediction is that the names are already agreed
Ask five people to name the same box. You expect four identical answers. Furnas and colleagues measured something close to this in 1987, with objects from five domains related to computer applications. In every one of them, the chance of two people spontaneously choosing the same term was below 0.20 [@furnas1987].

The study was about words for commanding systems, not about integration pieces. The arithmetic behind it works for any name, though. If each name $i$ is chosen by a fraction $p_i$ of people, the chance that two of them agree is

$$ C_2 = \sum_i p_i^2 $$

For a group of $k$ people to agree completely, the exponent becomes $k$. Agreement falls quickly.

```python rodar
names = {"queue": 0.40, "integration": 0.20, "bus": 0.15, "topic": 0.15, "connector": 0.10}
for k in (2, 3, 5):
    all_equal = sum(p**k for p in names.values())
    print(f"{k} people say the same name: {all_equal:.1%}")
```

The fractions are invented for the lesson. Even with a favourite name, chosen by 40% of people, a group of five agrees spontaneously about 1% of the time. A vocabulary settled in advance doesn't improve the conversation a little: it replaces a lottery with an agreement.

## "The channel is down"
Agreeing on a vocabulary also takes a word away from someone. The scene is composite and fictional, with invented figures.

Saturday, 9.04 pm, at a television station. The integration team writes in the on-call group: "the channel is down". Waldir, from transmission, looks at the monitors and replies: "channel on air, all fine". The team reads "all fine" and takes it that someone has already sorted it out. At 9.30 pm, Jussara, from advertising sales, asks why seven adverts that had been sold didn't run.

Both sides told the truth. The **message** channel that takes the adverts to transmission had stopped. The channel that reaches people's homes was perfect. For 26 minutes everyone believed they had understood one another.

### Everybody thought they had understood
Becky Lau, Boaz Keysar and colleagues tell of a similar case: a hospital told the university that there was "a shooting on campus". It was a film crew [@lau2022, p. 2957]. In the experiment in the same paper, 120 pairs exchanged ambiguous phrases in their own language. Listeners got the meaning right 44% of the time and thought they had got it right 85% of the time. Speakers thought they had been understood 70% of the time. When both believed it had worked, they were wrong in almost half the cases [@lau2022, p. 2959].

The phrases were chosen for being ambiguous, and nobody could ask back. The authors say that the result applies more to notes and emails than to conversation [@lau2022, p. 2960]. An on-call group is closer to the note. Look at what the numbers suggest: **the feeling of having been understood doesn't count as confirmation**.

### Monday, the vocabulary meeting
Cecília, the architect, proposes adopting the names in the book. Her diagnosis is right. When Waldir says "the channel didn't go down, it was the queue of adverts", she corrects him: "the right name for that is a channel". Someone laughs. Waldir has worked there for 31 years, and he stays silent for the rest of the meeting.

Cecília wants the next incident to last two minutes, and not twenty-six. She also needs the design to match the tool bought last year, whose screen says "channel". Waldir wants to go on understanding his own work without asking for a translation from someone who arrived eight months ago. Jussara wants to know who will ring the advertisers.

The silence has a cost that the minutes don't record. Waldir was about to say that the adverts in a break only count **together**: if one is missing, the whole break has to be put together again. That is an aggregator's closing rule, spoken without the word aggregator. The meeting agreed on four names and lost the information they exist to find.

### Who gives up the word
| Agreement | Gains | Costs |
|---|---|---|
| The book's name holds | design, tool and study share one language | transmission gives up a word it uses with viewers and with the board |
| The house's name holds; the message one becomes "the belt" | nobody in the house has to relearn | newcomers and the tool's screen say something else |
| A compulsory surname: "on-air channel" and "message channel" | both languages stay | longer sentences, and someone to remind people at three in the morning |

Cecília comes back with the third agreement and two rules for whoever is on call: the word "channel" on its own doesn't count, and whoever receives a warning repeats what they understood **and what they are going to do**. Before that, she looks for Waldir. "I corrected your word in front of everyone, and I lost what you were about to say. Will you tell me?" The rule about the break enters the design that day, with his name on it. The price stays with her: half the finished diagrams have to be redone, and the glossary now has a monthly job that doesn't appear in any delivery.

**One step up.** A principal judges a vocabulary by what people start to say with it, and notices who has stopped talking. A director realises that she approved a tool that uses the oldest word in the house with another meaning, and that nobody from transmission was there when it was chosen. Saturday's confusion was bought a year earlier.

::: exercicio Write both messages again
Rewrite the 9.04 pm warning and the reply from transmission, so that the misunderstanding shows in less than a minute. Up to four sentences each.
:::
::: solucao
One version. Warning: "The **message** channel that takes adverts to transmission has stopped; the on-air signal isn't affected. No new advert has arrived since 8.58 pm. The 9.12 pm break may go out incomplete. Waldir, can you put that break together by hand, and how late can I leave it to tell you?" Reply: "Understood: the signal is on air, and the 9.12 pm adverts won't arrive on their own. I'll put the break together by hand from the afternoon schedule. I need Jussara's list by 9.09 pm."

**Marking, from 0 to 5.** The warning says which channel, and also what has **not** stopped (1). States the effect on the reader's work, with a time (1). Asks something that forces an answer with content (1). The reply repeats what was understood in other words (1) and states the action (1). "OK", "noted" and a thumbs-up score zero, because they look the same from someone who understood and from someone who didn't.
:::

## The right name helps you predict; the evidence is good and limited
Unger and Tichy watched pairs of people maintain a design, before and after they learned design patterns. One person explained the design, and then the two discussed the change. The result pointed to a more condensed explanation and a more balanced exchange when both knew the patterns [@unger2000]. The paper itself warns that this is not a controlled experiment. The pairs may have learned to talk better in the first session, and the differences in communication between people were large [@unger2000].

Prechelt and colleagues ran two controlled experiments with another question: does it help to write in the code, as comments, which pattern is in use? The programs had between 360 and 560 lines. A conservative analysis supported the claim that tasks related to the patterns were finished faster or with fewer errors when that information was there [@prechelt2002].

A third experiment used professionals from a software company in Munich, before and after a two-day course. They maintained small programs in two versions: with the pattern, or with a leaner solution that did only what was needed. In most of the nine tasks, the pattern helped or did no harm [@prechelt2001, p. 1-2]. The study's design is careful on a point that is often missing: it gives the solution without the pattern a chance to win.

None of these studies used integration patterns, queues or distributed systems. What they allow us to say is modest: names that were shared and written close to the design helped people understand small designs. To say that this lesson's four names reduce incidents would be inference without measurement.

# rodar
## Each piece has a shape: how many go in and how many come out
Ritter and colleagues classified the patterns in the literature by characteristics visible in the flow of control and of data. Two exist in all of them: **channel cardinality**, or how many channels go in and out, and **message cardinality**, or how many messages go in and out [@ritter2023, p. 4-5].

| Piece | Channels | Messages | Changes the body? | Needs to remember? |
|---|---|---|---|---|
| Channel | 1 to 1 | 1 to 1 | No | Stores, without interpreting |
| Content-based router | 1 to many, with a condition | 1 to 1 | No | No |
| Translator | 1 to 1 | 1 to 1 | Yes | No |
| Aggregator | 1 to 1 | Many to 1 | Creates another | Yes |
| Splitter | 1 to 1 | 1 to many | Creates others | No |

The rows for the router, translator, aggregator and splitter follow the study's classification. The channel's row and the last column are the lesson's own. Notice two findings. Only three patterns create new messages; the others pass on or alter the one received. And no pattern has many input channels and many output channels at once [@ritter2023, p. 5]. If your box receives from five places, decides and sends to seven, it is a composition, and it is worth opening.

Another count from the same study helps you to distrust heavy designs. There were 29 patterns that change the content, 40 that depend on a condition, 34 that ask for a program or complex expression and 36 with none of these characteristics [@ritter2023, p. 5-6]. A single pattern may combine characteristics, which is why the numbers don't add up to 166.

## The order of the pieces has a price, and the price can be worked out
The same group proposes an abstract cost for each piece, as a function of the size of the data. For a content-based router with $n$ output channels, the cost grows with the number of conditions evaluated, on average half of them [@ritter2023, p. 11-12]. For a sequence, the time is the sum. For two independent pieces in parallel, it is the longer of the two times, plus the cost of opening and closing the parallel section:

$$ L_{\text{seq}} = L_1 + L_2 \qquad L_{\text{par}} = \max(L_1, L_2) + L_{\text{copy}} + L_{\text{join}} + L_{\text{aggregate}} $$

This is the formula the authors use to decide whether it pays to run in parallel an enricher and a translator that don't depend on each other [@ritter2023, p. 11]. Parallel is not free. Run the comparison with invented times:

```python rodar
def sequence(a, b):
    return a + b


def parallel(a, b, extra):
    return max(a, b) + extra


for enrich, translate in [(40, 35), (40, 5), (4, 3)]:
    s, p = sequence(enrich, translate), parallel(enrich, translate, extra=6)
    print(
        f"{enrich:>2} and {translate:>2} ms: sequence {s}, parallel {p}, better: {'parallel' if p < s else 'sequence'}"
    )
```

Parallel wins when the smaller piece costs more than the extra: $\min(L_1, L_2) > L_{\text{extra}}$. The derivation fits on one line, because $L_1 + L_2 - \max(L_1, L_2) = \min(L_1, L_2)$. And there is a second price, which the clock doesn't show: the parallel design has more pieces to understand. The authors treat the complexity of the model as a separate objective, which may get worse while the time gets better [@ritter2023, p. 6, 11].

## What the sum changed in 902 real flows
The authors applied these rules to two catalogues from the same vendor: 275 flows from 2015 and 627 from 2017 [@ritter2023, p. 26]. Three results matter to a designer.

**Experts leave spare pieces behind.** On average, 1.47 pieces per flow could be removed from the 2015 catalogue and 2.72 from the 2017 one, without changing the result [@ritter2023, p. 27]. Two years of experience didn't reduce the excess.

**Parallel gained little.** The measured improvement reached 230 milliseconds per flow, on an average duration of 1.79 seconds. The sequences that could be made parallel were short: 2.3 pieces on average [@ritter2023, p. 27].

**The same design changes its answer with one detail.** In the example of the enricher and the translator, opening and closing the parallel section cost 0.017 seconds. With local data, the enricher took 0.005, and parallel lost. With a remote call, it took 0.021, and parallel won [@ritter2023, p. 28-29]. It is the condition on the minimum, with measured numbers.

The catalogues and the environment belong to one vendor, and several of the authors worked there. The proportions may not hold in your company. The method does: extract the flows, count, and only then decide.

## Filters in the right order: a best that can be proved
Many flows discard messages at more than one point: duplicates, closed accounts, zero amounts. If the filters don't depend on one another, the order doesn't change what is left. It changes the cost.

::: teorema Best order of independent filters
Take filters $1, \dots, n$, where filter $i$ costs $c_i > 0$ per message and lets through a fraction $s_i < 1$, independently of the others. The expected cost per message is lowest when the filters are in increasing order of
$$ \frac{c_i}{1 - s_i} $$
:::

::: demonstracao
The cost of an order is $\sum_j c_{(j)} \prod_{l < j} s_{(l)}$. Swap two neighbours, $i$ and $j$. What comes before doesn't change. What comes after doesn't either, because the product $s_i s_j$ is the same. Let $q > 0$ be the fraction that reaches the two. With $i$ in front, they cost $q(c_i + s_i c_j)$; with $j$ in front, $q(c_j + s_j c_i)$. The first is less than or equal when $c_i (1 - s_j) \le c_j (1 - s_i)$, that is, when $c_i/(1-s_i) \le c_j/(1-s_j)$. If an order isn't increasing in this ratio, there are two neighbours out of place, and swapping them doesn't raise the cost. Repeating this leads to the increasing order. If $q = 0$, the swap makes no difference.
:::

In words: put first the filter that discards most per unit of effort. An expensive filter that discards nearly everything may come before a cheap one that discards nothing.

```python rodar
from itertools import permutations

filters = {"duplicate": (4.0, 0.90), "closed account": (1.0, 0.95), "zero amount": (0.5, 0.60)}


def cost(order):
    total, arriving = 0.0, 1.0
    for name in order:
        c, passes = filters[name]
        total, arriving = total + arriving * c, arriving * passes
    return total


by_ratio = sorted(filters, key=lambda n: filters[n][0] / (1 - filters[n][1]))
best, worst = min(permutations(filters), key=cost), max(permutations(filters), key=cost)
print("by ratio:", by_ratio, f"{cost(by_ratio):.2f} ms")
print("trying them all:", list(best), f"{cost(best):.2f} ms; worst: {cost(worst):.2f} ms")
```

The best order depends on the fractions, and they change. A sale fills the input with new orders, and the duplicate filter stops discarding. Boehm and colleagues dealt with this problem in integration flows, which stay deployed for months. Instead of recalculating the plan from time to time, the system stores the **conditions** that make the current plan the best one, such as "this filter is more selective than the next", and recalculates only when one of them stops holding [@boehm2014, p. 8-9].

In experiments with 100 thousand runs, periodic review became as bad as no tuning at all when the workload changed a lot. Review by condition improved the total time by 40.0% in one plan and 60.4% in the other [@boehm2014, p. 23-24]. The data was synthetic, and the prototype belonged to the authors. The idea fits any system, even without an optimiser: **write next to the design the condition that justifies it**, and put an alert on it.

## The slowest piece decides the throughput, and visits count
Time is one measure. Throughput is another. One incoming message may pass several times through the same piece: an order with six items causes six translations. Let $V_i$ be the average number of visits to piece $i$ per incoming message, and $S_i$ the working time per visit. The product $D_i = V_i S_i$ is the piece's demand. The operational analysis of queueing networks, presented in the tutorial by Denning and Buzen, uses these measured quantities to bound throughput [@denning1978]. If each piece has a single worker, none can be busy for more than one unit of time per unit of time. So $X \cdot D_i \le 1$ for every piece $i$, and the throughput $X$ of the whole obeys

$$ X \le \frac{1}{\max_i V_i S_i} $$

```python rodar
pieces = {"splitter": (1, 4.0), "translator": (6, 1.5), "router": (6, 0.5), "aggregator": (6, 0.8)}
demand = {name: visits * ms for name, (visits, ms) in pieces.items()}
for name, d in demand.items():
    print(f"{name:<10} {d:.1f} ms per order")
worst = max(demand, key=demand.get)
print(f"Limit: {1000 / demand[worst]:.0f} orders per second, because of the {worst}")
```

The times are invented. The translator takes 1.5 ms, less than half the splitter's time, and is still the bottleneck, because it is visited six times. Whoever looks only at the time per call tunes the wrong piece. Notice too what is **not** in the limit: waiting. Close to it, the queue grows long before the sum reports a problem. The lesson [aula:little] deals with that relation.

Adding copies of the slow piece raises throughput and charges for it in order. Hohpe and Woolf present the single router as a guarantee that messages are handled in sequence and, on the next page, suggest routers in parallel against the bottleneck [@hohpewoolf2003, p. 80-81]. The two advantages don't come together: the book itself warns, when it discusses filters, that copies can change the order [@hohpewoolf2003, p. 74]. Kleppmann shows a less visible case. With several readers on the same queue, the crash of one makes its message come back later, behind another that was sent after it [@kleppmann2017, p. 446].

## Every hop can repeat, and the repeats multiply
Every passage between pieces is a delivery. Suppose each delivery has a chance $q$ of happening a second time, independently, and that no piece discards repeats. After $k$ hops, the average number of copies is $(1+q)^k$, because each copy that reaches a hop produces $1+q$ on average at the other end.

With $q = 0.02$ and four hops, an average of 1.082 copies arrive per message. With eight, 1.172. Independence is an assumption made by the lesson. In a real outage, many deliveries repeat together, and the average misleads even more. The design conclusion doesn't depend on the value of $q$: splitting into more pieces increases the number of places where a repeat can be born. The aggregator, at the end of the line, receives all of them.

The patterns book contradicts itself here, and it is worth knowing which page to trust. The introduction says that the receiver can count on a single copy [@hohpewoolf2003, p. xxxiii]. The pattern for a receiver that tolerates repeats undoes the promise: even reliable channels can deliver twice, for example when the acknowledgement is lost on the way [@hohpewoolf2003, p. 528]. Go with the second. What to do with the repeat belongs to [aula:idem].

# linhas
## When the router and the translator can swap places
In the lesson's program, the router comes before the translator. Could it come after? The answer depends on what the translation throws away.

::: teorema Swapping router and translator
Let $r: A \to C$ be a router and $t: A \to B$ a translator. There is a router $r': B \to C$, placed after the translation, with $r'(t(a)) = r(a)$ for every message $a$, if and only if
$$ t(a) = t(a') \implies r(a) = r(a') $$
for every pair of messages $a, a'$.
:::

::: demonstracao
**Forwards.** Suppose $r'$ exists and $t(a) = t(a')$. Then $r(a) = r'(t(a)) = r'(t(a')) = r(a')$.

**Backwards.** Assume the condition. For each $b$ that is the translation of some message, choose a message $a$ with $t(a) = b$ and define $r'(b) = r(a)$. The choice doesn't matter: any other $a'$ with $t(a') = b$ has $r(a') = r(a)$, by the condition. For each $b$ that translates nothing, define $r'(b)$ as you like. Then $r'(t(a)) = r(a)$ for every $a$.
:::

**The result is a general fact about functions**, applied here to messages. In words: you can route later only if the translation kept everything the route uses. In the lesson's program, the translator reduces each message to the pair `(batch, pence)`. The field `kind` disappears. A Pix payment of 2,000 pence and a slip of 2,000 pence in the same batch become the same pair. So routing by `kind` after the translation is impossible, not merely inconvenient.

How common is this? In a tiny world, you can count every case.

```python rodar
from itertools import product


def count(messages=range(4)):
    total = swappable = 0
    for t in product(range(2), repeat=4):
        for r in product(range(2), repeat=4):
            total += 1
            swappable += all(r[a] == r[b] for a in messages for b in messages if t[a] == t[b])
    return swappable, total


print("{} of {} pairs allow the order to be swapped".format(*count()))
```

With four possible messages, two translated formats and two channels, only 60 of the 256 pairs allow the swap. The number holds for this invented world and is no estimate of real systems. What matters is the direction: freedom to swap is a property to check, not the normal case.

There is a known remedy: copy the field that decides the route into the header, before translating. In symbols, replace $t$ with $t^+(a) = (r(a), t(a))$. Now messages with different routes have different translations, and the theorem's condition always holds. The price is one more field that somebody has to keep true.

```svg alt="Two paths. In the upper one, Pix and slip payments of 2000 pence go through a translator that erases the kind and come out equal, so the next router cannot tell where to send them. In the lower one, the label with the kind stays on the envelope and the router separates the two" legenda="Compare the two paths. Above, the translation erased the kind, and the two messages became equal. Below, the label stayed on the outside, and the router can still choose."
<svg viewBox="0 0 400 270"><rect width="400" height="270" rx="12" fill="#0f1419"/>
<text x="16" y="26" font-size="16" fill="#fb8b8b">The translation erased the kind</text>
<rect x="16" y="40" width="80" height="32" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="56" y="61" font-size="15" fill="#e6edf3" text-anchor="middle">pix 20</text>
<rect x="16" y="80" width="80" height="32" rx="6" fill="#17202c" stroke="#facc15"/><text x="56" y="101" font-size="15" fill="#e6edf3" text-anchor="middle">slip 2000</text>
<path d="M100 56 L128 70 M100 96 L128 82" stroke="#a9b7c6" stroke-width="2"/>
<rect x="130" y="58" width="84" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="172" y="81" font-size="15" fill="#34d399" text-anchor="middle">translate</text>
<path d="M216 70 L236 58 M216 82 L236 94" stroke="#a9b7c6" stroke-width="2"/>
<rect x="238" y="40" width="62" height="32" rx="6" fill="#17202c" stroke="#a9b7c6"/><text x="269" y="61" font-size="15" fill="#e6edf3" text-anchor="middle">2000</text>
<rect x="238" y="80" width="62" height="32" rx="6" fill="#17202c" stroke="#a9b7c6"/><text x="269" y="101" font-size="15" fill="#e6edf3" text-anchor="middle">2000</text>
<path d="M304 76 L330 76" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 4"/><circle cx="352" cy="76" r="19" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="352" y="83" font-size="20" fill="#fb8b8b" text-anchor="middle">?</text>
<path d="M16 132 H384" stroke="#2b3848"/>
<text x="16" y="158" font-size="16" fill="#34d399">The label stayed on the envelope</text>
<rect x="16" y="172" width="80" height="32" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="56" y="193" font-size="15" fill="#e6edf3" text-anchor="middle">pix 20</text>
<rect x="16" y="214" width="80" height="32" rx="6" fill="#17202c" stroke="#facc15"/><text x="56" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">slip 2000</text>
<path d="M100 188 L114 202 M100 230 L114 216" stroke="#a9b7c6" stroke-width="2"/>
<rect x="116" y="190" width="78" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="155" y="214" font-size="15" fill="#34d399" text-anchor="middle">translate</text>
<path d="M196 202 L208 188 M196 216 L208 230" stroke="#a9b7c6" stroke-width="2"/>
<rect x="210" y="172" width="98" height="32" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="259" y="193" font-size="15" fill="#e6edf3" text-anchor="middle">pix | 2000</text>
<rect x="210" y="214" width="98" height="32" rx="6" fill="#17202c" stroke="#facc15"/><text x="259" y="235" font-size="15" fill="#e6edf3" text-anchor="middle">slip | 2000</text>
<path d="M312 188 H336 M312 230 H336" stroke="#a9b7c6" stroke-width="2"/>
<text x="344" y="193" font-size="15" fill="#6aaeff">pix</text><text x="344" y="235" font-size="15" fill="#facc15">slip</text></svg>
```

## How much you get wrong by routing too late
The swap theorem answers yes or no. In practice, someone will say that it "nearly always works". That "nearly" can be measured. Suppose messages appear with known probability, and let $P(b, c)$ be the probability that the translation is $b$ and the correct route is $c$.

::: teorema Minimum error of the late router
Among all routers that see only the translated message, the smallest probability of a wrong route is
$$ e^{*} = 1 - \sum_b \max_c P(b, c) $$
It is zero if and only if the condition of the swap theorem holds for the messages of positive probability.
:::

::: demonstracao
A late router chooses, for each $b$, a route $r'(b)$. It is right with probability $\sum_b P(b, r'(b))$. Each term is at most $\max_c P(b, c)$, and choosing the most probable route reaches that maximum in all of them at once. This gives the formula. The error is zero when, for each $b$, a single route has positive probability. That is the theorem's condition: equal translations, equal routes.
:::

```python rodar
arrivals = {("pix", 2000): 0.30, ("slip", 2000): 0.20, ("pix", 1050): 0.40, ("slip", 990): 0.10}
by_amount = {}
for (kind, pence), p in arrivals.items():
    by_amount.setdefault(pence, {})[kind] = p
error = 1 - sum(max(routes.values()) for routes in by_amount.values())
print(f"The best possible router after the translation is wrong {error:.0%} of the time")
```

With these invented frequencies, not even the best possible router is wrong less than 20% of the time. No gifted programmer, no cleverer rule and no trained model improves on that, because the information is no longer there. It is the same reasoning as the classifier that picks the most probable class. When a team asks for "a smarter router", it is worth asking first which field was erased, and by whom.

## Why the aggregator cannot be a function
The short lesson says the aggregator needs memory. This can be proved, and the proof says how much memory.

::: teorema The aggregator needs state
No piece that decides its output by looking only at the current message can announce, when the second part arrives, that a two-part batch is complete, if the parts may arrive in any order.
:::

::: demonstracao
Let $a$ and $b$ be the parts of the batch. If the order is $a, b$, the piece must stay silent at $a$ and speak at $b$. If it is $b, a$, it must stay silent at $b$. The decision at $b$ depends on $b$ alone, so it is the same in both cases. The piece would have to speak and stay silent. Contradiction.
:::

::: teorema How much state
With $n$ batches open at the same time, each with two parts, any correct aggregator needs at least $n$ bits of memory.
:::

::: demonstracao
Consider the moments at which each batch has received no part or one part. Each moment corresponds to a subset $S$ of the batches: those that already have one. There are $2^n$ subsets. Suppose two different subsets, $S$ and $S'$, take the aggregator to the same memory. Some batch $x$ is in one and not in the other. Now send a part of $x$, the one that is missing in the case where $x$ already has one. In the first case, the aggregator must close $x$; in the second, it must not. With the same memory and the same message, it does the same thing in both. One of the cases comes out wrong. So $2^n$ different memories are needed, or $n$ bits.
:::

**The practical consequence** isn't in the number of bits, which is small. It is in the $n$: memory grows with the batches that are **open**, not with the total that has gone by. If some batches never close, $n$ only goes up. That is why the aggregator's deadline, the subject of the lesson [aula:tradutor], is also a control on memory.

## Splitting and joining cancel out only with three items in the header
An order with several items goes through a splitter and comes back through an aggregator. We want joining to undo splitting: $\text{join}(\text{split}(m)) = m$. The 2002 paper already said to put a sequence number and the total in each part [@hohpe2002, p. 12-13]. You can show that each item has a role by removing them one at a time.

- **Without the identifier of the set**, parts of two orders get mixed. The orders $\{x, y\}$ and $\{z, w\}$ produce the same four parts as $\{x, z\}$ and $\{y, w\}$.
- **Without the total**, the aggregator can't tell a complete order of two items from an order of three with one running late.
- **Without the position**, it can't tell $[x, y]$ from $[y, x]$, nor a repeated part from two equal parts, such as two identical items in the same order.

With all three, the reconstruction works for any order of arrival and any repetition: store each part in its position, ignore a position that is already taken, and close when positions 1 to the total are full. One case remains that the header doesn't solve: the part that never arrives. For that you need a deadline.

In the short lesson, the total was written into the program: "of 2 parts". That works while every batch has a Pix payment and a slip. On the day a batch comes with Pix alone, the program will wait for ever for a part that doesn't exist. The total has to come from whoever created the batch.

The book is less demanding than the list above. It recommends that each part point to the original message, treats numbering as useful in some cases and, in one example, leaves the position out because the order of the items doesn't matter there [@hohpewoolf2003, p. 262-263]. The list shows what that saving costs. With no number on each part, one item delivered twice and two identical items look the same. If order doesn't matter, drop the order, and keep an identifier on every part.

## A flow can become a machine that you explore completely
Prose and drawings don't answer "can this flow deliver twice?". A formal model does. The one most used for integrations is the **Petri net**.

::: definicao Petri net
A net has **places**, which hold tokens, and **transitions**, which move them. A transition may fire when there is a token in every one of its input places. When it fires, it consumes those tokens and puts tokens in the output places. The distribution of tokens at a given instant is called a **marking**. What the net can do is the set of markings that can be reached from the first one.
:::

The channel becomes a place, the message becomes a token, the piece becomes a transition. The aggregator stands out: it is a transition with several input places, which fires only when all of them have a token. In **coloured** nets, each token carries data.

```svg alt="Two nets. In the upper one, the aggregator has two input places; only the Pix one has a token, and the bar doesn't fire. In the lower one, the faulty router has fired and put a token in each company" legenda="A circle is a place, a bar is a transition, a yellow dot is a token. Above, the bar waits for the second token. Below, one token went in and two came out."
<svg viewBox="0 0 400 250"><rect width="400" height="250" rx="12" fill="#0f1419"/>
<text x="16" y="26" font-size="16" fill="#34d399">Aggregator: waits for both tokens</text>
<circle cx="60" cy="62" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="60" cy="62" r="7" fill="#facc15"/>
<circle cx="60" cy="112" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/>
<path d="M82 66 L186 82 M82 108 L186 92" stroke="#a9b7c6" stroke-width="2"/>
<rect x="188" y="58" width="14" height="58" fill="#a9b7c6"/><path d="M204 87 H286" stroke="#a9b7c6" stroke-width="2"/><path d="M286 81 L296 87 L286 93 Z" fill="#a9b7c6"/>
<circle cx="318" cy="87" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/>
<text x="92" y="58" font-size="15" fill="#e6edf3">pix</text><text x="92" y="128" font-size="15" fill="#fb8b8b">slip missing</text><text x="212" y="124" font-size="15" fill="#a9b7c6">doesn't fire</text>
<path d="M16 150 H384" stroke="#2b3848"/>
<text x="16" y="174" font-size="16" fill="#fb8b8b">Bad router: one went in, two came out</text>
<circle cx="60" cy="212" r="20" fill="#17202c" stroke="#6aaeff" stroke-width="2"/>
<path d="M82 212 H150" stroke="#a9b7c6" stroke-width="2"/><rect x="152" y="186" width="14" height="52" fill="#a9b7c6"/>
<path d="M168 204 L238 194 M168 220 L238 226" stroke="#a9b7c6" stroke-width="2"/>
<circle cx="258" cy="192" r="16" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="258" cy="192" r="7" fill="#facc15"/>
<circle cx="258" cy="230" r="16" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="258" cy="230" r="7" fill="#facc15"/>
<text x="284" y="197" font-size="15" fill="#e6edf3">company 1</text><text x="284" y="235" font-size="15" fill="#e6edf3">company 2</text></svg>
```

Ritter and colleagues show a router that looks right and isn't. Its two output conditions accept the same value, and the message leaves through both channels. Their example: two companies receive a payment request that was meant for only one [@ritter2021, p. 18-19]. The program below explores every marking of three small nets.

```python rodar
def explore(net, start):
    seen, queue, finals = {start}, [start], set()
    while queue:
        marking = queue.pop()
        fired = False
        for takes, puts in net.values():
            rest = list(marking)
            if all(rest.count(x) >= takes.count(x) for x in takes):
                fired = True
                for x in takes:
                    rest.remove(x)
                new = tuple(sorted(rest + list(puts)))
                if new not in seen:
                    seen.add(new)
                    queue.append(new)
        if not fired:
            finals.add(marking)
    return len(seen), sorted(finals)


sequence = {"enrich": (["in"], ["middle"]), "translate": (["middle"], ["out"])}
parallel = {
    "copy": (["in"], ["a", "b"]),
    "enrich": (["a"], ["a2"]),
    "translate": (["b"], ["b2"]),
    "join": (["a2", "b2"], ["out"]),
}
bad_router = {"route": (["in"], ["company1", "company2"])}

for name, net in [("sequence", sequence), ("parallel", parallel), ("bad router", bad_router)]:
    print(name, explore(net, ("in",)))
```

The sequence and the parallel version end in the same marking, one token at the output, although the parallel one goes through more states on the way. The bad router ends with two tokens. Nobody had to run the system to find out.

## When two flows are the same flow
Replacing a sequence with a parallel section is safe only if an outside observer can't notice. The formal idea is called **bisimulation**. Two systems are bisimilar when each step of one can be imitated by the other, in such a way that the two can go on imitating each other afterwards. Comparing only the final result is weaker: two systems may have the same possible endings, while one of them gets stuck midway in a choice that the other would still leave open.

The 2023 work defines a version that ignores the age of messages and looks at the outputs. It proves that each optimisation rule it proposes links flows that are equivalent in this sense [@ritter2023, p. 24-26]. The proof rests on two ideas you can use without the formalism.

- **Local equivalence becomes global.** The relation is preserved by composition, so the swap can be proved on the altered part alone [@ritter2023, p. 25]. That is what allows you to review a change without rereading the whole flow.
- **An external effect withdraws the licence.** Replacing a sequence with a parallel section requires pieces with no side effects [@ritter2023, p. 26]. If the enricher records a lookup in an audit system, the order has become visible to someone, and the two flows are no longer the same.

Notice what the theorem does **not** cover. Ignoring the age of messages means that a flow ten times slower is "equivalent". The aggregator's deadline lies outside the guarantee, and that is where a swap that is correct on paper may change the result.

## What a machine can decide by itself
If the model is a net, you can ask a program: is there a path to the bad state? For nets with data and time, in general there is no guarantee of an answer. Ritter and colleagues show that the question is decidable under two conditions: the number of tokens is bounded, and the net does no arithmetic at its outputs [@ritter2021, p. 5, 8]. The proof is presented as a sketch, resting on earlier results.

The conditions say something about your design. "Bounded number" is the queue with a maximum size. A channel without a limit, besides being dangerous in production, falls outside what can be verified.

The survey also shows what older nets couldn't reach. Of the 166 patterns, 139 were relevant to formalise. Eleven call for time, 49 for external resources and 28 for exception handling [@ritter2021, p. 3-4]. Only one stayed outside the proposed model: the dynamic router, whose channels appear and vanish while the system is running [@ritter2021, p. 15].

## The contract between two pieces
Composing pieces requires that the output of one can serve as the input of the next. Ritter and colleagues write this as a contract: each pattern declares what it demands of what arrives and what it promises in what leaves, including whether the message is signed, encrypted or encoded. The graph is accepted only if neighbouring contracts match [@ritter2023, p. 9-10]. An earlier study, by Fahland and Gierds, already translated each pattern into a coloured Petri net, a model in which tokens carrying data move through places and transitions. The aim was to simulate performance, complete the control flow and find errors in designs that, until then, existed only as informal descriptions [@fahland2013].

The two proposals differ in what they cover. The comparison made by Ritter's group says that the 2013 model handles the flow of control and data, but not time, database transactions or exceptions; that is why they extended another kind of net [@ritter2023, p. 9]. Those who made the comparison are also those who propose the alternative, which calls for careful reading. Even so, the point can be checked on the aggregator: without time, there is no way to model the deadline.

You don't need a Petri net to use the idea. A table with three columns per piece already prevents the failure in this lesson's broken example:

| Piece | Demands at the input | Promises at the output |
|---|---|---|
| Router | `kind` present | The same message, on one channel per kind |
| Pix translator | `amount` in pounds, text with a decimal point | `(batch, pence)`, whole number |
| Slip translator | `pence`, whole number | `(batch, pence)`, whole number |
| Aggregator | `(batch, pence)`, whole number, one format only | Total in pence and number of parts |

Connecting the Pix channel straight to the aggregator breaks the last row. The table shows the error before the first payment.

## Languages of their own: what is gained and what is still missing
Some teams write integrations in a language made for the purpose. Apache Camel names routes and patterns in code. Guaraná, from the group at Unijuí, a university in southern Brazil, separates applications, processes, tasks and *slots*, which are the internal channels [@klein2014, p. 315]. The gain is reading the design in the program itself.

A language with names is not yet a language with meaning. The group itself acknowledges that Guaraná had a notation and no formal semantics. So there was no way to verify whether the error-detection rules written by the team covered every possible failure [@klein2014, p. 314-315]. The 2014 paper takes the first step, the syntax in Z notation, and leaves the rest as future work. The following year, the group translated the models into stochastic Petri nets, to simulate the solution from its design, without building it [@roosfrantz2015, p. 87-88].

The two groups took a similar road: name, notation, model that runs. Your team may stop at the second. It only needs to know that it stopped.

# quebre
## Adding before translating cannot be repaired afterwards
The broken program added 10.50 pounds to 2,000 pence. Someone may suggest repairing the total at the end, with a correction factor. No such factor exists.

::: teorema The mixed sum loses the information
Let $x_i$ be the true amount from source $i$, and $c_i \neq 0$ the factor of its unit, so that $c_i x_i$ is what arrives. There is a function $g$ with $g\left(\sum_i c_i x_i\right) = \sum_i x_i$ for all amounts if and only if all the $c_i$ are equal.
:::

::: demonstracao
If they are all $c$, use $g(s) = s / c$. Now suppose $c_1 \neq c_2$. In the first case, source 1 sends $x_1 = 1/c_1$ and the others send zero: the sum received is 1, and the true one is $1/c_1$. In the second, only source 2 sends, with $x_2 = 1/c_2$: the sum received is also 1, and the true one is $1/c_2$. The function $g$ would have to return two values for the same input.
:::

**With pounds and pence**, the total 2,010.5 may be 10.50 pounds plus 2,000 pence or 2,010 pounds plus half a penny. Both produce the same number. A process that kept only the total has no way back. Hence the rule of keeping the original message until the end of the process, as well as the translated one.

## A change should touch few pieces; check with a table
The promise of the four pieces is that every change has an address. You can test the promise on paper, before any code exists. Write the likely changes in the rows and mark what each one forces you to alter.

| Change | Channel | Router | Translator | Aggregator |
|---|---|---|---|---|
| The slip starts to come in another format | No | No | The slip's only | No |
| A third source appears | A new one | One route | A new one | Only if the total changes |
| A batch starts to have three parts | No | No | No | Yes |
| Pix starts to come from another server | Address | No | No | No |
| The amount starts to carry a currency | No | No | All | Yes, so as not to add currencies |

The first four rows touch few places. The last touches nearly everything, and that is information: the unit of money is an agreement between all the pieces, and no division hides it. When a common change in your company looks like the last row, the boundary between the pieces is in the wrong place, or the matter calls for a versioned contract. The table is reasoning, not measurement: it depends on your having imagined the right changes.

## The four names say nothing about errors
Hohpe himself points out the gap. Asked what he would do differently, he says the book included little about error handling, apart from the dead letter channel, and asks what happens after the bad message gets there. An answer would call for a larger vocabulary, one that included state [@zimmermann2016, p. 14]. Woolf points out another: he would have liked to separate transport concepts better from integration concepts, because many patterns also hold without a queue [@zimmermann2016, p. 14].

The gap shows up in daily work. Laigner and colleagues started from more than 8,000 public questions about events in microservices and examined 628 by hand. They found difficulties throughout the life cycle of an event, from queueing to processing, and concluded that retries bring duplicates that the application has to handle by itself [@laigner2024, p. 24]. They also reported that developers find no principled way to model events while weighing performance against decoupling [@laigner2024, p. 27].

::: limite What a collection of questions shows
Questions on a forum show where people get stuck, not how often systems fail. Those who solved the problem alone didn't ask. The authors acknowledge the risk of bias in the source and argue that the variety of scenarios partly makes up for it [@laigner2024, p. 34].
:::

## What twenty experts didn't mention
Ritter and Holzleitner asked 20 integration experts what the tasks of an adapter are, the piece that connects a system to the channel. All of them named connection, protocol and transport security. **Fewer than half** named exception handling [@ritterh2015, p. 4]. Most didn't mention idempotence or reordering by name: they saw them as part of "quality of service".

These are twenty people, surveyed by authors from a vendor, and not all of them answered everything. The finding agrees with the gap Hohpe pointed out in the book: the vocabulary is rich for the happy path and poor for failure. What has no name tends not to be remembered in a review.

The same study examined 151 Camel components. A hundred and eight could receive and send; 33 only sent; 10 only received. In 52, receiving meant asking from time to time [@ritterh2015, p. 2-3]. "Connected by messages" may be, on the inside, a repeated query, with the delay that brings. Ask which one is yours.

The participants also rejected diagrams in which the destination appears only as a name written in two boxes, with no line between them. They found the connection too implicit [@ritterh2015, p. 6]. It holds for your whiteboard: draw the channel.

## The evidence for patterns in general is weaker than people say
Zhang and Budgen looked for studies of the 23 patterns in the best-known book on object-oriented design. From 611 candidate papers, up to the end of 2009, 10 remained, with 11 experiments. They added seven experience reports. The abstract's conclusion is direct: they could not find firm support for any of the claims made for patterns in general, although there was some support for their usefulness on specific points [@zhang2012].

This doesn't contradict the experiments by Prechelt and colleagues, cited earlier. One study may show that documenting the pattern helped in two small programs, while the sum of the studies is still too little for a general claim. For **integration** patterns, this lesson found no equivalent review in the searches it made. Treat the choice of four pieces as a design hypothesis: write down which change you expect to make cheap and, six months later, check whether it is.

## The good name on a piece that does something else
Four deviations appear when you compare the name with the behaviour.

- **The router that calculates.** It reads the amount, looks up the credit limit and chooses the "approved" queue. The business decision now lives in a place with no owner, no test for the rule and no history.
- **The translator that looks things up.** It fetches the name of the city from another service. When that service goes down, translation stops, and the team looks for the fault in the format.
- **The aggregator that nobody closes.** It has a list of parts and no deadline. It works in testing, because in testing everything arrives.
- **The channel that understands too much.** A central tool validates, transforms, enriches and decides. The channel loses the minimal semantics that the authors of the Information Bus defended [@oki1993], and every change goes through a single team.

## Using messages where they get in the way
In 1995, Gray wrote a critical note on queueing systems. A request with a reply, when it goes through a queue, becomes three transactions: put the request in the queue; take it out, process it and queue the reply; take out the reply. This decouples client and server. It also makes it impossible to wrap a conversation of several steps in a single transaction [@gray1995, p. 4]. The paper doesn't condemn queues: it says they are good for workflow, disconnected operation and replication.

Twenty years later, the authors of the pattern book reach neighbouring points by opposite paths. Woolf complains of people who never consider messages and connect everything with synchronous calls, which he finds brittle. Hohpe worries about people who want to solve every problem with messages, and recommends a synchronous protocol when the answer must come quickly [@zimmermann2016, p. 16]. Both are right under different conditions: the question is whether the sender can carry on without the reply.

::: debate Integrate through services or through data?
Kaneshima compared, in a master's dissertation at the University of São Paulo, integration through shared access to data and integration through web services, with a literature review and an experimental study of development time and code produced. The abstract concludes that both are used successfully and have advantages and disadvantages to weigh, and proposes five patterns of its own [@kaneshima2012]. Hohpe and Woolf's catalogue starts with the message at the heart of things. The Brazilian work is a reminder that the earlier question, whether there should be a message at all, is also a design question.
:::

# agora
## From naming to proving
::: exercicio Give it a name
Say which of the four pieces does each job: (a) waits for the three signatures on a contract; (b) sends orders from the North to one depot and from the South to another; (c) replaces "Y/N" with true or false; (d) keeps notices while the invoicing system is down.
:::
::: solucao
(a) Aggregator: it remembers who has signed. (b) Router: it chooses the destination and doesn't alter the order. (c) Translator: it changes the form and preserves the meaning. (d) Channel: it stores without interpreting.
:::

::: exercicio The hidden piece
A component receives orders with several items, creates one message per item, sends each to the right warehouse and returns a summary of the order. How many pieces are there, and which of them needs memory?
:::
::: solucao
Three: a splitter, which creates the item messages; a router, which chooses the warehouse; and an aggregator, which builds the summary. Only the aggregator has to remember. The splitter should write the order number and the total number of items on each item, so that the aggregator knows when it has finished. The 2002 paper shows this same composition for an order whose items are checked in different inventories [@hohpe2002, p. 15-16].
:::

::: exercicio Swap the order
A router separates payments by country. The translator produces `(account, pence)`. Account numbers begin with the country code. Is it possible to route after translating? And if the code isn't in the account number?
:::
::: solucao
In the first case, yes. Two messages with the same translation have the same account, therefore the same country, and the theorem's condition holds. The new router reads the code in the account number. In the second, in general no: if two messages from different countries can have the same account and the same amount, the translation makes them equal. Copy the country into the header before translating. Even when the swap is possible, it creates a new dependency: the route now depends on how accounts are numbered.
:::

::: exercicio Is parallel worth it?
An enricher takes 30 ms and a translator takes 12 ms, with no dependency between them. Copying, joining and aggregating cost 9 ms in total. How much is gained? At what extra cost does the gain disappear?
:::
::: solucao
In sequence, 42 ms. In parallel, $\max(30, 12) + 9 = 39$ ms. The gain is 3 ms. It disappears when the extra reaches 12 ms, the time of the smaller piece. With a gain of 7%, and three more pieces to operate, the reasonable choice is to stay with the sequence, unless those 3 ms decide something.
:::

::: exercicio Reorder the filters
A flow has three independent filters. The fraud check costs 30 ms and lets through 98%. The customer check costs 5 ms and lets through 70%. The format check costs 1 ms and lets through 95%. What is the best order? Which change in the business would reverse it?
:::
::: solucao
The ratios $c/(1-s)$ are: fraud, $30/0.02 = 1500$; customer, $5/0.30 \approx 16.7$; format, $1/0.05 = 20$. The order is customer, format, fraud. The cost is $5 + 0.70 \cdot 1 + 0.70 \cdot 0.95 \cdot 30 = 25.65$ ms per message. With fraud in front, it would be more than 35 ms.

Format and customer are close: if customer data improves and the check lets through 80%, its ratio goes to 25, and the two change places. There is a catch. The customer check has to read the message; if an invalid format makes it fail, the filters are **not** independent, and format comes first out of necessity. The theorem holds only with its hypothesis.
:::

::: exercicio Where is the bottleneck?
A file of 200 lines comes in every hour from each of 50 shops. The splitter takes 300 ms per file. The translator takes 40 ms per line. The aggregator takes 10 ms per line. Each piece has one worker. What is the limit in files per hour? How many translation workers do the 50 shops need?
:::
::: solucao
The demands per file are 0.3 s at the splitter, $200 \times 0.04 = 8$ s at the translator and $200 \times 0.01 = 2$ s at the aggregator. The limit is $3600 / 8 = 450$ files per hour. As 50 arrive, one worker is enough, busy $50 \times 8 / 3600 \approx 11\%$ of the time.

That is the average. If the 50 shops all send at six o'clock sharp, there are 400 seconds of translation for one worker, and the last shop waits more than six minutes. The hourly average hid the peak. Ask about the shape of the arrivals before saying there is capacity to spare.
:::

::: exercicio Same ending, different flows
Flow A first chooses between two channels and then waits for confirmation from the chosen channel. Flow B waits for the first confirmation from either of the two. The possible endings are the same: confirmed by 1, or confirmed by 2. Show a situation in which A gets stuck and B doesn't. What does this say about testing only the result?
:::
::: solucao
Suppose channel 1 is down. If A chose channel 1, it waits for ever. B receives the confirmation from 2 and carries on. The **possible** endings are the same, but A may reach a state in which one of them can no longer be reached.

The two are not bisimilar. After the choice, A responds only to "confirm 1", and B still responds to both. A test that compares results when everything works approves both. To separate them, the test has to bring down a channel **in the middle** of the flow. That is the argument for rehearsing failures in intermediate states, and not only at the start.
:::

::: exercicio What it costs to distrust delivery
This one would fit in a qualifying examination. Each of $n$ open batches has $p$ distinct parts. Compare the minimum memory of an aggregator in two worlds: (a) each part arrives at most once, and it only has to announce completeness; (b) the same part may arrive several times. How many states per batch are needed while the batch is incomplete?
:::
::: solucao
**(a)** What remains to be done depends only on how many parts are missing. Different states are needed for $0, 1, \dots, p-1$ parts received: if two counts $i < j$ shared a memory, send $p - j$ parts that haven't yet arrived in either case. They exist, because at least $p - j$ are missing in both, and we can choose the second set to contain the first. With $j$, the batch closes; with $i$, it doesn't. Counting is sufficient. That gives $p$ states per batch, and $n \log_2 p$ bits.

**(b)** Now it matters **which** parts have arrived. Let $S \neq S'$ be two proper subsets of the parts. Without loss of generality, there is a part $x$ in $S$ and not in $S'$. Send every part except $x$. Repeats are allowed in this world. In case $S$, the batch becomes complete at some point; in case $S'$, $x$ is missing, and it can't close. So $S$ and $S'$ require different memories. That gives $2^p - 1$ states per incomplete batch, and $n \log_2(2^p - 1)$ bits, nearly $np$.

For $p = 2$, the difference is from 2 to 3 states. For $p = 50$, it is from 50 to about $10^{15}$: from 6 bits to 50 bits per batch. Counting envelopes is right only in world (a). As repeated delivery is the normal case in messaging, store the identity of the parts. It is the fault that the lesson [aula:tradutor] repairs with a set of sources.
:::

## A research plan that fits in two weeks
**Question.** Does agreeing on the four names before a design review change the number of faults the group finds?

**Design.** Prepare two fictional designs with five faults each, such as adding before translating or an aggregator with no deadline. Form pairs. Half receive a page with the four definitions; the other half receive a neutral text of the same length. In the second round, swap them. **Measure.** Faults found in twenty minutes and names used for each piece. **Threats.** Reviewers learn between rounds, as Unger and Tichy warned [@unger2000]; so vary the order of the designs between pairs. Twelve pairs don't prove a small effect. Publish the interval, not only the mean.

# lembrar
## Four names cover the happy path
The sentence in the short lesson, that four names describe almost every exchange, holds for the path on which everything arrives. To operate the system you need others: the receiver that tolerates repetition, the channel for what failed, the record that follows the message from end to end. The count of 166 patterns [@ritter2023, p. 2] shows that the vocabulary has grown. Nobody holds a conversation with 166 words. The practical way out is a small core, agreed in writing, and a place to look up the rest.

```svg alt="A target with three rings. In the middle, channel, router, translator and aggregator. In the middle ring, error, repeat, deadline and trace. In the outer ring, 166 catalogued patterns to look up" legenda="Read from the inside out. The middle is what everyone speaks. The next ring is what you need to operate. The outer one is for looking things up."
<svg viewBox="0 0 400 290"><rect width="400" height="290" rx="12" fill="#0f1419"/>
<ellipse cx="200" cy="146" rx="188" ry="134" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/>
<ellipse cx="200" cy="154" rx="150" ry="100" fill="#0f1419" stroke="#facc15" stroke-width="2"/>
<ellipse cx="200" cy="154" rx="98" ry="54" fill="#17202c" stroke="#34d399" stroke-width="3"/>
<text x="200" y="42" font-size="15" fill="#c084fc" text-anchor="middle">166 on the shelf</text>
<text x="200" y="80" font-size="15" fill="#facc15" text-anchor="middle">error and repeat</text>
<text x="200" y="236" font-size="15" fill="#facc15" text-anchor="middle">deadline and trace</text>
<text x="200" y="140" font-size="16" fill="#e6edf3" text-anchor="middle">channel, router,</text>
<text x="200" y="162" font-size="16" fill="#e6edf3" text-anchor="middle">translator,</text>
<text x="200" y="184" font-size="16" fill="#e6edf3" text-anchor="middle">aggregator</text></svg>
```

## What practice confirms and what it corrects
Vale and colleagues interviewed nine professionals about 14 microservice patterns. Many of the trade-offs they reported matched each pattern's documentation. But 14 gains and 6 pains came up that the documentation consulted didn't contain [@vale2022, p. 8]. Nine interviews don't measure frequency. They show that a pattern's description is a starting point, and that a team should write down what it paid itself.

In the opposite direction, some take the name all the way to a model that runs, such as the groups of Ritter and of Unijuí. The vocabulary leaves the whiteboard and begins to be checked. The gain is that the design doesn't grow old far from the code. The risk is the one Hohpe raised: treating advice with a context as a part from the shelf.

## Open problems
::: aberto Checking a whole composition, with time and failure
Ritter's thesis proposes formal foundations for the patterns and their compositions, because informal descriptions don't support guarantees of correctness [@ritter2019tese]. The 2023 work proves rules one by one and warns that it doesn't expect a procedure to decide the correctness of any rule whatever [@ritter2023, p. 26]. Its equivalence ignores time. **Question:** which optimisations remain correct when there is an aggregator with a deadline at the end of the flow? **How to investigate:** add the deadline to the program that explores markings, with discrete times, and look for swaps that change the set of parts arriving in time. **Threat:** discrete time and small flows may hide cases. **What would change the conclusion:** a class of flows in which the deadline never interferes would allow the current rules to be applied without fear.
:::

::: aberto Does an integration vocabulary improve decisions?
The review by Zhang and Budgen found little evidence for design patterns [@zhang2012], and the studies of communication and documentation used small programs [@unger2000; @prechelt2002]. **Question:** do teams that name their integration pieces make fewer mistakes when changing a flow? **Method:** an experiment with professionals, in which the same change is requested on the same flow, with and without names and contracts in the design. **Measure:** pieces altered needlessly and faults left behind. **Threat:** a design with names also tends to be better written; the two texts need the same quality. **What would change the conclusion:** a null result with a sufficient sample would suggest that the gain comes from the contract, not from the name.
:::

::: aberto How formats evolve between many teams
Laigner and colleagues describe systematic support for changes to event schemas as an open problem in practice [@laigner2024, p. 27]. **Question:** which format changes can a translator absorb on its own, and which require a conversation between teams? **Data:** the history of schemas in public repositories, with each change classified by the condition of the swap theorem, that is, by whether information was lost. **Threat:** public repositories don't represent a company's internal systems.
:::

::: aberto A vocabulary for errors
The authors of the catalogue acknowledge that describing error strategies would require names for state and conversation [@zimmermann2016, p. 14]. Hohpe also sees patterns still to be collected in stateful conversations, workflows and events [@zimmermann2016, p. 17]. **Possible method:** read public incident reports and note which words teams invented for what had no name. **What would change the conclusion:** if a few words were enough for nearly all the reports, this lesson's core could grow a little and cover a great deal more.
:::
