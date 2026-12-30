# ideia
## A crossing is a fact about the drawing, not about the system
The first pass showed that the same network can have four crossings or none. It is worth turning that into a definition, because half of all arguments about diagrams confuse two things: the network and the way it is drawn.

::: definicao Network, drawing and crossing
A **network** (mathematicians say *graph*) is a list of nodes and a list of links between pairs of nodes. It has no position, size or colour. A **drawing** gives each node a point on the sheet and each link a line between the two points, without passing over other nodes. A **crossing** is an interior point shared by two of those lines.
:::

A drawing $D$ has a number of crossings, written $\text{cr}(D)$. The network $G$ has another number, which depends on nobody: the smallest $\text{cr}(D)$ among all its possible drawings. That is the **crossing number of the network**, $\text{cr}(G)$. The bus station wall had $\text{cr}(D) = 4$ and $\text{cr}(G) = 0$. The gap between the two is work for whoever draws. What remains in $\text{cr}(G)$ is nobody's fault.

This separation changes the conversation in a review. "Your drawing has too many crossings" can mean two things. Either the drawing is far from the best possible, and the remedy is to move boxes. Or the network is like that, and the remedy is to show less of it. Moving boxes in the second case costs an afternoon and solves nothing.

## The rule was born among sociologists, not programmers
Anyone looking for the origin of the advice expects to find an engineering handbook. Marcus Schaefer's survey, which gathers dozens of versions of the problem, tells another story. The oldest general reference he records is from 1945. The psychologist Urie Bronfenbrenner was describing sociograms, drawings of who chooses whom in a group, and said that people's positions were found by trial and error so as to reduce the number of intersecting lines [@schaefer2013, p. 6].

In the 1953 edition of Jacob Moreno's book, the advice already sounds like law: a readable sociogram is a good sociogram, and for that the crossings must be reduced to a minimum. Edgar Borgatta had gone further in 1951. He proposed a procedure in stages and showed it on a network of 26 people and 43 links, which went from 16 crossings down to 2. Schaefer notes that 2 is the minimum possible in that case [@schaefer2013, p. 7].

Borgatta's worry was about reading. In the same 1940s, the mathematician Pál Turán reached the number by another road: rail tracks between brick kilns and storage yards. Reducing the number of crossed tracks was the question, and it is still partly unanswered [@hlineny2024, p. 1]. We will come back to it, because "every screen talks to every service" is exactly the brick problem.

Notice what was missing from both stories. Moreno and Borgatta **stated** that fewer crossings make a figure more readable. Nobody measured it. The advice became an axiom of the programs that draw networks, and stayed an axiom for more than forty years.

## In the 1990s, the axiom became a hypothesis
Helen Purchase, then in Australia, asked the missing question: do the criteria used by the programs really help the person reading? In the 1997 study she compared five. According to the abstract, reducing crossings was by far the most important. Reducing bends and increasing symmetry had a lesser effect. Increasing the smallest angle between lines at a node, and aligning everything to a grid, showed no significant effect [@purchase1997].

That is where this lesson's order comes from: crossings, bends, symmetry. It is a faithful summary of **one** result. The next parts show what happens to it when the task, the size of the network or the kind of diagram changes.

The author herself organised what can be asked along three axes [@purchase2002, p. 256-257], useful for reading any study in this field:

| Axis | One side | The other side |
|---|---|---|
| Does the network mean something? | Abstract: nodes and lines | From a domain: classes, processes, systems |
| What is measured? | Preference: which do you like? | Performance: do you get it right? How fast? |
| What varies? | One criterion at a time, by hand | One program against another |

The 1997 study is abstract, about performance, one criterion at a time. Your team's diagram has meaning and will be used for work. Between the two there is a bridge, and it has to be built with other studies, not assumed.

## The same count hides three questions
"How many crossings?" is the question a program answers. The reader feels two others: **where** they are and **at what angle**.

```svg alt="Three drawings of the path from A to B: in the first, two other lines cross away from it; in the second, a line cuts the path at nearly a right angle; in the third, a line cuts the path at a shallow angle" legenda="The count is the same in all three: one. Follow A to B with a finger and notice where you feel tempted to switch lines."
<svg viewBox="0 0 400 348" font-family="system-ui"><rect width="400" height="348" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">One crossing each, three effects</text><text x="16" y="54" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">1. away from the path</text><path d="M40 88L360 88" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M206 102L262 136" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M262 102L206 136" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="234" cy="119" r="9" fill="none" stroke="#34d399" stroke-width="2.5"/><circle cx="40" cy="88" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="93" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="360" cy="88" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="360" y="93" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><text x="16" y="160" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2. on the path, wide angle</text><path d="M40 194L360 194" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M200 170L206 232" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="202.3" cy="194" r="9" fill="none" stroke="#facc15" stroke-width="2.5"/><circle cx="40" cy="194" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="360" cy="194" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="360" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><text x="16" y="266" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3. on the path, sharp angle</text><path d="M40 300L360 300" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M96 284L310 318" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="197" cy="300" r="9" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="40" cy="300" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="305" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="360" cy="300" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="360" y="305" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text></svg>
```

On **where**, Colin Ware, Purchase and two colleagues studied the search for the shortest path. After the length of the path itself, the two factors that weighed most were continuity, meaning that the path runs almost straight, and crossings [@ware2002]. Weidong Huang, citing that work, highlights the detail that changes practice: what counts is the lines that cut **the path being sought**, not the total in the drawing [@huang2008, p. 2].

On the **angle**, Huang, Seok-Hee Hong and Peter Eades saw response time fall as the crossing angle grew, with less and less gain near 90 degrees [@huang2008b].

Hence a definition that is more useful at work than the bare count.

::: definicao A crossing that costs, in this lesson
It is a crossing that lies **on a path someone will follow**, at a **sharp angle**, between lines that **look alike**. The three traits come from different studies. Putting them into one criterion is this lesson's proposal, not the result of an experiment.
:::

The third condition, lines that look alike, belongs to the lesson [aula:notacao]: colour, thickness and dash can separate two lines that meet.

## Four relatives that get mistaken for a crossing
When a diagram is reviewed, four different defects tend to receive the same name. Each needs its own repair.

| What you see | What it is | What it confuses | Repair |
|---|---|---|---|
| Two lines pass through each other | Crossing | Which of the two do I continue on? | Change the order, open the angle |
| A line changes direction | Bend | Did the line end or turn? | Gentle curve, fewer elbows |
| Two lines run together along one stretch | Overlap | Whoever went in, where do they come out? | Move the lines apart |
| A line passes over a box | Pass-through | Does it stop here or carry on? | Go round the box |

Overlap is the worst of the four, and automatic counters do not always record it. At a crossing, going straight on still gives a clue. In an overlap there is no clue at all: the links A-C and B-D, touching along a shared stretch, cannot be told from A-D and B-C. The drawing has stopped saying what the network is. This classification is the lesson's own. In the study with hand-made drawings that appears in the next part, two people said something similar: a line over a box bothered them more than a line over a line [@purchase2010, p. 86].

## What the order promises and what it does not
"Crossings first, then bends, symmetry last" is a **tie-breaking** order. Mathematicians call it lexicographic, the same as a dictionary: the second letter matters only when the first is tied. A drawing with 0 crossings and 9 bends beats one with 1 crossing and no bends.

Nobody reads diagrams like that. Trading one right-angle crossing, far from everything, for nine elbows on the main path is a bad bargain. The lexicographic order assumes that no number of bends makes up for a crossing, and no study read here showed that. The lesson [aula:ponderar] discusses what changes when criteria can compensate for each other.

Why teach the order, then? Because it is a good order of **work**. Removing crossings changes the position of the boxes and destroys any alignment done before. Bends depend on the final position. Symmetry depends on both. Doing it the other way round forces you to start again. That argument is about effort, holds for any network and depends on no experiment.

These are two claims in the same sentence. The order of work is safe. The order of importance is an average of a few studies, with exceptions that this text will show.

# imagine
## Where the speaker cables help and where they mislead
The comparison is right on the main point: taping before untangling preserves the knot. It is also right on a point that goes unnoticed. Whoever untangles cables cuts none of them. The links are the same at the start and at the end.

It misleads on two points. A twisted cable always comes undone with patience, as long as the ends are free. A network does not always: with six boxes and nine links there is already a case in which every drawing has a crossing, and the part "Line by line" proves it. Patience does not beat a theorem.

The second trap is the body. A cable passing over another is still two cables, one above and one below. On the sheet, the two lines occupy the same point. That is why people draw a small bridge or a gap where they meet: it gives back to the paper the information about depth that the cable had for free.

## A town is a better comparison for the crossings that remain
Think of an avenue and the streets that cut across it. Nobody demands a town without junctions. What people do is take the junctions off the fast road, leave the remaining ones at right angles and put up signs. Those are three different actions, and only the first reduces the count. A large diagram is tidied like a town: you protect the main path, open the angle and signpost the rest.

The town hides something too. There, a junction is a place where roads meet. In a diagram, two lines that cross do **not** meet, and someone reading for the first time may think they do. If your figure really has a joining point, it needs a mark of its own, such as a filled circle.

# preveja
## We predict that people prefer fewer crossings, and we are right
Purchase, Jo-Anne Allder and David Carrington showed 70 students pairs of class diagrams carrying the same information. Between the drawing with fewer crossings and the one with more, 93% chose the first. For collaboration diagrams, with another 90 students, it was 91% [@purchase2002, p. 264, 267]. Of those who chose the cleaner one, more than eight in ten named the crossed lines as the reason.

The result looks predictable. What came with it was not. Among the same 90 students, the preference for fewer bends was 53%, which is not significant [@purchase2002, p. 268]. After interviews, the authors proposed this priority for both kinds of diagram: crossings, alignment to a grid, direction of flow, bends, direction of text, width and font [@purchase2002, p. 274].

Compare that with this lesson's order. Crossings are still first. **Bends drop to fourth**, behind two criteria that the abstract study did not reward or did not test. For software diagrams, "after the crossings, look after the reading direction" has as much support as "look after the bends".

There is a clear limit. To prefer is not to get it right. The authors themselves left performance for a later study [@purchase2002, p. 258]. You have already met this problem in the lesson [aula:eixo]: a pleasant drawing can be misread with great confidence.

## We predict that the eye counts crossings, and it does not
Ask someone which of two drawings has more crossings. The answer usually comes within seconds, and it may be the wrong way round. Huang reports an informal evaluation by Petra Mutzel with two drawings of the same network, one with 34 crossings and the other with 24. The one with 34 seemed to have **fewer** and to be more readable [@huang2008, p. 1].

The evaluation was informal and does not prove a general effect. Even so, it is enough to bring down the idea that count and impression always go together. Crossings packed into a corner look like a single smudge. Spread out, they look like many. It is one more reason to count aloud, as Inês did at the wall.

## We predict that every crossing slows us down, and it depends on what we are looking for
Imagine three versions of the same drawing: with no crossing on the path, with crossings close to a right angle, and with crossings at a sharp angle. By how much does the time grow to (a) follow the path between two nodes and (b) find the node with the most links?

Almost everyone predicts that both grow about the same. In Huang's experiment, with 16 people and an eye tracker, the median time to follow the path went from 6.8 to 14.7 and 29.4 seconds. To find the node, it went from 16.4 to 20.0 and 23.2 [@huang2008, p. 5]. The first task became more than four times slower. The second, about 40%.

The author's reading is that crossings weigh when you have to **travel along** lines. They do not change where the boxes are, and someone looking for a box does not need the lines. The part "Line by line" opens up that study and shows why not even the 29.4 seconds can be put down to the angle alone.

## We predict that twice the arrows make twice the trouble
A team goes from 10 to 20 links between the two columns. How many more crossings should it expect if nobody looks after the order? Intuition says double.

The sum says more than four times. Suppose that no box is repeated and that the order is arbitrary. Each **pair** of links has a half chance of crossing, because swapping two boxes turns one case into the other. The expected number is half the number of pairs: with 10 links, $\frac{1}{2}\binom{10}{2} = 22.5$. With 20, $\frac{1}{2}\binom{20}{2} = 95$.

What grows is the number of pairs, and pairs grow with the square. A diagram does not go bad little by little. It looks fine for months and collapses in one quarter with three new integrations. That is why the time to tidy it is before you need to.

## We predict that people who draw notice what they are doing
In another study, 17 people received lists of links and a digital pen. The instruction was to draw the network as well as possible. Thirteen of them said in the interview that crossings had to be avoided. For the smaller network, 11 of the 17 drawings ended with none. For the larger one, with 18 links, only 6 did, and one of them reached 22 [@purchase2010, p. 84, 86].

Experience weighed more than intention. People with a background in computing or networks left, on average, 0.75 crossings per drawing. People without it, 3.44 [@purchase2010, p. 86]. The sample is small and the two groups may differ in much more than that. The lesson for a team is modest: wanting a clean drawing does not produce a clean drawing. You need a procedure, and the next part brings one.

::: experimento One minute with a colleague
Choose one of your team's diagrams with at least ten arrows. Write down on paper how many crossings you **think** there are. Ask a colleague to do the same. Then count together, with a finger. Compare the three numbers. If your estimate was out by more than a third, be wary the next time you say "it looks clean".
:::

# rodar
## Counting crossings is counting pairs out of order
Inês counted four crossings by pointing with her finger. There is a way to count without looking at the drawing, from the two lists alone. It explains why changing the order works and why aligning does not.

::: teorema Two columns
Put the nodes in two parallel columns, with straight links from one to the other. The link that leaves position $a$ and arrives at position $b$ crosses the one that leaves $c$ and arrives at $d$ if, and only if, $(a-c)(b-d) < 0$.
:::

::: demonstracao
Walk from the left column ($s=0$) to the right ($s=1$). The height of the first line is $(1-s)a + sb$, and that of the second is $(1-s)c + sd$. The difference between them is $(1-s)(a-c) + s(b-d)$, a function that varies in a straight line with $s$. It starts at $a-c$ and ends at $b-d$. If the signs are opposite, it passes through zero at exactly one point in between, and the lines cross there. If the signs are equal, it never changes sign and there is no meeting. If one of the two is zero, the lines leave the same node or arrive at the same node, and they meet only at the node itself, which does not count.
:::

Notice what does **not** appear in the formula: the distance between the boxes, the alignment, the size. Only order counts. Hugo's ruler changes distances. That is why it removes no crossing at all.

```svg alt="Three screens linked to three services; below, the sequence of arrivals 2, 3, 2, 1 and the four pairs out of order" legenda="Number the services from top to bottom. Read the arrows by where they leave and note where they arrive. Each pair with a larger number before a smaller one is a crossing."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Counting is comparing two orders</text><path d="M80 70L320 132" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M80 70L320 194" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M80 132L320 132" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M80 194L320 70" fill="none" stroke="#f472b6" stroke-width="2.5"/><rect x="6" y="54" width="76" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">App</text><rect x="6" y="116" width="76" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Kiosk</text><rect x="6" y="178" width="76" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Display</text><rect x="318" y="54" width="76" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="356" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Routes</text><rect x="318" y="116" width="76" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="356" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Fares</text><rect x="318" y="178" width="76" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="356" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Alerts</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">arrivals, in order of departure:</text><circle cx="116" cy="272" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><circle cx="172" cy="272" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="172" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><circle cx="228" cy="272" r="15" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="228" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><circle cx="284" cy="272" r="15" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="284" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="200" y="312" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">pairs out of order: 3-2, 2-1, 3-1, 2-1</text></svg>
```

A pair in which the larger comes before the smaller is called an **inversion**. It is the same quantity that measures how disordered a list is. For a list of $m$ links, you can count inversions while sorting it, by merging halves already sorted, in time proportional to $m \log m$. Counting, then, is cheap even in large networks. What is expensive is something else: choosing the order.

The program below does with six orders what the team did with six pieces of paper.

```python rodar
from itertools import permutations

screens = ["App", "Kiosk", "Display"]
links = [
    ("App", "Fares"),
    ("App", "Alerts"),
    ("Kiosk", "Fares"),
    ("Display", "Routes"),
]


def crossings(order):
    pairs = [(screens.index(a), order.index(b)) for a, b in links]
    return sum((a - c) * (b - d) < 0 for i, (a, b) in enumerate(pairs) for c, d in pairs[i + 1 :])


def every_order():
    return sorted((crossings(o), o) for o in permutations(["Routes", "Fares", "Alerts"]))


for n, order in every_order():
    print(n, " > ".join(order))
```

There is one order with zero and one with four, the one that was on the wall. The management's organisation chart, in the first-pass decision, was the **worst** of the six. That is not bad luck: whoever sorts by hierarchy sorts by something else, and nothing makes that something else coincide with the links.

## The mean rule finds zero when zero exists
With three services there are six orders. With ten, there are more than three million. Nobody tries them all with pieces of paper. The most widely used rule fits in one sentence: **put each box at the mean height of the boxes that talk to it.**

At the bus station, number the screens from top to bottom: App 1, Kiosk 2, Display 3. Alerts talks only to the App: mean 1. Fares talks to App and Kiosk: mean 1.5. Routes talks only to the Display: mean 3. Sort by the means: Alerts, Fares, Routes. It is the first-pass answer, in half a minute and with no trial and error.

::: teorema The mean lets no zero escape
Fix the order on the left. If some order on the right gives zero crossings, then sorting the right by the mean of the neighbours' positions also gives zero.
:::

::: demonstracao
Take an order with no crossings, and in it a box $u$ before $v$. No neighbour of $u$ can be below a neighbour of $v$, because that would be a pair out of order. So the lowest neighbour of $u$ is level with the highest neighbour of $v$, or above it. The mean of $u$ does not go beyond its lowest neighbour, and the mean of $v$ is not above its highest neighbour. Hence the mean of $u$ is less than or equal to that of $v$, and the rule respects the good order.

That leaves the tie. If the means are equal, all the inequalities become equalities: $u$ and $v$ have a single neighbour, the same one. The two links leave the same node and do not cross in either order.
:::

The rule guarantees zero when zero exists. When it does not, it gives a good answer, with no guarantee that it is the best. The part "Line by line" measures the distance.

## A route in eight steps for your own diagram
This route works on paper, on a whiteboard or in an editor. The order of the steps is the lesson's. Where a study stands behind a step, it is cited.

1. **Write down the figure's question.** "If this service stops, who feels it?" Without a question there is no main path, and without a main path all crossings look alike. The lesson [aula:umponto] deals with this step.
2. **Mark the main path.** It is the sequence of arrows that answers the question. Thicken the line.
3. **Count.** Write the total and, beside it, how many lie on the main path.
4. **Fix one side.** Choose the column, row or layer whose order means something to the reader, and do not touch it.
5. **Sort the other side by the mean.** Then fix that one and repeat with the first. Stop when the number stops falling.
6. **Work out what is possible.** Compare the number of links with the limit in the part "Line by line". If you are over the limit, stop moving boxes.
7. **Deal with what is left.** Take it off the main path, open the angle, mark where one line passes another with a gap. Only then look after bends and symmetry.
8. **Test it with two people** who did not draw it. Ask them to follow the path aloud. Where the voice stops, there is a defect.

```svg alt="Three boxes: if zero is possible, change the order; if a few are left, move them off the main path and open the angle; if many are left, split, group or use a table" legenda="Read from top to bottom and stop at the first that fits. The order is this lesson's proposal."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">After counting: three ways out</text><rect x="16" y="42" width="368" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="28" y="62" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">1. Can it reach zero?</text><text x="28" y="82" font-size="15" fill="#e6edf3" text-anchor="start">change the order and stop there</text><rect x="16" y="104" width="368" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="28" y="124" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2. A few left?</text><text x="28" y="144" font-size="15" fill="#e6edf3" text-anchor="start">move them off the main path, open the angle</text><rect x="16" y="166" width="368" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="28" y="186" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3. Many left?</text><text x="28" y="206" font-size="15" fill="#e6edf3" text-anchor="start">split, group or switch to a table</text></svg>
```

## Three ways of showing less
When step 6 says there is no way out, three honest routes remain. None of them is free.

**Split.** Two figures, each with its own question. The crossing disappears because the lines are no longer on the same sheet. The price is that the reader has to join the two in her head. The set of figures is the subject of the lesson [aula:visoesconjunto].

**Group.** Three services that receive the same links become one box, and nine arrows become three. The price is that the figure no longer says whether **all** the links exist or only some of them. If one does not exist, the box lies. Write down the exception.

**Repeat the box.** Fares appears twice, once near the App and once near the Kiosk. Researchers call this splitting a vertex. Anaïs Villedieu, in a thesis at the Vienna University of Technology, points out the advantage over deleting links: nothing is lost, and the cost is the visual weight of the copies [@villedieu2023, p. 82]. The idea has also been studied in Brazil, in a master's dissertation at UFPR on making networks planar by splitting vertices [@inacio2003]. The risk at work is another: the reader sees two boxes and concludes that there are two systems. A visible mark of repetition, with the same name, is compulsory.

## When many are left, cross in a block
There is a way in between, which came from metro maps. When five parallel lines have to change places with four others, the crossings are twenty, whatever the layout. Spread over the map, they are twenty doubts. Gathered at a single point, where one whole bundle passes another, they become **one** place for the eye to resolve.

Researchers call this a block crossing. The survey by Hsiang-Yun Wu and colleagues on transit maps observes that it can look cleaner even when the number of individual crossings is **larger** [@wu2020, section 4.2]. It is one more case in which the bare count points the wrong way.

In your diagram, the home-made version is to choose a corridor. All the monitoring arrows go down a strip on the right, for example, and cross the main flow at a single height, at a right angle. The count does not change. The number of places where someone has to think does.

## An A/B test that fits in an afternoon
Arguing about taste never ends. Measuring does. This protocol uses two drawings of the same network and a few people.

1. Choose two questions about paths and one about location ("where is the Fares service?").
2. Half the people see drawing A first, the other half see B first. Change the names of the boxes between one and the other, so that nobody answers from memory.
3. Note the time and whether the answer is right. Do not help.
4. For each person, see in which drawing she did better.

How many people? If the two drawings were equal, each person would have a 1/2 chance of doing better in each. The chance of **five out of five** doing better in the same drawing, chosen before the test, would be $1/2^5$, about 3%. Seven or more out of eight, 3.5%. Eight or more out of ten, 5.5%.

::: limite What five out of five does not say
It says that the direction is probably not chance, for people like those, on that network and with those questions. It does not say how large the gain is. And it loses its meaning if you look at the results, change the question and test again until five comes up.
:::

# linhas
## How many links fit without crossing
In the first-pass challenge, nine links between three screens and three services would not fit without a crossing, and eight did. That is not an accident of the number six. There is a limit for every network, and you work it out with a subtraction.

The starting point is Euler's relation. In a crossing-free drawing of a connected network, with $n$ nodes, $m$ links and $f$ regions (counting the outer one), $n - m + f = 2$.

::: teorema The limit of the plane
Take a network with $n \ge 3$ nodes, without repeated links or loops, drawn without crossings. Then $m \le 3n - 6$. If the nodes divide into two groups and there are links only between different groups, then $m \le 2n - 4$.
:::

::: demonstracao
Adding links until the network is connected only makes the claim stronger, so suppose it is connected. Walk along the edge of each region and count the links you travel. Each link is travelled twice in all, once on each side. The counts add up to $2m$. As there are no repeated links, each edge walk has at least 3 steps, and $3f \le 2m$. By Euler's relation, $f = 2 - n + m$. Substituting, $6 - 3n + 3m \le 2m$, that is, $m \le 3n - 6$.

With two groups, a closed walk changes group at every step and has even length. Each edge walk then has at least 4 steps, and $4f \le 2m$. The same substitution gives $m \le 2n - 4$.
:::

The diagram with "screens on one side, services on the other" is the second case. With three and three, $n = 6$ and the limit is $2 \times 6 - 4 = 8$. There are nine links. The ninth crosses something, always, in any drawing, with straight lines or curves.

```svg alt="Ring of six nodes alternating screens and services; one link inside, one outside, and the third, dashed, cuts the inside one" legenda="Blue: screens A1, A2 and A3. Green: services T, V and R. Any drawing of the nine links has this problem somewhere."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The ring separates inside from outside</text><path d="M200 70L276.21 114" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M276.21 114L276.21 202" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M276.21 202L200 246" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M200 246L123.79 202" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M123.79 202L123.79 114" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M123.79 114L200 70" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M200 70L200 246" fill="none" stroke="#facc15" stroke-width="3"/><path d="M276 202C350 260 330 20 200 38C130 44 90 70 124 114" fill="none" stroke="#c084fc" stroke-width="3"/><path d="M123.79 202L276.21 114" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6"/><circle cx="200" cy="158" r="10" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="200" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A1</text><circle cx="276.21" cy="114" r="15" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="276.21" y="119" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">T</text><circle cx="276.21" cy="202" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="276.21" y="207" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A2</text><circle cx="200" cy="246" r="15" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="251" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">V</text><circle cx="123.79" cy="202" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="123.79" y="207" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A3</text><circle cx="123.79" cy="114" r="15" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="123.79" y="119" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">R</text><text x="16" y="284" font-size="15" fill="#a9b7c6" text-anchor="start">yellow inside, purple outside,</text><text x="16" y="304" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">and the dashed one has nowhere to go</text></svg>
```

The figure shows the same proof with another argument, the one in the challenge's hint. The ring closes a curve, and a closed curve separates inside from outside. Each diagonal that goes inside blocks the other two from going inside. One goes inside, another outside, and the third has no side left.

The sum also works for the first case. Five systems in which each talks to all the others have 10 links. The limit is $3 \times 5 - 6 = 9$. **Five fully integrated systems do not fit on a sheet without a crossing.** It is a good argument to take to an integration meeting, and it does not depend on the talent of whoever draws.

The limit works in one direction only. Going over it proves that there is a crossing. Staying under it does not prove that there is none. A network of 100 boxes may have few links and hide the nine links of the challenge in a corner. To decide for certain there is a complete criterion: a network fits in the plane exactly when it does not contain, perhaps with extra nodes in the middle of the lines, one of the two patterns you have seen, five all with all or three with three. Alexandre Noma, in a master's dissertation at the University of São Paulo, describes and compares programs that decide this in time proportional to the size of the network. Their answer comes with a justification: the drawing, when it exists, or the forbidden pattern that was found [@noma2003].

## When it does not fit, how many are left at the least
The limit becomes an estimate of what is left. If a drawing has $\text{cr}$ crossings, delete one link from each. That is at most $\text{cr}$ deleted links, and what remains has no crossing. Hence:

$$ \text{cr}(G) \ge m - (3n - 6), \qquad \text{or } m - (2n - 4) \text{ with two groups.} $$

A platform with 20 services and 60 calls has at least $60 - 54 = 6$ crossings, in the best drawing anyone could make. Before asking for "a clean drawing" of everything, do that subtraction.

For dense networks the estimate is weak, because each deleted link usually has several crossings. An argument by random draw improves it a great deal. The result is called the **crossing lemma**. It was proved independently by Ajtai, Chvátal, Newborn and Szemerédi and by Leighton, and the proof below is the usual probabilistic version, summarised by Schaefer [@schaefer2013, p. 4].

::: teorema Crossing lemma
If $m \ge 4n$, then $\text{cr}(G) \ge \dfrac{m^3}{64\, n^2}$.
:::

::: demonstracao
Take a drawing with the smallest number of crossings. In it, two links that leave the same node do not cross: if they did, swapping the stretches between the node and the crossing would give a drawing with fewer. So each crossing involves four different nodes.

Draw nodes at random: each stays with probability $p$, independently. A link survives with probability $p^2$, and a crossing with $p^4$. In what remains, the previous estimate holds, in the weaker form $\text{cr} \ge m - 3n$, which works for any $n$. Taking the mean on both sides, $p^4\,\text{cr}(G) \ge p^2 m - 3pn$. Divide by $p^4$ and choose $p = 4n/m$, which is at most 1 by hypothesis:

$$ \text{cr}(G) \ge \frac{m}{p^2} - \frac{3n}{p^3} = \frac{m^3}{16 n^2} - \frac{3 m^3}{64 n^2} = \frac{m^3}{64 n^2}. $$
:::

What matters at work is the **cube**. Doubling the number of links between the same systems multiplies by eight the floor guaranteed by the lemma. An integration map that grows without gaining boxes gets worse much faster than intuition suggests.

The constant 1/64 improves slowly. Schaefer records 1/29, for $m > 7n$ [@schaefer2013, p. 45]. In 2024, Aaron Büngener and Michael Kaufmann reached 1/27.48, for $m > 6.77n$ [@bungener2024]. For your diagram, the difference does not exist. For the theory, it is one way of measuring how much is still not understood.

## All with all: the brick problem
What if every screen talks to every service? In two columns, each pair of screens and each pair of services produce one crossing. With $m$ screens and $n$ services that is $\binom{m}{2}\binom{n}{2}$. With four and four, 36.

Now put the screens on a horizontal line and the services on a vertical one, half on each side of the centre.

```svg alt="On the left, four screens and four services in two columns, a tangle; on the right, the screens on a horizontal line and the services on a vertical one, with four marked crossings" legenda="The links are the same: all with all. Only position changed. Four is the smallest number possible for this case."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">16 links, 36 or 4 crossings</text><path d="M34 70L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 70L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 70L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 70L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><circle cx="34" cy="70" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="70" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="34" cy="120" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="120" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="34" cy="170" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="170" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="34" cy="220" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="220" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M198 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M198 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M198 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M198 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><circle cx="315.3" cy="174" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="315.3" cy="118" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="256.7" cy="174" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="256.7" cy="118" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="198" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="242" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="330" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="374" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="286" cy="62" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="104" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="188" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="230" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="87" y="260" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">in columns: 36</text><text x="286" y="260" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">in a cross: 4</text></svg>
```

::: teorema Drawing in a cross
That drawing has $Z(m,n) = \left\lfloor\frac{m}{2}\right\rfloor \left\lfloor\frac{m-1}{2}\right\rfloor \left\lfloor\frac{n}{2}\right\rfloor \left\lfloor\frac{n-1}{2}\right\rfloor$ crossings.
:::

::: demonstracao
The two lines divide the sheet into four corners, and each link stays in one of them. In one corner, take two screens and two services. Of the links between them, only one pair crosses: the one from the inner screen to the outer service and the one from the outer screen to the inner service. So each corner has one crossing for each pair of screens and pair of services on that side.

Adding up the sides, the total is the product of two factors. The one for the screens is $\binom{\lfloor m/2 \rfloor}{2} + \binom{\lceil m/2 \rceil}{2}$. If $m = 2k$, it is $k(k-1)$. If $m = 2k+1$, it is $k^2$. In both cases it is $\lfloor m/2 \rfloor \lfloor (m-1)/2 \rfloor$. The factor for the services is the same, with $n$.
:::

The program checks the formula by drawing and counting.

```python rodar
def formula(m, n):
    return (m // 2) * ((m - 1) // 2) * (n // 2) * ((n - 1) // 2)


def axis(k):
    half = k // 2
    return [-i for i in range(1, half + 1)] + [i for i in range(1, k - half + 1)]


def cross(x1, y1, x2, y2):
    same_side = x1 * x2 > 0 and y1 * y2 > 0
    return same_side and ((abs(x1) - abs(x2)) * (abs(y1) - abs(y2)) > 0)


def drawing(m, n):
    wires = [(x, y) for x in axis(m) for y in axis(n)]
    return sum(cross(*p, *q) for i, p in enumerate(wires) for q in wires[i + 1 :])


print("screens x services   links  drawing  formula")
for m, n in [(3, 3), (3, 4), (4, 4), (5, 5), (6, 6), (4, 10)]:
    print(f"{m:5} x {n:<9}{m * n:9}{drawing(m, n):9}{formula(m, n):9}")
```

Kazimierz Zarankiewicz published in 1955 the proof that this drawing is the best possible. The proof had an error, described later by Richard Guy. Today we know that the formula is right when the smaller of the two sides has up to 6 nodes, and in a few more cases, such as 8 by 10. In general, it is still a **conjecture** [@clancy2020, p. 9-10, 74]. A question that fits on a napkin has been open for more than seventy years.

For your work, the known answer goes a long way: up to six screens with any number of services. And the practical lesson is the comparison. The cross position removes 32 of the 36 crossings. Whoever only reorders all-with-all columns removes none, because every order gives the same number.

## Why no program guarantees the best drawing
Diagram editors have a "tidy up" button. It does not promise the minimum, and that is not laziness on the part of whoever made it.

Michael Garey and David Johnson proved in 1983 that finding the crossing number of a network is an NP-complete problem [@garey1983]. In plain words: no method is known that solves every case in reasonable time, and finding one would solve at a stroke thousands of other problems held to be hard. The difficulty resists almost everything that has been tried to get round it.

| Restriction that seems to help | What has been proved |
|---|---|
| Network that would be planar without **one** link | Still hard [@cabello2013, p. 1] |
| Each node with only three links | Still hard [@cabello2013, p. 1] |
| Network shaped like a thick line, of width 12 | Still hard [@hlineny2024, p. 1] |
| Accepting an answer close to the best | There is a factor below which this is hard too [@cabello2012, p. 1] |
| Asking only "can it be done with up to $k$ crossings?", with $k$ small and fixed | Becomes tractable [@hlineny2024, p. 2] |

The first row is the most surprising. Knowing that the network becomes planar without a single arrow does not make it any less hard to find the best drawing with it. The last row is the one that saves everyday work: good diagrams have few crossings, and for few the search is feasible.

Between the two extremes, the theory has a gap. Julia Chuzhoy and Zihan Tan showed in 2022 a method with a better guarantee than earlier ones for networks in which no node has too many links, and they describe the distance between what we know how to do and what we know to be impossible as large [@chuzhoy2022, p. 1].

::: limite What "hard" does not mean
NP-complete speaks of the worst case, with networks that grow without limit. It does not say that **your** diagram of 15 boxes is hard. A program solves many small cases completely, and you solve several by hand. The result says that it is useless to expect a general guarantee from a button.
:::

## Two columns: hard on paper, tame in practice
The case of the wall is more restricted: two columns, one of them fixed. Even so, finding the best order for the other is hard in the same sense [@junger1997, p. 1]. The mean rule settles it when the answer is zero. And when it is not?

The key is that the total separates into pairs. For two boxes $u$ and $v$ on the right, call $c_{uv}$ the crossings between their links when $u$ is above. The total for any order is the sum of one number per pair, $c_{uv}$ or $c_{vu}$. No order can do better than choosing the smaller of the two in every pair:

$$ \text{cr} \ge \sum_{\{u,v\}} \min(c_{uv}, c_{vu}). $$

It is a floor. It may be out of reach, because the choices for the pairs may contradict each other: $u$ above $v$, $v$ above $w$ and $w$ above $u$. That is where the difficulty comes from. When there is no contradiction, the floor **is** the answer.

The program compares the original order, the mean order, the best of all and the floor, on six random networks with six boxes on each side.

```python rodar
from itertools import permutations
import random


def cross(near, order):
    total = 0
    for i, u in enumerate(order):
        for v in order[i + 1 :]:
            total += sum(a > b for a in near[u] for b in near[v])
    return total


def network(seed, n=6, links=14):
    r = random.Random(seed)
    every = [(a, b) for a in range(n) for b in range(n)]
    near = {b: [] for b in range(n)}
    for a, b in r.sample(every, links):
        near[b].append(a)
    return {b: v for b, v in near.items() if v}


def by_mean(near):
    return sorted(near, key=lambda b: sum(near[b]) / len(near[b]))


def floor(near):
    nodes = list(near)
    return sum(
        min(cross(near, (u, v)), cross(near, (v, u)))
        for i, u in enumerate(nodes)
        for v in nodes[i + 1 :]
    )


print("net     random   mean    best floor")
for s in range(1, 7):
    v = network(s)
    best = min(cross(v, o) for o in permutations(v))
    print(f"{s:4}{cross(v, sorted(v)):10}{cross(v, by_mean(v)):7}{best:8}{floor(v):6}")
```

In five of the six networks the mean reached the best. In the sixth it was one crossing above. In all six, the floor and the best coincide. They are six small networks, not a proof.

For a serious measurement, Michael Jünger and Petra Mutzel worked out the exact answer in hundreds of cases and compared seven rules. With one side fixed and sparse networks, the mean was between 1% and 4% above the optimum, and the median about 10% [@junger1997, p. 11]. The floor was also very close to the optimum. When **both** sides could change, the picture turned round: in the sparsest networks, the best rule was from 5 to 33 times above the minimum [@junger1997, p. 13].

The contrast teaches where to spend effort. Fix a side that means something to the reader, and the mean rule serves. If both sides are free, do not trust the first answer: start from several different orders.

In a master's dissertation at Unicamp, in Brazil, João Marchete Filho used another data structure, the PQR tree, to improve the mean and the median in layered drawings. The new methods reduced crossings further in 42% of the cases and tied in 45%, in a time that allows interactive use [@marchete2013]. The ties say as much as the wins: close to half of the test networks were already well served by the old rule.

## An experiment from the inside: 6.8, 14.7 and 29.4 seconds
Now the other side of the lesson: what crossings do to people. Huang's study is good to read slowly, because the author published the drawings, the times and his own doubts.

**The design.** Sixteen people, six figures. Three of them showed the same network of 32 nodes and 43 links. The right path stayed in the same place in all three. Around it, the rest of the network was moved: not crossing the path, crossing it at almost 90 degrees, crossing it at a sharp angle. Each person did three tasks: follow the path with its ends highlighted, follow it without highlighting, and find the node with the most links [@huang2008, p. 2-3].

```svg alt="Bars: on the path, 6.8, 14.7 and 29.4 seconds; on the node, 16.4, 20.0 and 23.2" legenda="Median time of 16 people. At the top, the wait more than quadruples. Below, it grows far less."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The same path, three neighbourhoods</text><text x="16" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">follow a path</text><rect x="16" y="64" width="42.903" height="24" rx="3" fill="#34d399"/><text x="66.903" y="81" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">6.8 s, no crossing</text><rect x="16" y="95" width="92.862" height="24" rx="3" fill="#facc15"/><text x="116.862" y="112" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">14.7 s, wide angle</text><rect x="16" y="126" width="185.283" height="24" rx="3" fill="#fb8b8b"/><text x="209.283" y="143" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">29.4 s, sharp angle</text><text x="16" y="180" font-size="15" fill="#a9b7c6" text-anchor="start">find the most connected node</text><rect x="16" y="190" width="103.131" height="24" rx="3" fill="#34d399"/><text x="127.131" y="207" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">16.4 s, no crossing</text><rect x="16" y="221" width="125.811" height="24" rx="3" fill="#facc15"/><text x="149.811" y="238" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">20.0 s, wide angle</text><rect x="16" y="252" width="146.286" height="24" rx="3" fill="#fb8b8b"/><text x="170.286" y="269" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">23.2 s, sharp angle</text></svg>
```

**What the eyes did.** With crossings close to a right angle, the gaze became slower and stayed smooth. With sharp angles, it went back and forth around the meeting point. One person remarked that crossings affected them except at right angles [@huang2008, p. 5].

**What the study does not separate.** The sharp-angle drawing also has **more** crossings than the wide-angle one. The author warns that the difference cannot be put down to the angle alone [@huang2008, p. 6]. And in those three drawings nobody got the path wrong, because there was only one. The effect measured is on time.

**The finding nobody was looking for.** In the other set of figures, the shortest path ran far from the straight line between the two nodes. Fifteen of the 16 people began with a longer path that went in the direction of the target [@huang2008, p. 5]. Huang called this the geometric-path tendency: the eye goes where the target is, even when the arrow does not.

That tendency has a direct consequence for your figure. **A path that doubles back misleads more than a right-angle crossing.** If the right answer is an arrow that goes the long way round, people will find it last.

And it does not seem to belong to the eye alone. In a study with eight blind or low-vision people reading raised networks, one participant followed with her finger the link that pointed towards the target, met a dead end and went back [@yang2020, p. 9]. It is one case, not a measurement. It shows that the hand also uses geometry as a guess.

## Why a neighbouring line slows the eye
Huang's times have a possible explanation in another science. Since the 1980s, psychologists have studied a minimal task: there are two curves on the screen, and the person says whether two points are on the same curve. It feels instant. It is not. The time grows with the length of the curve, as if something were walking along it.

Daniel Schmid and Heiko Neumann summarise what is known in a 2025 paper. Attention spreads along the curve from the starting point, and its speed depends on the **neighbours**. When the other curve is far away, attention advances in long strides. When it is near, it advances in short steps, because only a finer part of vision can separate the two [@schmid2025]. The authors build a model of the brain that reproduces this behaviour. The model is a hypothesis. The dependence on distance comes from earlier experiments, which they cite.

The link with diagrams is this lesson's inference, and it gives three predictions that fit what has been measured:

- A crossing at a **sharp angle** keeps the two lines close for a long stretch. The braking lasts longer. At a right angle, the neighbourhood soon ends.
- Two lines that are **parallel and touching** slow you down without ever crossing. The crossing counter says zero, and reading is still slow.
- A crossing **away from the path** slows nothing, because attention does not go there.

The second prediction deserves a test on your own diagram. Move parallel lines apart before celebrating the zero.

## Second and third place: bends and symmetry
The other two criteria in the sentence are still to be discussed. The data on them are scarcer and agree less.

**Bends.** In the abstract study of 1997, reducing bends helped, with a smaller effect than crossings [@purchase1997]. For class diagrams, 91% preferred the drawing without bends. For collaboration diagrams, the preference vanished [@purchase2002, p. 265, 268]. There is a built-in conflict: aligning everything to a grid, which the same students put in second place, **creates** bends. Those who rejected the grid drawing named precisely the elbows. You cannot maximise both.

Philipp Kindermann, Wouter Meulemans and André Schulz tested a related idea, with 84 volunteers on the internet: use fewer straight segments, by making several links run on in the same direction. They expected more readable drawings. For sparse networks, the hypothesis fell: finding the path was in general better in the ordinary drawing, and the advantage appeared only in large random networks. In taste, training weighed. People from mathematics or computing preferred the classic tree, from top to bottom. The others preferred the version with few segments [@kindermann2017, p. 11]. The person who draws software and the person who reads the drawing may like different things by profession.

**Symmetry.** Its support is the thinnest of the three. In the 1997 study it helped less than crossings. Most of the argument in its favour is about perception: symmetrical parts are seen as a set. That helps when the symmetry is **true**, as in two identical zones of a redundant system. It hinders when it is decorative, because it suggests an equivalence that does not exist. Two mirrored boxes say "we are alike".

The conflict with crossings is real. Huang recalls that removing every crossing can hide the network's symmetry [@huang2008, p. 1]. Think of five systems all linked to each other. The drawing as a pentagon with a star has five crossings and shows at once that nobody is special. The drawing with a single crossing, the minimum, makes one of them look like the centre. If the message is "everyone depends on everyone", the pentagon tells the truth better.

::: exemplo A tie-breaking rule closer to the data
For system diagrams, the lesson proposes to read the order like this. **First**, crossings on the main path. **Second**, the direction of flow and the continuity of that path, which includes its bends. **Third**, the remaining crossings. **Last**, bends away from the path, alignment and symmetry, except when symmetry is the message. It is our combination of different studies, not a result tested as a whole.
:::

## Large networks: what the table says and what the abstract says
Stephen Kobourov, Sergey Pupyrev and Bahador Saket asked whether the rule survives in large networks. They used real networks, of recipes and of co-authorship, with 40 and 120 nodes. For each, they generated 10 thousand drawings and chose two: the one with the fewest crossings and another with about twice as many. Sixteen people did four tasks on each [@kobourov2014, p. 236-239].

| Networks | Time, fewer and more crossings | Difference | Correct, fewer and more crossings |
|---|---|---|---|
| 40 nodes | 48.8 s and 56.6 s | 7.8 s, 16% | 94.1% and 89.4% |
| 120 nodes | 58.0 s and 62.2 s | 4.2 s, 7% | 86.3% and 83.1% |

The numbers are from tables 1 and 2 [@kobourov2014, p. 241-242]. The authors' conclusion: the effect is significant in small networks and not significant in large ones, and so reducing crossings matters less in the large ones.

The tests compare each person with herself. Dividing the $t$ of each test by $\sqrt{16}$ gives a standardised effect size, and the sum is ours. On time, it is 0.72 for the small ones. For the large ones, from the printed $t$, 0.50. On correct answers, 0.70 and 0.50. Medium to large effects, at both sizes. The part "Break it on purpose" shows why the words "not significant" make the second row look like zero when it is not.

# quebre
## "In a large drawing, crossings do not matter" reads too much
It is the sentence that travels most about the study by Kobourov and colleagues. It stumbles on three points, and all three help with reading any paper that has "significant" in its abstract.

**First: the table contains an inconsistency.** For time in the 120-node networks, it gives $t(15) = 2.0$ and $p = 0.24$ [@kobourov2014, p. 241]. The two do not match. With 15 degrees of freedom, $t = 2.0$ corresponds to $p \approx 0.064$. To give $p = 0.24$, the $t$ would be about 1.2. One of the two numbers was printed wrongly, and we do not know which. The text also says that time worsened significantly in the large, sparse networks, and the table gives $p = 0.13$ for them.

**Second: the intervals overlap.** We worked out the 95% intervals from the table, with the two possible readings of the large case.

```svg alt="Three intervals: 40 nodes, from 2.1 to 13.5 seconds; 120 nodes, from minus 0.3 to 8.7 or from minus 3.1 to 11.5" legenda="Dot: mean difference. Line: 95% interval worked out by this lesson from the paper's table, whose t and p disagree in the large case. The lines overlap."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Extra seconds with twice the crossings</text><path d="M70 44L70 206" fill="none" stroke="#e6edf3" stroke-width="2"/><text x="70" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M172.5 44L172.5 206" fill="none" stroke="#2a3646" stroke-width="1"/><text x="172.5" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M275 44L275 206" fill="none" stroke="#2a3646" stroke-width="1"/><text x="275" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="78" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">40 nodes</text><path d="M113.05 80L346.75 80" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="229.9" cy="80" r="7" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="78" y="114" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">120 nodes, from printed t</text><path d="M63.85 132L248.35 132" fill="none" stroke="#c084fc" stroke-width="4"/><circle cx="156.1" cy="132" r="7" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="78" y="166" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">120 nodes, from printed p</text><path d="M6.45 184L305.75 184" fill="none" stroke="#c084fc" stroke-width="4"/><circle cx="156.1" cy="184" r="7" fill="#0f1419" stroke="#c084fc" stroke-width="3"/></svg>
```

The delay in the large networks may be none, and it may be greater than in the small ones. The study does not know. With 16 people, it had no way of knowing.

**Third: "one passed and the other did not" is not a comparison.** Andrew Gelman and Hal Stern showed that the difference between a significant result and a non-significant one is often not itself significant [@gelman2006]. The right question is whether the delay in the small ones **differs** from the delay in the large ones: 7.8 against 4.2 seconds, a difference of 3.6. Treating the two errors as independent, which is rough because they are the same people, the error of that difference is close to 3.4 seconds. We did not find a test of that difference in the paper.

What still stands is more modest and still useful. Doubling the crossings of a large drawing did not produce a disaster. In the large networks, two measures even improved with more crossings: listing neighbours became 10 seconds faster, and finding shared neighbours had more correct answers [@kobourov2014, p. 241-242]. If the budget is short, the small drawing, read every day, deserves the care first.

## Crossings are also a thermometer of size
Vahan Yoghourdjian and colleagues measured 22 people, all from computing, looking for paths in 42 networks of 25 to 175 nodes. They recorded correct answers, time and three signals from the body: eyes, heart and electrical activity of the brain. Above 50 nodes in dense networks, and 100 in sparse ones, people began to have great difficulty. The measured effort rose with difficulty and then **fell**, probably because they were giving up [@yoghourdjian2020, p. 1].

What predicted the difficulty? The number of nodes explained 70% of the variation. The number of links, 70%. The total of crossings, 69% [@yoghourdjian2020, p. 9]. The three tie because they travel together: a larger network has more links and more crossings. The study cannot say which of the three tires people.

::: debate The total in the drawing or the path being sought?
**Ware and colleagues** point to the path: what counts is the lines that cut it. They used networks drawn by a program and estimated the cost of each factor.
**Yoghourdjian and colleagues** point to the whole: measures of the entire drawing predicted difficulty better than those of the path, which explained from 45% to 53%.
Both positions may be right under different conditions. When the reader finds the path at once, only the path matters. When she has to explore several before deciding, she crosses the whole network. The authors of the second study raise that explanation. In an architecture diagram with the main path thickened, the first condition is more likely, but that is this lesson's inference.
:::

## Zero crossings can be the worse drawing
Huang shows two versions of the same planar network. The first, from a program that guarantees zero crossings, squeezes nodes and lines into a corner. The second has some crossings and room to breathe, and the relations are clearer to see [@huang2016, p. 2]. It is an example chosen by the author, not a measurement. Anyone who has seen a program deliver that kind of result will recognise it.

There are cases in which a crossing **helps**. In sociograms, when the question was how many groups there were, it was better to let the links inside each group cross than to move people away from it [@huang2008, p. 1]. Position was saying "these go together", and that was worth more than cleanliness.

Bonita Sharif and Jonathan Maletic saw something similar in class diagrams. With 15 participants and an eye tracker, they compared two arrangements in tasks of recognising design patterns. The better one was the arrangement in which the classes of the same pattern were close together and in the customary position, **even while breaking general drawing criteria** [@sharif2010].

The rule that follows: before moving a box to remove a crossing, ask what its position was saying. If it said "same team", "same layer" or "same moment", the crossing was the price of a piece of information. The first-pass decision, with the management's organisation chart, is that dilemma in miniature.

## In software diagrams, the effect gets lost among the others
Harald Störrle pooled the data from several of his experiments: 156 participants, 60 diagrams of the five most used kinds of UML. In each he counted the layout flaws, among them crossings and bends, and compared them with correct answers to comprehension questions. More flaws, fewer correct answers, with a correlation of $-0.42$. More elements, fewer correct answers, with $-0.27$ [@storrle2016, table 3].

Before celebrating, three cautions:

- **It is a correlation between diagrams**, not between a diagram and its clean version. About 18% of the variation in mean scores goes with the flaws. The rest does not.
- **The count mixes flaws.** You cannot tell how much is due to crossings.
- **It depends on who reads.** For the group with the most expertise, of 11 people, the correlation was $-0.17$, not significant. For engineering students, $-0.51$ [@storrle2016, table 3].

The author himself says that expertise weighs more than size and layout quality, and recalls that earlier experiments with UML found very small effects. In another paper, with 78 participants, he recommends, in the absence of better information, diagrams of 30 to 60 elements, counting labels among them [@storrle2016b, p. 13].

The consequence is about fairness. The person who reviews the diagram is usually the one who suffers least from the crossings: she knows the system and makes up for the defect from memory. The person who arrived last week suffers more and complains less. **"I understood it" is not a test.**

## In three dimensions, the angle changes sign
Virtual reality promises to end the problem: in a space of three dimensions, two lines almost never touch. Ying Zhang and colleagues tested this with 28 people. The lines do not touch, but they seem to cross depending on the point of view. The number of those apparent crossings worsened both accuracy and time, as on the sheet [@zhang2025, p. 12-13].

The angle did the **opposite** of what was expected. In the search for the shortest path, sharp angles gave more correct answers. The authors report that they double-checked the analysis, so strange was the result, and note that it does not hold for the other tasks [@zhang2025, p. 13]. It is a single study. It warns that "open the angle" is a rule for the sheet, not a law of perception.

## The Paris map: faster to use and less liked
The most instructive documented case about lines and people does not come from software. Metro maps are networks drawn for following paths, with millions of readers a day. The worldwide convention uses straight lines in four directions. Researchers compared the official Paris metro map, which follows the convention, with a version made only of smooth curves.

For planning routes, the version with curves was faster in several experiments. People, however, did not prefer the version that helped them more. The survey describes this separation between what is preferred and what works as persistent: it appears in every study that asked both things [@wu2020, section 5.3].

What explains the advantage? The survey itself asks for caution. The two maps differed in more than one respect, and the one with curves had been designed to give each line a **simple trajectory**, with few abrupt changes of direction. To conclude that "curves are better than straight lines" would be wrong, even for Paris [@wu2020, section 5.3]. It is the same prudence we asked for with Huang's 29.4 seconds.

Three lessons for people who draw systems:

- **Continuity is a criterion in its own right.** A path with no crossings and six elbows may lose to one with a crossing and no elbows. That is what Ware and colleagues were already pointing to.
- **A vote does not choose a map.** If the team chooses by preference, it may choose the slower one.
- **Whoever tells the story has a side.** Maxwell Roberts, author of the Paris experiments, designs maps with curves and is one of the survey's authors. That does not invalidate the data. It is a reason to want repetitions by other groups.

## Position also hands out power
Management wanted the services in the order of the organisation chart. It looks like an aesthetic whim, and it seldom is. Whoever is at the top of the sheet seems to be in charge. Whoever is in the centre seems essential. Whoever is in the corner, with many lines arriving, seems to be the problem.

The mean rule has a political effect here that is worth saying aloud: it takes from the hierarchy the right to decide the order and hands it to the links. A department may discover, from the figure, that it is at the end of the queue. Before publishing, show the drawing to those who changed places and explain the criterion. "The order follows who talks to whom" is a sentence people accept. A place at the bottom with no explanation turns into a meeting.

## Sixteen ties and a choice nobody signed
"The sums put you down there." Heitor said this to Valdete and thought it would help.

The aquarium in this scene is fictional. Five departments use five systems, with nine links. Valdete runs Visitor Services, and her box used to open the sheet. Heitor, who looks after the drawing, applied the rule from this lesson. The map went from 3 crossings to 1, and Visitor Services went from first place to fourth. At the top came Tanks, which is Ciro's. On Thursday the same sheet would open the meeting that divides the year's budget.

Valdete did not dispute the sums. She asked to see them. Here are the two versions, with departments listed from top to bottom:

| Version | Order of departments | Order of systems | Crossings |
|---|---|---|---|
| Heitor's | Tanks, Quarantine, Kitchen, Visitor Services, Education | Sensors, Records, Feed, Box office, Diary | 1 |
| Valdete's, done by hand | Visitor Services, Education, Tanks, Quarantine, Kitchen | Box office, Diary, Sensors, Records, Feed | 1 |

A tie. A program tried all 14,400 combinations of order: sixteen have one crossing, and none has zero. In four of those sixteen, Visitor Services opens the sheet.

The mean rule is honest and it is not complete. It discards almost everything and hands back a group of sheets that are equally clean. Among those, somebody chooses. Heitor chose without noticing, because the program showed that one first. The sentence "the order follows who talks to whom", which the previous section recommends, is only true if the rest comes with it: **"and, among those that tied, I chose this one for this reason"**.

### What each person was defending
Valdete has 60 people on her team, and she once lost money in a year when Visitor Services appeared at the end of a report. It may have been coincidence. She does not want to pay to find out.

Ciro looks after the water. If the oxygen drops, there are forty minutes to act. He never asked to be at the top. But he liked it, and told Heitor in the corridor: "they finally understand".

Heitor wanted a clean sheet and a quiet week. He also wanted not to be seen as taking sides, and so he credited the sums with a decision that was his.

And somebody was missing. The last crossing comes from Quarantine, which reads the water sensors. Someone suggested: "take that arrow out, it is only a lookup, and we get to zero". Iolanda, who runs Quarantine, was not in the conversation. Without the arrow, the budget sheet would say that the sensors serve one department, when they serve two.

### How large Valdete's fear should be
Steffen Giessner and Thomas Schubert showed students the organisation chart of an invented company. For half of them, the line between the manager and the team was 2 centimetres long. For the other half, 7. With the long line, the manager seemed more powerful: 5.01 against 4.62, on a scale from 1 to 7, with 64 participants [@giessner2007, p. 9 to 11 of the manuscript]. Stretching the sheet sideways had no effect [@giessner2007, p. 14 of the manuscript].

So is she right? In part. The difference is four tenths of a point, measured in people who knew nothing else about the manager. The authors warn that the studies are artificial and that it may be too early to carry them over to real settings [@giessner2007, p. 31 of the manuscript]. At the aquarium, everyone knows Valdete. The study does not say that a place on the sheet changes a budget. It says the place is not neutral for someone who knows little, such as a new board member.

### What they did, and what it cost
Three routes had some merit. Going back to the old sheet would please Valdete and take the duty team back to three crossings. Publishing Heitor's would save time and leave the doubt hanging. Adopting Valdete's would be equally clean, and Ciro would read it as a defeat.

Heitor took the tie to all three of them, Iolanda included, with one question: "what is this sheet for?". It is for the duty team. On duty, the first question is about the water. The version with Tanks at the top stayed, Iolanda's arrow stayed, and the footer gained two lines: *Order chosen from sixteen with the same result, by urgency on duty. It does not show importance or budget priority.*

The budget meeting now opens with a table in alphabetical order. Heitor lost two days and the comfort of blaming the sums. Valdete lost the top of the sheet, and heard it from him, before Thursday. She was not pleased. She was informed, and she pointed out a mistake in another arrow.

::: exercicio Tell the person who moved down
You have redrawn a map. A colleague's department went from first place to last, and other orders had the same number of crossings. Write the message to her, in up to six sentences, before you publish.
:::
::: solucao
One version: "Rosa, in the new map Customer Support has moved to the end of the column. The crossings fell from 9 to 2. Other orders would give the same result, and I chose this one because the sheet is used to follow requests, and they end there. It does not measure importance, and the footer says so. Can you see a use in which that position gets in the way? I publish on Friday, and it can change until then."

**Marking, from 0 to 5.** Mentions the change of place in the first sentence (1). Admits the tie and owns the choice (2). Links the choice to what the sheet is for (1). Asks something that can still change the result, with a date (1). Take off 1 mark for "the algorithm decided".
:::

**One step up.** A principal distrusts any result that arrives as the only one, and asks how many tied. A director looks at her own table. She was the one who used a duty map to open the division of the money, and in doing so she taught five departments to fight for a place on the sheet.

## Who is left out when the figure is the only answer
No study in this part, so far, has included people who do not see the sheet. Yalong Yang and colleagues compared four ways of presenting networks to eight blind or low-vision people. Raised drawings with nodes and lines were better for following paths and finding groups. A table and a list in braille were better for questions about neighbours [@yang2020, p. 1].

The detail that matters here comes from the workshop. The person who transcribes material into relief recommended a **gap** at each crossing, so that the finger does not switch lines. An experienced reader tried a small gap and a large one and preferred the small [@yang2020, p. 4]. The same gap helps anyone looking at a poor copy.

The conclusion for your document is cheap: every figure about paths should come with the list of links as text. It serves people who use a screen reader, people who will search for the name of a system and people who will check whether the figure is right.

## When the count becomes a target
Suppose the team adopts "zero crossings" as an acceptance criterion. The cheapest way to comply is to **delete arrows**. The second cheapest is to run the line behind a box. The drawing ends up clean and false.

That is not an imaginary risk for anyone who has read the lesson [aula:goodhart]: a measure that becomes a target stops measuring. The antidote is to declare, next to the number, what was left out. "Twelve monitoring links omitted; list on page 4." A reader forgives an omission that is written down. An omission discovered during an incident, she does not.

# agora
## Exercises, from counting to proof
::: exercicio 1. Count without drawing
Four screens, numbered 1 to 4 from top to bottom, are linked to four services, also numbered. The links are 1-3, 1-4, 2-1, 3-3, 4-2. How many crossings are there? Which links take part in more than one?
:::

::: solucao
Read the arrivals in order of departure: 3, 4, 1, 3, 2. The pairs out of order are 3-1, 3-2, 4-1, 4-3, 4-2 and 3-2 (the second 3, from screen 3, with the 2). That is **6**. Link 1-4 is in three of them, 4-2 is in three, 1-3 and 2-1 in two each, and 3-3 in two. The appearances add up to $3+3+2+2+2 = 12$, twice 6, as they must: each crossing involves two links.
:::

::: exercicio 2. Apply the mean
Use the links of the previous exercise, keeping the screens fixed. Reorder the services by the mean and count again.
:::

::: solucao
Service 1: only screen 2, mean 2. Service 2: only screen 4, mean 4. Service 3: screens 1 and 3, mean 2. Service 4: only screen 1, mean 1. The order is 4, then 1 and 3 tied, then 2.

With 4, 1, 3, 2, the arrivals become: 1-3 goes to position 3; 1-4, to 1; 2-1, to 2; 3-3, to 3; 4-2, to 4. Read by departure and, within the same departure, by arrival: 1, 3, 2, 3, 4. One pair out of order, 3-2. **One crossing.** With the tie the other way, 4, 3, 1, 2, the arrivals are 1, 2, 3, 2, 4: also one.

Can it reach zero? No. Service 3 talks to screens 1 and 3, and screen 2 talks only to service 1. Above or below 3, the link from screen 2 cuts one of the two. A tie in the means is no guarantee of zero: the guarantee holds only when zero exists.
:::

::: exercicio 3. The limit answers
For each case, say whether you can promise a drawing without crossings, whether you can prove that none exists, or whether information is missing: (a) 12 systems, 20 integrations; (b) 6 channels and 6 services, 21 calls; (c) 20 services, 60 calls; (d) a menu tree with 200 screens.
:::

::: solucao
(a) The limit is $3 \times 12 - 6 = 30$. Twenty is below it, and that proves nothing: **information is missing**. (b) Two groups: $2 \times 12 - 4 = 20$. With 21, **none exists**; at least 1 is left. (c) $54 < 60$: **none exists**; at least 6 are left. (d) A tree has no closed loop, and **it can always be done**: draw each screen with its children below, in strips that do not mix.
:::

::: exercicio 4. What the gain buys
A team takes 15 seconds longer per lookup because of crossings on the map. There are 20 lookups a day, over 220 working days. One person would spend 6 hours redrawing it. Is it worth it? What does the sum hide?
:::

::: solucao
The delay adds up to $15 \times 20 \times 220 = 66{,}000$ seconds, or 18.3 hours a year. Six hours of work pay for themselves in about four months. The sum hides two things that pull in opposite directions. The map changes, and redrawing is not done only once. And the larger cost may not be time but the call to the wrong team, like Selma's, which the sum does not even mention. The 15 seconds are invented for the exercise. Measure your own.
:::

::: exercicio 5. Read the table against the abstract
A paper reports: "the effect was significant in novices ($n=16$, mean difference of 6 s, $t = 2.5$) and not significant in experts ($n=16$ other people, 4 s, $t = 1.6$); therefore layout matters for novices and not for experts". Assess the conclusion with sums.
:::

::: solucao
The standard error of each difference is the mean divided by $t$: $6/2.5 = 2.4$ s and $4/1.6 = 2.5$ s. The paper's claim compares the two groups, and the difference between them is 2 s. As they are different people, the errors combine as $\sqrt{2.4^2 + 2.5^2} \approx 3.5$ s. The ratio is $2/3.5 \approx 0.6$, very far from any usual limit. The data are compatible with an equal effect in both groups. The right sentence: "we saw a delay in novices; in experts the estimate goes in the same direction and is uncertain".
:::

::: exercicio 6. Prove it: repeating a box solves the challenge
Show that the nine links between three screens and three services fit without crossing if **one** service may appear twice. How many repetitions are needed for four screens and four services? Give a lower bound and a drawing that reaches it.
:::

::: solucao
Three and three: delete the link from Display to Fares. The remaining eight fit, as in the first pass. Now draw next to the Display, in a region it already touches, a second Fares box linked only to it. The new box has one link, and a loose end never forces a crossing.

Four and four: there are 16 links, and repeating boxes does not change that number. With $r$ repetitions there are $8 + r$ boxes in two groups, and the limit is $2(8+r) - 4 = 12 + 2r$. We need $12 + 2r \ge 16$, so $r \ge 2$. The argument gives only the lower bound. To claim that 2 is enough, a drawing has to be shown.

It exists. Call the screens A, B, C and D and the services w, x, y and z. Put C at the top, D at the bottom and the four services in a row between them. The 8 links of C and D fit without crossing and form regions, one of them between w and x and another between y and z. Split A into two copies, one for w and x, another for y and z, and do the same with B. In the region between w and x, the copy of A sits near C and that of B near D. In the region between y and z, likewise. That is 16 links, no crossing and two repeated boxes. The answer is exactly 2.
:::

::: exercicio 7. Prove it: in all with all, order does not matter
Prove that, in two columns with every screen linked to every service, any order of the boxes gives the same number of crossings, and work it out.
:::

::: solucao
Take two screens and two services. The four links between them form one pair that crosses and one that does not: the upper screen with the lower service cuts the lower screen with the upper service. That holds whatever the order, because it depends only on who is above. Each choice of two screens and two services contributes 1, and every crossing comes from exactly one choice. The total is $\binom{m}{2}\binom{n}{2}$, and order does not appear in it.

Consequence: faced with "all with all", the mean rule ties on everything and does not help. Change the **shape** of the drawing or group boxes.
:::

## A qualifying case: three maps for the health centre network
The health centre network of the fictional town of Vale do Sossego has 9 systems and 13 links. The map hangs in the duty room, on paper, and serves one main question: **if this system stops, who stops receiving?** Twelve people on duty tested three versions, each seeing all three in random order, with changed names. All the numbers are invented.

| Measure | Map A | Map B | Map C |
|---|---|---|---|
| Crossings in total | 0 | 3 | 7 |
| Crossings on the main path | 0 | 0 | 4 |
| Reading direction | loops round, partly from right to left | left to right | left to right |
| Position of the boxes | no meaning | by stage of care | by department |
| Tracing the failure: median time and errors | 21 s, 1 in 12 | 24 s, 1 in 12 | 41 s, 4 in 12 |
| "Where is Vaccines?": median time | 19 s | 9 s | 8 s |

The director wants C, because it follows the organisation chart and "everybody knows it". An analyst wants A, because it has zero crossings and was the fastest on the main question. The duty coordinator asks whether 21 and 24 seconds are really different. **Write a recommendation of up to one page.**

::: solucao
**Defensible answer 1: map B.** On the main question, B and A tie on errors, and 3 seconds between medians of 12 people do not support a choice. On location, B takes half the time of A. B's three crossings do not touch the main path. And position by stage teaches something at every lookup. It is the answer that uses the most data.

**Defensible answer 2: map A, with an index.** If the room uses the map only in incidents, the main question is everything. Slowness in finding a box can be repaired with an alphabetical list and coordinates in the margin. You have to say that this repair was not tested.

**Map C cannot be defended for this room.** Four errors in 12 on the question that matters. It serves in another document, for another question: "who answers for what?". Turning C down for the duty room and offering it to management is better than saying no to the director. The lesson [aula:doisdesenhos] deals with that.

**On the coordinator's doubt.** The times of each person are missing. With them, count how many were faster on A than on B. If it was 7 out of 12, that is compatible with chance. If it was 11, it is not.

**Marking criteria (10 points).** Ties the choice to the main question (2). Separates total crossings from those on the path (2). Does not treat 21 against 24 as a proven difference (2). Recognises what position tells in B and C (1). Says what was not measured: new people, a poor copy, reading without sight (1). Offers the director a way out (1). Defines how to know if the choice was wrong: for example, review after three incidents (1). Lose 3 points for choosing A **only** because it has zero crossings.
:::

## A research project that fits in one term
**Question.** In architecture diagrams, does a crossing on the path being looked up delay people more than the same number of crossings away from it?

**Why it is not known yet.** The studies we read use abstract networks, recipes, co-authorship or UML. We did not find, in this search, an experiment that moved the position of the crossings in context or container diagrams.

**Method.** Eight networks of 10 to 15 boxes, with names of fictional systems. Three versions of each: without crossings, with three crossings away from the path, with three on the path. The path occupies the same place in all three, as Huang did. The angle is the same in all. Each person sees every condition, in balanced order.

**Data.** Time and correctness per question, and the person's experience. Register before collecting which comparison decides: time with crossings on the path against off it.

**How many people.** To detect a medium effect, of 0.5 of a deviation, with an 80% chance and a 5% risk, the usual sum for repeated measures asks for about 34 people. Kobourov and colleagues had 16.

**Threats to validity.** The participants may all come from computing. Three crossings may be too few to make a difference. Invented figures do not carry the knowledge a team has of its own system, and it is that knowledge that makes up for poor drawings. A second phase with a team and its real map would answer that, with less control.

# lembrar
## What is proved, what was measured and what is advice
| Claim | Kind | Support |
|---|---|---|
| Aligning does not change the count in two columns | Proved | Two columns theorem |
| More than $3n-6$ links forces a crossing | Proved | Euler's relation |
| No known fast method guarantees the minimum | Proved, if P is different from NP | [@garey1983] |
| A crossing hinders more than a bend or asymmetry | Measured, on an abstract network | [@purchase1997] |
| People prefer fewer crossings | Measured, on UML | [@purchase2002] |
| It weighs when you follow a path, little when you look for a box | Measured, 16 people | [@huang2008] |
| A wide angle hinders less | Measured on the sheet, the opposite in 3D | [@huang2008b; @zhang2025] |
| It matters less in a large network | Uncertain | [@kobourov2014] |
| Tidy in this order: crossings, bends, symmetry | Working advice | Avoids redoing |

The last row is the lesson's sentence. It is in the table with the right label: a good habit, supported by an argument about effort and by a result from 1997, and not a law.

## Open questions and how to investigate each
::: aberto Is the cross drawing really the best?
**Question.** Does Zarankiewicz's formula hold for every number of screens and services? **State.** Proved when the smaller side has up to 6 nodes, open in general [@clancy2020, p. 9-10]. **How to investigate.** Exhaustive computer search in the smallest open cases, with independent checking. **What would change.** A single drawing with fewer crossings would bring the conjecture down. **Threat.** The history of the problem: the first proof went years with an error in it.
:::

::: aberto Can we get close to the optimum?
**Question.** Is there a fast method that guarantees a number of crossings within a fixed factor of the minimum? **State.** The distance between the best method and the best negative result is large [@chuzhoy2022, p. 1]. **What would change in practice.** Little for diagrams of 15 boxes. A lot for circuits and maps of thousands of nodes.
:::

::: aberto What is "large" for a person?
**Question.** From what size is it worth more to show less than to draw better? **State.** A survey of 152 studies with people found that 28 do not even report the number of nodes, and only 87 report the number of links [@yoghourdjian2018, p. 6-7]. The ranges that exist come from different tasks and audiences. **How to investigate.** The same people, the same questions, growing sizes, with the point at which they give up measured and not assumed. **Threat.** Size, links and crossings grow together, and the experiment has to be designed to separate them.
:::

## What would make this lesson change its advice
Three results. A study with architecture diagrams in which reading direction weighed more than crossings: the advice would start with the direction of flow. The clue already exists, because UML students put direction ahead of bends [@purchase2002, p. 274]. But a pilot experiment with 44 people and process models found that they adapt well to uncommon directions [@figl2015, p. 1], which pulls the other way.

A study in which experienced people, on their own system, gained nothing from the tidying: the care would go to the documents for newcomers. And a repetition of the 1997 experiment with hundreds of people in which bends tied with crossings: the order of importance would fall, and the order of work would stay.

## For Monday
- **Before moving boxes, subtract.** Links minus $3n - 6$. Is it positive? Split the figure.
- **Write two numbers in the review:** crossings in total and on the main path. Discuss the second.
- **Sort by the mean of whoever talks to each box.** It takes a minute per column.
- **Ask what the position was saying** before taking a box out of its place.
- **Ask the last person who joined to do the test.** People who know the system do not see the defect.
- **Publish the list of links** beside the figure.

And when should you apply none of this? In the whiteboard sketch that will be wiped in ten minutes. In the drawing that only you will read. And in the figure whose message **is** the tangle: to convince someone that there are too many integrations, the knot is the evidence.
