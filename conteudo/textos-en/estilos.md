# ideia
## A style is a family of systems, and rules define the family
The first pass compared three cuts of the same shop. The number of units is a visible part of a style, and not the most important one. Two systems can both have a single unit and follow opposite styles. One is divided into layers. The other is a central database with several programs around it.

In 1993, David Garlan and Mary Shaw gave the definition that the rest of the field still uses. A style settles three things [@garlan1994, p. 6]:

::: definicao Architectural style
1. a **vocabulary of components**, the kinds of part that may appear;
2. a **vocabulary of connectors**, the permitted ways for one part to talk to another;
3. a set of **constraints** on how the parts combine, for example "no arrow goes back".

A system *follows* the style when it uses only that vocabulary and obeys every constraint.
:::

Connector is the word that gets lost most often in conversation. A function call, a message in a queue, a shared table and a file left in a folder are all connectors. In most whiteboard drawings, they all become the same arrow.

Garlan and Shaw's text circulates in two versions: a book chapter, from 1993, and a technical report from Carnegie Mellon University, from January 1994, open to anyone. The pages cited here are those of the report.

## Three definitions, three jobs
The definition above is not the only one. The difference between the three most cited changes what you do with a catalogue.

**Dewayne Perry and Alexander Wolf** had written a year earlier. For them, architecture is made of elements, form and **rationale**: the reason for each choice is part of it [@perry1992, p. 40]. A style is what you abstract from several concrete architectures. It holds important decisions and serves two purposes: constraining the design and coordinating the people who design. There is no hard line between style and architecture. One person's architecture can be another's style [@perry1992, p. 45].

**Garlan and Shaw** left the rationale out and kept what can be seen in the drawing: parts, links and rules. In exchange, they gained something that can be compared and checked.

**Roy Fielding**, in the doctoral thesis of 2000 in which he described the style of the web, went one step further. A style is a coordinated set of constraints. Constraints **induce properties**: you add a rule, and the system gains or loses something. So a catalogue ought to be organised by the properties each style induces, and not by the shape of the drawing [@fielding2000, sections 1.5 and 3.1].

His criticism of earlier catalogues fits into one sentence: nobody builds software in order to obtain a shape. A classification by shape does not help anyone find the style that meets a need [@fielding2000, section 3.8]. The target was the classification by Mary Shaw and Paul Clements, from 1997, which placed styles on a map of control and data, with fifteen rules of thumb for choosing [@shaw1997, p. 10 and 11].

The three serve different moments. To **talk**, use Garlan and Shaw. To **choose**, use Fielding. To **review the choice three years from now**, use Perry and Wolf, because the rationale is what will have gone missing.

```svg alt="Timeline: 1972 Parnas; 1992 Perry and Wolf; 1993 Garlan and Shaw; 1995 parts that do not fit; 1996 Alexander; 2000 Fielding; 2020 the review of 232 studies" legenda="From top to bottom. The idea starts as a question about change, becomes a catalogue and only later looks for measurement. The years are those of the works cited."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M66 20V252" stroke="#3b4757" stroke-width="3"/><text x="52" y="31" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">1972</text><circle cx="66" cy="26" r="7" fill="#a9b7c6"/><text x="82" y="31" font-size="15" text-anchor="start" fill="#e6edf3">Parnas: hide the decision</text><text x="52" y="68" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1992</text><circle cx="66" cy="63" r="7" fill="#6aaeff"/><text x="82" y="68" font-size="15" text-anchor="start" fill="#e6edf3">Perry and Wolf: elements, form, rationale</text><text x="52" y="105" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">1993</text><circle cx="66" cy="100" r="7" fill="#facc15"/><text x="82" y="105" font-size="15" text-anchor="start" fill="#e6edf3">Garlan and Shaw: the catalogue</text><text x="52" y="142" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">1995</text><circle cx="66" cy="137" r="7" fill="#fb8b8b"/><text x="82" y="142" font-size="15" text-anchor="start" fill="#e6edf3">Garlan: parts that do not fit</text><text x="52" y="179" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">1996</text><circle cx="66" cy="174" r="7" fill="#c084fc"/><text x="82" y="179" font-size="15" text-anchor="start" fill="#e6edf3">Alexander asks what it is for</text><text x="52" y="216" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">2000</text><circle cx="66" cy="211" r="7" fill="#34d399"/><text x="82" y="216" font-size="15" text-anchor="start" fill="#e6edf3">Fielding: add rules, weigh the effect</text><text x="52" y="253" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2020</text><circle cx="66" cy="248" r="7" fill="#facc15"/><text x="82" y="253" font-size="15" text-anchor="start" fill="#e6edf3">232 studies gathered</text></svg>
```

## Pattern, style, tactic and topology
Four words get mixed up in meetings.

- **Style** and **architectural pattern** are used as synonyms in much of the literature. Siamak Farshidi and colleagues, after reviewing 232 studies, treat them as the same concept in different forms of description [@farshidi2020, p. 2]. A pattern usually comes with a problem, a context and a solution. A style comes with a vocabulary and rules.
- A **design pattern** solves a local problem, inside one part.
- A **tactic** improves a single quality: keeping an answer in memory to save time, for instance.
- A **deployment topology** says how many units the system is installed in. "Microservices" carries one in its name. "Layers" carries none.

The last distinction corrects a shortcut in the first pass. It measured the cuts by topology, because that was the publisher's question. "Monolith or microservices?" is about units of delivery. "Layers, events or a pipeline?" is about connectors and rules. **These are two choices, and one does not answer the other.** On the inside, a monolith can be anything.

## Where the word came from, and what was lost on the way
The idea of a pattern reached software through an architect of buildings, Christopher Alexander. In 1996 he was invited to speak at the largest object-oriented programming conference of the day. He praised the format of the patterns his audience used and told them what his own had besides. They had a moral component, they sought the coherence of the whole, and they were generative, meaning that they let people create for themselves. He asked whether the audience's patterns made life better or only made the program more efficient. He said that he had seen little sign of it in what he had read, and that perhaps he did not know how to read that literature [@alexander1996].

Fielding made a similar observation from another side. Alexander's patterns deal with what happens in a place, with the activity and the feelings of the people there. Software styles would be closer to that than design patterns are, because they constrain the space so that a certain behaviour emerges [@fielding2000, section 1.6].

Keep Alexander's question for the last line of your card. Beside strength, cost and context, there is room to write: **whose life does this improve?** At the publisher, the answer was Rui, who wants his book, and Keiko, who wants to sleep.

## The catalogue, with an address for each style
This table is a map. Every row was written with the same question: which rule defines the style, and what does it buy and charge? The lessons listed do the full work.

| Style | The rule that defines it | Strength | Cost | Context in which it pays off |
|---|---|---|---|---|
| Layers, in [aula:camadas] | Each level talks only to its neighbour | Replace one level without touching the rest | A plain request crosses everything | Rules and screens change at different speeds |
| Central repository | Everyone reads and writes in the same place | Coherent data at one point | The format becomes everybody's contract | Several tools over the same data |
| Client and server | Whoever asks does not offer; whoever offers does not ask | Rules and data protected on one side | The server is a point of queueing and failure | Many people, one owner of the data |
| Pipe-and-filter, in [aula:pipefilter] | Stages with no shared state, in sequence | Compose, swap and test each stage | Poor for anyone who must go back and correct | Transforming files, signals and loads |
| Events, in [aula:eventos] | Whoever announces does not know who listens | Add a listener without touching the announcer | Order and completion are hard to see | Facts that interest many parties |
| Microkernel, in [aula:microkernel] | Small core, variation by contract | Extend without opening the core | A wrong contract traps everyone | A product with many variations |
| Monolith, in [aula:monolito] | One unit of delivery | One transaction, one place to look | Everything ships together | Small team, subject still changing |
| Modular monolith, in [aula:modular] | One unit, internal boundaries | A boundary with no network | Discipline and testing | A boundary still being discovered |
| SOA, in [aula:soa] | Capability offered by contract | Reuse across departments | Governance and a bus | Many systems that need to talk |
| Microservices, in [aula:micro] | Small units, each with its own data | Deliver and scale separately | Network, operations, consistency | Many teams getting in each other's way |
| Serverless, in [aula:serverless] | The platform switches the code on and off | Scale to zero, no machine to look after | Limits and dependence | Irregular use |
| Space-based, in [aula:spacebased] | Hot data in the memory of several nodes | Absorbs peaks | A window of loss, complexity | An extreme, predictable peak |
| Micro-frontends, in [aula:microfront] | The screen is divided by team | Screen delivery with no queue | Weight and inconsistency for the user | Many teams on the same screen |

The strength, cost and context columns are this lesson's summary. The first three rows and those for pipe-and-filter and events rest on Garlan and Shaw's discussion of advantages and disadvantages [@garlan1994, p. 6 to 14]. The others are developed, with sources, in the lessons listed. **No cell is a measurement.** The part "Break it on purpose" shows why.

# imagine
## The buffet nobody can copy by halves
The set plate, the carvery and the buffet are right about one thing: the food is the same, and the way of serving changes. The comparison hides two others.

The first is that a way of serving comes with rules that do not show in the photograph. At table service, staff bring the dishes round and guests stay seated. If half the guests get up to help themselves, there is no such thing as "table service with a touch of buffet": there is confusion in the aisle. A style is like that too. It gives the promised advantage for as long as its rules are kept. **Whoever adopts the name and breaks the rule pays the cost and does not get the strength.**

The second is that real restaurants mix. The main course comes from the kitchen, and the salad stays on the buffet. It works because there is a clear place where one way ends and the other begins. That is also the condition for mixing styles, and it has a section of its own further on.

And there is something food does not show. Changing the way of serving takes a week of building work. Changing the style of a system with five years of data takes longer, and the people who pay are rarely the ones who chose.

## The other comparison, the one the authors used
Perry and Wolf took the idea from buildings and brought two warnings with it [@perry1992, p. 42].

The first: **style and engineering go together**. The lightness of a late Gothic chapel cannot be had with the engineering of Romanesque churches and their thick walls. Whoever copies the look without the technique that holds it up builds a ruin. In software, the look is the drawing on the board. The technique is delivering alone, observing, going back.

The second: **the material limits the style**. Nobody makes a skyscraper from wooden posts and beams. The material of our styles is the connector: the network, the queue, the call in memory, the table. Each has its weight, its strength and its way of breaking. A style that asks for twenty conversations per request works with calls in memory and does not work with a network between two continents. The shape is the same. The material cannot take it.

Fielding adds an observation that takes the romance out of the word. Citing a scholar of building architecture, he recalls that "style" is usually the name critics give afterwards. At the time of building, what existed was constraints: the stone available, the custom of the place, the taste of whoever was paying [@fielding2000, section 1.5]. The same holds for us. Much of what we call a system's style was, at its origin, the deadline, the licence the company already had and the person who knew how to do it.

# preveja
## The first-pass sum had a hidden assumption
Keiko's sheet said: each unit is up 99.9% of the time. With four units, a purchase falls to 99.60%. The sum is right. The assumption deserves a long look: why would **each unit** have the same chance of failing, whatever its size?

There are two kinds of failure, and they pull in opposite directions.

- **Failure of the unit:** the machine, the network, the wrong installation. More units, more chances to fail.
- **Failure of the module:** the defect in the payment code. It exists together or apart. Inside the monolith, it brings everything down. Alone, it brings payment down.

Before reading the next part, answer: if **every** failure were of the second kind, how many minutes a month would purchases be down with one unit? And with four?

Most people answer that four units are better for purchases. They are equal. A purchase needs all four modules in any cut, and the chance of all four being well does not depend on where the walls are. What changes is life for those who only wanted to look at the catalogue.

## Why a catalogue invites mistakes
A catalogue shows styles side by side, at the same height and with the same number of lines. That suggests three false things.

**That the options are alternatives.** Layers and microservices appear in neighbouring rows, like two flavours. You can have both at once, because they answer different questions.

**That the scores are comparable.** "Scale: high" in one row and "scale: medium" in another look like measurements on the same ruler. Nearly always they are the opinions of different people about different systems.

**That the newest is the most complete.** The position on the list tends to follow the date, and the date looks like progress.

There is also a less innocent reason, and it has been measured. Jonas Fritzsch and colleagues asked 591 software professionals about trending technologies. Among those who hire, 60% agreed that trends influence the jobs they advertise. Among those who build, 82% believed that using a trending technology at work makes them more attractive to other employers [@fritzsch2021, p. 1]. It is a questionnaire answered by whoever wanted to, and it measures what people say. It shows, even so, that a style can be good for the CV and bad for the publisher. Tomás might not even notice the difference. **Ask out loud: who gains if we choose this one?**

## How people really choose
The first pass suggested an order: context first, strength afterwards. Research shows that practice usually follows another. Klara Borowa and colleagues asked 63 practitioners why they had made architecture decisions, and interviewed 13. In the study's summary, people prefer what they already know or what promises quick implementation [@borowa2023, p. 1]. The reason cited most often was ease of development. Performance and prior knowledge tied, with 22% of people each. Cost appeared in 8 of the 63 answers, and scale in 7 [@borowa2023, p. 8 and 9].

Two details help to read the catalogue with less innocence.

**Popularity shows up, and the CV hardly does.** Eight people cited the popularity of the solution. Only two said they wanted to add something to their CV [@borowa2023, p. 9]. Compare that with the 82% in the earlier study who believed that trending technology made them more attractive. The questions were different, and so were the people. One possible reading is that the motive exists and goes unspoken when people are asked for their motive. Another is that it weighs less than we imagine. The two studies together do not decide.

**Choosing what you know is not laziness.** A team that has already run a style knows where it breaks in the small hours, and no table brings that. The mistake is to use the argument without stating it. "We chose this one because three of us have run it for two years" is an excellent reason, and it fits on the card. "We chose this one because it is the best" hides the same reason and prevents the next question: what about when the three of them leave?

# rodar
## Step 1: turn each style into a rule that answers yes or no
If a style is a set of constraints, we can write the constraints down and ask a drawing whether it meets them. The program below stores the publisher's shop as a list of arrows and tests four rules.

- **Layers:** each part calls only the one on the next level.
- **Pipeline:** a single file, with no branch.
- **Hub:** there is one part that takes part in every link.
- **No loop:** following the arrows, you never return to where you started.

```python rodar
def layers(order, arrows):
    level = {piece: i for i, piece in enumerate(order)}
    return all(level[b] - level[a] == 1 for a, b in arrows)


def pipeline(arrows):
    leave = [a for a, _ in arrows]
    arrive = [b for _, b in arrows]
    single = len(set(leave)) == len(leave) == len(set(arrive))
    return single and len(set(leave) - set(arrive)) == 1


def hub(arrows):
    pieces = {p for arrow in arrows for p in arrow}
    return any(all(p in arrow for arrow in arrows) for p in pieces)


def no_loop(arrows):
    rest = set(arrows)
    while rest:
        reached = {b for _, b in rest}
        free = {s for s in rest if s[0] not in reached}
        if not free:
            return False
        rest -= free
    return True


order = ["catalogue", "order", "payment", "shipping"]
shop = list(zip(order, order[1:]))
cases = {
    "today's shop": shop,
    "shipping tells order": [*shop, ("shipping", "order")],
    "catalogue charges directly": [
        *shop,
        ("catalogue", "payment"),
    ],
    "all use the database": [(p, "database") for p in order],
}
for name, s in cases.items():
    levels = order if "database" not in str(s) else [*order, "database"]
    holds = {
        "layers": layers(levels, s),
        "pipeline": pipeline(s),
        "hub": hub(s),
        "no loop": no_loop(s),
    }
    meets = [k for k, v in holds.items() if v] or ["nothing"]
    print(f"{name:26}", ", ".join(meets))
```

Today's drawing meets three rules at once. That already dismantles the idea that a system "has a style". It satisfies the styles whose rules it meets, whether it wants to or not.

Now add **one arrow**. Shipping starts telling the order that the book has left, a reasonable request from Lívia. The drawing stops meeting any rule at all. Nobody voted to "abandon layers". The rule went away with a useful arrow.

The third row is subtler. The catalogue calls payment directly, to show the instalments. There is still no loop, and the layers rule has fallen. A change in payment, which used to reach only the order, now reaches the catalogue.

::: limite What the program does not see
It knows that an arrow exists and does not know what kind it is. Replacing the shipping call with a notice in a queue changes the system's style and leaves the list of arrows the same. A serious checker has to store the connector with the arrow. Automating this kind of rule is the subject of [aula:fitness].
:::

## Step 2: each extra rule buys a guarantee and sells a freedom
The rules in the program nest. Every pipeline meets the layers rule. Every layered system has no loop. The reverse does not hold.

```svg alt="Four frames, one inside the other: any design, no loop, layers and pipeline. The further in, the fewer systems fit and the more is guaranteed" legenda="Each frame adds a rule. Further in, fewer designs fit, and those that do gain one more guarantee. In the last one, the price shows in red."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="8" y="8" width="384" height="232" rx="14" fill="#17202c" fill-opacity=".55" stroke="#a9b7c6" stroke-width="2.5"/><text x="22" y="32" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">any design</text><rect x="30" y="44" width="340" height="184" rx="14" fill="#17202c" fill-opacity=".55" stroke="#6aaeff" stroke-width="2.5"/><text x="44" y="68" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">no loop</text><rect x="52" y="80" width="296" height="136" rx="14" fill="#17202c" fill-opacity=".55" stroke="#facc15" stroke-width="2.5"/><text x="66" y="104" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">layers</text><rect x="74" y="116" width="252" height="88" rx="14" fill="#17202c" fill-opacity=".55" stroke="#34d399" stroke-width="2.5"/><text x="88" y="140" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">pipeline</text><text x="378" y="32" font-size="15" text-anchor="end" fill="#e6edf3">nothing guaranteed</text><text x="356" y="68" font-size="15" text-anchor="end" fill="#e6edf3">a place to start</text><text x="334" y="104" font-size="15" text-anchor="end" fill="#e6edf3">change stops next door</text><text x="200" y="168" font-size="15" text-anchor="middle" fill="#e6edf3">composed step by step</text><text x="200" y="190" font-size="15" text-anchor="middle" fill="#fb8b8b">no way back to correct</text></svg>
```

Read from the outside in. An arbitrary drawing promises nothing. With no loop, there is always a part that does not depend on another, and the system can be understood, tested and started from there. In strict layers, a change to one part's interface reaches its neighbour and stops there, if the neighbour keeps its own. In a pipeline, the behaviour of the whole is the composition of the steps.

Now read from the inside out: each guarantee was paid for with drawings that became forbidden. A pipeline has no way for the last step to ask the first for a correction. For producing the night's file of labels, it is perfect. For helping Rui, who got his address wrong, it is useless.

That is the way to read strength and cost together. **The strength is the property the rule guarantees. The cost is what the rule forbids.** If a catalogue card gives the strength and does not say which rule produces it, be suspicious.

## Step 3: ask what change you expect
In 1972, David Parnas used a small problem to show that the division of a program ought to follow the decisions that may change [@garlan1994, p. 16]. The problem: take lines of text and produce an index with every rotation of each line, in alphabetical order. It is what lies behind the subject index at the end of a book, and it suits a publisher well.

Garlan and Shaw solved the same problem in four styles and compared what each one copes with [@garlan1994, p. 16 to 22]. None wins at everything. The shared-memory version uses space well and suffers with any change of format. The objects version isolates the format and suffers when a new stage comes in. The pipeline version accepts a new stage and spreads the format over all the filters.

The program below is a model of that comparison. For each part, we note which decisions it **knows**: the format of the data, the order of the stages, who the neighbour is. A change touches every part that knows the altered decision.

```python rodar
styles = {
    "shared memory": {
        "read": {"format"},
        "rotate": {"format", "sequence"},
        "sort": {"format", "sequence"},
        "show": {"format"},
        "main": {"sequence", "neighbour"},
    },
    "objects": {
        "lines": {"format"},
        "rotate": {"neighbour"},
        "sort": {"neighbour"},
        "show": {"neighbour", "sequence"},
    },
    "pipeline": {
        "read": {"format"},
        "rotate": {"format"},
        "sort": {"format"},
        "show": {"format"},
        "assembly": {"sequence", "neighbour"},
    },
}


def touched(style, decision):
    return sum(decision in knows for knows in styles[style].values())


def expected(style, weights):
    return sum(p * touched(style, d) for d, p in weights.items())


futures = {
    "the format changes": {
        "format": 0.8,
        "sequence": 0.1,
        "neighbour": 0.1,
    },
    "the sequence changes": {
        "format": 0.1,
        "sequence": 0.5,
        "neighbour": 0.4,
    },
}
for name, weights in futures.items():
    scores = {e: expected(e, weights) for e in styles}
    print(name)
    for e, n in sorted(scores.items(), key=lambda pair: pair[1]):
        print(f"  {e:14} {n:.1f} pieces per change")
```

The winner changes from one future to the other. If the format is what changes, objects win comfortably: 1.2 parts per change against 3.4 and 3.6. If the sequence is what changes, the pipeline wins. **The catalogue does not hold the best style. It holds the best style for a bet about the future.** The weights 0.8 and 0.1 are invented. Yours can come from history: count, in the last thirty changes, how many touched the format of some data and how many touched the order of things.

::: limite The model belongs to this lesson
The list of what each part knows was put together by us from Garlan and Shaw's discussion, and not measured in code. Nor does touching a part always cost the same. The model is for comparing bets, and not for predicting days of work.
:::

## Step 4: redo the downtime sum with both causes
The program separates the failure of the unit, with chance $u$, from the failure of the module, with chance $m$. It works out the minutes down per month for two people: the buyer, who needs everything, and the visitor who only browses the catalogue.

```python rodar
CUTS = {1: 4, 2: 2, 4: 1}


def purchase(units, u, m):
    return (1 - u) ** units * (1 - m) ** 4


def browsing(units, u, m):
    return (1 - u) * (1 - m) ** CUTS[units]


month = 30 * 24 * 60
causes = {
    "only the unit fails": (0.001, 0),
    "only the module fails": (0, 0.001),
    "half of each": (0.0005, 0.0005),
}
print("minutes down per month: purchase / browsing")
for name, (u, m) in causes.items():
    row = [f"{month * (1 - f(n, u, m)):4.0f}" for n in CUTS for f in (purchase, browsing)]
    pairs = [f"{a} /{b}" for a, b in zip(row[::2], row[1::2])]
    print(f"{name:22}", *pairs, sep=" | ")
```

The first row repeats the first pass: 43, 86 and 173 minutes for purchases. The second tells another story. When the defect is in the module, purchases are down for 173 minutes in any cut.

```svg alt="Bars in pairs for 1, 2 and 4 units, when the failure comes from the module. Purchases are down 173 minutes in all three cases. Browsing is down 173, 86 and 43 minutes" legenda="The red bar does not move: a purchase needs all four modules in any cut. The blue one falls: the cut protects those who only want to look."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M30 24V206H390" stroke="#94a3b8" stroke-width="2" fill="none"/><rect x="48" y="50.3" width="42" height="155.7" fill="#fb8b8b" opacity=".85"/><text x="69" y="44.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">173</text><rect x="96" y="50.3" width="42" height="155.7" fill="#6aaeff" opacity=".85"/><text x="117" y="44.3" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">173</text><text x="93" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">1 unit</text><rect x="164" y="50.3" width="42" height="155.7" fill="#fb8b8b" opacity=".85"/><text x="185" y="44.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">173</text><rect x="212" y="128.6" width="42" height="77.4" fill="#6aaeff" opacity=".85"/><text x="233" y="122.6" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">86</text><text x="209" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">2 units</text><rect x="280" y="50.3" width="42" height="155.7" fill="#fb8b8b" opacity=".85"/><text x="301" y="44.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">173</text><rect x="328" y="167.3" width="42" height="38.7" fill="#6aaeff" opacity=".85"/><text x="349" y="161.3" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">43</text><text x="325" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">4 units</text><rect x="60" y="244" width="14" height="14" fill="#fb8b8b"/><text x="80" y="257" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">purchase</text><rect x="220" y="244" width="14" height="14" fill="#6aaeff"/><text x="240" y="257" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">browsing</text><text x="8" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">minutes down per month</text></svg>
```

Two conclusions to take to the meeting. The first: **splitting does not make purchases more available in any of the rows**. Whoever promises that is counting on another change alongside, such as shipping by message in the first-pass exercise. The second: splitting protects those who need less. What that is worth depends on how many people only browse. In most shops, that is nearly everyone.

The deciding question stops being "how many units?" and becomes "what went down the last ten times: the machine or the code?". That answer exists, it is in the team's records, and it is in no catalogue.

# linhas
## More rules, fewer systems, more guarantees
Step 2 of the previous part has an exact form, and it explains why every style has a price.

Let $D$ be the set of all possible drawings with certain parts. A **constraint** is a condition that each drawing meets or does not. For a set of constraints $R$, call $S(R)$ the drawings that meet all of them. A **property** is guaranteed by $R$ when it holds in every drawing in $S(R)$. Call $G(R)$ the set of guaranteed properties.

::: teorema Trade between freedom and guarantee
If $R \subseteq R'$, then $S(R') \subseteq S(R)$ and $G(R) \subseteq G(R')$.
:::

::: demonstracao
A drawing in $S(R')$ meets every constraint in $R'$, and therefore every one in $R$, which are among them. So it is in $S(R)$. That proves the first part.

Let $p$ be a property in $G(R)$: it holds in every drawing in $S(R)$. Since $S(R')$ is contained in $S(R)$, $p$ also holds in every drawing in $S(R')$. So $p \in G(R')$.
:::

The theorem is short and has three consequences worth more than it is.

**There is no style without a cost.** Adding a constraint that guarantees something new removes at least one drawing: the one in which the property did not hold. If your case is among those removed, the cost is yours.

**"Flexible" and "guaranteed" pull in opposite directions.** A style that forbids nothing guarantees nothing. When a brochure advertises a style that suits everything, it is saying, without meaning to, that it promises nothing at all.

**Combining may lead to nothing.** Joining two styles means uniting the constraints: $S(R_1 \cup R_2) = S(R_1) \cap S(R_2)$. The guarantees add up, and the intersection may be empty. "No part knows the next one" and "the first part confirms the result of the last before answering" have no drawing that meets both. A team that promises both will find that out in the code.

Fielding built his thesis on this mechanism. He starts from the null style, with no constraint at all, and adds one rule at a time, noting what each improves and what it worsens [@fielding2000, section 3.1.3 and chapter 5]. It is a way of designing that you can copy in an afternoon. Write the next rule only when you can say which property it buys.

## The best-known case: the web, one rule at a time
Chapter 5 of Fielding's thesis is the best example we know of a style built in public. It starts from nothing and adds six rules. The table summarises the derivation, with the gain and the price that the author himself points out [@fielding2000, p. 77 to 85].

| Rule added | What it buys | What it charges |
|---|---|---|
| Separate whoever asks from whoever offers | The two sides evolve without agreeing dates | (the author highlights no price at this step) |
| Each request carries everything needed to understand it | Recovering from failures, growing, observing | Repeating data on every request; the server controls less |
| Every answer says whether it may be stored | Fewer trips, less waiting | The risk of showing something stale |
| The same interface for everything | Independent parts, intermediaries that understand the conversation | Less efficient than a made-to-measure format |
| Levels that see only their neighbour | Protecting, sharing load, hiding an old system | More waiting at each passage |
| Sending code for the other side to run (optional) | Adding function after delivery | Less visibility of what happens |

Three things in this table serve any system.

**The order tells a story.** The second rule makes the network dearer, and the third exists partly to pay that bill. The fifth brings waiting, and the author recalls that shared memory at the intermediate levels can make up for it [@fielding2000, p. 83]. A good style is not a list of good rules. It is a set in which one rule pays another's debt.

**A rule may be optional.** The last one brings benefit, and charges, only where it is known to be in force [@fielding2000, p. 84 and 85]. It is an honest way to deal with a client who does not accept part of the agreement.

**The context is in the text.** The single interface was designed for transferring large documents, the common case on the web, and the author says it is not the best one for other interactions [@fielding2000, p. 82]. Whoever uses the same style for a thousand small messages a second is outside the declared context. The style did not fail. It was taken somewhere it had promised nothing.

Try making this table for your system. Most teams can fill in the first column and get stuck on the third.

## Why layers hold change back, and why they charge in time
Garlan and Shaw say that, in layers, a change affects at most the two neighbouring layers [@garlan1994, p. 11]. It is worth seeing what we have to assume for that to be true.

::: teorema Reach of a change in strict layers
Suppose each layer uses only the interface of the next layer, and a layer changes its own interface only if the person writing it decides to. Then an internal change in one layer, with the interface kept, does not force any other to change. A change in the interface of layer $i$ forces, at most, layer $i-1$, which uses it.
:::

::: demonstracao
A layer needs to change when something it uses has changed. Layer $j$ uses only the interface of $j+1$. If the change in $i$ does not alter the interface of $i$, nothing that anyone uses has changed. If it does, the only layer using that interface is $i-1$. It can be adapted on the inside and keep its own interface, and then nothing else changes.
:::

Notice the verb *can*. The theorem says that the change **can** stop at the neighbour, and not that it will. If the new information has to appear on the screen, it crosses every interface on the way. Adding a "customer note" field to a four-layer system usually touches all four. Layers isolate a change of **how** well, and isolate the arrival of a new **what** badly.

The cost comes out of the same rule. If a request goes through $k$ layers and each passage costs $c$, the answer pays at least $(k-1)\,c$, even when the ones in the middle have nothing to say. With function calls, $c$ is so small that nobody notices. With a network between the layers, $c$ may be thousands of times larger. **The same style has another cost when the connector changes.** That is one more reason never to assess a style without saying which connector it uses.

Richards and Ford have a name for the request that crosses the layers without any of them doing anything, the *sinkhole*, and suggest looking at the proportion: about 20% of requests is acceptable, and 80% indicates that the style doesn't suit the problem [@richardsford, p. 138-139]. It is a rule of thumb, with no study cited there. The proportion, though, is in your own records and can be counted in an afternoon. Letting requests skip layers relieves the wait and makes change harder, they say. It is the theorem's trade.

## The downtime sum, with both causes
The program in step 4 used a formula. Here is the proof that purchases gain nothing from the cut.

::: teorema The cut does not help those who need everything
Let there be $n$ units, each with chance $u$ of being down for its own reasons, and $M$ modules, each with chance $m$ of bringing down the unit it lives in. Everything is independent. The chance that an operation needing all $M$ modules succeeds is
$$ A(n) = (1-u)^n\,(1-m)^M, $$
and it does not grow when $n$ grows. For an operation that needs a single module, which shares its unit with $k-1$ others, the chance is $(1-u)(1-m)^k$, and it grows when $k$ shrinks.
:::

::: demonstracao
The full operation requires all $n$ units to be up, with chance $(1-u)^n$, and none of the $M$ modules to be faulty, with chance $(1-m)^M$. The second factor does not depend on $n$. The first is multiplied by $1-u \le 1$ for each new unit, so it does not grow.

The partial operation requires one unit to be up and no fault in the $k$ modules that live in it. The factor $(1-m)^k$ increases when $k$ shrinks, because $1-m \le 1$.
:::

The theorem depends on independence and on the lack of a shortcut. Two things get round it in practice. The first is to stop needing: if shipping becomes a message that waits, a purchase comes to depend on three modules. The second is to have copies: a second copy of the unit turns $u$ into something close to $u^2$ and does not change $m$, because the defect is in both copies. The case of the bakery, in [aula:monolito], is exactly that.

Richards and Ford come close by another route. They say that independent services tend to tolerate faults well, and that this is lost when they talk to each other too much [@richardsford, p. 263]. Those are our two formulas: the first half of the sentence holds for whoever needs little, and the second, for the purchase.

Their most helpful concept here is the *quantum*: the part that is deployed on its own, with the database it depends on and with everything that waits for an answer on the spot [@richardsford, p. 92-93]. Several services on a single database form one quantum [@richardsford, p. 175]. And putting a queue in the middle separates nothing if the sender stands still until the answer arrives [@richardsford, p. 208-209]. At the publisher, sending the charge by message and holding Rui on the screen until it comes back leaves the sum as it was.

In a later book, with two more co-authors, they refine the idea and separate *static* coupling, what the part has to have in order to work, from *dynamic* coupling, the conversations during the work [@ford2022, p. 28-29]. Those are two questions for your sum: what has to exist for this part to start? And who has to be up for this request to finish?

## The same system seen through two styles
A style is a lens. Garlan and Shaw show this with an example everyone thought was settled: the compiler, the program that translates code into machine instructions.

In the 1970s, it was drawn as a pipeline: read, analyse, optimise, generate. The drawing was incomplete from birth, because a symbol table stayed outside the file and every stage touched it. In time, the tree that represents the program became the centre of everything. People went on drawing the pipeline. The authors redrew the same compiler as a central repository with tools around it. The new picture had room for something the old one could not show: editors and analysers that use the same tree [@garlan1994, p. 26 and 27].

The system did not change between one drawing and the other. What changed was what became visible and, for that reason, what became natural to add.

There is a technique in this. **Draw your system in two different styles before discussing a move.** If the second drawing explains better what people already do every day, perhaps the change needed is in the drawing, and not in the code. The Folha Miúda shop, drawn as a pipeline, shows the path of an order. Drawn as a repository, it shows that four modules read the same table of books. The second picture is the one that warns of next year's problem.

## Where one style ends and another begins
Real systems are heterogeneous, and Garlan and Shaw describe three forms of mixture [@garlan1994, p. 15 and 16]:

1. **Inside:** a part of one style is, on the inside, organised in another. A service in an event architecture may be made of layers.
2. **By connector:** a part uses connectors from different styles. A pipeline filter that also reads a setting from a repository.
3. **By level:** a whole level of the description is detailed in another style.

The first is the safest, because the wall of the part hides the mixture. The second causes the most surprises, because the part stops keeping the rule that gave the strength. A filter that reads an outside setting is no longer independent: run it again tomorrow and the result may be different.

A practical rule from this lesson, with no study behind it: write, for each mixture, the sentence "from this point inwards these rules hold; outwards, those". If the sentence will not come, the boundary does not exist.

## How a style dies without a vote
The program in the previous part showed one arrow bringing down three rules. In a real system, this takes months and has phases that can be recognised. The sequence belongs to this lesson, built from the trade theorem.

1. **The useful exception.** Someone needs a piece of data today and breaks a rule at one point. The system still has almost all its strength.
2. **The exception becomes a path.** Other people copy what worked. The guarantee no longer holds, because a guarantee that sometimes fails is not a guarantee. The cost of the style is still paid in full.
3. **The name stays.** The team still says "it is layered". Newcomers believe it and design counting on a strength that does not exist.
4. **The incident.** A change that "could only affect the neighbour" brings down another team's screen.

The expensive phase is the second, and it is silent. The theorem explains it: removing a constraint from $R$ may remove properties from $G(R)$ and does not give back what was paid for them. For a while, the team has the worst of both worlds.

Three signs appear early and cost little to watch. The list of exceptions grows and does not shrink. Small changes touch parts that the drawing says are far apart. And two experienced people, asked separately, draw different arrows. The last is the cheapest: ten minutes and two sheets of paper.

When the signs appear, there are two honest ways out. Mend the exceptions and return to the style, with an automatic check that holds the rule, like those in [aula:cincofitness]. Or admit that the system has changed style, write down the new one and update what is expected of it. The dishonest way out is the common one: keep the name and leave the surprise to whoever comes next.

## The style draws the team as well
One last property that the drawing does not show. The rules of a style say who can change what without asking anyone, and that is a rule about people. In layers, whoever looks after the screen depends on whoever looks after the rules for almost everything new. In units by subject, one team does the whole novelty and depends on the others for what is shared. It is the difference between partitioning by technique and partitioning by domain, which Richards and Ford use to tell apart the styles they describe [@richardsford, p. 103-104].

That is why the same choice works in one company and jams in another of equal size. The relation between the shape of the organisation and the shape of the system has a history, evidence and exaggerations of its own, covered in [aula:conway]. For the card, one question is enough: **with this style, how many ordinary changes can a team finish without waiting for another?** Take the last ten and count.

# quebre
## What lies behind the catalogue's little stars
Many catalogues carry a table with styles in the rows, qualities in the columns and a score in each cell. The one most cited in courses and interviews is by Mark Richards and Neal Ford. We read the parts that explain the scores, and we don't reproduce them. One star means that the style gives the characteristic little support. Five, that it is one of its strong points [@richardsford, p. 139]. The two authors justify the scores in prose, from what the style favours or hinders. In the parts we read, there is no sample or measurement behind them. They say themselves that the scores point to tendencies [@richardsford, p. 263] and that, as authors, they have no way to tell you which style to use, because the choice depends on the context [@richardsford, p. 267]. The book is more careful than the use people make of the table. And the question applies to any of them: **where does the number come from?**

Siamak Farshidi, Slinger Jansen and Jan Martijn van der Werf made the broadest survey we found. They looked for studies of architectural patterns published from 1990 to 2019, kept 232 and extracted the effect of 29 patterns on 40 qualities [@farshidi2020, p. 1 and 10]. They also assessed the quality of each study with eleven questions. One of them was: was there a comparison group? In 10.34% of cases, yes. In 89.66%, no [@farshidi2020, p. 11].

```svg alt="Two hundred and thirty-two dots, one per study. Twenty-four are lit: those with a comparison group" legenda="Each dot is a study in the review. The yellow ones compared with something. A style's score in a catalogue rarely comes from a yellow dot."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><circle cx="16" cy="50" r="5.5" fill="#facc15"/><circle cx="29.1" cy="50" r="5.5" fill="#facc15"/><circle cx="42.2" cy="50" r="5.5" fill="#facc15"/><circle cx="55.3" cy="50" r="5.5" fill="#facc15"/><circle cx="68.4" cy="50" r="5.5" fill="#facc15"/><circle cx="81.5" cy="50" r="5.5" fill="#facc15"/><circle cx="94.6" cy="50" r="5.5" fill="#facc15"/><circle cx="107.7" cy="50" r="5.5" fill="#facc15"/><circle cx="120.8" cy="50" r="5.5" fill="#facc15"/><circle cx="133.9" cy="50" r="5.5" fill="#facc15"/><circle cx="147" cy="50" r="5.5" fill="#facc15"/><circle cx="160.1" cy="50" r="5.5" fill="#facc15"/><circle cx="173.2" cy="50" r="5.5" fill="#facc15"/><circle cx="186.3" cy="50" r="5.5" fill="#facc15"/><circle cx="199.4" cy="50" r="5.5" fill="#facc15"/><circle cx="212.5" cy="50" r="5.5" fill="#facc15"/><circle cx="225.6" cy="50" r="5.5" fill="#facc15"/><circle cx="238.7" cy="50" r="5.5" fill="#facc15"/><circle cx="251.8" cy="50" r="5.5" fill="#facc15"/><circle cx="264.9" cy="50" r="5.5" fill="#facc15"/><circle cx="278" cy="50" r="5.5" fill="#facc15"/><circle cx="291.1" cy="50" r="5.5" fill="#facc15"/><circle cx="304.2" cy="50" r="5.5" fill="#facc15"/><circle cx="317.3" cy="50" r="5.5" fill="#facc15"/><circle cx="330.4" cy="50" r="4" fill="#3b4757"/><circle cx="343.5" cy="50" r="4" fill="#3b4757"/><circle cx="356.6" cy="50" r="4" fill="#3b4757"/><circle cx="369.7" cy="50" r="4" fill="#3b4757"/><circle cx="382.8" cy="50" r="4" fill="#3b4757"/><circle cx="16" cy="67" r="4" fill="#3b4757"/><circle cx="29.1" cy="67" r="4" fill="#3b4757"/><circle cx="42.2" cy="67" r="4" fill="#3b4757"/><circle cx="55.3" cy="67" r="4" fill="#3b4757"/><circle cx="68.4" cy="67" r="4" fill="#3b4757"/><circle cx="81.5" cy="67" r="4" fill="#3b4757"/><circle cx="94.6" cy="67" r="4" fill="#3b4757"/><circle cx="107.7" cy="67" r="4" fill="#3b4757"/><circle cx="120.8" cy="67" r="4" fill="#3b4757"/><circle cx="133.9" cy="67" r="4" fill="#3b4757"/><circle cx="147" cy="67" r="4" fill="#3b4757"/><circle cx="160.1" cy="67" r="4" fill="#3b4757"/><circle cx="173.2" cy="67" r="4" fill="#3b4757"/><circle cx="186.3" cy="67" r="4" fill="#3b4757"/><circle cx="199.4" cy="67" r="4" fill="#3b4757"/><circle cx="212.5" cy="67" r="4" fill="#3b4757"/><circle cx="225.6" cy="67" r="4" fill="#3b4757"/><circle cx="238.7" cy="67" r="4" fill="#3b4757"/><circle cx="251.8" cy="67" r="4" fill="#3b4757"/><circle cx="264.9" cy="67" r="4" fill="#3b4757"/><circle cx="278" cy="67" r="4" fill="#3b4757"/><circle cx="291.1" cy="67" r="4" fill="#3b4757"/><circle cx="304.2" cy="67" r="4" fill="#3b4757"/><circle cx="317.3" cy="67" r="4" fill="#3b4757"/><circle cx="330.4" cy="67" r="4" fill="#3b4757"/><circle cx="343.5" cy="67" r="4" fill="#3b4757"/><circle cx="356.6" cy="67" r="4" fill="#3b4757"/><circle cx="369.7" cy="67" r="4" fill="#3b4757"/><circle cx="382.8" cy="67" r="4" fill="#3b4757"/><circle cx="16" cy="84" r="4" fill="#3b4757"/><circle cx="29.1" cy="84" r="4" fill="#3b4757"/><circle cx="42.2" cy="84" r="4" fill="#3b4757"/><circle cx="55.3" cy="84" r="4" fill="#3b4757"/><circle cx="68.4" cy="84" r="4" fill="#3b4757"/><circle cx="81.5" cy="84" r="4" fill="#3b4757"/><circle cx="94.6" cy="84" r="4" fill="#3b4757"/><circle cx="107.7" cy="84" r="4" fill="#3b4757"/><circle cx="120.8" cy="84" r="4" fill="#3b4757"/><circle cx="133.9" cy="84" r="4" fill="#3b4757"/><circle cx="147" cy="84" r="4" fill="#3b4757"/><circle cx="160.1" cy="84" r="4" fill="#3b4757"/><circle cx="173.2" cy="84" r="4" fill="#3b4757"/><circle cx="186.3" cy="84" r="4" fill="#3b4757"/><circle cx="199.4" cy="84" r="4" fill="#3b4757"/><circle cx="212.5" cy="84" r="4" fill="#3b4757"/><circle cx="225.6" cy="84" r="4" fill="#3b4757"/><circle cx="238.7" cy="84" r="4" fill="#3b4757"/><circle cx="251.8" cy="84" r="4" fill="#3b4757"/><circle cx="264.9" cy="84" r="4" fill="#3b4757"/><circle cx="278" cy="84" r="4" fill="#3b4757"/><circle cx="291.1" cy="84" r="4" fill="#3b4757"/><circle cx="304.2" cy="84" r="4" fill="#3b4757"/><circle cx="317.3" cy="84" r="4" fill="#3b4757"/><circle cx="330.4" cy="84" r="4" fill="#3b4757"/><circle cx="343.5" cy="84" r="4" fill="#3b4757"/><circle cx="356.6" cy="84" r="4" fill="#3b4757"/><circle cx="369.7" cy="84" r="4" fill="#3b4757"/><circle cx="382.8" cy="84" r="4" fill="#3b4757"/><circle cx="16" cy="101" r="4" fill="#3b4757"/><circle cx="29.1" cy="101" r="4" fill="#3b4757"/><circle cx="42.2" cy="101" r="4" fill="#3b4757"/><circle cx="55.3" cy="101" r="4" fill="#3b4757"/><circle cx="68.4" cy="101" r="4" fill="#3b4757"/><circle cx="81.5" cy="101" r="4" fill="#3b4757"/><circle cx="94.6" cy="101" r="4" fill="#3b4757"/><circle cx="107.7" cy="101" r="4" fill="#3b4757"/><circle cx="120.8" cy="101" r="4" fill="#3b4757"/><circle cx="133.9" cy="101" r="4" fill="#3b4757"/><circle cx="147" cy="101" r="4" fill="#3b4757"/><circle cx="160.1" cy="101" r="4" fill="#3b4757"/><circle cx="173.2" cy="101" r="4" fill="#3b4757"/><circle cx="186.3" cy="101" r="4" fill="#3b4757"/><circle cx="199.4" cy="101" r="4" fill="#3b4757"/><circle cx="212.5" cy="101" r="4" fill="#3b4757"/><circle cx="225.6" cy="101" r="4" fill="#3b4757"/><circle cx="238.7" cy="101" r="4" fill="#3b4757"/><circle cx="251.8" cy="101" r="4" fill="#3b4757"/><circle cx="264.9" cy="101" r="4" fill="#3b4757"/><circle cx="278" cy="101" r="4" fill="#3b4757"/><circle cx="291.1" cy="101" r="4" fill="#3b4757"/><circle cx="304.2" cy="101" r="4" fill="#3b4757"/><circle cx="317.3" cy="101" r="4" fill="#3b4757"/><circle cx="330.4" cy="101" r="4" fill="#3b4757"/><circle cx="343.5" cy="101" r="4" fill="#3b4757"/><circle cx="356.6" cy="101" r="4" fill="#3b4757"/><circle cx="369.7" cy="101" r="4" fill="#3b4757"/><circle cx="382.8" cy="101" r="4" fill="#3b4757"/><circle cx="16" cy="118" r="4" fill="#3b4757"/><circle cx="29.1" cy="118" r="4" fill="#3b4757"/><circle cx="42.2" cy="118" r="4" fill="#3b4757"/><circle cx="55.3" cy="118" r="4" fill="#3b4757"/><circle cx="68.4" cy="118" r="4" fill="#3b4757"/><circle cx="81.5" cy="118" r="4" fill="#3b4757"/><circle cx="94.6" cy="118" r="4" fill="#3b4757"/><circle cx="107.7" cy="118" r="4" fill="#3b4757"/><circle cx="120.8" cy="118" r="4" fill="#3b4757"/><circle cx="133.9" cy="118" r="4" fill="#3b4757"/><circle cx="147" cy="118" r="4" fill="#3b4757"/><circle cx="160.1" cy="118" r="4" fill="#3b4757"/><circle cx="173.2" cy="118" r="4" fill="#3b4757"/><circle cx="186.3" cy="118" r="4" fill="#3b4757"/><circle cx="199.4" cy="118" r="4" fill="#3b4757"/><circle cx="212.5" cy="118" r="4" fill="#3b4757"/><circle cx="225.6" cy="118" r="4" fill="#3b4757"/><circle cx="238.7" cy="118" r="4" fill="#3b4757"/><circle cx="251.8" cy="118" r="4" fill="#3b4757"/><circle cx="264.9" cy="118" r="4" fill="#3b4757"/><circle cx="278" cy="118" r="4" fill="#3b4757"/><circle cx="291.1" cy="118" r="4" fill="#3b4757"/><circle cx="304.2" cy="118" r="4" fill="#3b4757"/><circle cx="317.3" cy="118" r="4" fill="#3b4757"/><circle cx="330.4" cy="118" r="4" fill="#3b4757"/><circle cx="343.5" cy="118" r="4" fill="#3b4757"/><circle cx="356.6" cy="118" r="4" fill="#3b4757"/><circle cx="369.7" cy="118" r="4" fill="#3b4757"/><circle cx="382.8" cy="118" r="4" fill="#3b4757"/><circle cx="16" cy="135" r="4" fill="#3b4757"/><circle cx="29.1" cy="135" r="4" fill="#3b4757"/><circle cx="42.2" cy="135" r="4" fill="#3b4757"/><circle cx="55.3" cy="135" r="4" fill="#3b4757"/><circle cx="68.4" cy="135" r="4" fill="#3b4757"/><circle cx="81.5" cy="135" r="4" fill="#3b4757"/><circle cx="94.6" cy="135" r="4" fill="#3b4757"/><circle cx="107.7" cy="135" r="4" fill="#3b4757"/><circle cx="120.8" cy="135" r="4" fill="#3b4757"/><circle cx="133.9" cy="135" r="4" fill="#3b4757"/><circle cx="147" cy="135" r="4" fill="#3b4757"/><circle cx="160.1" cy="135" r="4" fill="#3b4757"/><circle cx="173.2" cy="135" r="4" fill="#3b4757"/><circle cx="186.3" cy="135" r="4" fill="#3b4757"/><circle cx="199.4" cy="135" r="4" fill="#3b4757"/><circle cx="212.5" cy="135" r="4" fill="#3b4757"/><circle cx="225.6" cy="135" r="4" fill="#3b4757"/><circle cx="238.7" cy="135" r="4" fill="#3b4757"/><circle cx="251.8" cy="135" r="4" fill="#3b4757"/><circle cx="264.9" cy="135" r="4" fill="#3b4757"/><circle cx="278" cy="135" r="4" fill="#3b4757"/><circle cx="291.1" cy="135" r="4" fill="#3b4757"/><circle cx="304.2" cy="135" r="4" fill="#3b4757"/><circle cx="317.3" cy="135" r="4" fill="#3b4757"/><circle cx="330.4" cy="135" r="4" fill="#3b4757"/><circle cx="343.5" cy="135" r="4" fill="#3b4757"/><circle cx="356.6" cy="135" r="4" fill="#3b4757"/><circle cx="369.7" cy="135" r="4" fill="#3b4757"/><circle cx="382.8" cy="135" r="4" fill="#3b4757"/><circle cx="16" cy="152" r="4" fill="#3b4757"/><circle cx="29.1" cy="152" r="4" fill="#3b4757"/><circle cx="42.2" cy="152" r="4" fill="#3b4757"/><circle cx="55.3" cy="152" r="4" fill="#3b4757"/><circle cx="68.4" cy="152" r="4" fill="#3b4757"/><circle cx="81.5" cy="152" r="4" fill="#3b4757"/><circle cx="94.6" cy="152" r="4" fill="#3b4757"/><circle cx="107.7" cy="152" r="4" fill="#3b4757"/><circle cx="120.8" cy="152" r="4" fill="#3b4757"/><circle cx="133.9" cy="152" r="4" fill="#3b4757"/><circle cx="147" cy="152" r="4" fill="#3b4757"/><circle cx="160.1" cy="152" r="4" fill="#3b4757"/><circle cx="173.2" cy="152" r="4" fill="#3b4757"/><circle cx="186.3" cy="152" r="4" fill="#3b4757"/><circle cx="199.4" cy="152" r="4" fill="#3b4757"/><circle cx="212.5" cy="152" r="4" fill="#3b4757"/><circle cx="225.6" cy="152" r="4" fill="#3b4757"/><circle cx="238.7" cy="152" r="4" fill="#3b4757"/><circle cx="251.8" cy="152" r="4" fill="#3b4757"/><circle cx="264.9" cy="152" r="4" fill="#3b4757"/><circle cx="278" cy="152" r="4" fill="#3b4757"/><circle cx="291.1" cy="152" r="4" fill="#3b4757"/><circle cx="304.2" cy="152" r="4" fill="#3b4757"/><circle cx="317.3" cy="152" r="4" fill="#3b4757"/><circle cx="330.4" cy="152" r="4" fill="#3b4757"/><circle cx="343.5" cy="152" r="4" fill="#3b4757"/><circle cx="356.6" cy="152" r="4" fill="#3b4757"/><circle cx="369.7" cy="152" r="4" fill="#3b4757"/><circle cx="382.8" cy="152" r="4" fill="#3b4757"/><circle cx="16" cy="169" r="4" fill="#3b4757"/><circle cx="29.1" cy="169" r="4" fill="#3b4757"/><circle cx="42.2" cy="169" r="4" fill="#3b4757"/><circle cx="55.3" cy="169" r="4" fill="#3b4757"/><circle cx="68.4" cy="169" r="4" fill="#3b4757"/><circle cx="81.5" cy="169" r="4" fill="#3b4757"/><circle cx="94.6" cy="169" r="4" fill="#3b4757"/><circle cx="107.7" cy="169" r="4" fill="#3b4757"/><circle cx="120.8" cy="169" r="4" fill="#3b4757"/><circle cx="133.9" cy="169" r="4" fill="#3b4757"/><circle cx="147" cy="169" r="4" fill="#3b4757"/><circle cx="160.1" cy="169" r="4" fill="#3b4757"/><circle cx="173.2" cy="169" r="4" fill="#3b4757"/><circle cx="186.3" cy="169" r="4" fill="#3b4757"/><circle cx="199.4" cy="169" r="4" fill="#3b4757"/><circle cx="212.5" cy="169" r="4" fill="#3b4757"/><circle cx="225.6" cy="169" r="4" fill="#3b4757"/><circle cx="238.7" cy="169" r="4" fill="#3b4757"/><circle cx="251.8" cy="169" r="4" fill="#3b4757"/><circle cx="264.9" cy="169" r="4" fill="#3b4757"/><circle cx="278" cy="169" r="4" fill="#3b4757"/><circle cx="291.1" cy="169" r="4" fill="#3b4757"/><circle cx="304.2" cy="169" r="4" fill="#3b4757"/><circle cx="317.3" cy="169" r="4" fill="#3b4757"/><circle cx="330.4" cy="169" r="4" fill="#3b4757"/><circle cx="343.5" cy="169" r="4" fill="#3b4757"/><circle cx="356.6" cy="169" r="4" fill="#3b4757"/><circle cx="369.7" cy="169" r="4" fill="#3b4757"/><circle cx="382.8" cy="169" r="4" fill="#3b4757"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">232 studies on styles</text><circle cx="20" cy="203" r="5.5" fill="#facc15"/><text x="34" y="208" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">24 had a comparison group</text></svg>
```

Twenty-four out of 232. The rest describe a system, report an experience, argue. That does not make the studies useless. It makes the word "measured" improper.

The survey brings two more warnings. The first: **the studies disagree**. On the efficiency of pipe-and-filter, the authors cite three papers that treat it as a strength and one that treats it as a weakness, and conclude that it can be both [@farshidi2020, p. 15]. The second: even where there is agreement, it is not total. On reuse in layers, 17 of 20 studies speak of a strength, two point to difficulties and one says it is a weakness [@farshidi2020, p. 17].

Whoever reads only the cell sees "reuse: high". Whoever reads the origin sees seventeen reasoned opinions, three disagreements and no measurement of their own system.

## When someone does measure, the answer is "it depends on what"
There are experiments, few and recent. They deal with patterns smaller than a style, because those fit in a laboratory.

**Performance.** Willem Meijer, Catia Trubiani and Aldeida Aleti set up a reference system in the cloud and measured three patterns, pipes and filters among them, against the predictions of a mathematical model. The general behaviour matched. The absolute numbers did not always: for pipes and filters, the average deviation reached 18%. The performance of the sequence is limited by its slowest stage, and **which stage is slowest changes with the mix of requests** [@meijer2024, p. 29 to 31 of the manuscript]. A fixed performance score for the style has no way of recording that.

**Energy.** Xingwen Xiao, Chushu Gao and Justus Bogner tested three tactics and three patterns in a demonstration online shop, with three load levels. All of them reduced consumption at one level or more, by up to 5.6%. Response time worsened by up to 25.9% in some and improved by up to 72.5% in others. Three techniques worsened maintenance [@xiao2025, p. 1]. The same technique changed sign with the load: swapping the network intermediary made the response 25.9% slower at low load and 11.5% faster at medium load [@xiao2025, p. 7]. A cell in a table would have to pick one of the two numbers. And even a paper's abstract loses something: it speaks of an improvement of up to 72.5%, and the table in the text itself gives 81.5% at one of the loads.

**The opinion of those who use them.** Guilherme Vale and colleagues interviewed nine practitioners about 14 patterns. Many of the gains and losses reported matched the documentation, and others appeared that it did not contain. One detail stands out: when the authors asked for a **metric** for each quality, people tended to answer with a **technique** for improving it, and had to be asked again [@vale2022, p. 1 and 6]. These are nine interviews, and the scene is familiar. We ask "how do you measure scale?" and hear "we use automatic scaling".

**A questionnaire.** Robin Lichtenthäler and colleagues asked 42 professionals which characteristics of cloud systems affect which qualities. The model the authors had drawn from the literature was partly confirmed and needed revising. They warn that there are few answers per characteristic for comparing the **strength** of the effects [@lichtenthaler2023, p. 1 and 7]. That is the information a catalogue with five stars pretends to have.

::: debate So what is the catalogue for?
One position: without measurement, the table is folklore, and folklore with scores is worse, because it looks like science. Another: the knowledge of someone who has built a hundred systems is worth a great deal, even with no comparison group, and nobody is going to build the same bank twice in order to compare.

This lesson sides with the second, on one condition. The catalogue is a list of **questions**, made by experienced people. "This style tends to suffer with the order of events" is an excellent question for your case. "This style scores 2 for simplicity" is not an answer. Those who use weights and scores to decide will find, in [aula:matrizestilo], how to test whether the result survives a change in the scores.
:::

## Case 1: four good parts, five years of work
In 1995, David Garlan, Robert Allen and John Ockerbloom told the story of a project of their own. They needed a design environment and decided to put it together from four ready-made products: a database, a screen builder, a system of notices between programs and a remote call mechanism. All used compatible languages, all had been used in other projects, and the team had the source code. The first version that worked took two years and about five person-years. It came out huge, slow and hard to maintain [@garlan1995, p. 2].

The cause they found was one of style. Three of the four products assumed they owned the program's main loop, each in its own way, and the loops did not fit together [@garlan1995, p. 4]. The database assumed that every tool talked only to it, in a star, and never to one another [@garlan1995, p. 5]. None of these assumptions was written down.

The authors named the problem **architectural mismatch** and insisted on one point: the people who made the products were neither lazy nor incompetent [@garlan1995, p. 3]. Each part was right within the style it assumed. The error lived between them.

It is one team's account of itself, with no comparison, and it is more than thirty years old. It stays useful because the question it teaches has not aged. Before buying a part, ask: **does it assume that it commands, that it obeys or that nobody commands?** Anyone who has joined a management system that wants to call everybody to a scheduler that wants the same knows the answer.

## Case 2: four attempts at an oscilloscope
Garlan and Shaw's report contains an industrial case that deserves more fame. Tektronix makes oscilloscopes, devices that show electrical signals on a screen. The program inside them was growing, each division of the company started from scratch, and switching modes was slow. A joint project looked for a common style. There were four attempts [@garlan1994, p. 22 to 25].

1. **Objects.** The team listed the data types: waveform, signal, measurement. The list became clear, and how the parts fitted together did not. Does the measurement belong to the waveform or stay outside it?
2. **Layers.** Signal at the bottom, screen at the top. The drawing pleased at first sight and was the wrong model: whoever uses an oscilloscope needs to handle every layer, and not only the top one.
3. **Pipeline.** The signal comes in and is transformed step by step until it becomes an image. It matched the way the engineers already thought. It did not say where the person steps in.
4. **Pipeline with controls.** Each filter gained a setting input, separate from the path of the signal. The person changes the setting, and the signal keeps running.

The fourth was the basis for the next generation of devices, according to the authors. It is the account of people who took part in the research, with no company to compare with.

The value lies in the first three. Each was abandoned for a reason that can be written in one line, and the reason came from **watching the person who uses the device**. No table of scores would have said that layers do not suit an oscilloscope. Notice the result as well: the final style is in no catalogue under that name. It is a known style, adapted. The authors conclude that pure styles usually need this [@garlan1994, p. 26].

## Case 3: the name that survived without the rules
Fielding described REST in 2000 as a set of constraints with reasons. Seventeen years later, he and colleagues wrote an assessment. The style influenced the web and a great deal of research. It also became a buzzword, used to defend assorted arguments, confused with the mere use of HTTP and criticised for not being a programming tool [@fielding2017].

The case shows the most common illness of famous styles. The name travels faster than the rules. The team says "it is REST", "it is microservices", "it is event-driven", and the sentence ends the conversation instead of opening it.

The remedy fits into a one-minute question: **which rule of this style do we not keep, and what strength do we lose by that?** A team that answers is using the style. One that takes offence is using the name.

## Case 4: not even the author can say which style it is
If a style were a sharp property of the code, a program could recognise it. João Pedro Moura and Breno Miranda, of the Federal University of Pernambuco, Brazil, tried. Their program reads applications written in Kotlin and infers the pattern used to organise the screens. Compared with what the authors of the applications declared, it got 67 of 96 right, or 69.8%, well above a random guess [@moura2026, p. 1 and 8].

The three in every ten that are left have two readings. The program may have been wrong. Or the author declared one pattern and wrote another. The researchers themselves list hybrid designs and code that drifted from the plan among the difficulties [@moura2026, p. 1]. The study does not separate the two causes, and neither can we. Both are reasons to check the style in the code before arguing about it.

Another piece of Brazilian research looked at what happens when a machine improves the design. Thainá Mariani, at the Federal University of Paraná, showed that search programs which reorganise an architecture to improve its metrics may break the rules of the style along the way. She created operations that respect them and reported better solutions with the style preserved [@mariani2015]. Replace "search program" with "assistant that writes code", and the warning becomes current: **the metric improves, and the style vanishes without anyone deciding it**. The transposition is ours.

## Six wrong readings of a card
| What people read | What is usually true | The question that mends it |
|---|---|---|
| "Scale: high" | One part scales, if the load falls on it | Which part takes the load, and can it grow on its own? |
| "Low coupling" | The code does not know the other side; the message format does | If I change this field, who finds out, and when? |
| "Fault tolerant" | A failure stays isolated, if someone decided what to show in its place | What does the person see when this part is out? |
| "Simple" | There are few parts; the complexity is inside them | How long before someone new can change something safely? |
| "Used by large companies" | They have the people to sustain it | How many people there look after the platform alone? |
| "Evolves well" | It evolves well in the direction the style foresaw | What would be the worst possible change for this style? |

The last question yields the most. Every style has a change that destroys it: the stage that has to go back, in a pipeline; the field that crosses everything, in layers; the write that must hold in two places, in services. Whoever knows the worst change for their own style recognises the dangerous request on the day it arrives, and negotiates before accepting.

## When not to open the catalogue
There are situations in which comparing styles is a way of putting things off. If the team does not yet know what the system has to do, the bet about change does not exist, and the choice will be a matter of taste. Start with whatever is cheapest to undo; [aula:reversivel] deals with that sum. If the pain is a slow query or a full disk, the remedy is local, and changing style would be treating a fingernail with surgery. And if the decision has already been taken by someone with the power to take it, a staged comparison spends people's trust. It is better to ask for the reason to be written down and to work on the costs.

## Who pays when the style is chosen by its name
Go back to the publisher's table. Tomás wants four pieces, and there is an honest reason: independence. There is also what the research on CVs showed. Nobody has to act in bad faith for the interest of those who build to weigh more than that of those who use.

People who are not at the table usually pay first. The person in customer service, who now looks at three screens to answer one question. Whoever joins the team two years later and inherits four units without knowing why. Whoever is on call. A style shares out work and discomfort among people, and a card that speaks only of the system's qualities hides that.

One more line solves half the problem: **who is woken, who waits and who looks at more screens if we choose this one**. It is Alexander's question, in a size for Monday morning.

## The style that had already been announced
There is a more delicate case than choosing by name: finding out that the name has already been promised in public. The scene is fictional, set in a cooperative that makes wine from the grapes of 340 families.

At the November assembly, Renan, the technology manager, said into the microphone: "we are going to be the first winery in the region with an event-driven architecture". There was applause. The chair repeated the sentence to a newspaper. On Monday, the team of five found out from the newspaper.

Today's system is layered, in a single unit. At harvest, the lorries arrive, the weighbridge weighs, the laboratory measures the sugar, and payment goes out on the 10th. The harvest starts in seven weeks.

### What the word bought, in truth
It would be comfortable to laugh at Renan. First look at his inbox. In March, the vacancy for "system maintenance" had 3 applications. The same vacancy in December, with the new word, had 19. Two people on the team had been talking to other companies, and one of them decided to stay. The name is already paying, and not one line of the system has changed.

Barry Staw and Lisa Epstein studied something similar in large companies, with fashionable management techniques such as total quality and teams. The companies associated with them did **not** have better economic performance. Even so, they were more admired, seen as more innovative and better managed, and their chief executives were paid more [@stawepstein2000]. We read the abstract. These are management techniques, and not software styles, and the link does not prove that the fashion caused the admiration. It is a reason to take Renan seriously: looking modern has a return, and it does not land in the same pocket as the on-call rota.

### Seven weeks fit in one sum
Gil, who leads the team, did not reply "that is a fad". He did the sum:

| Item | Weeks of one person |
|---|---|
| Available until harvest: 5 people for 7 weeks | 35 |
| Harvest preparation that must happen | 14 |
| **Left over** | **21** |
| Moving the whole system to events | 26 |
| Moving only the stretch from weighbridge to grower's notice | 8 |

The whole system does not fit. The stretch does, and leaves 13 weeks to spare. It also has a reason that does not depend on the newspaper: today, when the laboratory stops, the weighbridge stops with it, and the queue of lorries reaches the road. Weighing and notifying without waiting for the laboratory is an honest use of the style.

One question separates the two cases: **if nobody could ever know the name of what we did, would we still do this?** For the weighbridge, the team said yes. For payment, which has to balance to the penny on the 10th, it said no.

### The sentence, in three versions
Gil took Renan the table and three ways of telling it.

1. *"The event-driven architecture will wait until after the harvest."* It is true, and it leaves Renan alone with the promise.
2. *"We are already event-driven"*, said after plugging in any old queue. Everyone looks good until the first technical visit.
3. *"This harvest, weighing will run on events: the lorry no longer waits for the laboratory. Payment stays as it is, because it has to balance exactly. In May, with the harvest data, we decide the next stretch."*

Renan took the third, after a long silence. It costs him a correction in front of the people who applauded. It costs the team the upkeep of two styles at once, with one more kind of defect to know at five in the morning. And it costs those who came through the vacancy: 19 people read a promise larger than the job. Gil changed the advertisement before the first interview.

Gil gave way too. He thought that not even the weighbridge needed to change this year, and said so in writing. He lost the argument and took on the deadline.

::: exercicio Correct the announcement without contradicting anyone
The director of a chain of nurseries told parents that "the system now runs on microservices". The team has three people, and only the photo module will be separated, because it fills the disk. Write the corrected announcement, in up to three sentences, for the same parents.
:::
::: solucao
One version: "The children's photos will now live in a separate service, so that sending them no longer slows the diary down. The diary, enrolment and messages stay where they are, because they work well together. In June we will tell you whether the slowness has gone."

**Marking, from 0 to 5.** Says what changes for the reader (2). Says what does not change and why (1). Does not use a name that the system fails to live up to (1). Sets a date for reporting the result (1). Parents do not need the name of the style; if it appears, it has to be true.
:::

**One step up.** A principal gets there before the assembly: she offers management a sentence that is good to say **and** that the system can keep. A director pays attention to what she applauds. That night the cooperative applauded the name of a style. In March nobody had applauded the harvest that closed without a queue on the road, and Renan was there to hear the difference.

# agora
## A card you can fill in within twenty minutes
Use this card for each style that reaches the table, including today's. It has been filled in for Tomás's proposal, with four units.

| Question | Answer for Folha Miúda, four units |
|---|---|
| Which rule defines the style? | Each module is installed alone and keeps its own data |
| Which property does the rule guarantee? | Changing one module does not force the others to be installed |
| What does the rule forbid? | Saving order and payment in one go |
| Which change are we betting will come? | The courier changes its rules every month |
| Where does the bet come from? | From history: 9 of the last 12 changes were in shipping |
| Which rule do we already know we will break? | The nightly report reads all four databases directly |
| What strength do we lose by that? | The format of each database becomes the report's contract |
| Who is woken, who waits, who looks at more screens? | Three people for four units; customer service now looks at two screens |
| What would make us go back? | Two months in which all four always change together |

The card did its work before the vote. The fourth and fifth rows say that only **one** module changes on its own. That is the argument for two units, and not for four. The numbers are invented.

## A 45-minute meeting to choose a style
1. **Five minutes.** Each person draws today's system, alone. Compare the drawings. If they are very different, the meeting already has another subject, and a more urgent one.
2. **Ten minutes.** Read the last twelve changes and the last five outages. Write the bet in one sentence: "what will change most is…".
3. **Fifteen minutes.** Fill in the card above for **two** styles, one of them being the current one. The current one always goes in. It has an advantage that no other has: you already know where it breaks.
4. **Ten minutes.** Swap sides. Whoever defended a style writes its worst day, with a time and the name of the person who answers.
5. **Five minutes.** Write down what would make you turn back and who will watch for that sign. Set the date.

The script is a proposal from this lesson, with no study comparing it with others. If there is time for only one step, choose step 2.


## Exercises
::: exercicio 1. Which style is this?
A fictional clinic has a system in which five programs (diary, patient records, billing, stock and reports) read and write in the same tables. On the board, the team drew five boxes in a row, with arrows from one to the next, and wrote "layered architecture". (a) Which style does the code follow? (b) What strength does the team believe it has, and does not? (c) What strength does it have and not notice?
:::

::: solucao
(a) Central repository: the real connector is the shared table, and not the drawn arrow.

(b) It believes that changing the diary affects only the patient records. In fact, changing the table of people affects all five.

(c) The data is coherent at a single point. Billing never disagrees with the diary about who the patient is. It is also cheap to add a sixth program that reads everything. If the clinic replaces this design with services that keep their own data, it will lose that first, and nobody should find out afterwards.
:::

::: exercicio 2. The arrow that looked harmless
In the program of step 1, the team wants shipping to tell the order without losing the "no loop" rule. (a) Propose two designs. (b) Run the program with each. (c) What does each one charge?
:::

::: solucao
(a) *First:* shipping records the status in a new part, `status`, and the order looks it up. The arrows are `shipping → status` and `order → status`. *Second:* shipping publishes a notice in a part called `notices`, and the order subscribes. If an arrow stands for "who calls whom", the drawing depends on who starts: `shipping → notices` and `order → notices`.

(b) Write the arrows for each case and add the new part at the end of `levels`. Both pass "no loop" and fail "layers" and "pipeline".

(c) In the first, the order has to ask from time to time, and the information arrives late. In the second, there is one more part to run, and the order of the notices is no longer obvious. In the program, both end up with the same arrows. The difference between them is the connector, which the list of arrows does not store. That is the limit described in step 1.
:::

::: exercicio 3. Whose outage is it?
In the last twelve months, the shop stopped ten times: three because of a machine failure and seven because of a defect in the payment module, always after a release. Ninety-five per cent of visits only browse the catalogue. (a) Does splitting payment into its own unit help purchases? (b) Does it help visitors? (c) Propose something cheaper that attacks the seven outages.
:::

::: solucao
(a) No. A purchase needs payment wherever it lives. By the theorem, the module factor does not change, and the new unit adds a cause of failure.

(b) A great deal. The seven outages stop bringing down the catalogue for 95% of visits. The three machine ones remain, now in two units.

(c) The seven outages came after releases. Going back to the previous version in two minutes, or releasing first to a small share of people, shortens all seven for everyone, buyers included. It costs less than splitting and does not prevent splitting later. The complete answer says both things: the cut protects browsing; a fast way back protects purchases.
:::

::: exercicio 4. Guarantees that do not fit together
A proposal promises: "an event-driven architecture, in which each service publishes without knowing who listens, and the person receives on screen the confirmation that every department has processed the order". (a) Write the two constraints. (b) Show that no drawing meets both. (c) What weaker promise does fit?
:::

::: solucao
(a) $r_1$: the publisher does not know the listeners, nor how many there are. $r_2$: the answer to the person leaves only after every listener confirms.

(b) To meet $r_2$, someone must know who "every" is, in order to know when to stop waiting. If it is the publisher, $r_1$ falls. If it is a third part that knows the list, then it knows the listeners, and the list has to be updated for each new one. The promised strength, adding a listener without telling anyone, has gone. With $r_1$ understood as applying to the whole system, the intersection is empty.

(c) "The person receives at once the confirmation that the order was recorded, and sees each department confirm as it happens". The departments that confirm are a known list, and others may listen without joining it. The single confirmation was lost. A design that exists was gained.
:::

::: exercicio 5. Change the bet
In the program of step 3, the weights of the first future are 0.8, 0.1 and 0.1. (a) Keeping the weights of order and neighbour equal to each other, from what weight of the format do objects start to beat the pipeline? (b) What does that say about the choice?
:::

::: solucao
(a) Call $f$ the weight of the format and $(1-f)/2$ each of the others. Objects: the format touches 1 part, the order touches 1 and the neighbour touches 3. The expected value is $f + 4(1-f)/2 = 2 - f$. Pipeline: the format touches 4, the order 1 and the neighbour 1. The expected value is $4f + (1-f) = 1 + 3f$. Objects win when $2 - f < 1 + 3f$, that is, $f > 0.25$.

(b) With three possible decisions, a quarter of the changes being in the format is already enough to turn the choice. The decision is sensitive to the bet and barely sensitive to fine tuning: if history shows 60% or 80%, the answer is the same. Decimal places are worth discussing only near 25%.
:::

::: exercicio 6. Build a style from nothing
A fictional sewing cooperative is going to make a system for taking orders at fairs where the internet fails. Starting from the null style, add three rules, one at a time. For each, say what it buys, what it charges and which following rule pays that charge.
:::

::: solucao
One possible derivation, among several.

*Rule 1:* each phone keeps its own orders and works alone. Buys: selling without internet. Charges: two people may promise the same one-off piece.

*Rule 2:* one-off pieces are shared out before the fair, and each phone sells only its own. Buys: nobody promises what belongs to someone else. Charges: a piece sitting idle on one phone cannot be sold on another.

*Rule 3:* when there is a signal, the phones exchange the list of what has been sold, and whoever has an idle piece may hand it over. Buys: fewer idle pieces. Charges: handing over needs an explicit agreement, and an exchange may arrive late.

What is assessed is the chain: each rule answers a charge from the one before. Whoever starts with "a central server with a copy on the phones" can also reach a good design, as long as they say what happens at the fair with no signal. Whoever writes three advantages and no charge has not derived a style. They have made a brochure.
:::


::: exercicio 7. Qualifying question: the library network
The fictional Jatobá Network has 12 municipal libraries and a nine-year-old system, with one unit and one database. The team has five people. The new head of the department received from a consultancy the proposal to "migrate to event-driven microservices". The data:

- The consultancy shows a table in which the proposed style scores 5 for scale, 5 for evolution and 2 for simplicity. The current one scores 1, 2 and 5. The totals are 12 to 8. The source of the table is "team experience".
- Of the last 40 changes, 26 touched the loans table, and 19 of those also touched the screen and the report.
- The system went down four times in the year: three for lack of disk space and one because of a defect.
- In the January holidays, visits to the catalogue are six times higher than normal, and the search becomes slow. Loans do not increase.
- A new municipal law requires each person's reading history to be deleted 30 days after a book is returned.
- One of the five developers said, in a private conversation, that they want to leave in six months and would like to learn events before that.

Write an opinion of up to one page. There is more than one defensible answer.
:::

::: solucao
**What the data says.** The consultancy's table adds up opinions with no origin and treats the three qualities as if they were worth the same. If simplicity has double weight, it gives 14 to 13. With triple weight, 16 to 18, and the winner changes. It cannot be the argument.

The changes travel together: in 19 of 26, database, screen and report. Cutting into services along those lines would turn one change into three coordinated releases. The outages are about disk. There is one real pain: searching the catalogue in January, a read, at one point.

**Answer A.** Keep the single unit. Add a read copy of the catalogue, with memory, switched on in December and off in February. A disk alarm. Attack the 19 triple changes with a loans module that has a clear interface, on the inside. Review in a year.

**Answer B.** Split only the public catalogue into a unit of its own, because it has a different load pattern and a different audience, and leave the rest together. It is more work than A and keeps the catalogue up when the internal system goes down. Five people look after two units.

**The law.** It is the fact that presses hardest on the style and the one the proposal does not mention. With events, the loan history tends to be copied into each listener and kept in the queue. Deleting within 30 days comes to require deleting in all of them. With a single database, it is one routine. That does not forbid events. It requires the notice not to carry the person's name.

**The private conversation.** It does not go into the opinion. It is not yours to tell, and using it would expose a colleague. What may be written is the general risk, with no name: the knowledge sits in five people, and a new style with nobody to run it is fragile. It is also worth thinking, outside the document, about how to offer learning to those who want it, in a small project.

**Marking criteria (10 points).** Questions the origin of the scores and tests the total with another weight (2). Reads the 19 joint changes as an argument against that cut (2). Separates the January pain from the rest (1). Notices the effect of the law on copies of data (2). Protects the private conversation and still deals with the risk (1). The recommendation has a trigger for review (1). Recognises what is good in the proposal, for example the case in which the libraries came to have teams of their own (1). Whoever rejects the proposal by saying that "microservices are a fad" gets the conclusion right and loses half the points.
:::

## A research project that fits into five months
**Question.** Do the scores that professionals give to architectural styles agree with one another more than they would by chance?

**Method.** Gather 20 to 30 people with experience in two styles or more. Give all of them three descriptions of systems, one page each. Half receive the description with the name of the style. The other half receive the same description with the rules and without the name. Each person gives scores from 1 to 5 for four qualities and writes one line of justification.

**Measures.** Agreement between raters for each quality, for example with Krippendorff's alpha. Average difference between scores with and without the name. The share of justifications that cite a rule of the style.

**Threats.** Those who agree to take part like the subject. Three descriptions do not represent the systems that exist. The person may recognise the style without the name: ask at the end which one they thought it was. Write down beforehand what difference would be large enough to matter.

**What would change practice.** If agreement is low, tables with one person's scores should leave the meeting room. If it is high with the name and low without it, what we measured was fame.

# lembrar
## Shape or effect: the debate beneath every catalogue
There are two ways of organising knowledge about styles, and they are still in dispute.

One organises by **shape**. Which parts, which links, which control. It is the tradition of Garlan, Shaw and Clements [@garlan1994; @shaw1997]. It lets us recognise, name, check by program and teach. The price, pointed out by Fielding, is that the person with a problem cannot find the way in.

The other organises by **effect**. Which property each rule brings. It is the tradition of Fielding, and the review by Farshidi and colleagues is its large-scale version [@fielding2000; @farshidi2020]. It answers the question of the person choosing. The price is that the effect depends on the system, the load and the connector. Fielding himself assessed the styles for **one** kind of application, warned that the conclusions held for it and called his own table a gross simplification [@fielding2000, sections 3.1.2 and 3.1.3].

The division is less clean than it looks, and credit is due to those who were criticised. Shaw and Clements's paper ends with a list that starts from the **problem**, and not from the shape. The authors present it as a stopgap, until someone organises the knowledge of each field [@shaw1997, p. 10 and 11]. Three examples, in our own words:

- If the work divides into successive stages, think of a pipeline. If each stage can begin before the previous one ends, all the more so.
- If the representation of the data is likely to change during the life of the program, think of abstract types, which hold the change in a few parts.
- If there is a reason for the announcer not to know who listens, think of events.

The second rule says the same as our program in step 3 worked out: when the bet is on a change of format, objects win. The program adds what the sentence does not say, which is the point at which the answer turns. None of the fifteen rules mentions how many people look after the system, what the company already runs or who gets woken up. In 1997, context still meant the context of the technical problem. The line on the card that asks about the team was added later, by the experience of a great many people, and still has no table that measures it.

Each is right at a certain hour. Use shape to find out which style you **are in**. Use effect to decide where to **go**. Most meetings begin with the second question without having answered the first.

## What is still open
::: aberto How much of a score is the style, and how much is the rest?
The experiments we found measure small patterns in a demonstration system [@meijer2024; @xiao2025]. We do not know how much of the difference between two real systems comes from the style and how much from the team, the language, the age of the code. **How to investigate:** the same set of requirements, built by several teams in two styles, with the same changes requested afterwards. **Threat:** with students, the system is small; with professionals, the cost is high and few teams take part. A result with eight teams would still be more than we have.
:::

::: aberto Can the style be recognised in the code with confidence?
Moura and Miranda's program got about seven in ten screen patterns in Kotlin right [@moura2026, p. 1]. If recognition improves, the question "which style does this system follow today?" will have a daily answer, and losing a style becomes an alarm. **How to investigate:** separate the program's error from the person's, by asking two experts to classify the cases in which program and author disagree. **What would change this lesson's conclusion:** if the experts also disagreed with each other, a style would be less a property of the code and more an agreement among those who look.
:::

::: aberto Does the fame of a style change how it is judged?
We know that fashion weighs on job adverts and CVs [@fritzsch2021, p. 1]. In this search, we did not find a study measuring whether the **name** of a style changes the score that experts give to the same design. The project in the part "Your turn" attempts that on a small scale.
:::

## What to take from this lesson
**A style is a rule.** Permitted parts, permitted links, forbidden combinations. Without the rule, only the name is left.

**The strength is what the rule guarantees. The cost is what it forbids.** Read both in the same sentence.

**Units of delivery and style of connection are two choices.** Answer both.

**Bet on a change.** No style copes well with all of them. Look for your bet in the history.

**Ask what went down.** Splitting units does not help those who need them all. It helps those who need few.

**Treat the score as a question.** Of 232 studies gathered, about one in ten had something to compare with.

**Say which rule you already break.** A team that can answer is using the style.
