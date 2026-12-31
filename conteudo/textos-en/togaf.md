# ideia
## A method gives the order of the work, and a framework gives the shape of the result
On the first pass you saw the ADM as a path you repeat. Two words that usually travel together now need separating. An enterprise architecture **methodology** is a repeatable process, with steps in sequence and with the products each step should deliver. That definition gathers what is common to more than a dozen methods published since 1992 [@kotusev2018, p. 323]. A **framework** is the structure that classifies the descriptions of an organisation: which kinds of drawing exist and where each one fits.

TOGAF brings both. The ADM, short for Architecture Development Method, says what to do to create an architecture. The content part says what the architecture should look like when it is ready [@kotusev2018, p. 323]. People who confuse the two tend to make one of these mistakes: filling in every form because the method "says so", or following every step because one form was left blank.

::: definicao The ADM as an object of study
In this lesson, an architecture method is a set of four parts. **Phases**: groups of questions with an expected product. **Dependencies**: which product feeds which phase. **Return rule**: what makes the team reopen a phase. **Stopping rule**: what makes the team finish. The official ADM names the phases and the dependencies. The two rules are decisions for the team, and they are where the cycle lives or dies. This breakdown belongs to the lesson, not to the standard.
:::

| Phase | The question it answers | If the answer changes, what falls |
|---|---|---|
| Preliminary | Who decides, and by which principles? | The legitimacy of everything that follows |
| A, vision | What promise, for whom, how far? | The scope and the measure of success |
| B, business | How does the work flow and where does it stick? | Data, systems and technology that serve the flow |
| C, data and applications | What information and which systems support the flow? | The technology and the size of the gaps |
| D, technology | What platform does this run on? | The cost, timing and risk of the change |
| E, opportunities | Which work packages close the gaps? | The order and the funding |
| F, migration | In what order, with what money? | The calendar |
| G, implementation | Is what was built what was decided? | Trust in the final measurement |
| H, change | Is this an adjustment or a new cycle? | The restart point |

The questions in the table are our own reading, short on purpose. The official text of the 10th Edition asks for registration, and this lesson did not read it. What we say about it comes from the public page, which gives the structure and the history [@c220], and from authors who read the text and cite it by page.

## The idea of planning systems in stages is more than half a century old
You often hear that enterprise architecture was born in 1987, with John Zachman's framework. Kotusev went to the documents and came back with another story. The direct ancestor is **Business Systems Planning** (BSP), a method IBM started in the 1960s and published in 1975. A dedicated group interviewed senior managers, related processes, data and systems in matrices, described the desired state and ended with an action plan [@kotusev2016hist, p. 29-30].

Change the names and you will recognise Phases A to F. The same author shows where the other parts came from. The four domains, the principles and the standards appear in 1986 in the PRISM framework. The first method with "enterprise architecture" in its name is the one by Spewak and Hill, from 1992, which declares its roots in BSP. From Zachman's framework, he concludes, no actionable idea passed into the later methods [@kotusev2016hist, p. 31-34].

| Year | Method | What stayed in the ADM |
|---|---|---|
| 1975 | BSP, from IBM | Stages, top down: today, target, plan |
| 1986 | PRISM | Four domains, principles and standards |
| 1992 | EAP, by Spewak and Hill | Gaps between today and target, implementation plan |
| 1991 to 1996 | TAFIM, Volume 4 | Reusable building blocks, migration plateaus, continuous review |
| 1995 onwards | TOGAF | Preliminary Phase, eight phases in a cycle, requirements at the centre |

The table summarises Kotusev's reading and adds, in the TAFIM row, what we read in the document itself.

The link to TOGAF is declared by The Open Group itself: Version 1, from 1995, was based on TAFIM, a set of documents from the United States Department of Defense [@c220]. That history has a rough edge worth noticing. Kotusev's account says that the TAFIM materials were handed to The Open Group after it had been replaced, and places the official withdrawal in 2000 [@kotusev2016hist, p. 32-33]. Yet TOGAF began in 1995. The two statements fit together only if the transfer happened before the withdrawal, or in stages. The sources we opened do not settle the point, so this lesson does not claim either version.

```svg alt="Vertical line with five milestones: BSP in 1975, PRISM in 1986, EAP in 1992, TAFIM 3.0 in 1996 and TOGAF 10th Edition in 2022, each with the idea it added" legenda="Read from top to bottom. Each box shows what the method added. TOGAF began in 1995 and appears here through its current edition."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M96 28V302" stroke="#a9b7c6" stroke-width="3"/><circle cx="96" cy="34" r="8" fill="#a9b7c6"/><text x="80" y="39" font-size="16" text-anchor="end" fill="#a9b7c6" font-weight="700">1975</text><rect x="116" y="10" width="272" height="50" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="128" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">BSP</text><text x="128" y="50" font-size="15" text-anchor="start" fill="#a9b7c6">today, target and plan</text><circle cx="96" cy="98" r="8" fill="#c084fc"/><text x="80" y="103" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">1986</text><rect x="116" y="74" width="272" height="50" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="128" y="94" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">PRISM</text><text x="128" y="114" font-size="15" text-anchor="start" fill="#a9b7c6">domains and principles</text><circle cx="96" cy="162" r="8" fill="#6aaeff"/><text x="80" y="167" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">1992</text><rect x="116" y="138" width="272" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="128" y="158" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">EAP</text><text x="128" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">gaps and roll-out</text><circle cx="96" cy="226" r="8" fill="#facc15"/><text x="80" y="231" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">1996</text><rect x="116" y="202" width="272" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="128" y="222" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">TAFIM 3.0</text><text x="128" y="242" font-size="15" text-anchor="start" fill="#a9b7c6">return to any point</text><circle cx="96" cy="290" r="8" fill="#34d399"/><text x="80" y="295" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2022</text><rect x="116" y="266" width="272" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="128" y="286" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">TOGAF, 10th Edition</text><text x="128" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">diagram without arrows</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M96 28V302"/></circle></svg>
```

## The 1996 manual already told you to return to any point
TAFIM is a public document, and Volume 4 is a planning guide of 378 pages as a file. Reading it changes the conversation about the ADM. It describes seven phases: initiation and framework, characterisation of the current state, target architecture, identification of opportunities, migration options, implementation planning and administration [@tafim1996, p. xiv-xvii].

The seventh phase exists to keep the architecture alive, and the text says that the review may cause a re-entry into the process at any point, depending on the area to adjust [@tafim1996, p. xvii]. That is the return rule from your first pass, thirty years earlier. The guide goes further:

- Describe the current state without exhausting the detail, and stop when there is enough to decide the target [@tafim1996, p. xv].
- Deliver in weeks, not months, and show results early [@tafim1996, p. xvii].
- When a fact is missing, take the best guess and document the assumption [@tafim1996, p. xvii].
- Treat the work as an ongoing process, and not as an event that produces a shelf document [@tafim1996, p. xviii].
- Prefer results everyone can accept to following a specific process [@tafim1996, p. xviii].

The text also criticises "traditional" planning, static and linear, with plans of 3 to 5 years that go out of date in 12 to 24 months and end up in a filing cabinet [@tafim1996, p. 1-13 and 1-14].

::: debate Is iteration something TOGAF invented?
Kotusev, comparing the three eras, writes that iteration is the only notable difference between TOGAF and BSP [@kotusev2016hist, p. 33]. In the same article he describes TAFIM as an iterative process of seven steps [@kotusev2016hist, p. 32]. The 1996 document supports the second statement.

Our reading: the **intention** to iterate is old and is written down. What does not appear is proof that it happened. The same TAFIM that asked for weeks became known for long, expensive projects, according to the criticism Kotusev collects [@kotusev2018, p. 336]. A method can declare the cycle and be practised as a cascade. So the useful question to a team is "when did you last go back to a phase, and why?".
:::

The manual also says, without fuss, how much experience it rested on. The 1996 version took in lessons from **two** completed pieces of work: a small one, in an office of the Secretary of Defense, and a large one, in the Marine Corps [@tafim1996, p. vii-viii]. The original method came from a consultancy's research programme. None of that disqualifies it: every method starts with few cases. What was missing was the next step, recording what happened to the others. When the expression "best practice" appears beside a method, the fair question is: from how many cases, and who counted the ones that went wrong?

## Three readings of the same drawing give three different jobs
The circle of phases is a picture, and pictures do not say how they should be used. Three readings live side by side in the literature.

**Sequence.** Each phase consumes the product of the one before. This is how much of the research uses the ADM: as a model of what teams do. Kotusev lists seventeen studies that start from that assumption and disputes it, because the practice he observed does not bear it out [@kotusev2018, p. 339].

**Map of questions.** The phases are subjects to cover, in any order. The 10th Edition moved in this direction. According to someone who compared the texts, the diagram lost its arrowheads, and the introductory volume now says that no specific order is required [@kotusev2023, p. 1].

**Learning cycle.** Each pass is a hypothesis with a measurement, and the error tells you where to reopen. This is the reading in this lesson, and in the Banco Alameda case.

The three are not equivalent. The sequence gives predictability and costs rigidity. The map gives freedom and leaves "what now?" unanswered. The cycle demands something the others do without: a measurement that could turn out badly. Without it, the word "iterative" covers anything the team does.

| If the team reads the ADM as | It asks | It stops when | Typical risk |
|---|---|---|---|
| Sequence | Which phase comes next? | The last phase ends | Reaching the end without keeping the promise |
| Map of questions | What have we not looked at yet? | Time runs out | Never closing a decision |
| Learning cycle | What did the measurement disprove? | The promise is kept or is no longer worth the cost | Measuring the wrong thing with discipline |

## The neighbours the ADM is confused with
The ADM is not the management of a project: a project ends, and the architecture goes on being consulted afterwards. It is not a drawing language: that is what ArchiMate is for, the subject of [aula:archimate]. It is not a system of decision rights: it assumes that someone decides and does not settle who, which is the theme of [aula:cobit] and [aula:board]. Nor is it the whole of enterprise architecture. There is architecture practice without TOGAF and, as you will see in "Break it on purpose", there is declared TOGAF without the ADM.

Two neighbours on the map deserve a clear border. How to plan the passes, with their three meanings and their checkpoints, is in [aula:iteracao]. What to cut from the method is in [aula:tailoring]. Here we stay with the question that comes before both: what this cycle is, where it came from, what each pass costs and what proof exists that it works.

# imagine
## What the garden teaches and what it hides
The garden is right on three points. It has a measurement that does not depend on opinion: the lettuce grew or it burned. It separates what is expensive to revisit, the land, from what is cheap, the bed. And it has a memory, the notebook.

It misleads on three others. The first is **time**. The garden answers within a season. An architecture may take a year to show its effect, and in the meantime the direction changes, the market changes and the cause gets mixed with others.

The second is **reversibility**. Rittel and Webber, describing problems of social planning, say that every solution is a one-shot operation: building the wrong road leaves marks, and there is no trying again on the same clean site [@rittel1973, p. 163]. Something similar happens with systems. After migrating five million accounts, going back to Phase C does not return the bank to its earlier state.

The third is **agreement about the harvest**. In the garden, everyone wants lettuce. In a company, the risk area may want fewer accounts approved, and the sales area may want more. The same authors say that such a problem has no definitive formulation, and no rule that tells you it is finished. The planner stops because time, money or patience ran out [@rittel1973, p. 161-162].

## The bed that is too small
The garden can also teach the wrong lesson about size. If a short pass is good, would a tiny one be better? Rittel and Webber warn that it may not. Attacking the problem at too low a level can make the whole worse, because the local repair makes the level above harder to touch. Their example is from 1973 and still current: computerising an administrative process lowers its cost and, at the same time, hardens the existing organisation, because technical perfection reinforces the patterns and makes change dearer [@rittel1973, p. 165].

At Banco Alameda, automating the duplicated typing would bring a quick gain and would write the duplication into code. The short pass is good only when someone checks, once a cycle, whether the increment is cementing what ought to go. That is the role of keeping Phase A close at hand.

## When to use the image
One rule of use remains: the analogy holds when the pass is short, reversible and has a measurement everyone accepts. The further your case is from that, the more care the first pass needs.

# preveja
## Four wrong predictions that keep coming back
Faced with the Banco Alameda diary, the most common wrong answer is "24", because it treats the pass as repetition. The mistake has more expensive relatives, and some have been measured.

**Finishing is delivering.** In 2012 the GAO, the audit body of the United States Congress, examined enterprise architecture in 27 major federal agencies. All of them had a defined goal, at least in part. Only 11 had a method or metric to know whether the goal was reached, and only 5 had measured and reported any outcome [@gao2012, p. 12-13]. In other words, most could say where they were going and could not say whether they had arrived.

**People on the inside see the benefit.** In a Finnish survey published in 2024, with 47 responses, 72.3% of people saw architecture as a possibility for their organisation, and only 19.2% thought current practice supported the whole business [@tiitinen2024, p. 7 and 9]. Belief in the potential lives alongside disappointment with the present. Asking "is architecture useful?" and asking "was ours useful?" bring back different answers.

**The obstacle is technical.** Nakakawa, van Bommel and Proper received 70 questionnaires from people working as enterprise architects. The problem most often reported, by 77% of them, was that the key people give the work low priority or have no time for it. Lack of tools and techniques for collaboration appeared in 17% of responses [@nakakawa2013, p. 12-13]. It was a purposive sample, and the article itself warns that the numbers do not represent the profession.

**Saying there is a cycle means having one.** Medicine adopted decades ago an iterative method much like the one this lesson defends: plan, do, study, act, and start again. Taylor and colleagues reviewed how it appears in peer-reviewed articles. Of the 73 that entered the review, less than 20% fully documented a sequence of linked cycles. Of the 47 that could be analysed in detail, 4 wrote down an explicit prediction of the result, and 7 used data at least monthly to guide progress [@taylor2013].

The authors draw a hard conclusion from this: the cycles were not being used to test ideas. It is a field with a tradition of measuring, with published articles, and even so the cycle stayed in the name. The result says nothing about the ADM. It makes it reasonable to suspect the same in a field that measures less.

::: exemplo A prediction to test in your team
Only 4 of the 47 medical studies wrote the prediction beforehand. Do better. Before the next pass, ask each person to write down two numbers in secret: the measurement they expect at the end and the week in which it will be known. Keep the papers. At the end of the pass, compare. If every prediction was above the result, the team has a calibration problem, and the next promise should be smaller. If nobody could write the second number, the measurement is missing, and that is the first job to do. The routine is a suggestion from this lesson.
:::

# rodar
## What a pass costs: work that creates work
The diary in the case treats the phases as a queue. In practice, Phases B, C and D talk to each other: a technology decision reopens a piece of data, which reopens a process. You can predict when that conversation converges and when it never ends.

The model comes from engineering design. Smith and Eppinger, at MIT, studied coupled tasks, in which each one produces information that makes the others redo part of their work. They use a matrix $A$ in which $a_{ij}$ is the fraction of task $i$ that has to be redone for each unit of work on task $j$. If $u_0$ is the initial work, what is left for the next round is [@smith1997, p. 10-11]:

$$ u_{t+1} = A\,u_t \qquad \Rightarrow \qquad U = \sum_{t=0}^{\infty} A^t u_0 $$

$U$ is the total work, counting everything that was redone. The pages cited are from the 1995 version, opened by MIT. The authors applied the model to the design of car brakes. Bringing it to architecture phases is a transfer made by this lesson, with made-up numbers.

Suppose four fronts at Banco Alameda: vision, business, data and applications, and technology, with 1, 2, 3 and 2 weeks on the first run. The lesson compares three situations. In the second, data and technology agreed a **contract**: a stable format between them, which makes a change on one side reach the other less. In the third, everything is disputed.

The first table is today's matrix. Each row shows what fraction of that front has to be redone because of each column.

| Redone because of | Vision | Business | Data | Technology |
|---|---|---|---|---|
| Vision (1 week) | 0 | 0.1 | 0.1 | 0 |
| Business (2 weeks) | 0.3 | 0 | 0.2 | 0.1 |
| Data (3 weeks) | 0.2 | 0.4 | 0 | 0.3 |
| Technology (2 weeks) | 0.1 | 0.1 | 0.4 | 0 |

Work out the second round on paper. In the first, each front did its work once. So add up each row and multiply by the weeks of that front:

- vision: 0.2 × 1 = 0.2
- business: 0.6 × 2 = 1.2
- data: 0.9 × 3 = 2.7
- technology: 0.6 × 2 = 1.2

The total is 5.3 weeks. With the contract, the two fractions between data and technology, 0.3 and 0.4, fall to 0.1, and the same sum gives 0.2 + 1.2 + 2.1 + 0.6 = 4.1. With everything disputed, all the fractions double, and the round costs 10.6. The following rounds repeat the step with what was left on each front. A spreadsheet can handle them.

| Weeks of work | As it is | Contract between data and technology | Everything disputed |
|---|---|---|---|
| Round 1 | 8.0 | 8.0 | 8.0 |
| Round 2 | 5.3 | 4.1 | 10.6 |
| Round 3 | 3.0 | 1.8 | 12.0 |
| Round 4 | 1.7 | 0.8 | 13.9 |
| Round 5 | 1.0 | 0.4 | 15.9 |
| Round 6 | 0.6 | 0.2 | 18.4 |
| Sum to the end | 20.4 | 15.4 | has no end |
| Radius of the matrix | 0.57 | 0.45 | 1.15 |

Read the middle column first. The contract touched two numbers in the matrix, and the total fell from 20.4 to 15.4 weeks. Nobody worked faster. Now read the last column: each round creates more work than the one before, and the sum has no end. A team in this situation feels always busy and always far away.

```svg alt="Line chart over six rounds. The line everything disputed rises from 8 to 18.4 weeks. The lines as it is and contract fall from 8 to near zero, the second one faster" legenda="Vertical axis: weeks of work in the round. Two lines fall and the work ends. The top one rises: each round creates more work than it settles."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4d"><path d="M56 222H360"/><path d="M56 174H360"/><path d="M56 126H360"/><path d="M56 78H360"/><path d="M56 30H360"/></g><text x="48" y="227.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="48" y="179.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><text x="48" y="131.0" font-size="15" text-anchor="end" fill="#a9b7c6">10</text><text x="48" y="83.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><text x="48" y="35.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="60" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="118" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="176" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="234" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="292" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="350" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="208" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">round</text><polyline points="60,145.2 118,120.2 176,106.8 234,88.6 292,69.4 350,45.4" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray=""/><circle cx="60" cy="145.2" r="4" fill="#fb8b8b"/><circle cx="118" cy="120.2" r="4" fill="#fb8b8b"/><circle cx="176" cy="106.8" r="4" fill="#fb8b8b"/><circle cx="234" cy="88.6" r="4" fill="#fb8b8b"/><circle cx="292" cy="69.4" r="4" fill="#fb8b8b"/><circle cx="350" cy="45.4" r="4" fill="#fb8b8b"/><polyline points="60,145.2 118,171.1 176,193.2 234,205.7 292,212.4 350,216.2" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><circle cx="60" cy="145.2" r="4" fill="#facc15"/><circle cx="118" cy="171.1" r="4" fill="#facc15"/><circle cx="176" cy="193.2" r="4" fill="#facc15"/><circle cx="234" cy="205.7" r="4" fill="#facc15"/><circle cx="292" cy="212.4" r="4" fill="#facc15"/><circle cx="350" cy="216.2" r="4" fill="#facc15"/><polyline points="60,145.2 118,182.6 176,204.7 234,214.3 292,218.2 350,220.1" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 4"/><circle cx="60" cy="145.2" r="4" fill="#34d399"/><circle cx="118" cy="182.6" r="4" fill="#34d399"/><circle cx="176" cy="204.7" r="4" fill="#34d399"/><circle cx="234" cy="214.3" r="4" fill="#34d399"/><circle cx="292" cy="218.2" r="4" fill="#34d399"/><circle cx="350" cy="220.1" r="4" fill="#34d399"/><text x="210" y="62" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">everything disputed</text><text x="200" y="166" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">as it is</text><text x="70" y="212" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">contract</text></svg>
```

The number called the **radius**, in the last row of the table, sums up the story. It is the largest value, in magnitude, among the eigenvalues of the matrix. Below 1, the rounds shrink. At 1 or above, they do not. The proof is in "Line by line".

The two ways to speed up also come out of the model: run faster rounds or need fewer rounds [@smith1997, p. 3]. Hiring more people helps the first. Reducing coupling helps the second, and it is architecture work.

## Where to restart when the cause is uncertain
The case on the first pass was generous: the team found the cause and picked the right phase. In real life, the cause is a guess held with some confidence. How much confidence is enough to skip Phases A and B?

Call $F$ the cost of the full pass, $c$ the cost of restarting at a phase in the middle and $p$ the probability that the cause really lies from there onwards. Suppose the full pass always solves the problem and the mistake shows only at the end of the short stretch. Whoever restarts in the middle pays $c$ and, if they were wrong, also pays for the full pass:

$$ E[\text{short}] = c + (1-p)\,F $$

That beats $F$ when $c + (1-p)F < F$, in other words, when

$$ p > \frac{c}{F} $$

The rule fits in one sentence: **the least confidence you need to skip the beginning is the fraction of the cycle you will redo anyway**. The table uses the weeks from the first-pass challenge: A 1, B 2, C 3, D 2, E 1, F 1, G 4 and H 1.

| Restart at | Weeks to the end ($c$) | Least confidence ($c/F$) |
|---|---|---|
| A, the full pass | 15 | does not apply |
| B | 14 | 93% |
| C | 12 | 80% |
| D | 9 | 60% |
| E | 7 | 47% |
| G | 5 | 33% |

Now put three levels of confidence into the formula, for a team restarting at C:

| Confidence that the cause lies in C or later | Sum | Expected weeks |
|---|---|---|
| 60% | 12 + 0.40 × 15 | 18 |
| 80% | 12 + 0.20 × 15 | 15 |
| 95% | 12 + 0.05 × 15 | 12.75 |

The result goes against intuition. Restarting at C saves 3 weeks, and it pays only with more than 80% confidence in the cause. At 60%, being clever costs more than redoing everything: 18 weeks against 15. Restarting at G, near the end, pays with little more than a third of confidence.

```svg alt="Chart of expected cost in weeks. The line for restarting at C falls from 27 to 12 as confidence grows and crosses the fixed line of 15 weeks at 80%" legenda="Vertical axis: expected weeks. Before the crossing, at 80%, redoing from A is cheaper. The green band is where the shortcut pays."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M60 230.0H360M60 230.0V41.0" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="52" y="214.0" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="52" y="182.5" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><text x="52" y="130.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="52" y="77.5" font-size="15" text-anchor="end" fill="#a9b7c6">25</text><text x="60" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="210.0" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="300.0" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><text x="368" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><rect x="300.0" y="41.0" width="60" height="189.0" fill="#123a2e"/><path d="M60 177.5H360" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 5"/><path d="M60 51.5L360 209.0" stroke="#facc15" stroke-width="3"/><circle cx="300.0" cy="177.5" r="7" fill="#34d399"/><text x="70" y="197.5" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">full pass: 15</text><text x="170" y="97.69999999999999" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">restart at C</text><text x="330" y="58" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">worth it</text><text x="210" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">confidence that the cause lies in C or later</text></svg>
```

Two practical consequences. If the early phases are short, revisiting them for a week is cheap insurance, and the rush to skip the vision does not pay. And **investigation has a market price**: a diagnosis that raises confidence from $p_0$ to $p_1$ is worth up to $(p_1 - p_0)F$ weeks to someone who was going to restart in the middle anyway. In the case, going from 60% to 95% is worth $0.35 \times 15 = 5.25$ weeks. Compare that with what it would cost to follow ten requests from start to finish.

::: limite What the model leaves out
The full pass can also fail. The mistake may show before the end, which favours the short restart. Redoing A and B wears down the trust of people who had already approved them, a cost that is not in weeks. And $p$ is a guess: if the team tends to be optimistic, apply a discount.
:::

## A small pass limits the size of the mistake
The lemma works with a pass of fixed size. The team also chooses the size. Suppose the Phase A promise is wrong with probability $r$ and that this shows only in the measurement at the end. A pass of $F$ weeks risks $rF$ weeks of wasted work. Split into $n$ smaller passes of $F/n$ weeks each, the first measurement arrives early and the risk from the wrong promise falls to $rF/n$.

Splitting has a price. Each pass carries a fixed cost $s$ of preparing, approving and measuring. The total expected cost becomes

$$ C(n) = F + n\,s + \frac{rF}{n} $$

The larger $n$ is, the larger the second term and the smaller the third. The minimum is where the two are equal, at $n^* = \sqrt{rF/s}$. With $F = 45$, $r = 0.4$ and $s = 2$, we get $n^* = \sqrt{9} = 3$ passes of 15 weeks. If preparing each pass cost 0.5 week, the best choice would be 6 passes of 7.5 weeks.

The practical reading lies in $s$. A company in which every pass demands two committees and four presentations has a high $s$, and for it long passes are rational. Asking people to "be more iterative" without lowering that cost is asking for a loss. **First make the pass cheaper; then make it shorter.** The model belongs to this lesson, assumes that the first measurement reveals the mistake, and ignores the coupling between the pieces, which the matrix at the start shows is not free.

## When to stop: the last pass that pays
Each pass closes part of the distance left, and the part that is left keeps getting smaller. In the diary, 38 points were missing from 100% after the first pass. The second gained 22 and the third gained 7. If each pass closes a fixed fraction $q$ of what is missing, the gain of pass $k+1$ is

$$ g_k = q\,(1-q)^k\,D $$

where $D$ is the initial distance. If each point is worth $v$ weeks of work and the pass costs $c$, the next pass pays when $v\,g_k > c$. Since $g_k$ only falls, the first pass that does not pay ends the sequence: none of the following ones would pay. The short-sighted rule, which looks one step ahead, is also the best rule here.

With $q$ equal to 0.5, the second pass in the diary would gain 19 points, the next 9.5 and the one after 4.75. A pass from C to H costs 12 weeks. Divide 12 by the value of a point and you have the smallest gain that justifies the next pass.

| A point is worth | Smallest gain per pass | Passes that pay | Where the measurement stops |
|---|---|---|---|
| 0.5 week | 24 points | none | 62% |
| 1 week | 12 points | 1, the one of 19 | 81% |
| 2 weeks | 6 points | 2, of 19 and 9.5 | 90.5% |
| 5 weeks | 2.4 points | 3, of 19, 9.5 and 4.75 | 95.25% |

With $q$ equal to 0.5, the 90% target pays only when each point is worth more than 1.26 weeks of work, which is 12 divided by the 9.5 points of the pass that reaches it. If a point is worth 1, the right thing is to stop at 81% and spend the energy on another journey. A target chosen without this sum can send the team after points that cost more than they return.

::: exercicio Play with the numbers
Change $q$ to 0.3 and redo the table on paper or in a spreadsheet. The team learns more slowly. Should it make more passes or fewer? Write down your prediction before you work it out.
:::
::: solucao
It depends on the value of the point. With a smaller $q$, the first pass gains less ($0.3 \times 38 = 11.4$ points), so a team that puts a low value on the point stops earlier. On the other hand, the distance shrinks slowly, later gains stay high for longer, and a team that puts a high value on the point goes on for more passes. At 1 week per point, the gain of 11.4 falls below the cost of 12, and the team stops at 62%. At 5 weeks per point, the team makes 5 passes instead of 3 and reaches 93.6%.
:::

## The measurement errs too: did 91% really keep the promise?
The sums so far treated the measurement as a fact. It is a sample. If the team measured 100 requests and 91 were ready on time, another week with the same process might show 86 or 95. Ending the sequence of passes is a decision taken with that noise inside it.

The **Wilson interval** gives the range of true values compatible with an observed proportion. The statistics handbook of NIST, the United States standards institute, presents it as a method whose performance depends little on the sample size and on the proportion [@nist7241]. The table applies the usual 95% level to the three passes, assuming 100 requests measured in each. The formula is

$$ \frac{\hat p + \dfrac{z^2}{2n} \pm z\sqrt{\dfrac{\hat p(1-\hat p)}{n} + \dfrac{z^2}{4n^2}}}{1 + \dfrac{z^2}{n}} $$

Here $\hat p$ is the measured proportion, $n$ is the number of requests and $z = 1.96$ corresponds to the 95%. For 91 out of 100, the centre is (0.91 + 0.0192) ÷ 1.0384 = 0.895, and the margin is 0.0593 ÷ 1.0384 = 0.057. The range runs from 0.838 to 0.952.

| Measurement | On time | Compatible range |
|---|---|---|
| Pass 1 | 62 of 100 | 52.2% to 70.9% |
| Pass 2 | 84 of 100 | 75.6% to 89.9% |
| Pass 3 | 91 of 100 | 83.8% to 95.2% |
| Pass 3, with more data | 910 of 1,000 | 89.1% to 92.6% |
| Pass 3, with more still | 3,640 of 4,000 | 90.1% to 91.8% |

The rise from pass 1 to pass 2 survives the noise: the ranges do not even touch. The rise from pass 2 to pass 3 is doubtful, because the ranges overlap. And the sentence "we met the 90%" does not stand up with 100 requests: the range runs from 83.8% to 95.2%. Even with a thousand requests and the same 91%, the true value might still lie below the target. With four thousand, the whole range is above 90%.

The number of requests is not the only trap:

- **The week you chose.** A public holiday or a campaign changes who asks for an account. Compare similar weeks, or measure for more than one, before and after.
- **The pass that follows the worst month.** A team that starts changing things right after a very bad result tends to see improvement without doing anything, because part of the bad was bad luck.
- **What was left out of the count.** If rejected requests leave the denominator, rejecting more improves the measurement and worsens the promise.
- **Who measures.** If the same person designs, puts in place and measures, agree the definition in writing beforehand.

The stopping rule becomes more honest like this: **stop when the lower end of the range passes the target, or when the next pass does not pay**. If senior managers prefer to stop at 91 out of 100, that may be a good decision. They need to know that they are betting, and how much.

# linhas
## Why the rounds converge or do not
"Watch it unfold" claimed that one number, the radius, decides whether rework ends. The result is a classic and appears in Smith and Eppinger in different words [@smith1997, p. 12-14]. The proof below is ours and covers both sides.

::: teorema Convergence of rework
Let $A$ be a square matrix with entries greater than or equal to zero and let $u_0$ be a vector with all entries positive. The total work $U = \sum_{t \ge 0} A^t u_0$ is finite if, and only if, the spectral radius $\rho(A)$ is less than 1. In that case, $U = (I - A)^{-1} u_0$.
:::
::: demonstracao
**If** $\rho(A) < 1$. The powers $A^t$ tend to zero. For any $M$ this identity holds

$$ (I-A)\sum_{t=0}^{M} A^t = I - A^{M+1} $$

because the terms in the middle cancel. The matrix $I-A$ has an inverse, since 1 is not an eigenvalue of $A$. Multiplying by the inverse and letting $M$ grow, the sum tends to $(I-A)^{-1}$, and so $U = (I-A)^{-1}u_0$, which is finite.

**If** $\rho(A) \ge 1$. By the Perron and Frobenius theorem, a matrix with non-negative entries has a left eigenvector $w \ge 0$, different from zero, with $w^{\top}A = \rho\,w^{\top}$. Then $w^{\top}u_t = w^{\top}A^t u_0 = \rho^t\, w^{\top}u_0$. Since $u_0$ has only positive entries and $w$ has at least one, $w^{\top}u_0 > 0$. So $w^{\top}u_t \ge w^{\top}u_0 > 0$ in every round, and the sum of the $u_t$ grows without limit.
:::

There is a test that needs no eigenvalue: if the sum of each column is less than 1, the process converges [@smith1997, p. 12]. A column adds up the rework one front spreads across the others. In meeting language: **if each decision of ours forces the others to redo, all together, less than it cost in the first place, the conversation ends**. The test is sufficient and not necessary: a column above 1 can be offset by others.

::: lema When skipping the beginning pays
Let $F>0$ be the cost of the full pass, which always solves the problem, and $c<F$ the cost of the short stretch, which solves it with probability $p$ and, if it fails, is followed by the full pass. The short stretch has the lower expected cost if, and only if, $p > c/F$.
:::
::: demonstracao
The expected cost of the short stretch is $c + (1-p)F$. It is less than $F$ exactly when $c < pF$, that is, $p > c/F$.
:::

The lemma explains an asymmetry that intuition does not show. When you skip $k$ phases at the start of a cycle, the saving is what they cost, and the risk is the whole cycle. Cheap early phases make the shortcut almost useless. It is an argument for keeping the vision short, so that you can revisit it without pain.

## Which agreement to sign first
A team cannot set up contracts between all the fronts at once. Which link in the matrix pays most when it is weakened? Looking for the largest number in the matrix seems natural and can mislead, because the effect also depends on how much work passes through it.

::: teorema The value of weakening a link
Let $T = w^{\top}(I-A)^{-1}u_0$ be the total number of weeks, where $w$ holds the weeks of each front and $\rho(A)<1$. Then

$$ \frac{\partial T}{\partial a_{ij}} = v_i\,U_j, \qquad v = (I-A^{\top})^{-1}w, \quad U = (I-A)^{-1}u_0 $$
:::
::: demonstracao
Call $B = (I-A)^{-1}$. From $(I-A)B = I$ it follows, differentiating with respect to $a_{ij}$, that $-E_{ij}B + (I-A)\,\partial B = 0$, where $E_{ij}$ has 1 in position $(i,j)$ and zero elsewhere. So $\partial B = B E_{ij} B$. Hence $\partial T = w^{\top}B\,E_{ij}\,B u_0 = (B^{\top}w)_i\,(Bu_0)_j = v_i\,U_j$.
:::

In words, the link is worth the product of two things: $U_j$, how much the front of origin works in total, and $v_i$, how much one new unit of work on the receiving front costs once every consequence is added up. The table shows the four links that pay most when each is reduced by 10%. The last column checks the prediction by redoing the whole sum.

| Link, from origin to destination | Fraction in the matrix | $U_j$, origin | $v_i$, destination | Predicted gain, in weeks | Gain when the sum is redone |
|---|---|---|---|---|---|
| Business to data | 0.4 | 2.32 | 6.28 | 0.58 | 0.57 |
| Data to technology | 0.4 | 3.01 | 4.42 | 0.53 | 0.52 |
| Technology to data | 0.3 | 2.59 | 6.28 | 0.49 | 0.48 |
| Data to business | 0.2 | 3.01 | 5.38 | 0.32 | 0.32 |

Check the first row: 10% of 0.4 is 0.04, and 0.04 × 2.32 × 6.28 = 0.58 week.

Two links have the same number in the matrix, 0.4: the one from business to data and the one from data to technology. The first pays more. The reason is that new work on data costs 3 weeks per unit and then spreads. An agreement about **when the business may change the definition of a piece of data** is worth more, in this made-up case, than an agreement of the same size between technical teams. The sum also shows the limit: cutting 10% of the best link saves little more than half a week in 20. A contract changes the game only when it really cuts the link.

## The 1996 manual and today's cycle, phase by phase
Comparing the two texts shows what changed in thirty years. The left-hand column was read in TAFIM [@tafim1996, p. xiv-xvii]. The correspondence is this lesson's interpretation.

| TAFIM, Volume 4 | ADM | What changed |
|---|---|---|
| 1. Initiation and framework | Preliminary, A and part of B | Preparing the team became a phase of its own; the vision gained a separate life |
| 2. Characterisation of the current state | First half of B, C and D | The current picture stopped being a single stage and entered each domain |
| 3. Target architecture | Second half of B, C and D | The target is made domain by domain, and not all at once |
| 4. Opportunities | E | Almost the same: packages and quick gains |
| 5. Migration options | E and F | Plateaus became transition architectures |
| 6. Implementation planning | F | Almost the same: a plan for the first plateau |
| 7. Administration | G and H | Checking what was built gained a phase of its own |

Three differences deserve attention. **The first** is the order of picture and target. In TAFIM, the four views of the current state are characterised before the target begins. In the ADM, the pair "today and target" repeats for each domain, which lets a team finish one domain without having photographed the others.

**The second** is Phase G. In TAFIM, following whether projects comply is a task inside administration, next to the quarterly and half-yearly reviews [@tafim1996, p. 8-2 and H-1]. The ADM separates checking the building work (G) from deciding to change (H). Chequer's master's dissertation, at PUC-Rio, gives a hint that the separation matters. He compared the 84 activities he identified in the ADM of version 9 with the Brazilian federal government's guide to IT planning. Only 15 activities found a partner, and **none** of them from Phases G and H [@chequer2013, p. 52]. The guide planned and stopped before the building work. The ADM goes on until it has checked.

**The third** is requirements management, which the ADM drawing puts at the centre of the circle and the TAFIM drawing does not have [@tafim1996, p. xiv]. The lesson [aula:requisitos] looks after it.

## The order of the report is not the order of discovery
In 1986 Parnas and Clements published an article with a title that sounds like a joke: a rational design process, how and why to fake it. The thesis has two halves.

The first: nobody designs in a straight line. People cannot tell you everything they want, details appear only during construction, outside facts change, ready-made ideas get in the way and everyone makes mistakes [@parnas1986, p. 2]. The second: it still pays to describe an ideal process and to write the documents **as if** it had been followed. That guides people who are lost, brings the result closer to the ideal, makes outside review possible and lets you measure progress [@parnas1986, p. 3].

The article is about software, and the transfer to the ADM is ours. It settles much of the quarrel between "the ADM is a sequence" and "the ADM is not a sequence". The letters A to H are an excellent order for **reading and reviewing** an architecture: promise, work, data and systems, platform, packages, plan, building, change. They need not be the order in which the team **discovered** each thing.

| Artefact | The order it follows | What to record |
|---|---|---|
| File for the people who decide | A to H, clean | The decision that holds today and why |
| Team diary | The real order, with its comings and goings | What the measurement disproved and which phase was reopened |

Mixing the two harms both. A file with every hesitation in it is not read. A diary rewritten to look linear erases exactly what the next pass needs to know. There is an ethical line as well: faking the order in the presentation is acceptable; hiding that the measurement failed is not.

## Where the benefit passes before it arrives
If the ADM works, by what mechanism? The most useful quantitative study we read is the one by Foorthuis and colleagues, with 293 valid questionnaires from 116 organisations in the Netherlands, collected between October 2009 and May 2010 [@foorthuis2015, p. 11]. They did not ask about TOGAF. They asked about ten practices, such as compliance assessment, visible support from management, knowledge exchange and help for projects, and about eighteen perceived benefits.

The model that emerged has a clear shape. The practices do **not** lead straight to the result. They increase project compliance and insight into the architecture. Those two increase capabilities, such as controlling complexity and integrating systems. Only then does performance appear [@foorthuis2015, p. 9-10 and 15-16]. The direct path from practices to project performance was not statistically significant, and adding the direct path to the organisation's performance hardly improved the model: explained variance went from 0.598 to 0.610 [@foorthuis2015, p. 15].

```svg alt="Six boxes joined by arrows. Practices lead to compliance and insight, which lead to capabilities. From there the organisation's performance is reached; insight reaches the projects" legenda="Follow the arrows from top to bottom. Practices do not touch the result directly. Simplified drawing of the model by Foorthuis and colleagues: it leaves out some of the links."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><rect x="110" y="10" width="180" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200.0" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Practices</text><text x="200.0" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">ten, in the study</text><rect x="12" y="104" width="180" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="102.0" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Compliance</text><text x="102.0" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">of projects</text><rect x="208" y="104" width="180" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="298.0" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Insight</text><text x="298.0" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">into the architecture</text><rect x="110" y="198" width="180" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Capabilities</text><text x="200.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">integrate, align</text><rect x="12" y="304" width="180" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102.0" y="326" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Organisation</text><text x="102.0" y="346" font-size="15" text-anchor="middle" fill="#a9b7c6">60% explained</text><rect x="208" y="304" width="180" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="298.0" y="326" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Projects</text><text x="298.0" y="346" font-size="15" text-anchor="middle" fill="#a9b7c6">14% explained</text><path d="M160 62L110 94" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M104 102l4-13 8 9z" fill="#a9b7c6"/><path d="M240 62L290 94" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M296 102l-4-13-8 9z" fill="#a9b7c6"/><path d="M110 156L160 188" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M166 196l-12-3 7-9z" fill="#a9b7c6"/><path d="M290 156L240 188" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M234 196l12-3-7-9z" fill="#a9b7c6"/><path d="M160 250L110 294" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M104 302l5-12 8 9z" fill="#a9b7c6"/><path d="M340 156V294" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M340 303l-6-12h12z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M160 62L110 94L110 156L160 188L160 250L110 294"/></circle></svg>
```

Two readings for anyone using the ADM. First: the products of the phases are worth the understanding and the compliance they bring about. An approved model that nobody consults breaks the chain at the first link. Second: the same model explains about 60% of the variation in the organisation's perceived performance and 14% of the variation in project benefits. The people who carry the effort of compliance, the project team, are the ones who see the least return. That helps to explain resistance and suggests a duty: at each pass, show the project team what it gained.

## Signing is not complying
The same study opened the box of ten practices to see which ones are linked to each result. Three findings change the way to run the phases [@foorthuis2015, p. 17-18]:

- **Being checked weighs most.** Compliance assessment has the strongest link with projects that follow the architecture. Visible support from management comes next, and then knowledge exchange between those who design and those who build.
- **Formal approval weighs against.** Controlling for the other practices, official approval is associated with **less** compliance (a coefficient of −0.11, with a $p$ of 0.010). The authors treat the result as unexpected and offer two explanations: bureaucracy, or the complacency of people who think that signing solved it.
- **Document templates do not move the needle.** The practices centred on project artefacts showed no notable effect.

Compare that with what many teams do when they "implement the ADM": they produce document templates, collect signatures at the end of each phase and leave the Phase G check for later. That is investing in the two practices the study did not link to compliance and postponing the one it linked most.

The figure is of particular interest to a bank. In the sample, government and finance came slightly below the other sectors in compliance, insight and capabilities [@foorthuis2015, p. 17]. And it has a limit: a coefficient of −0.11 is small, came from an exploration and needs repeating before anyone abolishes approvals. In a regulated sector, the signature also meets duties the study did not measure.

::: limite What this study does not prove
These are perceptions gathered once, with no comparison group. The design is exploratory, and the authors say so. A correlation between "we have good practices" and "we have good results" also appears when well-run organisations answer both questions well. The sample came from architecture networks and conferences, where enthusiasm runs higher than average.
:::

## Twenty-two points gained, thirty-five claimed
The model by Foorthuis shows where the benefit passes. What is missing is who claims to be its author when it arrives, because that tends to decide the next pass.

A fictional land institute promised to deliver 90% of property titles within 60 days. The first pass of the cycle stopped at 41%. The second, at 63%. Noêmia, the principal architect, asked each area for one line: how much of those 22 points came from what you changed?

| Area | What changed in pass 2 | Points it says it brought |
|---|---|---|
| Surveying, led by Valdir | Measuring by drone | 15 |
| Technology, led by Samira | Direct look-up at the land registry | 12 |
| Front desk, led by Dirce | A list of documents checked on arrival | 8 |

The sum is 35. The state department will fund one area only in pass 3, and it asked: "who brought the result?".

Nobody lied. Valdir spent the year in the sun, saw land that used to take three days measured in one morning, and it was he who persuaded the department to pay for the whole programme. Samira saw a pile of official letters disappear. Dirce said 8 and apologised for the high number. Juliana Schroeder, Eugene Caruso and Nicholas Epley studied this excess among authors of papers and in study groups: the sum of what each person claims to have done goes beyond 100%, and further beyond it when the group is larger. Part of the reason is that people see their own work better than anyone else's. The excess shrank when people thought, explicitly, about what the others had done [@schroeder2016]. We read the abstract. Those are individuals, not departments competing for a budget. With money on the table we expect more excess, and that is our assumption.

### What the nine offices tell
The three changes did not reach every place at the same time. It was a delay that annoyed everyone, and it is the only thing that allows an answer. The offices handle the same volume.

| Offices | What they received | Before | After |
|---|---|---|---|
| 5 | The list only | 41% | 57% |
| 1 | List and registry | 41% | 66% |
| 3 | List, registry and drone | 41% | 72% |

The list brought 16 points, everywhere. The registry added 9, in four of the nine: 4 points overall. The drone added 6, in three of the nine: 2 points. That makes 16 + 4 + 2 = 22. The cheapest change, from the area that claimed least, produced almost three quarters of the gain.

The table is an indication, and it has holes. One single office separates the effect of the registry from that of the list. The three with drones may have simpler land. And the sum assumes that the effects add up.

### What to do with a table that contradicts the sponsor
Writing "it was everyone's effort" protects Valdir, and the money goes to whoever spoke loudest. Projecting the table in the meeting tells the truth and turns the man who opened the door into an example of exaggeration.

Noêmia took the sheet to Valdir the day before, with a question: "what does the drone do that this measure cannot see?". He answered at once: boundary disputes. She had no way of checking, and did not promise to say it was true. She promised to measure it in pass 3. In the meeting she presented the offices, the holes and a proposal: take the registry look-up to the five that lack it. If the effect repeats, that is about 5 points. The drone in the six that lack it would give about 4, at three times the price.

**The price.** Valdir missed the next two meetings, and the programme lost the strongest voice it had in the department. Telling him beforehand spared him the surprise. It did not buy his agreement.

::: exercicio Four areas and fourteen points
A measure rose by 14 points. Four areas say they brought 9, 7, 4 and 3. Every change went in on the same day, in every place. Write what you tell senior management and what you agree for the next pass.
:::
::: solucao
The claims add up to 23, or 9 points more than there were. A possible answer: "We gained 14 points with four simultaneous changes. I cannot divide the gain, and nobody can with these data. In the next pass, each change goes into one group of places at a time, in an order drawn by lot. That delays the last group by six weeks and gives us the answer."

**Marking, from 0 to 5.** Refuses to share out the 14 in proportion to the claims (2). Proposes different dates or places for each change (1). Says what that separation costs (1). Asks each area to write first what the others did (1).
:::

**One step up.** As a principal, Noêmia changes the pass contract: the order in which each change reaches each place is now chosen so that it teaches, and credit stops depending on memory. A director looks at her own question. With a single budget for whoever "brought the result", she paid three areas to raise the number and none to say "I don't know". If she wants the truth about pass 2, the money for pass 3 cannot be the prize.

# quebre
## The ADM's ancestors were evaluated, and the result was poor
Before asking whether the ADM works, look at the family. The stepwise methods of the 1970s and 1980s were studied in the field, which the ADM hardly has been.

Goodhue, Kirsch, Quillard and Wybo reconstructed the history of four data planning efforts in three organisations, carried out with methods in the BSP line. All were expensive: close to half a million dollars each, and from 6 to 12 months [@goodhue1990, p. 21]. One of the cases regarded as successful contains the most uncomfortable sentence. The person who led it said they would probably not spend that money again, because the process takes too long, costs too much and does not seem to produce a plan that is so much better [@goodhue1990, p. 19]. A manager in the same company summed up the flaw: the method brought out everybody's second most important problem and nobody's first.

The study cites an earlier survey, by Lederer and Sethi, of 80 IT executives: moderate dissatisfaction with the resources required and high dissatisfaction with the execution of the plans [@goodhue1990, p. 3]. And it lists why these efforts are hard to carry through: the business changes during planning, senior managers cannot give the time asked of them, and it stays unclear whether the product is a plan, an architecture or a database.

One detail supports this lesson's thesis. The only case that moved towards integrated systems was the one in which senior management saw data sharing as critical to its strategy [@goodhue1990, p. 23]. Interest was not enough. In ADM vocabulary: Phase A was real there, and a formality in the others.

## The full plan serves one goal, and teams have five
The most useful finding by Goodhue and colleagues is a question: what do you want planning to produce? They separate five goals and judge the method on each [@goodhue1990, p. 6-7 and 21-29]. The methods they studied ask you to describe everything before choosing, like an ADM done in full. That is why the table helps you decide today.

| Goal | What the study concluded about the full plan | For the ADM, it suggests |
|---|---|---|
| Totally integrated systems | This is where the method fits, if management depends on it | A full cycle, with proven sponsorship |
| A data architecture | It can serve, and it is expensive; it has to be enforced to count | A stronger C, with G from the start |
| Choosing what to do first | Too much effort in areas that do not matter | Short A and E, without detailing B to D |
| Rethinking the work | The volume of detail drowns creativity | B with the people who operate it, without modelling everything |
| Educating people and bringing them together | A real benefit, dear if it is the only one | A conversation, and not a cycle |

The last column belongs to this lesson. The study also records a perverse effect: a method that asks for half a year of commitment attracts those who can be spared from operations, and not those who know them best [@goodhue1990, p. 27]. If the right people have no time for your cycle, that is a measurement of the cycle, and not of the people.

## Three governments show what happens when the cycle does not close
**United States, Defense.** After more than 10 years and at least 379 million dollars, the business architecture of the Department of Defense had a limited ability to guide and constrain investment. The GAO pointed, among other causes, to the lack of a detailed plan [@gao2013]. The case uses another framework, not TOGAF. It illustrates the break in the cycle: a great deal of description and little consequence for the decision to spend.

The same body recorded gains elsewhere. Four agencies, besides the Department of the Interior, reported financial benefits linked to architecture, among them 179 million dollars in Defense itself, from streamlining Navy operations and retiring systems between 2008 and 2010 [@gao2012, p. 11]. The amounts were reported by the agencies. Anyone who quotes only one of the two numbers is telling half the story.

**Finland.** The government created its own method and obliged the public sector by law to use it. Katja Penttinen followed the case with data from 2007 to 2017. According to the university, she concluded that progress was slow and impact weak, with signs of weariness with the concept itself. The author says she does not recommend the model to other countries: its use was made compulsory without securing resources, skills or incentives [@penttinen2018]. We read the official news of the thesis defence, and not the thesis, whose repository was offline.

**Brazil.** Between 2014 and 2017 the federal government discussed, in forums, an enterprise architecture framework of its own, FACIN. The study by Vilela-Cury, Ramos, França and Montezano analysed the documents and forums of the period. The authors link its discontinuation to a lack of support from senior administration, and also point to difficulty in practical application. By the time the article was written, the framework's pages were no longer available, and the authors read the case as the difficulty of a programme surviving a change of government [@vilela2023].

The three cases share a pattern. None failed for want of phases. What failed was the link between the architecture and someone with the power, the money and the motive to use it.

## The most cited case study against TOGAF, read with the same rigour
In 2018 Kotusev published the study mentioned in the short part of this lesson. An Australian university with about 500 IT staff and 20 architects declared TOGAF as its main framework. He held nine interviews, across seven different roles, and read more than 200 documents [@kotusev2018, p. 325 and 328].

What he found: only one important recommendation had been adopted, the division into domains, and with changes. The ADM, the content structure and the vocabulary were not in use [@kotusev2018, p. 334]. The person who ran the area said both things in the same breath: that TOGAF was the central reference and that hardly any of it was used.

From there the author climbs to a much broader conclusion: there would be no valid reason to believe that any organisation has found TOGAF useful in a real sense [@kotusev2018, p. 338-339]. Let us separate the parts of the argument.

| Step in the argument | What supports it | What weakens it |
|---|---|---|
| At this university, the ADM was not followed | Interviews and documents cross-checked | Almost nothing; this is the strong part |
| What was adopted is not exclusive to TOGAF | A well-documented history of ideas | A method can be useful by **gathering** old ideas |
| There is no published case of success | The author's own review of 1,075 publications | Absence of a record is not proof of absence |
| The predecessor failed, so the successor is suspect | TAFIM was abandoned | Where an idea came from does not decide whether it works |
| The university is a typical case | Medium size, a sector listed as a user | One case cannot estimate frequency |

The article itself steps back at the end: it says the study cannot give well-founded answers to most of the questions it raises and should be seen as a first step [@kotusev2018, p. 342]. There is also an interest to declare. The author sells books and consultancy with an alternative view, as his website states. That does not invalidate the data. It asks of us the same care he asks for in the face of what The Open Group says about its own product.

His strongest evidence is in another study. Among 27 organisations, five were on the official list of TOGAF users. He found no visible difference between the documents they used and those used by the rest [@kotusev2019, p. 113]. Here there is a comparison, if a small one, and 24 of the 27 organisations are Australian [@kotusev2019, p. 114].

## A defence of planning from outside IT
So far, planning in stages seems only to lose. There is a body of research that defends it, in another field. George, Walker and Monster brought together 87 correlations from 31 studies of strategic planning and performance, in companies and governments. The average association is positive: 0.229, with a 95% interval from 0.186 to 0.271. Using a single correlation per study, it rises to 0.255. The authors classify it as between small and moderate [@george2019, p. 814-815]. The studies disagree a great deal: the share of the variation that comes from real differences between them, and not from chance, is above 90%.

Three details of the study matter to anyone choosing an architecture method:

- **Formal planning was the kind most associated with performance.** Participative planning had a smaller association. That goes against the common belief that formality is always the flaw.
- **The type of result matters.** The link is stronger with effectiveness, achieving what was proposed, than with efficiency, spending less.
- **The yardstick inflates the effect.** Studies with more than one source of data found smaller associations. When the same person answers about the plan and about the result, the two tend to match.

The third point weighs on Foorthuis and van de Wetering, who asked the same people about both things. The first weighs against those who dismiss phases and records as bureaucracy by definition.

How can this be squared with the failure of the data plans? One hypothesis from this lesson: strategic planning defines **where to go** and distributes resources; the plans Goodhue studied drew **everything that exists** before choosing. The first fits in a Phase A done well. The second is a B, C and D without end. If the hypothesis is right, the value of the ADM is concentrated at the two ends, in promising clearly and in checking the building work, and the risk lives in the middle. An average correlation across studies does not prove this; it only makes the question a good one.

## Why someone declares a method they do not follow
The Australian university said it used TOGAF. Was that a lie? There is an explanation that needs no bad faith.

An adopted method does two jobs. On the inside, it organises the work. On the outside, it **signals**: it tells auditors, directors, suppliers and candidates for a post that the area is serious. The second job works even when the first does not happen, because people looking from outside see the name, and not the use. Declaring costs little. Following costs a lot. When nobody checks, what you would expect to see is a great deal of declaration and little use.

This reading makes three predictions you can check in your organisation. The name of the method will appear more in presentations for outsiders than in decision minutes. Outside pressure will increase documents, and not reopened phases. And the distance between what is declared and what is done will shrink when someone asks for the record of the last reopened phase, which is expensive to invent.

This argument belongs to the lesson and applies a general idea about cheap and costly signals. Kotusev comes close by another route, treating the use of TOGAF as symbolic and the field as prone to management fashions [@kotusev2018, p. 339]. The difference matters for action. If it is a fashion, wait for it to pass. If it is a signal, change what gets checked.

## Real use exists, and it is modest too
The claim that nobody has used the ADM does not survive a search. Agnes Nakakawa and colleagues reported, in 2013, two pieces of work in Uganda guided by it: a radiotherapy department and a clinical research centre. The team created a collaboration technique for Phases A to D, because it judged that the method says what to produce and gives little support to the conversation between people [@nakakawa2013, p. 57 and 67-68].

Scores were high on almost everything. On a scale of 1 to 5, freedom to express one's own opinion received 4.43 in one place and 4.67 in the other. The exception teaches more: encouragement to criticise ideas constructively received 1.50 at the hospital and 4.56 at the research centre [@nakakawa2013, p. 70]. The same technique, with the same method, gave opposite results depending on the place. And the limits are clear: people assessed the sessions, the work stopped at the vision, and the team says that the effects would be known only after implementation, beyond the reach of the study [@nakakawa2013, p. 67 and 69].

There is also a large output of case studies that apply the ADM to a company and end at the drawing. Two examples from Indonesia, of which we read only the abstracts: one for a transactions application in a chain of shops [@fianty2023] and another for a company renting heavy equipment [@safrianto2025]. The products are models, gaps, recommendations and a roadmap. The second abstract claims gains in planning and agility, and the method it describes, with interviews and a survey of systems, includes no measurement after implementation. If the pass ends at Phase F, the only part that would say whether it was worth it is missing.

::: experimento Read a case study with five questions
1. Did the organisation have a measurement **before**? What was the value?
2. What was built, besides the document?
3. Was the measurement repeated **afterwards**? How long afterwards?
4. Did whoever assessed it have an interest in the result?
5. What else changed in the same period?

A study that stops at question 2 shows that the method **can be carried out**. Only from question 3 does it begin to show that it **is of use**. The scale belongs to this lesson.
:::

## What can be claimed today, and how strongly
| Claim | Strength | Basis |
|---|---|---|
| The ADM descends from the stepwise methods of the 1960s to the 1990s | High | Documents of the time [@kotusev2016hist; @tafim1996] |
| Declaring TOGAF does not mean following the ADM | Medium to high | One case in depth and a comparison of 27 organisations [@kotusev2018; @kotusev2019] |
| Good architecture practices go together with perceived benefits | Medium | Cross-sectional surveys with 293 and 299 responses [@foorthuis2015; @vandewetering2020] |
| Formal planning goes together with performance, outside IT | Medium | 87 correlations from 31 studies [@george2019] |
| The ADM **causes** benefits | Very low | No study with a before-and-after comparison appeared in our search |
| The ADM is useless | Very low | It extrapolates from one case; there are documented uses [@nakakawa2013] |

The last two rows have the same strength. Those who sell the method and those who attack it usually skip that piece of information.

The whole field has the same weak point. In the review of 1,075 publications on enterprise architecture, 54.2% were conceptual, and more than two thirds of those that recommended something did so without an empirical basis [@kotusev2017, p. 10 and 12]. A recent thesis on the governments of Egypt and Ghana starts from the same lack: without shared metrics, many governments cannot say what value architecture brought [@nehemia2023].

## Who pays when the cycle becomes a ritual
A method also distributes power. Those who master the vocabulary of the phases speak with more authority in the meeting. Someone who knows operations, and does not know the letters, may leave it feeling that they do not understand their own work. In Nakakawa's survey, half of the architects acknowledged explaining the value of architecture in language that is abstract to the listener [@nakakawa2013, p. 11].

The cost of the ritual falls in predictable places: on the project team, which fills in the document and, according to Foorthuis, sees little return; on the person at the counter, who waits another quarter for one field to be corrected; and on the customer, who types the same data twice while the vision is being approved. Three signs that this is happening: nobody remembers the last phase that was reopened, the Phase A measurement does not appear in the Phase G minutes, and people ask for the document "because of TOGAF".

# agora
## A pass contract to use on Monday
This is the smallest document that turns the ADM into a learning cycle. It fits on one page, is written before the pass and is reopened at the end. The example is filled in for pass 2 at Banco Alameda, with fictional data.

| Field | Filled in |
|---|---|
| Promise that has not changed | 90% of accounts ready within one working day |
| Starting measurement | 62%, in the week of 1 to 5 June |
| Restart phase and cause | C. One item of customer data is typed in twice |
| Confidence in the cause, and where it comes from | 85%. Seven of ten late requests stopped there |
| What still holds, and why | A and B. The promise and the flow have not changed |
| Expected measurement and date | From 80% to 88%, in the week of 14 September |
| What would send the team back to A | A measurement below 70%, or a change of promise |
| What would make the team stop | A measurement of 90%, or an expected gain below 6 points |
| Who decides on the date | The director of operations |

Where each field comes from: the confidence and the restart point come from the lemma in "Line by line"; the stopping limit, from the rule of diminishing gains; the date and the expected measurement, from the most common failing of the architectures audited by the GAO, which had a goal and no metric [@gao2012, p. 12]. The template belongs to this lesson. We found no study that tested it.

**When not to use it.** If the change fits in one team and can be undone in a day, talk and do it. If senior management has already decided and will not review, the contract becomes theatre. If nobody can measure the promise, the first job is to build the measurement, and not to draw the architecture.

## Nine pieces of advice from 1996, used as an audit
The TAFIM manual includes in its executive summary a list of critical success factors [@tafim1996, p. xvii-xviii]. Turned into questions, it helps you examine a pass that has already happened. The column of signs is ours.

| Advice | Question for your last pass | Sign that it failed |
|---|---|---|
| Business driven | Which business result did each product support? | Nobody outside IT remembers the programme's name |
| Participative | Were the people who operate it in the sessions, or did they only receive the minutes? | The first objection comes after approval |
| Fast paced | How many days between the doubt and the first delivery? | The calendar has phases, and not results |
| Resolve by assumption | Which assumptions were written down? | Work stopped to wait for a fact |
| Architecture, and not detailed design | What was left for those who build? | The document describes screens |
| Minimum set | Which standard was refused as unnecessary? | None |
| Result above method | Which step was skipped, and for what reason? | "Every step was followed" is the only defence |
| Open | Who disagreed, and where is it written? | The draft circulated only among architects |
| Ongoing | When was the last review after delivery? | The file has not changed since approval |

Two or three failures per pass are normal. The same failure in two passes in a row is a matter for Phase H. And notice what the list is: sensible advice from 1996, with no later test that we found. Use it as a guide for a conversation, and not as a score.

## Which reading of the cycle fits your problem
Rittel and Webber separate tame problems, with a clear formulation and a recognisable end, from wicked ones, in which defining is already taking sides [@rittel1973, p. 160-162]. The separation helps you choose among the three readings of the ADM. The crossing of the two belongs to this lesson.

| Situation | The reading that fits | Why |
|---|---|---|
| Replacing an unsupported system with an equivalent one | Sequence | The target is clear, and surprises live in the execution |
| Opening an account in a day, with unknown causes | Learning cycle | The target is clear, and the path is not |
| Deciding what the company should do in five years | Map of questions, with short passes for each bet | Not even the target is agreed |
| Meeting a rule with a fixed date | Sequence, with a small trial pass first | The deadline does not allow you to find out at the end |

The most common mistake is to apply the first row to the third: a calendar from A to H for a question on which the directorates do not yet agree what success is. The calendar gets finished, and the disagreement comes back in Phase F, when it is time to pay.

## Exercises
::: exercicio 1. From symptom to phase
For each finding, say at which phase to restart and what probably still holds. (a) The customer gives up because she has to go to the branch to sign. (b) The assessment system answers in 40 seconds when there are more than 200 requests a minute. (c) The board decided to serve companies as well. (d) What was built ignores the agreed standard for telephone numbers.
:::
::: solucao
(a) **B**. The problem lies in the work, and the promise stays the same. Data and technology may change as a consequence.
(b) **D**, if the cause is the capacity of the platform. If the delay comes from repeated queries on badly organised data, it is **C**. The symptom alone does not decide, and the complete answer says what evidence would separate the two.
(c) **A**. Who the promise is for has changed. Everything that follows needs checking, even if it survives.
(d) **G**. The design is right and the building work is not. Going back to C to redesign would reward the departure.
:::

::: exercicio 2. The sum behind the shortcut
A team has a cycle of 20 weeks. The vision costs 5, the business phase costs 3 and the rest costs 12. It is 65% confident that the cause lies in the data. Should it restart at C or from A? How much is a diagnosis worth that would raise confidence to 90%?
:::
::: solucao
The short stretch costs 12, and $c/F = 12/20 = 60\%$. At 65%, the shortcut wins narrowly: $12 + 0.35 \times 20 = 19$ weeks against 20.

The diagnosis lowers the expected cost of the shortcut to $12 + 0.10 \times 20 = 14$. The difference is 5 weeks, and that is the most worth paying for it. A mature answer adds that a margin of one week is smaller than the error in any of these estimates. At 65%, the decision is on the fence, and the diagnosis is the best purchase.
:::

::: exercicio 3. Your organisation's matrix
Two fronts, data and technology. Each week spent on data creates 0.8 week of rework in technology, and each week on technology creates 0.9 in data. Does the process converge? And if a contract reduces 0.9 to 0.3?
:::
::: solucao
For the matrix with zeros on the diagonal and values $a$ and $b$ off it, the eigenvalues are $\pm\sqrt{ab}$. In the first case, $\sqrt{0.8 \times 0.9} = 0.849$. It converges, slowly. With the contract, $\sqrt{0.8 \times 0.3} = 0.490$.

Starting from one unit on each front, the total solves $x = 1 + 0.9y$ and $y = 1 + 0.8x$. Without a contract, $x = 1.9/0.28 = 6.79$ and $y = 6.43$, or 13.2 units. With a contract, $x = 1.3/0.76 = 1.71$ and $y = 2.37$, or 4.1 units. The same useful work comes out for less than a third of the effort.
:::

::: exercicio 4. Read the sales sentence
"Our method is based on TOGAF, used by 80% of the world's largest companies, and cuts costs." Separate what the sentence claims, what it suggests and what you would ask for before believing it.
:::
::: solucao
It **claims** an origin and a rate of use. Numbers of this kind come from The Open Group itself, as those who cite them record [@kotusev2018, p. 323]. It **suggests** that declared use is real use and that real use causes savings. The first leap is challenged by the data we have seen, and the second has no study to support it in our search.

What to ask for: an organisation of the same size, with the measurement before and after, the time it took, who measured and what else changed. If there is none, the honest sentence would be "we organise the conversation with the questions TOGAF asks".
:::

## A qualifying question: three files, one budget
Banco Alameda, a fictional bank, has 30 weeks of team time and three requests. The numbers are made up and the data contradict each other on purpose.

- **File 1, digital account.** Cycle from A to H complete. Measurement: 62% on time, target of 90%. The architect says she is 85% confident that the cause lies in the data. The customer service manager disagrees: in her sample, 11 of 20 delays came from customers who did not understand what to sign.
- **File 2, lending.** Documents complete up to Phase F, praised in an audit. Nothing has been implemented. The project has been stuck for seven months because two directorates dispute who owns the customer register.
- **File 3, risk data.** There is no document at all. A team of four people changed a report on their own initiative and cut the month-end close from 9 to 5 days. Internal audit asks for "adherence to the ADM" before the solution is extended.

**Question.** How do you distribute the 30 weeks, at which phase do you start in each file and what do you answer to the auditors? Defend the choice against the best alternative.

::: solucao Commentary and criteria
There is no single right answer. One that can be defended, among others:

**File 1.** Before choosing the phase, settle the conflict between the two samples. The architect's 85% and the manager's 11 out of 20 cannot both be right about the main cause. Two weeks following requests, with criteria agreed between the two of them, are worth more than any drawing. If the manager is right, the pass starts at B, and not at C. Set aside: 2 + 13 weeks.

**File 2.** The block is one of decision rights, a matter for the Preliminary Phase. No week of design will solve it. The budget here is close to zero: a decision by the chief executive on who owns the register, with a deadline. Without it within a month, the file leaves the queue. Proposing to "update the documents" repeats what the audit already praised and nobody used.

**File 3.** It is the only one with a measured result. The answer to the auditors: adherence to a method is a means, and the risk it guards against is real. Extending without knowing who maintains the rule, where the data come from and how to undo it would be unwise. Proposal: write down what is already known under the questions of A, C and G, in 3 weeks, and extend to a second area in 8.

That leaves 4 weeks of slack, declared as such. **The best opposing alternative** puts everything into file 1, which carries the public promise. It wins if the delay costs fines or lost customers that the data in the question do not show.

| Criterion | Insufficient | Good | Excellent |
|---|---|---|---|
| Diagnosis | Accepts the numbers as given | Notices the contradiction in file 1 | Says what evidence would settle it and what it costs to get |
| Use of the cycle | Starts everything at A | Chooses different phases, with reasons | Recognises that file 2 is not a phase problem |
| Evidence | "The method says so" | Cites what the measurement shows | Separates what is measured, reported and assumed |
| Defence | Ignores alternatives | Compares with one | Says under what condition the alternative would win |
:::

## A research project that fits in a master's degree
**Question.** In teams that say they use the ADM, how often is a phase reopened because of a measurement, and is that associated with keeping the initial promise?

**Method.** A multiple case study, with 8 to 12 initiatives from two or three organisations. For each one, reconstruct the timeline from documents and from interviews with different roles, including those who operate and those who built. Code each reopening: phase, declared reason and evidence attached.

**Data.** Minutes, document versions, decision records and series of the promised measurement. A document version has a date, and people's memory does not.

**Threats.** Organisations that agree to take part tend to be those proud of what they do. Informal reopenings leave no trace. Harder initiatives reopen more and deliver less, which reverses the naive reading of the association. Recording the difficulty estimated at the start helps with that last point.

**What would already be a contribution.** The first half of the question on its own, the frequency, would answer something we did not find measured.

# lembrar
## The debate that remains open
**Is the ADM a process or a map?** The 2022 edition made the question livelier. According to Kotusev, who compared the texts, one volume states that the ADM defines a recommended sequence, and guides in the same collection state that it should not be understood as a process or as a sequence [@kotusev2023, p. 2-3]. He concludes that the method has become impossible to criticise, because it says nothing specific. There is a more generous reading: collections written by different groups, in different years, carry the real disagreements of a profession. The two readings predict different things. If it is vagueness, the contradiction will continue in the next revision. If it is a transition, the core volumes will change their wording. The next correction to the standard is a data point for this question.

**Three domains and a layer, or a grid?** Robert Weisman defended in 2019, at the University of Ottawa, a doctorate that ends with a request to change TOGAF. He criticises the ADM from the inside: the method mixes into a single sequence two different things, the area of concern (business, information, technology) and the level of detail. Security, for example, has no place of its own, and the expected degree of detail stays ambiguous [@weisman2019, p. 218-220]. Dietz and Hoogervorst had already criticised version 9 for lacking a theory to support the integration it promises [@dietz2011].

**Does the method matter, or do the practices?** Foorthuis found an association between practices and benefits without asking about a framework [@foorthuis2015]. Van de Wetering, Kurnia and Kotusev, with 299 responses, link the way architecture is deployed to process innovation and alignment, and these to benefits [@vandewetering2020]. If the effect comes from talking early, checking the building work and having support from management, perhaps any method that brings this about will do. Or perhaps some bring it about more than others. Nobody, in our search, has compared them.

::: aberto Three questions and how to attack them
**1. Does the ADM cause any benefit?** Method: compare units of the same organisation that adopt it on dates drawn by lot, with the measurement taken beforehand. Data: the time, cost or error of a real process. Threat: the units talk to each other, and the effect leaks. **What would change our conclusion:** two or more replications with a similar effect.

**2. Which phase pays its own cost?** Method: record hours per phase and the decision that each product changed. Data: calendars and decision records. Threat: important decisions are few, and the sample will be small. The rework model in "Watch it unfold" can be estimated with the same data.

**3. Whose behaviour changes when a method is declared?** Method: interviews and observation before and after a team is certified. Theoretical basis: the study of management fashions, which Kotusev suggests to explain the curve of publications in the field [@kotusev2017, p. 11]. Threat: people who get certified already wanted to change.
:::

## What to take into the next conversation
The cycle is old, and honesty about it is rare. The 1996 manual already asked for weeks instead of months and for a return to any point. Thirty years later, the evidence does not let you say that the ADM works or that it does not. It lets you say where to look: whether a measurement proved someone wrong, whether a phase was reopened because of it, and whether the promise from the beginning appears in the minutes of the end.

To go on, see [aula:togafpartes] to find the right text inside the collection, [aula:iteracao] to plan the passes and [aula:medirea] to choose signals that change decisions.
