# ideia
## Two histories, the same system
The short part says that the finished system shows what was done and the ADR keeps the reason. It is worth asking whether that is a matter of care. With a well-made system and clear names, would the reason not show?

No, and we can prove it.

::: teorema The finished system does not determine the reason
Consider all the decision histories a team might have lived through, and the rule that takes each history to the system it left behind. If two histories with different reasons lead to the same system, no examination of the system, however good, can tell them apart.
:::

::: demonstracao
Examining the system means following a rule that takes the system and returns a reason. For the same system it always returns the same answer. If histories $h_1$ and $h_2$ have different reasons and produce the same system, the answer will be wrong for at least one of them.

It remains to show such a pair. In $h_1$, the team shows "pending" because 3 in every 100 activations fail. In $h_2$, it shows "pending" because a regulation requires a notice until confirmation. The screen is the same, letter by letter.
:::

The difference has a practical consequence. In $h_1$, if the failures end, the screen can change. In $h_2$, it cannot. Someone who has only the system is betting on one of the two histories, and gets no warning of it.

What gets lost is the **paths that were not taken** and the **reasons for not taking them**. They leave no mark on the product. If nobody writes them down, the only copy is in the heads of those who were there.

## What it is, precisely
::: definicao Architecture decision record
A short, dated text, attributed to people, about **one** decision that affects the structure, the qualities or the limits of a system. It gives: the facts and assumptions on which the decision rested; the options considered; the choice; the reason for each rejection; the expected effects, good and bad; and what would trigger a review.
:::

The definition is the lesson's own. Three properties follow from it, and they help to judge any template:

1. **It is dated testimony.** It says what was known on 7 May, not what is true today.
2. **It is about a choice.** If no other option was possible, what exists is a constraint, and it fits on one line of context.
3. **It serves someone who was not present.** Michael Nygard asks us to write as if in conversation with a person who will develop the system in the future [@nygard2011].

## An idea from 1970 that took forty years to become short
Keeping the reasoning of a project is older than the name ADR. The history explains why the format is so lean.

**1970: discussing by issues.** Werner Kunz and Horst Rittel proposed IBIS, a system for organising debates into issues, positions and arguments. Antony Tang's thesis tells what happened over the following ten years: several attempts at using it, and none got past the pilot stage [@tang2007, p. 30]. Graphical versions followed, along with notations for comparing questions, options and criteria. They captured the entire debate. The price was getting someone to type it in.

**1986: faking it honestly.** David Parnas and Paul Clements published a paper with a provocative title, about a rational design process and how and why to fake it. Their thesis is that nobody designs in a perfectly rational way, and that it still pays to produce the documents that a rational process would have left behind [@parnas1986, p. 1]. It contains a rule that practice took decades to rediscover: record every alternative considered and rejected, with the reason for each rejection [@parnas1986, p. 10].

**2005: architecture seen as decisions.** Jeff Tyree and Art Akerman argued that documenting the major decisions makes the architecture more transparent to those affected by it. In the same year Anton Jansen and Jan Bosch proposed seeing architecture as a set of decisions. Uwe van Heesch, Paris Avgeriou and Rich Hilliard cite both among the works that proposed templates for what to record about each one [@heesch2012, p. 1].

**2011: one page, kept with the project.** Nygard made three cuts. Instead of one large document, a small file per decision. Instead of a dedicated tool, plain text in the same folder as the program. Instead of a complete debate, context, decision, status and consequences [@nygard2011]. The article itself is written in the format it proposes.

**2025: public policy.** In November 2025 the United Kingdom government published a framework for decision records in the public sector, with levels that run from a single team to the whole of government [@govuk2025].

```svg alt="Vertical timeline with five milestones: 1970, IBIS; 1986, Parnas and Clements; 2005, architecture as decisions; 2011, Nygard's ADR; 2025, United Kingdom" legenda="From top to bottom. The record shrank until it fitted into the routine, and along the way the rejected option lost its own place."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M84 26V290" stroke="#64748b" stroke-width="3"/><circle cx="84" cy="36" r="8" fill="#c084fc"/><text x="66" y="42" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">1970</text><text x="106" y="37" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">IBIS</text><text x="106" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">keeps the whole debate</text><circle cx="84" cy="96" r="8" fill="#6aaeff"/><text x="66" y="102" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">1986</text><text x="106" y="97" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Parnas and Clements</text><text x="106" y="118" font-size="15" text-anchor="start" fill="#a9b7c6">ask for the rejected options</text><circle cx="84" cy="156" r="8" fill="#34d399"/><text x="66" y="162" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2005</text><text x="106" y="157" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">architecture as decisions</text><text x="106" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">templates with many fields</text><circle cx="84" cy="216" r="8" fill="#facc15"/><text x="66" y="222" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">2011</text><text x="106" y="217" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Nygard's ADR</text><text x="106" y="238" font-size="15" text-anchor="start" fill="#a9b7c6">one page, with the project</text><circle cx="84" cy="276" r="8" fill="#f472b6"/><text x="66" y="282" font-size="16" text-anchor="end" fill="#f472b6" font-weight="700">2025</text><text x="106" y="277" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">United Kingdom</text><text x="106" y="298" font-size="15" text-anchor="start" fill="#a9b7c6">guidance for government</text></svg>
```

The cut that made the format popular also removed a part. Nygard's template has no place of its own for the alternatives. Parnas and Clements demanded them. Martin Fowler, in 2026, recommends listing the serious alternatives with their pros and cons [@fowler2026]. The part "Predict" shows that this is precisely the piece most often missing in practice.

## Five templates, five bets
| template | what it has besides context, decision and consequences | the bet |
|---|---|---|
| Nygard, 2011 [@nygard2011] | status | being read depends on being short |
| MADR, version 4 [@madr4] | decision drivers, considered options, people consulted and informed, confirmation | the comparison is the heart; and someone checks that it was carried out |
| AWS guide [@awsadr] | an owner, a review meeting, a list of participants | the process matters as much as the text |
| United Kingdom, 2025 [@govuk2025] | parties consulted, supporting documents, level of the decision-makers | the record also serves to escalate a decision, or not to |
| Fowler, 2026 [@fowler2026] | alternatives, level of confidence, what would trigger a review | a decision is a bet and should say how much it is trusted |

None is the right one. Choosing between them is a trade-off, in the sense of the lesson [aula:tradeoff]: each extra field informs the reader and charges the writer. The part "Line by line" proposes a criterion for deciding which fields stay.

## The rival tradition: propose in public before deciding
Open source communities reached the same problem from another side. They have no room to meet in. The people who decide live in different countries, and many of those affected have never been introduced. Their solution was the **written proposal**, discussed for weeks before the decision.

The Python language uses PEPs. The document that governs the process asks for a section of rejected ideas, with the reasoning for each rejection, and gives two motives: to keep the thinking behind the final version and to stop the same ideas from returning to the discussion [@pep1]. The proposer must also document dissenting opinions. A rejected proposal stays published, because the text considers it important to have a record of that fact [@pep1]. The Rust language asks in its very template: why should we **not** do this? What other designs were considered? What is the impact of doing nothing [@rustrfc]?

| | ADR | public proposal |
|---|---|---|
| moment | at the decision, or soon after | weeks before |
| length | one or two pages | whatever it takes |
| who reads it | those who maintain the system | anyone affected |
| rejected option | a line or a paragraph | a section |
| typical failure | recording only the winner | discussing without end |

A public proposal does not guarantee the record. Pankajeshwara Sharma, Bastin Savarimuthu and Nigel Stanger searched the messages of the Python community for the reason that led each proposal to be accepted or rejected: consensus, the leader's decision, lack of support. Out of 248 decided proposals, they found an explicit reason for 193 [@sharma2021, p. 2-3]. In a community that writes everything down and asks for reasons, **for more than one decision in five, no written trace was found of how it was taken**. And the search took three months of full-time work [@sharma2021, p. 3].

The two traditions complement each other. Large decisions that affect many people call for a proposal. The ADR is the summary that remains when the discussion is over.

## Neighbours that look like an ADR
- **Minutes.** They tell who said what, in order of speech. The ADR tells the outcome, in order of reasoning.
- **Commit messages.** They explain a small change. Yingchen Tian and colleagues read almost 1,600 of them in five very active open source projects. In about 44%, the why or the what was missing [@tian2022, p. 6]. Even the good ones speak of the change, not of the options left behind.
- **Design documents.** They describe the whole proposal, with several decisions inside. They are the subject of [aula:docdesenho].
- **Policies and standards.** They apply to future cases. An ADR may create a standard, but it records the moment in which it was chosen.
- **Risk registers.** They say what may go wrong and who is watching. The ADR says why that risk was accepted.

## What deserves a record
Nygard's criterion is the decisions that affect structure, qualities, dependencies, interfaces or construction techniques [@nygard2011]. In practice the boundary is awkward. In the study by Bardha Ahmeti and colleagues at a Swedish company, which we will look at in detail, a person responsible for architecture said that the hardest thing was deciding whether something counted as a decision or as ordinary maintenance [@ahmeti2024, p. 12].

The lesson [aula:decisao] gave one ruler: the cost of turning back and how many teams change together. There is a second, useful when the first ends in a tie: **will someone who was not here find this strange?** Whatever looks like a mistake to a newcomer, and is not one, deserves a record even when it was cheap.

# imagine
## The note that was not there
The note on the water valve gets the main point right: whoever shut it knew something that whoever arrives does not. It misleads on two points.

The first is that a shut valve **can be seen**. The red tape draws attention and provokes the question. An architecture decision almost never shows. Nobody trips over an option that was rejected. That is why the ADR needs a path leading to it: a number in the description of the screen, a link in the error, a line on the service's page.

The second is that the note may be **wrong**. The pipe was replaced last month and nobody took the paper down. A written reason has an authority that a remembered one lacks, and so an expired record can be worse than none. The lesson [aula:adrvivo] deals with that problem.

## When the whole house forgot
There is a public case of a note lost on a large scale. In the late 2000s the United States needed to remake part of an old warhead, the W76. It uses a material code-named Fogbank. The oversight body of the US Congress reported that the agency responsible had lost the knowledge of how to manufacture it. It had kept few records of the process in the 1980s, and almost everyone with experience of production had retired or left. Solving the production problems cost 69 million dollars, and the programme fell at least a year behind [@gao2009].

The case calls for two caveats. What was lost there was *how to make*, not *why to choose*. And the report does not blame forgetting alone: the agency had a plan for this risk and did not carry it out properly [@gao2009]. Even so, it shows the complete mechanism. Scarce records cause no trouble while the people are there. The bill arrives when both are missing at the same time.

# preveja
## "We won't forget this"
The lesson's question was about what Noé would be able to find out. The prediction that teams get wrong comes earlier: thinking that they will remember.

Antony Tang heard from 81 practitioners with at least three years' experience in development, in a survey that was part of his thesis at Swinburne University, in Australia. Four in ten said that they often forget the reasons for their own decisions [@tang2007, p. 70-71]. Faced with a system they had not designed, 80% agreed that, without the written reason, they may not understand why certain choices were made [@tang2007, p. 71].

These are opinions about oneself, from people who agreed to answer: there were 127 responses to 547 invitations, and 81 were usable [@tang2007, p. 59]. But the thesis also has a more direct test. Tang asked nine experts in payment systems, with 16.6 years of experience on average, to examine the high-value transfer system of a branch of China's central bank. Nearly all of them had worked on it or on something similar [@tang2007, p. 124]. They were given the original specification and questions about the reasons for the design.

| question | found it in the document | remembered | deduced | guessed |
|---|---|---|---|---|
| how the system withstands failures | 6 | 3 | 4 | 2 |
| why three separate layers | 1 | 5 | 6 | 3 |
| why asynchronous messages | 1 | 4 | 4 | 5 |
| why one connection per bank | 3 | 4 | 1 | 6 |

Each person could use more than one route, which is why the rows add up to more than nine [@tang2007, p. 125-127]. Notice the change from the first row to the others. The specification answered **what** the system does. When the question became **why**, the most experienced people anyone could find turned to deducing and guessing.

The second row holds the best detail. The common deduction was that the three layers were there to deal with different protocols. The recorded reason was another: an international group of experts, at the time, had demanded that the layers be physically separate. On learning this, some people judged that the design was not even the best one [@tang2007, p. 126]. **Whoever guesses a technical reason for an old demand protects a design that nobody needs to defend any more.**

The study is small, with a single system and participants chosen for convenience, as the thesis acknowledges [@tang2007, p. 124]. It does not prove a law. It shows that experience does not replace a record.

## What people leave out
Ask a team to predict the weakest part of its own records, and it usually answers "the details". The data point somewhere else: whatever weighs against the choice.

In Tang's survey, 62% considered a design's weakness important. Only 36% recorded it often [@tang2007, p. 69]. With constraints, the difference almost vanishes: 88% and 83%. He raises the hypothesis that designers look, without noticing, for reasons that favour the choice and pay less attention to those against it [@tang2007, p. 65].

```svg alt="Bars in pairs. Constraints: 88% find them important and 83% record them. Trade-offs between options: 64% and 49%. Weaknesses: 62% and 36%" legenda="Answers from 81 practitioners in Tang's thesis. Compare the distance between the two bars: it grows as the information weakens the choice."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">■ finds it important</text><text x="384" y="26" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">■ often records it</text><text x="16" y="58" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Constraints</text><rect x="16" y="67" width="282" height="18" rx="3" fill="#6aaeff"/><text x="305.6" y="82" font-size="15" text-anchor="start" fill="#e6edf3">88%</text><rect x="16" y="89" width="266" height="18" rx="3" fill="#facc15"/><text x="289.6" y="104" font-size="15" text-anchor="start" fill="#e6edf3">83%</text><text x="16" y="138" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Trade-offs between options</text><rect x="16" y="147" width="205" height="18" rx="3" fill="#6aaeff"/><text x="228.8" y="162" font-size="15" text-anchor="start" fill="#e6edf3">64%</text><rect x="16" y="169" width="157" height="18" rx="3" fill="#facc15"/><text x="180.8" y="184" font-size="15" text-anchor="start" fill="#e6edf3">49%</text><text x="16" y="218" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Weaknesses</text><rect x="16" y="227" width="198" height="18" rx="3" fill="#6aaeff"/><text x="222.4" y="242" font-size="15" text-anchor="start" fill="#e6edf3">62%</text><rect x="16" y="249" width="115" height="18" rx="3" fill="#facc15"/><text x="139.2" y="264" font-size="15" text-anchor="start" fill="#e6edf3">36%</text></svg>
```

Almost twenty years later, with another method, the picture is similar. Nicolás Miccio, Antonela Tommasel and Andrés Diaz-Pace, from Argentina, studied 4,316 ADRs from 547 open source projects, with the help of a language model checked by sampling [@miccio2026, p. 6-9]. The context and the decision were almost always present and well written. The part on considered options was the most troubled: it was missing or misplaced in most records and, when it was there, it often failed to do its job [@miccio2026, p. 13].

The study compared the texts with the MADR template, which requires options, and many projects used another. Besides, an automatic judge makes mistakes. Even so, the authors draw a conclusion that serves as a warning: records from open source projects should not be taken as examples to copy, because they teach people to keep the solution and forget the trade-off [@miccio2026, p. 14].

Together, the two pictures correct a common prediction. The team thinks it will lack the willingness to write. It lacks more than that: it fails to write **whatever weakens its own choice**.

# rodar
## How long a team's memory lasts
The case of ADR 7 depends on a fact that looked small: Lia and Tomás moved to another area. How far can we count on the presence of those who decided?

::: teorema The chance that someone remains
If $k$ people took part in the decision, each stays from one year to the next with probability $s$, and departures are independent, the chance that at least one remains after $t$ years is
$$ R(t) = 1 - (1 - s^t)^k $$
:::

::: demonstracao
Each person is still there after $t$ years with probability $s^t$, and has left with probability $1 - s^t$. By independence, all of them have left with probability $(1 - s^t)^k$. At least one remaining is the opposite case.
:::

Work out the fifth year, with three people and 20% leaving each year, invented numbers. Each one is still there with a chance of $0.8^5 = 33\%$, and has left with a chance of 67%. All three have left with a chance of $0.67^3 = 30\%$.

| After | Someone remains | Nobody remains |
|---|---|---|
| 1 year | 99% | 1% |
| 2 years | 95% | 5% |
| 3 years | 88% | 12% |
| 5 years | 70% | 30% |
| 8 years | 42% | 58% |

With three people and 20% leaving each year, the first year is deceptive: there is almost always someone to ask. In the fifth, for three decisions in ten nobody is left. In the eighth, for more than half.

The sum is optimistic on two counts. People leave together, when a project ends or an area is cut, and then independence fails for the worse. And those who stay also forget, as Tang's survey indicated. The model is good for one thing: showing that **a missing record starts to hurt only after the time for writing it has passed**.

## When writing pays for itself
Writing costs something. Pretending that it does not is a good way to see the practice abandoned within three months. A short model helps to decide where to spend.

Let $c$ be the time to write, $p$ the chance that someone needs the reason, $n$ the number of times it is consulted in that case, $r$ the time to reconstruct the reason without a record and $\ell$ the time to read. Writing pays when
$$ p\,n\,(r - \ell) > c \quad\Longleftrightarrow\quad p > \frac{c}{n\,(r - \ell)} $$

For the pending account, writing takes 1 hour. If someone needs the reason, they will consult it 3 times, and each time saves $3 - 0.25 = 2.75$ hours. That is 8.25 hours saved. It breaks even at $1 / 8.25 = 12\%$.

| Decision | Writing | Chance of need | Consultations | Without a record | With a record | Saves, on average | Breaks even at |
|---|---|---|---|---|---|---|---|
| database | 2 h | 60% | 4 | 5 h | 0.25 h | 11.4 h | 11% |
| pending account | 1 h | 50% | 3 | 3 h | 0.25 h | 4.1 h | 12% |
| button colour | 1 h | 10% | 1 | 0.5 h | 0.25 h | 0.03 h | never |

The values are invented, and the lesson is in the last column. For the choice of database, an 11% chance that someone will ask already pays for the two hours of writing. For the button colour, no chance does. The rule "document everything" and the rule "document nothing" fail for the same reason: they ignore that $r$ varies a great deal from one decision to another.

The formula leaves out the largest cost. It counts the time to *reconstruct* the reason. It does not count the damage of reconstructing it **wrongly**, as the payment system experts did with the three layers. So it gives a floor, not the value.

What does writing cost, when measured? Van Heesch and colleagues followed a project that recorded decisions in three kinds of view, fuller than an ADR. The whole job took about 0.65% of the development effort, or 39 minutes in every 100 hours [@heesch2012, p. 15]. It is a single project, supported by the people who proposed the method. As an order of magnitude, it dismantles the argument that there is no time.

## A record that nobody finds is worth nothing
The formula hides a third chance: that the record is **found** by whoever needs it. Call it $a$. The gain becomes $a\,p\,n\,(r-\ell)$. If only one person in four finds the text, the database decision needs a 42% chance of being consulted to break even, not 11%.

People do search. In Tang's survey, three in four of those who did maintenance said that they often consult the documentation before changing the system [@tang2007, p. 70]. But they search at the point where the doubt arises: in the program, in the alert, on the configuration screen. Almost nobody opens the folder of decisions out of curiosity.

So an hour spent bringing the path to that point yields more than an hour spent improving the text. The ADR's number in a comment beside the strange line takes ten seconds. It is the investment with the best return in this lesson.

## If it pays, why is it not done?
In Tang's survey, the reason most often given for not recording was lack of time or budget, with 60.5%. Lack of standards came next, with 42%. Only 9.9% said that recording is not useful [@tang2007, p. 67]. People believe in the value and do not do it.

Economics has a way of describing this. The cost falls on the writer, today. The benefit goes to someone else, later. Jonathan Grudin described the pattern in 1994, when he studied why group work tools failed: the disparity between who does the work and who gets the benefit is the first of the eight challenges on his list [@grudin1994]. Aviral Gupta and colleagues apply the same reading to ADRs in 2026: the designer pays at once, and the maintainer reaps later [@gupta2026, p. 1].

::: exemplo The game in numbers
A team has six people. Writing a record costs the writer 1 hour and saves each of the other five 30 minutes over the year. The group gains 2.5 hours and spends 1. The writer loses 1 and gets nothing from their own text, because they already know the reason. If each person looks only at their own account, nobody writes. All six end up worse off than if everyone did.
:::

Three remedies follow, and none of them is asking for more discipline.

1. **Give the writer an immediate benefit.** Fowler points out that the act of writing clarifies thinking, above all in a group, because it brings disagreements to the surface [@fowler2026]. Someone who writes *before* deciding gets criticism in time to use it. Someone who writes afterwards only pays.
2. **Reduce $c$.** A short template, in the place where the person already works.
3. **Make the record part of the delivery.** If a change is approved only with the record beside it, the cost stops being a favour.

The first is the strongest, and it moves the moment of writing. **An ADR yields more as the draft of a decision than as its certificate.**

# linhas
## Context: fact, assumption and forecast are three things
Lines 3 and 4 of ADR 7 are facts, and they can be checked. Many contexts mix three kinds of sentence without warning:

| kind | example | how to write it |
|---|---|---|
| fact | in April, 3 in every 100 activations failed | a number, a date and where to check |
| assumption | the core system will not change this year | "we assume that", and who can confirm |
| forecast | volume should double in December | a range, and who estimated it |

The separation matters because the three expire in different ways. A fact ages slowly. An assumption can fall in an afternoon. A forecast has a date on which it can be checked.

Nygard asks for neutral language in this part: technical, political, social and project forces, described as facts, with the tension between them in view [@nygard2011]. "Political" is there on purpose. "The management wants to launch before the competitor" is a fact that carried weight. If it is left out, the person of the future will look for a technical explanation that never existed, and will probably invent one.

### The line that nobody wanted to sign
The full context of ADR 7, further on, carries a short sentence: "the new screen goes live on 20 May". It had three versions in one day. This is the part of the story that doesn't show in the finished text.

| version | who argued for it | what it does to the reader |
|---|---|---|
| "The director, Vera, demanded the launch on 20 May" | Tomás | shows where the pressure came from, and accuses |
| nothing: take the line out | Lia | it looks as if the team chose to wait because it liked to |
| "The screen goes live on 20 May, the date of the branch campaign, confirmed by Vera" | nobody, at first | gives the fact, the cause and whom to ask |

Tomás has one good reason, and one that he takes a while to say. The good one: with three more weeks, the team would have studied how to speed up activation. Anyone who reads "not assessed" without knowing about the date will think it was carelessness. The other appears when Lia insists: "if it goes wrong in July, I want it to be written down".

Lia has two as well. The record sits in a folder that the auditors open, and putting the director's name there, in that tone, looks like a trap. And she needs Vera next month. "If I publish this, she'll never again tell me why a date is a date."

### When the reader changes what gets written
Christopher Hood described this meeting between transparency and the fear of blame in public administration. Requiring open records may change nothing, may have side effects, and may even **produce the reverse**, with less information on paper [@hood2007]. It is an article that argues a case, read in the abstract, and not a measurement.

There is a neighbouring figure. Among 950 managers in a public body, 80% said they had made at least one **defensive** decision in the past year, that is, an option that is worse for the organisation and safer for the person deciding. The main cause the authors point to is how the team reacts to a failure: looking for the culprit or looking for the reason [@artinger2018]. We read the abstract. These are answers about oneself, and the study deals with decisions, not with records. The link to the ADR is the lesson's: a text written to serve as evidence hides almost as much as a text that keeps quiet.

### Five minutes on the telephone
The way out wasn't in the text. Lia rings. "Vera, we're writing down why the screen shows 'pending'. The date of 20 May weighed on it. May I write that it's because of the campaign? And a question: with three more weeks, we'd look at an option that is left out today."

Vera takes a moment to answer. "Nobody told me that the date cost anything." She explains that the branches have already printed the material. Postponing would be expensive, and she keeps the 20th. "Write it. And write what was left out as well."

The third version was born there. The date became a fact that can be checked. "Not assessed" gained a reason. And the missing question, **what does this date cost?**, was put to the person who could answer it.

**The price of the choice.** Tomás lost the insurance he wanted: the sentence points at nobody. Lia came away with a new request, to tell Vera whenever one of her dates closes off an option, and that takes work. And if the campaign were a secret? The record would say "deadline set outside the team; reason held in a restricted place, with Lia". What it can't give is a technical reason that never existed.

::: exercicio Write the pressure as a fact
A team changed its map supplier because the company's president promised it over dinner with the new supplier. The draft record says: "chosen because it is more robust". Write the context line, in up to three sentences, and say to whom you would show it before publishing.
:::
::: solucao
One version: "The supplier was set by the president's office on 3 June, before any technical comparison. We assessed no others. From there, the team decided how to isolate the map, so that a future change costs little." I would show it to the president, or to whoever answers for that office, with a question: "is there a business reason that ought to be here?".

**Marking, from 0 to 5.** Removes the false reason (2). Says who set it and when, with no adjective and without mentioning the dinner (1). Separates what arrived ready-made from what the team decided (1). Shows the sentence to the person cited before publishing, and is willing to correct it (1). Suspicion of personal gain isn't settled in an ADR: there is an ethics channel for that.
:::

**One step up.** A principal notices when the contexts in a folder hold only technical reasons. Dates and preferences from the people in charge exist in every company; if they never appear, someone has learnt not to write them. A director reads that silence as news about herself. Vera learnt the price of her own date through a phone call that almost didn't happen. She began to say, along with every deadline, **what would make the deadline change**.

## Decision: a sentence that someone can disobey
"We will show 'pending' until the activation is confirmed" can be verified. Someone opens the screen and looks. "We will prioritise transparency with the customer" cannot. The test is to ask which change in the system would break the record. If none would, the text is an intention.

MADR reserves an optional field for this, confirmation: how to verify that the decision is being carried out [@madr4]. Part of that verification can become an automatic test, the subject of [aula:fitness].

## Alternatives: the anatomy of a good rejection
A useful rejection has four elements. The challenge in the short part asked for all of them:

1. **What was good about the option.** If nothing was, it was a straw man.
2. **The fact that brought it down.** Preferably one that is already in the context.
3. **Whose criterion it is.** "Rejected by security" differs from "rejected by us".
4. **What would bring it back.**

The second element needs care. Compare "rejected because it does not meet the latency target" with "rejected because, in the test of 12 March, it answered in 900 ms, and the limit is 300". The first closes the conversation by authority. The second lets someone repeat the test.

There is an honest rejection that almost nobody writes: "we did not assess it". The fix in the short part uses that sentence. It gives less comfort at the review and more information in the future. **An option not assessed is an open door; an option badly rejected is a door painted on the wall.**

## Consequences: for whom, how much and when
Nygard insists on listing all the consequences, not only the positive ones [@nygard2011]. Lines 6 and 7 do so, and line 7 does more: it names who pays, the person who waits and customer service.

Three questions improve this part. Worse for whom? By how much, as a range? From when will we know? "Customer service gets more questions" becomes "we expect 40 to 80 more contacts a week; Yara checks in July". Now the consequence is a forecast that can fail, and a forecast that fails teaches something.

## Which fields deserve to stay
Each field in a template is a bet on a future question. Davide Falessi and colleagues tested that idea in two experiments, with 75 master's students in all. The value of each kind of information changed with the reader's task. Keeping only what had been useful at least half the time produced about half of the full document [@falessi2013].

That gives a method for building your team's template, better than copying another company's:

1. List the three situations in which someone went back to a decision over the last year. For example: an incident, an audit, a new person.
2. For each, write down the question the person had.
3. Keep the fields that answer at least one of the questions. Cut the others.
4. Repeat the exercise in a year.

There is a floor that is not to be cut: fact, choice, rejection with its reason, what gets worse. Without them, the text stops being the record of a choice.

## Why one decision per record
The rule looks like bureaucracy. It has a reason that can be calculated.

::: lema Large records expire sooner
If a record contains $m$ independent decisions, and each changes within a year with probability $q$, the chance that the whole record is still valid after $t$ years is $(1-q)^{mt}$. It falls with every decision added.
:::

::: demonstracao
Each decision survives one year with probability $1-q$ and $t$ years with probability $(1-q)^t$. All $m$ survive together with the product, $(1-q)^{mt}$. Since $0 < 1-q < 1$, the value decreases as $m$ grows.
:::

Suppose each decision has a 15% chance of changing in a year, an invented number. With three decisions in the same record, the chance that all are still valid after a year is $0.85 \times 0.85 \times 0.85 = 61\%$.

| Decisions in the record | All valid after 1 year | All valid after 3 years |
|---|---|---|
| 1 | 85% | 61% |
| 3 | 61% | 23% |
| 6 | 38% | 5% |
| 12 | 14% | less than 1% |

With six decisions in the same file and a 15% chance of change per year, after three years almost no record is intact. People read a page in which four parts hold and two do not, without knowing which. With one decision per file, the record expires alone and is replaced alone.

The price of the rule is fragmentation. A folder with eighty files does not show the shape of the system. For that reason van Heesch and colleagues propose other views besides the detail of each decision, such as the view of relationships between decisions and the view of their order in time [@heesch2012, p. 4]. An index with one line per record already solves much of it.

## The chain that nobody draws
Decisions rest on decisions. Nygard already noted that the consequences of one record tend to become the context of the next ones [@nygard2011]. The trouble appears when the first one falls.

Priyabanta Sandulu, Islam Mesabah and Sebastian Vollmer studied this in 2026, with 1,060 ADRs from 36 repositories. They called a **premise** an earlier decision that, if it were reversed, would force a review of the current one [@sandulu2026, p. 2]. In a sample of 60 records, 58 premises had an agreed classification. In 16 of them, more than one in four, the text of the record **did not mention** the decision on which it rested [@sandulu2026, p. 2].

```svg alt="Four boxes. ADR 11 supersedes ADR 2. ADR 5 rests on ADR 2 and cites it. ADR 9 also rests on ADR 2, by a dashed line, and does not cite it" legenda="The blue and red arrows are the same kind of support. A search for ADR 2 finds ADR 5. ADR 9 goes unnoticed."
<svg viewBox="0 -10 400 292" font-family="system-ui"><rect y="-10" width="400" height="292" fill="#0f1419"/><rect x="16" y="20" width="150" height="58" rx="10" fill="#232b35" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><text x="91" y="45" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 2</text><text x="91" y="65" font-size="15" text-anchor="middle" fill="#d3dde8">superseded</text><rect x="234" y="20" width="150" height="58" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="309" y="45" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 11</text><text x="309" y="65" font-size="15" text-anchor="middle" fill="#d3dde8">new decision</text><rect x="16" y="180" width="150" height="58" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="91" y="205" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 5</text><text x="91" y="225" font-size="15" text-anchor="middle" fill="#d3dde8">cites ADR 2</text><rect x="234" y="180" width="150" height="58" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="309" y="205" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">ADR 9</text><text x="309" y="225" font-size="15" text-anchor="middle" fill="#d3dde8">cites nothing</text><path d="M234 49H176" stroke="#34d399" stroke-width="2.5"/><path d="M166 49l11 -6v12z" fill="#34d399"/><text x="200" y="14" font-size="15" text-anchor="middle" fill="#34d399">supersedes</text><path d="M70 180V88" stroke="#6aaeff" stroke-width="2.5"/><path d="M70 78l-6 11h12z" fill="#6aaeff"/><text x="82" y="124" font-size="15" text-anchor="start" fill="#6aaeff">rests on</text><path d="M270 180L146 86" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 6"/><path d="M137 79l12 2-7 9z" fill="#fb8b8b"/><text x="232" y="124" font-size="15" text-anchor="start" fill="#fb8b8b">unwritten support</text><text x="200" y="266" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">ADR 9 lost its support, and nobody knew</text></svg>
```

The classification was made by two language models and checked in part by a person, and the projects are all open source. The authors also looked for dependents that had gone stale after a replacement and confirmed few cases [@sandulu2026, p. 7]. The size of the damage, then, has not been measured. The risk is clear, and prevention costs one line: "rests on ADR 2".

Write the link in the **new** record, which can still change. When ADR 2 falls, a search for "rests on ADR 2" returns the list of what to review.

## The path around the text
The record is what remains of a process, and the process decides its quality. The AWS guide describes one that fits into a short meeting. Every ADR has an owner. The meeting starts with 10 to 15 minutes of **silent reading**, with comments in writing. Then the owner goes through each comment with the group. The outcome is one of three: accepted, returned for changes or rejected, and the rejection carries its reason, to avoid the same discussion in the future [@awsadr].

Silent reading looks like a detail. It solves two problems at once. Nobody pretends to have read. And those who speak less in meetings have the same time as those who speak more to point out a flaw.

The test of a good process is a curious one: **every so often, an ADR needs to be rejected**. If every record in the folder was accepted at first reading, they are being written after the decision, and the review has become a rubber stamp.

## Who approves depends on the reach
The British framework uses a ladder of four steps: one team; several teams in a programme; a department; the whole of government. The guidance is to decide on the lowest possible step and to go up when the decision affects people outside it. The framework is recommended at every level and mandatory only for decisions that cut across organisations [@govuk2025].

The course uses a ladder of five. It is an **original model by Sophie Pyxis**, the author of the course, published in the [adr_hub](https://github.com/sophie-pyxis/adr_hub) project. It comes from her professional experience, and we found no study comparing it with another scheme. Two questions give the level. **Who changes together?** Reach chooses the step. **What does it cost to go back?** If the answer is a lot, the decision goes up one.

```svg alt="Five stacked bars. From the smallest, at the bottom, to the largest, at the top: 1 operational, one team; 2 component, parts of one system; 3 platform, several teams; 4 strategic, one business unit; 5 principle, the whole organisation" legenda="The width of the bar is the reach. Each dot is an area that signs: one up to level 3, two at level 4, three at level 5. The arrow is a reminder that a costly undoing moves the decision up one step."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="14" y="14" width="372" height="50" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="26" y="35" font-size="16" font-weight="700" fill="#c084fc">5 principle</text><text x="26" y="54" font-size="15" fill="#e6edf3">the whole organisation</text><circle cx="368" cy="39" r="7" fill="#c084fc"/><circle cx="348" cy="39" r="7" fill="#c084fc"/><circle cx="328" cy="39" r="7" fill="#c084fc"/><rect x="14" y="72" width="320" height="50" rx="8" fill="#40243a" stroke="#f472b6" stroke-width="2"/><text x="26" y="93" font-size="16" font-weight="700" fill="#f472b6">4 strategic</text><text x="26" y="112" font-size="15" fill="#e6edf3">one business unit</text><circle cx="316" cy="97" r="7" fill="#f472b6"/><circle cx="296" cy="97" r="7" fill="#f472b6"/><rect x="14" y="130" width="264" height="50" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="26" y="151" font-size="16" font-weight="700" fill="#6aaeff">3 platform</text><text x="26" y="170" font-size="15" fill="#e6edf3">several teams</text><circle cx="260" cy="155" r="7" fill="#6aaeff"/><rect x="14" y="188" width="212" height="50" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="26" y="209" font-size="16" font-weight="700" fill="#34d399">2 component</text><text x="26" y="228" font-size="15" fill="#e6edf3">parts of one system</text><circle cx="208" cy="213" r="7" fill="#34d399"/><rect x="14" y="246" width="170" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="26" y="267" font-size="16" font-weight="700" fill="#facc15">1 operational</text><text x="26" y="286" font-size="15" fill="#e6edf3">one team</text><circle cx="166" cy="271" r="7" fill="#facc15"/><path d="M318 250V206" stroke="#facc15" stroke-width="2.5"/><path d="M318 196l-6 11h12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M318 250V206"/></circle><text x="318" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">Costly to undo?</text><text x="318" y="290" font-size="15" font-weight="700" text-anchor="middle" fill="#facc15">Go up one step.</text></svg>
```

Each step says who approves and what the page has to contain. The demands add up: level 3 also asks for what level 2 asks. Filled in for Banco Alameda:

| level and reach | example at the bank | who approves | what the page requires |
|---|---|---|---|
| **1 operational**: one team, reversible | replacing the date library on the screen | the team's technical lead | a short record |
| **2 component**: several components of one system | ADR 7: the screen, the activation and the notice to customer service | the system's technical lead | comments from the neighbours, preferably; is there personal data? |
| **3 platform**: several teams | a single notification service for every channel | architecture | mandatory comments, basic cost, attack surface (the new doors through which someone could get in) |
| **4 strategic**: one business unit | changing the supplier of the account register | architecture and business management | total cost over 3 years, privacy analysis |
| **5 principle**: the whole organisation | "personal data does not enter testing without protection" | architecture, business and legal | every field, impact assessment, audit trail, yearly review |

The level is often discovered in a conversation. Tomás opened ADR 7 as level 1: "it's our screen". Yara asked who would take the calls from people who saw "pending". The screen, the activation and the notice to customer service changed together, and the record moved to level 2. Nothing on the screen had changed. What changed was who had to be heard.

The second question shows up in small things too. The date library is level 1 while all it does is draw the screen. If it starts writing dates into millions of accounts, changing your mind means converting all of them, and the same choice becomes level 2.

Two rules hold the table up. **Level 1 does not go through architecture.** If it does, architecture becomes a queue, and teams learn to decide first and record later. **Whoever approves signs too.** "Architecture would not let us" gives way to "this was the decision, these people signed it, for this reason".

### What a program checks, and what stays with people
`adr_hub` turns part of the model into rules a program enforces. We read the code of version 3, the one in use, on 30 December 2026. It is not a copy of the table, and the differences are instructive:

| subject | in the model | in the published project |
|---|---|---|
| who approves | changes with the level | the same at every level: another person, with permission to approve; nobody accepts their own record |
| options compared | the table does not say from which level | a mandatory field from level 3 |
| cost | basic at 3, over three years at 4 | a mandatory field from level 4 |
| privacy | a question at 2, an analysis at 4 | a mandatory field from level 4 |
| linked evidence | not a row in the table | without it, levels 4 and 5 are not accepted |
| request for comments | mandatory from level 3 | exists as a kind of record, and the program does not demand it |
| level 5 | legal, impact assessment, yearly review | asks for the same as level 4 |

The project adds a rule worth copying: **a record at a lower level cannot replace one at a higher level**. A team does not overturn, on its own, a principle of the organisation. And the project's own record 0002 warns that the approval rule should change when some level needs two people or a named board. Until then, the legal team's signature depends on people who know the table. The program sees whether the field has text. Whether the level is right, only a person can say.

### Where the ladder stops helping
Other answers to the same problem use fewer steps. The British government uses four, all of them by reach. Amazon's letter to shareholders separates only two kinds of decision, by the way back: the one with no return calls for method and consultation, and the one that can be reopened stays with one person or a small group [@bezos2016, p. 5]. This lesson's model joins the two criteria, and pays for it with more rules. In one company studied through fifteen interviews, the ladder that existed in practice had two steps: the team decided about its own components, and whatever went beyond it moved up to architecture groups or a technical committee [@dasanayake2017, p. 5].

Too many rules have a measured cost. Bert George and colleagues brought together 25 studies of rules that burden without helping, 20 of them in the public sector. The relationship with the organisation's performance is negative and small, −0.11 on a scale from −1 to 1. With the satisfaction and motivation of those who work there, it is −0.15. And the burden is heavier when the rule was created **by the organisation itself**, and not imposed from outside [@george2021, p. 17, 21 and 22 of the manuscript]. Most of the data are answers to questionnaires, which show association. None of the studies was about decision records. The message fits here all the same: this ladder is a house rule, and each step has to earn its place.

Every quarter, count how many decisions fell on each level and how many days they waited. If nearly everything climbs to 3, the levels are badly described. If nobody uses 4, merge it with a neighbour. A company of three teams can start with three steps: one team, several teams, everyone. The flaws of a badly used ladder are in [aula:antiadr]. The forum that receives the ones that go up is the subject of [aula:board]; the deadline for each level, of [aula:relogiodecisao].

## Administrative law solved this problem first
One field has discussed for more than a century what a well-justified decision is: public law. The state decides about people's lives, and they need to be able to challenge it. Brazil's federal administrative procedure act requires certain acts to be **reasoned**, stating the facts and the legal grounds. The reasoning must be explicit, clear and consistent [@lei9784, art. 50].

Read the requirement as you would read a document template:

| what the law asks for | where it appears in an ADR |
|---|---|
| facts and grounds [@lei9784, art. 50] | context |
| necessity and suitability of the measure, including in the light of the possible alternatives [@lindb, art. 20, sole paragraph] | alternatives |
| consideration of the practical consequences [@lindb, art. 20] | consequences |
| decisions of collective bodies reasoned in the minutes or in writing [@lei9784, art. 50, § 3º] | a record, not a memory of the meeting |
| circumstances that limited whoever acted [@lindb, art. 22, § 1º] | the context of the time |

The act on how Brazilian legal rules are applied, known as LINDB, gained these articles in 2018. Article 20 is remarkable: the reasoning must show why the measure is suitable **in the light of the alternatives**. It is the piece that Nygard's template left without a place of its own.

Legal scholarship adds two rules that any team can borrow. Eugênia Cavalcanti brings them together in the dissertation she defended at the Federal University of Pernambuco.

**The reason comes before or alongside.** Reasons must be given before the act or at the same time. Afterwards, only in an exceptional situation, and by showing that the reasons already existed when the decision was taken [@cavalcanti2004, p. 32]. One author she cites treats it as disloyal to hide the reasons and manufacture them only when the decision is challenged [@cavalcanti2004, p. 26].

**The stated reason binds.** Under the theory of determining motives, whoever states a reason is bound by it: if the reason did not in fact occur, the act loses its validity, even where there was freedom to decide [@cavalcanti2004, p. 29].

Translated into architecture, the second rule is demanding. If the ADR says "we chose it because of cost" and the cost was wrong, the decision has lost its support. It may still be good. But it needs another reason, written and dated, in another record. Swapping the reason in silence does not count.

The comparison has limits. The law protects people from the power of the state and does not apply to a private company's ADR. Here it is used as a source of ideas, not as an obligation. Public bodies have their own duties to give reasons, and a concrete doubt belongs with their legal team.

# quebre
## Reasons that appear after the problem: TSB
The lesson [aula:tradeoff] told the story of the British bank TSB's migration, in 2018, from the side of the options. The same report is the best public case we found on the absence of a record.

The investigation asked a question that an ADR answers: why migrate almost everything at once? The report states that it saw no evidence from the time that the risks of that choice had been presented to the board or discussed by it [@slaughter2019, p. 63]. The bank said that the choice had been informed by external advice. It did not point to any document showing this [@slaughter2019, p. 63-64].

With no documents, the only thing left was to ask people, years later. The most common justification was that the owner of the old platform would not accept phases. The inquiry showed that nobody had formally asked. Some people had heard it second-hand and believed it in good faith. Others should have known that it was not so [@slaughter2019, p. 66].

There was also a pilot with new customers, included in the 2015 plan. It would have put the platform to the test with few people. It left the plan at the end of that year, and the report concludes that the reasons for its removal are unclear [@slaughter2019, p. 65]. An important protection vanished, and not a single line remained to say why.

One detail completes the case. In a message from 2018, a director wrote to a colleague that the board papers were largely silent on why a migration by product had not been chosen [@slaughter2019, p. 67]. The people involved knew themselves where the hole was.

::: exemplo What one page would have changed
We do not know whether a record would have prevented the crisis. It is honest to say so. We know what it would have forced. The line "alternative: migrate in phases; rejected because Lloyds will not accept it" begs the next question: "where is the answer from Lloyds?". The value of the field is not in storing the answer. It is in making visible that there is none.
:::

The report was commissioned by the bank's own board and written by lawyers, and the bank disputed the relevance of this point [@slaughter2019, p. 67]. We read the chapter on the choice and part of the summary, not the 262 pages.

## The folder that dies at the fifth record
The most common fate of an ADR is to be the last one. Georg Buchgeher and colleagues looked for records in open source projects on GitHub. Use was still low and growing every year. About half of the repositories that had ADRs had only one to five [@buchgeher2023]. The group reads this as a sign that the idea was tried and not definitively adopted. Where use was systematic, writing was the work of two or more people, over a long period.

What makes the difference? The study by Ahmeti, Linder, Groner and Wohlrab offers clues from the inside. Over three months they introduced ADRs into two teams at a Swedish company, responsible for a system used by 19 thousand employees [@ahmeti2024, p. 5-6]. Compare before and after, on a scale from 1 to 4:

| statement | before (6 answers) | after (9 answers) |
|---|---|---|
| we have clear guidelines on what to document | 2.0 | 2.9 |
| I am satisfied with how we document | 2.5 | 3.1 |

The numbers are too small for a test, and the two groups are not the same size [@ahmeti2024, p. 7-10]. Four observations are worth more than the averages:

- **The template changed at the team's request.** At the first workshop, people asked for two more parts: options considered and tags for searching [@ahmeti2024, p. 4].
- **Remembering stopped being somebody's task.** One person said they liked no longer having to keep it in their head [@ahmeti2024, p. 10-11].
- **The place decides the use.** A record kept with the project is found by those who work on that service, and stays invisible to the other teams. The study did not solve this problem [@ahmeti2024, p. 12-13].
- **A criterion for what to record was lacking**, even with seven written guidelines [@ahmeti2024, p. 11-12].

The third item deserves immediate action. A decision that cuts across services needs to live in a shared place and be cited in each of them. The lesson [aula:repositorio] deals with that place.

## Tidying up the story or making one up
Parnas and Clements defend "faking" the rational process. The word is uncomfortable, and the distinction it hides is the most important one in this lesson.

They draw a comparison with mathematics. A published proof differs from the first one that was found: it is clean, in the order that helps the reader. Nobody calls that fraud, because readers want to know whether the theorem is true, not how it was discovered [@parnas1986, p. 10]. An ADR can do the same with the **order**. It can present three options side by side when the third came up by chance in the corridor.

What it cannot do is change the **reasons**. Compare:

| tidying up, legitimate | making up, false |
|---|---|
| putting the options in reading order | adding an option that nobody considered |
| cutting the back and forth | saying there was a test when there was none |
| joining three conversations into one decision | hiding that the choice came from above |
| writing afterwards, with the date of writing | writing afterwards, with the date of the decision |

The last row is a practical test. Records made afterwards are useful, and sometimes the only ones possible in an old system. What cannot be missing is a sentence at the top: "written in March 2027, from messages and from the memory of two people". Readers adjust their trust.

## Brazil has already tested a mandatory decision record
What happens when a whole country orders problem, alternatives and consequences to be recorded? There is a partial answer, and it is Brazilian.

Since 2020 a federal decree has governed regulatory impact analysis, known as AIR, carried out before an agency creates a rule. The report must describe the alternatives, **including that of doing nothing**, set out the impacts of each, compare them and indicate the suggested one with its grounds [@decreto10411, art. 6]. It is an ADR on the scale of the state, with better rules than those of almost any company.

Flavio Saab, in a thesis at the University of Brasília, assessed 21 analyses made by federal agencies in 2021, with scores from 0 to 5 turned into percentages [@saab2023, p. 19 and 54-57]. Compare the presence of the field with what was inside it:

| criterion | average score |
|---|---|
| identified alternatives | 62% |
| considered "not acting" | 56% |
| showed evidence of the impacts | 18% |
| examined the risk of the alternatives | 1% |

Every analysis presented alternatives. Often the option of not acting was removed early, with a superficial argument [@saab2023, p. 54]. The field was there. The comparison was not.

The interviews in the same thesis give two reasons that any company will recognise. According to some of the people interviewed, decision-makers support the analysis to protect themselves from future liability, without caring about its quality [@saab2023, p. 80]. And making it mandatory created more demand than the teams could meet: some of the reports came out without the desired quality [@saab2023, p. 87].

These are 21 cases from a single year, assessed by criteria the author chose from the literature. Practice may have improved since. Even so, the thesis leaves a warning for anyone who wants to impose ADRs on an entire company. **Making it mandatory increases the number of documents. What increases the quality is someone reading and sending back.** Start with the costly decisions, with real reading, and widen it when there are people to read. The second sentence is the lesson's inference.

## Does accountability change the thinking or only the talking?
Many people defend the ADR with a psychological argument: those who know they will have to explain themselves think better. Research on accountability is less encouraging than the argument.

Jennifer Lerner and Philip Tetlock reviewed that literature in 1999. Their questions already carry the doubt: under what conditions does accountability reduce, leave unchanged or **amplify** biases? Does it change how people think, or only what they say they think [@lerner1999]? An ADR written to please a familiar committee can become an exercise in guessing what it wants to read.

Welton Chang and colleagues tested two forms of accountability in a forecasting tournament, with more than a thousand people randomly assigned to groups, over ten months. Some answered for the **process**, for thinking the right way. Others answered for the **outcome**, for getting it right. Those who were accountable did better than those who were not. Between the two forms, accountability for outcomes produced more accurate forecasts. Accountability for process made people share what they knew more effectively [@chang2017, p. 610].

Forecasts differ from architecture: they have a right answer within weeks. The reading for the ADR is the lesson's own. It is an instrument of accountability for process. Expect from it what that form yields, shared knowledge. To be right more often, the other half is missing: **going back to the predicted consequences and checking them**. A record that is never compared with what happened teaches people to write, not to decide.

## When a machine writes the record
If the cost is the obstacle, the temptation is great: record the meeting and ask a language model for the ADR. Lucas Costa da Silva and Kiev Gama, from the Federal University of Pernambuco, built such a tool and tested it on five real meetings, four by students and one from a health research project [@silva2026, p. 4].

The result is encouraging. Of 23 decisions pointed out by four experienced people, the tool captured about 18. Those who took part agreed with the extracted decision in 52 of 55 assessments [@silva2026, p. 5].

The mistakes teach more. One record stated that the system should support more than 5,000 daily active users. Nobody said that in the meeting. The number came from an ADR in **another project**, used as a reference [@silva2026, p. 4]. In others, a hypothesis under discussion became an accepted decision [@silva2026, p. 5].

Think about what this does to the purpose of the document. An invented, well-written context is the worst possible case: it has the authority of the record and no fact behind it. And the person who could deny it is precisely the one who will leave the team.

Xiyu Zhou and colleagues assessed five models writing reasons for a hundred architecture problems. Of the arguments that experts had not mentioned, about two thirds were considered helpful, and between 1.6% and 3.2% misleading [@zhou2025, p. 1]. The rate looks low. But a helpful argument supplied by a machine after the fact **is not the reason for the decision**. It is a possible reason, one that fits what was done. The proof at the start of the lesson applies to it too.

There is one use in which the order is reversed and the risk falls: the machine asks and the person answers. "You mentioned cost; where is the number?" "Which option was left out?" Ruoyu Su and colleagues show another promising use, checking whether the program respects records already written. The models did well when the decision was visible in the program and worse when it depended on infrastructure or on knowledge of the organisation [@su2026, p. 1].

## Who loses from a good record
A record distributes power, and it is worth looking at who is left without it.

- **Those who were not in the room.** The ADR freezes the writer's version. If customer service was against it and was not heard, the text will say "the team decided". Record the disagreement and the name of the area that disagreed, with the person's consent.
- **Those who arrive and want to change something.** "That was settled in ADR 12" can close a conversation that the record should open. The review field exists to protect whoever proposes the change.
- **Those who write in a language that is not their own**, or who find long texts difficult. If the form of the text becomes a measure of competence, good ideas lose to good prose. Accept drafts in bullet points, transcribed audio and writing in pairs.
- **Those who are mentioned.** The history of the project is not erased. Customer data, security flaws that are still open and judgements about people do not go into an ADR. In their place, put a link to the restricted location.
- **Those who made a mistake.** If the record is used to find someone to blame, the next one will be vague. LINDB requires the practical circumstances that limited the decision-maker's action to be considered [@lindb, art. 22, § 1º]. It is a good rule for any incident review.

::: limite What the evidence allows us to promise
There is good evidence that reasons get lost and that people do not reconstruct them well. There is an experiment with 75 master's students in which the value of each piece of information about the reason depends on the activity it supports [@falessi2013]. In this search we did not find a study that compares teams with and without ADRs for long enough to measure maintenance cost or incidents. The Swedish study lasted three months, and the authors themselves say that this was too short to assess the arrival of new people [@ahmeti2024, p. 11]. Defend the practice by what is known. "It cuts costs by X%" has no source.
:::

# agora
## A script for your next record
1. **Start before deciding.** Open the file when the doubt appears, with the status "proposed". Those who write early get criticism in time.
2. **Write two or three facts with a number, a date and where to check.** Mark what is an assumption.
3. **List the real options.** For each, what is good about it. If there is only one, ask whether this is a decision or a constraint.
4. **Write the decision as a sentence that someone can disobey.**
5. **Write what gets worse, for whom and by how much.** Show that line to the person mentioned.
6. **Say which other records this one rests on.**
7. **Say what would trigger a review.**
8. **Ask someone outside the team for a silent reading, in writing.** One question only: "what would you be unable to explain to another person after reading?".
9. **Accept it with a date and names, and put the record's number where the doubt will arise**: in the description of the screen, in the alert, on the service's page.
10. **Schedule the check.** In three or six months, compare the predicted consequences with what happened.

When **not** to write: the choice can be undone in a day and will not look strange to anyone; or there is no decision yet, and what exists is a discussion. Do not write to protect yourself either. A text made as a defence hides precisely what the future needs to know.

## ADR 7, complete
**ADR 7: show the account as pending until it is confirmed**

**Status.** Level 2, component. Proposed on 4 May 2026 by Lia (product) and Tomás (engineering). Accepted on 7 May by Nair, technical lead of the accounts system, after hearing Yara (customer service). Rests on: ADR 2, activation carried out by the core system.

**Context.** Facts: activation takes up to a day, according to the April dashboard; 3 in every 100 failed that month. Assumption: the core system will not change this year, to be confirmed with the area that owns it. Pressure: the new screen goes live on 20 May.

**Decision.** We will show "pending" until the activation is confirmed by the core system.

**Alternatives.** *Show "open" when the request arrives.* It pleases people on the spot and reduces contacts. Rejected because, with 3% of failures, the account would vanish from some people's screens. It returns if failures fall below 1 in every 1,000. *Show nothing until it is active.* It promises nothing. Rejected because people repeat the request when they see no reply. It returns if there is a message at the moment of the request. *Speed up the activation.* Not assessed: it depends on another area.

**Consequences.** Better: nobody tries to use an account that does not exist. Worse: people wait up to a day; customer service should get 40 to 80 more contacts a week. Yara checks in July.

**Review if** activation comes to take less than a minute, if failures fall below 1 in every 1,000 or if contacts exceed 80 a week.

That is about 250 words. The numbers are invented. The lesson [aula:adrmodelo] builds another record from beginning to end.

## ADR 1: how this bank decides
The first record in a folder should be about the process itself. Without it, every ADR reopens the discussion of who may approve. This one is fictional too.

**Status.** Level 5, principle: it holds for the whole bank. Proposed by Lia (product) and Tomás (engineering). Accepted on 2 March 2026 by the head of architecture, the products director and the legal team.

**Context.** In February, 11 decisions waited for the same meeting, 9 days on average. Seven involved a single team.

**Decision.** We use the five levels: operational, component, platform, strategic and principle. The team approves level 1 alone. Whoever proposes states the level, and whoever approves confirms it. A record goes through proposed, in comment and accepted or rejected; later, it may be superseded or retired. It lives in the system's folder, and those on levels 3 to 5 also go into the common index. Mandatory parts: facts, options with the reason for each rejection, what gets worse and who signs.

**Alternatives.** *Everything goes through architecture.* It gives a single view. Rejected: 7 out of 11 would wait for nothing. *Each team decides everything.* It ends the waiting. Rejected: 4 out of 11 affected other teams.

**Consequences.** Better: routine choices are settled the same day. Worse: architecture will sometimes find out late about a local choice it disagrees with.

**Review** in March 2027, or earlier, if more than half of a quarter's decisions climb to level 3.

## Recording an old decision
Inherited systems arrive with no reasons at all. A record can be written afterwards, as long as it says what it is. The method belongs to people who work with archives: separate the source from the interpretation.

| source | what it proves | caution |
|---|---|---|
| code and tests from the time | what was done, and when | does not say why |
| messages and tasks | what someone said that day | one voice, perhaps not the decision-maker's |
| minutes or slides | what was shown | may be silent on what was rejected |
| people's memory | hypotheses and names | changes with time and with the outcome |

Write each reason with a grade: **documented** at the time; **reported** by two people who did not confer; **deduced** by the writer. And put today's date. In the TSB case, the justification people repeated most was reported by several and had no document. That was the sign that it needed checking.

## Exercises
::: exercicio Basic: classify sentences
Say whether each sentence is a fact, an assumption, a forecast, a decision, a rejection or a consequence. (a) "The supplier should keep the price in 2027." (b) "We will keep the photos for 90 days." (c) "In May, 12% of the uploads failed." (d) "The graph database was left out because nobody on the team operates it." (e) "People will need to send the photo again if they change devices."
:::
::: solucao
(a) An assumption disguised as a forecast. There is no range and no one who estimated it. Fix it with "we assume that", and who can confirm. (b) A decision: it can be disobeyed. (c) A fact: it has a number and a month; where to check is missing. (d) A rejection with a reason. The reason is a fact about the team and changes if someone is hired, so it is worth writing what would bring the option back. (e) A bad consequence, with the person who pays identified.
:::

::: exercicio Basic: repair a consequence
Rewrite: "The solution may have some performance impact."
:::
::: solucao
A good version: "The statement screen goes from 0.4 to about 0.9 seconds in 95% of queries, according to the test of 3 June. People with old phones feel it most. We measure again in August; if it exceeds 1.2 seconds, we review."

It replaces "may" with a value and "some" with a range, and says who feels it, when it will be checked and what would bring a change. If there is no test yet, write that: "not measured; the test is booked for 3 June".
:::

::: exercicio Intermediate: when writing pays for itself
A record costs 90 minutes. You believe it will be consulted twice, each time saving 2 hours minus the 15 minutes of reading. At what chance of use does it break even? What changes if reconstructing the wrong reason causes, in one case out of five, 40 hours of rework?
:::
::: solucao
Each use saves 1.75 hours; two save 3.5 hours. The break-even point is 1.5/3.5 = 43%.

With the rework, use also avoids 0.2 × 40 = 8 hours on average. The gain rises to 3.5 + 8 = 11.5 hours, and the break-even point falls to 1.5/11.5 = 13%.

A complete answer notices two things. The rare, expensive mistake dominates the sum, so it is worth discussing the 20% and the 40 hours before discussing the 90 minutes. And the gain assumes that the record will be found. If only half the people find it, the break-even point doubles, to 26%.
:::

::: exercicio Advanced: the chain of premises
A team has four records. ADR 1: a single database for the whole system. ADR 4: reports read straight from that database, at night. ADR 6: a backup once a day. ADR 9: each service now has its own database; it supersedes ADR 1. ADR 9 does not mention the others. What needs review? Write the missing line.
:::
::: solucao
ADR 4 rests on ADR 1: with several databases, there is no single place from which to read the report. It needs review at once, because the report stops working or, worse, starts to carry only part of the data without warning. ADR 6 also rests on it, in a less visible way. The daily backup of one database is a coherent picture. Backups of several databases, at different times, are not. Its text probably does not mention ADR 1. It is an implicit premise, like the ones Sandulu and colleagues found.

The line missing from ADR 9: "supersedes ADR 1; forces a review of 4 and 6; Ana answers for both by 30 September".

A possible objection is that ADR 6 remains valid, because each database can have its own backup. It is defensible if no process crosses two services. The mark depends on stating that condition.
:::

::: exercicio Qualifying exam: three versions of the same reason
**The case, fictional.** A credit union sends statements to its members through a queue, with a delay of up to six hours. A consumer association complained. The board wants to know why this was chosen, in 2023, and whether it can change. There is no ADR. You have:

1. A message from March 2023, from the person who led engineering: "it goes through a queue, the core can't take queries during the day".
2. Slides from April 2023 for the board, entitled "Modern statement", which speak of a 30% saving and do not mention any delay.
3. The recollection of the current director, who joined in 2024: "it was an audit requirement".
4. A load test from February 2023: the core system could take twice the volume of the time.
5. The person who led engineering has left and agrees to talk for 30 minutes.

Write the retrospective record, in up to one page, and the recommendation to the board. Say which two questions you would ask in the conversation.
:::
::: solucao
**What the data allow.** There is one reason *documented at the time*, the one in the message: protecting the core system. There is a *document that partly contradicts it*: the test showed headroom. The saving appears in the slides and may have been a reason or only the sales argument. The audit requirement is a report from someone who was not there, with no document. The slides for the board do not mention the delay: the bad consequence was not shown to those who approved.

**Questions for the conversation.** "Did you know about the February test when you wrote the message?" It separates a mistake from caution: perhaps the fear was of growth, not of the volume at the time. "Which other option did someone defend, and why did it fall?" Avoid asking "was it because of the audit?", because the question offers the answer.

**An acceptable record** says at the top "written in 2026, from three documents and one conversation". It states the probable reason with the grade of each source. It records the contradiction, without resolving it on its own authority. And it says "we found no audit document; the area was consulted on such a date".

**The recommendation** does not depend on winning the historical dispute. What matters for 2026 is measuring today's load. Two ways out are defensible. Repeat the test and, with headroom, query on the spot. Or keep the queue, reduce the delay and show the time of the data on the screen, if the measurement shows a squeeze. Both need a new ADR, with the consequence for members written down and shown to the board. If there is a formal complaint, the legal team comes in before the reply.

**Marking, from 0 to 10.** Two points for separating documented, reported and deduced. Two for not hiding the test that contradicts the message. One for treating the audit report as a hypothesis to check. Two for questions that do not suggest the answer. One for noticing that the bad consequence did not reach the board. Two for a recommendation based on a current measurement, not on the old reason. Anyone who tells a single, neatly tied story, without pointing out the contradiction, gets no more than four.
:::

## A small study you can do
**Question.** Does having the rejected alternatives in the record change what a new person proposes?

**Method.** Write two records of the same case, identical except for one part: one carries two rejected alternatives with their reasons, and the other does not. Randomly assign which one each participant reads. Then present a request for change and ask for a written proposal in 20 minutes. Two people, without knowing which version was read, count how many proposals repeat an already rejected option without citing a new fact, and how many point out that a fact has changed.

**Data.** With 30 people in each group, only a large effect shows up. Say so in the plan, published before the collection.

**Threats.** A written case is cleaner than a real system. People given the alternatives may repeat less out of obedience, not understanding; that is why the second count matters as much as the first.

**What would change the practice.** If the group with alternatives proposes less *even* when a fact has changed, the record is inhibiting reviews. It would be a reason to give more prominence to the condition for return than to the rejection.

# lembrar
## Can an accepted record change?
::: debate Immutable or kept up to date
**Leave it alone.** Nygard says to keep the old record and mark it as superseded [@nygard2011]. Fowler says that, once accepted, a record should never be reopened or altered: another takes its place [@fowler2026]. The AWS guide treats both accepted and rejected records as immutable documents [@awsadr]. The argument is historical. If the text changes, we lose the answer to the question "what was known on that day?".

**Keep it up to date.** The United Kingdom's guidance includes a step of regularly reviewing and **updating** the ADR, to reflect changes in the context or the consequences [@govuk2025]. The argument is practical. Newcomers want to know what holds today, not to reconstruct a chain of five files.

**When each side is right.** They answer different questions. Testimony needs to be fixed; guidance needs to be current. The conflict disappears when the two are separated. The record stays as it is. An index, with one line per decision, says what holds today and points to the right record. Adding a dated note at the end, without touching the text, also preserves both. This reconciliation is the lesson's own. What neither position accepts is altering the old reason without leaving a trace.
:::

The repository's history keeps every version of the file, so someone may say that the discussion is pointless. It is not. Nobody compares versions without a reason to be suspicious. A text that has been swapped looks original.

## Does the reason fit on paper?
::: debate What can be passed on in writing
**It does not, for Peter Naur.** In 1985 he argued that programming is building a theory of how the program relates to the world. That theory lives in people and cannot be fully expressed. His example is a compiler. A second group received the annotated program, a good deal of written design discussion and advice from its makers. Even so, it proposed extensions that would have destroyed the power of the design, and only the conversation with the original group showed this. Years later, without that conversation, the original structure was still visible and had lost its effect [@naur1985, p. 228-229]. The conclusion is stark: rebuilding the theory of a program from its documentation alone is impossible [@naur1985, p. 235].

**It fits well enough, for Parnas and Clements.** A year later they wrote that, years on, maintainers would find their answers in the documents, including the rejected alternatives [@parnas1986, p. 10].

**When each is right.** Naur speaks of the understanding that allows a design to be *extended* well. Parnas speaks of answers to *specific* questions. Tang's test lies between the two: with the reasons in front of them, people understood choices they had deduced wrongly, and could even criticise them. An ADR answers "why don't we show 'open'?". It does not teach anyone to think like the team that wrote it.
:::

The consequence is practical. The record does not replace the passing of knowledge between people. It makes it better: newcomers have already read what is written and use the conversation for what is not. If the entire team is going to change, plan weeks of working in pairs, and not only a tidy folder.

## What is still open
::: aberto Do records change how a system turns out?
**Question.** Do teams that record decisions spend less on changing the system two years later? Miccio and colleagues ask for studies over time and in companies, because almost everything we know comes from open source projects [@miccio2026, p. 14].

**How to investigate.** In a company with many teams, introduce the practice on randomly chosen dates and compare, before and after, the time taken by changes that cut across old decisions. **Threat.** Teams that agree to take part are already better organised; randomising the date helps and does not remove this. **It would change the conclusion** to see the same gain in teams that were given only one free hour a week to talk about the system: in that case, what helps is the time, not the document.
:::

::: aberto Finding the premises that nobody wrote down
**Question.** Can we warn that a record has lost its support when the decision beneath it falls? In the 2026 study, the best open model chosen before the test reached an F1 of 0.756, a measure from 0 to 1 that combines hits and omissions. Comparing words reached 0.466 [@sandulu2026, p. 1].

**How to investigate.** Run the search on company records, with their writers saying which premises are real. **Threat.** The study's labels came from language models, which may agree on the same mistake. **It would change the conclusion** to discover that writers point out premises no model sees: a sign that they are not in the text, and that only a question asked at the time will capture them.
:::

::: aberto Whose reason is it when a machine wrote it
**Question.** When a model drafts the ADR and a person approves it, is the reason still theirs? The studies measure whether the decision was captured and whether the argument is helpful [@silva2026; @zhou2025]. In this search we did not find one that measures whether the person can, months later, defend the text without it.

**How to investigate.** Two groups record the same decision, one by writing and the other by approving an automatic draft. Three months later, each person explains the choice without consulting anything. **Threat.** Those who approve with care learn too; reading time has to be measured. **It would change the conclusion** to find no difference between the groups. Then the argument that writing organises thought would lose strength, and automation would look much safer.
:::

## What to take away
The system keeps the choice. The record keeps what the choice left behind: the facts of that day, the paths rejected and the price accepted. No examination of the system recovers that, and people's memory lasts less than the system does.

Three habits do almost all the work. Write **before** deciding, because that is when writing helps the writer. Write whatever **weakens** your choice, because that is what is most often missing. And **return** to the predicted consequences, because that is where the team learns to decide.

When in doubt about a sentence, think of Noé. He arrives in March, knows nobody and has a good idea. **The record is there so that he does not have to guess, and so that he can disagree with a fact in his hand.** The most common flaws in these texts, and how to repair them, are the subject of [aula:antiadr].
