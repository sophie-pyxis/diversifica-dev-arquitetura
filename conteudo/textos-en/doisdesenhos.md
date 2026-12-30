# ideia
## They are two drawings and a table that ties them together
The first pass said "one model, two vocabularies". Notice what Aline did between one meeting and the other. She did not simplify the technical drawing by eye. She wrote, beside each piece, the name the business uses, and let the arrows follow the names. The second drawing came out of the **table**.

That table is the subject of the lesson. It is a rule that takes each of the team's pieces to one of the board's boxes. With it written down, you can ask things that a loose drawing does not answer: what does this box gather? Where does this arrow come from? What disappeared, and who decided it?

::: definicao Faithful drawing, in this lesson
A summary drawing is **faithful** to the detailed one when there is a table that takes each piece to a box, each arrow between boxes has at least one arrow between pieces behind it, and no arrow between pieces in different boxes was left out without appearing or without a notice that it was omitted.
:::

The definition has two halves. The first prevents inventing. The second prevents hiding. Most checks look only at the first: "is everything here true?". The second question is the one that protects those who decide: "what is true and is not here?".

## Three operations, and each has its own risk
Anyone going from the team's drawing to the board's does three things, almost always at the same time.

**Merging.** Two pieces become one box. The risk is suggesting paths that do not exist, and the part with the sum shows how that happens.

**Omitting.** A piece or an arrow is left out. The risk is that the omitted fact is the one that would change the decision. The test for that is in [aula:visoes].

**Renaming.** "gps-worker" becomes "Track the lorry". The risk is that the name promises more than the piece does. "Track" suggests real time; the program may read the position every fifteen minutes.

Research on large networks treats the first two as a field of its own, graph summarisation. Yike Liu and colleagues, from the University of Michigan, gathered the methods and listed what they are for: storing less, querying faster and letting a person **see** the network without the tangle of lines [@liu2018, p. 1-2]. The board's drawing is a graph summary made by hand, with one difference: the criterion for merging comes from what the person decides, and not from the shape of the network.

## Three trades that already lived by this
**People who make maps.** A metro map straightens lines and changes distances. It keeps the order of the stations and the interchanges. What it keeps and what it distorts is a design choice, with measured consequences, which appear in the part on what goes wrong.

**People who verify programs.** A system with too many states is swapped for a smaller model, which merges similar states. Cong Tian and Zhenhua Duan sum up the contract. The smaller model preserves every behaviour of the original and **can add behaviours that did not exist**. If a failure appears in the smaller model, you have to check whether it is real. When it is not, it is called spurious, and the model gets more detail at that point [@tian2011, p. 2].

**People who model business processes.** Companies keep hundreds of detailed models, and different people ask for shortened versions of them. Henrik Leopold and colleagues note that the summarising techniques left one task to the person: giving a **name** to what had been merged. That task cannot be skipped, because a good part of the meaning of a model is in its names [@leopold2014, p. 2].

The three trades arrived at the same trio: merge by a rule, know what falsehood the merging creates and take care of the name.

## The same drawing, or one for each?
Two are not always needed. A capability map can be read by architects and by management, each group seeing something in it. That alternative, with the study that described it, is in [aula:catalogos]. It works when both groups look at the same scale.

The theory behind the two ways out is that of boundary objects, from the first pass. Milagros Miceli and colleagues used it to study documents that travel between companies, and drew from it a warning that is usually missing from the handbook versions. Designing such an object **is not a neutral act**. It is born within power relations, which favour some readings [@miceli2022, p. 26]. Whoever chooses the names of Serra Clara's three boxes is deciding what the board will be able to talk about.

## Is the context diagram not already the board's drawing?
People who use C4 have a ready answer: show the highest level. The official guide recommends the context diagram to every team, says that its audience is everybody and describes it as the sort of drawing that can be shown to non-technical people [@c4publicos]. It is a good start, and often it is enough.

Notice what it shows: **people and systems**. At Serra Clara, those would be the producer, the driver, the cooperative's system and the bank. The tracking and the payment sit inside the same box. The chair's question, "if the tracking fails, is the payment late?", has nowhere to be answered. Aline's drawing is neither above the context nor below it. It cuts the same system by **capability**, a criterion that C4 leaves to you.

Going up a level and changing vocabulary are different movements. Going up merges pieces by construction: containers form a system. Changing merges by motive: pieces serve the same thing that the business does. Philippe Kruchten already observed, in 1995, that each audience enters through the view that interests it: project managers through the development view; users and customers through the logical one [@kruchten1995, p. 14]. The person does not want the same drawing seen from further away. They want another cut.

## What belongs to the neighbouring lessons
Choosing which views a design needs belongs to the previous lesson, [aula:visoesconjunto]. Translating technical **text** without losing the fact, to [aula:doisleitores]. Finding out what each audience does with the information, to [aula:audiencia]. The figure with a single conclusion, to [aula:umponto], and shape, colour and symbols, to [aula:notacao]. Here the subject is the bridge between two drawings of the same model.

# imagine
## The concert is right about the common source and hides who writes the programme
**Where it is right.** The score and the programme come from the same work. The programme is not a badly made score: it has the time of the interval, which no score has. The board's drawing also needs things that the team's does not bring, such as deadlines and money.

**Where it misleads.** At the concert, the music plays and contradicts the wrong programme on the spot. In a system, the board can look at the outdated drawing for a year without anything sounding different.

**What it hides.** Somebody summed up forty minutes of music in one line, "Symphony in four movements". A person who does not know the work does not know what that line left untold. The one who receives the summary does not see the cut. Only the one who cuts can give notice.

# preveja
## We predict that, if the drawing pleased, the board understood
The ten o'clock meeting went well. Everybody looked, commented and agreed. The natural guess is that they understood.

Sebastian Kernbach, Martin Eppler and Sabrina Bresciani tested a similar situation with 76 managers. All of them watched the presentation of the same strategy, for the financial services of a car manufacturer. The text was identical. The visual support changed: a bulleted list, a drawn metaphor or a diagram over time. Those who saw a picture paid more attention, **agreed more**, remembered better and rated the presenter better. In the **understanding** of the strategy, there was no significant difference [@kernbach2014].

Read the last two sentences together. The picture increased agreement without increasing understanding. For somebody who wants a project approved, that is excellent news. For somebody who needs a decision well made, it is a warning: the "yes" after a beautiful drawing is worth less than it seems. Only the abstract was read, and each person saw one format only. The remedy does not depend on the details: after the drawing, ask for an action instead of an opinion. "If the tracking fails on the 5th, what do you do?"

## We predict that hiding detail always helps
Merging pieces into boxes seems to help any reader. Oktay Turetken and colleagues went to check with two real, large processes, shown in three forms to 60 professionals from one organisation and to 140 students. One version had everything laid open on one sheet. Another had everything open with groups marked. The third hid parts in sub-processes, seen separately. The best for understanding was the **open** one, with or without groups. Hiding things on another sheet got in the way [@turetken2019].

The result seems to bring the lesson down, and in fact it sharpens it. The questions in the experiment asked people to follow the process, and the answer was spread over the sheets. A 2025 review on reading models describes the mechanism as two opposing forces: merging **relieves** the mind, and having to go back and forth between sheets **tires** it [@moller2025]. Which one wins depends on the question. If it fits entirely in the upper drawing, the summary wins. If it forces you to go down, the summary becomes one more step.

Hence a design rule: the board's drawing has to answer the board's questions **on its own**. If the chair has to open the annex to decide, the cut was made in the wrong place. And, for the team, a single sheet, with the bands marked as in the first pass, is usually better than boxes that open up.

## We predict that a doubt in the drawing will turn into a question
"If they do not understand, they will ask." In the study with ambiguities planted in process drawings, already mentioned in the previous lesson, 44 people made 528 readings. The ambiguity was identified in 342, about two thirds [@abbad2025]. The paper uses this figure to separate the data, and not as a main result. In the rest, the person did the task without saying that there were two meanings.

The same work separates four sources of double meaning, and all four live in drawings for boards.

- **In the layout.** Two arrows meet, and there is no telling which goes where.
- **In the meaning.** Is "Pay producer" calculating or transferring?
- **In the notation.** Is a two-headed arrow an exchange of data or a dependency on both sides?
- **In the word.** The paper gives an example in English, *schedule review*, which can be scheduling a review or reviewing a schedule. "Route control" has the same defect.

People who find the ambiguity spend effort on resolving it. People who do not find it leave with one of the two meanings, certain that it was the only one. A chair who understood "Pay" as transfer will ask nothing.

## We predict that people from the field read better
The team knows the technical drawing, and so we trust its reading. Karl-David Boutin and colleagues compared 15 business analysts with 15 people without experience in the search for errors in 75 process models. There were few significant differences. Specialists recognised error-free models better and also **saw more defects that did not exist** [@boutin2022].

These are thirty people, in a laboratory task. The modest lesson is that experience changes the kind of mistake, and does not remove it. Caio distrusted the board's drawing because he did not find the routes database. The "defect" he saw was a correct merging. The table open on the desk settled in one minute what his experience did not.

## We predict that people who know the system are not led by the map
The last bet is the riskiest: "the board knows the operation, so the drawing changes nothing". The best test we found comes from the Washington metro. John Xu showed different maps of the same network to frequent passengers and to residents who used the metro less. Those who travelled all the time **also** changed route according to the drawing, and reacted more than the others to some subtle changes [@xu2017]. The numbers are in the part on what goes wrong. Knowing the territory does not protect you from the map. Sometimes it is because they know the old map that people feel the change.

# rodar
## Swapping names means dividing the pieces into groups
The swap that Aline made by hand has an exact form. Call $V$ the set of pieces and $E$ the set of arrows between them. The table of names is a function $q$ that takes each piece to its capability. The board's drawing has one box for each capability and these arrows:

$$ E_q = \{\, (q(u), q(v)) : (u,v) \in E,\ q(u) \neq q(v) \,\} $$

In words: an arrow between pieces becomes an arrow between boxes when it changes box, and disappears when it stays inside the same one. That was the sum in the first pass: four arrows, two internal, two that cross.

The formula already answers a common doubt. "How many arrows does the board see?" At most the number of arrows that cross, and sometimes fewer: if five pieces in Track send something to Pay, the five become **one** arrow. It can hide a fragile link beside four firm ones. When that matters, write on the arrow: "5 links, 1 by hand".

## What the summary never loses
The chair is going to use the drawing to follow consequences: "if this stops, what else stops?". The first question is whether the summary can **hide** a consequence. If the table was applied without omitting anything, it cannot.

Say that $u$ reaches $v$ when there is a path of arrows from $u$ to $v$.

::: teorema Every consequence below appears above
If piece $u$ reaches piece $v$, then box $q(u)$ reaches box $q(v)$ in the board's drawing, or the two are the same box.
:::

::: demonstracao
Take a path $u = p_0, p_1, \dots, p_k = v$. At each step, either $q(p_i) = q(p_{i+1})$, and the box does not change, or $(q(p_i), q(p_{i+1}))$ is in $E_q$, by the definition. Going through the steps and skipping those that do not change box gives a path of arrows from $q(u)$ to $q(v)$. If every step stays in the same box, $q(u) = q(v)$.
:::

It is a strong guarantee. A drawing taken from the table, with no cuts, can be used to say "this is **not** affected". If there is no path between the boxes, there is none between the pieces. The same is not true of a drawing in which somebody deleted an arrow to "make it cleaner". A single omission without notice ends the guarantee.

## What the summary sometimes invents
The way back does not hold. The upper drawing can show a consequence that does not exist below. Suppose that Serra Clara has changed. The routes service stopped publishing to the queue and now sends the planned route to a screen with a map. The program that reads the GPS also draws on that screen, and goes on adding up the litres for the payment.

```svg alt="Above, three boxes in a line: Plan, Track and Pay. Below, inside Track, the screen receives the routes and the worker sends litres to Pay, with no link from the screen to the worker" legenda="Follow the path above: Plan reaches Pay. Now follow below, in red: the route enters the screen and stops there. Another piece feeds the payment."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The board sees a path</text><rect x="12" y="42" width="100" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Plan</text><rect x="146" y="42" width="112" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="202.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Track</text><rect x="292" y="42" width="96" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="340.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pay</text><path d="M112 63H136" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M146 63l-11 -6v12z" fill="#facc15"/><path d="M258 63H282" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M292 63l-11 -6v12z" fill="#facc15"/><text x="200" y="122" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">In the pieces, it does not exist</text><rect x="12" y="138" width="100" height="176" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><rect x="146" y="138" width="112" height="176" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><rect x="292" y="138" width="96" height="176" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="62.0" y="158" font-size="15" text-anchor="middle" fill="#a9b7c6">Plan</text><text x="202.0" y="158" font-size="15" text-anchor="middle" fill="#a9b7c6">Track</text><text x="340.0" y="158" font-size="15" text-anchor="middle" fill="#a9b7c6">Pay</text><rect x="18" y="172" width="88" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="62" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">routes-api</text><rect x="152" y="172" width="100" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="202" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">map-screen</text><rect x="152" y="264" width="100" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="202" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">gps-worker</text><rect x="298" y="264" width="84" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="340" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">milk-bi</text><path d="M106 191H141" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M152 191l-11 -6v12z" fill="#fb8b8b"/><path d="M252 283H287" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M298 283l-11 -6v12z" fill="#34d399"/><path d="M202 264V221" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M202 210l-6 11h12z" fill="#34d399"/><text x="340" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b">stops here</text><path d="M298 191H264" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 4"/></svg>
```

The chair looks at the three boxes and concludes: "if the planning goes down, the payment is late". Each arrow is true. The conclusion is false. The route reaches the screen and dies there. The program below builds the two drawings and compares the answers.

```python rodar
capability = {
    "routes-api": "Plan",
    "routes-db": "Plan",
    "gps-queue": "Track",
    "gps-worker": "Track",
    "map-screen": "Track",
    "milk-bi": "Pay",
}
arrows = [
    ("routes-api", "routes-db"),
    ("routes-api", "map-screen"),
    ("gps-queue", "gps-worker"),
    ("gps-worker", "map-screen"),
    ("gps-worker", "milk-bi"),
]


def reaches(start, arrows):
    seen, queue = set(start), list(start)
    while queue:
        current = queue.pop()
        for source, target in arrows:
            if source == current and target not in seen:
                seen.add(target)
                queue.append(target)
    return seen


def merge(arrows):
    pairs = {(capability[a], capability[b]) for a, b in arrows}
    return sorted((a, b) for a, b in pairs if a != b)


def opaque_box(arrows):
    crossing = [(a, b) for a, b in arrows if capability[a] != capability[b]]
    inside = [(a, b) for a, b in arrows if capability[a] == capability[b]]
    return [
        (capability[e], e, s)
        for e in sorted({b for _, b in crossing})
        for s in sorted({a for a, _ in crossing})
        if capability[e] == capability[s] and s not in reaches([e], inside)
    ]


print("arrows the board sees:", merge(arrows))
pieces = [p for p, c in capability.items() if c == "Plan"]
print("in their drawing, Plan reaches Pay:", "Pay" in reaches(["Plan"], merge(arrows)))
print("in the pieces, Plan reaches Pay:", "milk-bi" in reaches(pieces, arrows))
for box, enters, leaves in opaque_box(arrows):
    print(f"look inside {box}:")
    print(f"  {enters} does not lead to {leaves}")
```

The first three lines show the divergence. The last two say where it is born: inside Track, the piece through which the information enters does not lead to the piece through which it leaves. The box looks like a corridor, and it is made of two rooms with no door between them.

The technical name for that path, in program verification, is spurious. It has a cost in companies. A board that sees the false path asks for redundancy in the planning "because it holds up the payment", and the money goes to the wrong place.

## When you can trust the path above
There is a condition, simple to check, that removes the false paths. Call the **entry** of a box a piece that receives an arrow from outside, and its **exit** a piece that sends an arrow outside.

::: teorema Boxes that let things through create no false path
Suppose that, inside each box, every entry reaches every exit using only internal arrows. If box $A$ reaches box $C$ in the board's drawing, then some piece in $A$ reaches some piece in $C$.
:::

::: demonstracao
Let $A = B_0, B_1, \dots, B_k = C$ be a path of boxes. Each arrow from $B_i$ to $B_{i+1}$ has behind it an arrow between pieces, from $x_i$ in $B_i$ to $y_{i+1}$ in $B_{i+1}$. For $1 \le i \le k-1$, $y_i$ is an entry of $B_i$ and $x_i$ is an exit. By hypothesis, $y_i$ reaches $x_i$ inside the box. Joining them up, $x_0$ reaches $y_1$, which reaches $x_1$, which reaches $y_2$, and so on up to $y_k$. So $x_0$, in $A$, reaches $y_k$, in $C$.
:::

The condition becomes a question for each box in the middle: **"does what comes in here influence everything that goes out?"**. Only the boxes in the middle matter; those at the ends do not need to let anything through. If the answer is no, there are three honest ways out.

1. **Split the box.** "Show route on map" and "Measure pickup" become two. It is what program verification calls refining.
2. **Write on the arrow.** "Plan sends the route *for viewing*."
3. **Say it aloud**, when the meeting is not going to use that path.

The condition is sufficient, and not necessary: a drawing can have a closed box and no false path, because another route links the same ends. The program points to where to look. The decision is yours.

::: limite What "reaches" does not tell
The theorem speaks of there being a path. It does not speak of time, of quantity or of there being an alternative. If the queue holds two days of messages, the payment is reached and goes on working for two days. The question "how long can it hold?", which the first pass left with the team, stays with the team.
:::

## The same failure, told on both sheets
Go back to the original drawing of the first pass, with five pieces and four arrows, and apply the tools. Track is the only box in the middle. Its entry is the queue, and its exit is the worker. The queue delivers to the worker, so the box lets things through. The path from Plan to Pay is true.

| If this stops | The team says | The board reads | Do the two agree? |
|---|---|---|---|
| gps-queue | gps-worker and milk-bi get no new data | Track and Pay are affected | Yes |
| routes-db | Nobody receives from it. Only it stops | Plan was affected, and perhaps everything | Not entirely |
| milk-bi | Only it stops | Pay stops | Yes |

The second row teaches the limit that remains even in a drawing with no false path. The board can only say "Plan stopped". The routes database is a part of Plan, and stopping a part is not stopping the whole. The theorem speaks of **some** piece in $A$, and not of any piece. At the time of the incident, the sentence for the board has to say which part: "we cannot save new routes; today's have already gone out".

## Is it worth the work of keeping two?
Aline looks after both drawings alone. A back-of-an-envelope sum shows when the second one pays for itself.

Let $n$ be the number of people in the room, $e$ the minutes spent explaining acronyms at each meeting and $k$ the number of meetings a year. The technical drawing for everybody consumes $n \cdot e \cdot k$ minutes. Keeping the table and the second sheet consumes $m$ minutes a year. The second drawing pays off when

$$ n \cdot e \cdot k > m $$

With 8 people, 5 minutes and 12 meetings, that is 480 minutes, or 8 hours. If the table asks for 20 minutes a month, that is 4 hours a year. The second drawing wins. With 3 people and 2 meetings, it is 30 minutes, and it is not worth it.

The numbers are invented, and the sum leaves out the most expensive part. Five out of fifteen minutes are a third of the meeting. What is lost there is not time in the room: it is the question that nobody got round to asking.

## And if there is a third drawing in the middle?
Serra Clara has grown, and now there is an operations management team, which wants seven boxes. The board still has three. Is it better to take the board's drawing from the managers' one, or to go back to the pieces?

If each passage is a table **with no omissions**, it comes to the same.

::: teorema Summarising in two steps is summarising in one
Let $q_1$ be the table that takes pieces to the managers' boxes and $q_2$ the one that takes the managers' boxes to the board's. The arrows obtained in two steps are the same as those obtained in one with $q(v) = q_2(q_1(v))$.
:::

::: demonstracao
An arrow $(X, Y)$, with $X \ne Y$, exists in the two-step drawing when there is an arrow between managers' boxes $(M, N)$ with $q_2(M) = X$ and $q_2(N) = Y$. That arrow exists when there is an arrow between pieces $(u, v)$ with $q_1(u) = M$, $q_1(v) = N$ and $M \ne N$. Then $q(u) = X$ and $q(v) = Y$, and $(X, Y)$ is in the drawing made in one step.

In the other direction, if $(u, v)$ is an arrow between pieces with $q(u) = X \ne Y = q(v)$, then $q_1(u) \ne q_1(v)$, because equal boxes at the managers' level would lead to the same box at the board's. So the arrow appears in the middle drawing and then in the upper one.
:::

With omissions, the equality ends. Whoever made the middle drawing cut a weak arrow for lack of space. Whoever makes the upper one has no way of knowing that it existed. **Each step cuts on top of the previous cut**, and none of them sees the total. That is why the board's sheet comes from the table and the pieces, and not from the managers' slide. If there is only the slide, ask for the list of what it omitted.

## Which of the two failures would a decision-maker prefer?
A drawing with no cuts errs on one side only: it can alarm for nothing, and it never reassures for nothing. A drawing with silent cuts errs on both.

The two errors cost different things. The false alarm costs a conversation: somebody asks, Caio answers "no, that stops at the screen", and that is that. The false calm shows itself on the day of the failure. So this lesson's order of preference is: first **do not omit without notice**, then remove the false paths. Many people do the opposite, and clean the drawing until it looks clear.

An example with invented numbers shows the size of the difference. A drawing with a false path provokes two half-hour conversations a year. Cost: one hour. A drawing with an arrow cut without notice leads the board to approve a planned stoppage in the planning "because it does not affect the rest". If the chance of that happening in a year is 5%, and the damage is 200 hours of work to recount litres, the expected loss is 10 hours. The error that annoys the meeting costs ten times less than the one nobody notices. With your own numbers, the ratio changes. Do the sum again before deciding what to cut.

# linhas
## The table of names needs two more columns
The sheet in the first pass had piece and business name. To last a year, the table needs more.

| Piece | Business name | What the name promises and the piece does not do | Who confirmed it, and when |
|---|---|---|---|
| routes-api, routes-db | Plan the pickup | Nothing to declare | Benedito, 3 March |
| gps-queue, gps-worker | Track the lorry | The position lags by up to 15 minutes | Benedito, 3 March |
| milk-bi | Pay the producer | Only calculates. The payment goes out from the bank | Finance, 5 March |

The third column is the one that works hardest. Look at the last row. The name "Pay the producer" was in the first pass, and the chair understood it in the natural way: this box pays. The piece adds up litres and calculates an amount. If the bank fails, the box is green and nobody has been paid. The data are fictional, and the slip is common: **the name describes the purpose, and the piece does part of it**.

The fourth column settles disputes. "Who said this is called that?" has an answer, and the date shows when the agreement has aged.

## Collecting the names, in a fifteen-minute conversation
The names already exist on the lips of the people who do the work. This conversation serves to hear them without suggesting.

1. **"Tell me about the day of a litre of milk, from the farm to the money."** A story brings verbs. Note down the verbs.
2. **"Where does it usually go wrong?"** Each answer is usually a box. People give names to what breaks.
3. **"And whom do you call when it goes wrong?"** If two failures lead to the same person, perhaps they are a single box.
4. **Read the names back, without showing any piece.** "Plan the pickup, track the lorry, pay the producer. Is anything missing?"
5. **Only then tie each piece to a name**, with somebody from the team. Those that find no place are the best result of the conversation: either they are internal detail, or they do something that the business does not know exists.

The order matters. Whoever starts with the pieces asks "what is the gps-worker to you?" and gets a polite and useless answer.

## Where to find the name of the box
Naming a group of pieces looks like a finishing touch. Leopold and colleagues examined how people name process models in three company collections, with more than a thousand models in all. They found different strategies, with frequencies that change a lot from one collection to another [@leopold2014, p. 6-7 and 19]. Adapted to architecture boxes, by this lesson, they look like this:

| Where the name comes from | At Serra Clara | When it serves | Where it misleads |
|---|---|---|---|
| From the object that all of them handle | "Lorry" | The pieces do many things with the same object | Does not say what is done with it |
| From the main activity | "Track the lorry" | One piece dominates the others | Hides what the smaller ones do |
| From the result | "Position known" | The end matters, and not the way there | Looks like a guarantee |
| From outside the pieces | "Producer confidence" | The group makes sense only through its motive | Nobody can say whether it is working |

The last row is the favourite of presentations and the riskiest. In the study, names taken from the general meaning, and not from a dominant object or activity, were between 10% and 38%, depending on the collection [@leopold2014, p. 19]. An example from the same work shows why a program does not solve this. At an insurance company, one of the models did not contain the word "claim" anywhere. A person from the house would put it in the name, because they know the context [@leopold2014, p. 25]. Whoever uses the name at work is the source.

Three quick tests, proposed here, before accepting a name:

1. **"Can this stop?"** "Track the lorry" can. "Confidence" does not stop on a Tuesday at ten.
2. **"Who rings when it stops?"** If the answer is a person from the business, the name is theirs.
3. **"Would you say this word to a producer?"** Benedito would say "knowing where the lorry is".

## Words that exist in both rooms and mean different things
An unknown acronym provokes a question. The greater danger is in the word that **everybody** knows. The meanings below are the lesson's examples; check those in your own company.

| Word | In the team's room | In the board's room |
|---|---|---|
| Ready | The code was accepted | The producer already uses it |
| Real time | Within a few seconds | Now, without exception |
| Available | The program responds | The service solves my problem |
| Risk | A chance and a size | A bad thing that is going to happen |
| Client | The program that calls another | The one who pays |

None of these words ever goes alone into a box or an arrow. "Ready" becomes "in use since March". "Real time" becomes "a lag of up to 15 minutes". When in doubt, swap the word for a number or a date, which have the same meaning in both rooms.

## What the board's drawing has and the team's does not
So far, the upper drawing looks like the lower one with fewer things. If it is only that, it does not earn the meeting. The chair is going to decide about money, deadlines and risk, and none of the three is in the pieces.

Three additions fit without cluttering:

- **A mark of state** on each box: working, changing, at risk. With a word, and not only with colour.
- **One number per box**, the one the decision asks for: cost per month, days of delay or producers affected. Only one.
- **The question of the meeting**, written at the top: "Replace the tracking before the harvest or after?".

There is evidence that a vocabulary of its own for strategy yields more than a borrowed one. Rene Noel and colleagues compared, with 28 undergraduate students in Chile, a language made to describe business strategy and another, for general use, for goals. The models made with the first came out more accurate and more **complete**. Time and satisfaction were similar [@noel2023]. The study measures those who draw, and not those who read. It serves here as a hint: when "goal" and "owner" are pushed into boxes that were born for something else, parts of the subject are left out.

The sign that the additions have gone too far is the key. If the board's drawing needs one, something came in that belonged to the team.

## The check there and back
"Nothing there is untrue", said Caio, after comparing arrow by arrow. What he did has a method, with a name and industrial use. Gail Murphy, David Notkin and Kevin Sullivan proposed it to compare the drawing the team **thinks** it has with what the code does. The person draws the boxes, writes the table that ties parts of the code to them, and the program sorts each arrow into three groups. Jens Knodel describes the technique and tells of a weighty use: a Microsoft engineer drew the Excel spreadsheet as 15 boxes and 19 links in one day, and spent about four weeks refining it [@knodel2010, p. 66-67].

| Result | Means | At Serra Clara |
|---|---|---|
| Agreement | The arrow is above and below | Track informs Pay |
| Absence | It is above and there is nothing below | "Pay notifies the producer": agreed, never built |
| Divergence | It is below and nobody drew it above | gps-worker reads routes-db directly |

Absence embarrasses you in the meeting. Divergence is more serious, because nobody asks about an arrow they do not see. In the spreadsheet's case, the first comparison with the code showed 83 divergences, according to the thesis by João Arthur Brunet Monteiro [@monteiro2014, p. 27].

Aline does not need a program for five pieces. She needs two questions, the day before, with Caio at her side: "which arrow here can you not show me in the system?" and "which link in the system is in none of my arrows?".

## A one-minute rehearsal, with a test that does not let you lie
At half past eight, Aline showed the sheet to Benedito for one minute. That minute saved the meeting. It can be done in a way that finds more problems.

Show the drawing and **do not explain**. Ask for three things, in this order.

1. **"Read the arrows aloud, as sentences."** If the sentence comes out crooked, the verb is wrong. "Plan *GPS* Track" is not a sentence.
2. **"If this box stops, what else stops?"** Point to the one in the middle. The answer shows which paths the person sees. Compare it with the real system: this is where the false path appears, before the room is full.
3. **"What do you think this drawing does not tell?"** People who work on the subject almost always know. Benedito would say: "it does not say that the lorry sometimes loses the signal up in the hills".

Note down the exact words of the third answer. They become the footer.

The rehearsal has to be with somebody from the audience, and not with a colleague from the team. A colleague fills in what is missing without noticing.

## How often to redo it
The chair asked for one version a month. The system changes every week. The two things fit together better than it seems, because most weekly changes happen **inside** the boxes.

The table says when the upper drawing needs to change. There are only three cases: an arrow that crosses boxes appeared or disappeared; a new piece has no name; a name now promises what the piece does not do. Apart from that, the board's sheet is still true, and sending it again with a new date is a complete answer. A monthly version identical to the last one also informs: nothing you need to know has changed.

When the sheet changes, change **only** what changed. The boxes stay in the same place, in the same order, with the same colour. Somebody who has seen the drawing three times compares it with memory, and reads any shift as news. In the Washington experiment, it was precisely the frequent passengers who reacted to a straightened line [@xu2017]. Moving the Pay box to the other side because "it looked more balanced" makes the chair look for what happened to the payment. And, when something did change, a sentence at the top says what.

The same applies between the two sheets. If Plan is on the left for the board, the Plan band is on the left, or at the top, for the team. Anyone who is in both meetings, like Aline, can point from one to the other without searching.

## When one piece serves two boxes
The first pass warned that the model with one name per piece has a limit. The case arrives early. The routes-db keeps the routes and, since last month, the producers' contracts too. Does it belong to Plan or to Pay?

There are four possible answers, from the cheapest to the most expensive:

1. **Choose the main one and note down the other.** It serves while the second is small. The drawing lies a little, in writing.
2. **Show the piece as a box of its own**, with a business name: "Register of producers and routes". The board now sees that two capabilities depend on the same thing. It is almost always the best.
3. **Draw the piece in both**, with the same mark. It works with one piece and turns into confusion with three.
4. **Separate the piece.** The difficulty in the drawing gave away a mixture in the system.

Do not choose the fourth because of the drawing. Choose it if the two capabilities change at different rhythms or stop together without need. The drawing is the symptom.

## The two sheets, ready
**For the board, at the top:** "Replace the tracking of the lorries before or after the harvest?"

| Box | State | The number that matters | If it stops |
|---|---|---|---|
| Plan the pickup | Working | 300 farms a day | Tomorrow's route is made by hand |
| Track the lorry | At risk | 2 stoppages in the last month | The payment sum is late |
| Pay the producer | Working | The 10th of each month | Producer goes unpaid |

**Footer:** "Taken from the technical drawing of 3 March. It does not show: the position lags by up to 15 minutes; the payment itself goes out from the bank. Details with Caio."

**For the team:** the drawing with the five pieces in bands, with the name of the capability on each band, as in the first pass. In the footer: "The board saw three boxes and two arrows. Its decision was to replace after the harvest".

The last sentence closes the circuit, and almost everybody forgets it. The team needs to know what was shown and what was decided on that basis. If somebody notices that the decision leaned on a false path, this is the moment to say so.

## How to say ten lines in one minute
The drawing does not present itself. The opening below follows the order that the lesson defends: decision, path, risk, what is not there.

"Today's decision is whether to replace the tracking of the lorries before or after the harvest. Here are the three parts of the work: planning the pickup, tracking the lorry and paying the producer. The payment depends on the tracking: it is this arrow. The tracking stopped twice in the last month. If we replace it now, we run the risk of a stoppage during the harvest. If we wait, we stay with this one. This drawing does not show that the position lags by up to fifteen minutes, nor that the money goes out through the bank. Caio has the complete drawing here beside me. What do you need to know in order to decide?"

It is a little over a hundred words. The last sentence is an open question, and it is worth more than "any questions?", which usually gets silence.

# quebre
## The map that changes the journey of people who know the way
The map of the London Underground taught the world to draw networks. Straight lines, fixed angles, stations evenly spaced. It keeps the order of the stops and gives up distances. It is a drawing for the public taken from a technical model, and somebody measured what happens to those who use it.

A 2020 review on transport maps tells of Zhan Guo's study of real journeys in London. The distance **on the map** predicted the chosen route better than the distance in the city. On one of the journeys, 40% of people took the less efficient way, which in the drawing looked as good as the other [@wu2020]. Nobody lied to them. The drawing said "they are similar", and they were not.

The Washington experiment, announced in the part on predictions, lets us see the effect of each line. There are two river crossings. One was always packed. The other had room. Xu showed frequent passengers three versions of the same network and asked for the route.

```svg alt="Bars: on the map with true distances, 64 per cent choose the yellow line; on the official map, 72; on the map with the line straightened, 84" legenda="Percentage of trips on the line with free space, among frequent passengers. The network is the same in the three bars. Only the line drawn changed."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Trips on the line with room, %</text><text x="20" y="58" font-size="15" text-anchor="start" fill="#94a3b8">true distances</text><rect x="20" y="66" width="237" height="24" rx="4" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="278.8" y="84" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">64</text><text x="20" y="120" font-size="15" text-anchor="start" fill="#6aaeff">official map</text><rect x="20" y="128" width="266" height="24" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="308.40000000000003" y="146" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">72</text><text x="20" y="182" font-size="15" text-anchor="start" fill="#34d399">line straightened</text><rect x="20" y="190" width="311" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="352.8" y="208" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">84</text></svg>
```

On the map with the true distances, 63.8% of the trips used the line with room. On the official one, 72.4%. In a version in which that line lost a bend, it rose another 11.2 points [@xu2017]. No train changed.

Afterwards, the author interviewed 26 people in the stations. About two thirds, 65%, believed that the map pictured the city as it is [@xu2017]. This is the figure that matters most here. **People who receive a summary do not know that it is a summary**, unless somebody says so.

::: limite What to carry over
The Washington experiment was done on a screen, with hypothetical choices and volunteers; the London one used journeys actually made. Passengers choose a route in seconds, and a board discusses. What crosses over is the mechanism: people read the **shape** of the drawing as information. Two boxes close together look connected. A large box looks important. A short line looks fast.
:::

For Serra Clara, this becomes a two-minute check. Does the size of the boxes mean something? And the distance? If they do not, leave them equal, or somebody will read what you did not write.

## The map they liked most was not the one that worked best
Rony Arteaga Velasquez, at the University of Brasília, drew three schematic maps of the bus lines of the city's central area and asked 79 students to plan a journey on each one. Afterwards, he asked for their opinion.

| Map | Journeys planned with an error, out of 79 | Acceptance score |
|---|---|---|
| 1 | 13 | 47.7 |
| 2 | 8 | 44.9 |
| 3 | 12 | 48.3 |

Map 2 had the fewest errors and the **lowest** acceptance. Map 3 was the favourite and had half as many errors again as the best [@arteaga2015, p. 98-102].

The differences are small, the work did not test whether they could be chance, and the sample is of engineering students from a single department. Take it as an illustration, and not as proof. It fits with what Kernbach's managers showed: liking and understanding travel separately. When the chair says "I loved that drawing", say thank you and ask what stops if the box in the middle stops.

## One line on a slide, and nobody asked
The case of the Genesis capsule appears in the previous lesson from the side of those who compared drawings. NASA's report holds another lesson, which belongs to this one: how management found out.

The test that would have shown the inverted sensors was cancelled. The only documentation that project management and systems engineering had been told is **one bullet**, in a presentation given at two reviews. It said, in our paraphrase: approach to the box's 3 g test validated; moved to unit test; separate test unnecessary [@genesis2005, p. 32].

Compare it with what actually happened.

| The bullet said | The fact, according to the report |
|---|---|
| "Validated" | The check that remained was comparing drawings |
| "Moved to unit test" | The unit test saw whether the current passed, and not the direction of the sensor |
| "Unnecessary" | The direction went untested. This is the lesson's reading, from the two rows above |

Management assumed that there would be a replacement able to verify the direction [@genesis2005, p. 32]. The assumption was reasonable for somebody who read only the line.

```svg alt="Below, test cancelled and direction not checked; in the middle, one line of a slide; above, management assumes that another test will show the direction" legenda="Read from the bottom up. The word that went up is in yellow. The fact that would make management ask, in red, stayed below, and nothing on the upper sheet gave notice that it existed."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">What went up and what stayed below</text><rect x="40" y="42" width="320" height="56" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="200" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">management</text><text x="200" y="86" font-size="15" text-anchor="middle" fill="#e6edf3">another test will show the direction</text><path d="M200 132V109" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M200 98l-6 11h12z" fill="#facc15"/><rect x="40" y="132" width="320" height="56" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">one line, in two reviews</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#facc15">“separate test not required”</text><path d="M200 222V199" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M200 188l-6 11h12z" fill="#94a3b8"/><rect x="40" y="222" width="320" height="78" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">in the project</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#fb8b8b">test of the direction: cancelled</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#fb8b8b">the direction went untested</text></svg>
```

Nobody remembered having discussed the line. The board of inquiry concludes that, if somebody had asked what it meant, the failings would probably have been discovered [@genesis2005, p. 32].

The sentence is the version for management of a technical fact. It meets the first half of the definition of faithfulness, with some goodwill: each word has something behind it. It fails the second. A change that **removed a protection** was told as if it were a tidying-up.

From here comes the most important rule of this lesson. **When what disappeared is a protection, a test or an alternative, the board's version says what disappeared, in that word.** "We cancelled the test that would show the direction of the sensors. Instead, we are going to compare drawings." The sentence is almost the same length, and it provokes the right question.

## A floor plan is a foreign language
There is a technical drawing that everybody thinks they can read: the plan of a flat. Two Brazilian works went to check with the people who are going to live there.

Michel Souza, at São Paulo State University, showed the furniture of a kitchen to residents of housing estates in the public programme Minha Casa Minha Vida, in Araçatuba. He used three forms: a hand drawing, a technical drawing in 2D and a 3D model. The technical drawing was the **worst** of the three for these people, and the 3D model was by far the best, in understanding and in the experience they reported [@souza2018]. Ivana Castro, at the Federal University of Maranhão, tested interior designs with fifteen older people. One of the forms was the "humanised" plan, with colour, furniture and textures. Even so, it did not allow them to understand the design properly. The 3D perspectives helped more, and the virtual tour, more still [@castro2016].

The second result is the one that matters to Aline. **Decorating the technical drawing does not translate it.** The plan with a sofa and a rug is still a house cut at window height, seen from above, something nobody has ever seen. The obstacle was not the appearance. It was the convention.

The equivalent in systems architecture is the container diagram with coloured icons, a soft background and the company logo. Benedito still does not know what a queue is. Swapping the icon does not change the question that the drawing answers.

Both studies are small, were read in the abstract and deal with spaces, in which people can compare with a real house. A system has no virtual tour. The closest thing is to tell a day: "it is six in the morning, the lorry sets off...". The telling puts the person **inside** the drawing, as the tour did.

## For people outside the house, swapping names is not enough
Between team and board, there are years of living together. Benedito knows what a pickup is. When the second reader is the public, the distance is greater, and there is Brazilian research on it.

Priscila Engiel, at the Federal University of the State of Rio de Janeiro, dealt with process models of public services shown to the people who use the service. They are drawings made by specialists, in a notation of their own, for people who have no obligation at all to know it. She proposed a catalogue of characteristics and a script for turning the internal model into one that people understand, and assessed it on processes of a public university [@engiel2012]. Lilian Mendes Cunha, at the same university, went on along a harder path: explaining **constraints**, what cannot happen, instead of sequences. She asked members of the public to think aloud in front of the model, and reports that the enriched versions were understood [@cunha2017].

We read only the abstracts. Two ideas can already be used. Adaptation is a **catalogue of repeatable operations**, and not a talent. And the test is done with the person talking while reading, which shows where they stumble. "Was it clear?" does not show it.

The two works also recall a group that the first pass did not hear. Three hundred farms deliver milk and wait for the 10th. If the cooperative shows them a drawing of the system, it will not be the board's. A producer's question is "how do I check that my litres were counted?", and there is no box for that on either of the two sheets.

## One shows what exists, the other shows what was promised
There is a contradiction between the two sheets that no table of names catches, because the names are right. The team draws **today's** system. The board receives **December's**, with the arrow "Pay notifies the producer" that is still to be built. Both sheets are honest, and anyone comparing them thinks that somebody lied.

It happens without bad intention. The board's drawing is born in a conversation about the future, and nobody comes back to say that part of it already exists. Three months later, the chair tells a producer that he will get a message on his phone.

The cure is one word on each arrow that does not exist yet: **planned**, with the date. A different line helps, and the word is what counts, because it survives the photocopier and those who cannot tell the dashes apart. In the check there and back, this case appears as an absence. The right question in front of an absence is "not yet, or never?".

## A drawing also serves to hide the quarrel
All this text assumes good faith. Research on drawings in organisations has found less innocent uses.

Alice Comi and Eero Vaara followed a building design project that turned into a dispute. They saw people using drawings in four ways in the face of disagreements: to bring them to the surface, to build bridges, to **prevent** them from appearing and to **play them down**. The choices affected power relations and the project itself [@comi2022].

The board's drawing is a perfect place for the last two. A single box called "Platform" can hide that two areas do not agree on who is in charge of it. A neutral name avoids the conversation. Sometimes that is wisdom, because not every meeting is the place for the quarrel. The person who draws needs at least to **know** that they are doing it. The test fits in one question: is there anybody who, on seeing this drawing, would say "that is not what we agreed"?

A neutral name can also hide an effect on somebody. The box "Track the lorry" is, for the driver, a program that records where they were all day long. The name chosen by the board and by the team does not tell that. Somebody at the cooperative should ask the drivers what name they would give it.

## The board's sheet is an extract, and says so
At the assembly, the chair announces to the producers: "the new tracking will be ready in two weeks". At the back of the room, Caio goes cold. The technical drawing said: two weeks to **connect the devices**, with six of trial before trusting them. The board's sheet carried "replacement: 2 weeks".

Nobody lied. Aline shortened the sentence to make it fit. The chair read what was written. And Caio now owed a date he had never given. The sheet had become a **second document**, with a statement that did not exist in the first.

In the author's practice, the short sheet is an extract: it **adds nothing**, carries the version it came from and says which of the two holds if they differ. The footer that this lesson has already asked for gains a line:

*Extract from the technical drawing, version 7, of 3 March. If they differ, the technical drawing holds, and whoever finds the difference tells Aline.*

And the check gains a question. For each number and each date on the sheet, Aline writes beside it the place in the original where it appears. Whatever has no place is an invention, even if it is a good one.

| on the sheet | in the technical drawing, version 7 |
|---|---|
| 300 farms a day | section 1 |
| 2 stoppages in the last month | appendix of failures |
| replacement: 2 weeks | **does not exist**; section 5 says 2 of installation and 6 of trial |

The series that publishes the internet's standards works like this. Each document has **one definitive version**, and the others, as a web page, plain text or PDF, are made from it [@rfc9720, sections 1.3 and 2]. The difference is worth thinking about: there, all the versions have the same content, and here the sheet leaves things out on purpose. That is why ours also has to say what was left out.

**The rule has a limit.** "The technical drawing holds" settles a difference of fact. It does not give the team the power to change the original in silence and then say that the board read the wrong version. The decision taken with the sheet is another record, with a date. If version 8 goes against what the board decided, the sheet returns to the table before the work moves on.

### Whose fault was it?
Aline can take three routes that afternoon.

- **Wait.** Perhaps two weeks will be enough. If they are not, Caio will be the one called to account.
- **Send everyone the corrected version, with no comment.** It is right on paper, and the chair finds out alone that she said something wrong in public.
- **Ring the chair before writing.** "The sheet was wrong, and the mistake was mine. It is eight weeks. Would you like to tell the producers today, or shall I send the correction in my name?"

The third costs Aline more, and leaves each thing with the person who did it. Her fear is real: admitting a mistake to the chair may cost her the invitation to the next meeting. Silence would cost her Caio's trust, and she would notice only when he stopped warning her.

The chair has something at stake too. She gave her word. The way out that Aline brings includes what to say to the producers: "the devices arrive in two weeks; payment comes to depend on them in eight". It is true, and it is useful to anyone who heard the first sentence.

**Credit** follows the same rule. When the sheet is praised, the footer shows Caio's name, because the hard part is his. Remember what Comi and Vaara saw in the disputed project: a drawing can expose a disagreement or hide it [@comi2022]. A sheet with no origin hides. We found no study that measures whether the footer prevents mistaken announcements.

::: exercicio Find what the sheet invented
The original says: "the trial with 12 lorries reduced delays; the 40 in the hills are still to come". The sheet says: "delays solved across the fleet". The board has already praised the sheet in a message. Write the corrected sentence and the message you would send.
:::
::: solucao
Sentence: "in the trial with 12 lorries, delays fell; the 40 in the hills have not been tested yet". Message: "Thank you for your reply. The sheet said more than the trial showed, and I have corrected it: we still have to test the hills, where the signal is worse. Does that change any decision already taken?".

**Marking, from 0 to 5.** Says how many and where (1). Does not turn "fell" into "solved" (1). Corrects it the same day and owns the mistake (1). Asks whether any decision leaned on the error (2).
:::

**One step up.** A principal checks the chain: which of the board's sentences have no origin in any document? A director creates the way out before the mistake. When she makes an announcement, she says "according to version 7", and thanks in public whoever corrects her.

## Those who feed the drawing and do not appear in it
Miceli and colleagues spent two and a half years with workers at two companies, one in Argentina and one in Bulgaria, who classify data for artificial intelligence systems. The documentation of those projects came ready-made from above. When the people who do the work were able to give an opinion, they asked for something else: that information should **come back**, with room to say that an instruction does not work, and that the document should bring data on the task, the team and the pay [@miceli2022, p. 2].

The authors tell of a failing in their own study, and it serves as a warning. The first prototypes of the document were led by the companies' managers, and came out with their priorities. Only after the workshops with the people who do the work did needs come up that had not appeared before [@miceli2022, p. 27].

A drawing in two vocabularies has two sides. There are others. The person who drives the lorry, the one who milks and the one who answers the phone when the payment is late also have words for the pieces. A drawing for each group is not needed. What is needed is that the table of names has passed through the hands of somebody who is in neither of the two meetings.

::: debate A translated drawing, or a board that learns to read?
**In favour of translating.** The board's time is short and the decision is its own. Demanding that it learn what a queue is shifts the work to those with the least time.

**In favour of teaching.** Each translation is a filter, and the translator gains power. A chair who knows what a queue is asks questions that no table foresaw. Five minutes per meeting, over three meetings, turn into knowledge that stays.

**When each side is right.** Translate when the decision is a one-off or the audience keeps changing. Teach when the same people are going to decide about the same system for years. The best way out is usually to translate and to teach **one word per meeting**, the one that came up most in the questions. In both cases, the technical drawing stays within reach of anyone who wants to see it.
:::

# agora
## Exercises, from swapping names to proof
::: exercicio 1. How many arrows are left?
A school has the pieces: web-form and enrol-api (Enrol pupil), bill-queue (Charge fees), bill-worker (Charge fees) and marks-db (Record marks). Arrows: web-form calls enrol-api; enrol-api publishes to bill-queue; bill-queue delivers to bill-worker; enrol-api creates a record in marks-db; bill-worker looks up marks-db. How many boxes and how many arrows does the management see? Write each arrow as a sentence.
:::
::: solucao
Three boxes. Two arrows are internal: web-form to enrol-api, and bill-queue to bill-worker. Three cross, between different pairs, and appear: "Enrol pupil sends the charge to Charge fees", "Enrol pupil opens the record in Record marks" and "Charge fees looks up Record marks".

The last one deserves a question before the meeting: why does charging read marks? Perhaps it is the discount for achievement. Swapping the names made visible a link that, in acronyms, would pass without comment.
:::

::: exercicio 2. Does the name promise too much?
For each pair, say what the name promises and the piece does not do, and propose a name or a notice: (a) a piece that makes a copy of the data every night, called "Protect data"; (b) a piece that sends a message and does not check delivery, called "Notify customer"; (c) a piece that compares name and document with a list, called "Guarantee identity".
:::
::: solucao
(a) It promises security in general. The piece allows you to recover what existed yesterday. "Keep a daily copy", with the notice "loses up to one day". (b) It promises that the customer knew. "Send notice", or the original name with "we do not confirm reading". (c) "Guarantee" is the most dangerous verb on the list. "Check document against list" says what happens.

The pattern: verbs of result (protect, notify, guarantee) hide the how much. Verbs of action show it. When the business insists on the verb of result, the third column of the table carries the difference.
:::

::: exercicio 3. Find the false path
Capabilities: Receive order (P), Attend (A), Deliver (E). Arrows between pieces: p1 sends to a1; a1 sends to a2; a3 sends to e1; a2 sends to a3. (a) Does the board's drawing have a path from P to E? Is it true? (b) Remove the arrow from a2 to a3 and answer again. (c) Which box would you look at, and what would you do with it?
:::
::: solucao
(a) P reaches A, and A reaches E. Below, p1, a1, a2, a3, e1: the path exists. (b) The board's drawing **does not change**, because the removed arrow was internal. The path is still there, and now it is false: the route stops at a2. (c) The Attend box. The entry is a1 and the exit is a3, and a1 no longer reaches a3. Split it in two, with names from the business, for example "Record attendance" and "Release delivery".

Item (b) is the most important. An internal change left the board's drawing the same, letter by letter, and changed what can be concluded from it. Comparing the two drawings arrow by arrow does not catch this. Only the question "does what comes in influence what goes out?" catches it.
:::

::: exercicio 4. The omission that reassures
Prove that, if the board's drawing was made with the table and then **one** arrow between boxes was deleted, there can be a real consequence that does not appear. Then say when deleting the arrow hides nothing.
:::
::: solucao
One example proves the possibility. Pieces $u$ and $v$, in different boxes $A$ and $B$, with the single arrow $(u, v)$. The drawing has the arrow from $A$ to $B$. Once it is deleted, $A$ does not reach $B$ above, and $u$ reaches $v$ below.

Deleting the arrow from $A$ to $B$ hides no consequence when there is still another path from $A$ to $B$ in the drawing. Every conclusion of the kind "reaches" stays the same, because any path that used the deleted arrow can use the other one. That is what is done when you draw only the links that cannot be deduced from the rest. Even in this case something is lost: the reader no longer knows that the link is direct. Write that in the footer, if it matters.
:::

::: exercicio 5. Is the condition necessary?
The theorem says: if every entry reaches every exit in each box in the middle, there is no false path. Give an example in which the condition **fails** and even so no path in the upper drawing is false.
:::
::: solucao
Boxes $A = \{a\}$, $B = \{b_1, b_2\}$ and $C = \{c\}$. Arrows: $a$ to $b_1$, $b_2$ to $c$, and $a$ to $c$ directly. Box $B$ has entry $b_1$ and exit $b_2$, with no link between them: the condition fails. The paths above are $A$ to $B$, $B$ to $C$ and $A$ to $C$. Below, $a$ reaches $b_1$; $b_2$ reaches $c$; and $a$ reaches $c$ by the direct arrow. All true.

The example shows how to use the condition: it sets off an alert, and a person verifies. Treating the alert as an error would mean splitting boxes without need.
:::

::: exercicio 6. Translate the cut
Rewrite for the board, in no more than two sentences, without jargon and without losing what matters: "Automatic failover of db-prod temporarily disabled; restore validated in staging; maintenance window re-approved".
:::
::: solucao
A good version: "For now, we have switched off the automatic change to the reserve database. If the main one goes down, somebody has to act by hand, and the time until it is back has not yet been measured on the real system".

What it does: it says what **disappeared**, says the consequence and says what is not known. "Restore validated in staging" became the second part of the second sentence, because the rehearsal was in another environment. "Window re-approved" went out: it changes nothing for those who decide.

A bad version, and a common one: "Backup validated and maintenance approved". Each word has something behind it, and the protection that was removed has vanished. It is the capsule's line, in another company.
:::

## A qualifying case: the bridge the board did not see
::: exercicio 7. The opinion on the two sheets
A fictional credit cooperative, Vale do Sal, is deciding whether to switch off the "Members' register" system for twelve hours for a change. The board received a drawing with four boxes in a line: Register, Analysis, Credit and Collections. It approved the stoppage "because only the Register stops". On the night of the change, Collections sent out 1,900 payment slips with a blank address.

The committee received:

1. The technical drawing has 23 pieces and an arrow from reg-db, in the Register, straight to the slip generator, in Collections. In the board's drawing, it does not appear.
2. The person who made the drawing wrote in an e-mail: "I took out the Register-Collections arrow because it crossed everything and looked ugly".
3. The drawing shows Register, Analysis, Credit, Collections in sequence. The risk director says: "if I followed the arrows, I would get to Collections. I was told it was only the order of the process".
4. An analyst in collections gave a warning, two days before, in a message group: "the slip pulls the address on the spot". Nobody answered.
5. Management proposes that, from now on, the board should receive the complete technical drawing.
6. A supplier proposes to generate the board's drawing automatically, every day.

Write a one-page opinion: what failed in each drawing, what to answer to the two proposals, and which rule to adopt. Say what is still to be found out.
:::
::: solucao A defensible answer, with comments
**What failed.** Two things, and they add up. An arrow between boxes was deleted for looks, without notice. And the arrows that stayed had two possible meanings: order of the process or dependency. The director read dependency, asked, and was told that it was order. The answer was right for the arrows drawn and left out the one that had been deleted. If the arrows had verbs, "Register *supplies the address to* Collections" would be the most important one on the sheet.

By the theorem, deleting that arrow would be harmless only if another path of **dependency** tied the two boxes together. There was a path in the drawing, and it was declared to be of another nature.

**On the proposal to hand over the complete drawing.** Twenty-three pieces would give the board the missing arrow, in the middle of dozens of others. The information would exist, and the chance of somebody noticing it in a meeting is small. The risk director had already asked the right question with four boxes. The problem was the answer. Leave the complete one in the annex, with the name of the person who explains it.

**On the proposal to generate it every day.** A program would not delete the arrow for looks, which is a real gain. It depends on the table of names, which needs people, and it cannot say whether the arrow is order or dependency if nobody writes it. Test it first with this change: would the generated drawing have shown the Register tied to Collections?

**The rule.** Four lines. Every arrow has a verb. Every omission goes to the footer, with the reason. Before a stoppage is approved, somebody from each box **affected or next door** answers "what happens to you?". And the board's sheet is checked by those who operate, and not only by those who draw.

**People.** The analyst in collections knew, and her warning had nowhere to go. The opinion asks for a channel, and not for praise. The person who deleted the arrow followed common advice, that of cleaning the drawing. The failing belongs to the rule that did not exist. And the 1,900 members need to be told, with a deadline that does not harm them.

**What is still to be found out.** Whether another arrow was deleted. How many slips fell due before the correction. Who answered the director, and on the basis of which drawing.

**Another good answer would disagree** about the annex. In decisions about stoppages, the board could receive a **third** sheet: only the boxes and arrows tied to the one that is going to stop, with all their pieces. It is one more view, with a single use, and perhaps it is the right one.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Diagnosis | "Communication was lacking" | Points to the deleted arrow | Separates the omission from the double meaning of the arrows |
| Management's proposal | Accepts it, for being "transparent" | Shows that complete is not the same as read | Proposes where the complete one helps |
| Supplier's proposal | Accepts or refuses it as a block | Says what the program depends on | Uses the incident itself as a test |
| Rule | "Review better" | Verb and footer | Includes the check by those affected |
| People | Looks for blame | Mentions the analyst | Gives the warning a destination and looks after the members |

## A research project that fits in a semester
**Question.** Does a footer with "what this drawing does not show" reduce false conclusions among those who decide?

**Method.** Prepare a drawing of four boxes with one false path and one omitted arrow. Assign the participants at random to three groups: drawing with no notice, drawing with the footer, and drawing with the footer plus the box split in two. Ask everybody the same six questions of the kind "if this stops, is that affected?", with the options yes, no and "it cannot be told from here".

**Data.** Correct answers by kind of question, use of the third option and stated confidence in each answer.

**Analysis.** The result that matters is the confidence in the **wrong** answers. A footer that lowers confidence without raising correctness still helps, because it leads the person to ask.

**Threats to validity.** People in an experiment read footers more than people in a meeting. Repeat a part with the drawing projected for one minute. Students do not decide about money; include people who decide, even if they are few. And three groups need a larger sample: with a medium effect, about 53 people per group, with 80% power and a 5% test.

**Ethics.** Fictional company and data. Individual results do not go to line managers.

# lembrar
## What is firm, what was measured and what is advice
**Firm, because it is proof.** A drawing taken from a table, with no omissions, never hides a consequence. It can invent one. If each box in the middle lets things through from entry to exit, it does not invent. Summarising in two steps gives the same as summarising in one, as long as nobody omits anything.

**Measured, with limits.** A picture increased the attention, agreement and recall of managers, and not their understanding. Hiding parts of a process on other sheets got in the way of reading. The line of a map changed the route chosen even by those who used it all the time. About two thirds of those interviewed in stations thought that the map was faithful to the city.

**Advice from practice.** The extra columns of the table, the tests of the name, the one-minute rehearsal and the rule of saying what disappeared are proposals of this lesson, supported by these studies and by the case of the capsule.

**With no measurement that we found.** Whether a board that receives a translated drawing decides better than one that receives the technical one, in real companies. The experiment with managers measured reaction and memory, and not the quality of the decision.

## The underlying debate: what does the board have the right not to know?
One position says that the upper drawing should contain only what is needed to decide. Everything else is noise, and demanding that the board read the rest is shifting responsibility.

Another says that whoever chooses what is needed has already decided half. The capsule's line was, for the person who wrote it, what was needed. So was the cut of the ugly arrow.

This lesson's way out lies in the middle, with an asymmetric criterion. About what **works**, summarise as you please. About what **no longer protects**, what was not tested and what was cut from the drawing, always give notice, in few words. The silence of the person who receives can be read as agreement only if they knew what there was to ask.

## Three open questions
::: aberto Does the drawing for managers improve the decision or only the mood?
**Why it is open:** the experiment with 76 managers found more agreement and better ratings for the presenter, with no difference in understanding [@kernbach2014].
**Method:** the same decision, with one answer better than the other by a criterion fixed beforehand, presented with a translated drawing, a technical drawing or text.
**Threat:** cases with a right answer are rare in strategy. **What would change the conclusion:** more correct answers with the drawing, and not only more agreement.
:::

::: aberto When does the single sheet beat the hierarchy?
**Why it is open:** the 2025 review describes mixed results on dividing models into parts, with two forces that pull in opposite directions [@moller2025].
**Method:** vary how many sheets the answer needs, from one to four, and find the point at which the summary stops helping.
**Threat:** tools with zoom change the cost of going back and forth. **What would change the conclusion:** a well-made zoom that wipes out the disadvantage.
:::

::: aberto Who should have the last word on the names?
**Why it is open:** Miceli and colleagues show that the document changes when the people who do the work take part [@miceli2022, p. 27], and Comi and Vaara, that the drawing can hide disagreement [@comi2022]. We did not find a study that compares names chosen by the board, by the team and by those who use the system.
**Method:** three tables for the same system, made separately; then measure in which of them more people from each group point to the right box when faced with a problem.
**Threat:** names already in use have an advantage. **What would change the conclusion:** three almost identical tables.
:::

## What would make this lesson change its advice
If a study showed that boards decide better with the technical drawing, after a short training, the translation would become a provisional step. And, if programs come to answer "if this stops, what else stops?" straight from the system, the drawing loses that function and keeps another: showing what is being talked about. The table of names is still necessary in both futures, because somebody has to tie the word in the question to the right piece.

## Take this into Monday
1. Take the last drawing shown to the board. For each box, write the pieces behind it. A box with no piece is a promise: mark it "planned".
2. For each box in the middle, ask: does what comes in here influence everything that goes out?
3. Look in the drawing for the verbs of result: guarantee, protect, notify. Write beside them what the piece does not do.
4. Add a footer with three lines: where it came from, on what date and what it does not show.
5. Read again the last notice you sent upwards. Did some protection disappear and turn into an "adjustment"? Send the full sentence today.

**When not to use it.** If the board has three people who grew up in the technical area, one drawing serves everybody, and the table is wasted work. In an incident, nobody should stop to draw: use the sentences from the challenge in the first pass. And, if the decision does not depend on how the parts connect, such as choosing between two prices, a drawing gets in the way. Take a table.
