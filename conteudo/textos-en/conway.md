# ideia
## Conway spoke of a limit, and the famous line speaks of a copy
The 1968 article is about any group that designs a system. Its examples run from a weapon to a piece of legislation and the investigation of an air accident. For Conway, designing a system means joining parts into a coherent whole, and a committee writing a recommendation does that as much as a programming team [@conway1968].

::: definicao The thesis, in the terms of the argument
An organisation that designs a system is **constrained** to produce designs whose structure repeats its own communication structure [@conway1968]. The subject is the organisation. The verb is one of restriction. The object is communication, not the organisation chart.
:::

The verb matters. "Constrained to produce" says that some designs stay out of reach. It does not say that the organisation chooses the design, nor that the design is bad. The author explains the mechanism himself: given one way of organising the group, there is a class of alternatives nobody can pursue, because the paths of conversation they would need do not exist. Hence the strongest sentence in the text, that no design group is both organised and unbiased [@conway1968].

The organisation chart comes in only at the end, and with a condition. The communication structure resembles the administrative one **to the extent that** house rules oblige people to speak along the line of command. That is why, he says, military-style organisations design systems that look like their charts [@conway1968]. Where people talk outside the hierarchy, the chart stops being a good map. Anyone who applies the law by looking at the boxes of the company has used the weak version of the argument.

The story of its publication teaches something too. Conway sent the text to the *Harvard Business Review*, which rejected it on the grounds that he had not proved his thesis. *Datamation* published it in April 1968, and the name "Conway's law" came from Fred Brooks, in *The Mythical Man-Month* [@conwaypagina]. The article has an argument, analogies and three examples. The most quoted fits on one line: five people wrote a COBOL compiler that ran in five phases, and three wrote an ALGOL one that ran in three [@conway1968]. It is a good story and a sample of two.

## The first sketch decides who will be heard
The least quoted part of the article describes a sequence. First come the limits of the work. Then comes a preliminary idea of the system. With that in hand, somebody forms the groups and shares out the tasks. Only then do the groups coordinate and put the parts together [@conway1968].

Notice the order. The preliminary idea appears **before** anyone understands the problem in depth, and it is what creates the groups. From then on, each handing over of a task narrows what each group can investigate. If the first idea separated "pupil" from "transport", nobody is given the question "what if the boarding point were part of enrolment?". The question was not turned down. It had no owner.

From this Conway draws a recommendation that rarely travels with the quotation: since the first design is almost never the best, the organisation has to be **flexible**, and those who manage it should be rewarded for keeping it lean and ready to change [@conway1968]. The article's remedy is being able to change your mind. Freezing teams around a design, even a good one, goes the opposite way.

::: exemplo Girassol, three months earlier
The school network in this lesson is fictional. Picture the first meeting of the project. Somebody draws three boxes on the whiteboard: teaching, food, buses. The boxes become three teams the following week. Three months later, the boarding point is stored in transport, the address is in enrolment, and a child with two addresses becomes a problem none of the three teams recognises as its own. The mistake was born when three words on a whiteboard became a division of people.
:::

## Thompson said almost the same with the arrow reversed
A year earlier, in 1967, the sociologist James Thompson published a theory of organisations with a neighbouring idea. People have limited attention and memory. So those whose jobs depend heavily on each other should sit together, talk more among themselves and have a common way of settling disputes. Colfer and Baldwin, who compare the two texts, found no sign that either author knew of the other [@colfer2016, p. 10-12].

The difference lies in the direction of the cause. In Thompson, technical dependency calls for an organisation. In Conway, the organisation shapes the technical dependency. The same authors note a symmetrical habit: people who study management tend to treat the technology as given and the organisation as the thing to design; people who do engineering tend to treat the organisation as given and the technology as the thing to design [@colfer2016, p. 12]. Both can change, each at its own cost.

```svg alt="Two boxes, who talks at the top and what connects at the bottom. A solid arrow goes down, marked Conway 1968. A dashed arrow goes up, marked Thompson 1967" legenda="Follow both arrows. Conway goes from conversation to system. Thompson goes from the work to the organisation. Anyone who measures only the likeness between the boxes cannot tell which arrow acted."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="60" y="14" width="280" height="58" rx="10" stroke="#6aaeff"/><rect x="60" y="178" width="280" height="58" rx="10" stroke="#facc15"/></g><text x="200" y="38" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">who talks</text><text x="200" y="60" fill="#a9b7c6" font-size="15" text-anchor="middle">the organisation</text><text x="200" y="202" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">what connects</text><text x="200" y="224" fill="#a9b7c6" font-size="15" text-anchor="middle">the technology</text><path d="M120 72V166" stroke="#34d399" stroke-width="3"/><path d="M113 164h14l-7 12z" fill="#34d399"/><path d="M280 178V86" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><path d="M273 88h14l-7-12z" fill="#c084fc"/><text x="132" y="100" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">Conway</text><text x="132" y="119" fill="#a9b7c6" font-size="15" text-anchor="start">1968</text><text x="268" y="140" fill="#c084fc" font-size="15" text-anchor="end" font-weight="700">Thompson</text><text x="268" y="159" fill="#a9b7c6" font-size="15" text-anchor="end">1967</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M120 72V166"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M280 178V86"/></circle></svg>
```

Other traditions reached the same point. The table separates what each one adds, because the word "Conway" now covers them all.

| Author | What is claimed | Which way the cause runs |
|---|---|---|
| Thompson, 1967 | Heavily dependent jobs should sit in the same group [@colfer2016, p. 10] | From the work to the organisation |
| Conway, 1968 | The conversation that is possible limits the design that is possible [@conway1968] | From the organisation to the system |
| Parnas, 1972 | A module is an assignment of responsibility, and hides a decision from the others [@herbsleb1999, p. 63; @colfer2016, p. 5] | From the design to the division of labour |
| Henderson and Clark, 1990 | Knowledge of how the parts fit gets built into the firm's channels, which stop seeing any other fit [@colfer2016, p. 9 and 29] | From the old product to the organisation, and from there to the new product |
| Baldwin and Clark, 2000 | Design rules allow separate groups to work without talking [@colfer2016, p. 6 and 14] | Both ways |

In the management literature, the whole set was given a neutral name: the **mirroring hypothesis**. It claims that the ties between people, such as talking, working in the same place or having the same employer, correspond to the technical dependencies of the work, without saying what caused what [@colfer2016, p. 2]. It is the version that can be tested, and so almost all the evidence in this lesson is about it.

## The mirror saves attention, and novelty is what consumes it
Why should organisation and system end up alike without anyone ordering it? The review's explanation is economic: lining up conversation and dependency **saves attention**, the scarce resource of anyone solving hard problems. People create ties where problems appear and let the unused ones die. If the need persists, the tie persists, and the likeness builds up little by little [@colfer2016, p. 9].

"Tie" covers three things of different strength. **Talking** is the cheapest and the hardest to observe. **Working in the same place** makes talking easier and often stands in for it when it was not measured. **Having the same employer** adds something conversation alone does not give: a disposition to cooperate, and somebody with the authority to end a dispute [@colfer2016, p. 8]. Two teams may talk every week and remain stuck, because what is missing between them is someone to decide.

Not every dependency spends attention in the same way. Puranam, Raveendran and Knudsen proposed setting apart the dependency in which I need to **predict what you will do** in order to choose well what I do. Colfer and Baldwin adopt the idea, under the name of epistemic interdependence, and draw a useful consequence from it: when the link is well understood, a rule or a standard will handle it; when it is new, only exchanging information in near real time will [@colfer2016, p. 10 and 32-33].

::: exemplo The same link, at two moments
In February, Fleet is still finding out whether transport needs the child's address, the boarding point or both. Fleet cannot draw the route without guessing what Teaching will store. It is time to talk. In August, the boarding point has a stable meaning and a written format. The technical link is the same, and the weekly conversation has become a habit with no function.
:::

The useful question is no longer "is there a dependency?" but "do we still have to guess what the other side will do?". It also tells you when the conversation can **end**, which is the subject of [aula:interacao].

## The same sentence carries three claims that need different evidence
When someone says "it is Conway's law", they may be claiming one of three things.

::: definicao Three versions of the law
**Descriptive:** organisation and system tend to look alike. **Causal:** the organisation shapes the system, and changing one changes the other. **Normative:** it is good that the two look alike, and those who align them get better results.
:::

The descriptive version rests on correlation. The causal one needs more: comparing what happens when the organisation changes and the rest stays the same. The normative one needs a measure of outcome, such as defects, lead time or cost. Colfer and Baldwin separate the first from the third on purpose and set up distinct hypotheses for each [@colfer2016, p. 14-16].

The **inverse Conway manoeuvre** is the bet that the causal version works as a tool: change the organisation to encourage the architecture you want. Martin Fowler credits the term to Jonny LeRoy and Matt Simons, in an article from December 2010, and warns that changing the teams of an existing system does not repair it at once [@fowlerconway]. Come back to this distinction whenever you hear a confident quotation. The evidence is strong for the first version, mixed for the third and scarce for the second.

The book *Team Topologies* shows how one slides from one version to another without noticing. It begins with studies of the **descriptive** version, in software, vehicles and aircraft engines, and concludes that the tendency holds broadly. It then recommends the manoeuvre and states that it works, supported by the authors' experience and a quotation from the book *Accelerate* [@skelton2019, ch. 2]. The leap is from the first version to the second, and the studies at the start do not cover it. The text carries the right caveat a few lines earlier: shaping the paths of conversation makes the design you want more likely, and does not guarantee it [@skelton2019, ch. 2].

## A rival theory: organisations copy one another
There is another explanation for systems and organisations that look alike, and it comes from sociology. In 1983, Paul DiMaggio and Walter Powell asked why organisations in the same field become more and more similar. Their answer does without efficiency. Organisations come to resemble one another through pressure from those who regulate or fund them, through imitation when they do not know what to do, and because their professionals were trained in the same places [@dimaggio1983].

Apply the idea to two retailers that have "catalogue", "basket" and "payment" teams and a system with the same three names. A defender of Conway sees the organisation shaping the system. A reader of DiMaggio and Powell offers another story: both copied the **ready-made division** from a conference talk, and copied the teams and the services in the same package. The mirror appears, and neither side caused the other.

The two theories make different predictions, and that allows you to tell them apart.

| Observation | If it is Conway | If it is imitation |
|---|---|---|
| The teams change and the system stays | The fit gets worse, with signs within weeks or months | Little happens, because the names no longer described the work |
| Two companies with very different conversations | Different systems | Similar systems, if they follow the same fashion |
| A question about where the division came from | "Because that is how we work" | "Because that is how it is done" |

The table is a deduction made by this lesson, not a published test. It has a practical use. When the answer to "why this boundary?" is the name of a famous company, the division may have nothing to do with the conversations of the house.

## What Conway's law is not
Four neighbouring ideas get mixed up with it in meetings.

- **The cost of adding people.** How many paths of conversation appear as a group grows is the subject of [aula:brooks]. Conway uses the same sum to explain why conversation has to be restricted [@conway1968].
- **Cohesion and coupling.** They measure code, and live in [aula:coesao]. Here the question is who has to agree what because of them.
- **Bounded context.** It is a boundary of language, in [aula:contexto2]. The name of the relationship between two contexts is in [aula:mapa].
- **Types of team.** Deciding whether a group serves the public, offers a platform or teaches is the subject of [aula:topologies]. The way two teams work together is in [aula:interacao].

# imagine
## The wall shows the join and hides what came before
The analogy gets the essential point right. Each class worked well, and the defect appeared on the line between the two. It also became visible only at the end, when the halves met. That is what Herbsleb and Grinter saw in a software project split between the United Kingdom and Germany: the interface specifications left out message types and assumptions about performance, each team tested its part against a simulator it had written itself, and the differences surfaced only at integration [@herbsleb1999, p. 65]. The simulator is one class painting the neighbour's river as it imagines it.

The image misleads in three places.

- **The wall already had a line down the middle.** In software, somebody decided where the line runs. The most valuable question is often whether it should be there.
- **The river gets finished.** A system changes every week. Agreeing the height once settles the wall, and does not settle a link that keeps changing.
- **Talking always seems good.** Two classes that discuss every brushstroke never finish. A well-chosen line, with the height of the river marked beforehand, makes the conversation unnecessary. That was the hope of those who invented modules.

# preveja
## The guess tends to follow the organisation chart
People predicting fragile boundaries for the first time reach for the organisation chart, because it is there. The law speaks of communication, and the chart shows authority. The two drift apart wherever people have lunch together, have worked on the same project before or share a messaging channel.

In the study of the United Kingdom and Germany, corridor conversations settled conflicts nobody had noticed. One developer found out in a chance meeting that he and a colleague assumed different boards for the same chip. Neither knew there was anything to agree [@herbsleb1999, p. 66]. So the question "who do you need to talk to?" finds only some of the dependencies. The rest are the ones the person does not know about.

## Five minutes become three weeks when the path is missing
The same study offers a portrait of the price of a boundary with no conversation. The documentation of a function asked the user to enter "blank" to receive all the parameters. The tester, in another city, reported that the function did not return everything. The developer could not reproduce the error. They exchanged messages for three weeks, until the developer travelled. Within five minutes he watched the person type the letters b, l, a, n, k [@herbsleb1999, p. 68].

Nobody in that story was incompetent, and the interface was documented. The bad prediction is to think that a document replaces a conversation while the dependency is still new. Somebody on the project estimated that a small change within one site took an hour, and the same change between two sites took a day [@herbsleb1999, p. 68]. It is one interviewee's estimate, on one project. It helps you gauge the order of magnitude, not plan.

## Four common predictions and what the studies show
| Prediction | What was observed |
|---|---|
| "If there is dependency and no conversation, it will break" | In an IBM project, many builds with none of the expected conversations succeeded [@kwan2011] |
| "More conversation is always better" | In the same project, for certain kinds of build, more congruence came with less success [@kwan2011] |
| "If the interface is defined, the teams need not talk" | Eleven weeks of observation in a company showed interfaces that changed, arrived incomplete and hid who depended on them [@desouza2004, p. 5-6] |
| "Open projects prove the law" | It depends on what is measured. Two research groups used open projects and reached opposite conclusions, as you will see further on |

What the four have in common is treating a tendency as a mechanism. The law gives you a list of places to look at first. It does not give you the final score.

# rodar
## The prediction becomes a sum with two lists
The steps of the first pass have a name in the literature. Marcelo Cataldo and colleagues called it **socio-technical congruence**: the share of the necessary coordination that actually happens [@cataldo2008, p. 4-5]. The idea uses three tables of zeros and ones.

Table $A$ says who works on which task. Table $D$ says which tasks depend on each other. Multiplying them gives the table of coordination needs:

$$ C = A \, D \, A^{T} $$

Read it from right to left. $A^{T}$ starts from a person and reaches that person's tasks. $D$ goes from those tasks to the ones that depend on them. $A$ comes back to the people who look after those other tasks. The result says who has to talk to whom. Compare it with a fourth table, that of the conversations observed, and congruence is a fraction:

$$ \text{congruence} = \frac{\text{pairs that need to agree and do}}{\text{pairs that need to agree}} $$

In the authors' own example, if ten pairs should coordinate and five do, congruence is 0.5 [@cataldo2008, p. 5].

```svg alt="Table of three teams by three teams. Teaching and Kitchen have a cross inside a green circle. Teaching and Fleet, and Kitchen and Fleet, have a red cross with no circle" legenda="Read the lower half of the table. The cross shows that the two teams depend on each other. The circle shows that they talk. Congruence is the share of crosses that have a circle: here, 1 of 3."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">need to agree × do agree</text><text x="161.0" y="54" fill="#a9b7c6" font-size="15" text-anchor="middle">Teaching</text><text x="120" y="98.0" fill="#a9b7c6" font-size="15" text-anchor="end">Teaching</text><rect x="130" y="62" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><rect x="192" y="62" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><rect x="254" y="62" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><text x="223.0" y="54" fill="#a9b7c6" font-size="15" text-anchor="middle">Kitchen</text><text x="120" y="160.0" fill="#a9b7c6" font-size="15" text-anchor="end">Kitchen</text><rect x="130" y="124" width="58" height="58" rx="6" fill="#17202c" stroke="#3b4652"/><path d="M147.0 141.0l24 24M171.0 141.0l-24 24" stroke="#34d399" stroke-width="4" stroke-linecap="round"/><circle cx="159.0" cy="153.0" r="22" fill="none" stroke="#34d399" stroke-width="3"/><rect x="192" y="124" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><rect x="254" y="124" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><text x="285.0" y="54" fill="#a9b7c6" font-size="15" text-anchor="middle">Fleet</text><text x="120" y="222.0" fill="#a9b7c6" font-size="15" text-anchor="end">Fleet</text><rect x="130" y="186" width="58" height="58" rx="6" fill="#17202c" stroke="#3b4652"/><path d="M147.0 203.0l24 24M171.0 203.0l-24 24" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="192" y="186" width="58" height="58" rx="6" fill="#17202c" stroke="#3b4652"/><path d="M209.0 203.0l24 24M233.0 203.0l-24 24" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="254" y="186" width="58" height="58" rx="6" fill="#2a3139" stroke="#3b4652"/><circle cx="24" cy="272" r="10" fill="none" stroke="#34d399" stroke-width="3"/><text x="42" y="277" fill="#e6edf3" font-size="15" text-anchor="start">they talk</text><path d="M218 264l14 14M232 264l-14 14" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="242" y="277" fill="#e6edf3" font-size="15" text-anchor="start">no conversation</text></svg>
```

Redo Girassol on paper. For each situation, write down the pairs of teams with a dependency between them and mark the ones that talk. School reports create no pair, because enrolment and reports belong to the same team.

| Situation | Pairs that need to agree | Pairs that do | Congruence |
|---|---|---|---|
| Today | Teaching and Kitchen, Teaching and Fleet, Kitchen and Fleet | 1 of 3 | 33% |
| Meeting between Teaching and Fleet | The same three | 2 of 3 | 67% |
| Transport moves to Kitchen | Only Teaching and Kitchen | 1 of 1 | 100% |
| Everyone talks to everyone | The same three | 3 of 3 | 100% |
| A single team looks after everything | None | 0 of 0 | Not defined |

The first three rows tell the same story as the first pass, now in pairs of teams. The last two are a warning. If everyone talks to everyone, congruence is perfect. If there is a single team, no pair is left to cover, and the fraction is not even defined. Both arrangements "solve" the measure and can ruin the work: the first fills the whole diary, the second puts everything into a group that does not fit in one room. A measure that a bad solution can maximise is good as a **question**, not as a target.

## How many systems Girassol is able to design
Conway speaks of alternatives that stay out of reach. They can be counted in a small model. Suppose that a link between two modules is born well only when the owners are the same team or talk to each other. Four modules form six possible pairs, and each pair may or may not have a link. That makes $2^6 = 64$ imaginable systems.

| Situation | Pairs allowed | Systems within reach |
|---|---|---|
| Today: only Teaching and Kitchen talk | 3 of 6 | $2^3 = 8$ |
| With a meeting between Teaching and Fleet | 5 of 6 | $2^5 = 32$ |
| With transport in Kitchen | 6 of 6 | $2^6 = 64$ |

Today's Girassol reaches 8 of the 64 designs. The system it has uses four links, and two of them lie outside the 8. That is why those two were born fragile: somebody wrote them with no path in place to agree them.

The model is a caricature. In real life, the missing conversation makes the link expensive and risky, not impossible. The table helps you see something the famous line hides: one new conversation multiplied the space of designs by four. The organisation acts on what people can **imagine together**, long before anyone writes code.

## Alike by chance or alike for real
Two tables may match by luck, above all when they are small. A team that says "our architecture mirrors our teams" should answer: compared with what?

::: experimento Every possible split
Eight modules, four teams with two modules each, nine dependencies. Two pairs of teams talk. A dependency counts as covered when it stays inside a team or runs between teams that talk. The modules run from A to H. The dependencies are AB, CD, EF, GH, AC, BD, CE, EG and FH. The actual teams are AB, CD, EF and GH. The first talks to the second, and the third to the fourth. Instead of drawing at random, we examined **all** the ways of sharing out the modules and counted how many would cover as many dependencies as the actual split.
:::

Start with the actual split. AB, CD, EF and GH stay inside a team. AC and BD link the first team to the second, which talk. EG and FH link the third to the fourth, which also talk. That leaves CE, between the second and the third, with no conversation. So 8 of 9 are covered.

How many splits are there? Eight modules in a row can be ordered in $8! = 40{,}320$ ways. Swapping the two modules of the same team changes nothing, and that happens in four teams, so divide by $2^4 = 16$. That makes 2,520. The full count was done for this lesson.

| Dependencies covered | Splits that reach that number |
|---|---|
| 0 | 72 |
| 1 | 72 |
| 2 | 288 |
| 3 | 288 |
| 4 | 1,008 |
| 5 | 720 |
| 6 or 7 | 0 |
| 8 | 72 |
| 9 | 0 |
| Total | 2,520 |

You can check the average on paper. Fix one module. Its partner in the dependency may land in any of the 7 places left. One place is in the same team and two are in the team that talks to it: 3 chances in 7. With nine dependencies, the average is $9 \cdot 3/7 = 3.86$. The actual split covers 8, and only 72 of the 2,520 get that far, fewer than 3%. To feel the effect, swap modules D and E between their teams and count again: coverage falls from 8 to 5. Here the mirror is hard to put down to luck. Notice what the sum does **not** say: it does not know whether the teams were set up around the system or the system grew around the teams. The numbers are invented for the lesson, and the method applies to yours.

Mauerer and colleagues took a large-scale version of this care before measuring quality. In 25 open projects, they first showed that the patterns of who touches dependent files and talks are very unlikely in randomised networks. Only then did they ask whether those patterns help the software [@mauerer2021, p. 8]. They are two questions, and the second got another answer.

## When changing the owner pays, and when talking does
The Girassol decision compared three paths without putting numbers on them. Suppose some invented hours: each change that crosses the boundary costs 8 hours when nobody agrees it, 3 when there is a conversation and 1 when everything sits in the same team. The weekly meeting costs 52 hours a month, adding up the diaries. Handing the module to another team costs 240 hours, once.

| Changes a month | Accepting the errors | Talking | Changing the owner | The change pays back against accepting in | The change pays back against talking in |
|---|---|---|---|---|---|
| 2 | 16 h | 58 h | 2 h | 17.1 months | 4.3 months |
| 6 | 48 h | 70 h | 6 h | 5.7 months | 3.8 months |
| 12 | 96 h | 88 h | 12 h | 2.9 months | 3.2 months |
| 24 | 192 h | 124 h | 24 h | 1.4 months | 2.4 months |

The middle columns are hours a month. For twelve changes, accepting costs $12 \cdot 8 = 96$, talking costs $12 \cdot 3 + 52 = 88$ and changing the owner costs $12 \cdot 1 = 12$. The change saves $96 - 12 = 84$ hours a month against accepting, and $240 / 84 = 2.9$ months.

Read it row by row. With two changes a month, changing the owner takes more than 17 months to pay back against accepting the errors, and the meeting costs more than it prevents. With 24, the change pays back in a month and a half. How often the boundary changes decides more than anyone's opinion of the ideal structure.

The sum also finds the point at which the meeting starts to pay. It costs $3m + 52$ hours, and accepting costs $8m$. The meeting wins when $8m > 3m + 52$, that is, from eleven changes a month. A boundary that changes twice a month and has a weekly meeting spends more time agreeing than repairing.

::: limite What was left out of the sum
The 240 hours do not include the person who loses work they enjoyed, nor the overload on those who receive the module, nor the serious error that shows up on the first day of term. If a single error can leave children without transport, comparing average hours stops being useful, and the decision becomes one about risk.
:::

# linhas
## Conway's "proof", line by line
The article contains an argument that its own author calls a proof, in quotation marks. It deserves a slow reading, because it says both less and more than is usually repeated [@conway1968].

1. Take a system and the organisation that designed it. Represent both as points joined by lines.
2. For each part $x$ of the system there is a group $X$ that designed it. Two parts may have the same group.
3. If there is a line between $x$ and $y$, groups $X$ and $Y$ must have negotiated an interface. So there is a line between $X$ and $Y$.
4. If there is no line between $x$ and $y$, there was nothing to negotiate, and therefore there is no line between $X$ and $Y$.
5. Conclusion: there is a correspondence that preserves structure, a **homomorphism**, from the system to the organisation.

Step 3 is the heart of it. Step 4 is wrong as logic, if taken literally: two groups may talk for a thousand reasons without their parts being connected. The slip does not bring down the conclusion, because a homomorphism needs only step 3. It matters for another reason. Step 4 is where the reading of the exact **copy** comes from, with the same number of lines on both sides.

The article's footnote is more honest still. It admits that the claim may be trivial, depending on how one defines a "meaningful" negotiation [@conway1968, note 3]. If every interface that exists counts as proof that a conversation took place, the law cannot fail, and a claim that cannot fail tells you nothing. To become science, conversation and dependency must be measured **separately**. Several problems you will see further on come from studies in which they were not.

## What can actually be proved
The article used the word homomorphism, and it can be taken seriously. Matsutani and colleagues did so in 2023 and noticed a stumble: in the strict sense, a homomorphism of graphs forbids two connected parts from having the same group, and one person alone writing a complicated program would already break the law. They propose a weaker version, in which an internal link may fold onto a point [@matsutani2023, p. 2-3]. I use that version. The proofs belong to this lesson.

::: definicao Compatible design
Let $M$ be the modules, $L$ the set of connected pairs, $f$ the function that gives the team of each module and $K$ the set of pairs of teams that talk. The design is **compatible** with the organisation when, for every pair $\{x, y\}$ in $L$, either $f(x) = f(y)$ or $\{f(x), f(y)\} \in K$.
:::

::: teorema The organisation sees only the shadow of the system
Call the shadow the set $S$ of pairs of different teams that have at least one link between their modules. The design is compatible if and only if $S \subseteq K$.
:::

::: demonstracao Both ways
Suppose the design is compatible and take a pair $\{P, Q\}$ in $S$. By definition of $S$, the teams are different and there is $\{x, y\}$ in $L$ with $f(x) = P$ and $f(y) = Q$. Since $f(x) \ne f(y)$, compatibility forces $\{P, Q\} \in K$. Hence $S \subseteq K$.

Now suppose $S \subseteq K$ and take $\{x, y\}$ in $L$. If $f(x) = f(y)$, the condition holds. If not, $\{f(x), f(y)\}$ is in $S$ by definition, and therefore in $K$. The design is compatible.
:::

The result is modest and useful. Several different systems have the **same** shadow. A tangle of two hundred links between two teams and a single clean interface between them cast the same line. The organisation can suit both. So aligned teams do not guarantee a good design: they guarantee that the necessary conversations have somewhere to happen.

::: teorema How many designs fit
If $p$ is the number of pairs of modules whose owners are the same or talk to each other, there are exactly $2^{p}$ designs compatible with the organisation.
:::

::: demonstracao Counting
A design is the choice, for each pair of modules, of connecting it or not. A pair whose owners are the same or talk may be connected or not: two choices. A pair whose owners are different and do not talk can only be left unconnected: one choice. The choices are independent. The total is $2^{p} \cdot 1 = 2^{p}$.
:::

These are Girassol's 8, 32 and 64. Each blocked pair halves the space, and with many modules the cut is brutal: ten blocked pairs leave less than a thousandth of the designs. That is the sound part of Conway's line, that the organisation decides before anyone notices.

::: teorema Two ways to score full marks and improve nothing
For any system with at least one link between teams, congruence reaches 1 by making every team talk to every other. And, by putting every module into one team, no uncovered pair remains.
:::

::: demonstracao Direct
If $K$ contains every pair of teams, then $S \subseteq K$ and every necessary agreement is covered. If $f$ is constant, no modules have different teams, $S$ is empty, and the condition $S \subseteq K$ holds with nobody talking.
:::

The practical consequence is direct. Whoever is told to "raise congruence" has two shortcuts, and both are costly: fill the diaries or create an enormous team. Every proposal to align must bring along the bill for the conversations and the size of the groups.

## The table everyone reads is a module with no owner
The model helps to see a link that almost no diagram shows. Suppose that $n$ modules from $n$ different teams read and write the same table. The diagram of services draws no arrow between them, because none calls another.

::: teorema The price of not naming the table
If the table has an owning team and the others use it through that team, the shadow of the system has $n - 1$ pairs when the owner is one of the $n$ teams. If nobody owns it and any team can change the meaning of a column, the shadow has $n(n-1)/2$ pairs.
:::

::: demonstracao Counting pairs
With an owner, each of the other $n - 1$ teams depends on the owner, and none depends on another, because only the owner alters the table. That is $n - 1$ pairs. With no owner, an alteration by any team may hit any other. Every pair of teams is connected, and the pairs number $n(n-1)/2$.
:::

With four teams, that is 3 agreements against 6. With ten, 9 against 45. Giving the table an owner does not remove the dependency. It gives it an address. The other side of the coin is what Girassol lived through with the Data team: if the owner is a separate team, every change passes through a single queue. So the right question about a shared database comes in two parts: who decides the meaning of each column, and who waits for that decision. The version of this question for analytical data is in [aula:mesh2].

## How to measure both sides in a real company
The model assumes that the two lists exist. Getting them is most of the work, and the engineering of physical products has a three-step method, described in Manuel Sosa's doctoral thesis on a large aircraft engine [@sosa2000, p. 3 and 23-35].

1. **Document the product.** Those who design the components list the interfaces between them, with type and importance. The engine had 54 components in eight systems.
2. **Document the organisation.** The 54 design teams, one per component, say with whom they interacted to get the work done.
3. **Cross the two.** The interest lies in the mismatches, and they come in two kinds: a known interface with no interaction, and an interaction that no interface predicted.

The figures tell a finer story than "the mirror exists". Of the 569 interfaces, 61% had an interaction between the corresponding teams. Where there was no interface, in 97% of cases there was no interaction either [@sosa2000, p. 52]. Chance would give far less. So far, Conway and Thompson are both smiling.

```svg alt="Two bars. Between teams of the same group, 81 per cent of the interfaces had conversation, 187 of 231. Between different groups, 48 per cent, 162 of 338" legenda="Both bars measure the same thing: known technical links in which the responsible teams interacted. Compare the filled part. Crossing the boundary of a group takes conversation from 81% down to 48%. Data from Sosa's thesis."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Interfaces where the teams talked</text><text x="14" y="60" fill="#e6edf3" font-size="15" text-anchor="start">same group</text><rect x="14" y="70" width="372" height="34" rx="6" fill="#2a3139"/><rect x="14" y="70" width="301.3" height="34" rx="6" fill="#34d399"/><text x="26" y="93" fill="#0f1419" font-size="17" text-anchor="start" font-weight="700">81%</text><text x="378" y="93" fill="#e6edf3" font-size="15" text-anchor="end">187/231</text><text x="14" y="144" fill="#e6edf3" font-size="15" text-anchor="start">different groups</text><rect x="14" y="154" width="372" height="34" rx="6" fill="#2a3139"/><rect x="14" y="154" width="178.6" height="34" rx="6" fill="#fb8b8b"/><text x="26" y="177" fill="#0f1419" font-size="17" text-anchor="start" font-weight="700">48%</text><text x="378" y="177" fill="#e6edf3" font-size="15" text-anchor="end">162/338</text><path d="M14 214H386" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="236" fill="#a9b7c6" font-size="15" text-anchor="middle">the difference is a line on the chart</text></svg>
```

The difference appears at the boundary. Between teams of the **same group**, 81% of the interfaces had a conversation. Between teams of **different groups**, 48% [@sosa2000, p. 54]. The technical link was the same sort of thing in both cases, and a line on the organisation chart cut the chance of conversation almost in half. It is the most direct measure we found of the effect that the wall in the first pass illustrates.

The thesis also tells **modular** systems, with few outward interfaces, from **integrative** ones, which touch almost everything. The teams of the integrative systems attended to 54% of the interfaces that crossed groups, against 36% for the modular teams [@sosa2000, p. 55-56]. People who have to cross boundaries every day learn to cross them. In software, authentication, event logging and the register of people tend to be integrative. No division of teams isolates them, and it makes sense to give them people who enjoy moving around.

That leaves 74 interactions which no interface explained, 2% of the possible pairs [@sosa2000, p. 52 and 72]. Sosa reads them as interfaces the experts did not know existed, and they were concentrated between different systems. The conversation knew more than the design.

::: limite What an engine does not say about a program
It is one project, in one company, with data asked of people after the work was done. The author acknowledges that some interfaces and conversations may have been left out [@sosa2000, p. 70]. And the engine was the third generation of a family, with about 80% of the organisation coming from the previous one [@sosa2000, p. 24]. A new system, made by new people, tends to have a less certain design.
:::

## Last month's conversation predicts better than the architecture
Twenty years later, a master's dissertation, also from MIT, took the same table to a large agile programme in a telecommunications company. Siddharth Bajpai followed the planning of five iterations, with 19 groups among engineering teams, architecture and neighbouring areas [@bajpai2020, p. 23]. And he asked an awkward question: can you predict who will need whom by looking at the architecture?

| Prediction made from | Of the real interactions, share predicted | Of those predicted, share that occurred |
|---|---|---|
| Architecture and division of teams | 41.9% | 16.5% |
| Interactions of the previous iteration | 53.7% | 51.3% |

The values are means over the iterations [@bajpai2020, p. 29]. The architecture got fewer than half of the conversations right and, worse, announced about six for each one that took place. Looking at the previous iteration worked better. The author confirms the difference with a statistical test and warns that it is a single programme, in a single planning cycle [@bajpai2020, p. 29-30 and 37].

For Girassol, this reverses the order of the work. The list of dependencies says where a conversation **may** be needed. The record of who approached whom last month says where it **is** needed now. Start with the second and use the first to find what is silent.

## How 142 studies became one answer
The review by Lyra Colfer and Carliss Baldwin is the source that weighs most here, and the way it counted changes what can be concluded. They gathered 142 studies, of which 68 asked whether the mirror appears and 74 asked whether it pays. They classified each by hand, as mirrored, partially mirrored or unmirrored [@colfer2016, p. 2-3 and 17-19].

```svg alt="Two bars. Firms and industries, 50 studies: 70 per cent yes, 22 in part, 8 no. Open projects, 18 studies: 28 per cent yes, 17 in part, 56 no" legenda="Each bar adds up the descriptive studies of one group. Compare the green piece in the two. The tendency that dominates in firms is a minority in open projects. The numbers come from the review by Colfer and Baldwin; the percentages of the second bar add up to 101 because of rounding."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">Did the mirror appear?</text><text x="14" y="58" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Firms and industries (50)</text><rect x="14.0" y="70" width="257.4" height="38" rx="5" fill="#34d399"/><text x="143.2" y="95" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">70%</text><rect x="274.4" y="70" width="78.8" height="38" rx="5" fill="#facc15"/><text x="314.3" y="95" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">22%</text><rect x="356.2" y="70" width="26.8" height="38" rx="5" fill="#fb8b8b"/><text x="370.1" y="95" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">8</text><text x="14" y="150" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Open projects (18)</text><rect x="14.0" y="162" width="100.3" height="38" rx="5" fill="#34d399"/><text x="64.7" y="187" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">28%</text><rect x="117.3" y="162" width="59.0" height="38" rx="5" fill="#facc15"/><text x="147.3" y="187" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">17%</text><rect x="179.3" y="162" width="203.7" height="38" rx="5" fill="#fb8b8b"/><text x="281.7" y="187" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">56%</text><rect x="14" y="230" width="16" height="16" rx="3" fill="#34d399"/><text x="36" y="243" fill="#a9b7c6" font-size="15" text-anchor="start">yes</text><rect x="140" y="230" width="16" height="16" rx="3" fill="#facc15"/><text x="162" y="243" fill="#a9b7c6" font-size="15" text-anchor="start">in part</text><rect x="266" y="230" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="288" y="243" fill="#a9b7c6" font-size="15" text-anchor="start">no</text></svg>
```

In the descriptive studies of firms and industries, 35 of 50 support the hypothesis, 11 in part and 4 do not. In open projects, 5 of 18 support it, 3 in part and 10 do not [@colfer2016, p. 23 and 25]. Software is prominent in the sample, with 39 studies, and the authors themselves say that it is far from random [@colfer2016, p. 19].

The 64 normative studies of firms tell the part that presentations tend to leave out.

| Result | Studies | Share |
|---|---|---|
| Mirrored and did well | 21 | 33% |
| Partially mirrored and did well | 20 | 31% |
| Unmirrored and did well | 13 | 20% |
| Unmirrored and did badly | 10 | 16% |
| Mirrored and did badly | 6 | 9% |

The figures are from table 5 of the review, which gives a total of 64 [@colfer2016, p. 24]. The five rows add up to 70. The text we read does not explain the difference; one possibility is that some studies bring more than one result. Count in another way: of the cases that did well, 33 were not fully mirrored, against 21 that were. Partial mirroring never appears doing badly, and the authors warn why. Management researchers choose successful firms to study, so the sample shows that many successful firms behave this way, without saying how many tried it and failed [@colfer2016, p. 26-27].

What is "partial mirroring"? It is keeping the division of tasks aligned with the design while knowing more than you do. The team looks after one part and knows a little of the neighbouring ones. It costs more, and it protects against the dependency nobody had seen [@colfer2016, p. 29-30 and 41].

## The Windows Vista study, with a magnifying glass on the measure
The study quoted in the first pass deserves a close reading. Nagappan, Murphy and Basili took 3,404 Windows Vista binaries, with more than 50 million lines, and tried to predict which would fail in the six months after release. They compared six families of measures [@nagappan2008, p. 5-9].

| Measures used to predict | Precision | Recall |
|---|---|---|
| Structure of the organisation | 86.2% | 84.0% |
| Volume of code changes | 78.6% | 79.9% |
| Code complexity | 79.3% | 66.0% |
| Dependencies | 74.4% | 69.9% |
| Test coverage | 83.8% | 54.4% |
| Defects before release | 73.8% | 62.9% |

**Precision** is the share of the binaries flagged as fragile that really were fragile. **Recall** is the share of the fragile ones that the model flagged. The organisation won in both columns.

Now the magnifying glass. The eight "organisational" measures include how many people touched the binary, how many of them left the company, how many **edits** it received and at what level of the hierarchy the edits are concentrated. The number of edits also appears, under another name, in the family of code changes. And it moves almost in step with the number of people: the correlation between the two is 0.86 [@nagappan2008, p. 4, 6 and 8]. Part of the advantage may come from measuring activity rather than structure. This reservation is the lesson's own.

The study predicts and does not explain. It does not show that reorganising Windows would have reduced failures. The authors treat the result as one case, in one system, and estimate that the approach needs at least thirty people and three levels of hierarchy [@nagappan2008, p. 9]. A team of eight cannot use that table.

## Five pairs of programs and what they compare
MacCormack, Baldwin and Rusnak tested the law in another way. They compared programs with the same function, made by opposite organisations: a company, with people in the same place, and an open community, spread out. They measured how far a change in one file can reach the others, directly or indirectly, a measure explained in [aula:coesao] [@maccormack2012, p. 11-20].

| Pair | Open community | Company |
|---|---|---|
| Personal finance | 7.74% | 47.14% |
| Word processor | 8.25% | 41.77% |
| Spreadsheet | 23.62% | 54.31% |
| Operating system (Linux and Solaris) | 7.18% | 22.59% |
| Operating system (Linux and XNU) | 7.21% | 24.83% |
| Database | 11.30% | 43.23% |

In every pair, the community's program spreads change less. If it were luck, the chance of that happening in all five types of product would be $0.5^5$, about 3% [@maccormack2012, p. 17]. The exception strengthens the thesis: the open spreadsheet, the worst on its side, was made almost entirely by a few people, and one of them accounted for close to 40% of the changes [@maccormack2012, p. 21-23].

Three cautions when citing it. The version we read speaks of a difference of up to eight times, and the largest ratio in the table is $47.14 / 7.74 \approx 6.1$. The organisations were **classified** as loose or tight, not measured by their conversations. And the authors acknowledge a rival mechanism: perhaps open communities grow only around programs that were modular from birth, because nobody manages to contribute to the others [@maccormack2012, p. 25-26]. In that case the technology would have chosen the organisation, and the arrow would be Thompson's.

# quebre
## Two large studies, two answers about the same measure
Congruence was born with an encouraging result. Cataldo, Herbsleb and Carley followed 114 people, in eight teams and three cities, for 39 months. They analysed 2,375 change requests that involved more than one team. Where the conversations matched the dependencies, the request was finished sooner: on average 32% less time, adding up the four kinds of congruence they measured [@cataldo2008, p. 5 and 9].

Thirteen years later, Mauerer and colleagues looked for the effect in 25 large open projects. They found no statistical relationship between congruence and defects, nor between congruence and the volume of changes, in any period. Worse: the direction of the small relationship that did appear shifted over time, so that the same arrangement coincided with good results in one year and poor ones in the next [@mauerer2021, p. 1 and 20].

::: debate Does congruence help or not?
The two sides measured different things. Cataldo measured **time** to close a request, inside **one** company. Mauerer measured **defects and rework** in **open projects**. Mauerer and colleagues also reread the other group's figures: the coefficients for congruence are small next to those of factors such as the priority of the request, and changing a priority takes a click, while changing teams takes months [@mauerer2021, p. 20-21].

Each side is right under its own conditions. If the question is how long a request waits when it crosses teams in a company, Cataldo's evidence is the closest. If the question is whether aligning teams reduces defects, the largest sample available says that no effect can be seen. The authors of the negative study leave a door open themselves: their projects had middling coupling, and the effect may appear in heavily tangled systems [@mauerer2021, p. 21].
:::

One detail of the first study changes practice. The effect appeared when dependency was measured by **files that change together**. When it was measured by function calls, almost all of it vanished [@cataldo2008, p. 7-9]. The dependencies that call for conversation are, in good part, the ones nobody has written down anywhere. Anyone drawing up the list of links from the diagram or the imports alone draws up the wrong list.

Kwan, Schröter and Damian add some discomfort. In an IBM project, the relationship between congruence and a successful build existed only for certain kinds of build, and in some situations it was reversed. Many builds with zero congruence succeeded [@kwan2011]. Of that article we read only the abstract. One possible reading, which is the lesson's own: people who talk a great deal may be talking **because** the change is hard. Conversation would be the thermometer of the fever.

Outside software, there is a sign similar to Cataldo's. At a car manufacturer, the mismatch between the network of components and the network of communication was associated with more warranty repairs [@gokpinar2010].

## One floor apart, in a company of twenty programmers
Many people assume that the law matters only in huge companies. For six months, Amrit and colleagues followed a Dutch company making software for town councils, with about fifty people, twenty of them developers, in three teams [@amrit2012, p. 9]. They crossed repositories, defect records and interviews.

At the level of files, there was no gap: those who touched the same module sat in the same room or wrote to each other. The gap appeared one level up, between the three large parts of the architecture [@amrit2012, p. 12]. The team in charge of the business rules worked on another floor, and the authors point to physical isolation as the probable cause [@amrit2012, p. 19]. The managers already knew that conversation between the teams was poor. The **size** of the problem, once drawn, surprised them all [@amrit2012, p. 22].

The lesson for your own list of links is one of scale. Do the sum at two levels: files and large parts. A team may look perfect at the first and be blind at the second. It is a case study, in which the missing conversation was identified by hand.

::: debate Is unexpected conversation a defect or a discovery?
**For the book *Team Topologies*, it is a sign to investigate.** If two teams should not need each other and are always talking, something has failed: a poor interface, a missing part. It recommends reducing conversation between teams to the minimum that allows safe delivery, and accepts putting two teams on different floors or in different buildings to firm up a boundary [@skelton2019, ch. 2].

**For the research cited here, the floor of distance was the likely problem** [@amrit2012, p. 19]. And partial mirroring, in which each team knows a little more than its part demands, does not appear going badly among the cases the review gathered, with the selection bias already discussed [@colfer2016, p. 24, 26-27].

**Where each side is right.** The book itself separates discovering from executing, and asks for conversation during discovery [@skelton2019, ch. 2]. Distance serves when the link is already known. Before that, it hides what nobody knew they needed to ask. The book's advice comes from practice, with no measurement. The synthesis is the lesson's.

The book adds one inexpensive clue: the **tool** also shapes the conversation. Two teams that need to collaborate and record incidents in separate systems will talk less [@skelton2019, ch. 2]. When listing who talks to whom, list as well who can see whose screen.
:::

## Visitors bring more failures, and they have a good reason
Bird and colleagues looked at Windows Vista and Windows 7 from another angle: ownership. They called anyone who made a small share of a binary's changes a minor contributor. The more minor contributors, the more failures, even after allowing for size, volume of changes and complexity [@bird2011, p. 7].

The most useful finding comes next. Almost everybody was the owner of one binary and a visitor to others. And the visit had a logic: whoever looks after program A tends to touch program B **because A depends on B** [@bird2011, p. 7]. The person crosses the boundary to solve their own problem and repairs the neighbour without knowing it well.

That turns each visit into a signal. A boundary that receives many visitors is a boundary that does not serve those who depend on it. The authors' recommendations suit a team of any size: review what comes from outside with more care, talk to someone who knows before changing, and test the parts with no clear owner first [@bird2011, p. 10]. They warn that the result comes from a house with strong ownership, and that open projects may behave differently.

## Open projects serve as proof for both sides
MacCormack uses open projects as evidence **for** the law. Colfer and Baldwin use open projects as evidence **against** it. Carliss Baldwin signed both papers, and there is no inconsistency: the measure changed.

In the first, the organisation is a label (loose or tight) and the system is measured as a whole. A loose organisation made a loose system. Mirror. In the second, the question is fine-grained: do the people who touch dependent parts talk to each other? In many open projects they do not, or the groups form and dissolve within days [@colfer2016, p. 25 and 37-38].

How do they work without talking? Through the system itself. Each person looks at the state of the system, changes a part, publishes it and sees what happens. Biology calls this way of coordinating through marks left in the environment, as ants do, **stigmergy**. The authors note that it works when the task can be done without predicting what the other person will do, and when the object is transparent and changes are cheap to undo [@colfer2016, p. 37-39].

This has an immediate use. A repository everyone can read, tests that report the error within minutes and a history that lets you go back **replace** some of the conversations.

## When the measure proves itself
A 2025 study related the modularity of systems to the collaboration network of those who made them, found a strong link and concluded in favour of Conway. The network, however, was built like this: two people are connected when they recently touched the **same code** [@grewe2025]. We read only the abstract, and the doubt it leaves is serious. If the system is divided into small parts, fewer people touch the same part, and the network becomes looser by construction. The mirror appears because both sides came out of the same data.

The caution applies to your own work. "The teams that edit the same repository most are the most connected" tests nothing. To test, the conversation has to come from another source: diaries, comments, a direct question to people.

A 2026 result points the same way. Li and Janes measured, in open microservice systems, how focused the contributors to each service are and how much people move between services. The two measures hardly go together [@li2026, p. 1-3]. A focused team may still be crossed by many people from outside.

## The interface hides the detail and the person as well
The classic recipe for depending less on conversation is to hide decisions behind a stable interface, an idea dealt with in [aula:ocultar]. Cleidson de Souza, of the Federal University of Pará in Brazil, spent eleven weeks inside a software company with that method in full use. He and his co-authors saw the interface play three roles: a contract between teams, a boundary between teams and a subject of conversation [@desouza2004, p. 3-5].

They also saw three failures.

- **Instability.** The interfaces changed, and their consumers asked in meetings whether a given one was about to change again.
- **Incompleteness.** They described names and types, and left out details the other side needed. The problems appeared at integration.
- **Lack of awareness.** Teams that depended on the same component did not know about each other and duplicated work. Some people avoided approaching their counterpart so as not to seem to be chasing them [@desouza2004, p. 5-6].

The third failure is the one Conway did not foresee. The contract that made the conversation unnecessary also erased the knowledge of **whom** to talk to when it became necessary again. The remedy is cheap: every interface carries the name of a team and the list of those who use it.

## The spacecraft lost in a well-specified interface
On 23 September 1999, the Mars Climate Orbiter fired its engine to enter orbit around Mars and never answered again. The NASA board that investigated the loss found a root cause one line long: a file generated on the ground gave the impulse of the thrusters in pound-force seconds, and navigation read it in newton seconds. The effect was underestimated by a factor of 4.45 [@nasa1999, p. 16].

The story is usually told as a programmer's slip. Read the report with this lesson in hand, and four other things appear.

- **The interface was written down.** The specification document stated the units. It was not followed, and nobody on the other side checked [@nasa1999, p. 16-17].
- **The navigation team arrived late.** Another group had done the navigation during development. The one that would operate the craft came on board shortly before launch and took part neither in the testing of the software nor in the design reviews [@nasa1999, p. 19].
- **One side saw the sign and was not heard.** Since April, the data had not added up. Navigation raised its concern by email, outside the formal procedure for anomalies, and those operating the craft did not grasp how serious it was [@nasa1999, p. 18 and 22].
- **One decision went untold.** Engineering had dropped a daily manoeuvre that would have offset the pressure of sunlight. That increased the thruster firings, and navigation was not told [@nasa1999, p. 21].

The board listed communication between the parts of the project as a contributing cause, and described the navigation team as somewhat isolated, both from development and from its own line of management [@nasa1999, p. 22]. The technical dependency between the two groups was total: one worked out the route with the other's number. The conversation was a file.

Notice what would have prevented the loss. An automatic check of units would have caught **this** error. Someone from navigation present at the reviews might have caught this one and the others. The report recommends both to the next mission: auditing the files exchanged between the teams, and holding face-to-face meetings between navigation, development and operations [@nasa1999, p. 16 and 19]. Contract and conversation cover different risks. The contract catches what somebody has already imagined.

::: limite A well-documented disaster is still one case
Accident reports start from a known ending, and almost every organisation has failures of communication that never brought anything down. The case shows **how** a boundary with no conversation produces a loss. It does not say how often that happens.
:::

## The trap of the perfect mirror
An organisation very well aligned with today's system sees tomorrow's badly. Henderson and Clark showed this in the industry that makes equipment for printing circuits: in each generation in which the components stayed the same and the fit between them changed, the leaders stumbled. Knowledge of the old fit was built into who talked to whom [@colfer2016, p. 9 and 29; @maccormack2012, p. 5-6].

The review calls this the mirroring trap and gathers other cases, with consequences as serious as the grounding of two fleets of aircraft [@colfer2016, p. 29]. An MIT dissertation follows the other end of the problem at an engine manufacturer: when the architecture of the engine changes, with a new gear set between two parts, interactions appear between groups that the earlier organisation had never needed [@james2011].

There is also the opposite trap, **premature modularisation**. Ten cases in the review divided the work trusting in a modular architecture that still hid dependencies. The dependencies turned up later, were handled by improvising, and performance fell [@colfer2016, p. 26]. It is the likely fate of Girassol's four services.

## Splitting a team neither repairs nor ruins by itself
Zabardast and colleagues followed ten components belonging to one team, in a system of 1.5 million lines. The team was split in two, and the components were shared out. Week by week, the study measures the share of contributions made by the owning team and the technical debt per line, according to an automatic tool [@zabardast2024, p. 1-2].

The abstract says that, after the split, the relationship between contribution and debt reversed in five components, and suggests that contributing little makes the degradation worse [@zabardast2024, p. 1]. We went to the table of means and drew something else: the change in each component.

```svg alt="Chart with eight points. On the horizontal axis, the change in the owning team's contribution, from minus 50 to zero. On the vertical, the change in debt per line. The points are scattered and form no line" legenda="Each point is a component, with its mean after the team split compared with the mean before. To the left, the owning team came to contribute less. Above the line, debt went up. If losing contribution always made the code worse, the points would climb towards the left, and that does not appear."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><path d="M60 150.0H386M335.0 40V262" stroke="#4b5866" stroke-width="2"/><path d="M60 40V262H386" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="60" y="22" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">debt per line, change in %</text><text x="85.0" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">−50</text><text x="210.0" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">−25</text><text x="335.0" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">0</text><text x="54" y="248.0" fill="#a9b7c6" font-size="15" text-anchor="end">−30</text><text x="54" y="155.0" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><text x="54" y="62.0" fill="#a9b7c6" font-size="15" text-anchor="end">+30</text><circle cx="335.5" cy="172.3" r="7" fill="#34d399"/><text x="345.5" y="177.3" fill="#e6edf3" font-size="15" text-anchor="start">C1</text><circle cx="201.5" cy="248.9" r="7" fill="#34d399"/><text x="212.5" y="253.9" fill="#e6edf3" font-size="15" text-anchor="start">C2</text><circle cx="89.0" cy="129.8" r="7" fill="#fb8b8b"/><text x="100.0" y="134.8" fill="#e6edf3" font-size="15" text-anchor="start">C3</text><circle cx="240.0" cy="150.0" r="7" fill="#a9b7c6"/><text x="230.0" y="170.0" fill="#e6edf3" font-size="15" text-anchor="middle">C4</text><circle cx="346.5" cy="67.5" r="7" fill="#fb8b8b"/><text x="357.5" y="72.5" fill="#e6edf3" font-size="15" text-anchor="start">C6</text><circle cx="328.5" cy="203.6" r="7" fill="#34d399"/><text x="317.5" y="208.6" fill="#e6edf3" font-size="15" text-anchor="end">C7</text><circle cx="301.5" cy="109.4" r="7" fill="#fb8b8b"/><text x="291.5" y="114.4" fill="#e6edf3" font-size="15" text-anchor="end">C9</text><circle cx="250.5" cy="139.2" r="7" fill="#fb8b8b"/><text x="259.5" y="131.2" fill="#e6edf3" font-size="15" text-anchor="start">C10</text><text x="222" y="304" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">owning team's contribution, in points</text></svg>
```

Of the eight components with data from both periods, mean debt per line went up in four, down in three and stayed the same in one. Component C2 lost almost 27 points of the owning team's contribution, and its mean debt **fell** by 32%. C3 lost 49 points, and its debt rose by 6%. These sums are the lesson's own, made from table II of the article [@zabardast2024, p. 7]. The authors look at the path week by week, which means erase, and warn that the study shows correlation and makes no claim about cause [@zabardast2024, p. 14].

What do you take from it? A reorganisation disturbs who knows what. The study records sudden drops in contribution when the team splits and also when **one** experienced person leaves [@zabardast2024, p. 12-13]. Before redrawing teams, find out who carries the knowledge of each module and where that person is going.

## A Brazilian case, with gains and with a snag
In 2018, Caio Loureiro submitted to the University of São Paulo a master's dissertation on modernising a billing system at a large internet company, followed over three years. At the start, about five teams of four people worked on the old code with no clear division [@loureiro2018, p. 34]. Midway through, the area was reorganised: two large fronts became small teams by domain, such as sales, user, subscription and billing [@loureiro2018, p. 85]. The author links the change to Conway's law.

The account is balanced, and is worth more than a conference talk for that reason. Among the gains, he points to each team's deeper grasp of its domain and to somebody who, at last, answered for the system. Among the difficulties are the initial resistance, the time teams took to understand their role and the constant revision of the domains, which may not be the right ones. The most instructive point is the last: the old systems **did not respect the newly created limits**, and one system came to have more than one responsible team [@loureiro2018, p. 89].

The boxes of people changed, and the old code stayed whole. Read with this lesson's model, that **increased** the number of team boundaries inside that system, the opposite of what was wanted. The author took part in the project, it is a single case and there is no comparison with an area that did not change. Even so, it shows an order of work that the inverse manoeuvre forgets: along with the new team, somebody has to be given the task of cutting the old code along the same line, the subject of [aula:strangler].

## One service per team, the rule hardly anyone keeps in open projects
The off-the-shelf version of the inverse manoeuvre says: one microservice, one team. Amoroso d'Aragona and colleagues went to see whether this happens in 38 open projects with microservices. In 36 of them people worked on more than one service [@amoroso2023, p. 8]. The authors point out that open projects have no formal teams, and that none of those chosen was directly sponsored by a company [@amoroso2023, p. 11-12]. For companies, the study gives no answer. It shows that a service architecture **does not produce** the division of people on its own.

We found many texts that recommend the inverse manoeuvre. In this search we did not find a study that compared, with a control group, companies that reorganised teams in order to change the architecture and companies that did not. The recommendation is plausible, has good theory and little proof.

## When the boundary separates two companies
Many of your hardest boundaries run through a supplier. There is no common boss there to break the tie, and the contract is often written before anyone understands the dependency.

The review offers a telling case. A car manufacturer commissioned the windscreen wiper of a vehicle with explicit interface specifications, in the best modular style. The supplier did not understand some of them, the design failed, and the companies started again from scratch. On the second attempt, meetings in person and daily phone calls became a habit, and it worked [@colfer2016, p. 35]. The interface was written down. What was missing was the shared understanding that makes it legible.

In alliances between companies, the mirror often breaks **and the result is good**: six of the eight normative cases of alliances and consortia did well without mirroring [@colfer2016, p. 24]. What sustains this is relational contracts, agreements that rest on the expectation of continuing to work together. They ask for two things. **Credibility** is convincing the other side that you will act in good faith. **Clarity** is arriving at the same idea of what is expected of each [@colfer2016, p. 33-35].

A study of a hundred components and supply relationships at three air-conditioning manufacturers sets a limit to this. Where the component's design was stable, more separate parts came with less exchange of information, as the mirror predicts. The **performance** of the relationship, however, depended on the information exchanged, and not on whether the component was modular [@cabigiosu2012]. Translated to a software contract: a well-defined interface lets you talk less, and does not guarantee that the supplier will do well.

In practice, before signing, separate the new links from the known ones. For the known ones, write the contract and the test. For the new ones, buy **time for conversation**, with names and planned hours, and let the specification close later.

## When the organisation that designs is the State
Conway chose government as an example of an organisation that is at once the designer and the thing designed. In the note he wrote 42 years later, he said that his favourite application of the law was poverty in his country: housing, education, health and employment handled by separate structures of government [@conway1968].

Anyone who has taken the same certificate to three counters knows the effect. Each agency has its own register, because each was created with its own conversation. The person becomes the integration: they carry on paper the data that the systems do not exchange.

Brazil answered this with a statute. Law No. 14,129 of 2021, on digital government, places among its principles the interoperability of systems and the ban on demanding proof of a fact already shown by a valid document or piece of information (art. 3, XIII and XIV). It orders the bodies that provide digital services to eliminate, including through the exchange of data, unnecessary demands for documents, and to eliminate the replication of records, except for performance or security (art. 24, IV and V) [@lei14129].

Read with this lesson, the law attempts a rare manoeuvre: changing the link between the systems **without** merging the agencies. It creates an obligation to agree where there was no conversation. What it does not create by itself is a shared understanding of each field. "Address" in a health register and in a tax register may mean different things, and no article settles that. The protection of personal data also limits the exchange, and appears in the same art. 3. Anyone working on such a project should expect to spend more time in meetings about meaning than on connecting systems. We have not assessed here how much of the law has left the page.

## Letting people choose has its conditions too
If the organisation imposes the design, an attractive way out is not to impose: each person chooses where to work, and the division emerges from the tasks. Raveendran, Puranam and Warglien simulated both ways of sharing out work. Self-selection beat allocation by managers, on the matching of person to task, in one specific combination: people who are very good at few tasks, work that can be divided and availability that cannot be foreseen [@raveendran2022]. It is the portrait of an open project. Outside that combination, the advantage has to come from motivation or from what only the person knows about themselves. It is a simulation, and the result holds within the rules of the model.

Add this to the section on open projects and the conclusion becomes less romantic. Copying the way an open community works without having a system that is divisible, public and cheap to undo is copying the effect without the cause.

## A drawing ordered in secret
Marina coordinates Girassol's three teams, and she is the one who drew the map of who talks to whom. On Monday, Augusto, the chief executive, closes the door of the room.

"That number of yours, the 33% that turns into 100%. I need it on a slide by Friday. I'm going to move transport to Kitchen, merge the managers and give back two posts. And please, not a word to anybody yet."

The number exists. It is in this lesson's table. Moving transport to Kitchen takes congruence to 100%. What Augusto is asking for isn't a lie, and that is what makes the request hard.

On Tuesday, over coffee, Dalva, from Fleet, asks: "Marina, is somebody doing something to our team? I saw Augusto ask for the pay spreadsheet."

### What Marina knows and what she can't say
Augusto has a real reason for silence. A post given back has a name, a contract and rules, and human resources and legal haven't finished. Speaking early could frighten people who won't even be affected. He also has a board demanding a ten per cent cut, and thinks architecture makes the news less cruel.

Dalva wants to decide whether to take another offer, which expires on Friday. Tomé, from Kitchen, is about to receive a module and two managers without knowing it. Marina wants the boundary to improve, and is one slide away from seeing it happen.

Nicholas DiFonzo and Prashant Bordia interviewed fifteen people in management and public relations at multinationals, and contrasted two cases of restructuring, one that succeeded and one that failed. What separated them was how uncertainty was handled: successful campaigns **revealed more than they concealed** and planned collectively [@difonzo1998]. Bordia and colleagues later collected the rumours of a large public hospital going through change. Negative ones were more common than positive ones, and the people who passed them on reported more stress. Their proposal is to read a rumour as the expression of a worry [@bordia2006].

We read both abstracts. They are interviews and associations, in large organisations, and neither study says what a coordinator should do with a secret. What can be taken from them is Dalva's question: she already is the rumour. Silence didn't stop it from being born.

### Three answers to the chief executive
Handing over the slide is the shortest. Marina would get the improvement, and her own name on a cut that the number doesn't explain. Refusing clears her conscience, and somebody else will make the slide, with no reservation at all. She asked for half an hour and brought a page.

"The number is mine, and this is how I defend it. It compares three arrangements. A weekly meeting between Teaching and Fleet takes it to 67% and moves nobody. Moving transport takes it to 100%. **Neither says anything about two posts.** You may have a good reason for the cut, and it has to appear under its own name. I'll sign the page with the three rows. I won't sign the sentence 'the architecture requires it'.

"About the secret: I won't tell. I also won't say there is nothing. If I'm asked, I'll say that a decision is being studied, that I can't talk about it, and on what day there will be an answer. I need you to give me the day."

Augusto was silent for a while. He gave her the day: Thursday of the following week, with Fleet and Kitchen heard before the board. He kept the cut.

To Dalva, Marina said: "A decision is being studied and I can't talk about it. The answer comes out on Thursday the 14th. If you have something that expires before that, don't wait for me."

**The price.** Dalva understood the last sentence, took the other offer, and Fleet lost the person who knew about the boarding point. Augusto thought Marina had said too much. Tomé, when he found out, asked why she hadn't warned him. All three reactions are fair.

::: exercicio The question over coffee
You know about a reorganisation you can't talk about yet. A colleague asks whether her team is going to change. Write your answer, in up to four sentences, without lying and without revealing it. Then write what you ask for, the same day, from the person who trusted you with the secret.
:::
::: solucao
To the colleague: "There is a conversation about teams, and I can't talk about it. I won't tell you it's nothing. What I can promise is the date: by the 20th you will hear from management. If you need to decide something before that, decide with what you have." To the person who confided: "People are already asking. I need you to confirm the 20th in writing, and both teams to know before the general announcement. If the date moves, tell me, so that I can correct what I said."

**Marking, from 0 to 5.** Doesn't lie or pretend to be surprised (1). Doesn't reveal it, or leave a clue about who will be affected (1). Gives a date that somebody has confirmed (1). Recognises that the person may have a decision of their own to take (1). Takes the question back to someone who can answer it (1).
:::

If the request involves dismissals, choosing names or anything that looks unlawful, it stops being a conversation with your manager alone: go to human resources, legal or the reporting channel.

**One step up.** A principal agrees, before measuring, what the number will be used for. A map of conversations made with the teams' trust can't become a list of cuts without their knowing. Whoever is in charge looks at the order of their own steps. Augusto decided on the cut in January, looked for the reason in March and called architecture in April. Had he brought Marina in during January, with the size of the cut on the table, there might have been a design for sixteen people. What he got was a design for eighteen, with two crossed out.

## Who pays for the manoeuvre
Reorganising teams because of a design moves people. Someone loses the module on which they are the reference. Someone starts answering to another manager. A team disappears. The sentence "it is Conway's law" sounds like physics, and so closes a discussion that ought to happen: why this boundary, at whose request, and what will be done for those who lose.

Three questions help to notice abuse.

- Was the desired architecture discussed with those who will maintain it, or did it arrive finished?
- Does the expected gain have a number and a date on which it will be checked?
- Would the same improvement come from changing the boundary in the **code**, without touching the people?

The last is the one most often forgotten. If the dependency is a whim of the design, cutting the dependency costs less than moving people. Conway looks at the organisation and asks what system it will make. An architect can also look at the system and ask what conversations it demands.

There is one use that not even the manoeuvre's defenders accept. The book *Team Topologies* treats as incompatible two things that often arrive in the same announcement: reorganising to bring teams and architecture closer, and reorganising to cut staff or give a manager territory [@skelton2019, ch. 2]. If the announcement carries both, Conway's law is there as decoration.

# agora
## Exercises, from the notebook to the examining board
::: exercicio Warm-up: congruence by hand
Four teams: Collection, Lending, Fines and Website. The system connects Collection to Lending, Lending to Fines, Website to Collection and Website to Lending. Collection talks to Lending, and Website talks to Fines. Work out the congruence and say which conversation seems to be spare.
:::

::: solucao One in four
Pairs that need to agree: Collection and Lending, Lending and Fines, Website and Collection, Website and Lending. That is four. One of them talks. Congruence is $1/4 = 0.25$.

Website and Fines talk with no link in the system. Before calling it waste, ask why. It may be a dependency the design does not show, such as a notice of a fine that appears on screen. The "spare" conversation is often the cheapest clue to a hidden link.
:::

::: exercicio Counting the possible designs
Five modules belong to three teams: two modules to team P, two to Q and one to R. Only P and Q talk. How many designs are compatible with the organisation? How many would there be if Q and R talked as well?
:::

::: solucao From 64 to 256
Five modules form $5 \cdot 4 / 2 = 10$ pairs. Inside P there is 1 pair, inside Q there is 1. Between P and Q there are $2 \cdot 2 = 4$. That makes 6 allowed pairs, and $2^6 = 64$ designs.

Between Q and R there are $2 \cdot 1 = 2$ pairs. With the new conversation, 8 are allowed, and the designs number $2^8 = 256$. The 2 pairs between P and R remain blocked. The imaginable total is $2^{10} = 1{,}024$.
:::

::: exercicio Talk or change the owner
Use the invented hours from the section “When changing the owner pays, and when talking does”. Changing the owner costs 240 hours, and the boundary changes 6 times a month. Management wants payback within 4 months. Approve or refuse, and say which number you would check first.
:::

::: solucao It depends on what you compare with
Against accepting the errors, the monthly saving is $6 \cdot (8 - 1) = 42$ hours, and payback comes in $240 / 42 \approx 5.7$ months. It misses the deadline. Against the meeting, the saving is $6 \cdot 3 + 52 - 6 = 64$ hours, and payback comes in $3.75$ months. It meets it.

If the meeting **already exists** today, the change goes through. If nobody talks today, the cheap option is to accept for now, because with 6 changes the meeting spends more than it prevents. The number to check is the 8, the cost of an error. If it is 12, the saving against accepting becomes 66 hours, and payback falls to 3.6 months. The whole decision hangs on an estimate nobody measured. Ask for the last three occurrences and count the hours.
:::

::: exercicio Reading a claim with care
A talk says: "science has proved that teams aligned with the architecture deliver software with fewer defects". Rewrite the sentence so that it becomes correct, and cite what supports it and what contradicts it.
:::

::: solucao A defensible version
"In companies, organisation and architecture tend to look alike [@colfer2016]. In one company, requests in which the conversations matched the dependencies closed sooner [@cataldo2008]. In the largest study of open projects, alignment had no relationship with defects [@mauerer2021]."

The original sentence goes wrong in three places. "Proved" does not suit studies of correlation. "Fewer defects" is precisely the result the largest study did not find. And "aligned teams" was measured in ways that are not interchangeable: same formal team, same city, comments on the same request.
:::

::: exercicio Qualifying question: the library network
The Ipê network, fictional, has 40 libraries and four teams. **Catalogue** has 9 people and looks after books and search. **Circulation** has 6 and looks after lending and reservations. **People** has 5 and looks after registration and fines. **Data** has 4 and looks after a single database used by all.

Facts gathered over three months:

- 31 changes crossed Circulation and People. The median wait was 9 days.
- 6 changes crossed Catalogue and Circulation. The median wait was 2 days.
- 44 changes needed the Data team. The median wait was 12 days.
- Circulation and People have had a weekly meeting for a year.
- Two of the four people in Data know the rules for fines. One of them has given notice and leaves in four months.
- Defects per change: 4% in Circulation and People, 5% in Catalogue and Circulation, 4% in those that pass through Data.

Management proposes merging Circulation and People, "because of Conway's law". Write an opinion of up to two pages with your recommendation, the evidence behind it, what would make you change your mind and how to measure the effect.
:::

::: solucao One possible opinion and how to mark others
**What the facts say.** The longest wait is at Data: 44 changes and 12 days. Circulation and People have many changes in common, a year of meetings and still 9 days of waiting. So a lack of conversation does not explain that wait. Part of the 9 days may **be** the Data queue, since the same changes may pass through both places. The defects are almost equal in the three cases and do not separate the options.

**Recommendation A, this solution's preference.** Before merging teams, find out how many of the 31 changes also waited for Data. If most did, give Circulation and People ownership of their own tables, starting with the rules for fines, with one of the people from Data accompanying the handover. Reason: it attacks the longest wait, and the announced departure makes it urgent to pass on the knowledge.

**Recommendation B, defensible.** Merge Circulation and People into a team of 11. The 31 changes become internal. The cost is a large team, with four subjects, and the Data queue stays the same. It is stronger if the enquiry shows that few of the 31 passed through Data.

**Recommendation C, defensible in the short term.** Leave the teams alone and simplify the dependency: reservations consults a person's standing through an interface, without reading the fines table. It is the cheapest and the simplest to undo.

**What would change my mind.** In A, finding that fewer than a third of the 31 waited for Data. In B, seeing the wait at Data grow after the change.

**How to measure.** Median wait by type of change, three months before and three after, with the boundary of Catalogue and Circulation as a comparison, because nothing changes there. If it improves too, the cause may be another.

**Suggested marking, out of 10.** Noticed that the conversation already exists and did not settle the matter (2). Connected the two waits instead of adding them (2). Treated the defects as information that does not decide (1). Considered the person's departure (1). Compared at least two options with a cost (2). Defined what would change the decision and how to measure (2). Anyone who writes only "Conway says merge" scores zero on the first two items, even if recommendation B is well written.
:::

## A small piece of research you can do
**Question.** In a real system, are the dependencies revealed by joint changes covered by conversation more than chance would explain?

**Data.** The history of a repository in which at least three teams take part, over six months. Two sources of conversation independent of the source files: recurring meetings between teams and comments on change requests. Ask for permission, work at team level and do not keep people's names.

**Method.** List the pairs of folders that changed together at least five times. Give each folder a team. Work out the share of dependencies covered by conversation. Compare it with every possible split of the same modules, or with ten thousand random ones when they are many, as in the lesson's experiment. Repeat with the dependencies declared in the source files and see whether the answer changes, as it did in Cataldo.

**Threats to validity.** Corridor conversation leaves no record. Comments on requests are born from the change itself and may inflate the mirror. Folders may have owners who are not the people working on them. One repository is one case, and the result holds for it.

**What you learn even if the answer is "nothing".** Coverage no better than chance, in a system that works well, would be an interesting result: something other than conversation would be coordinating the work, and it is worth finding out what.

# lembrar
## What is firm and what still wobbles
| Claim | Status |
|---|---|
| A compatible design is equivalent to a shadow contained in the conversations | Proved, within the lesson's model |
| In companies, organisation and system tend to look alike | Measured in many studies, non-random sample [@colfer2016] |
| In open projects the fine-grained mirror is a minority | Measured, with few studies [@colfer2016] |
| Aligned conversations shorten the wait for changes | Measured in one company [@cataldo2008] |
| Alignment reduces defects | Not observed in 25 open projects [@mauerer2021]; associated with fewer warranty repairs at a car manufacturer [@gokpinar2010] |
| Reorganising teams changes the architecture | Experienced and plausible opinion; we found no controlled comparison |

## Open questions and how to attack them
::: aberto Do the two cores coincide?
Many systems have a tangled technical core, and many projects have a core of constant people. Up to the 2016 review, no study had checked whether one corresponds to the other [@colfer2016, p. 39 and 41].

**Method:** find the technical core through the dependencies and the social core through steady participation, in dozens of projects, and measure the overlap against randomised networks. **Data:** public repositories. **Threat:** defining both cores from the same history of changes would create the mirror by construction.
:::

::: aberto Is there a point of tangling beyond which aligning starts to matter?
Mauerer and colleagues leave the hypothesis for future work: their projects had coupling close to the average, and the effect may live at the extremes [@mauerer2021, p. 21].

**Method:** choose systems with very high and very low coupling and estimate the effect in each group. **Data:** projects with a long history of defects and of conversation. **Threat:** heavily tangled systems differ in age, size and team, and any of these may be the cause.
:::

::: aberto Does changing the organisation change the system?
What is missing is the comparison that would tell Conway from Thompson. Reorganisations happen every year for reasons unrelated to architecture, such as mergers and cuts, and may serve as natural experiments.

**Method:** compare, before and after, modules whose teams were separated and modules whose teams stayed the same, in the same company. **Data:** the history of teams and of code in a large organisation. **Threat:** whoever decided the reorganisation may have chosen precisely the modules in the worst state. The study of the split team shows how other events, such as an experienced person leaving, get mixed up with the effect [@zabardast2024, p. 12-13].
:::

::: aberto What changes when part of a system is written by AI agents?
The law assumes that each part has someone who negotiated the interface. If one agent writes both sides, the negotiation disappears or moves elsewhere, perhaps into the instruction it was given. This question is the lesson's own, and we have not checked it in the literature. A workable start is to observe whether links written by agents cross team boundaries more often than those written by people.
:::

## A sheet to use on Monday
In an hour, with one person from each team in the room, fill in one sheet per boundary.

```svg alt="A sheet with five numbered fields: what crosses, how often it changes, who agrees it today, what was decided and when to review" legenda="One sheet per boundary between teams. The first three fields are facts; the last two are the decision. If field 3 is empty, that boundary goes to the front of the queue."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="14" y="12" width="372" height="258" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="14" y="12" width="372" height="34" rx="10" fill="#1b2f4a"/><text x="200" y="35" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Boundary sheet</text><circle cx="38" cy="69" r="12" fill="#6aaeff"/><text x="38" y="74" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><text x="60" y="68" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What crosses</text><text x="60" y="86" fill="#a9b7c6" font-size="15" text-anchor="start">the data, the rule or the file</text><circle cx="38" cy="111" r="12" fill="#facc15"/><text x="38" y="116" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">2</text><text x="60" y="110" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">How often it changes</text><text x="60" y="128" fill="#a9b7c6" font-size="15" text-anchor="start">counted over the last three months</text><circle cx="38" cy="153" r="12" fill="#34d399"/><text x="38" y="158" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">3</text><text x="60" y="152" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Who agrees it today</text><text x="60" y="170" fill="#a9b7c6" font-size="15" text-anchor="start">names, not job titles</text><circle cx="38" cy="195" r="12" fill="#c084fc"/><text x="38" y="200" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">4</text><text x="60" y="194" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What was decided</text><text x="60" y="212" fill="#a9b7c6" font-size="15" text-anchor="start">owner, contract, talk or accept</text><circle cx="38" cy="237" r="12" fill="#fb8b8b"/><text x="38" y="242" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">5</text><text x="60" y="236" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">When to review</text><text x="60" y="254" fill="#a9b7c6" font-size="15" text-anchor="start">date and early warning sign</text></svg>
```

::: exemplo A completed sheet
**What crosses:** the child's boarding point, from enrolment to transport. **How often it changes:** 11 times in three months, 7 of them in February. **Who agrees it today:** nobody. **Decision:** in February and March, a weekly twenty-minute conversation between Lia, from Teaching, and Caetano, from Fleet. After that, a written contract with the meaning of each field. **Review on:** 30 April, or earlier, if a child is left without transport.
:::

Notice that the sheet did not end in a reorganisation. Eleven changes in three months are fewer than four a month. By the sum with the invented hours, that pays for neither a permanent meeting nor a change of owner. What decides here is how serious an error is at the start of the year, and that calls for a conversation with an end date.

**When not to use it.** A single team, of up to a dozen people, already talks all the time. A boundary that has not moved for a year lives well with the contract it has. And a conflict between two managers is not an architecture problem: treating it with a diagram only delays the right conversation.

## Four answers to a boundary, and when each one serves
The sheet asks for a decision. There are four, and the table runs from the cheapest to the most expensive.

| Answer | It serves when | Sign that it no longer serves |
|---|---|---|
| **Accept** | It changes little and the error is cheap to undo | An error reached the public, or changes went above ten a month |
| **Written contract** | The meaning is stable, and both sides explain it the same way | The same doubt comes back for the third time |
| **Conversation with an end date** | The link is new, and each side has to predict the other | The date has passed and the agenda is still full |
| **Change the owner** | It changes a great deal, and one side cannot evolve its part | The team that received it started running late on both subjects |

The "ten a month" comes from the lesson's invented hours. Redo the sum with yours. The column on the right is the part that tends to be missing from decisions about organisation: they are born with no date and no sign of an end, and so they pile up. Recording the decision with its reason and a trigger for review is the subject of [aula:adrvivo].

There is a fifth answer, which is not on the sheet because it changes the system rather than the organisation: **remove the link**. If meals does not need the full list of enrolments, and only the total per school, some of the conversations lose their reason to exist. Ask about it before the other four.

## What would make this lesson change its mind
The recommendation to start from the list of dependencies and conversations rests on an effect on **time**, seen in one company, and on a general pattern. It would lose strength if studies in several companies showed that waiting time does not change with conversation. It would gain strength from a reorganisation studied with a comparison group. Until then, treat the law as Conway treated it in his closing paragraphs: a reason to keep the organisation able to change its mind [@conway1968].
