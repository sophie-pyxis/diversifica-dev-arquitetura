# ideia
## A proposal is the same promise written in four languages
Paco wrote "waves, with a copy to the old one" in the decision. In the drawing, that became a dashed arrow. In the plan, a check every day. On the security sheet it became nothing, and it should have: someone needs permission to write to the old system. Four sheets, one promise, and one of the translations was never made.

The lessons in this level teach each language with its own grammar. [aula:adr] teaches how to say why. [aula:c4cont], how to say who talks to whom. [aula:strangler], how to say in what order. A panel reads all four at once, and the hard questions almost always fall **between** them.

::: definicao Thread
A **thread** is a statement that has to appear on more than one sheet of the proposal: "the new one owns the data", "the old one receives a copy until June", "nobody deletes an enrolment". The thread is **whole** when every sheet that depends on it says it, and they all say the same. It is **broken** when one stays silent or contradicts another.
:::

The name is this lesson's own. It gives you a new way to review. Instead of rereading the lesson on decisions and then the one on drawings, take a sentence from one sheet and write the same sentence on the other three, from memory. Where you get stuck, there lies the lesson that was missing.

```svg alt="Four sheets joined by a yellow thread; the first three have one sentence each, and security is empty, with a dashed link" legenda="Follow the thread down. The same promise changes form on each sheet. On the last, the permission to write to the old system is missing."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">one promise, four sheets</text><rect x="14" y="44" width="124" height="40" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="76" y="69" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">Decision</text><path d="M138 64H168" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="176" y="69" font-size="15" fill="#e6edf3" text-anchor="start">waves, copying to the old one</text><rect x="14" y="96" width="124" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="76" y="121" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Drawing</text><path d="M138 116H168" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="176" y="121" font-size="15" fill="#e6edf3" text-anchor="start">dashed arrow to the old one</text><rect x="14" y="148" width="124" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="76" y="173" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Migration</text><path d="M138 168H168" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="176" y="173" font-size="15" fill="#e6edf3" text-anchor="start">a check every day</text><rect x="14" y="200" width="124" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="76" y="225" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Security</text><path d="M138 220H168" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 7"/><text x="176" y="225" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">nobody wrote it</text><path d="M153 64V220" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 0"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M153 64V168"/></circle><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">the yellow line is the thread; its end is broken</text></svg>
```

## Why translating is the hard part
Shaaron Ainsworth and Nicolas Van Labeke study how people learn from several representations of the same subject: a text, a graph, an equation. Each has a difficulty of its own. One task appears only when there is more than one, and that is understanding **the relation between them**. According to the authors, a very large number of studies observed that learners find this translation difficult. Integrating different formats is, in many fields, a mark of someone who has already mastered the subject [@ainsworth2002, p. 4].

The paper is about science at school, and not about architecture. The likeness to our own table is too strong to ignore, and it is this lesson's reading. A beginner reads the ADR and understands it. Reads the drawing and understands it. Ask "which arrow in the drawing is this sentence of the ADR?" and silence follows.

This has a consequence for studying. If you review each block separately and get everything right, you have practised four languages and no translation.

## What each sheet can say, and what it has no way of saying
| Sheet | Says well | Has no place to say |
|---|---|---|
| Decision | The reason, what was turned down, the price | What happens when the network drops halfway |
| Drawing | Who talks to whom, which way an error travels | When the arrow ceases to exist |
| Migration | The order, the limit, the way back | Why we accept two systems |
| Security and real time | Who may, how fast, what is lost | Whether the person who may still works here |

The last column explains why the sheets look complete to whoever wrote them. Paco's ADR does not say what happens when the copy fails because **an ADR has no field for that**. The drawing does not show that the dashed arrow ends in June because arrows have no expiry date. The silence belongs to the format, and the writer does not feel it as a gap.

## Which blocks the level has, and which pairs nobody practises
The map divides the level into six: decide, draw, styles, integrate, modernise, and security with real time. Six blocks make fifteen pairs. The lessons build the most natural bridges, such as deciding with drawing. Almost nobody reviews *styles with security* or *drawing with modernising*.

The exercises in this lesson were put together to pass through all fifteen. Each one crosses three blocks, and the "Line by line" part proves that six would be enough. There are twelve, so that each pair appears at least twice, in different cases.

## What this review leaves to its sisters
[aula:revisao14] brings the calendar and the research on recalling instead of rereading. [aula:revisao13] teaches you to read your own notebook of mistakes. [aula:revisao17] shows sound lessons that clash because of their premises. [aula:revisao18] classifies the mistake and chooses the repair. None of that comes back here.

One of their questions, though, has a useful answer for anyone reviewing architecture: **does drawing help you learn?** It depends on whether the text is open or closed. Garrett O'Day and Jeffrey Karpicke gave texts to students. Some built a concept map with the text beside them. Others closed the text and wrote what they remembered. A week later, on inference questions, those who had recalled got 84% right, and those who had drawn while looking, 65%. Doing both took longer and did not beat recalling [@oday2021, p. 994].

An earlier study from the same laboratory, reported in that article, completes the answer. With the text **closed**, both building the map and writing paragraphs helped people remember a week later, compared with the same tasks done with the text open [@oday2021, p. 987]. What teaches is searching your memory; the form is up to you. For architecture, that frees the pencil and shuts the folder: redrawing the containers of your last proposal without looking is real review. Making a clean copy with the original alongside is handwriting practice.

# imagine
The rehearsal that starts at bar 40 gets the main point right: coming in halfway is a skill, and you only train it by coming in halfway.

The picture hides a piece that explains this lesson. The musicians in an orchestra do not have the whole work on their stands. Each has **their own part**: the flute sees the flute, with numbered rests. Only the conductor has the **score**, the large sheet on which all the parts appear lined up, bar by bar. A flautist can play her part without a mistake and come in one bar before the oboe.

The sheets of a proposal are parts. The score is almost always missing. This lesson's table of threads is an attempt to write it, with one row per promise and one column per sheet.

The picture misleads as well. In the orchestra, the composer wrote the score first and drew the parts from it. In a project, the parts are born first, written by different people in different weeks, and the score has to be rebuilt. That is why it brings surprises. A conductor who reads the score for the first time at the concert is in the panel's position when it receives your proposal.

# preveja
## Four people reading everything, or one question each?
The school has four people to review the proposal. There are two ways: all four read everything carefully, or each receives a role, such as the person who will test, the person who will build and the person who will use it. Which group finds more problems? Write down your bet.

Victor Basili and colleagues tested the idea with professionals who developed software for the United States space agency. In perspective-based reading, each person does more than read in a role: they **produce** something. The tester writes test cases, the builder sketches a design, the user writes a piece of the manual [@basili1996, p. 5 of the manuscript]. The lists were then added up in simulated teams of three.

```svg alt="Four pairs of bars: 44 and 53%; 30 and 31%; 48 and 62%; 79 and 85%" legenda="Each pair is a run and a kind of document, in Basili and colleagues. The teams were put together in the analysis, by adding up individual readings."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">defects found by teams of three</text><text x="14" y="74" font-size="15" fill="#e6edf3" text-anchor="start">1st, generic</text><rect x="128" y="48" width="93.03" height="17" rx="4" fill="#94a3b8" /><text x="229.03" y="62" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">44%</text><rect x="128" y="69" width="111.09" height="17" rx="4" fill="#34d399" /><text x="247.09" y="83" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">53%</text><text x="14" y="130" font-size="15" fill="#e6edf3" text-anchor="start">1st, agency</text><rect x="128" y="104" width="63.21" height="17" rx="4" fill="#94a3b8" /><text x="199.21" y="118" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">30%</text><rect x="128" y="125" width="65.73" height="17" rx="4" fill="#34d399" /><text x="201.73" y="139" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">31%</text><text x="14" y="186" font-size="15" fill="#e6edf3" text-anchor="start">2nd, generic</text><rect x="128" y="160" width="101.22" height="17" rx="4" fill="#94a3b8" /><text x="237.22" y="174" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">48%</text><rect x="128" y="181" width="131.04" height="17" rx="4" fill="#34d399" /><text x="267.04" y="195" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">62%</text><text x="14" y="242" font-size="15" fill="#e6edf3" text-anchor="start">2nd, agency</text><rect x="128" y="216" width="166.53" height="17" rx="4" fill="#94a3b8" /><text x="302.53" y="230" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">79%</text><rect x="128" y="237" width="179.13" height="17" rx="4" fill="#34d399" /><text x="315.13" y="251" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">85%</text><rect x="60" y="280" width="16" height="14" rx="4" fill="#94a3b8" /><text x="82" y="293" font-size="15" fill="#94a3b8" text-anchor="start">usual reading</text><rect x="206" y="280" width="16" height="14" rx="4" fill="#34d399" /><text x="228" y="293" font-size="15" fill="#34d399" text-anchor="start">by perspective</text></svg>
```

In all four comparisons, the teams reading by perspective found more. In the two from the 1995 run, the difference passed the authors' statistical test at the usual level [@basili1996, p. 16-17 of the manuscript]. In the second, with the agency's own documents in the first run, it was next to nothing.

Before you adopt it, read the person who added up the studies later. Marcus Ciolkowski brought the available experiments together in a quantitative analysis. Reading by perspective beat reading without a method. **It lost to the checklist.** And there were strong signs that the result depended on who was doing the research [@ciolkowski2009]. We read the abstract.

What is left for your review? Reading "carefully" is the worst of the three. A short list of questions works at least as well as a role. And the part of Basili's idea that this lesson uses is the one people copy least: **producing something from the sheet**. Whoever reads the decision and draws the arrow finds out whether the sentence held enough information to be drawn.

## Does a card on the table change the conversation?
You hand a team a pack of cards with words on them: assumption, risk, constraint, trade-off, option, problem. Nothing else. Does it help?

Antony Tang and colleagues did this with twelve teams of students, six of them with the cards, and also compared five teams of professionals. With cards, the student teams analysed more assumptions, more risks and more trade-offs, and gave the problem more structure. **Two things did not clearly change: the analysis of constraints and the generation of options** [@tang2018, p. 29]. Among professionals the tendency was similar, with too few teams for a test. The teams with cards used almost 20% more time on average, a difference the authors' test cannot tell apart from chance. They also had three scheduled pauses for reflection [@tang2018, p. 28 and 34]. Part of the gain may come from the pause, and not from the card.

The result that did not appear is the most useful. A reminder makes people think harder about what is already on the table. It does not put there the option nobody brought, or the constraint nobody mentioned. For those two you need another person or another document. Dirce asked "why do we not switch everything in the holidays?" without any card: she **was** the card.

An earlier study by the same group shows the other limit. With reflective questions asked by the teachers, the teams' discussion improved, but only when they had some knowledge of the subject. Those who did not know the domain could not bring relevant information, however good the question [@razavian2016, p. 29 and 31 of the report]. A mixed review assumes the first visit has been made. If everything looks new, go back to the lesson in that block.

## How much can a 10% wave see?
The school's sheet says that the first wave, with 100 enrolments, had no errors. The limit is 0.5%. Suppose that on that day the new system already had the defect that will show up later, with 1.1% of errors. What was the chance that the first wave would pass all the same? Think of a number before going on. The answer is in the next part, and it changes how you read the whole plan.

# rodar
## The school's score, with one thread per row
For each thread, the program keeps what each sheet says. `None` means that the sheet is silent. The phrases come from the short part and from what the panel found out by reading aloud.

```python rodar
SHEETS = ("decision", "drawing", "migration", "security")
THREADS = {
    "copy to the old one": ("six months", "dashed", "daily", None),
    "who owns the data": ("the new", "two arrows", "the new", "the new"),
    "notice to the family": (None, "no verb", None, None),
    "deleting enrolments": (None, None, None, "allowed"),
    "end date": ("six months", None, "a month after", None),
}


def missing_from(said):
    return [s for s, text in zip(SHEETS, said) if text is None]


print("thread                 said in  missing from")
for name, said in THREADS.items():
    missing = missing_from(said)
    where = ", ".join(missing) or "none"
    print(f"{name:22} {4 - len(missing)} of 4   {where}")
```

Read the middle column with suspicion. "Who owns the data" appears on all four sheets and is the **most dangerous** thread on the list. Three say "the new". The drawing shows two arrows going into the same place, which means two owners. The program counts presence, and not agreement. A person has to read the row.

The second finding is in the last row. "Six months" and "a month after the last wave" are two dates for the same ending. They may coincide. If the last wave runs late, they stop coinciding, and someone will have promised the director that the old system dies in June while the plan says August.

The other three threads are silences. The notice to the family exists only as an arrow with no verb: nobody decided it, nobody planned it and nobody gave permission to send it. The delete permission exists only on the security sheet: no decision asked for it.

Notice the cost. The panel took a meeting to find this. The score takes twenty minutes, and the people who fill it in are the ones who wrote the sheets.

## What the three waves could see
The second program answers the prediction. It works out the chance that each wave stays within the limit, depending on the system's true error rate. It assumes that enrolments go wrong independently, with the same chance.

```python rodar
from math import comb

LIMIT = 0.005
WAVES = (100, 400, 1000)


def passes(n, error):
    """chance that a wave of n cases stays within the limit"""
    allowed = int(n * LIMIT)
    return sum(comb(n, k) * error**k * (1 - error) ** (n - k) for k in range(allowed + 1))


print("errors allowed:", [int(n * LIMIT) for n in WAVES])
print("true error   100 cases   400 cases  1000 cases")
for error in (0.002, 0.005, 0.011, 0.02):
    chances = "".join(f"{passes(n, error):12.0%}" for n in WAVES)
    print(f"{error:10.1%}{chances}")
```

With 100 cases, a limit of 0.5% allows **zero** errors, because there is no such thing as half an error. Now read the 1.1% row. A system with the whole defect would get through the first wave one time in three. Through the second, 18% of the time. The 100% wave lets almost nothing through.

Read the first row too. A good system, with 0.2% of errors, would be **failed** by the first wave in almost one attempt out of five. The small wave errs in both directions.

The conclusion is not to give up the small wave. It protects: a disaster reaches 100 families, and not 1,000. What it does not do is **prove**. The honest sentence for the minutes is another one: "the first wave showed that the system does not break in front of everyone; about the 0.5% limit, we still know nothing". [aula:coorte] separates those two jobs, and the lesson on criteria for moving to the next wave ([aula:gateonda]) looks after the moment of going on.

```svg alt="Three waves: with 100 cases, 82% of good and 33% of faulty systems pass; with 400, 95% and 18%; with 1,000, 98% and 4%" legenda="A good wave would leave the green bar at a hundred and the red one at zero. The one with 100 cases separates the two badly."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">who gets through each wave</text><path d="M22 200H126" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="28" y="89.3" width="40" height="110.7" rx="4" fill="#34d399" /><text x="48" y="81.3" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">82%</text><rect x="76" y="155.45" width="40" height="44.55" rx="4" fill="#fb8b8b" /><text x="96" y="147.45" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">33%</text><text x="74" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">100 cases</text><path d="M148 200H252" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="154" y="71.75" width="40" height="128.25" rx="4" fill="#34d399" /><text x="174" y="63.75" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">95%</text><rect x="202" y="175.7" width="40" height="24.3" rx="4" fill="#fb8b8b" /><text x="222" y="167.7" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">18%</text><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">400 cases</text><path d="M274 200H378" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="280" y="67.7" width="40" height="132.3" rx="4" fill="#34d399" /><text x="300" y="59.7" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">98%</text><rect x="328" y="194.6" width="40" height="5.4" rx="4" fill="#fb8b8b" /><text x="348" y="186.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">4%</text><text x="326" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1,000 cases</text><rect x="24" y="240" width="16" height="14" rx="4" fill="#34d399" /><text x="46" y="253" font-size="15" fill="#34d399" text-anchor="start">good system, 0.2% of errors</text><rect x="24" y="260" width="16" height="10" rx="4" fill="#fb8b8b" /><text x="46" y="270" font-size="15" fill="#fb8b8b" text-anchor="start">faulty system, 1.1% of errors</text></svg>
```

Independence deserves a caution as well. If the defect only appears when brothers and sisters enrol, and the first wave was the adults' course, it could have a thousand cases and see nothing. Quantity does not replace variety.

## One sentence translated, step by step
The case is new: a street market association, which is fictional. Its ADR contains this sentence: *"Stallholders may swap pitches on their phones until 6 pm the day before; we accept that the council receives the list late."* Try to translate it before reading on.

**Underline the verb and the price.** The verb is *swap*. The price is *the council receives it late*. A decision sentence without a price cannot be translated yet: what you agreed to lose is missing.

**Into the drawing.** Who swaps? A person, with a phone. What do they change? The map of pitches. Who cares about it? The council and the stallholder next door. The first version has one person, two boxes and three arrows. On putting the verb on the council's arrow, the first doubt appears: does it *receive* the list or *fetch* the list? The ADR does not say. **The translation found a hole in the decision.**

**Into the plan.** Today swaps are made by telephone, with a notebook. At the first market with the app, which one rules: the notebook or the map? If both count, two people may be given the same pitch. The plan needs a sentence the ADR did not have: "from the market on Saturday the 7th, telephone swaps are also written to the map, and the notebook is closed".

**Into security and time.** "Until 6 pm" by which clock? Who may swap another person's pitch, and is it recorded? What does the screen show at 6.03 pm?

**Back to the decision.** Four new questions. Three can be settled in a conversation. One changes the decision: those who swapped by telephone have no mobile, and the phrase "on their phones" left them out without anyone noticing. The new version says "on their phones or by calling the association".

Count the findings: four holes in a two-line sentence that everyone had approved. None was a mistake of language, and none showed up on rereading.

## An hour of review in which nothing is reread
1. **Five minutes.** Take a proposal of yours, or the school's. Choose a sentence from the decision that contains a verb and a price.
2. **Fifteen minutes.** With everything closed, draw the containers that sentence demands. A verb on every arrow. Mark the line you were unsure of.
3. **Fifteen minutes.** Still from memory, write the plan: first wave, limit, how to go back, when going back ends.
4. **Ten minutes.** Write who needs which permission for the plan to happen, and which data reaches someone's screen late.
5. **Fifteen minutes.** Open the original sheets and compare **thread by thread**. For each broken one, a line: which sheet stayed silent and which lesson teaches how to write it.

Step 5 usually brings some irritation: "I knew that". You did, and you did not write it. For whoever is going to read the proposal, the two are the same.

# linhas
## Six questions are enough to touch every pair
A mixed review is usually put together by eye: a few questions from each block, in random order. If the aim is to practise the **joints**, you can do better, and you can know when to stop.

::: teorema How many three-block questions cover every pair
There are six blocks, and each question crosses exactly three. At least six questions are needed for every pair of blocks to appear together in some question, and six are sufficient.
:::
::: demonstracao
*At least six.* Fix a block. It has to appear with each of the other five. A question that contains it brings only two companions, so it must be in at least three questions, because two would give four companions. Adding up the six blocks, there are at least $6 \times 3 = 18$ appearances. Each question has three. So there are at least $18/3 = 6$.

*Six are enough.* Number the blocks 1 to 6 and use the questions 123, 124, 345, 346, 156 and 256. Check the fifteen pairs: 12, 13 and 23 are in the first; 14 and 24, in the second; 34, 35 and 45, in the third; 36 and 46, in the fourth; 15, 16 and 56, in the fifth; 25 and 26, in the sixth.
:::

With 1 = decide, 2 = draw, 3 = styles, 4 = integrate, 5 = modernise and 6 = security and real time, the six questions in the proof are exercises 2 to 7 of this lesson. Exercises 8 to 13 repeat the trios with other cases.

The proof is useful beyond this. A panel of six specialists that can only gather three at a time needs six meetings for every pair to talk. A meeting of all six settles it in one, and there half the people usually stay silent; that second cost is invisible to the mathematics.

## Dates settle in pairs; choices do not
The thread of the end date was broken across two sheets. How do you check whether a set of sheets can all be true at once? The first idea is to compare them two by two. Sometimes that is enough, and sometimes it deceives. The difference is precise.

::: teorema Windows that agree two by two all agree
Each sheet accepts an unbroken window of dates, with a start and an end. If every pair of sheets has at least one date in common, then there is a date that suits **all** the sheets.
:::
::: demonstracao
Call $c$ the latest start among all the windows and $f$ the earliest end. The window that starts at $c$ and the one that ends at $f$ have a date in common, by assumption, or are the same window. In both cases, $c \le f$. Now take the date $c$. Every window starts at $c$ or before, because $c$ is the latest start. And every window ends at $f$ or after, and so not before $c$. Hence $c$ lies inside all of them.
:::

It is a special case of a result in geometry known by the name of Helly. For the school: the decision accepts switching off the old system between January and June; the plan, between May and August; the school office, between June and July. The three pairs agree. So there is a common date, and it is June.

Now exchange dates for choices. The decision accepts *waves* or *shadow*. The team's plan knows how to do *shadow* or *switch*. Security authorises *switch* or *waves*. Compare them in pairs: decision and plan agree on shadow, plan and security on switch, security and decision on waves. **Every pair leaves the meeting happy, and no option suits all three.**

The proof breaks because the choices have no order: there is no "latest start" among waves, shadow and switch. The practical rule that comes out of this is short. Deadlines, budgets and error limits can be settled in conversations of two. Design choices need everyone in the same room, or a list on which each sheet marks what it accepts. [aula:visoesconjunto] deals with the case in which one central sheet serves as a reference for the others.

## A grammar for translating
Translations repeat themselves. The table gathers the ones that appear most in this level. It says what to look for on each sheet when a sentence starts on another.

| If the decision says | The drawing needs to show | The migration needs to say | Security and time need to say |
|---|---|---|---|
| "we accept two systems" | both boxes and the arrow between them | when one leaves | who still signs in to the old one |
| "notify instead of waiting" | a different arrow, with a legend | who receives the notices left in the queue at the switch | how long the notice is valid |
| "only this service writes" | a single arrow for writing | on which day the right to write passes over | which account writes, and the rule that fails the others |
| "we turned down option B" | nothing, and the reason in the note | what would bring B back | which of B's risks no longer exists |
| "we review if it goes above X" | where X is measured | who looks in the week of the wave | who may see the number |
| "we buy it ready-made" | the outside box, with an owner | how the data comes back if we leave | what the supplier is able to read |

The fourth row is a surprise. A refusal has no drawing, and that makes it the first thing someone redoes without knowing. It is the case in which a tested rule is worth more than a figure, as [aula:fitness] shows.

Use the table backwards too. An arrow that matches no sentence in the decision was chosen by someone, at some point, without a record. A permission that matches no arrow is access without a reason.

## One sentence, six blocks, six jobs
"The old system stays switched on." The sentence is short and fits any meeting. Pass it through the blocks.

| Block | The question it asks | What to write |
|---|---|---|
| Decide | How much a month does it cost, and until when do we accept that? | A line with the price and a date that someone signs |
| Draw | Who still talks to it, and by which way? | The arrows that are left, with the verb |
| Styles | Which old format does it force the new one to respect? | The name of the piece that translates, and when it leaves |
| Integrate | Does it receive or ask? Who notices if it stops? | The direction of the arrow and the alarm |
| Modernise | Is it still the way back, or already only an archive? | The last day on which going back works |
| Protect | Who has access to it and should not by now? | The list of accounts and the date of the clean-up |

The last row is the one that most often goes missing. All the care over access goes to the new system. The old one stays on "to be safe", with the accounts of people who left three years ago. In an emergency return, those accounts count again.

## Twelve pairs that this level leaves stuck together
Cover the middle column and state the difference in one sentence, without using the words in the first column.

| Pair | The question that separates them | Where to redo it |
|---|---|---|
| event and command | does the sender expect something to happen, or only report what took place? | [aula:eventos] |
| container and component | does it run by itself or live inside another? | [aula:c4cont] |
| facade and gateway | was it born to leave or to stay? | [aula:fachada] |
| gateway and BFF | does the rule belong to every channel or to one only? | [aula:bff] |
| anti-corruption layer and canonical model | does it translate for me or for everyone? | [aula:acl] |
| shadow traffic and wave | does anyone receive the new system's answer? | [aula:sombra] |
| expand and contract | do both versions still read the table? | [aula:expandir] |
| copy and owner | if the two numbers differ, which one is wrong? | [aula:fonteverdade] |
| authenticate and authorise | who are you, or what may you do here? | [aula:zerotrust] |
| mask and anonymise | can anyone undo it? | [aula:protecao] |
| monolith and modular monolith | can a team change one part without reading the others? | [aula:monolito] |
| quality criterion and wish | which number would make us say no? | [aula:atributos] |

## The way back: which lesson to reopen, and on what sign
The first column describes what appeared in your answer. The third only comes in if the mistake repeats.

| What your answer did | Reopen | If it repeats |
|---|---|---|
| Presented a single option | [aula:tradeoff] | [aula:antiadr] |
| Gave the matrix total as the reason | [aula:tradeoff] | [aula:matrizestilo] |
| Did not say what would change its mind | [aula:adrvivo] | [aula:reversivel] |
| Used the same rigour for everything | [aula:reversivel] | [aula:decisao] |
| Wrote "fast", "secure" or "scalable" with no number | [aula:atributos] | [aula:docdesenho] |
| Drew an arrow with no verb or no direction | [aula:diagramaruim] | [aula:assincc4] |
| Mixed systems and internal parts in one figure | [aula:c4] | [aula:c4comp] |
| Forgot people and outside systems | [aula:c4ctx] | [aula:visoesconjunto] |
| Split into services because "it scales" | [aula:micro] | [aula:monolito] |
| Chose the style by its name | [aula:estilos] | [aula:matrizestilo] |
| Called and waited when it could notify | [aula:sincassinc] | [aula:eventos] |
| Let the old model into the new one | [aula:acl] | [aula:canonico] |
| Two services on the same table | [aula:bancocomum] | [aula:bancoserv] |
| Started with the hardest journey | [aula:primeirajornada] | [aula:strangler] |
| Said "if it goes wrong, we go back" with no deadline | [aula:corte] | [aula:reversivel] |
| Wrote on both sides and called it a copy | [aula:fonteverdade] | [aula:bidirecional] |
| Compared only the total in the check | [aula:reconciliar] | [aula:migrarbanco] |
| Moved the wave on because of the date | [aula:gateonda] | [aula:coorte] |
| Protected the person and forgot the object | [aula:ameaca] | [aula:menorpriv] |
| Showed an old number without its time | [aula:saldoreal] | [aula:statusopen] |
| Wrote a rule that nobody tests | [aula:fitness] | [aula:cincofitness] |

That is 21 signs for almost a hundred lessons. The map is a judgement by this lesson. If a sign sends you to the wrong page twice, cross it out and write your own.

## Five clashes between blocks, and what decides each one
**Keeping the way back against cleaning up access.** Modernising wants the old system ready for a return. Protecting wants accounts and doors closed. *What decides:* who would use the way back. Leave on the path that the return plan uses and close all the others. If nobody can say which accounts those are, the return was never rehearsed.

**A single owner of the data against a fast channel.** Integrating wants one source. Real time wants an answer in 200 milliseconds, and the source takes 900. *What decides:* what the person does with the number. If they only look, a copy with the time beside it settles it. If they spend on the strength of it, the query goes to the owner at the moment of spending, and the number on the screen is for information.

**Deciding late against drawing early.** [aula:reversivel] recommends putting off what is expensive to undo. The team needs a drawing to start on Monday. *What decides:* which arrows in the drawing depend on the postponed choice. Paint them another colour. If they are two in ten, start with the eight. If they are seven, the decision can no longer be put off.

**Fewer parts against defence in layers.** The monolith has one door. A protected request passes through several controls. *What decides:* what each control catches that the one before does not. Two controls that fail for the same reason count as one. [aula:cincofitness] proves this for checks, and the reasoning holds here.

**A tested rule against a migration exception.** The rule says only the owner writes. For three months, the copy to the old system writes somewhere else. *What decides:* whether the exception has a name and a date. Write it **inside** the test: "except the copy to the old one, until 30 June". On 1 July the test fails by itself, and someone has to answer. Switching the test off during the migration is the commonest way to discover, in December, that it stayed off.

# quebre
## The return that lost Cida had three correct sheets
Reread the case of the old list with the threads in hand. The decision said "with a copy to the old one". The drawing had the dashed arrow. The plan said that going back was possible. On Tuesday the copy failed, and **the three sheets were still correct**. None of them is updated by a failure.

That is the limit of the score. It checks whether the sheets agree with one another. It does not check whether the world agrees with them. For that there are the daily check and the rehearsal. The program of threads says "whole" about a promise that stopped being kept at three in the afternoon.

The rule that joins the two: every thread that holds up a return needs **a sign in the world**, with the name of whoever looks. For the copy, "number of enrolments on both sides, at eight in the morning, Lúcia". Without that, the word "copy" in the decision is a wish. [aula:reversivel] tells of three companies that found out, on the worst day, which piece of the way back was missing.

## A real case: the enrolment form that came out incomplete
In December 2023, the body that administers federal student aid in the United States replaced the system that receives applications for grants and loans. It is, on a national scale, Pauta Viva's problem: students, school deadlines, an old system and a new one. The audit office of Congress published what it found [@gao2025]. Read, and name the block of each fact before the table.

- The contract defined the system in 25 requirements, all planned for the launch. In August 2024, eight months later, nine were still not live, among them the ability to **correct** an application already sent.
- The system was not tested with real students, families and colleges before the launch. The reason given was lack of time.
- People born in the year 2000 could not get past a certain section of the form.
- Students with a parent or spouse without a Social Security number met significant barriers to finishing.
- In the first five months, 4.0 of the 5.4 million calls to the help centre went unanswered.

| Fact | Block of the complaint | Broken thread |
|---|---|---|
| Nine requirements out | Decision | What was left out changed, and what depended on it was not rewritten |
| No test with real people | Migration | "Ready" had no criterion seen by those who use it |
| Born in 2000 | Looks like code | The case was on no test sheet |
| Family without the number | Drawing | A person who exists did not appear in the context |
| Calls unanswered | Integration | The help centre is a part of the system, and was left out of the drawing |

The classification is this lesson's own, and the report does not speak of blocks.

The following year is the part that teaches repair. The new edition opened in four phases, from October to November 2024. The first received about 680 applications; the second, about a thousand; the third, 10,000; the fourth, which ended up open to anyone who wanted it, took the total to 122,340. The body said that it had deliberately sought people outside the typical case, including families in which someone does not have the number. It found and fixed about 30 defects, with engineers in the room watching people use the form, and launched with no known critical defect [@gao2025].

Notice what the phases had that the school's first wave lacks: **chosen variety**. The first 680 answers did not prove an error rate. They showed whether each kind of person could reach the end.

::: limite What this case does not prove
The report compares two years of the same body. Between one and the other, the deadline, public attention, the team and the form itself, which now already existed, all changed. Nobody can say that the four phases caused the improvement. The audit still points to the lack of a written plan for the next tests. The number of defects was reported by those who fixed them.
:::

## Seeing other people's mistakes teaches less than it seems
This lesson shows proposals with defects and asks you to find them. Does that work? Ecenaz Alemdag and colleagues gathered 42 papers that compared examples containing errors with correct examples or problem solving. The average effect was positive and weak: 0.136. The difference came from what happened next. When people had to **explain the error**, or received an explanation of it, they learned more than when they only saw it [@alemdag2025]. We read the abstract.

Translate that for your own study. Finding the arrow with no verb and smiling is worth little. Write the missing line: "without the verb, the notices team may think it has to answer at once, and enrolment freezes if that team's system goes down". If you cannot write the consequence, you found the defect by habit.

## Consistency can be a defect too
Four sheets that say the same thing give a sense of solidity. Sometimes it comes from one person, who copied the sentence four times. Agreement among the sheets proves that they share an origin, and not that the sentence is true.

Rebekka Wohlrab and colleagues asked professionals about inconsistencies in architecture descriptions, in two questionnaires with 93 and 72 answers. Differences of **wording** trouble people little. The ones that hurt concern interfaces, rules and patterns, and the consequence usually appears late, when repair is already expensive [@wohlrab2019, p. 9 of the manuscript]. Most worked in companies with more than 2,000 people, many in the automotive sector; a music school is a long way from there.

Their recommendation is not to describe everything and keep it all equal. It is to separate what exists today from what is planned, and to put in the early description **the fewest elements, above all those that cross teams** [@wohlrab2019, p. 7 of the manuscript].

That corrects a possible exaggeration in this lesson. If the score has forty threads, nobody keeps it up. Choose the ones that cross people: what one team promises and another has to fulfil. The rest may diverge for a week without anyone getting hurt.

## The receiver has to give the sentence back
A promise written by one person and fulfilled by another goes through a handover. Hospitals do this at every change of shift, and there someone measured what happens when the handover is organised.

Amy Starmer and colleagues followed 10,740 admissions in nine hospitals, before and after standardising the handover between resident doctors. Medical errors fell from 24.5 to 18.8 per 100 admissions, 23% fewer. In three of the nine hospitals the fall was not clear. And the conversation did not get longer [@starmer2014]. We read the abstract. The study compares two periods, without random allocation, and other improvements may have come along with it. [aula:interacao] describes the five parts of the script and what was seen later in more hospitals.

What can you bring to a proposal? Ask whoever is going to fulfil the thread to **write it in their own words**, on their own sheet. "You said we copy until June. I understood that, if the copy stops on a Saturday, I go back to the old one on Sunday. Is that right?" Often it is not. The comparison with the hospital is ours: nobody has measured this in architecture, as far as we found.

The difference between agreeing and giving back is large. "Fine by me" preserves the whole misunderstanding. A sentence given back shows it in ten seconds.

## The broken thread three people saw and nobody mentioned
In the corridor, after the meeting, Quirino remarks: "I had a silly question. Who tells the school when a visit is cancelled?". Lucinda stops walking. "I couldn't find it either." Pascoal says he imagined it was on her sheet. The proposal had been approved six minutes earlier.

The scene is composite and fictional. A science museum is about to replace its notebook of school visits with a booking system. Josefa wrote the decision, Pascoal the drawing, Lucinda the plan and Quirino the access sheet. Emerenciana, who runs the museum, opened the meeting warmly: "I hope today is only for signing". For forty minutes, three people had the same question, and each concluded that the problem was theirs.

Go back to those forty minutes and see what each silence protected. **Quirino** is the newest there, and asking what everybody seemed to know was costly. **Pascoal** has lunch with Josefa, who spent three weekends on that text. **Lucinda** thought the answer was on another sheet, and did not want to say in public that she had not read it. None of them was a coward. Each read the others' silence as an answer.

### Its name, and where it was measured
Psychology calls it **pluralistic ignorance**: almost everyone has a doubt, and each believes they are the only one. James Westphal and Michael Bednar looked for it in a place full of experienced people with the power to speak: the boards of medium-sized companies in the United States. When the company was doing badly, outside directors underestimated how far their colleagues shared their concern about the strategy. So they spoke less, and the strategy changed less [@westphal2005]. We read the abstract.

The same study brings a finding that goes against a common piece of advice. The effect depended on the make-up of the group: how alike the directors were, and the friendships among them, both mattered. The abstract does not say by how much. So "we are a close team" is no proof that the doubts came out. And these are questionnaires from directors, in another country; taking this to a table of four is the lesson's doing.

A sum shows why courage cannot be relied on. Suppose each of the three had a 30% chance of speaking, with no influence from the others. The doubt would come up in 66% of meetings. In one out of three, nobody would speak. And the assumption is optimistic, because someone who sees the others silent speaks even less.

### Reopen it, or repair it quietly
Quirino goes back to his desk with a problem he created himself by mentioning it. Two answers are reasonable.

**Repair it without fuss.** Lucinda adds a line to the plan, "reception telephones", and by tomorrow nobody remembers. It is quick and spares Josefa. But the decision still says "the system sends a notice", and now two sheets give different answers. The next person to read them will pick one.

**Reopen it.** Emerenciana has to go back on something she has already signed. Approval slips by six days, and the first school, which was counting on the date, will have to wait. Josefa hears, in front of everyone, that a sentence was missing from her text.

Quirino goes to Josefa **before** he goes to the director. "I've found a hole that is in all four sheets, mine included. I want to reopen it, and I'd rather you heard it from me." She is not pleased. She asks why he did not speak at the time. He answers: "because I thought I was the only one who didn't know". She thinks for a while and says that she had wondered too, on Tuesday, while writing.

There were **four** of them.

The proposal is reopened. The six days really are lost. The school that was waiting rebooks, complains, and is right to.

::: exercicio One sentence to reopen what was approved
An hour after the approval, you realised that no sheet says who does something important. Say aloud what you would tell the person who signed. It fits in thirty seconds. Then write it down.
:::
::: solucao
One version: "Emerenciana, I need to reopen one point in what we approved at ten. None of the four sheets says who tells the school when a visit is cancelled, and mine is one of them. I had the question in the meeting and didn't raise it. If we leave it, a class will arrive and find the door shut. I suggest we decide this by Wednesday and sign only that part again. The cost is putting the first visit back by six days."

**Marking, from 0 to 5.** It states the hole in a sentence a non-technical person understands (1). It includes your own sheet and your own silence (1). It shows the consequence in people, and not in documents (1). It asks for something small, with a date (1). It gives the price of reopening (1). Lose two marks for telling who else kept quiet: that part belongs to each of them.
:::

**One step up.** A principal does not ask for courage at the next meeting. She asks each person to write down, before anyone speaks, one question they could not settle, and reads them all without saying whose they are. It takes three minutes. A director notices the sentence with which she opened the morning. "I hope today is only for signing" was kindness towards people who had worked hard, and **it told everyone the price of a question**. The next time, she opens like this: "I'll sign when someone tells me where this proposal breaks".

## Six phrases that usually hide a broken thread
| Phrase in the proposal | The translation nobody made |
|---|---|
| "Integration with the legacy system" | Who calls whom, and what happens at three in the morning |
| "If necessary, we roll back" | Until which day, with which data, and who presses the button |
| "The data will be synchronised" | Who wins when the two sides disagree |
| "Access restricted to the team" | Which accounts, and what happens when someone leaves the team |
| "In near real time" | How many seconds, and what the screen says meanwhile |
| "The architecture allows us to evolve" | Which concrete change became cheaper, and which dearer |

They are all true, and none can be shown to be false. That is the sign: a sentence that cannot be wrong has not promised anything yet.

## In Brazil: books written for those who already know
Guilherme Germoglio Barbosa, in his master's at Campina Grande, assessed the software architecture books available for an undergraduate class. His complaint is not about quality. It is about audience: a good part of them assumes that the reader already works in the field, with military examples or large systems that say nothing to a beginner [@barbosa2009, p. 5]. Some courses, he notes, reduce the discipline to patterns, which is useful and insufficient [@barbosa2009, p. 4]. His answer was to write a textbook built on examples the class recognises.

It is one author's reading, made in 2009, and he did not measure what the classes learned. Even so, it gives a reason for the shape of this review. Those who have only seen each subject in one giant case have practised the translation in none. A radio station, a market and a nursery have all the joints that a large system has, and they fit on one sheet.

## When this review gets in the way
**When the proposal is a day's work.** A change that can be undone in an hour does not need four sheets. Its score is a message.

**When you have not seen the blocks yet.** The reflective questions only helped those who already knew the subject. Mixing too early produces vague answers to everything.

**When it becomes a hunt for a colleague.** Finding broken threads in other people's proposals is pleasant and usually badly done. Start with your own, aloud. When reviewing someone else's, bring the question, and not the defect: "where does it say who tells the family?".

**When the answer is not on the sheets.** Lúcia knew that someone deletes enrolments in March. No sheet said so, and no rereading would. If three threads in a row depend on a fact that nobody wrote down, get up and ask.

# agora
## How to use these cases
There are twelve short cases, one proof and one qualifying question. None says which block it belongs to. Write your answer and, underneath, **which sheet you had to open from memory**. Each solution ends with the blocks the case crosses and the lessons where you can redo it. On the second round, do not repeat the case: take your answer and translate it into a sheet it did not use.

People, organisations and figures are fictional.

::: exercicio 1. Basic: the radio station with five boxes
The community radio station Onda Curta decided, in an ADR from March: "one program, divided into modules, because there are three of us". The container drawing, from June, shows five boxes that run, each with its own database. Nobody recorded a change. Which of the two sheets is wrong?
:::
::: solucao
You cannot tell yet, and that is the answer. There are three possible stories. The team split the program and did not record it. The team drew modules as if they were containers. Or someone drew the plan for next year and did not write "future".

The question that separates them: "how many processes start when you switch the system on?". If the answer is one, the drawing got the level wrong. If it is five, the March decision stopped holding without anyone saying so, and its reason, three people, has to be read again.

Do not ask them to "update the documentation". Ask for the fact, and then repair the sheet that lied.

**Blocks:** decide, draw, styles. **Where to redo it:** [aula:c4cont], [aula:adrvivo], [aula:monolito].
:::

::: exercicio 2. Basic: the stock that sleeps
A food bank tells its partner kitchens when food arrives. The ADR says "notify by event". The drawing shows a solid arrow, "sends stock". One kitchen's system is switched off from two to four in the morning. There are 240 notices a day, evenly spread. What changes if the arrow is a call, and not an event? Which line is missing from the ADR?
:::
::: solucao
As a call, the notices from the two hours offline fail: $240 \times 2/24 = 20$ a day. The caller has to decide what to do with them, and the drawing does not say. As a stored event, the twenty wait and arrive at four.

What the ADR lacks is the **validity**. A notice about hot soup that arrives two hours late may make someone drive for nothing. The line: "notices more than an hour old are not delivered; the system offers the food to the next kitchen". The event solved the outage, and created a question the call did not have.

In the drawing, the arrow for an event has to look different from a call, with a legend. Today's solid arrow makes the kitchen's team build the wrong side.

**Blocks:** decide, draw, integrate. **Where to redo it:** [aula:sincassinc], [aula:assincc4], [aula:eventos].
:::

::: exercicio 3. Intermediate: the price that lives in two places
A taxi cooperative wants to take the fare calculation out of its large system and put it in a service of its own. Both will read and write the same table of fares "only during the transition". The team asks whether to start by creating the service or by changing the table. Answer, and say what to do with the word "transition".
:::
::: solucao
Neither. Start by deciding **who writes**. With two writers, a rise made on one side can be undone by the other, and the passenger pays yesterday's price.

An order that works: create the service so that it only reads; make the large system ask it for the price, and compare the two answers for a few weeks without the passenger noticing; pass the writing to the service on an agreed day; and only then close the large system's access to the table. Changing the table's format comes later, when there is a single reader.

"Transition" needs a date and a test. Write in the pipeline: "the large system does not write to fares after 30 September". The temporary shared table is one of the most lasting things there are.

**Blocks:** styles, integrate, modernise. **Where to redo it:** [aula:bancocomum], [aula:sombra], [aula:fonteverdade].
:::

::: exercicio 4. Intermediate: the result that arrived twice
A laboratory uses a function that wakes up when a test arrives and sends the result to the patient's phone. Sometimes it runs twice for the same test. It has permission to read and write in **all** the test folders. The screen shows "result available", with no time. Find one problem from each of three blocks and say which you repair first.
:::
::: solucao
*Integrate:* delivery can repeat, and the sending has no way to recognise the repeat. The patient receives two messages; if the second comes from a corrected test, they do not know which one counts. *Protect:* the function needs to read the folder of finished tests and mark the sending. Writing in all of them lets one defect erase tests. *Real time and styles:* the function wakes up when it can, and that may take a while. Without the time of the test on the screen, yesterday's result looks like today's.

First, the permission. It is the only one of the three whose damage has no way back, and the repair does not depend on new code. Then the key against repeats: one record per test and version, checked before sending. Last, the time.

Whoever starts with the duplicate message repairs what patients complain about. That is a good reason, and the worst of the three harms stays open.

**Blocks:** styles, integrate, security and real time. **Where to redo it:** [aula:serverless], [aula:menorpriv], [aula:saldoreal].
:::

::: exercicio 5. Intermediate: the return that opens a door
A publisher replaced its contracts system. The old one stays on for three months, for the way back. It has 31 accounts; nine belong to people who have left. The options, with scores from 0 to 4: *leave it as it is*, going back 4 and exposure 1; *leave only the account the return uses*, going back 3 and exposure 4; *switch it off in a week*, going back 1 and exposure 4. Going back weighs 3. From what weight for exposure does the second option win?
:::
::: solucao
Call the weight of exposure $w$. The totals are $12 + w$, $9 + 4w$ and $3 + 4w$. The second beats the first when $9 + 4w > 12 + w$, that is, $w > 1$. It always beats the third, by 6 points.

So the decision depends on a one-line question: does exposure weigh more than a third of what going back weighs? For contracts with personal data, almost every organisation will say yes.

What the sum does not show is why the score for going back fell from 4 to 3. With the accounts closed, an emergency return forces someone to reopen them. How long does that take? If it is twenty minutes, and the return has to happen in fifteen, the score is wrong. Rehearse with the accounts closed.

**Blocks:** decide, modernise, protect. **Where to redo it:** [aula:tradeoff], [aula:corte], [aula:menorpriv].
:::

::: exercicio 6. Intermediate: the arrow nobody drew
During the migration of a gym chain's member register, one person exports a spreadsheet from the new system every night and sends it to the old system's team, for checking. The spreadsheet has the name, identity number and telephone of 18,000 people. The container drawing does not show it. "It is temporary," they say. What do you draw, what do you take out of the spreadsheet and what do you write in the plan?
:::
::: solucao
Draw the arrow. Dashed, with a verb, an owner and a date: "exports register for checking, every night, until 15 May". The temporary is the part of the system that fewest people review, and so the one that most needs to appear.

Take almost everything out of the spreadsheet. For checking, an identifier that does not reveal the person, a digest computed from the fields and the date of the last change are enough. If the digest differs, someone authorised opens the case inside the system. The digest of a short identity number can be guessed by trial, so use a secret key in the computation.

In the plan: where the file is kept, who opens it, in how many days it is deleted and who confirms that it was. The check is still daily. What changes is that it no longer creates one copy of the register a night in someone's inbox.

**Blocks:** draw, modernise, protect. **Where to redo it:** [aula:c4cont], [aula:reconciliar], [aula:protecao].
:::

::: exercicio 7. Intermediate: the matrix that counted teams
A library network's style matrix gave victory to separate services: 31 to 26. The criterion "teams can release without waiting for the others" weighed 4, with a score of 4 for services and 1 for the modular monolith. The drawing shows nine services. The network has two teams. What do you redo?
:::
::: solucao
Redo the score, and not the weight. With two teams, the gain from releasing separately exists for **one** boundary, and not for nine. A score of 2 or 3 for the modular monolith, with two modules and frequent releases, can be defended. Each extra point in the score is worth four in the total: with a score of 2, the result becomes 31 to 30; with 3, 31 to 34.

The decision changes with one point. That does not call for another round of scoring. It calls for a question of fact: how many times, in the last quarter, did one team wait for the other to release? If it was twice, nobody needs nine services. If it was thirty, two services already settle it.

The drawing gave away the defect that the matrix hid. The number nine came out of no criterion.

**Blocks:** decide, draw, styles. **Where to redo it:** [aula:matrizestilo], [aula:micro], [aula:diagramaruim].
:::

::: exercicio 8. Intermediate: three attempts, one door
A council put a single door in front of three apps. It withstands 300 requests a second. At peak, 180 arrive. The ADR records: "40% to spare". Each app tries again, up to three times in all, when the answer is slow. What happens on a day when the system behind becomes slow? Which line goes into the drawing?
:::
::: solucao
If every request is slow, each becomes up to three: $180 \times 3 = 540$ a second at a door built for 300. The spare capacity recorded in the ADR held for the good day. On the bad day, the apps' own reaction knocks the door down, and with it the services that were not slow.

The repair lies in the decision and in the integration: try again only once, with a growing, randomised wait, and a limit per app at the door. The number in the ADR becomes: "180 at peak, 360 with one repeat, and above 300 the door refuses the requests that can wait".

In the drawing, write the maximum number of attempts beside each arrow that reaches the door. It is a detail nobody draws, and the panel cannot ask about what it does not see.

**Blocks:** decide, draw, integrate. **Where to redo it:** [aula:gateway], [aula:c4din], [aula:sincassinc].
:::

::: exercicio 9. Intermediate: the last 4%
A farming cooperative has migrated three of five journeys. The two left are used by 4% of people. Keeping the old system costs 18,000 a month. Migrating the two costs 70,000 and four months. The alternative is to serve that 4% by hand, for 5,000 a month, starting a month from now. What does the money say, and what does it not say?
:::
::: solucao
Migrating: $70 + 4 \times 18 = 142$ thousand, and then nothing. Serving by hand: one month of the old system, 18, and then 5 a month. In a year of service, 78. The two paths draw level when $18 + 5m = 142$, or $m \approx 25$ months. If the journeys are going to exist for less than two years, the money prefers the hand.

What it does not say: who the 4% are. If they are people without the internet, service by hand may be **better** than the screen. If they are the growers with the largest contracts, a manual queue may cost the contract. And we do not know what the three finished journeys still fetch from the old system; if any query passes through it, switching it off is not an option.

The weak answer is "finish for the sake of coherence". Coherence does not pay 142,000.

**Blocks:** styles, integrate, modernise. **Where to redo it:** [aula:setecaminhos], [aula:strangler], [aula:medirmig].
:::

::: exercicio 10. Intermediate: five spaces that do not exist
A car park shows at its entrance how many spaces are free. Each exit and each entry produces an event. The board refreshes every 40 seconds. At peak, 12 cars a minute come in, and hardly any leave. The board shows "5 free". What is the chance that the driver finds a space? What should the board show?
:::
::: solucao
In 40 seconds, $12 \times 40/60 = 8$ cars come in on average. At the end of the interval, the five spaces are gone, with three cars too many. At the start of the interval, they exist. If the eight arrive evenly spaced and nobody leaves, five find a space: the chance is $5/8$, about 62%. Averaged over the cycle, the information was born out of date for whoever arrives after the first 25 seconds.

Speeding up the board is the expensive answer. Two cheaper ones: show "full" when fewer than eight spaces are left and the flow is inwards, which turns away some cars that would have fitted; or show bands, "many", "few", "full", which is what the data really knows.

The block nobody thinks of is missing. The barrier reads the number plate and records the time. That record is for charging. If someone can look up who came in and when, the board of spaces has become a system for locating people.

**Blocks:** styles, integrate, security and real time. **Where to redo it:** [aula:eventos], [aula:saldoreal], [aula:protecao].
:::

::: exercicio 11. Advanced: how many clean cases support 0.5%?
The school wants to tell its director, with 95% confidence, that the new system's error rate is below 0.5%. (a) How many enrolments in a row without an error are needed, if they are independent? (b) The first wave has 100. What can be said after it? (c) The school has a thousand enrolments a term. Which decision does that change? (d) Which enrolments would you put in the first hundred?
:::
::: solucao
(a) If the error rate were exactly 0.5%, the chance of $n$ clean cases would be $0.995^n$. We want it to be at most 5%: $n \ge \ln 0.05 / \ln 0.995 \approx 598$. Close to 600.

(b) With 100 clean, 95% confidence only rules out error rates above $1 - 0.05^{1/100} \approx 3\%$. The honest sentence is "less than 3%".

(c) Proving the limit with clean cases would use up more than half the term. So the 0.5% limit cannot be the only gate between small waves. Change the question for the first ones: "did every kind of enrolment reach the end, and did the check match field by field?". Keep the rate for the large wave, and hold the way back open until then.

(d) One of each rare kind: brothers and sisters, a grant, a transfer in mid-term, two enrolments for the same person, someone who uses a screen reader, someone with a long name and with accents. And agree who may see their data during the check.

**Blocks:** decide, modernise, protect. **Where to redo it:** [aula:primeirajornada], [aula:coorte], [aula:gateonda].
:::

::: exercicio 12. Advanced: three sheets that get on two by two
A chain of clinics is going to switch off its old patient records system. *Dates:* the directors accept 10 March to 30 April; the team, 1 April to 31 May; the legal office, 15 April to 15 June. *Form of the archive:* the directors accept A or B; the team can do B or C; the legal office approves C or A. (a) Is there a common date? (b) Is there a common form? (c) Draw how the mistake would appear if each pair met separately. (d) Show that, if each sheet accepts at least two of the three forms and at least **one** sheet accepts all three, the common form exists.
:::
::: solucao
(a) Yes. The latest start is 15 April, and the earliest end, 30 April. All three accept any day between the two.

(b) No. Directors and team would settle on B, which the legal office does not approve. Team and legal office, on C, which the directors refuse. Legal office and directors, on A, which the team cannot do.

(c) A triangle with one person at each corner and the agreed letter on each side: B, C, A. All three meetings end in agreement, and the minutes of each one are right.

(d) Take away the sheet that accepts everything; it is no obstacle. Two sheets are left, each with at least two of the three forms. If they had none in common, there would be at least four forms, and there are only three. So there is a common one, and the sheet that accepts everything accepts it. The argument suggests the way out of item (b): get **one** of the three sheets to accept the form it lacks. Ask each what that would cost and pay the cheapest.

Who opens the archive eight years from now is missing. Patient records kept in a format nobody can read are protected and lost.

**Blocks:** draw, modernise, protect. **Where to redo it:** [aula:visoesconjunto], [aula:setecaminhos], [aula:cia].
:::

::: exercicio 13. Advanced: build your own review
(a) With four blocks and questions of three, show that two questions do not cover every pair and that three do. (b) With five blocks, show that at least four are needed and find four that serve. (c) If each question crossed only two blocks, how many would six blocks need? (d) Why not ask questions of six blocks?
:::
::: solucao
(a) Two questions of three blocks, out of four, each leave out one block. If they leave out the same one, it does not appear. If they leave out different ones, say 4 in the first and 3 in the second, the pair 34 never appears together. Three serve: 123, 124 and 134 cover 12, 13, 23, 14, 24 and 34.

(b) Each block has four companions and gains two per question: it needs at least two questions. That is $5 \times 2 = 10$ appearances, and $10/3$ is more than 3. So, four. These serve: 123, 145, 245 and 345; check the ten pairs.

(c) Fifteen, one per pair. A question of three blocks is worth three of two.

(d) A single one would cover the fifteen pairs on paper. In practice, a question of six blocks is a project. Whoever gets it wrong does not know at which joint. Three is the point at which you can still say "the problem was between these two".

**Where to redo it:** the theorem in the "Line by line" part.
:::

## A qualifying question: the nursery queue
::: exercicio 14. What should the secretary sign?
The council of Serra Clara, which is fictional, is going to replace its system for nursery places. There are 6,200 children in **a single queue** and 48 nurseries. The position in the queue depends on income, distance and siblings. The proposal arrives with four sheets and an annex.

1. *Decision:* "Migration in waves, by nursery, starting with 10. Single switch turned down, because of risk."
2. *Drawing:* the family's app calls the queue, and the queue calls each nursery. There is no telephone and no counter. The legend says "real time".
3. *Migration:* each nursery starts using the new system in its wave; the others stay on the old one. Limit: "99% without errors". Going back: "at any moment".
4. *Security:* the head of each nursery sees the full list, "for transparency".
5. *Annex:* pilot in two nurseries in the town centre, 310 applications, no errors. The position in the queue is recalculated overnight. A 2024 survey: 18% of the families have no mobile phone of their own.

(a) List the broken threads. (b) Say what the pilot proves. (c) Point to the fact that brings the plan down and propose another in up to eight lines. (d) What still has to be asked?
:::
::: solucao
**(a) Broken threads.** *Who rules the position:* the decision divides by nursery, and the queue is single. During the waves there would be two queues. *Time of the data:* "real time" in the drawing, overnight in the annex. *Who uses it:* 18% of the families do not appear in the context. *Going back:* "at any moment" stops being true at the first place accepted only in the new system. *Access:* income and address of 6,200 families for 48 heads, with no reason in the decision.

**(b) The pilot.** With 310 clean cases, 95% confidence rules out error rates above about 1%, if the applications are like the others. Out of 6,200, 1% is 62 children. "99% without errors", the chosen limit, accepts precisely that. And the pilot was in the town centre, where mobiles and the internet are more common. It says nothing about those who use the counter.

**(c) The fact that brings it down.** The queue cannot be divided. If ten nurseries call from the new list and thirty-eight from the old one, one child may be called twice, and another overtaken. Cutting by nursery is safe for a school meals system, and unfair for a queue.

A possible plan: "The old system goes on calling. The new one works out the same queue every night, without calling anyone, and the differences in position are explained one by one for four weeks. The changeover happens in one go, on a date with no call scheduled, with the queue frozen for a day and published before and after. The way back holds until the first call made by the new system; after that, errors are corrected going forwards. The counter writes to the same system, with the same order. The screen shows 'position worked out today at 4 am'. Each nursery sees the children it may call, and not the whole list. Every change of position records who made it and why."

The original decision turned down the single switch "because of risk". The proposal has a switch, and it is safer than the waves, because the shadow comes first and the queue keeps one owner. **The waves were the right answer to another question.**

**(d) Questions.** Is the tie-break rule written in law or in someone's head? Does the old system calculate correctly? Who rang to complain about their position last year, and was right? What happens to a family that misses the notice? Has anyone from the counter read the proposal?

**Marking criteria.** (1) Saw that the single queue cannot be divided by nursery: 3 points. (2) Limited what the pilot proves, with a number or with the difference in the public: 2. (3) Noticed that those without a mobile vanished from the drawing: 1. (4) Put an end to going back "at any moment": 1. (5) Reduced access to the list and explained why: 1. (6) Proposed a comparison before the changeover, with someone to explain the differences: 1. (7) Took to the decision-maker a sentence she understands: 1. Those who kept the waves by nursery and solved the queue another way, for instance by age band with separate places, may earn the full mark if they show that the bands do not compete for the same places.
:::

## A repaired score
Compare it with the start. These are the school's five threads after the panel.

::: exemplo Pauta Viva's score
| Thread | Decision | Drawing | Migration | Security |
|---|---|---|---|---|
| Copy to the old one | until 30 June, at the price of two systems | dashed, "copies enrolment" | count at 8 am, Lúcia | its own account, only writes |
| Owner of the data | the new one, since wave 1 | one arrow for writing | the old one only receives | nobody else writes |
| Notice to the family | announce and move on | event arrow, "enrolment made" | the old one's notices stop in the same wave | sends, and does not read the register |
| Deleting | we do not delete; we cancel | no arrow | no effect | permission removed, with a date |
| End of the old one | 30 June, or a new decision | the box leaves the drawing | last check on 29 June | accounts closed on the 30th |
:::

Read a column from top to bottom, and you have a sheet. Read a row, and you have a promise. The panel reads rows.

The fourth row changed in content, and not only in form. When someone asked why the system could delete, the school found out that it had never wanted to delete. Filling an empty cell sometimes means writing a decision nobody had made.

## A research outline for a semester
**Question.** Does translating a sentence from the decision into the other sheets, before reviewing, make people find more contradictions between sheets?

**Who.** From 60 to 90 people who work with software, randomly allocated to three groups.

**Design.** All receive the same four-sheet proposal, with ten planted defects: five inside a sheet and five between sheets. One group reads carefully. Another uses a list of twelve questions. The third translates three sentences into the other sheets and then reads. The total time is equal.

**Measure.** Defects of each kind and false alarms, counted by two people who do not know the group. Two weeks later, a second proposal, with no instruction at all.

**Threats.** The planted defects may favour translation, because whoever writes them knows the hypothesis: ask someone from outside for them. Ciolkowski found signs that results of this kind of study follow whoever runs it [@ciolkowski2009]; register the analysis before collecting.

**What would change the conclusion.** If the list draws level with translation on the defects between sheets, this lesson should exchange its threads for a good list, which is cheaper to teach.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| Recalling with the text closed pays more than drawing with it open | measured in two experiments with students |
| Translating between representations is difficult for beginners | observed in many studies of learning; the bridge to architecture is this lesson's |
| Reading by perspective beats reading without a method | measured, with a sign of researcher influence |
| Reading by perspective beats a list of questions | the combined analysis says the opposite |
| Cards make people discuss more risks and assumptions | measured with twelve teams of students; options and constraints did not change |
| Six questions of three blocks cover the fifteen pairs | proved here |
| Windows of dates settle in pairs, and choices do not | proved here |
| A wave of 100 cases does not prove a limit of 0.5% | arithmetic, with independent cases |
| The score of threads finds what reading does not | a bet by this lesson, with a test proposed |

## What is in dispute today
::: debate Is it worth keeping the sheets equal to one another?
**Yes.** A contradiction between sheets becomes two teams building different things. Finding it in the proposal costs an afternoon.

**Not everything.** Differences of wording trouble practitioners little, and the advice from Wohlrab's group is to describe the minimum in advance, with attention to what crosses teams [@wohlrab2019, p. 7, 9 of the manuscript]. The rest is upkeep without a reader.

**This lesson's position.** Keep equal the threads in which one person promises something that another fulfils. Let the rest grow old with a date on it.
:::

::: debate Should an artificial intelligence assistant check the threads?
**In favour.** Comparing four texts and pointing out what one says and another does not is repetitive work, and the machine does not tire on the third sheet.

**Against.** The most important thread is often the one that **no** sheet mentions. The families without a mobile were nowhere. A tool that compares what was written gives a high mark to four equal silences. And whoever receives the finished list no longer does the translation, which is the part that teaches.

**Where each belongs.** Make the score first, from memory. Then ask the machine for the comparison and look for what it found and you did not. In this search we found no study that measured this on architecture proposals; the recommendation is this lesson's own.
:::

## Open questions, and how to investigate each one
::: aberto What brings in an option nobody put on the table?
The cards did not clearly raise the number of options [@tang2018, p. 29]. **Question:** does swapping one member of the team for someone from another field raise it? **Method:** the same tasks, with and without the swap, allocated at random. **Data:** distinct options, counted by someone who does not know the groups. **Threat:** the new person also changes the length of the conversation. **Would change the conclusion:** more options with none better.
:::

::: aberto Which defects live between the sheets, and how many are there?
The reading studies counted defects inside one document. **Question:** in real proposals, what share of the problems that reached operation could be seen by comparing two sheets? **Method:** go back from twenty incidents to the original proposal. **Threat:** the reader already knows what happened. Mix incidents with projects that went well, without saying which is which.
:::

::: aberto Do phases with chosen variety see more than phases by percentage?
The student aid case shows phases that sought people out of the ordinary [@gao2025], with no comparison. **Question:** with the same number of cases, does choosing find more defects than drawing at random? **Method:** plant defects of different kinds in a rehearsal system and simulate both ways. **Would change the conclusion:** defects concentrated in the common case, which random choice would find first.
:::

## One sheet for the next proposal
1. **Which sentence in the decision has a verb and a price?**
2. **Where does it appear in the drawing, in the plan and in security?**
3. **Which sheet stayed silent, and who was going to fulfil it?**
4. **What sign in the world tells us that the sentence is no longer true?**
5. **Who uses the system and appears on no sheet?**

If there is time for only one, keep the fifth. The other four find contradictions among people who were in the room.

## What would make this lesson change
- An experiment in which a list of questions finds as many defects between sheets as translation does, in less time.
- Evidence that people who review three blocks at once remember less of each after a month. The trios would give way to pairs.
- Readers showing that the 21 signs send them to reopen the wrong page.

When you can write a score of five threads without opening any lesson, it is time for [aula:projeto15]. There, the four sheets are yours, and someone will read them without you nearby.
