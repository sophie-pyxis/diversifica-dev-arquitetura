# ideia
## A knowledge graph is a list of short statements that hold for a period
The lesson's pinboard has pieces of string. In the computer, each piece of string becomes a row with five fields: who, does what, to whom, since when, until when. The rest of this lesson is about what you gain, and what you risk, when many of those rows are read one after another.

::: definicao Graph with types and periods
Let $V$ be a set of **nodes** and $T$ a set of link **types**. A graph with periods is a finite set of **links** $(u, t, v, s, e)$, where $u, v \in V$, $t \in T$ and $s < e$. Each one asserts: "$u$ has the relation $t$ with $v$ at every instant $x$ with $s \le x < e$". The **snapshot** at instant $x$ is the set of triples $(u, t, v)$ from the links that hold at $x$.
:::

The start is included and the end is left out, for the reason proved in [aula:scd]. The period here is the period of **validity**, when the statement holds in the world. The day someone recorded it is another piece of data, and it lives with the source, in [aula:fatofonte].

Notice what the definition does not bring: nothing says what "looks after" means. That is the ontology's work, in [aula:ontologia]. The graph stores who is linked to whom. The ontology says what the link means.

## The name became famous in 2012, and the definition is still disputed
The phrase has appeared in the literature since at least 1972. Today's use comes from 2012, when Google announced its own; other companies followed with announcements of theirs [@hogan2021, p. 1 of the arXiv version]. Hogan and colleagues warn that the definition is contested, with proposals that contradict each other. They adopt an inclusive one: a graph of data intended to gather and convey knowledge of the real world, with nodes that stand for things of interest and links that stand for relations between them [@hogan2021, p. 2 of the arXiv version].

The word "intended" carries weight. By their definition, what separates a knowledge graph from any other graph is the **intention**, and not the technology. A table with five columns will do. A specialised database with nobody answering for the statements will not.

## Three families store the same statement, and disagree on where to put the date
| Family | How it stores "Rui looks after the gate" | Where the period goes |
|---|---|---|
| Triples (RDF) | three parts: subject, predicate, object | outside the triple, through some device |
| Property graph | the link has an identity and fields of its own | in the link's fields |
| Relational table | one row | in two columns |

The triple model is openly **atemporal**: an RDF graph is a still photograph [@rdf12, section 1.6]. To speak *about* a statement, you have to turn it into a thing. Hogan and colleagues show three ways of doing this with extra nodes, and another three in which the link itself receives a name or fields [@hogan2021, p. 21 and 22 of the arXiv version]. In 2007, Gutierrez, Hurtado and Vaisman proposed putting time inside the model, with links labelled by intervals, and showed that this adds no asymptotic cost to entailment; we read the abstract [@gutierrez2007].

Version 1.2 of RDF, still at the candidate recommendation stage in November 2026, lets you quote one triple inside another. One detail of it holds for any system: the quoted statement is **not** being asserted [@rdf12, section 1.5]. "Beto said that Rui looks after the gate" records what Beto said. The scene in this lesson is born from someone who lost that distinction.

## Neighbours it is confused with
- **Lineage**, in [aula:catalogo]: a graph with a single type of link, "was made from". The search with memory and its proof are there.
- **Organisation chart**: a tree, in which each person has one manager. Here the same person may have ten links of six types.
- **Graph database**: a program. A knowledge graph is a content, and it can live in a relational database, as the section on performance discusses.
- **Social network**: it answers who talks to whom. Using it to measure people is another subject, with other safeguards, in [aula:metricaspessoas].

# imagine
## The pinboard gets the tag right and hides who pinned the string
The pinboard gets three things right. The type is in the colour. The period is on the tag. And changing the coach adds a piece of string instead of pulling another off.

It misleads in three places.

**On the pinboard, you see the whole wall.** With three photos, nobody confuses "coaches" with "lives near". With 60 thousand photos, you see only what the question brings. A type forgotten in the query does not show up as string of the wrong colour. It shows up as one more name on a list.

**On the pinboard, whoever pins the string is usually in the photo.** In a system, a person can be given a link without knowing. Somebody ran a program that read the history and drew a conclusion.

**Missing string does not draw attention.** A photo with no thread may be someone who coaches nobody, or someone nobody asked. The two readings, closed world and open world, are in [aula:ontologia]. For this subject, keep the short rule: "no owner recorded" and "no owner" are different statements, and the screen should show the first.

# preveja
## "If they are two steps apart, they are related"
Two steps sound like very little. Rui took part in a project, so did Noa, so they know each other. The intuition works until a node linked to everybody turns up.

::: experimento One shared node links almost everyone to almost everyone
There are 200 people in 40 projects of five. Then a mailing list with all of them comes in. The program counts the pairs of people who share a node. Write down a guess for the second line.
```python rodar
def pairs_two_steps_apart(groups):
    neighbours = {}
    for members in groups:
        for p in members:
            neighbours.setdefault(p, set()).update(members - {p})
    return sum(len(v) for v in neighbours.values()) // 2


projects = [set(range(i, i + 5)) for i in range(0, 200, 5)]
everyone = [set(range(200))]
print("projects only:", pairs_two_steps_apart(projects))
print("with the list:", pairs_two_steps_apart(projects + everyone))
```
:::

A node with $d$ neighbours creates up to $d(d-1)/2$ pairs two steps apart. With 5, that is 10. With 200, it is 19,900. A single new node multiplied the pairs by almost 50, and no useful information came in.

```svg alt="On the left, nine people in three groups of three; on the right, the same nine linked to one central point" legenda="The same nine people. Three small groups give 9 close pairs. One point shared by all gives 36, and none of them tells you anything."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M50 40L73 79" stroke="#6aaeff" stroke-width="2"/><path d="M73 79L27 79" stroke="#6aaeff" stroke-width="2"/><path d="M27 79L50 40" stroke="#6aaeff" stroke-width="2"/><circle cx="50" cy="40" r="7" fill="#6aaeff"/><circle cx="73" cy="79" r="7" fill="#6aaeff"/><circle cx="27" cy="79" r="7" fill="#6aaeff"/><path d="M140 40L163 79" stroke="#6aaeff" stroke-width="2"/><path d="M163 79L117 79" stroke="#6aaeff" stroke-width="2"/><path d="M117 79L140 40" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="40" r="7" fill="#6aaeff"/><circle cx="163" cy="79" r="7" fill="#6aaeff"/><circle cx="117" cy="79" r="7" fill="#6aaeff"/><path d="M95 124L118 163" stroke="#6aaeff" stroke-width="2"/><path d="M118 163L72 163" stroke="#6aaeff" stroke-width="2"/><path d="M72 163L95 124" stroke="#6aaeff" stroke-width="2"/><circle cx="95" cy="124" r="7" fill="#6aaeff"/><circle cx="118" cy="163" r="7" fill="#6aaeff"/><circle cx="72" cy="163" r="7" fill="#6aaeff"/><path d="M200 20V200" stroke="#334155" stroke-width="2" stroke-dasharray="5 5"/><path d="M300 106L368 106" stroke="#fb8b8b" stroke-width="2"/><circle cx="368" cy="106" r="7" fill="#6aaeff"/><path d="M300 106L352 150" stroke="#fb8b8b" stroke-width="2"/><circle cx="352" cy="150" r="7" fill="#6aaeff"/><path d="M300 106L312 173" stroke="#fb8b8b" stroke-width="2"/><circle cx="312" cy="173" r="7" fill="#6aaeff"/><path d="M300 106L266 165" stroke="#fb8b8b" stroke-width="2"/><circle cx="266" cy="165" r="7" fill="#6aaeff"/><path d="M300 106L236 129" stroke="#fb8b8b" stroke-width="2"/><circle cx="236" cy="129" r="7" fill="#6aaeff"/><path d="M300 106L236 83" stroke="#fb8b8b" stroke-width="2"/><circle cx="236" cy="83" r="7" fill="#6aaeff"/><path d="M300 106L266 47" stroke="#fb8b8b" stroke-width="2"/><circle cx="266" cy="47" r="7" fill="#6aaeff"/><path d="M300 106L312 39" stroke="#fb8b8b" stroke-width="2"/><circle cx="312" cy="39" r="7" fill="#6aaeff"/><path d="M300 106L352 62" stroke="#fb8b8b" stroke-width="2"/><circle cx="352" cy="62" r="7" fill="#6aaeff"/><circle cx="300" cy="106" r="17" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M368 106L300 106L248 62"/></circle><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="98" y="220">9 pairs</text><text x="300" y="220">36 pairs</text></g><text x="300" y="24" font-size="15" fill="#facc15" text-anchor="middle">mailing list</text></svg>
```

Nodes like this exist in every organisation: the building, the general mailing list, the badge system, the company. There are three ways out, in order of preference. Give those links a type of their own and do not walk along them. If you must walk along them, require the node in the middle to have few neighbours. If you cannot, show beside each answer where the path went through.

## "The right answer is all the paths"
Another costly intuition is to ask for "all the paths between A and B". As a rule, the person wants to know **whether** there is a path, or **which nodes** can be reached. The number of paths grows in a way those questions do not.

::: experimento Many paths, one answer
Each diamond offers two ways through. The program lists every path from the first node to the last.
```python rodar
import networkx as nx


def network(diamonds):
    g = nx.MultiDiGraph()
    for i in range(diamonds):
        for middle in ("a", "b"):
            g.add_edge(i, f"{middle}{i}")
            g.add_edge(f"{middle}{i}", i + 1)
    return g


def count(diamonds):
    g = network(diamonds)
    return g.number_of_edges(), sum(1 for _ in nx.all_simple_paths(g, 0, diamonds))


for n in (3, 6, 12):
    links, paths = count(n)
    print(n, "diamonds:", links, "links,", paths, "paths")
```
:::

That is $2^n$ paths for $4n$ links. With 40 diamonds, or 160 links, there would be more than a trillion. The question "can I get there?" still costs 160 steps.

This has already brought down the draft of a standard. In 2012, Arenas, Conca and Pérez showed that one version of SPARQL 1.1, the query language of RDF, required paths to be counted, and that any program faithful to it would therefore perform badly even in small cases. The fault was in the specification, and not in the programs; we read the abstract [@arenas2012]. The final text came to return pairs of nodes, without counting repetitions, for paths of free length [@angles2017, p. 26 and 32 of the arXiv version].

## "If the query came back empty, nobody looks after it"
The third bad prediction swaps absence of a record for absence in the world. When in doubt, make the query return one of three values: a name, "no owner, confirmed on such a date" or "no record". The second exists only if somebody asked.

# rodar
## The question is a small script of types
The lesson's challenge asked who to tell when "Decision 7" comes out. The program walked along `changes`, then along `feeds`, once, and looked for who looks after each system. What if the ticketing system feeds another, which feeds a third? The full question is: follow `changes`, then `feeds` **as many times as you can**, then `looks_after` backwards.

It is written like this: `changes · feeds* · looks_after⁻`. The asterisk means "zero or more times". The minus sign means "against the direction". It is a regular expression, like the ones that search text, only read over the links of a path. Mendelzon and Wood studied this kind of question in 1989, starting from a language in which the query was drawn on the screen [@mendelzon1989, p. 185].

To answer, carry two markers at once: which **node** you are at and which **part of the script**. The program walks over the pairs (node, state) and never repeats a pair.

::: experimento Who to tell, with a cycle in the middle
The payout feeds back into the gate, so there is a loop. Predict: does the program finish?
```python rodar
from collections import deque

edges = [
    ("Decision 7", "changes", "Gate"),
    ("Gate", "feeds", "Ticketing"),
    ("Ticketing", "feeds", "Payout"),
    ("Payout", "feeds", "Gate"),
    ("Rui", "looks_after", "Gate"),
    ("Noa", "looks_after", "Ticketing"),
    ("Iris", "looks_after", "Payout"),
    ("Rui", "knows", "Teo"),
]
# state: list of (type, direction, next state)
script = {
    0: [("changes", "forward", 1)],
    1: [("feeds", "forward", 1), ("looks_after", "back", 2)],
    2: [],
}


def answer(start, final=2):
    queue, seen = deque([(start, 0)]), {(start, 0)}
    while queue:
        node, state = queue.popleft()
        for kind, direction, following in script[state]:
            for by, k, to in edges:
                leaves, arrives = (by, to)
                if direction == "back":
                    leaves, arrives = (to, by)
                new = (arrives, following)
                fits = k == kind and leaves == node
                if fits and new not in seen:
                    seen.add(new)
                    queue.append(new)
    return sorted(n for n, s in seen if s == final), len(seen)


names, pairs = answer("Decision 7")
print("tell:", names)
print("pairs (node, state) visited:", pairs)
```
:::

It finishes, with seven pairs. Teo stayed out, although he is one step from Rui, because `knows` is not part of the script. That is the difference between "linked to" and a question.

## The double script always finishes and always gets it right
::: teorema An answer in time proportional to the graph times the script
Let $G$ be a finite graph with $m$ links and a script with $q$ states and $k$ steps. The search above returns exactly the nodes $v$ for which there is a path from the start to $v$ that fulfils the script. With the links grouped by node, it examines at most $m \cdot k$ combinations, with or without cycles.
:::
::: demonstracao
Build another graph. Its nodes are the pairs (node, state). There is a link from $(u, i)$ to $(v, j)$ when $G$ has a link from $u$ to $v$, in the direction asked for, with a type that takes the script from state $i$ to state $j$.

A path in $G$ that fulfils the script gives, step by step, a path in the new graph that ends in the final state. And a path in the new graph, once you forget the states, gives a path in $G$ that fulfils the script. So the question has become plain reachability in the new graph, and the search with memory solves it, as proved in [aula:catalogo].

Each link of the new graph comes from one link of $G$ with one step of the script, so there are at most $m \cdot k$ of them. The search looks at each one at most once.
:::

Read what the proof used: the path **may repeat nodes**. That freedom looks like carelessness, and it is what keeps the bill low.

## Forbidding repetition changes the difficulty, and not only the answer
Many people ask for "paths that never return to the same node", because a travel route that goes through the same city twice is odd. Angles and colleagues list four rules in use, and they give different answers to the same question [@angles2017, p. 24 and 25 of the arXiv version]:

| Rule | What it accepts | With a cycle in the graph |
|---|---|---|
| Any path | everything | infinitely many paths, finitely many nodes reached |
| Shortest | only those of minimum length | finite |
| No repeated node | each node once | finite |
| No repeated link | each link once | finite |

Mendelzon and Wood were surprised to discover the price of the third. Given a script as short as "an even number of links of type zero", deciding whether there is a path **with no repeated node** between two places is NP-complete [@mendelzon1989, p. 187]. Nobody knows a method that escapes explosive growth in every case. The question with repetition allowed costs $m \cdot k$.

The practical lesson fits in one question to whoever is asking: "do you need the route, or the list of who is at the end of it?". For telling people, the list will do, and repetition does no harm.

The new languages have put the choice in plain sight. The search pattern shared by SQL/PGQ, which adds graphs to SQL, and by the GQL language requires a request of free length to come with a limit, such as "no repeated link" or "one of the shortest", precisely because without it the query might never end [@deutsch2022, p. 17 and 18 of the arXiv version]. We read the article by people who took part in the design, from before the standards were published. The extract below shows the shape, with names of our own, and **was not run in this lesson**:

```sql
-- who to tell, in SQL with graphs (SQL/PGQ)
SELECT DISTINCT person
FROM GRAPH_TABLE (company
  MATCH ANY SHORTEST
    (d IS decision)-[IS changes]->(s1 IS system)
    -[IS feeds]->*(s2 IS system)<-[IS looks_after]-(p IS person)
  WHERE d.name = 'Decision 7'
  COLUMNS (p.name AS person));
```

# linhas
## Lines 4 to 6 hide a silent swap
The lesson's first three links use `key` to store the type. NetworkX treats `key` as the **identity** of the link between those two nodes. Lia looked after the gate until March, Rui took over, and in September Lia came back.

::: experimento The history that erased itself
Predict how many links appear in the first graph.
```python rodar
import networkx as nx

g = nx.MultiDiGraph()
g.add_edge("Lia", "Gate", key="looks_after", since="2025-01", until="2026-03")
g.add_edge("Rui", "Gate", key="looks_after", since="2026-03", until="2026-09")
g.add_edge("Lia", "Gate", key="looks_after", since="2026-09", until="9999-12")
for by, _, kind, d in g.in_edges("Gate", keys=True, data=True):
    print(by, kind, d["since"], d["until"])

h = nx.MultiDiGraph()
for by, since, until in [
    ("Lia", "2025-01", "2026-03"),
    ("Rui", "2026-03", "2026-09"),
    ("Lia", "2026-09", "9999-12"),
]:
    h.add_edge(by, "Gate", key=("looks_after", since), until=until)
print("with the start in the key:", h.number_of_edges(), "links")
```
:::

Two, and not three. Lia's return wrote over her first stint, with no warning. Asked about February 2025, the graph replies that nobody was looking after it.

The fault does not belong to NetworkX. Hogan and colleagues show the same hole with a political example: a person who was president of Chile twice. In a representation that gives the link no identity, the four years, two starts and two ends, float loose, and nobody knows which start goes with which end [@hogan2021, p. 22 of the arXiv version]. The rule that follows: **the identity of a link with a period includes the start of the period.** In a table, it is the key `(source, type, target, since)`.

## A path of true statements may never have existed
Line 10 filters each link by the month. With one step, that settles it. With several, a new question arises: did the statements on the path hold **at the same time**?

The gate fed the ticketing system from June 2025 to January 2026. Noa has looked after ticketing since March. "Decision 7" changes the gate from April. Every statement is true. Anyone who follows the three rings Noa through a pipe that was switched off before she arrived.

::: teorema When a path existed
The periods $[s_1, e_1), \dots, [s_k, e_k)$ have an instant in common if, and only if, $\max_i s_i < \min_i e_i$. In that case, the common instants form exactly the period $[\max_i s_i, \min_i e_i)$. Moreover, there is an instant common to all of them whenever each **pair** has a common instant.
:::
::: demonstracao
An instant $x$ is in every period when $s_i \le x$ and $x < e_i$ for every $i$, that is, when $\max_i s_i \le x < \min_i e_i$. Such an $x$ exists if, and only if, $\max_i s_i < \min_i e_i$. That proves the first two sentences.

For the last, let $a$ be the period with the latest start and $b$ the one with the earliest end. If $a$ and $b$ have a common instant, by the first part $s_a < e_b$. But $s_a = \max_i s_i$ and $e_b = \min_i e_i$, and the condition for all of them is met.
:::

The last sentence is useful in its own right: on a timeline, checking two by two is enough. On a plane that is false, because three circles can cross two by two with no point in common.

```svg alt="Three bars over time: changes from April, feeds until February, looks after from March; no month is common to all three" legenda="Look for a vertical line that crosses all three bars. There is none. The test compares the latest start with the earliest end."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><rect x="222" y="26" width="28" height="140" fill="#3a2f12"/><text x="100" y="57" font-size="16" fill="#c084fc" text-anchor="end">changes</text><rect x="250" y="40" width="126" height="24" rx="4" fill="#c084fc"/><text x="100" y="101" font-size="16" fill="#6aaeff" text-anchor="end">feeds</text><rect x="110" y="84" width="112" height="24" rx="4" fill="#6aaeff"/><text x="100" y="145" font-size="16" fill="#34d399" text-anchor="end">looks after</text><rect x="236" y="128" width="140" height="24" rx="4" fill="#34d399"/><path d="M222 26V166" stroke="#fb8b8b" stroke-width="3"/><path d="M250 26V166" stroke="#facc15" stroke-width="3"/><g font-size="15"><text x="218" y="188" fill="#fb8b8b" text-anchor="end">earliest end: Feb</text><text x="254" y="188" fill="#facc15">latest start: Apr</text></g><text x="200" y="218" font-size="16" fill="#e6edf3" text-anchor="middle">the end comes first: the path never existed</text></svg>
```

In the query, carry the period along and tighten it at each step, with the latest start and the earliest end.

::: experimento The path carries its own period
Look at the `reading` column. Noa's row joins three true statements.
```sql rodar
create table link (
  source text, type text, target text, since text, until text);
insert into link values
 ('Decision 7', 'changes',     'Gate',      '2026-04', '9999-12'),
 ('Gate',       'feeds',       'Ticketing', '2025-06', '2026-02'),
 ('Gate',       'feeds',       'Dashboard', '2026-01', '9999-12'),
 ('Noa',        'looks_after', 'Ticketing', '2026-03', '9999-12'),
 ('Iris',       'looks_after', 'Dashboard', '2025-01', '2026-08'),
 ('Beto',       'looks_after', 'Dashboard', '2026-08', '9999-12');
with recursive reach as (
  select target as node, since, until from link
  where source = 'Decision 7' and type = 'changes'
  union
  select l.target,
         greatest(r.since, l.since), least(r.until, l.until)
  from reach r join link l
    on l.source = r.node and l.type = 'feeds')
select r.node, l.source as person,
       greatest(r.since, l.since) as since,
       least(r.until, l.until) as until,
       case when greatest(r.since, l.since)
                 < least(r.until, l.until)
            then 'tell' else 'never existed' end as reading
from reach r join link l
  on l.target = r.node and l.type = 'looks_after'
order by r.node desc, person;
```
:::

The result brings more than names. Iris should be told if the change comes out by July, and Beto from August. The answer of a graph with periods is a list of pairs (who, when). For real use, cut the empty periods inside the recursion, and not at the end, so as not to carry dead paths.

::: limite Two senses of "path in time"
This section requires everything to hold **together**: it serves responsibility, validity, contracts. In [aula:catalogo], the path requires the dates to come **in order**: the data left one place on Monday and reached another on Tuesday. A question about who is responsible uses the first. A question about what contaminated what uses the second. The same graph accepts both, and swapping one for the other gives plausible, wrong answers.
:::

## Carrying the period does not make the search explode
With the date in the state, the same node can be reached with several periods. How many? If they were infinite, a cycle would trap the search.

::: teorema Few periods are possible
In a graph with $m$ links, a path from the start can have only one of $m^2$ periods, besides the full period of the empty path. The search that stores pairs (node, period) and discards empty periods visits at most $|V|\,m^2 + 1$ pairs, even with cycles. It returns, for each node, exactly the instants at which it was reachable.
:::
::: demonstracao
The period of a non-empty path is $[\max s_i, \min e_i)$. The start is the start of some link, and the end is the end of some link. There are $m$ choices for each. With $|V|$ nodes and the initial pair, the ceiling follows, and the memory prevents a pair from being repeated.

If the search reaches $v$ with the period $P$, there is a path whose links all hold at each $x \in P$, and so $v$ was reachable at $x$. In the other direction, if $v$ was reachable at $x$, take a path in the snapshot at $x$. Each initial stretch of it has a period that contains $x$, so it is not empty, and the search follows it to the end.
:::

::: experimento The proof against 300 random networks
The second function redoes the search month by month, without using periods. The two must agree.
```python rodar
import random


def by_periods(links, start):
    queue = [(start, "0000", "9999")]
    seen = set(queue)
    while queue:
        node, a, b = queue.pop()
        for by, to, since, until in links:
            new = (to, max(a, since), min(b, until))
            holds = by == node and new[1] < new[2]
            if holds and new not in seen:
                seen.add(new)
                queue.append(new)
    return seen


def by_month(links, start, months):
    right = set()
    for m in months:
        seen, queue = {start}, [start]
        while queue:
            n = queue.pop()
            for by, to, since, until in links:
                holds = by == n and since <= m < until
                if holds and to not in seen:
                    seen.add(to)
                    queue.append(to)
        right |= {(n, m) for n in seen}
    return right


def check(rounds):
    draw, equal, largest = random.Random(3), 0, 0
    months = [f"{m:04}" for m in range(12)]
    for _ in range(rounds):
        links = []
        for _ in range(9):
            i, j = sorted(draw.sample(range(13), 2))
            by, to = draw.sample("ABCDE", 2)
            links.append((by, to, f"{i:04}", f"{j:04}"))
        pairs = by_periods(links, "A")
        largest = max(largest, len(pairs))
        a = {(n, m) for n, s, e in pairs for m in months if s <= m < e}
        equal += a == by_month(links, "A", months)
    return equal, largest


equal, largest = check(300)
print(equal, "of 300 networks gave the same result")
print("largest number of pairs:", largest, "| ceiling:", 5 * 9 * 9 + 1)
```
:::

The ceiling is generous: 406 possible pairs, and the worst network used 33. The model and the networks belong to this lesson. In real data, where almost everything starts on a few dates, the margin tends to be larger still.

# quebre
## One slip in ten thousand comparisons glues the whole company together
The lesson's error mixes types. The next one mixes **people**. Before linking, someone had to decide that "Rui S.", "rui.souza" and "Rui de Souza" are the same node. When that decision is automatic and it spreads (if A is B and B is C, then A is C), a rare slip becomes a disaster.

::: experimento When the nodes begin to merge
There are 2,000 people, each with three records correctly linked. A matcher makes a mistake now and then and joins two records at random. Predict the size of the largest group with 100 errors per million comparisons.
```python rodar
import random


def merge(people, rate, seed=8):
    draw = random.Random(seed)
    records = people * 3
    boss = list(range(records))

    def root(x):
        while boss[x] != x:
            boss[x] = boss[boss[x]]
            x = boss[x]
        return x

    for p in range(people):
        boss[root(3 * p + 1)] = root(3 * p)
        boss[root(3 * p + 2)] = root(3 * p)
    false = round(records * (records - 1) / 2 * rate)
    for _ in range(false):
        a, b = draw.sample(range(records), 2)
        boss[root(a)] = root(b)
    size = {}
    for x in range(records):
        r = root(x)
        size[r] = size.get(r, 0) + 1
    return false, len(size), max(size.values())


print("errors per million | false | groups | largest group")
for n in (10, 100, 300):
    false, groups, largest = merge(2000, n / 1_000_000)
    print(f"{n:18} | {false:5} | {groups:6} | {largest:13}")
```
:::

With 10 errors per million, the largest group has 15 records, and that looks acceptable. With 100, a single node swallowed 4,317 of the 6,000. An accuracy of 99.99% per comparison sounds excellent, and the number of comparisons grows with the square of the records: there are almost 18 million. The figures come from a random draw in this lesson, with errors scattered by chance. Real errors cluster on common names.

So store "is the same person" as **one more link**, with who decided and when, rather than merging the records. Undoing it then means closing a period. The cost of joining two people in tables is in [aula:rel].

## Is a graph database faster? It depends on the length of the path and on who measures
The advertising says that walking along links is natural in a graph database and painful in tables. There are measurements on both sides.

**For.** Marino Catarino, in a master's dissertation at the University of São Paulo, built the same base of scientific publications in MySQL and in Neo4j, in five sizes, and ran ten queries with one to nine joins. On the two smallest bases, the relational database won almost every query. On the three largest, the graph one was faster on average, and the advantage grew in queries with more than three joins. The one with nine joins, on the largest base, took 157 seconds against 395. The price: the graph took up about 77% more disk on the larger ones [@catarino2017, p. 62, 69, 72, 77]. Both databases ran with factory settings, and the author himself limits the conclusions to his case [@catarino2017, p. 63, 64, 79].

**Against.** Pacaci, Zhou, Lin and Özsu tested graph databases, triple stores and relational databases on an artificial social network. Finding the neighbours of neighbours took 368 ms in Neo4j and 29 ms in PostgreSQL. On the shortest path between two people, the order was reversed: 21 ms against 2,242. A third system, relational with support for paths, did both in under 12 ms [@pacaci2017, p. 5]. Their conclusion is that relational databases should not be ruled out for this use.

**The middle ground now being born.** Ten Wolde and colleagues put graph queries inside DuckDB. In a test of patterns, the two relational systems beat Neo4j consistently. The authors belong to the group that created DuckDB, and one of the queries, at the largest size, was finished by no system at all [@wolde2023, p. 1 and 5].

| If your question | Then |
|---|---|
| takes one or two steps, with known types | a table of links with indexes on `(source, type)` and `(target, type)` |
| takes many steps, or a number that varies | a recursive query first; measure; then consider a database with path search |
| looks for cycles or triangles in a large network | see in [aula:join] why joining two at a time fails |

Each study's figures come from one version, one machine and one workload. In the survey by Sahu and colleagues, done in 2017, 21 of 84 people who work with graphs named a relational database among their tools, and 16 of them also used a graph database [@sahu2019, p. 9 of the arXiv version]. The sample came mostly from users of graph databases. Living with both seems more common than switching.

## A program can suggest the missing link, and its score misleads
If owners are missing, why not ask a model to complete the graph? The task has a name, **completion**, and a large literature. The model learns from the known links and ranks candidates for a gap, such as (?, `looks_after`, Payout).

The difficulty starts with the ruler. Daniel da Silva's thesis, defended at Brazil's National Laboratory for Scientific Computing, starts from the open-world assumption: an absent link has an unknown value, and not a false one [@silva2023, p. 31 and 32]. So when the model suggests something that is not in the graph, nobody knows whether it was wrong.

And the ruler can leak the answer. Akrami and colleagues re-examined the two test sets used most in the field. In one of them, 70% of the links came in inverse pairs, such as "is the parent of" and "is the child of". One stayed in the training data, and the other went into the exam. A one-line rule, which only inverts the pair, got 71.6% right in first place. The best model of the time got 73.8% [@akrami2020, p. 2]. Without the inverse pairs, every model fell a long way.

::: experimento The rule that only knows how to invert
Half of the facts are hidden for the exam. In the first graph, each fact has its inverse stored.
```python rodar
import random


def exam(with_inverse, n=400):
    draw = random.Random(5)
    facts = [(f"p{i}", "looks_after", f"s{draw.randrange(80)}") for i in range(n)]
    training, test = set(facts[: n // 2]), facts[n // 2 :]
    if with_inverse:
        training |= {(s, "kept_by", p) for p, _, s in facts}
    guess = {p: s for s, t, p in training if t == "kept_by"}
    right = sum(guess.get(p) == s for p, _, s in test)
    return 100 * right / len(test)


print("with the inverse in the graph:", exam(True), "% right")
print("without the inverse:", exam(False), "% right")
```
:::

From 100% to zero, with the same rule. Before accepting the score of a model that completes graphs, ask whether the exam hides facts **that somebody would really not know**. In the case of owners, the honest exam is to split by date: train on what was known up to June and check against who accepted afterwards.

## A phone call at eleven at night
The ferry company Maré Alta, the people and the figures in this scene are fictional.

Saturday, 23:10. The gate at the north terminal stopped, with 200 people in the queue. Edmundo, on call, opened the new dashboard and typed "gate". The graph answered with a name: Rui, `looks_after`. Edmundo rang four times.

Rui was at a party. In March, he had changed a sentence on the gate's screen, as a favour. He did not know it was written down that he looked after it. He did not know how to repair it. He answered, stayed until one in the morning trying, and on Monday went to see the dashboard. There were 14 systems in his name.

The person who had written it was Thaís, who built the graph. Of the company's 64 systems, only 23 had a known owner. For the other 41, she used the history: whoever changed it last looks after it. She said so in a footnote nobody read.

```svg alt="Three relations in three boxes: changed, answers for and call first, each with its origin and effect" legenda="A single word was doing three jobs. In each box, compare where the link comes from and what it sets off."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="12" width="376" height="72" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="54" font-size="17" font-weight="700" fill="#6aaeff">changed</text><text x="186" y="42" font-size="15" fill="#e6edf3">comes from the log</text><text x="186" y="66" font-size="15" fill="#a9b7c6">calls nobody</text><rect x="12" y="94" width="376" height="72" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="136" font-size="17" font-weight="700" fill="#34d399">answers_for</text><text x="186" y="124" font-size="15" fill="#e6edf3">the person said yes</text><text x="186" y="148" font-size="15" fill="#a9b7c6">has a deputy and an expiry</text><rect x="12" y="176" width="376" height="72" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="26" y="218" font-size="17" font-weight="700" fill="#facc15">call_first</text><text x="186" y="206" font-size="15" fill="#e6edf3">this week's rota</text><text x="186" y="230" font-size="15" fill="#a9b7c6">until someone accepts</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M176 104V156"/></circle></svg>
```

### Both sides had a case
Janete runs operations and liked the dashboard. Two months earlier, a stoppage had lasted two hours because the call went to a group of 30 people, and each of them thought someone else would answer. "I would rather have the wrong name than no name. The wrong one tells me who the right one is."

She has the support of a good experiment. At Meta, code review requests that went only to a team began to go to **one person** as well, drawn from the three most recommended. With 12,500 authors split into two groups, the waiting time fell by 11.6%, with no sign of rushed reviews [@rigby2025, p. 16 of the arXiv version].

Rui had a case too. "If my name goes to the person on call, I need to have said yes." Meta has something to say for him as well. A paper on the system that suggests owners for files, tables and configurations defines an owner as someone who **takes responsibility**, and warns that the owner can vary with the purpose: whoever reviews is not always whoever attends to an incident. It also says that agreeing who the owner is is a social process, in which the suggestion can be rejected, delegated or taken higher [@ahlgren2020, p. 1 and 4].

Notice what separates the two studies. In the first, nobody asked permission of the people drawn, and it worked. Turning down a review costs little, and it arrives in the daytime. A call at night, to someone who cannot do the repair, costs the person and the queue. That comparison belongs to this lesson, and not to the studies.

Lucy Suchman wrote in 1995 that people who hold the knowledge of their own work should also be able to shape how it appears to others; we read the abstract [@suchman1995]. A link called `looks_after` is one of those appearances.

### One word became three
Thaís started where it hurt: she wrote to Rui and Edmundo that the type was wrong, and that the choice had been hers. The history knew who had **changed** things. She had written who **looks after** them.

Then she took three ways out to Janete:

- **Keep the 41 names, marked "deduced".** The dashboard stays full. At eleven at night, though, nobody reads marks.
- **Show only the 23 accepted.** It is honest, and it leaves Edmundo with nobody to call for 41 systems.
- **Separate the relations.** `changed` comes from the history, with a date, and calls nobody. `answers_for` goes in only with the person's yes, with a deputy and a six-month deadline to confirm again. And `call_first` points to a weekly rota, paid, for as long as the system has no owner.

Janete chose the third and did not like the bill. The rota costs hours that came out of the refit of the south terminal. And the dashboard she had already praised to the board began to show 41 systems with no owner. She asked for the screen to wait a month. Thaís agreed to wait a week, on one condition: the figures would go to the board first, from Janete's own hand.

Rui said yes to 3 of the 14, the ones he knew. Of the remaining 11, 6 went to other people within a month. Five stayed on the rota, and one of them was the system that calculates the payout to the city council. Nobody in the company knew how it worked. The old graph said that Rui knew, and so nobody had asked.

::: exercicio Ask for the yes
You are about to replace deduced names with accepted ones. Priscila appears as the last person to change the supplier register, eight months ago. Write the message to her, in up to seven lines.
:::
::: solucao
One version: "Priscila, the record shows that you were the last person to change the supplier register, in April. That does not mean you answer for it, and as of today the dashboard does not say so. We are looking for someone to take it on. It would mean being called in working hours if it stops, with Davi as deputy, and deciding on changes. Out of hours, the rota covers it. Would you accept, would you rather suggest someone, or do you think it should not belong to your team? All three answers are fine, and 'no' needs no explanation. If I have not heard from you by Friday, the system will be marked 'no owner', and not with your name."

**Marking, 0 to 5.** Separates what the record shows from what is being asked (1). Says what the responsibility includes and what it does not (1). Gives more than one way out, with no among them (1). Treats silence as a missing answer, and not as a yes (1). Says who covers in the meantime (1). Take off a point for announcing "I have already put your name in, complain if you disagree".
:::

**One step up.** A specialist asks, for each type of link, what action it sets off and in whom. A principal sees that the empty dashboard was the news: 41 systems with no owner is a risk nobody had counted, and filling it in from the history hid it. A director recognises her own part. She asked for "every system with an owner by June", and got exactly that, in a column filled in by a program.

## The map of who knows what has other uses, and some of them do harm
The same graph that tells you whom to call lets you count how many links each person has. Someone will propose a ranking. The number measures who touched the most recorded things, and leaves out whoever teaches, whoever reviews and whoever works on a system that records nothing. The difference between knowing something and being indispensable, with data from open projects, is in [aula:pessoachave].

Agree three things before publishing: what it is for, who may query by **person** instead of by system, and when the link disappears after the person leaves. A name tied to a system and to hours is personal data; see [aula:lgpd].

# agora
## Exercises, from the pinboard to the qualifying exam
::: exercicio Read the pinboard
The links are: (Iris, `coaches`, team, 2024-02, 2025-07); (Beto, `coaches`, team, 2025-07, 9999-12); (Iris, `lives_near`, court, 2023-01, 9999-12). Who coaches the team in July 2025? How many triples are in the snapshot of March 2024? What changes if the question is "who is linked to the team"?
:::
::: solucao
Beto: the end is left out, so Iris coaches until June. The snapshot of March 2024 has two triples, both Iris's. "Linked to the team", with no type or date, returns Iris and Beto, and it would do the same if one of them were the sponsor.
:::

::: exercicio When did the path hold?
A contract authorises the workshop from January to September. The workshop uses the warehouse from March to December. The warehouse belongs to the cooperative from August onwards. In which months does the contract reach the cooperative? And if the workshop leaves the warehouse in August (end in August)?
:::
::: solucao
Latest start: August. Earliest end: September. The end is left out, so only August. In the second case, the earliest end becomes August, equal to the latest start: never. Notice that the three statements are still true.
:::

::: exercicio Write the script
Write the scripts of types for: (a) systems that depend, directly or indirectly, on something Rui looks after; (b) people who look after a system that Noa also looks after; (c) decisions that changed a system that now feeds the payout.
:::
::: solucao
(a) From Rui: `looks_after · feeds · feeds*`. The bare `feeds` forces at least one step; without it, Rui's own system would come in. (b) From Noa: `looks_after · looks_after⁻`. Noa herself comes back in the answer, because nothing forbids going out and back along the same link; remove her at the end. (c) From the payout: `feeds⁻ · feeds⁻* · changes⁻`. The word "now" applies to `feeds`, and not to `changes`: the decision may be old. You need to state the date for each type, and not a single one for the path.
:::

::: exercicio The ceiling on neighbours
A node with $d$ neighbours creates up to $d(d-1)/2$ pairs two steps apart. In a graph of 10 thousand people, each has 20 links to small nodes, and there is one node linked to all of them. How many pairs does that node create? If your query accepts only middle nodes with up to 50 neighbours, what do you lose?
:::
::: solucao
$10{,}000 \cdot 9{,}999 / 2 = 49{,}995{,}000$ pairs. With the cut, they disappear. You lose every relation that only goes through large nodes, and sometimes that is the one that matters: two companies that share an address with 300 others may be an office building or a fraud. The cut is a decision about the question. Write the value beside the result.
:::

::: exercicio A cycle and time
Consider $A \to B$ from 1 to 10, $B \to C$ from 5 to 20 and $C \to B$ from 8 to 30. List the pairs (node, period) the search visits from $A$. At which instants is $C$ reachable? Does the pair ($B$, [8, 10)) add anything?
:::
::: solucao
$(A, \text{all})$, $(B, [1,10))$, $(C, [5,10))$, $(B, [8,10))$, and $C$ again with $[8,10)$. After that, $B$ with $[8,10)$ has already been seen, and the search stops: five pairs. $C$ is reachable from 5 to 9.

The pair $(B, [8,10))$ adds no instants, because it lies inside $[1,10)$. A thriftier version discards every period contained in another already seen for the same node. It is still correct: everything reached from the smaller period is reached from the larger one, at more instants.
:::

::: exercicio Qualifying level: the graph nobody confirms
A hospital wants a graph of "who answers for which piece of equipment", with 900 pieces. You have three sources: (1) the maintenance contract, with one company per piece, correct and updated every year; (2) the log of calls, with the technician who attended last; (3) a spreadsheet filled in by the heads of department 14 months ago. They agree in 38% of cases. An engineer proposes a vote: whatever two sources say stands. The board wants the graph in three weeks. A life-support machine with no owner is unacceptable.
1. Is the vote a good criterion?
2. Draw up the types of link.
3. What do you deliver in three weeks?
4. How would you know, in six months, whether the graph is still true?
:::
::: solucao
**1.** No. The sources answer different questions: who holds the contract, who did the repair, whom the head of department named. Agreement may be coincidence, and disagreement is nobody's mistake. Besides, the spreadsheet may have been copied from the calls, and then two votes would be one.

**2.** `has_contract_with` (company, with start and end), `attended` (technician, with date), `answers_for` (person, with acceptance, deputy and date of confirmation). The spreadsheet goes in as a **suggestion** of `answers_for`, with source and date, and not as the link.

**3.** Start from the risk, and not from the fullest source. List the life-support machines and get the acceptance of one person and one deputy for each, by talking to them. For the rest, publish "no confirmed owner, contract with such a company, last attended by such a technician". That already says whom to call first. The board receives the count of those with no owner.

**4.** Draw 30 links a month at random and ask the person. With 30 right out of 30, the error rate could still be close to 10%, because $0.9^{30} \approx 0.04$. Measure use as well: in how many calls the first person contacted was the right one.

**Marking, 0 to 10.** Sees that the sources measure different relations (3). Separates suggestion from acceptance (2). Orders by risk (2). Delivers something useful and honest on time (1). Proposes a measure of ageing with its limit (2). An answer that picks the "best source" and moves on stays at 3.
:::

## A research plan that fits in four weeks
**Question.** How long does it take for a link of responsibility to stop being true?

**Data.** A list of systems with an owner and a date of record, and each person's answer to "do you still answer for this?".

**Method.** Draw 60 links of varied ages at random. Plot the proportion that still holds by age. The age at which half have stopped holding suggests the deadline for confirmation.

**Threats to validity.** People who have left do not reply, and they are the very ones who invalidate the link: count them separately. Those who reply may say yes to avoid opening a discussion. And an organisation that has recently been reorganised does not represent an ordinary year.

**What would change the conclusion.** If almost nothing ages in a year, acceptance with a six-month deadline is work with no return. Lengthen it.

# lembrar
## What is proof, what is measurement and what is choice
| Claim | What kind it is |
|---|---|
| A script of types is answered in time proportional to the graph times the script | proved here, with repeated nodes allowed |
| Forbidding repeated nodes can make the question intractable | proved by Mendelzon and Wood |
| A path held when the latest start comes before the earliest end | proved here |
| Rare slips of identity merge almost all the nodes | a random draw in this lesson, with errors by chance |
| Graph databases win on long paths, relational ones on short steps | measured in small studies that do not agree on everything |
| Giving one name instead of a group shortens the wait | measured in one company, for code review |
| Which types exist, and what each one sets off | choice, with the person named taking part |

**How far we read.** Of the 17 works in this lesson, three were read only in the abstract: the one by Gutierrez, Hurtado and Vaisman, the one by Arenas, Conca and Pérez, and Suchman's. Two of the works on owners come from the same company, written by the people who built the systems.

::: debate Graph or text for a language model?
**Graph**, say those who build systems that answer over documents: they extract nodes and links from the text and let the model walk along them.

**It depends on the question**, show Han and colleagues, who compared the two kinds of retrieval with the same protocol. Looking for passages of text was better on one-step questions and on detail. The graph helped on those with several steps. Systems that answered only from the extracted graph were in general worse, and one reason appears in the appendix: only about 65% of the right answers existed as a node in the graph that was built [@han2026, p. 2 and 4 of the arXiv version].

This lesson's reading: a graph extracted by a program is a list of suggestions, like Thaís's history. It serves to find things. To call somebody out, it needs confirmation.
:::

## Open problems
::: aberto Measuring whether the graph is still true
Hogan and colleagues count timeliness among the dimensions of quality: a graph can be right today and wrong before long if nothing keeps it up to date [@hogan2021, p. 59 of the arXiv version]. **Question:** which links age fastest? **Method:** the four-week plan above, repeated across several teams. **Threat:** those who maintain well agree to be measured. **Would change the conclusion:** if the type of the link does not predict its age, one deadline will do for all.
:::
::: aberto Suggesting owners without creating obligations
Ahlgren and colleagues ask for research on how to explain a suggested owner and on what happens when the suggestion is rejected or passed on [@ahlgren2020, p. 4]. **Question:** does showing the reason for the suggestion raise acceptance, or informed refusal? **Method:** randomise requests with and without the reason. **Data:** the reply, and whether the person still answers for it six months later. **Threat:** a manager in copy turns a question into an order.
:::
::: limite What we did not find
In this search, we did not find a study that compares, in incidents, calling a deduced owner and calling an owner who accepted. The scene leans on code review, which has a different cost.
:::

## For Monday
Open the place where your team records owners and choose five rows. For each one, ask the person named whether they know they are there. Then write, beside the column's name, what action it sets off. If nobody can say, the type has no meaning yet.

The next step of the course is filling these tables every day. [aula:lote] starts by deciding how often.
