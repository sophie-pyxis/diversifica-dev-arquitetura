# ideia
## A drawing fails in two ways: it misleads or it leaves you guessing
The first pass gave two questions: are the boxes on the same level, and does every arrow say what happens? What is missing is why those two, and what they leave out.

Start with what the partner, Lúcia, did with the Nova Trilha drawing. She did not find it ugly. She drew conclusions from it and, where she could not, she wrote down a question. A diagram is judged by what its reader concludes.

::: definicao Diagram defect, in this lesson
A part of the drawing that leads a careful person, with the key in hand, to a false conclusion about the system, or that leaves her to choose between two or more conclusions without saying which one holds.
:::

The definition separates two ills. A drawing that **misleads** states something false: the arrow points the wrong way, the piece was switched off long ago. A drawing that **leaves you guessing** states nothing false. The arrow with no text between Schedule and Database is true. There is a link there. The defect lies in letting Lúcia read "saves", "looks up" or "deletes", and carry on believing that she has read it.

The definition also leaves things out. An old colour, a dull font and a crooked box are annoying. They become defects only if they change what someone concludes. That was Wagner's mistake: he wanted to repair what bothered him, and not what confused Lúcia.

## Five kinds of defect, known since the 1990s
Software engineering has studied this under another name. Guilherme Travassos, from COPPE/UFRJ in Brazil, was working with colleagues at the University of Maryland on techniques for reviewing design drawings. In 1999 they adapted to diagrams a list of five defects that was already used to review requirements [@travassos1999, p. 4]. Page numbers are those of the file the authors publish. The right-hand column is ours, for architecture diagrams.

| Kind | What happens | In architecture |
|---|---|---|
| Omission | Something necessary is missing | The queue that exists and nobody drew |
| Incorrect fact | The drawing contradicts reality | The reversed arrow |
| Inconsistency | Two parts disagree | "Schedule" on one sheet, "Visits service" on another |
| Ambiguity | More than one reading fits | The arrow with no text, or with "uses" |
| Extraneous information | Something that does not belong there | The function among the containers |

The list shows where the first pass aims. The silent arrow is **ambiguity**. The mixed level is **extraneous information**, and it brings ambiguity too, because the reader does not know whether to treat the function as a service. Those two kinds can be found by looking at the paper. **Omission and incorrect fact cannot.** To find them you have to compare the drawing with something else: the system, the contract, the person who operates it. The section "Break it on purpose" brings two investigated accidents in which that difference mattered.

## An informal drawing is the norm, not the exception
An old piece of advice says: use a standard language and the problem goes away. It is worth seeing what people do.

Sebastian Baltes and Stephan Diehl asked 394 people in the field, in 2013, about the last sketch they had made. In 40% of them there was no element of UML, the best-known standard language. Only 9% used UML alone. And 68% were judged informal by the person who drew them [@baltes2014, p. 7]. The most important part comes next: a third of the sketches would be used for a month or more [@baltes2014, p. 6]. The drawing made for a conversation outlives the conversation.

It is that journey that creates the defect. Malvina Latifaj and colleagues followed architects at a large European manufacturer. They report that the quick drawing works in the setting where it was born and produces wrong readings when it leaves [@latifaj2026, p. 1]. The group separates two problems that are often treated as one [@latifaj2026, p. 2-3]:

- **Ambiguity of concept.** People have not agreed what a "service" is, or what a link means.
- **Variation of notation.** The concept is clear, and each team draws it in its own way.

The remark worth keeping is theirs too: a drawing may look perfectly uniform and still leave the reader not knowing what those boxes are [@latifaj2026, p. 2]. Wagner proposed a new tool. A new tool cures the second problem. Lúcia's was the first.

## Why so much depends on the arrow
The arrow is the cheapest sign in a drawing. A stroke and a tip. Julie Heiser and Barbara Tversky measured what it does to reading. They gave 67 students the drawing of a brake, a bicycle pump or a set of pulleys, with or without arrows, and asked for a description.

Without arrows, people described **what the thing is made of**: 1.65 statements about structure, on average, against 0.52 from those who saw arrows. With arrows, they described **what the thing does**: 2.24 statements about how it works, against 1.26 [@heiser2006, p. 585]. These are large differences, of 0.9 and 0.8 of a standard deviation, by our calculation. In a second experiment, 67% of the people who read a description of how something works put arrows in their own drawing. Among those who read a description of structure, 16% did [@heiser2006, p. 588].

So an arrow is not a neutral stroke. **It promises a story.** When the story is not written, the reader makes one up, because that is what the sign asked for.

And the sign serves too many stories. The same authors note that an arrow can show order, movement, force or cause, each with a word of its own in the language, and all with the same stroke on paper [@heiser2006, p. 583, 590]. In architecture the list is different: asks, saves, notifies, copies, depends on, was built by.

```svg alt="Two boxes, Schedule and Database, joined by an arrow with a question mark; below, five possible verbs for the same arrow" legenda="Read the top arrow as a sentence. Each line below is an ending that a reader may invent. The drawing does not help her to choose."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="20" y="16" width="110" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="75" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Schedule</text><rect x="270" y="16" width="110" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="325" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Database</text><path d="M134 39H258" stroke="#a9b7c6" stroke-width="2.5"/><path d="M266 39l-10 -6v12z" fill="#a9b7c6"/><text x="200" y="30" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">?</text><text x="200" y="92" font-size="15" fill="#a9b7c6" text-anchor="middle">the same stroke may mean</text><path d="M60 115H122" stroke="#34d399" stroke-width="2.5"/><path d="M130 115l-10 -6v12z" fill="#34d399"/><text x="148" y="120" font-size="16" fill="#e6edf3" text-anchor="start">saves a visit</text><path d="M60 143H122" stroke="#6aaeff" stroke-width="2.5"/><path d="M130 143l-10 -6v12z" fill="#6aaeff"/><text x="148" y="148" font-size="16" fill="#e6edf3" text-anchor="start">looks up a visit</text><path d="M60 171H122" stroke="#fb8b8b" stroke-width="2.5"/><path d="M130 171l-10 -6v12z" fill="#fb8b8b"/><text x="148" y="176" font-size="16" fill="#e6edf3" text-anchor="start">deletes a visit</text><path d="M60 199H122" stroke="#c084fc" stroke-width="2.5"/><path d="M130 199l-10 -6v12z" fill="#c084fc"/><text x="148" y="204" font-size="16" fill="#e6edf3" text-anchor="start">copies visits</text><path d="M60 227H122" stroke="#f472b6" stroke-width="2.5"/><path d="M130 227l-10 -6v12z" fill="#f472b6"/><text x="148" y="232" font-size="16" fill="#e6edf3" text-anchor="start">says that it changed</text></svg>
```

## Level is a relation between boxes, not a label
"Container" sounds like a quality of the box, like "blue". Look at Nova Trilha again. Route sums is **inside** Schedule. The drawing puts the two side by side, joined by an arrow, as if they were neighbours.

That is the more serious way of mixing levels: a box and a part of it, drawn as two things. The reader adds up two where there is only one. She counts two teams, two machines, two bills.

There is a milder form. A service's function appears on its own, with the service nowhere near. Nobody counts anything twice, and the comparison still misleads, because a brick has become the size of a house. In "Line by line" that difference turns into a rule you can check.

## What belongs to the neighbouring lessons
Choosing the level by the question is for [aula:c4]. What goes into each diagram is in [aula:c4ctx], [aula:c4cont] and [aula:c4comp]. Telling a call, an event and a load apart by the line is for [aula:assincc4]. Crossed lines and the position of boxes are for [aula:cruzamentos], and shape, colour and icons for [aula:notacao]. What each audience wants to see is in [aula:visoes]. Deciding what the drawing must prove is the next lesson, [aula:umponto]. What stays here is **finding the defect and repairing it** in a drawing that already exists.

# imagine
## The park map is right about zoom and wrong about blame
**Where it is right.** A town sign next to a bench sign is a mixed level, and the path with no name is the silent arrow. In both cases each piece is correct and the whole leads nobody anywhere.

**Where it misleads.** In the park, a lost person knows that she is lost. In front of a diagram, seldom. She fills in the nameless path with whatever seems likely and keeps walking, confident. The mistake turns up weeks later, in code that calls the wrong piece.

**What it hides.** The park is out there, and anyone can walk to the sign and check. The co-operative's system cannot be seen from the window. People who read the drawing often have no other access to it. That is why a bad diagram does most harm to those who are furthest away: the partner, the auditor, the person who joined yesterday.

# preveja
## We predict that the person who drew it is the worst reviewer
The story of the table seems to prove it: Wagner could not see what was missing. Research asks for more care than the saying does.

The strong version comes from a 1993 experiment with essays. Students who proofread their own text, soon after writing it, found 20% fewer errors than those who proofread a familiar text by someone else. But there were about ten people per group. A larger study, in 2009, found the opposite: familiarity helped [@burgoyne2022, p. 2]. In 2022 Alexander Burgoyne and colleagues asked the question again with eye tracking, in two experiments. In the first, no sign of the effect. In the second, a weak effect that may be chance [@burgoyne2022, p. 1].

So "the author cannot see it" is not proven for typing errors. For diagrams, we found no direct test. What supports the outside reader is another argument, and a more solid one: **Lúcia's defect is invisible to Wagner because, for him, there is no defect.** He knows what the arrow means. Information is missing on paper and not in his head. No effort of attention reveals a gap that does not exist for the person looking. The difficulty of imagining what someone else does not know has been measured, and it returns in [aula:umponto].

## We predict that people who know the subject find more defects
It seems natural to call in the most experienced person. Christian Lange and Michel Chaudron gave models with defects to 111 students and 48 practitioners. The study's abstract says that defects often go unnoticed and cause wrong interpretations [@lange2006]. We read only the abstract. Werner Heijstek's thesis, which discusses the paper, adds a surprising detail: knowing the subject of the system greatly **reduced** detection. The explanation offered is that people fill the gap with what they already know [@heijstek2012, p. 125].

Experience helps with something else. In Heijstek's own study, people with more professional practice fell less often for false leads, pieces of information that look like the right answer [@heijstek2012, p. 124]. The two findings live well together. **The veteran distrusts what is written. The newcomer trips over what is not.** You need both, in different roles.

## We predict that one good look catches almost everything
Cornelia Haisjackl and colleagues planted defects in two process models and asked twelve trained people to find them while thinking aloud. It is a small study, designed to understand how people search. The counts give an idea of how much slips by [@haisjackl2016].

```svg alt="Five bars: absurd activity, 92%; poor label, 63%; reversed arrow, 39%; swapped names, 29%; missing marker, 17%" legenda="Each bar shows how often the defect was noticed. The absurd jumps out. The plausible slips by. Twelve people, two process models. Data from Haisjackl and colleagues."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">who noticed each kind of defect</text><text x="20" y="48" font-size="15" fill="#a9b7c6" text-anchor="start">absurd activity</text><rect x="20" y="54" width="285" height="16" rx="4" fill="#34d399"/><text x="313.2" y="68" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">92%</text><text x="20" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">poor label</text><rect x="20" y="96" width="195" height="16" rx="4" fill="#34d399"/><text x="223.3" y="110" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">63%</text><text x="20" y="132" font-size="15" fill="#a9b7c6" text-anchor="start">reversed flow arrow</text><rect x="20" y="138" width="121" height="16" rx="4" fill="#facc15"/><text x="148.9" y="152" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">39%</text><text x="20" y="174" font-size="15" fill="#a9b7c6" text-anchor="start">names swapped between lanes</text><rect x="20" y="180" width="90" height="16" rx="4" fill="#fb8b8b"/><text x="117.9" y="194" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">29%</text><text x="20" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">missing marker</text><rect x="20" y="222" width="53" height="16" rx="4" fill="#fb8b8b"/><text x="80.7" y="236" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">17%</text></svg>
```

In the first model, with 14 defects, a person working alone found 40% of them on average. In the second, with 25, people found 66%. (The paper prints 41.67% for the first. The parts it lists itself add up to 67 out of 168, which is 39.9%. We use the sum.) Flow arrows drawn backwards were noticed 39% of the time. Lanes with their names swapped, 29%. Absurd activities, such as "go for a smoke" in the middle of a purchase, 92%.

And there was the other side: in each model, people marked 42 things that were **not** defects [@haisjackl2016].

Nor do people know how much they have missed. In Travassos's study, 44 students reviewed drawings for about three hours and found 11 defects each on average. They estimated that they had found 56% of the total. The authors warn that reviewers tend to overrate themselves [@travassos1999, p. 6].

## We predict that, when in doubt, people will ask
Lúcia asked ten times. That is the happy case. Heijstek put 47 people in front of a text and a diagram of the same system, one on each side of the table, and asked questions. Some answers were on only one of the two sheets. To find them, you had to turn your head a little. There was no time limit.

Nine of the 47 people answered at least one of those questions by looking only at the sheet that did **not** have the answer. Nobody forced them to guess [@heijstek2012, p. 123]. Two had solid industry experience. Of ten answers given that way, one was right.

The same study contained a deliberate contradiction between the text and the diagram of the example. Among those who looked at both, only 35% went with the text [@heijstek2012, p. 125]. **When the two sheets quarrel, the drawing usually wins.** That is an enormous vote of confidence in boxes and strokes, and a good reason not to publish them half done.

## We predict that a repaired diagram pleases people
After the repair, we expect applause. Guy Marshall and colleagues tested something very close to that. They gathered rules of clarity from interviews and earlier research, and asked ten researchers to apply the rules to their own diagrams of neural networks. Then each person compared the before and after of colleagues' drawings, without knowing which was which.

In 40 comparisons, 14 preferred the repaired version, 10 preferred the original and 16 saw no difference [@marshall2025]. With 14 against 10, chance explains the result well: fair coins would give 14 or more 27% of the time. The authors say that the study was not designed to prove this point, and they suspect that some of the worst marks came from changes to arrows that the list did not ask for.

Take two things from it. Repairing by list, without looking at what confuses, can make things worse. And **preference is not the right measure**. The question for Lúcia is not "is it nicer?". It is "what happens when a visit is booked?".

# rodar
## Iraci read it aloud. Can a machine?
Part of what Iraci did is mechanical: look at the level of each box, search for empty arrows, check that every arrow tip meets a box. Travassos and colleagues reached a similar conclusion in 1999. People found it tiring to check whether the words in one drawing matched those in another. The authors decided to automate as much of that part as they could and to keep human attention for meaning [@travassos1999, p. 7].

The program below describes a diagram as text and applies four questions: level, verb, tip without a box and box without an arrow. Then it examines three drawings from the co-operative. The third holds a trap.

```python rodar
VAGUE = {"", "uses", "calls", "data", "integrates"}


def check(boxes, arrows):
    found = []
    for name, level in boxes.items():
        if level != "container":
            found.append(f"level: {name} is a {level}")
    for start, verb, end in arrows:
        if verb in VAGUE:
            found.append(f"verb: {start} -[{verb}]-> {end}")
        for tip in (start, end):
            if tip not in boxes:
                found.append(f"does not exist: {tip}")
    linked = {p for a, _, b in arrows for p in (a, b)}
    for name in boxes:
        if name not in linked:
            found.append(f"loose: {name}")
    return found or ["nothing to say"]


C = "container"
before = {"App": C, "Schedule": C, "Database": C, "Route": "function"}
after = {"App": C, "Schedule": C, "Database": C}
DRAWINGS = {
    "before": (
        before,
        [
            ("App", "books a slot", "Schedule"),
            ("Schedule", "", "Database"),
            ("Schedule", "uses", "Route"),
        ],
    ),
    "after": (
        after,
        [("App", "books a slot", "Schedule"), ("Schedule", "saves the visit", "Database")],
    ),
    "false": (
        after,
        [("App", "books a slot", "Schedule"), ("Database", "saves the visit", "Schedule")],
    ),
}
for name, drawing in DRAWINGS.items():
    print(name)
    for line in check(*drawing):
        print("   ", line)
```

The first drawing gets the three findings of the first pass. The second passes. The third passes too, and **it is wrong**: it says that the Database saves the visit in Schedule. The arrow tip has been swapped. There is a verb, there is a box, there is a level, and the sentence is false.

That result shows the exact size of the help. The program finds ambiguity and extraneous information, because they live on the paper. It is blind to incorrect fact and to omission, because it does not know the system. A diagram approved by a tool is **well written**. Nobody has said that it is true.

::: limite The list of vague words belongs to the house
"Integrates" is on this lesson's list. In a company where "integrates" has an agreed meaning, written in the key, the word may stay. The list also misses "processes", "manages" and "synchronises", which often hide the same question. Start with a few words and add one for each question a reader asks.
:::

## Reading aloud, with a script
Iraci's reading works better with set roles. This script is the lesson's. It joins the first pass, the C4 model review list [@c4check] and a precaution drawn from the studies above.

1. **The person who drew it stays silent.** If Wagner explains, the room starts reading Wagner.
2. **The outside reader says what the drawing is.** Type, subject and date, from the title alone. If she cannot, stop and repair the title.
3. **She reads each arrow as a sentence:** subject, verb, object. "The App books a slot with Schedule."
4. **She tells a story from start to finish.** For example: "a resident books a pickup. What happens?". This is where omissions appear.
5. **Someone who operates the system listens and disagrees.** That person knows what runs before dawn, what went down last week and what was switched off without ceremony.
6. **The person who drew it notes three things:** where the reader stopped, where she stated something false and where she asked "what if?".

Step 5 is the one most often missing. The outside reader finds what is **silent**. Only someone who knows the system finds what is **wrong**. Travassos called the two directions horizontal reading, between drawings, and vertical reading, of the drawing against what was asked for. The numbers fit the idea: horizontal readers found more ambiguities and inconsistencies, 5.3 against 2.9 on average. Vertical readers found slightly more omissions and incorrect facts, 6.8 against 5.4, a difference that may be chance [@travassos1999, p. 6].

## Two readers do not find twice as much
If one person sees half the defects, two would see three quarters: the second finds half of what is left. The sum seems fair, and it promises too much. It assumes that every defect has the same chance of being seen. The counts from the study with twelve people show otherwise: from 92% for the absurd activities to 17% for a marker that had vanished from the drawing [@haisjackl2016].

The program uses six of those rates, rounded, and compares the two sums.

```python rodar
# chance that one person notices each kind of defect
SEEN = {
    "absurd activity": 0.92,
    "badly built decision": 0.88,
    "poor label": 0.63,
    "swapped lanes": 0.29,
    "misplaced event": 0.25,
    "missing marker": 0.17,
}
mean = sum(SEEN.values()) / len(SEEN)
print(f"one person: {mean:.0%}")
print(" people  simple sum  sum by kind")
for k in (2, 3, 5):
    simple = 1 - (1 - mean) ** k
    by_kind = sum(1 - (1 - p) ** k for p in SEEN.values())
    by_kind /= len(SEEN)
    print(f"{k:>7}  {simple:>10.0%}  {by_kind:>11.0%}")
```

With three people, the simple sum promises 89%. The sum by kind gives 77%. What is missing is always the same defects, the quiet ones that hardly anyone sees.

::: teorema Unequal chances yield less than the average promises
Let $p_1, \dots, p_n$ be one person's chances of seeing each of $n$ defects, and $\bar p$ their average. If $k$ people review independently, with $k \ge 2$, the expected proportion of defects seen by someone is at most $1 - (1-\bar p)^k$. Equality holds only when all the $p_i$ are equal.
:::

::: demonstracao
Defect $i$ escapes everyone with chance $(1-p_i)^k$. The expected proportion that escapes is $\frac{1}{n}\sum_i (1-p_i)^k$. The function $f(x) = (1-x)^k$ is strictly convex on $[0,1]$ for $k \ge 2$. By Jensen's inequality, the average of $f(p_i)$ is at least $f(\bar p)$, with equality only if all the $p_i$ coincide. So at least $(1-\bar p)^k$ escapes on average, and at most the remainder up to 1 is seen.
:::

The way out is not to call a sixth person like the others. It is to **change the question** for one of them. One participant in the study found every line crossing because she went looking for them. The others hardly mentioned them [@haisjackl2016]. Give each reader a different hunt: one only for arrow tips, another only for levels, another only for the story from start to finish. How many people are worth gathering to review a text is in [aula:docdesenho].

## The order of repair saves work
At the co-operative, Wagner was looking for a verb for the arrow to Route sums when he realised that the box should not be there. The verb he almost found would have gone in the bin. There is an order that avoids this.

1. **Title, type and date.** They define what counts as a defect. A function in a component drawing is at home.
2. **Levels.** Removing a box erases its arrows. Every verb written before this is a bet.
3. **What is missing.** A new box brings new arrows. Ask about omissions before polishing the words.
4. **Direction.** Decide what the tip means and apply it to all of them.
5. **Verbs.** Now every word will stay.
6. **Key.** Only at the end do you know which signs are left.
7. **Position and look.** Moving things before this means doing it twice.

It is an order of dependence, not of importance. If the meeting starts in ten minutes, turn it round: put verbs on the three arrows that tell the main story and write "draft" in the title.

## Forty defects and one afternoon: where to begin
An old drawing may have dozens of flaws. Repairing them in the order they appear spends the afternoon on the harmless ones. Three rough questions help you choose:

- **How many people will read this part** before the next version?
- **What share of them will conclude something wrong?** Guess in quarters: hardly anyone, a quarter, half, almost all.
- **What happens if they do?** One more email, a lost day, an incident.

The product of the three is the expected loss, and it is good only for comparison. The table shows the co-operative, with invented numbers. Cost is in hours.

| Defect | Readers | Conclude wrongly | Cost per mistake | Loss |
|---|---|---|---|---|
| Function among the containers | 12 | half | 2 | 12 |
| Arrow with no text to the Database | 12 | three quarters | 1 | 9 |
| Nothing says that the App loses signal | 3 | almost all | 16 | 48 |
| Cylinder missing from the key | 12 | a quarter | 0.2 | 0.6 |

The third row was on nobody's list. It appears only when you ask what is missing. Three readers would run into it, the ones who will program the app, and each would lose two days. **A few readers with much to lose weigh more than many with little.** That is why counting defects is a poor measure of a drawing's quality: in this table, two defects are eighty times apart.

If you cannot fill in the second column, you already know the next step. Show the drawing to four people and ask.

# linhas
## How many systems fit in the same drawing?
"An arrow with no text is bad" sounds like taste. The damage can be measured with a count.

Between Schedule and Database, a sensible reader admits, say, five relations: saves, looks up, deletes, copies, notifies. A silent arrow is compatible with all five. So is "uses". "Saves the visit" is compatible with one.

::: definicao Readings that a label allows
Let $R$ be the set of relations that the reader considers possible between two boxes. A label $w$ allows the relations in $R$ for which the sentence remains true. Call that set $R_w$. What the label tells you, in bits, is $\log_2 \dfrac{\lvert R \rvert}{\lvert R_w \rvert}$, when the relations are equally likely.
:::

::: teorema "Uses" tells you zero
If $w$ is true for every relation in $R$, then $w$ rules out no reading and carries 0 bits. And, if arrows are read independently, the number of systems compatible with the drawing is the product of the $\lvert R_w \rvert$ of each one.
:::

::: demonstracao
If $w$ holds for all of them, $R_w = R$, and the logarithm of 1 is zero. A compatible system picks one allowed relation for each arrow. By the product rule, the choices multiply.
:::

The co-operative's original drawing has three arrows. "Books a slot" allows one reading, the silent one allows five and "uses" allows five. So $1 \times 5 \times 5 = 25$ different systems fit on that sheet. In the repaired drawing, one fits. Lúcia was not reading badly. She received twenty-five systems and asked which was the real one.

The same sum explains why "uses" misleads more than a blank. Both carry zero. The blank **warns** you that something is missing. "Uses" takes the place of the answer.

::: limite The number 5 is an assumption
How many relations fit in a reader's head depends on her. Someone who has worked with booking systems may dismiss "deletes" at once. The sum serves to compare two labels for the same person. It does not serve to say that a drawing is "25 times worse".
:::

## The verb needs an object
Why "saves the visit", and not only "saves"? The advice to use a verb with an object is old and had little proof. Jan Mendling and Hajo Reijers went looking for it in the activity labels of process models, which are boxes, not arrows.

First they looked at 604 models from a supplier of business systems, with almost twenty thousand labels. In 60% there was a verb and an object. In 34%, the action had become a noun, as in "notification printing". In 6% there was no action at all [@mendling2008, p. 118-119]. The second group has a curious problem: "notification printing" may mean printing a notification or notifying someone that something was printed.

Then they showed a real complaints process to 29 students and asked for the three most ambiguous labels. The chance of a label being picked was 13% with a verb and an object, 24% with the action as a noun and 45% with no action [@mendling2008, p. 123]. Labels with a verb and an object were also judged more useful.

::: limite Perception, not accuracy
The study asks what looks ambiguous. It does not measure who misunderstood. These are students at one university, with a single model, and the labels in each style differed from one another in other ways besides style. Taking the result from boxes to arrows is our extension.
:::

The C4 model recommends the same direction for arrows: text consistent with the way the tip points, as specific as possible, preferably avoiding lone words such as "Uses" [@c4nota]. The table translates that into common situations. The examples are the lesson's.

| In the drawing | Question that opens the doubt | Afterwards |
|---|---|---|
| uses | To get what? | looks up address |
| data | Which data, and who starts? | sends pickup weight |
| integrates | What passes from one side to the other? | copies the register every night |
| synchronises | Who wins if both change? | updates phone number; Register wins |
| manages | What stops happening without this? | releases the lorry |
| HTTPS | And what for? | books a slot (HTTPS) |

The last row is a frequent slip among technical people. The protocol says **how** they talk. It fits in brackets, after the subject.

## A house dictionary of verbs
Precise verbs may still quarrel with one another. One team writes "saves", another "stores", a third "persists". The reader wonders whether they are three things. Mendling and Reijers note that a process handbook from MIT organised actions from eight very general verbs, such as create, modify, destroy and decide, and that lists of everyday verbs do not serve business well [@mendling2008, p. 118, 126]. Each house needs its own.

The dictionary fits on half a page. For each verb, one line with what is different after it happens.

- **Looks up:** nothing changes on the other side.
- **Saves:** the other side now keeps something new.
- **Alters:** something that already existed becomes different.
- **Asks:** the other side has to answer, and the answer matters.
- **Notifies:** nobody expects an answer.
- **Copies:** both sides hold the same data, and one of them ages.

Notice that each definition speaks of **consequence**, not of technology. That is why the dictionary also helps people who do not program. "Copies" tells Lúcia that her address will exist in two places and may come to differ. The meanings of the business's own words, such as "pickup" and "visit", live in [aula:glossario].

## The arrow tip needs a single convention
"App → Schedule." Does the tip show who starts the conversation? Where the data goes? Whom the App depends on? At the co-operative, the three answers coincide in the booking and part ways in the lookup. When Schedule **looks up** something in the Database, it starts the conversation, and the data comes back to it.

Jalves Nicacio and Fabio Petrillo, from the Université du Québec à Chicoutimi, ran into this when generating diagrams from configuration files. In the figures published on technical blogs, the arrow followed the path of the data. In the generated figure it followed the dependency, and the tips came out **reversed** [@nicacio2020, p. 7]. Neither is wrong. The two together are.

They also report that, in dozens of deployment diagrams published by companies, each one had at least one of these problems: boxes with unexplained colours or borders, arrows of uncertain meaning or a symbol used against custom [@nicacio2020, p. 3]. The sample was not random, and the authors treat the work as preliminary.

The most complete study of arrows comes from biology textbooks. Kate Wright and colleagues counted: 632 of the 1,214 figures in one introductory book had arrows. In another book they analysed 230 arrows from 86 figures and found 21 styles for 12 meanings, with almost no relation between the two. The meaning "movement" appeared in twelve styles. Some styles carried up to eleven meanings [@wright2018].

Fourteen students were interviewed in front of seven of those figures. **All of them** interpreted some arrow differently from the way the research team had defined it, about fifteen times per interview on average. Those with more years of study did not clearly make fewer mistakes [@wright2018].

One part of the research applies to your next drawing. People were shown a common straight arrow, on its own, and it meant nothing in particular. Next to a dashed arrow, the same straight arrow came to mean "certain outcome" for 53% of people, because the dashed one looked like "uncertain outcome" to 64% [@wright2018]. **A second kind of arrow changes the meaning of the first.** Use two line styles only when the difference matters, and write in the key what each one means. Which difference deserves its own line is the subject of [aula:assincc4].

Medicine has already given up on one kind of arrow. The list of dangerous symbols kept by the American institute that receives reports of medication errors includes the up and down arrows, used for "increase" and "decrease". They have been read the opposite way or taken for another sign. The problem appears mostly in handwriting. The recommendation is to write the word [@ismp2024, p. 7]. When a mistake costs a lot, the verb takes the stroke's place again.

## One level only: a rule you can check
Back to the function inside Schedule. The phrase "you mixed the levels" can be swapped for an exact question: **is any box in this drawing inside another box in this drawing, without the figure showing it?**

```svg alt="On the left, the Route box drawn inside Schedule; on the right, Schedule and Route apart, joined by an arrow" legenda="The same piece, two drawings. On the left the figure shows that one contains the other. On the right, anyone adding up the boxes counts Route twice."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="100" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">inside</text><rect x="20" y="40" width="160" height="130" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100" y="64" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Schedule</text><rect x="40" y="86" width="120" height="60" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="100" y="121" font-size="16" fill="#e6edf3" text-anchor="middle">Route</text><text x="300" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">side by side</text><rect x="220" y="40" width="160" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300" y="71" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Schedule</text><rect x="220" y="120" width="160" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="300" y="151" font-size="16" fill="#e6edf3" text-anchor="middle">Route</text><path d="M300 92V110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M300 118l-6 -10h12z" fill="#a9b7c6"/><path d="M200 20V206" stroke="#33404f" stroke-width="2"/><text x="100" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">one thing</text><text x="300" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">look like two</text></svg>
```

::: definicao Drawing with no double counting
Picture the system as a tree: the system contains containers, which contain components, which contain functions. A set of boxes counts nothing twice when none of them contains another from the same set. Mathematics calls that an antichain.
:::

::: teorema With no double counting, the sums hold
Suppose that each part of the system has a cost, a team or a recorded failure, and that a box's total is the sum of its parts. If no box in the drawing contains another, the sum of the boxes is the sum of the parts they cover, each counted once. If one contains another, the parts of the smaller one are counted twice.
:::

::: demonstracao
In a tree, the places where a part is contained form a path to the top. Any two boxes that contain the same part lie on that path, and so one contains the other. If none contains another, each part is in at most one box, and the sum counts it once. If $A$ contains $B$ and both are drawn, every part of $B$ enters the total of $A$ and that of $B$.
:::

The rule catches the serious case. The mild case gets past it: a function drawn far from the service that contains it causes no double counting, and still puts a brick beside a house. For that one, the second question applies, the one from the C4 model: can the reader tell the **type** of every element [@c4check]? If the types are "container, container, function", the drawing changed the subject halfway through.

::: debate Mixing on purpose can be good
Sometimes the story asks for a zoom. The failure is in a function, and the board needs to see where it lives. The way out is to draw the function **inside** the Schedule box, with the frame visible. This lesson's rule accepts it: the figure shows the containment, and nobody adds the two up. What it rejects is the part dressed up as a neighbour.
:::

## When you remove a box, its arrows move up
Removing Route sums was painless because its only arrow came from Schedule itself. What if it looked something up in a map service outside the co-operative? Erasing the box would also erase the only clue that the system depends on someone outside. The arrow has to **move up**: it becomes "Schedule looks up map".

::: definicao Moving an arrow up a level
Each part belongs to a box. If part $a$, in box $A$, talks to part $b$, in box $B$, and $A \ne B$, draw an arrow from $A$ to $B$. Arrows between parts of the same box disappear.
:::

That operation keeps one thing and loses another. Knowing which is which avoids a very common misreading.

::: teorema The upper drawing preserves paths and may invent others
If there is a path of arrows from part $a$ to part $b$, there is in the upper drawing a path from the box of $a$ to the box of $b$, or the two are the same box. The converse fails: there may be a path between the boxes with no path between the parts.
:::

::: demonstracao
Follow the path of the parts, one step at a time. Each step either stays in the same box, and nothing changes above, or switches boxes, and then the matching arrow exists. Joining the steps leads from the box of $a$ to the box of $b$.

For the converse, one example brings the claim down. Scales sends the weight to a part of Schedule, the "pickup record". Another part of Schedule, the "reminder", sends messages to Alerts. The record and the reminder do not talk. Above, you read Scales → Schedule → Alerts. Below, the weight never reaches Alerts.
:::

```svg alt="At the top, Scales to Schedule to Alerts; below, inside Schedule, record and reminder appear with no link between them" legenda="Follow the weight of the pickup. In the top drawing it seems to reach Alerts. Inside, it stops at the record. The X marks the link that does not exist."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="20" y="22" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">from outside: there is a path</text><rect x="16" y="34" width="100" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Scales</text><rect x="150" y="34" width="100" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Schedule</text><rect x="284" y="34" width="100" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="334" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Alerts</text><path d="M118 55H140" stroke="#a9b7c6" stroke-width="2.5"/><path d="M148 55l-10 -6v12z" fill="#a9b7c6"/><path d="M252 55H274" stroke="#a9b7c6" stroke-width="2.5"/><path d="M282 55l-10 -6v12z" fill="#a9b7c6"/><text x="20" y="112" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">from inside: there is not</text><rect x="16" y="150" width="80" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="56" y="177" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Scales</text><rect x="304" y="216" width="80" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="344" y="243" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Alerts</text><rect x="126" y="126" width="148" height="148" rx="8" fill="#1b1a12" stroke="#facc15" stroke-width="2"/><text x="200" y="148" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Schedule</text><rect x="142" y="156" width="116" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">record</text><rect x="142" y="222" width="116" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">reminder</text><path d="M98 174H132" stroke="#a9b7c6" stroke-width="2.5"/><path d="M140 174l-10 -6v12z" fill="#a9b7c6"/><path d="M260 240H294" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 240l-10 -6v12z" fill="#a9b7c6"/><path d="M186 202l28 12M214 202l-28 12" stroke="#fb8b8b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M98 174H140"/></circle></svg>
```

The practical use fits in two sentences. **If the complete drawing shows no path from A to B, there is no path.** That serves to say "the map service does not receive the resident's phone number". **If it shows one, there may be.** That does not prove that the data gets there, and it requires a look inside. Privacy audits tend to go wrong on both sides. The word "complete" carries weight: if an arrow was forgotten, the first sentence falls.

## Two sheets of the same system have to agree
Moving arrows up also serves to compare drawings. Suppose the co-operative has the container sheet and, for Schedule, a component sheet. Move up all the arrows on the inner sheet and put the result beside the outer one. There are three possible leftovers, and each asks a different question.

| What is left over | What it may be | Question |
|---|---|---|
| Arrow that exists below and not above | Omission on the outer sheet | "Since when has this talked to that?" |
| Arrow that exists above and not below | A link switched off, or an incomplete inner sheet | "Who still uses this?" |
| Name that appears on only one sheet | Inconsistent names | "Are they two things, or one with two names?" |

The first row is the most valuable. It catches for free a kind of defect that reading a single drawing does not, because the other drawing plays the part of the system. It also works between the container sheet and the context sheet, and between your drawing and the partner's. When Lúcia draws her side, the two arrows at the border should be the same arrow. Compare the sentences.

::: limite Agreeing is not being right
Two sheets copied from each other always agree, mistakes included. The comparison is worth something only when they were made from different sources: different people, or a person and a configuration file.
:::

## More detail helped, and only as far as it was measured
If words on arrows help, would more words help more? Ariadi Nugroho tested something close in his doctorate at Leiden University. There were 53 master's students and two models of the same library system, with 23 diagrams each. One had labels on the associations, real names on the messages, attributes and parameters. The other had almost none of that.

Those who received the detailed model got 75% of the questions right, against 67% [@nugroho2010, p. 88]. The difference is worth 0.58 of a standard deviation, by our calculation. The advantage in **speed** appeared in one test and was no longer clear in another, which took experience into account [@nugroho2010, p. 93-94].

In 2024 he and Michel Chaudron repeated the experiment with 23 master's students in Jakarta. Again, more right answers with detail, 64% against 52%, and no difference in speed [@nugroho2026, p. 1099-1100]. Putting the two together with weights for precision, the advantage is close to 10 percentage points, with a margin of 3 to 16. The combination is ours, and a plain one: two studies, the same author, the same material.

Notice **where** the groups parted. Those with the poor model went wrong for lack of a message parameter, by reading a fragment as the name of a class and by not knowing what a piece was for [@nugroho2010, p. 95-96]. Those are guessing errors. Detail helped when it answered a question that the person needed to ask.

And in real work? Nugroho also looked at an industrial system in Java. Classes whose messages had more detail in the diagram came out with fewer defects in the code [@nugroho2010, p. 138]. It would be a fine conclusion for this lesson. The same thesis reports that, in two other projects analysed later, the result was **not** repeated. The explanation offered is that those teams used diagrams in another way [@nugroho2010, p. 137]. Keep it as a clue, not as proof.

::: limite The right detail for whom?
The questions were about how to build the system, and those who answered studied computing. The 2026 paper cites a study with 11 people in which the model with **less** detail was slightly better for maintaining code [@nugroho2026, p. 1096]. A diagram for the board with 123 operations in its boxes would be a disaster that this experiment did not foresee, because it did not test it.
:::

## Splitting has a price too
Taking Route sums out of the drawing sends the reader to fetch it on another sheet. Stefan Zugal and colleagues describe the two forces at work when a model is split into levels. Hiding what does not matter **relieves** the reading. Forcing the person to go back and forth between the parts, and to join them in her head, **weighs on it** [@zugal2015, p. 9-11]. The earlier studies they gather range from a positive effect to a negative one. The paper itself is theoretical and asks for tests.

The rule that follows is the lesson's: **if the reader's question fits on one sheet, do not make her use two.** Lúcia wants to know how the pickup reaches the lorry. Route sums is not part of that question, and can leave at no cost. For the programmer who will work on the route, the answer would be different, and so would the drawing.

## The Nova Trilha drawing, before and after
```svg alt="Before: four identical boxes, with one arrow that has no text and another that says uses. After: App books a slot with Schedule, which saves the visit in Database, with a title, a date and a key" legenda="The top drawing is bad on purpose. Try to read each arrow as a sentence in both. What changed is what you can conclude, and almost nothing of the look."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><text x="20" y="22" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Before</text><rect x="16" y="36" width="88" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="60" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">App</text><rect x="212" y="36" width="80" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="252" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">Schedule</text><rect x="312" y="110" width="74" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="349" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">Database</text><rect x="120" y="110" width="120" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="180" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">Route sums</text><path d="M106 58H202" stroke="#a9b7c6" stroke-width="2.5"/><path d="M210 58l-10 -6v12z" fill="#a9b7c6"/><text x="158" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">books a slot</text><path d="M280 82L326 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M334 108l-11 0l5 -10z" fill="#a9b7c6"/><path d="M232 82L204 102" stroke="#a9b7c6" stroke-width="2.5"/><path d="M196 108l5 -10l6 8z" fill="#a9b7c6"/><text x="196" y="98" font-size="15" fill="#a9b7c6" text-anchor="end">uses</text><path d="M10 172H390" stroke="#33404f" stroke-width="2"/><text x="20" y="196" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">After</text><text x="20" y="218" font-size="15" fill="#e6edf3" text-anchor="start">Booking a pickup: containers, 12 March</text><rect x="12" y="234" width="62" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="43" y="263" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">App</text><rect x="158" y="234" width="84" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="263" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Schedule</text><path d="M306 238v38a41.0 8 0 0 0 82 0v-38" fill="#17202c" stroke="#34d399" stroke-width="2"/><ellipse cx="347.0" cy="238" rx="41.0" ry="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="347" y="266" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Database</text><path d="M76 258H148" stroke="#a9b7c6" stroke-width="2.5"/><path d="M156 258l-10 -6v12z" fill="#a9b7c6"/><text x="114" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">books</text><text x="114" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">a slot</text><path d="M244 258H296" stroke="#a9b7c6" stroke-width="2.5"/><path d="M304 258l-10 -6v12z" fill="#a9b7c6"/><text x="273" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">saves</text><text x="273" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">the visit</text><rect x="20" y="304" width="24" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="52" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">what runs</text><path d="M200 308v8a12.0 8 0 0 0 24 0v-8" fill="#17202c" stroke="#34d399" stroke-width="2"/><ellipse cx="212.0" cy="308" rx="12.0" ry="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="232" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">what stores</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M76 258H156"/></circle></svg>
```

The repair took four gestures. One box left. One arrow gained a verb. A key was born. And the title came to say what the sheet is and when it dates from. The colours are still the same.

::: exemplo The card that goes with the drawing
**Title.** Nova Trilha: containers of the pickup booking. **Date.** 12 March. **Owner.** Iraci.

**How to read it.** A rectangle is something that runs. A cylinder is something that stores. The tip shows who starts the conversation.

**What was left out.** The route sums, which are part of Schedule and have a drawing of their own. Payment to the members, which is another system.

**What we do not know.** Whether the App keeps pickups when there is no signal. We will check with the people who look after the app by Friday.

**Last outside reading.** Davi, from finance, on 11 March. He got stuck at the cylinder.
:::

The line "what we do not know" deserves a defence. A drawing with a written doubt looks less professional than a smooth one. It is also the only one of the two that Lúcia can trust, because it separates what was checked from what was assumed.

# quebre
## The part that the drawing did not show
On 2 April 2019, a fist-sized piece of metal broke off a strainer at a chemical plant in Crosby, Texas. The flammable gas that leaked out exploded. One worker died, two suffered serious burns, and at least 28 other people were injured [@csb2023, p. 8].

The federal agency that investigates chemical accidents published its report in 2023. It points to three problems: the emergency response, the lack of a way to close the valves from a distance and the evaluation of hazards [@csb2023, p. 9]. The third part is a story about a diagram.

The strainer was made of cast iron, a brittle material that industry standards forbid or advise against for that use. Plants like this one must gather a team to look for hazards, and the team works from the piping drawing. Follow the drawing over the years.

| When | What was done | What the drawing showed |
|---|---|---|
| September 2014 | First evaluation of the new system | No strainer on that stretch [@csb2023, p. 62] |
| May 2015 | Approval of the change | The same drawing, still with no strainer [@csb2023, p. 62] |
| October 2015 | Check before start-up | The checklist said that the piping was stainless steel [@csb2023, p. 63] |
| December 2015 | The strainer cracked and leaked. It was replaced with an identical one | Nothing changed [@csb2023, p. 63-64] |
| November 2018 | Evaluation redone, with eight people | The strainer appeared, marked as stainless steel [@csb2023, p. 64-65] |

First the drawing **omitted** the part. Then it showed it with an **incorrect fact**. The 2018 team had experienced people, and the person who ran the meeting had 42 years in the profession [@csb2023, p. 64]. The agency writes that someone reviewing that drawing would likely conclude that the strainer was steel [@csb2023, p. 65]. The reader was careful, and the paper misled her.

Now imagine this lesson's checker in front of such a drawing. It looks for mixed levels, vague texts and loose ends. A missing part leaves no loose end, and a wrong material is a complete sentence. **Nothing to say.** What would have found the error was something else: taking the drawing to the piping and looking, or listening to whoever replaced the strainer in 2015.

::: limite The drawing did not cause the explosion
The report concludes that the evaluations missed or misunderstood the hazard of the strainer, and that noticing it **might** have prevented the accident [@csb2023, p. 66]. There were other serious failures, and nobody knows what would have happened with a correct drawing. The case is about piping, not software. It is here because it is documented in a detail that software failures seldom receive.
:::

The rule for Nova Trilha is one more step in the script: **once a quarter, someone walks from the drawing to the system**. Open the list of what is running and cross out each item that has a box. Whatever is left on either side is an omission or a ghost.

## Two views on the same sheet, and one of them kept quiet
The second case is older and closer to ours, because the sheet held the answer. On 1 December 1974, a flight with 92 people was approaching Washington in bad weather. The crew was cleared to make the approach and went down to 1,800 feet, about 550 metres. The aircraft hit a mountain. Nobody survived [@ntsb1975, p. 1].

The crew was following an approach chart. Such charts carry two views of the same path: one from above, the **plan**, and one from the side, the **profile**. The profile showed the altitude of 1,800 feet. It applied only after a certain point. Before that, on the way in, the minimum was 3,400. That other number and the point itself were on the plan. On the published profile they did not appear [@ntsb1975, p. 14, 38].

The investigating agency concluded that the probable cause was the crew's decision to descend too soon, and that the decision resulted from unclear procedures between pilots and controllers. Among the contributing factors it listed the incomplete profile and the confusion, known for years, over what "cleared for the approach" meant [@ntsb1975, p. 40]. Those flying read "the way is clear". Those controlling meant "it is up to you now" [@ntsb1975, p. 23, 38].

Here, on a single sheet, are three of this lesson's defects. The profile had an **omission**. The two views were **inconsistent**. And the most important label in the conversation was **ambiguous**. The captain did notice the number 3,400 on the plan, and decided that it did not apply to the stretch they were on [@ntsb1975, p. 38].

The most instructive detail came earlier. Another crew had already made the same reading, on the same approach, and had got away with it. The captain said that he had looked at the profile, seen the 1,800 feet and overlooked the minimum for the stretch before [@ntsb1975, p. 23]. His company published a reminder for its own pilots and thought there was no need to alert the authority. Nor was there a formal channel for telling everyone about that kind of mistake [@ntsb1975, p. 23].

::: limite Not all the investigators agreed
The report carries dissenting votes on how much weight fell on the crew's decision and how much on the control of the flight [@ntsb1975, p. 47]. The plan held the information, and the agency wrote that it should have alerted the captain [@ntsb1975, p. 40]. An incomplete drawing seldom acts alone. It takes away one of the chances of noticing the error.
:::

Bring the three lessons to architecture. **If two views show the same piece, check that they say the same about it**, because the reader will look at only one. **When someone reads wrongly and nothing happens, treat it as a defect of the drawing**, repair it and tell the others. And **a label that the two ends understand in opposite ways is more dangerous than one that nobody understands.**

## The perfect verb on the wrong arrow
The program's third drawing, with the Database saving in Schedule, looks like a slip of attention. It is common for a reason: the hurry to satisfy the list. Someone who has to fill in twenty verbs before a review writes what sounds good. The list of vague texts rejects "uses". It accepts any specific lie.

It is the same road as in the first pass, one step up. There, the rule "every arrow has text" produced arrows with "uses". Here, the rule "no vague arrow" may produce invented verbs. The second result is **worse**, because the reader loses the sign that something is missing. A silent arrow asks for a question. "Saves the visit" closes the conversation.

Two precautions help. Let the rule accept an arrow with a question mark: "copies the register?" passes the review, and appears in the card's list of doubts. And draw two arrows by lot each month to check against the system. Two are too few to guarantee the drawing, and enough to stop people inventing.

## The repair that erases the quarrel
Imagine that two people on the team read the same arrow in opposite ways. One says that Schedule notifies the lorry. The other says that the lorry asks Schedule. To finish the drawing, someone writes "synchronises". Both accept it. The drawing is clean, and the disagreement leaves the room unresolved.

The vague label, in that case, was not laziness. It was a **peace agreement**. Swapping it for a precise verb reopens the conversation, and that is what the repair should do. Before choosing the word, ask the two people separately: "what happens at three in the afternoon when a pickup is cancelled?". If the answers do not match, the diagram has found a problem in the system, and not in the drawing.

## The drawing the room applauded
There is a defect no checklist catches, because the figure passes every question about style. This scene is a composite and fictional.

"At last, a beautiful drawing in this company", says Armando, who directs a street marathon with 9 thousand entrants. On the screen, the system for the race: fourteen boxes with gradients, slender icons, lines that never cross. Valquíria, hired for this, smiles. Twelve people clap. Someone asks for the high-resolution version for the sponsor.

The next day Zeca, who coordinates the medical tents, rings Mafalda, from the systems team. "I do not want to be a nuisance. If a runner collapses at kilometre 30 and the chip stops, who tells the ambulance? I could not find it in the drawing. It must be plain to see, everyone understood."

Mafalda had clapped too. She did not know either.

### Eleven cards
She calls no meeting. She goes round the other eleven people who were in the room, leaving out Valquíria, with a card and a question: *"looking at the figure, who tells the ambulance?"*. She asks for a written answer, with no conversation and no name.

| Answer on the card | People |
|---|---|
| The timing system | 4 |
| I do not know | 3 |
| The runner's app | 2 |
| The medical post | 1 |
| The control room | 1 |

Eight people answered with some certainty, and gave four different answers. Three admitted on paper that they did not know. In the room, nobody had. The true answer was worse: **nobody told it**. The timing system noticed the stopped chip and showed a yellow dot on a panel that was not in the drawing, and that nobody watched after midday.

### Why twelve people kept quiet
Each one saw eleven clapping and concluded that the doubt was theirs alone. James Westphal and Michael Bednar found something similar in a more expensive place, boards of directors. In medium-sized companies in the United States that were doing badly, outside directors tended to **underestimate how far their colleagues shared their concern** about the strategy. They spoke less, and the strategy went on [@westphal2005]. The name for this is pluralistic ignorance. We read the abstract. A board is not a marathon meeting, and the likeness is our reading.

There is a simpler explanation, and it deserves to come along: the figure seemed to account for everything, and we only discover that we do not understand a mechanism when we try to explain it. That result is told in [aula:docdesenho]. The card mixes both remedies. It makes people explain, and shows each one that they are not alone.

### Tell whom?
The interests are less opposed than they look. **Valquíria** delivered what she was asked for: a piece for the sponsor. Nobody mentioned an ambulance to her. Her name is in the footer, and her next contract depends on the reputation of this one. **Armando** needs the sponsor to feel safe, and clapping in public ties him to the drawing. **Zeca** answers for people lying on the tarmac, and has already apologised for asking.

Mafalda thinks of sending the table to the group. It is quick, and exposes Valquíria in front of those who applauded her. She thinks of speaking to her in private and asking for one more arrow. That is kind, and what is missing is not an arrow: it is someone watching the panel. A discreet correction would leave the hole in the race and cover the one on paper.

She does both things, in order. First, that same morning, she tells Armando and Zeca what she found out about the panel, because it concerns people's safety and does not wait for tact. Then she goes to Valquíria: "Your figure works for the sponsor, and I would use it that way. For race day we need another sheet. Could you help me with the key, and Zeca with the rescue path?".

Valquíria turns cold. She asks who complained. Mafalda tells the truth: "eleven people answered, I would have got it wrong too, and I will not say who wrote what". The new sheet has six boxes, a white background and the name of the person on duty beside the panel. It is ugly. It is taped up in every tent.

What was lost: a friendship that was starting with Valquíria, and the single version. There are now two figures to keep in agreement. In the footer of the beautiful one, Mafalda wrote: *"for presentation; on race day the sheet in the tents applies"*.

**One step up.** When a figure is highly praised, a principal asks someone to use it there and then to tell a bad case from beginning to end. Armando has another lesson, and it fits in ten seconds. **He spoke first.** After "at last", to disagree about the beauty was to disagree with him, and to say "I did not follow" was to confess. Whoever is in charge can hold back the praise until two questions have been heard. It is usually their silence, and not the invitation to speak, that opens the room. The weight of the boss's opinion is in [aula:hippo].

::: exercicio The question on the card
A director praised the new diagram of a charity's donation system. You think hardly anyone understood it, and you are not sure. Write the question you would put on the card, whom you would give it to and what you would say to the person who drew it, before handing the cards out. Up to six sentences.
:::
::: solucao
Question: "On what day does a donation made on Saturday appear to the treasurer, and what does it pass through?". I give it to those who use the result, those who deal with donors and those who run the system, with no name on the card. To the person who drew it: "The figure was well received, and I want to know whether it answers the treasurer's doubt. I am going to ask eight people, in writing, and I will show you the answers first. If they get it wrong, it may be the figure, the question or the system. Would you like to change any word in the question?"

**Marking, from 0 to 5.** The question asks for a path or a consequence, not an opinion (2). The answers are written and unnamed (1). The person who drew it knows beforehand and sees the answers first (1). Admits that your own suspicion may be wrong (1). "Did everyone understand?" scores zero on the first item.
:::

## The model so detailed that nobody opened it
The opposite of the co-operative's defect has been documented too. Adriana Lopes Damian and colleagues followed a team of 14 people who were rebuilding a bulletin system for military organisations. The team had use case descriptions and drawn screens. The risks of misunderstanding were concentrated in the use cases, for two reasons: outdated information and **too much** information [@damian2021b, p. 11].

One person on the team said that the volume of detail created differences that did not affect how things worked, and that the screens settled her doubts. The analyst who wrote the documents supposed that he had put so much into the screens that the team stopped consulting the rest [@damian2021b, p. 11]. It is a single team, studied when the work was already near its end.

Detail has two costs: someone has to read it, and someone has to keep it true. The second cost grows every month. A diagram with twenty precise verbs, three of them out of date, misleads more than one with five verbs that are current.

## What if the best repair is a paragraph?
This lesson assumes that the diagram is worth repairing. The assumption deserves a test, and there is one. Heijstek expected to show, with the 47 people, that diagrams communicate architecture better than text. The experiment did not confirm it. With the fuller diagram, people got 7.35 of 12 questions right on average. With the fuller text, 7.70 [@heijstek2012, p. 118-120]. The difference may be chance. Even on questions about who connects to whom, a drawing's natural ground, the diagram did not win [@heijstek2012, p. 122].

The greater discomfort lies in another line. People who preferred diagrams answered faster and rated the diagram higher than it deserved. The author speaks of false confidence [@heijstek2012, p. 121-122].

The drawings in the study were clean: the researchers had corrected the ambiguities beforehand. In other words, a **good** diagram drew level with a good text. A diagram with silent arrows starts behind. If three sentences explain the co-operative, write the three sentences, and use the drawing for what they say badly, such as the view of the whole. People in the study looked at the diagram first on most questions [@heijstek2012, p. 122]. It serves as the front door, and the text beside it has to tell the same story.

## Asking a machine to read the drawing
You can send the figure to a language model that sees images and ask what is wrong. Does it help? Shuyin Ouyang and colleagues gathered 154 architecture diagrams and 2,431 questions and tested eleven models. The best got 70% right. The worst, 18% [@ouyang2026, p. 1].

The pattern of the errors matters more than the score. Reading the text written on an arrow was among the easiest tasks. Finding out **which** relation carries a certain text, or which box an attribute belongs to, was among the hardest [@ouyang2026, p. 5]. Accuracy fell in almost every model as the drawing grew. In the best one, it went from 76% on the smallest to 65% on the largest [@ouyang2026, p. 5].

On another front, Jie Liang and colleagues asked models to repair class diagrams that the models themselves had generated, in three cases. Unused classes and cycles were all corrected. Among the wrong or forgotten links, repair reached 46% [@liang2026, p. 1]. These papers have not yet been peer reviewed, and the models change fast.

Both results point to the same place. The machine does well with what is written and stumbles over what joins one thing to another, which is where the meaning lives. Use it for a task in which its mistakes are cheap: "write each arrow as a sentence". Then read the sentences aloud. If one sounds absurd, either the machine misread or the drawing is bad. In both cases you have gained a question.

## Who pays for clarity, and who pays for the lack of it
**Whoever joined yesterday.** The team at the European manufacturer reported that depending on what is only in people's heads lengthens the arrival of newcomers and raises the risk of error [@latifaj2026, p. 3]. The silent drawing charges the person with the least power to complain.

**Whoever works in another language.** In the experiment with 47 people, the trait that weighed most on the number of right answers was the distance between the person's mother tongue and the English of the materials. The greater the distance, the fewer the right answers, even with diagrams on the table [@heijstek2012, p. 126, 130]. A drawing is not a universal language. Short, common verbs help more than acronyms.

**The outside reader.** Davi stopped his own work to point at a cylinder. If the same friendly person is called every month, clarity becomes someone's invisible work. Take turns, put her name on the card and say thank you with the correction made.

**Whoever drew it.** Hearing a flawed drawing read aloud in front of the team can be humiliating. The rule is to talk about the paper: "this arrow does not tell me", and not "you did not say". A team that laughs at the first bad drawing receives, the next month, no drawing at all.

## Who has the right to touch it
A diagram with a single owner stops being corrected when that person goes on holiday. A diagram with no owner gets six colours and three conventions in a month. Both situations end in the same unreadable sheet.

The arrangement we propose is the lesson's: **anyone may mark a defect, and one person answers for the next version.** Marking is cheap and needs no permission. A question mark beside the arrow, with a name and a date, is enough. Answering means accepting, declining with a reason or admitting that nobody knows. The deadline fits on the card.

The separation protects both ways. A newcomer can point at the silent arrow without seeming to accuse anyone. The person who answers for the drawing does not have to defend every stroke in the corridor. And the list of open marks shows, better than any quality score, in which part of the system the team does not yet understand itself.

## When not to repair
- **The drawing belongs to a conversation that is over.** A third of the sketches in the survey lasted a day at most [@baltes2014, p. 6]. Photograph it if you like, write "draft" and let it go.
- **The system has changed more than the drawing.** If half the boxes are off, start from a blank sheet and from what is running.
- **The question is a list.** "Which services exist and who looks after them?" is answered with a table, which can be sorted and searched.
- **The argument is about names.** If each team calls a different thing "customer", the drawing will inherit the confusion. First, [aula:glossario].
- **Nobody will maintain it.** A handsome, abandoned drawing becomes the stainless steel strainer. Better an expiry date in the corner.

# agora
## Exercises, from the verb to the proof
::: exercicio Verb, object and consequence
Rewrite each label so that an outsider knows what is different afterwards. If information is missing, write the question you would ask.
(a) Portal → Payments: "integrates".
(b) Stock → Shop: "data".
(c) Enrolment → Library: "synchronises students".
(d) Sensor → Panel: "MQTT".
(e) Schedule → Audit: "records".
:::

::: solucao
(a) What passes is missing. Question: "does the Portal charge, look up a charge or receive the confirmation?". If it charges: "asks for a charge". (b) "sends quantity available", if Stock is the one that starts. The arrow may also be reversed: perhaps the Shop looks it up. (c) Question: "who wins if the library corrects a name?". If only Enrolment rules: "copies the student register every night". (d) That is the protocol. "sends temperature (MQTT)". (e) Almost good: the object is missing. "records a change of slot".

The marker accepts different answers, as long as each is a complete sentence and says what changes. An answer that swaps "integrates" for "connects" does not solve it.
:::

::: exercicio Find the double box
A diagram has the boxes Shop, Basket, Payments, Shop database and Orders table. The Basket is a component of the Shop. The Orders table is in the Shop database. The team estimates 10 hours a month to look after each box, and reads a total of 50 in the drawing. (a) Which pairs break the rule on double counting? (b) What is the correct total, if the 10 hours of each large box already include what is inside it? (c) What is lost by removing the two smaller ones?
:::

::: solucao
(a) Shop and Basket, Shop database and Orders table. (b) Three boxes that do not contain one another are left: 30 hours. The drawing inflated the sum by 20. (c) The information that the Basket and the table exist is lost. If someone needs it, there are two honest ways out: draw them **inside** the large boxes, or make a component sheet for the Shop.
:::

::: exercicio How many readings?
A drawing has four arrows. Two are silent, and the reader admits three relations for each. One says "uses", with the same three. The last says "sends invoice", but has no tip: it is a line. (a) How many systems fit on the sheet? (b) You have time to repair only one arrow. Which one reduces the number most? (c) Why may the answer to (b) be the wrong one in real life?
:::

::: solucao
(a) $3 \times 3 \times 3 \times 2 = 54$. The line with no tip allows two directions. (b) Any of the first three divides the total by 3 and leaves 18. The line divides it by 2 and leaves 27. (c) The count treats all mistakes as equal. If reversing who sends the invoice makes the company pay instead of being paid, the line comes first. The number of readings measures doubt, not loss.
:::

::: exercicio The path that does not exist
In the container drawing you read: Register → Reports → External supplier. The data protection officer asks: "does people's identity number reach the supplier?". (a) Is the drawing enough to say yes? (b) And if there were no path at all between Register and Supplier? (c) What two questions would you ask the people who look after Reports?
:::

::: solucao
(a) No. The path between the boxes may join two parts of Reports that do not talk to each other. (b) If the drawing were complete, the answer would be no. The theorem guarantees that a path between parts shows up as a path between boxes. The condition "complete" has to be checked, not assumed. (c) "Which part of Reports receives the identity number?" and "what exactly goes into the file for the supplier, field by field?".

A common mistake is to answer (a) with "yes, to be safe". Caution is good for the investigation and bad for the record. Write "possible, being verified".
:::

::: exercicio The average misleads whoever plans the review
Half the defects in a drawing are seen by 90% of people, and the other half by 10%. (a) What proportion does one person find, on average? (b) What proportion do two people find, on average, and what would the simple sum promise? (c) How many people are needed to find, on average, at least half of the hard defects?
:::

::: solucao
(a) $(0.9 + 0.1)/2 = 50\%$. (b) The plain ones escape with chance $0.01$, and the hard ones with $0.81$. So $(0.99 + 0.19)/2 = 59\%$ are seen. The simple sum would give $1 - 0.5^2 = 75\%$. (c) We want $1 - 0.9^k \ge 0.5$, or $k \ge \ln 0.5 / \ln 0.9 \approx 6.6$. That is seven people. It is a lot for one sheet. It is cheaper to give one person the specific task of looking for that kind of defect.
:::

::: exercicio When the upper arrow invents no paths
Consider the operation of moving arrows up a level. Prove: if, in each box, any part that receives an arrow from outside reaches every part that sends arrows out, then every path between different boxes in the upper drawing corresponds to a path between parts below.
:::

::: solucao
Take a path of boxes $A_0 \to A_1 \to \dots \to A_n$. Each upper arrow comes from some lower arrow: there are $s_i$ in $A_i$ and $e_{i+1}$ in $A_{i+1}$ with $s_i \to e_{i+1}$, for $i = 0, \dots, n-1$. Start at $s_0$ and arrive at $e_1$. In $A_1$, the part $e_1$ receives an arrow from outside, and $s_1$ sends one out. By the hypothesis, there is a path from $e_1$ to $s_1$. From $s_1$ you pass to $e_2$, and so on, up to $e_n$, in $A_n$. Joining the stretches gives a path from a part of $A_0$ to a part of $A_n$.

The hypothesis describes a **cohesive** box, in which everything that comes in may influence everything that goes out. A Schedule that mixes record and reminder, with no link between them, fails the hypothesis. The upper drawing becomes less reliable precisely in the boxes that do too many things.
:::

## A qualifying case: the Jatobá network diagram
The Jatobá network, which is fictional, links eleven human milk banks. In three days, an auditor from the health department will use the container diagram to decide whether the tracing of milk, from donor to baby, is reliable. The drawing has eleven boxes, fourteen arrows and a date two years old.

What is known:

- The arrow between **Register** and **Laboratory** says "synchronises". Célia, who programs, states that the Register sends the data at night. Last week's logs show calls in both directions, during the day. The old document says that the Laboratory fetches it.
- The box **Expiry sums** appears as a container. Bento, from operations, says that it "used to be a service, and today nobody knows".
- There is a **spreadsheet** in which three banks note transfers of bottles. It is not in the drawing. The coordinator asks for it not to appear: "it will look improvised".
- A language model generated a new version from the code. It has 34 boxes, does not include the spreadsheet and shows Expiry sums inside the Laboratory.
- One person is available for six hours in all.

::: exercicio What do you deliver in three days?
Write: (1) the order of what you would do in the six hours and what you would leave undone; (2) what you would write on the arrow between Register and Laboratory if the doubt is not resolved; (3) what you would say to the coordinator about the spreadsheet; (4) what use you would make of the generated drawing; (5) a situation in which your choice would be wrong.
:::

::: solucao
There is more than one defensible answer. One of them:

**1.** One hour to read the drawing aloud with someone who does not know it and with Bento. Two to follow **one real bottle** from donor to baby, beside the people who operate, noting where it goes. That is what the auditor will want to know, and the shortest way to find omissions. One for the Register arrow. One to redraw only the bottle's path, with six or seven boxes. One for the final reading and the card. What does not touch tracing goes unrepaired: the large drawing is attached, with the old date and the notice "not reviewed".

**2.** "exchanges donor data; direction and time being verified", with the date when the answer will come. The logs prove that there is conversation in both directions. They do not prove who starts each one, nor what for. Writing Célia's version would swap an ambiguity for a possible incorrect fact.

**3.** That the spreadsheet **has** to appear. Tracing with a stretch outside the drawing is exactly what the auditor is looking for, and she may come across the spreadsheet in any of the three banks. The argument for the coordinator: drawn, it is a known risk with a plan. Omitted, it is a concealment. If the order is to omit it, the person drawing should refuse to sign the card and say why, in writing.

**4.** Use it as a checklist against omissions, not as the deliverable. The position of Expiry sums inside the Laboratory is a good clue, to be confirmed with Bento. The absence of the spreadsheet shows the limit: the code does not know what people do by hand.

**5.** If the auditor wants to assess the security of the whole network, and not the tracing, a sheet with seven boxes would hide systems she needs to see. Asking her what the decision is, before anything else, costs a phone call.

**Marking criteria.** *Sufficient:* separates what is silent from what is wrong, and does not invent a verb to finish the arrow. *Good:* starts from the bottle's path, and not from the order of the boxes, and explains what was left undone. *Excellent:* treats the coordinator's request as an ethical question with consequences for the patient, uses the generated drawing as partial evidence and recognises that the logs do not settle who starts. *Insufficient:* redraws the eleven boxes, "updates" the date with no checking or leaves the spreadsheet out in silence.
:::

## A small piece of research that you can do
**Question.** Does swapping vague labels for verbs with an object reduce wrong conclusions in a container diagram, or does it only make it look better?

**Method.** Use a fictional system with six boxes and seven arrows. Make two versions that change **only** the labels: vague or specific. Assign each participant a version at random. Ask them to answer eight statements with "true", "false" or "the drawing does not say". Include four that the vague version does not allow anyone to answer. Ask for a clarity score too.

**Data.** The main one is the proportion of "true" or "false" answers when the right one was "the drawing does not say". It measures guessing, which is the harm in this lesson. The secondary one is the gap between the clarity score and the right answers.

**Size.** To tell 55% from 75% of people who guess at least once, with an 80% chance of noticing the difference and a 5% false alarm, you need about 90 people per version. With twenty per group, the result serves as a pilot, not as an answer.

**Threats to validity.** People given the option "the drawing does not say" become more suspicious than at work. Specific verbs are also longer, and length may help by itself: include a third version with long, empty labels. Computing students read diagrams one way, and customers another.

**What would change the conclusion.** If people mark "the drawing does not say" when faced with "uses", the vague label misleads less than this lesson assumes. Its problem would be delay, and the advice would be milder.

# lembrar
## What is firm, what is likely and what is a bet
**Firm.** An arrow with no text and an arrow with "uses" rule out no reading. A box drawn beside the one that contains it is counted twice. The summary drawing may show a path that does not exist. Those three claims can be demonstrated.

**Likely.** Arrows make the reader look for a story of how things work. Labels with a verb and an object seem less ambiguous. Real labels and names improve the answers of people who will build. A person alone misses a good part of the defects. There are experiments for each, almost all with students and with drawings that are neighbours of ours, and not with container diagrams.

**A bet.** That repairing the levels and verbs of a C4 diagram leads to better decisions. We found no study that measures it. Nor did this search turn up an experiment that changes **only** the mixed level and keeps the rest. The rule rests on the argument about double counting, and not on measurement.

## Three discussions that go on
**A checklist or reflection?** The C4 model's list asks whether each thing is present. Adriana Damian, Clarisse de Souza and Tayana Conte took another road. Their directives, created in Damian's doctorate at the Federal University of Amazonas, ask the person drawing to think about who will consume the drawing: tell the truth, say what is necessary and no more, say it in order, say it clearly [@damian2021b, p. 4]. The group evaluated them with 105 participants from industry and universities and reports fewer defects born of misunderstanding [@damian2021]. The evaluators were the authors themselves, and the abstract does not give the size of the effect. The two approaches complete each other: the list is good for whoever reviews, and reflection for whoever has yet to draw.

**Draw or generate?** A diagram taken from the system does not omit what is running. Nor does it know why each link exists. The proposal by Latifaj and colleagues sits in between: the person keeps drawing in the usual tool, and the program warns, without blocking, about elements with no type, with no label or loose [@latifaj2026, p. 3-5]. The generated drawing is better against omission. The hand-made one is better against ambiguity. A team that has both can compare one with the other, and the difference is the work list.

**Rigour from the start or only at the end?** Demanding a key from a whiteboard scribble kills the conversation. Letting the scribble become a document with no repair misleads the partner. The trigger we propose is the journey: **when the drawing leaves the room where it was born, it has to go through the reading.** It is the lesson's criterion, taken from the observation that problems appear outside the original setting [@latifaj2026, p. 1].

## Open questions and how to investigate each one
**Does the mixed level change the conclusions?** *Method:* the same system in two versions, with and without a component among the containers, at random. *Data:* how many machines, teams and contracts the person says there are. *Threat:* people who know the C4 model distrust the odd box and correct it in their heads. *Would change the conclusion:* no difference in the counts, a sign that people resolve the mixture by themselves.

**Does an arrow with a question mark produce questions or discredit?** *Method:* send real teams drawings with doubts written down or hidden. *Data:* number of questions and a trust score for the document. *Threat:* the first time, novelty draws attention. *Would change the conclusion:* less trust and no extra question. The card with "we do not know" would have to be rethought.

**For how long does the outside reader stay outside?** *Method:* the same person reads a new version each month, for six months, and each month a first-timer reads it too. *Data:* planted defects that each one finds. *Threat:* the person learns the tricks of whoever plants them. *Would change the conclusion:* if the veteran does not get worse, taking turns loses its attention argument, and only the fairness one remains.

## A sheet for Monday
1. Choose the diagram that travels most. It may be the one that goes to suppliers or the one on the welcome page.
2. Read the title aloud. Does it give the type, the subject and the date?
3. Look for a box that is inside another and appears beside it. Remove it, or draw the containment. Move its arrows up.
4. List what is running and compare it with the boxes. Note what is left over on both sides.
5. Decide what the arrow tip means and write it in the key.
6. Turn each arrow into a sentence with a verb and an object. Where you do not know, put a question mark.
7. Ask two people to read it: one who has never seen the system and one who operates it. Stay silent.
8. Write on the card what was left out, what is not known and who read it last.
9. Put in the calendar the drawing's next walk to the system.

**If you are the one receiving the drawing.** Give back sentences. "I understood that Schedule saves the visit and notifies the driver. Is that it?" A wrong sentence shows the defect better than "it is confusing", and costs the person who drew it less.
