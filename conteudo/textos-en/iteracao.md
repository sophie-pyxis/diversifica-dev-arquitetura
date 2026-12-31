# ideia
## The waterfall became famous through a text that rejected it
The phrase "the ADM is not a waterfall" assumes that someone defended the waterfall. It is worth finding out who. The document most often cited as its origin is a 1970 article by Winston Royce on large software projects. The drawing in steps is there. Right below it, the author writes that he believes in the concept, and that the implementation described is risky and invites failure [@royce1970, p. 329].

The reason is the one from your first pass. Testing comes at the end, and that is where the system meets the world for the first time. If something essential fails there, the process returns to the start, and time or cost can overrun by up to 100% [@royce1970, p. 329]. Royce hopes that the returns will stay between neighbouring steps. Two drawings later he admits that they never do [@royce1970, p. 330].

The cure he proposes surprises anyone who has only seen the picture. The third of his five steps is called doing it twice. If the program is new, the version delivered should be the second one. The first is the whole process in miniature: in a 30-month job, 10 months of pilot; in a 12-month one, perhaps 3 [@royce1970, p. 334]. It is the small end-to-end cycle that Banco Alameda chose, with a suggested size.

How did a text in favour of going back become the banner of the single pass? Craig Larman and Victor Basili followed the trail. They show iterative development since the 1950s and point out that many people misread Royce as the model of the single pass [@larman2003, p. 48]. They also tell the story of a United States military standard that, in the 1980s, required a document-driven process. Its main author said years later that he had consulted the literature and colleagues, had heard of no alternative, and would now recommend iterating [@larman2003, p. 53].

The short return is, in fact, older than the picture. The same survey finds planned cycles in the experimental X-15 aircraft in the 1950s and in the Mercury space programme, with half-day iterations, a fixed time and a technical review of every change [@larman2003, p. 47]. In the 1970s, a helicopter and ship system for the United States Navy was delivered in 45 time-limited cycles over four years [@larman2003, p. 49]. These were expensive projects, with lives at stake and military contracts. The idea that iterating belongs to small, informal companies does not survive that record.

This matters to anyone who uses TOGAF. In 2022, the 10th Edition removed the arrowheads from the ADM circle. According to someone who compared the texts, the intention was to stop the method from looking like a waterfall, but the logic of steps remains in the older volumes [@kotusev2023, p. 1-2]. In 1970 as in 2022, the picture beats the paragraph. **If you want the team to go back, draw the return into the plan, with a week and a name**. Explaining that "the method allows it" is not enough.

::: limite What we did not read
The TOGAF chapters on iteration ask for registration, and this lesson did not read them. What we say about them comes from authors who read and cite them. The Open Group itself publishes a guide to applying the ADM with sprints, of which we saw the public record [@g210].
:::

## Three words for three different returns
In meetings, "iterate" covers things that differ in cost and in worth. Separating them settles a good part of the argument.

::: definicao Iteration, increment and rework
**Iteration** is going through the same questions again with new information. **Increment** is adding a part that did not exist yet, without redoing the previous one. **Rework** is redoing something taken as finished because it was wrong or because what it rested on has changed. The definitions are this lesson's, assembled from the literature on design.
:::

Darian Unger and Steven Eppinger, who studied development processes in companies, place rework inside iteration, as the kind that responds to an avoidable mistake. They add an idea that changes the conversation: well-run iteration **prevents** rework [@unger2009, p. 389]. The return planned in April buys the emergency return that will not happen in October.

| What happens at Banco Alameda | Name | What to ask |
|---|---|---|
| A pass from A to E with one channel, to test two assumptions | Planned iteration | What must this pass reveal? |
| After the individual account, designing the joint account | Increment | Can the earlier part bear the new one? |
| The activation data does not exist, and C and D are redone | Rework | Who depends on it, and when could we have known? |
| Leadership changes the goal from one day to one hour | New promise | Is this still the same work? |

The second row hides a trap. A team can deliver increment after increment for a year without ever going back to a decision. The calendar looks iterative, and nothing has been learned. The fourth row hides another: calling a change of scope an iteration makes the design team pay for a decision taken by leadership.

## There are three circles, and each has a different owner
The ADM repeats at more than one scale. A German study that analysed version 9.1 records that TOGAF speaks of iterating to build up the full landscape of the architecture and to change the very capability of doing architecture [@hauder2014, p. 40]. Add the returns between the phases of a single piece of work, and there are three circles.

| Circle | What repeats | Who can order a repeat | Typical length in this lesson |
|---|---|---|---|
| Inside one piece of work | Phases B, C and D, until the pieces fit | The team | Days to weeks |
| Between pieces of work | A cycle from A to H for part of the company | Whoever sponsors the portfolio | Months |
| Around the practice | The Preliminary Phase: who decides, by which method | Leadership | A year or more |

The lengths are our examples. The point lies in the third column. When the team goes back from D to C, it decides alone. When it goes back from D to A, it needs the person who made the promise. When it finds that nobody has the authority to settle the conflict, the return is to the Preliminary Phase, the subject of [aula:prelim], and no amount of design can replace it.

```svg alt="Five boxes in a row, from Preliminary to D. A short arrow returns from D to C, a long one from D to A, and another, below, from D to Preliminary" legenda="Green: corrects the execution. Yellow: corrects the promise. Purple: corrects who decides and by which rule. P is the Preliminary phase."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="8" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="40" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">P</text><text x="40" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">who</text><rect x="88" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="120" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="120" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">vision</text><rect x="168" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="200" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">work</text><rect x="248" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="280" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><text x="280" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">data</text><rect x="328" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="360" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">D</text><text x="360" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">tech</text><path d="M344 120V92H280V108" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M280 119l-6-12h12z" fill="#34d399"/><text x="318" y="84" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">adjustment</text><path d="M374 120V52H120V108" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M120 119l-6-12h12z" fill="#facc15"/><text x="235" y="44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the promise changes</text><path d="M360 172V214H40V184" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M40 173l-6 12h12z" fill="#c084fc"/><text x="200" y="236" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">who decides changes</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">The further back you go,</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#a9b7c6">the more people must be in the room</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M374 120V52H120V112"/></circle></svg>
```

## Correcting the execution or correcting the question
Chris Argyris, who studied why organisations repeat mistakes, named that difference. A thermostat that turns on the heating below a certain temperature corrects errors without discussing the temperature chosen: that is **single-loop learning**. If it asked why that temperature, it would be doing **double-loop learning** [@argyris1982]. Argyris observed that almost everything organisations learn is of the first kind, and that they build, without noticing, systems that silence the second.

In the ADM, going back to phase C is usually single-loop: the promise stays, the means change. Going back to phase A is double-loop: the promise is in question, and with it the name of whoever signed it. This explains an asymmetry that any team recognises. The return to C appears in the minutes with pride. The return to A appears as a "scope adjustment", months later, in a low voice.

One practical consequence, which is an inference of this lesson: count the two separately. If in a year every return went to C and D, either the promise was perfect or nobody felt authorised to say that it was not.

## Iterating is one answer to not knowing, and there are three others
Going back always seems virtuous, and it is not. Arnoud De Meyer, Christoph Loch and Michael Pich distinguish the kind of not knowing in a project before choosing how to manage it [@demeyer2006, p. 4-9]. The formal argument is in an earlier article by the same authors [@pich2002].

- **Variation.** Everything is known, and times fluctuate a little. Answer: a plan with slack.
- **Foreseeable risk.** We know what may go wrong, and not whether it will. Answer: a plan with alternatives ready.
- **Unforeseeable influence.** There are things we do not even know how to ask about. Answer: **learn**, that is, iterate and revise the plan with whatever turned up.
- **Unforeseeable, and testing is cheap.** Answer: **select**, that is, run several alternatives in parallel and keep the best.

Their example is worth reading. A mining company and an engineering firm built the first plant for a new process to transform iron ore. The risk list was made with care. At start-up, the listed problems hardly occurred, and those that occurred were hardly on the list. Each return took days to cool the plant down and heat it up again. The plant worked in 2001. Before that, the leadership was replaced, and competent people had their careers damaged, because the board read each return as a broken promise [@demeyer2006, p. 3-4].

Notice what was missing. The team was iterating. The board believed it was looking at a plan. **An iteration that only one side recognises is read by the other side as failure.** Saying aloud "this part is unknown ground, and we will be coming back" is part of the work of phase A.

| What we know about the one-day account | Kind | How to manage it |
|---|---|---|
| Each signature takes from 1 to 3 days | Variation | Slack in the schedule |
| The verification supplier may go down | Foreseeable risk | A contracted alternative |
| Nobody knows why the queue grows in the afternoon | Unforeseeable | A short pass with a measure |
| Three screen designs compete, and a test costs one day | Selection | All three in parallel |

## What is left to the neighbouring lessons
The lesson [aula:togaf] showed what the cycle is, where it came from, when rework converges, how certain you must be to skip phases, and when to stop. Here the question is another one: how to **plan** the returns, and what to do with the rest of the design when one of them happens. Who settles deadlocks is in [aula:board]. Design that grows inside agile teams is in [aula:arqagil], and managing change after the build is in [aula:faseh].

# imagine
## The rehearsal is right about dependency
The rehearsal gets the main thing right: the letter links scene 2 to scenes 3 and 4, and not to scene 1. The director neither starts the play again nor repairs only the spot where the problem appeared. They follow the object. Keep the question "where does the letter go?", because it becomes a method in "Watch it unfold".

It is also right about the date. The rehearsal has an end: opening night is sold. That forces a choice about which flaw stays. Architecture work with no opening night tends to rehearse the same scene for ever.

## What it hides
**Running through again is cheap on stage.** Redoing three scenes costs an afternoon. Redoing three phases, after hiring a supplier and training a branch, costs a quarter. The image makes going back look light.

**The cast is the same.** Whoever played scene 2 is there when it changes. In a company, the person who designed the data may have moved to another project, and the return begins by finding out why the letter was in the drawer. The record of the decision plays the part of the cast's memory.

**Those who repeat did not choose to.** The actor who already had scene 3 right goes through it again because of a drawer. In theatre that is part of the craft. At work, a person who redoes a map for the third time, because of changes nobody explained, learns one thing: finishing early is dangerous. We return to that person in "Break it on purpose".

**The audience takes no part.** In rehearsal, the surprise appears to the director. In the bank, the one who notices that the letter is out of reach is the customer. The most faithful rehearsal is the one that has a real customer, with a real application, walk through the scenes.

# preveja
## Planners already know they will have to go back, and plan as if they would not
The 9-week schedule was well made. What it lacked was the line for the returns. That omission is one of the most studied in the psychology of judgement.

Roger Buehler, Dale Griffin and Michael Ross asked students, already close to finishing their final-year thesis, for their best estimate of the time left. The average was 33.9 days. They took 55.5. Only 29.7% finished in the time they had called the most likely. Even the pessimistic estimate, "if everything goes wrong", fell short: 48.6 days, and fewer than half met it [@buehler1994, p. 369]. The sample is small, 33 people with a submitted thesis, and the effect reappeared in other studies in the article with school and household tasks.

The interesting part is the reason. People **remember** that they were late before. They do not connect the memory to the present case: they explain the earlier delay by a passing, specific cause. In one of the experiments, asking them to recall past deadlines did not help. The optimism vanished when they had to write how past experience might repeat itself in **this** task [@buehler1994, p. 376].

There is an honest caveat. In that condition, the forecast stopped erring always on the same side, and it did not become more precise: the average size of the error stayed the same [@buehler1994, p. 376]. It is good for setting time aside. It is not good for promising a date.

::: exemplo The question that changes the estimate
Before closing a plan, replace "how many weeks?" with three questions, in this order. How many weeks did the last similar design take, from the first meeting to the decision? What reasons made the team go back? Which of them could happen here, and in which phase? The answer to the third becomes a line in the plan. The script adapts Buehler's experiment and has not been tested in architecture.
:::

In the same article, people estimating **someone else's** task erred the other way and mentioned future problems about four times as often [@buehler1994, p. 379-380]. A colleague from outside is a cheap consultant. Show them the plan and ask where it goes back.

## The point where everyone is fooled is "almost done"
Projects that stall near the end have a name in the literature: the **90% syndrome**. David Ford and John Sterman studied two integrated circuit projects. The first, planned for 39 weeks, was 73% complete on the final date and ended in week 69. The second, planned for 34, showed 79% on the date and ended in week 81 [@ford2003a, p. 178 and 182]. Neither had returns in its schedule. Experienced people expected them, and the plan left them out because leadership believed that tight targets motivate.

The "90%" misleads for a reason that applies to the ADM: it counts what has been **done**, and not what has been **checked**. A phase C that is finished and has never been set against the core system is not 100% complete. It is in a state that nobody measures.

| Report in the meeting | What to ask next |
|---|---|
| "Phase C is finished" | Who outside the phase has already used the result? |
| "We are at 80%" | 80% of the plan or 80% of what has been checked? |
| "Only adjustments are left" | Did the last similar job also have only adjustments left? |

## Those before and those after disagree about when to start
The same authors put one question to four people on one of those projects: with this much of the product definition released, how much of the design can be done? The two people upstream, from marketing and from product architecture, thought the design could start early. The two who did the designing thought it needed most of the specifications first [@ford2003a, p. 181-182]. Nobody was lying. The divergence had already caused friction in earlier projects, and writing it down opened the conversation.

They are four people in one company, so there is no general law here. There is an excellent exercise for your team. Ask the people doing phase B and the people doing phase D to draw the same curve, in secret. The distance between the two is rework that does not have a name yet.

## "Finding out late costs a hundred times more": check before repeating it
Almost every defence of iteration leans on the idea that fixing late is far more expensive. In 2016, Tim Menzies and colleagues tested that belief in 171 software projects from 2006 to 2014. They did not find the effect: resolving a defect in a later phase did not cost, in any consistent way, much more than resolving it soon [@menzies2016, p. 1]. They warn that the projects all used the same disciplined process, created at the institution of two of the authors [@menzies2016, p. 3].

The finding does not license leaving things for later. It changes the question. An isolated defect, in a team that checks early, may cost the same in any phase. What makes a surprise in architecture expensive is **what has been built on top of it**. In the case of Banco Alameda, the return that reaches two phases costs 5 weeks, and the one that reaches four costs 8. The clock weighs little in that sum. The number of floors weighs a lot.

# rodar
## What to redo: follow the letter, not the calendar
The case in the first pass redid everything from the corrected phase to the phase of the discovery. It is a cautious and crude rule: it also redoes what never used the corrected decision. With a record of **who uses what**, you can do better.

The problem is an old acquaintance of people who build large programs. When a file changes, the build tool must know which results have gone stale. Andrey Mokhov, Neil Mitchell and Simon Peyton Jones define a good build as one that runs a task at most once, and only if it depends, directly or indirectly, on something that changed [@mokhov2018, p. 79:3]. They also describe a refinement, **early cutoff**: if the redone task gives the same result as before, whatever depends on it need not be redone [@mokhov2018, p. 79:5].

The table describes eight pieces of the account design. The weeks and links are invented. With it, you can apply the three rules in pencil.

| Piece | Weeks | Uses |
|---|---|---|
| promise | 1 | nothing |
| flow | 2 | promise |
| legal limit | 1 | promise |
| data | 3 | flow |
| screens | 2 | flow |
| integration | 2 | data |
| network | 2 | legal limit |
| packages | 1 | screens, integration and network |

Suppose the data changed. Mark that piece in pencil, go down the table and mark every piece that uses one already marked. Then add up the weeks.

| Situation | What to redo | Sum | Weeks |
|---|---|---|---|
| Calendar: everything from data on | data, screens, integration, network, packages | 3 + 2 + 2 + 2 + 1 | 10 |
| Dependency: only what depends on it | data, integration, packages | 3 + 2 + 1 | 6 |
| Early cutoff: data comes back the same in what the others use | data | 3 | 3 |
| Dependency, when the promise changes | all eight pieces | 1 + 2 + 1 + 3 + 2 + 2 + 2 + 1 | 14 |

The calendar rule says to redo 10 weeks. The dependency rule, 6: screens and network do not use the data and stand. The third row, early cutoff, is the most valuable. The team redoes the data, compares, and finds that what the others were using stayed the same. It stops there, at 3 weeks. The last row shows the opposite: changing the promise brings everything down.

```svg alt="Eight pieces linked by dependency. Data changed; integration and packages, which depend on it, are in red; screens, network and the rest stay grey" legenda="Follow the thick lines from data. Only what lies on their path needs reviewing. Screens and network come later in the calendar and do not depend on data."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><path d="M198 56L86 82" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="86" cy="82" r="4.5" fill="#5b6b7d"/><path d="M198 56L322 82" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="322" cy="82" r="4.5" fill="#5b6b7d"/><path d="M86 126L74 152" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="74" cy="152" r="4.5" fill="#5b6b7d"/><path d="M86 126L220 152" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="220" cy="152" r="4.5" fill="#5b6b7d"/><path d="M74 196L74 222" stroke="#fb8b8b" stroke-width="3" fill="none"/><circle cx="74" cy="222" r="4.5" fill="#fb8b8b"/><path d="M322 126L322 222" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="322" cy="222" r="4.5" fill="#5b6b7d"/><path d="M220 196L198 292" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="198" cy="292" r="4.5" fill="#5b6b7d"/><path d="M74 266L198 292" stroke="#fb8b8b" stroke-width="3" fill="none"/><circle cx="198" cy="292" r="4.5" fill="#fb8b8b"/><path d="M322 266L198 292" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="198" cy="292" r="4.5" fill="#5b6b7d"/><rect x="132" y="12" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="198" y="39" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">promise</text><rect x="20" y="82" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="86" y="109" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">flow</text><rect x="256" y="82" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="322" y="109" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">legal limit</text><rect x="8" y="152" width="132" height="44" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="74" y="179" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">data</text><rect x="154" y="152" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="220" y="179" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">screens</text><rect x="8" y="222" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="74" y="249" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">integration</text><rect x="256" y="222" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="322" y="249" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">network</text><rect x="132" y="292" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="198" y="319" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">packages</text><text x="12" y="356" font-size="15" text-anchor="start" fill="#fb8b8b">yellow changed; red needs reviewing</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M74 196V222M74 266L198 292"/></circle></svg>
```

Early cutoff has a condition that teams forget: it only works if someone **compares** the new version with the old one, in the parts the other pieces use. Without the comparison, "the document changed" becomes "everything changed", and the whole architecture is reopened over a comma. Ask whoever makes a correction for a sentence in this form: "X changed; anyone who only uses Y need not look".

::: limite What the record does not guarantee
The table only shows the links that were written down. A study that we will meet in "Break it on purpose" followed thousands of changes in a large system and found change spreading between parts with no documented link. Treat the calculated list as the minimum to review, and leave one open question for the neighbours: "does this touch anything of yours that is not here?".
:::

## The pilot only pays if it reveals half the damage
In the challenge of the first pass, a slice of 30% of the work saved 6.4 weeks. The sum assumed that the slice reveals everything. Royce, with his pilot of a third of the schedule, assumed something similar. And if it reveals only a part?

Call $c$ the cost of the pilot, $R$ the rework that will come if nothing is done, $q$ the chance that the surprise exists and $d$ the share of it that the pilot reveals in time. The pilot pays when what it saves exceeds what it costs:

$$ q\,d\,R > c \qquad\Longleftrightarrow\qquad d > \frac{c}{q\,R} $$

The pilot costs 30% of 22 weeks, that is, 6.6. The rework it tries to avoid is 13 weeks, which is 22 minus the plan of 9. Dividing 6.6 by 13 gives 51%, and that is the least it must reveal.

| The pilot reveals | Sum: pilot + plan + what slipped through | Total in weeks | Compared with 22 |
|---|---|---|---|
| 100% | 6.6 + 9 + 0 | 15.6 | saves 6.4 |
| 80% | 6.6 + 9 + 2.6 | 18.2 | saves 3.8 |
| 50% | 6.6 + 9 + 6.5 | 22.1 | loses 0.1 |
| 30% | 6.6 + 9 + 9.1 | 24.7 | loses 2.7 |

And if the surprise may not exist at all? The minimum rises, because some pilots will have nothing to reveal.

| Chance that there is a surprise | Sum | Least the pilot must reveal |
|---|---|---|
| 100% | 6.6 ÷ 13 | 51% |
| 70% | 6.6 ÷ 9.1 | 73% |
| 40% | 6.6 ÷ 5.2 | impossible: above 100% |

With the bank's numbers, the pilot must reveal more than 51% of the rework. If it reveals half, the team breaks even. If it reveals 30%, going straight ahead would have been better. And if the chance of a surprise is 40%, no pilot at this price pays, however faithful it is.

```svg alt="Chart of total weeks. With no pilot, a fixed 22. With a pilot, the line falls from 28.6 to 15.6 and crosses 22 when it reveals 51% of the rework" legenda="Vertical axis: weeks. To the left of the yellow point, the pilot only adds work. The green band is where it pays for itself."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M64 202H364" stroke="#2b3a4d"/><text x="54" y="207.5" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M64 135H364" stroke="#2b3a4d"/><text x="54" y="140.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><path d="M64 68H364" stroke="#2b3a4d"/><text x="54" y="72.5" font-size="15" text-anchor="end" fill="#a9b7c6">25</text><text x="64" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="214.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="364" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><rect x="216" y="19" width="148" height="197" fill="#34d399" fill-opacity=".14"/><path d="M64 108H364" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M64 19L364 194" stroke="#34d399" stroke-width="3"/><circle cx="216" cy="108" r="7" fill="#facc15"/><text x="216.3076923076923" y="94.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">51%</text><text x="70" y="128.0" font-size="15" text-anchor="start" fill="#fb8b8b">no pilot: 22</text><text x="356" y="143.39999999999998" font-size="15" text-anchor="end" fill="#34d399">with a pilot</text><text x="214" y="266" font-size="15" text-anchor="middle" fill="#a9b7c6">share of the rework the pilot reveals</text></svg>
```

Three decisions follow.

- **The slice should be hard, not gentle.** Choose the channel with the strangest rule, the branch with the longest queue, the kind of customer that gets stuck most. A pilot that works first time may not have revealed anything.
- **Write the assumptions down first.** Without a list, nobody knows whether the pilot revealed 80% or 20%.
- **A known change needs no pilot.** If $q$ is low because the team has done it three times before, the trial pass is an expensive ritual.

The model is this lesson's. It counts weeks and ignores that a pilot also trains people and convinces doubters. Those gains are real. Do not use them to hide that the pilot revealed nothing.

## Schedule the return or keep watch
There are two ways to plan a return. In the first, it has a date and happens even if all seems well. In the second, the team watches agreed signals and goes back only if one of them lights up. Instinct says that scheduling is safer. A small sum shows when.

Let $c$ be the cost of a return, $q$ the chance that it is needed, $v$ the cost of watching and $a$ what is lost by finding out through the signal and not on the date. Scheduling always costs $c$. Watching costs $v + q(c+a)$. Scheduling is cheaper when

$$ c\,(1-q) < v + q\,a $$

With $c = 5$ weeks, $q = 0.3$, $v = 0.5$ and $a = 4$, the left side gives 3.5 and the right side 1.7. Watching is better. If late discovery costs 12 weeks, the right side rises to 4.1, and scheduling wins. If the chance of needing it is 70%, the left side falls to 1.5 and the right side, with $a = 4$, goes to 3.3: scheduling wins again.

In words: **schedule the first return, when almost nothing has been checked; move to watching when the largest assumptions have fallen or settled**. Watching only counts as a plan if the signal, the limit and the person who looks are written down. Without that, $a$ grows in silence. Medicine tested this same choice on people, and the result is in "Break it on purpose".

## Measuring several times and stopping when it works is a way to fool yourself
A team iterates. At the end of each cycle it measures 100 applications and compares them with the 90% target. In the fifth cycle, the measure gives 91, and everyone celebrates. It may be learning. It may be luck with patience.

Suppose the worst: nothing improved, and the true rate is 85% all along. What is the chance that at least one of the measures reaches the target?

The binomial distribution gives the chance of 90 or more successes in 100 when each application has an 85% chance: 9.94%. A spreadsheet has this calculation ready. The rest is multiplication. Failing one measure has a chance of 90.06%; failing five in a row, 0.9006 multiplied by itself five times, or 59.2%. That leaves 40.8% for at least one pass.

| What the team does | Chance of passing without having improved |
|---|---|
| Measures once | 9.9% |
| Measures up to 2 times and stops on a pass | 18.9% |
| Measures up to 5 times and stops on a pass | 40.8% |
| Measures up to 10 times and stops on a pass | 64.9% |
| Passes once and confirms with another 400 applications | 0.02% |
| Does five cycles with that confirmation | 0.11% |

The chance of also passing the confirmation, with 360 or more out of 400, is 0.21%. Multiplied by 9.94%, it gives the 0.02% in the table.

Measuring once, the chance of passing by luck is about 10%. Measuring five times and stopping on a pass, it goes above 40%. **Anyone who iterates until the measure passes is, in part, drawing lots.** Clinical research knows this as repeated analysis of accumulating data. John Ludbrook points out that clinical trials adjust the yardstick when they peek at the data midway, and that in laboratories many people peek in secret and do not adjust [@ludbrook2003]. The sum above differs from his in one respect: each cycle gathers new applications, so the measures are independent.

The defence is cheap and is in the last two rows of the table. When a cycle passes, measure again with more applications before declaring it. With a confirmation of 400, the chance of passing by luck falls to 0.02% per cycle. The price is one more week. The discussion of the margin of the measure is in [aula:togaf]. The new point is that **repeating the cycle raises the risk of fooling yourself, and the plan must provide for the confirmation**.

## Where a return spends its time
A change that needs 12 hours of work can take weeks. Christian Terwiesch and Christoph Loch followed change requests in the design of a car's climate control. The tasks, added up, did not exceed 10 days. The request sometimes took months, or a year, and up to 90% of that time was waiting [@terwiesch1999, p. 8]. In the numerical example they built, one trip through the process takes 64.2 working hours for 5.5 hours of work [@terwiesch1999, p. 12].

The culprit is how busy each desk is. When a person works at a fraction $\rho$ of capacity, the time spent waiting in front of them is, for requests that arrive at no fixed time and tasks whose length varies a good deal,

$$ \text{wait} = \frac{\rho}{1-\rho}\times \text{task time} $$

With half the diary full, the wait equals the task. At 90%, it is nine times the task. The table applies the formula to an invented route through the bank.

| Desk | Load | Hours of work | Sum for the wait | Hours waiting |
|---|---|---|---|---|
| Process owner | 50% | 2 | 0.5 ÷ 0.5 × 2 | 2 |
| Data team | 70% | 6 | 0.7 ÷ 0.3 × 6 | 14 |
| Risk | 80% | 2 | 0.8 ÷ 0.2 × 2 | 8 |
| Architecture | 90% | 1 | 0.9 ÷ 0.1 × 1 | 9 |
| Finance | 60% | 1 | 0.6 ÷ 0.4 × 1 | 1.5 |
| Total |  | 12 |  | 34.5 |

Now compare two changes. In the first, the data team decides for architecture: the architecture desk leaves the route, and the data desk goes to 7 hours of work and 75% load, which gives 21 hours waiting. In the second, no desk goes above 70%: the wait at risk falls to 4.7 hours and the one at architecture to 2.3.

| Route | Work | Waiting | Share of the time with someone working |
|---|---|---|---|
| As it is | 12 h | 34.5 h | 26% |
| Data decides for architecture | 12 h | 32.5 h | 27% |
| No desk above 70% | 12 h | 24.5 h | 33% |

The formula is the case of the Pollaczek and Khinchine relation in which the standard deviation of the task length equals its mean. With tasks that always take the same time, the wait would fall by half.

```svg alt="Bars by desk: process with 2 hours of work and 2 waiting, data with 6 and 14, risk with 2 and 8, architecture with 1 and 9, finance with 1 and 1.5" legenda="The green part is work; the red part is waiting, with the hours beside it. Architecture spends 1 hour on the request and holds it for 9."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="130" y="53" font-size="15" text-anchor="end" fill="#e6edf3">process</text><rect x="140" y="34" width="22" height="26" fill="#34d399"/><rect x="162" y="34" width="22" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="190" y="53" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">2</text><text x="130" y="93" font-size="15" text-anchor="end" fill="#e6edf3">data</text><rect x="140" y="74" width="66" height="26" fill="#34d399"/><rect x="206" y="74" width="154" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="366" y="93" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">14</text><text x="130" y="133" font-size="15" text-anchor="end" fill="#e6edf3">risk</text><rect x="140" y="114" width="22" height="26" fill="#34d399"/><rect x="162" y="114" width="88" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="256" y="133" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">8</text><text x="130" y="173" font-size="15" text-anchor="end" fill="#e6edf3">architecture</text><rect x="140" y="154" width="11" height="26" fill="#34d399"/><rect x="151" y="154" width="99" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="256" y="173" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">9</text><text x="130" y="213" font-size="15" text-anchor="end" fill="#e6edf3">finance</text><rect x="140" y="194" width="11" height="26" fill="#34d399"/><rect x="151" y="194" width="16.5" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="173.5" y="213" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1.5</text><rect x="20" y="244" width="16" height="16" fill="#34d399"/><text x="44" y="257" font-size="15" text-anchor="start" fill="#a9b7c6">hours of work</text><rect x="200" y="244" width="16" height="16" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><text x="224" y="257" font-size="15" text-anchor="start" fill="#a9b7c6">hours waiting</text></svg>
```

That is 12 hours of work and 34.5 waiting. The architecture desk spends 1 hour and holds the request for 9. Giving the data team the decision that belonged to architecture, even though it makes that team busier, cuts 2 hours. Giving slack to the two fullest desks cuts 10. In the real case, the authors calculated that a manager able to approve on the spot, without waiting for the weekly meeting, would shorten the route by 28% [@terwiesch1999, p. 13].

Go back to the 9-week plan. If each return passes through five desks, it does not only cost the rework: it costs the queue. A company that wants to iterate and keeps architecture at 90% load has asked for one thing and bought another. The study is of a car project, and its numbers do not carry over. The mechanism holds for any full desk.

# linhas
## The calendar rule never forgets, and almost always exaggerates
The table of the eight pieces compared two rules for going back. It is worth proving what each one guarantees, because the proof tells you when to use which.

Take a design with pieces $1, 2, \dots, n$, numbered in the order they were made. Write $i \to j$ when piece $j$ uses piece $i$, and suppose that every piece only uses earlier ones: $i \to j$ implies $i < j$. If piece $k$ changes, a piece is **at risk** when there is a path from $k$ to it.

::: teorema Who is at risk
(a) Every piece at risk comes after $k$ in the order. (b) The set at risk is the smallest that a team can review without leaving out a piece resting on the old decision, when it only knows the links. (c) Go through the pieces at risk in order. Redo piece $j$ only if one of those it uses has in fact become different in what $j$ uses. At the end, every piece excused is still valid.
:::
::: demonstracao
(a) A path from $k$ to $j$ is a sequence $k \to i_1 \to \dots \to j$. Each arrow increases the number, so $k < j$.

(b) Outside the set there is no path from $k$: the piece uses neither $k$ nor anything resting on $k$, and it is still valid. Inside it, take away any piece $j$. There is a path from $k$ to $j$, and nothing that is known rules out that every step of the path has changed. Whoever leaves $j$ out accepts a risk they cannot discard. So no smaller set is safe.

(c) By induction on the order. When it is the turn of $j$, all the pieces it uses have already been settled, because their numbers are smaller. If none became different in what $j$ uses, the inputs of $j$ are the same as before, and the old design of $j$ was made for exactly those inputs. So it is still valid, and whoever uses $j$ receives what they received before.
:::

Part (a) justifies the calendar rule: redoing everything that came later includes everyone at risk. Part (b) says that it usually includes too many. Part (c) is early cutoff, with its condition written down. The hypothesis that fails most often is the first. When two phases use each other, no order will serve, and the pair must be treated as a single piece, or as the rework matrix in [aula:togaf].

| Situation | Recommended rule |
|---|---|
| Nobody recorded who uses what | Calendar: redo from the cause onwards |
| There is a record, and it is reliable | Dependency: review only those at risk |
| There is a record and a way to compare before and after | Dependency with early cutoff |
| The phases feed each other in a circle | Treat the circle as one piece, with a deadline |

## When five teams rest on the same decision
So far there was one team. In a company, the definition of "customer" serves five initiatives at the same time, and any of them may find a reason to reopen it. One team's return becomes everyone else's surprise.

Suppose each initiative has, per month, a chance $p$ of reopening the shared decision, independently of the others. With $n$ initiatives, the chance that the decision stays still for $t$ months is $(1-p)^{nt}$. If $p$ is 5% and a team on its own needs four months of firm ground, it gets them $0.95^4 = 81\%$ of the time. With five initiatives, the chance falls to $0.95^{20} = 36\%$. Nobody became less careful. The decision now has more reasons to move.

There are three answers, and each charges its price.

- **Window.** The shared decision only changes on set dates, for example at the start of each quarter. Findings pile up in between and go in together. Teams gain ground to stand on, and a serious error waits.
- **Version.** The new definition is born beside the old one, with a date for the old one to leave. Nobody stops, and for a while there are two truths to reconcile.
- **Stable slice.** The part of the definition that everyone uses is separated and frozen. The rest is left free. It is the cheapest solution once done and the most expensive to discover.

The window usually wins when the error is a nuisance, and the version when it is serious. Whichever you choose, it belongs to the circle of the portfolio sponsor, and not to one of the teams. This is the subject missing from many iteration plans: they draw the return within one piece of work, and the damage lies between them.

### The team that redoes the work is always the same one
The three answers above look after the decision. What is missing is looking after the people underneath it.

In the public transport of a fictional metropolitan area, five teams use the same definition of a **journey**: what counts as a single trip, with a single payment. In nine months it was reopened four times. Twice by the bus team, once by the app team, once by the social fares team. Every time with a reason. Leocádia, the principal architect, went to look at the weeks.

| Team | Reopenings it asked for | Weeks per reopening | Total |
|---|---|---|---|
| Metro gates | 0 | 3 | 12 |
| Buses | 2 | 1 | 4 |
| App | 1 | 0.5 | 2 |

Social fares asked for one and redid nothing, because its rule lives in someone else's register. The fifth team, reports, redid nothing either. That makes 18 weeks, and the gates team paid two thirds of them without having asked for any. The reason is not slowness: somebody has to go to each station in the small hours.

The fifth reopening arrives in March, with Adriel, from social fares. The lift at a station breaks down, a passenger in a wheelchair goes round by another line, passes the two-hour transfer limit and pays again. There are close to 300 such charges a week. Josefa, who heads the gates team, answers in one line: "No. Enough."

It is the fairest request of the five, and it got the only no. Josefa is not refusing the person who pays twice. She is refusing three more weeks of small hours for the same team, and nobody asked her anything the four times before. Adriel sees a wrong charge, with a victim and an amount, and a colleague saying no.

**What the window solves, and what it leaves hurting.** Leocádia proposes two dates a year, January and July. The changes in between go in together. A joint change costs the gates team 4 weeks, and not 3. For the four past reopenings, that would be 8 weeks instead of 12. But July is 17 weeks away. At R\$ 4.40 a charge, that is 300 × 17 × 4.40, or R\$ 22,440 taken from people who already had a broken lift.

So the agreement separated two things that the word "reopen" was mixing. The **harm** does not wait: the charge is refunded within two days, by a routine that does not touch the gates. The **definition** waits for the window. And a line went in that nobody had asked for: whoever redoes the work is paid from the programme's reserve, and not from their own budget. Josefa got two people on loan in July.

Why not charge whoever reopens? It looks fair, and it teaches people to keep quiet. It is the club that hides the return, which you will meet in "Break it on purpose".

Nancy Staudenmayer, Marcie Tyre and Leslie Perlow studied three technology organisations where the problems were well known and nobody was solving them. Change came only after some event that altered the usual rhythm of work. Such a pause, they say, acts as a trigger, frees resources, coordinates people and shows that the matter is serious [@staudenmayer2002]. It is an argument in favour of the window: a window is a pause you can schedule. We read the abstract. There are three cases, and the pauses there were not always planned. That a date in the calendar has the same effect is our bet.

**The price.** Until July, passengers in wheelchairs advance the money and check whether it came back. That is worse than not being charged, and Adriel insisted that the minutes say so in those words.

::: exercicio Who paid for the returns?
A definition was reopened three times. Team A asked for two and spends 1 week each time. Team B asked for one and spends 2. Team C asked for none and spends 5. Work out each team's share and write what you would say to C before the fourth reopening.
:::
::: solucao
A spent 3 weeks, B spent 6 and C, 15. The total is 24, and C paid 62.5% without having asked for anything. A possible message: "I counted the weeks: of the 24, fifteen were yours, and you asked for none of the three returns. The fourth has a reason. Before setting the date, I want to know from you what can be combined and what help you need. The help comes from the programme."

**Marking, from 0 to 5.** The sum is right (1). Shows the number to C before asking (1). Does not treat C's resistance as ill will (1). Separates what is urgent from what can wait (1). Says where the resources come from (1).
:::

**One step up.** A principal follows not only how many returns there are, but **whom they fall on**. The programme director has another sum to do. She approved the four reopenings, one at a time, and on each sheet the cost was "small". No sheet said that it was the same team. She also gave every team a target for what it delivers, and none for what it causes in the others. Josefa learned to say no because it was the only way of being seen.

## Freezing piece by piece
Between fixing everything and leaving everything open there is a path used in engineering. One of the companies that Unger and Eppinger visited, in the defence sector, practised a **progressive freeze**: it fixed in parts whatever was already well defined and unlikely to change, and let the next work start from there [@unger2009, p. 394].

To choose what to freeze first, cross two questions. How likely is this decision to change? How many pieces rest on it? The table is this lesson's.

| | Few pieces depend on it | Many pieces depend on it |
|---|---|---|
| **Unlikely to change** | Decide and move on | Freeze early and tell everyone |
| **Likely to change** | Leave it open, with no hurry | Test it **before** anything else |

The bottom right corner is where the first pass belongs. At Banco Alameda, it is the activation time: nobody has checked that it exists, and the promised deadline rests on it. The top right corner is the gift you give the other teams. A decision frozen with a date and a name is worth more to them than a beautiful document still under discussion.

## Civil procedure solved this in writing
A judge finds, halfway through a case, that an earlier act is invalid. What falls with it? The Brazilian Code of Civil Procedure (*Código de Processo Civil*) answers in three articles, and they are the best-written rule for going back that we found [@cpc2015].

Article 281 says that, once an act is annulled, those that depend on it lose effect, and that the nullity of one part does not harm the parts that are independent. That is the set at risk. Article 282 obliges the judge to **declare which acts are affected** and what must be done to repeat or correct them, and forbids repeating the act when the flaw did not harm the party. That is the impact list and early cutoff. Article 283 orders the annulment only of what cannot be kept.

| Rule in the law | Rule for the ADM |
|---|---|
| Acts depending on the annulled one fall | Review those who use the corrected decision |
| Independent acts do not fall | Say what is still valid, in writing |
| The judge declares the acts affected | Whoever reopens signs the impact list |
| No harm, no repetition | If the change does not alter what others use, stop |
| Whatever can be kept is kept | Redo the piece, and not the whole phase |

The comparison is this lesson's, and it has a limit: in a court case there are a judge, deadlines and parties with a right of defence. Yet it shows that the problem is not "an IT problem". Every activity that builds on top of decisions has had to invent a rule for when one of them falls. The law learned the most important one: **whoever declares the return must declare its reach**.

## Five dials for designing a process with returns
"More iterative" is not an instruction. Unger and Eppinger propose measuring a process on five scales [@unger2009, p. 389-391]. Three concern the iterations: **breadth**, how many phases each one crosses; the **number** of iterations between phases; and the **degree of planning**, from unexpected to scheduled in the calendar. Two concern the reviews: **rigidity**, whether you can pass with something pending, and **frequency**.

They applied the scales to ten companies, from turbines to software. No two had the same signature. Software companies tended towards broad iterations and flexible reviews, and manufacturers the reverse, with exceptions on both sides. What best separated the groups was something else: **the effort it takes to integrate and test** [@unger2009, p. 397-399]. Those who can put a prototype together in a day iterate. Those who must cast a metal part do not. These are ten chosen cases, with no measure of success, and the authors say that they are not trying to prove a cause [@unger2009, p. 392].

| Dial | 9-week plan | Small cycle first |
|---|---|---|
| Breadth | Returns inside each phase | From A to E |
| Number between phases | Zero | One planned, plus one in reserve |
| Planning | Unexpected | Date set |
| Rigidity of the review | Passes only when complete | Passes with written pending items |
| Frequency | At the end of each phase | At the end of each cycle |

The lesson for the ADM comes from ease of testing. Asking for iterations from a team that cannot put a real application through the design is asking for meetings. Before raising the number of cycles, make the test cheaper: a copy of the core system with fictional data, a branch willing to simulate, a spreadsheet standing in for the service that does not exist yet.

There is also the mismatch they noticed: companies with long cycles, which most need market signals along the way, are the ones that gather them least, because the prototype is expensive [@unger2009, p. 400]. That is the position of much enterprise architecture.

## A Brazilian contract that is born with an end date
Limiting a cycle looks like a matter of discipline. It can also be a clause. Brazil's Complementary Law 182 of 2021, on start-ups, created the Public Contract for an Innovative Solution, in which the government contracts a trial before contracting the supply [@lc182, art. 14 and 15]. Read the rules as a design for iteration:

- The contract lasts up to 12 months and can be extended only once, for up to 12 more.
- It must state the **goals** that validate the solution and the **method of measuring**, before it starts.
- There is a ceiling on payment, of R\$1.6 million per contract in the text of the law. Check for updates before using the figure.
- Work carried out is paid for even if the result does not come, because of technological risk.
- If the solution is shown not to be viable, the contract may end early.
- Only then comes the supply contract, another document, with another limit.

Each item answers a disease of iteration. The single extension prevents the eternal pilot. The goal with its method prevents choosing the yardstick afterwards. Paying for a trial that failed allows someone to say that it failed. And separating trial from supply stops the prototype from becoming production without a decision. An internal agreement between a business area and architecture can copy all six. This is a reading for a lesson, and not legal advice: to contract, consult whoever is responsible for public procurement.

## Deciding in a hurry creates a duty to return
The Brazilian decree on regulatory impact analysis deals with another common case: deciding without time to study. A rule issued urgently may skip the prior analysis. In exchange, it must go through an evaluation of results within **three years** [@decreto10411, art. 12]. Whoever skips the study signs up for the return at the same moment.

Compare that with common practice in architecture: the urgent exception is approved "provisionally", with no date, and has birthdays. The corporate version of the decree fits in one line of the minutes: *decided without checking such an assumption; return set for such a day; responsible, so-and-so*. Three years is a legal timescale. For an assumption about a piece of data, three weeks are usually enough.

## In series or in parallel
A return in series improves one idea. Working in parallel compares several. The choice has been tested in two ways.

Steven Dow and colleagues randomly assigned 33 people creating advertisements for a magazine. Everyone made five drafts with critique and one final advertisement, in the same total time. One group received the critique after each draft. The other made three drafts, listened, made two more, listened and finished. The second group's advertisements got more clicks and better scores, and were more varied. In the first group, 8 of 17 people described the critique as negative; in the second, none did. In a second task, building a protector for eggs, the two ways tied [@dow2009par, p. 3-7].

Alceu Salles Camargo Júnior compared the two strategies with mathematical models, in a doctorate at the University of São Paulo. Working in parallel pays more when there is great uncertainty or complexity. It also pays more under low uncertainty, if development is expensive and the window for selling is short [@camargo2003, p. xxi].

::: experimento One afternoon to decide between series and parallel
Choose a decision with two or more defensible outcomes, such as where to validate income. Ask three people for a one-page design each, with no talking between them, in 40 minutes. Put the three side by side and hold a single critique, by comparison. If the three are almost the same, go on in series with one of them. If they are very different, the team has found a question that nobody had asked. The script is this lesson's and is inspired by Dow's study.
:::

Working in parallel has a human effect that the sum does not show. When there are three designs on the table, criticising one of them is not criticising a person. When there is only one, the second pass starts with someone on the defensive.

# quebre
## Brazil's Open Banking changed its dates midway, in public
Almost no company publishes the history of its returns. The Central Bank of Brazil does. The consolidated text of the rule on Open Banking, now called Open Finance, keeps each abandoned wording beside the one that replaced it. It is a rare laboratory: you can read a phased plan, with thousands of pieces belonging to other companies hanging from it, being remade.

The rule was born in May 2020, with four deliveries set between November 2020 and October 2021. In November 2020, three of the four dates changed [@resconj1, art. 55]. In June 2021, the schedule left the joint resolution and moved to a rule of the Central Bank's own, which split what remained into eight deliveries, up to September 2022 [@resbcb109, art. 2]. Three weeks later, one date changed. In August, another did [@resbcb109, art. 2].

```svg alt="Timeline of five deliveries of Brazilian Open Banking. Each has at least one abandoned date and a later final date" legenda="Each row is one delivery. Empty circle: a date that stood in the rule and was replaced. Square: the date that remained. Source: texts of the Central Bank of Brazil."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M158 34V252" stroke="#2b3a4d" stroke-width="2"/><text x="157.62" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">2021</text><path d="M311 34V252" stroke="#2b3a4d" stroke-width="2"/><text x="310.91999999999996" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">2022</text><text x="120" y="61" font-size="15" text-anchor="end" fill="#e6edf3">products</text><path d="M144 56H171" stroke="#facc15" stroke-width="3"/><circle cx="144" cy="56" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="163" y="48" width="16" height="16" fill="#34d399"/><text x="120" y="105" font-size="15" text-anchor="end" fill="#e6edf3">customers</text><path d="M221 100H252" stroke="#facc15" stroke-width="3"/><circle cx="221" cy="100" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><circle cx="240" cy="100" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="244" y="92" width="16" height="16" fill="#34d399"/><text x="120" y="149" font-size="15" text-anchor="end" fill="#e6edf3">Pix initiation</text><path d="M259 144H284" stroke="#facc15" stroke-width="3"/><circle cx="259" cy="144" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="276" y="136" width="16" height="16" fill="#34d399"/><text x="120" y="193" font-size="15" text-anchor="end" fill="#e6edf3">more products</text><path d="M282 188H304" stroke="#facc15" stroke-width="3"/><circle cx="282" cy="188" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="296" y="180" width="16" height="16" fill="#34d399"/><text x="120" y="237" font-size="15" text-anchor="end" fill="#e6edf3">transactions</text><path d="M282 232H374" stroke="#facc15" stroke-width="3"/><circle cx="282" cy="232" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><circle cx="304" cy="232" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="366" y="224" width="16" height="16" fill="#34d399"/><circle cx="24" cy="276" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="40" y="281" font-size="15" text-anchor="start" fill="#a9b7c6">abandoned date</text><rect x="216" y="268" width="16" height="16" fill="#34d399"/><text x="240" y="281" font-size="15" text-anchor="start" fill="#a9b7c6">final date</text></svg>
```

| Delivery | First date | Final date | Changes | Days of difference |
|---|---|---|---|---|
| Data on channels and products | 30/11/2020 | 01/02/2021 | 1 | 63 |
| Customer data | 31/05/2021 | 13/08/2021 | 2 | 74 |
| Starting a payment through Pix | 30/08/2021 | 29/10/2021 | 1 | 60 |
| Data on other products | 25/10/2021 | 15/12/2021 | 1 | 51 |
| Transactions on those products | 25/10/2021 | 31/05/2022 | 2 | 218 |

The counts are ours, made on the texts of the rules. Pix is Brazil's instant payment system. The quick reading would be "it was late". A more useful one notices three movements.

**The large delivery was split.** In 2020, all the services came together in August 2021. In June 2021, they became Pix first, then transfers, credit proposals, payment slips and account debits, months apart. That is less breadth per cycle, and more cycles.

**Authority over the date moved down.** Changing the joint resolution required agreement between the National Monetary Council and the Central Bank. With the schedule in its own rule, the Central Bank changed dates in July and August alone. Frequent returns ask for the decision to return to sit close to whoever sees the problem.

**The date moved, and the object did not.** What each phase delivers stayed recognisable from beginning to end. Those who were building knew what to build.

What the texts do **not** say is the reason for each change, nor the cost to the institutions that had prepared for the old date. Nor do we know whether the version without changes would have been better. The case shows one way of planning a return in public. It does not show that it was the ideal one.

## The club where everyone hides the return
Why does a team that finds an error in phase D not say so? Ford and Sterman gathered accounts from companies in electronics, defence and cars. In one of them, the weekly meeting of team leaders had a nickname: **the liars' club**. Each one knew that their part was late, knew that the others were late too, and waited for someone else to confess first. The schedule would slip, and everyone would gain time without blame [@ford2003b, p. 213].

Nobody there was dishonest for pleasure. The authors list what is gained by hiding: apparent progress continues, management does not step in, the next phase does not complain, and perhaps another delay will cover yours [@ford2003b, p. 213]. For the person, silence is rational. For the whole, it is a disaster. In the model they built for one of the projects, hiding all the rework in the early phases pushes the end 15 weeks beyond what showing everything would, and takes the effort from 134% to 200% of the scope [@ford2003b, p. 214]. These are simulation figures, calibrated on one real project, and not a measurement of many.

They add a detail that everyone in charge should hear. Those who grew up in that club and became managers do not always close it. Some squeeze the deadline further, which strengthens the reason to hide [@ford2003b, p. 216].

| Sign of the club | Change that weakens it |
|---|---|
| Returns only appear near delivery | Every meeting begins with "what have we reopened since the last one?" |
| Whoever reopens gets the delay against their name | The delay goes to the cause, and not to whoever spoke up |
| The plan has no line for a return | A reserve of weeks with an owner, visible from day one |
| Speaking up costs a long form | One line will do, on the same day |

The last row has a source: an engineer told the authors that the team put off speaking up to escape the paperwork of the change process [@ford2003b, p. 213]. Heavy control over returns produces fewer **recorded** returns.

## Overlapping phases saves time and charges in hidden errors
A common response to a deadline is to start phase D before C is finished. In Ford and Sterman's model, raising the overlap by 50% cuts the duration by 22%. Another 50% cuts only 6% more. The errors that reach the customer rise from 5% to 6.7% of the scope, because more work rests on provisional information and there is less time to check [@ford2003a, p. 183-184]. The author of a master's dissertation at the Federal University of Minas Gerais, Daniel Drumond, reached a related conclusion through another model: passing information on too early, under uncertainty, can **lengthen** the project, and there is a best moment to pass it [@silva2010].

Overlap pays when the part released is stable. The right question for the phase C team is "which piece of this would you bet will not change?", and not "can we get started already?".

## The scheduled return lost to the watched one, in a trial with patients
Surgeons who operate on a severe infection in the abdomen know that they may need to operate again. For years there were two schools. One scheduled the second operation for a few days later, whatever the person's condition. The other watched, and reopened only if there was deterioration or no improvement. It is the choice between scheduling and watching, with the most serious stakes on the table.

A trial in seven hospitals in the Netherlands assigned the approach at random. Among the people followed for a year, 29% died in the watching group and 36% in the scheduled one. Among the survivors, 40% and 44% had a serious complication. Those differences are compatible with chance, and the study itself concludes that the outcomes were comparable [@opmeer2010]. What changed was the price. There were 113 reoperations in the watching group and 233 in the other, and the mean cost was 65,768 euros against 83,450, with a difference of between 5 and 29 thousand in the 95% interval [@opmeer2010]. The main article on the trial is from 2007 [@vanruler2007].

Two cautions before carrying it over. Reoperating wounds, and rereading a design does not. And the watching there was intensive care: trained people, defined signals, day and night. The result does not say "do not plan returns". It says that **going back by the calendar, when there is genuine watching, can cost more without protecting more**.

For architecture, the question that remains is uncomfortable. Does your team have genuine watching? If nobody looks at the assumption every week, the scheduled return is still the prudent choice. If somebody does, quarterly meetings of general reopening may be the operation that nobody needed.

## Public works: the design discovers the ground with the machines in the street
Brazil has a photograph of what happens when the surprise comes late and the plan has no room for a return. In 2018, the Federal Court of Accounts, the national audit body, surveyed 38,412 public works with federal money. Stopped or unfinished were 14,403 of them, or 37.5% [@tcu2019]. The court named three main causes, and the first is contracting on a **deficient basic design** (*projeto básico*). In the data of the federal growth programme, the "technical" reason accounted for 47% of the stoppages [@tcu2019].

The basic design is the phase that should discover the soil, the river and the pipe. When it is done in a hurry, the discovery happens with the site already set up. And then comes the worst of both worlds: the contract was written for a single pass, so going back requires an amendment, a dispute and sometimes desertion. "Abandoned by the company" is the second reason on the list, with 23%.

Public works are not systems, and these figures do not measure enterprise architecture. The parallel lies in the sequence: unchecked assumption, rigid contract, a return with no owner. The remedy is similar too. Spend earlier, on a hard slice, so that the surprise appears while it still fits the budget.

## Iterating by decree produces reports about iteration
The federal government of the United States ran the experiment at scale. Since 2012, the rule of the central budget office has asked software projects to deliver something useful at least every six months, and a 2014 law began to require that the person in charge of technology in each agency certify it [@gao18148, p. 7-8].

The audit office went to look. For 2017, 62% of the 166 large investments were certified. The total hides the variation: 10 of 10 in one department, 10 of 33 in Defence. Only 4 of the 24 agencies had a clear rule on what to certify [@gao18148, p. 14-15 and summary]. In an earlier audit, checking projects in 7 departments, about half reported delivery every six months, and the numbers given to the auditors differed from those published on the dashboard [@gao16469].

Asked what got in the way, 14 of the 24 agencies spoke of a lack of people or preparation, 9 of late or insufficient money, 6 of slow governance, and 6 said that the nature of the project made the pace unworkable [@gao18148, p. 20]. That last point is not merely an excuse: a system that controls air traffic does not release a piece every semester.

The lesson for those who govern architecture is old and hard. **Demanding returns without giving people, money and quick decisions changes the form.** And measuring the frequency of deliveries, without asking what each one taught, rewards those who slice up what they already knew how to do.

## Change travels where the drawing does not show
The impact list depends on knowing who uses what. How far can you trust it? Monica Giffin, in a master's dissertation at MIT, analysed the change requests of a large technical system, dominated by software, developed over almost a decade: 41,551 requests, in 46 areas [@giffin2007, p. 30].

Four findings are useful to phase E:

- **Change almost always stays at home.** The chance of spreading from one area to another rarely went above 5%, and it passed 10% in little more than 2% of the possible pairs [@giffin2007, p. 44].
- **When it runs, it runs far.** The largest chain linked 2,579 requests. Most of the chains analysed had from 15 to 60 [@giffin2007, p. 45-46].
- **It appears where it was not expected.** There was spread between areas with no documented link, and these cases grew as the programme advanced and the slack in the design ran out [@giffin2007, p. 44-45].
- **The best-known links gave less trouble.** Areas documented as highly connected had less spread than predicted. The author supposes that care arrived first [@giffin2007, p. 45].

The third finding limits the theorem in "Line by line": the calculated list is the floor. The fourth brings the good news: writing a link down seems to change the behaviour of those who work on it. It is the author's hypothesis, in a single system, whose identity was protected.

She also classified the areas. Some **absorb** change, receiving more than they pass on. Others **multiply** it. The same count is worth making with the decisions in your design. The piece that multiplies most deserves the earliest trial pass.

## What is known about iterating in enterprise architecture
Matheus Hauder and colleagues asked 105 architecture practitioners which agile principles they used. An iterative approach was claimed by 79%, and an incremental one by 87%. The same survey has numbers that do not match these. Only 42% prefer delivering on time to delivering complete. Only 38% truly care whether anyone uses what they produce. And 38% suffer from results that age before they are ready [@hauder2014, p. 43-45].

Those who truly iterate deliver incomplete work on purpose and check its use. The distance between 79% and 42% suggests that, for some respondents, "iterative" describes the calendar. That reading is ours, because the survey only allowed people to confirm or deny each principle, as the authors acknowledge [@hauder2014, p. 45]. The sample was by invitation, with 58% of people in Europe and a quarter in IT consultancies, and nothing in it links iteration to results.

Hakunavanhu Ndoro, in a master's dissertation at the University of Cape Town, went after the how, with six interviews and eleven documents in two global financial technology companies. People link work in short cycles to less ambiguity. The same people name architecture, at times, as the bottleneck of the cycles, and the relation between the company's roadmap and the work items remained obscure [@ndoro2023, p. 104-106]. These are the perceptions of six people. We did not find, in this search, a study that compares architecture initiatives with and without planned returns.

## When the sequence wins
A master's dissertation at MIT, by Eduardo Málaga Chocano, simulated small software projects in both modes. The iterative one finished earlier when understanding grew quickly, because it cut idle time. The sequential one had **more stable** time and quality: changing the team's experience or productivity moved the result less. The author concludes that, with uncertain initial conditions and little slack in date and quality, the sequence may be the lower-risk option [@malaga2004, p. 68-69].

The conclusion goes against what is usually taught, which is to iterate precisely when there is uncertainty. The two ideas speak of different uncertainties. Iterating helps when you do not know **what** to build. It is expensive when you do not know whether **the team** can learn at the pace that the cycle demands. A new team, with a legal deadline and a known problem, may need a well-checked sequence. It is a simulation with no data from real projects to calibrate it, as the author warns [@malaga2004, p. 68-69], so treat it as a hypothesis.

## Who pays for other people's returns
**Those who install.** A dissertation at Unisinos, a university in southern Brazil, listened to managers and consultants in small and medium Brazilian companies that install management systems. The causes cited are spread over both sides: a sales area with too much power, specifications cut off from what the customer needs, a poorly trained team, customer managers who resist, internal conflict [@souza2019]. We read the abstract. Notice that hardly any of these causes is in the hands of the person who redoes the installation on a Saturday.

**Those who supply at a fixed price.** A return that the contracting party calls learning may be a loss for the contractor. If the plan expects returns, the contract must say who pays for the second.

**Those who serve customers.** Each new cycle in the bank changes the screen at the branch. The fourth change in a year uses up the patience of whoever is facing the queue. The cost of relearning does not appear in any of our sums.

There are also bad uses of the word. "Let's iterate" can mean "we have not decided, and you will find out by building". It can postpone the conversation about security for ever. It can turn customers into test subjects without telling them. An honest test: does the cycle have a written assumption, an end date and someone who loses something if it fails? If it lacks all three, it is indecision with a good name.

**When not to plan returns.** When the design is a known repetition. When the decision can be undone in an afternoon. When the error cannot be undone, such as deleting customer data or switching off a mandatory control: there you check first, and you do not learn from the mistake.

# agora
## A plan of returns on one page
The template is filled in for Banco Alameda, with fictional figures. Copy it, change the data and take it to the sponsor **before** the first design.

| Field | Filled in |
|---|---|
| Slice for the first pass | Individual account, through the app, customers who already have a card |
| Why this slice is hard | It goes through the core system and the exceptions queue |
| Assumptions it tests | 1. The core system sends the activation time. 2. The afternoon team covers the exceptions |
| How much it reveals, by our guess | 70% of the possible rework |
| Cost and end | 6 and a half weeks, until 14 August |
| Reserve for returns | 4 weeks, held by the process owner, visible in the schedule |
| Who can order a return to B, C or D | The team, with notice on the same day |
| Who can order a return to A | The director of operations |
| What does not go back | The identity verification rule |
| How we confirm the measure | A second sample of 400 applications |

Here is where each field comes from. The hard slice and the share revealed come from the pilot sum. The visible reserve weakens the liars' club. The two lines on authority follow the circles in "The idea". The confirmation avoids the measure that passes by luck. **When not to use it:** if it fits in one team and one week, talk and do it.

## Four weeks, day by day
A first end-to-end pass frightens those who have never done one. The calendar below is an example for a small slice. Adjust the days and keep the order of the questions.

| When | What the team does | What must exist at the end |
|---|---|---|
| Week 1, start | Writes the promise and the five assumptions that bring down most pieces | One page, with an owner for each assumption |
| Week 1, end | Follows three real applications with the people who do the work | Today's flow, with hours of waiting |
| Week 2 | Designs data and systems for the slice only and notes who uses what | The record of dependencies, with up to 15 lines |
| Week 3, start | Tests the most dangerous assumption with the real system, or a copy | A yes or a no, with the proof |
| Week 3, end | Corrects, and writes the reopening minutes if something fell | The list of what is still valid |
| Week 4, start | Has someone from outside walk through the design with a hard case | The list of where they got stuck |
| Week 4, end | Decides with the sponsor: widen, go back or stop | A signed decision and the next date |

The test of the most dangerous assumption is in week 3, and not in week 4, for a plain reason: there must be time left for the return it provokes. A team that sets the test for the last week has planned a surprise, and not a cycle.

## The conversation that prevents "you got it wrong"
The case of the iron plant showed the price of a board that does not know it is on unknown ground. The conversation below is fictional and happens **before** the first design.

- **Director:** How long will it take?
- **Architect:** Nine weeks if everything we assume is right. I would not bet on that. There are two assumptions nobody has checked.
- **Director:** So how long?
- **Architect:** Six and a half weeks for a hard slice, and then I will tell you how much is left. If the assumptions fall, you will know in August, and not in November.
- **Director:** And if they fall, you got it wrong?
- **Architect:** If they fall, the slice did its job. The mistake would be not to have tested. I promise one thing: every time something falls, you will hear on the same day what fell, what is affected and what still stands.
- **Director:** And what do I do?
- **Architect:** Two things. Do not ask who got it wrong in the first 24 hours. And decide quickly when the return is to the promise, because only you can change that one.

Notice what the architect did not say: that iterating is modern, that the method demands it, that it will work. She gave a time for the slice, a way of giving notice and a request.

## The reopening minutes
These are the smallest minutes that satisfy the rules of Brazil's Code of Civil Procedure, translated. Five lines, written on the day.

| Line | Example |
|---|---|
| What fell | "Data, version 1: assumed that the core system sends the activation time" |
| How we know | "Test on 12 July, with a real application" |
| What is affected | "Integration and packages. Review by 26 July. Responsible: Iara" |
| What is still valid | "Promise, flow, screens and network" |
| What we ask the neighbours | "Does anyone use the activation time for anything else?" |

The fourth line is the one most often missing from real minutes and the one that calms people most. Without it, each team imagines the worst and stops.

## Three questions for Monday's meeting
1. What have we reopened since the last meeting, and who is reviewing what depended on it?
2. Which assumption, if it falls, brings down most pieces? When will it be tested?
3. How much of the reserve has been used? If nothing has been used halfway through, either we were very lucky or someone is keeping quiet.

## Exercises
::: exercicio 1. Which of the three words?
Classify as iteration, increment or rework. (a) The team redoes the systems map because the list it used was last year's. (b) After the individual account, it designs the account for minors. (c) On the set day, the team goes through A to E again with what it learned at a branch. (d) Leadership changes the goal, and the team calls it "pass 2".
:::
::: solucao
(a) **Rework.** Something taken as finished rested on wrong information. (b) **Increment**, with a question pending: can the finished part bear the new one? A minor's account requires a legal guardian, and that may turn the increment into a return. (c) A planned **iteration**. (d) None of the three. It is a new promise, and it needs someone to sign it. Calling it pass 2 hides leadership's decision.
:::

::: exercicio 2. Impact list
Five pieces: 1 promise, 2 process (uses 1), 3 data (uses 2), 4 credit rule (uses 1 and 3), 5 packages (uses 2 and 4). Piece 3 changes. (a) Who is at risk? (b) The team redoes 4 and it comes out the same. And 5? (c) What would the calendar rule tell the team to redo?
:::
::: solucao
(a) 4, which uses 3, and 5, which uses 4. (b) Piece 5 uses 2 and 4. Piece 2 is not at risk, and 4 came out the same. By part (c) of the theorem, 5 is excused. (c) Everything from 3 onwards: 3, 4 and 5. Here the two rules coincide in reach, and the whole gain comes from the comparison.
:::

::: exercicio 3. Is the pilot worth it?
The plan costs 20 weeks. The team estimates a 60% chance of a surprise that would cost 15 weeks. The pilot costs 5 and would reveal 80% of it. Is it worth it? What is the highest price for the pilot?
:::
::: solucao
The expected gain is $0.6 \times 0.8 \times 15 = 7.2$ weeks. The pilot costs 5. It is worth it, with an expected balance of 2.2 weeks. The highest price is 7.2.

A mature answer looks at the spread. In 40% of cases there is no surprise, and the pilot cost 5 weeks for nothing. The sponsor needs to hear this first, or they will read the good outcome as waste. And the 60% chance is a guess: if it were 40%, the gain would fall to 4.8, below the cost.
:::

::: exercicio 4. The meeting that holds the return
A desk works at 80% of capacity, and each request needs 3 hours of it. By the formula in this lesson, how long does a request wait? And if the load falls to 60%? What changes if, in addition, the desk only decides in Thursday's meeting?
:::
::: solucao
At 80%: $0.8/0.2 \times 3 = 12$ hours. At 60%: $0.6/0.4 \times 3 = 4.5$ hours.

The weekly meeting adds another wait, which the formula does not include. A request arriving on any given day waits, on average, half a week. Reducing the load and keeping the meeting cuts the wrong queue. This is the case in which deciding on the spot, with a written criterion, gains more than hiring.
:::

::: exercicio 5. The measure that passed
A team measured at the end of four cycles: 84, 88, 86 and 91, in samples of 100, with a target of 90%. It announced the end. Write the question you would ask and the decision you would recommend.
:::
::: solucao
Question: "if the true rate had stood still at 87%, what is the chance that one of the four samples would give 90 or more?". It is much higher than for a single one. The four measures add up to 349 in 400, or 87.25%, and show no clear rise.

Recommendation: do not reopen the design, and do not close. Measure 400 applications of the current version. If it gives 90% or more, close. If it gives about 87%, cycle 4 improved nothing, and the cause is still to be found. The serious error would be to add up the four measures as if they were of the same version: if each cycle changed something, they measure different things. The sum serves only to show that the hypothesis "nothing changed" survives.
:::

## A qualifying question: the return nobody wants to sign
The fictional Banco Alameda is in phase E of its account opening. The data below are invented and contradict each other.

- The technology team has found that income verification depends on a service that will be switched off in 14 months. The person who chose that service, in phase C, is the one who now coordinates phase E.
- The data team says that changing the service affects **three** pieces. The integration team, which was not consulted, says it has seen "about ten".
- The pilot, run with customers who already had a card, passed with 92 in 100. Those customers do not use income verification.
- Of the 9 weeks planned, 11 have been spent. The reserve was 2. The director promised the board a date, five weeks from now.
- The supplier proposes delivering as it is and "changing the service in the next iteration".

**Question.** Do you go back? How far, with what impact list, and what do you tell the board? Compare your choice with the supplier's proposal.

::: solucao Commentary and criteria
There is no single answer. One defensible response:

**First, three days for the list.** Three pieces or ten is the difference between two ways out, and nobody has measured it. Bring data and integration together, open the links one by one, and use the longer list for as long as there is doubt.

**Then a short return to C, with cutoff.** Replace the service with an **interface** that hides which supplier answers, and keep the old service behind it. If the pieces that use income go on receiving the same data, early cutoff excuses the rest from review. Changing the supplier becomes 14 months of work, with an owner and a date, and not five weeks.

**Reread the pilot.** The 92 in 100 says nothing about income, because those customers do not go through it. The slice was gentle. A small test is needed with customers who do.

**To the board:** the date holds for customers with a card; the others come in on another date; the cause is an assumption from phase C that was not checked; and the review of the dependent pieces already has someone responsible.

**The supplier's proposal** wins if "next iteration" comes with a contract, a price, a date and a penalty. Without them, it is an increment with no return: the bank launches on a condemned service and loses its strength to negotiate. **Going back to A** wins if the list of ten is confirmed and the one-day promise does not fit without that service.

| Criterion | Insufficient | Good | Excellent |
|---|---|---|---|
| Reach of the return | Accepts one of the numbers | Has it checked before deciding | Says how to check, how long it takes and what to do meanwhile |
| Pilot | Uses the 92% as proof | Notices that the sample does not go through income | Designs the missing test and estimates what it reveals |
| People | Looks for blame | Notices the coordinator's conflict | Takes the person out of the position of judging their own choice, without exposing them |
| Board | Asks for more time | Explains the cause and the new date | Separates what holds now, what comes later and what is still unknown |
| Alternative | Ignores the supplier | Refuses with a reason | Says under which clauses they would accept |
:::

## A research project that fits in a semester
**Question.** When an architecture decision is reopened, how much of what will in fact be altered does the team's list, written on the day, get right?

**Method.** Follow 20 to 30 reopenings in two or three organisations. On the day of the reopening, keep the written list. Sixty days later, survey document versions and code for what changed because of it. Work out how many listed pieces changed and how many changed pieces were not on the list.

**Data.** Decision records, version history and a short interview with whoever altered each piece.

**Threats.** Writing the list may change behaviour, as Giffin's study suggests. Changes have more than one cause, and attributing them requires two people judging separately. Organisations that record well are the ones that need the study least.

**What would already be a contribution.** The second proportion, that of what escaped, did not appear measured for enterprise architecture in our search.

# lembrar
## What is firm and what is a bet
| Claim | Strength | Basis |
|---|---|---|
| The text cited as the origin of the waterfall asked for doing it twice | High | The document itself [@royce1970; @larman2003] |
| Plans made by those who carry them out tend to leave out delays | High | Experiments repeated in one article [@buehler1994] and a case study [@ford2003a] |
| Reviewing those who depend is enough, if the links are known | Proved | The theorem in the lesson, with its condition written down |
| The known links are not all of them | Medium | One system, 41 thousand requests [@giffin2007] |
| Hiding rework worsens time and quality | Medium | Accounts and a simulation calibrated on one project [@ford2003b] |
| Fixing late costs far more | Contested | 171 projects without the effect, all disciplined [@menzies2016] |
| Planning returns improves the outcome of an enterprise architecture | Low | Perceptions; no comparison found [@hauder2014; @ndoro2023] |

The last row is the one that holds this lesson up, and it is the weakest in the table. What we have is an argument: the mechanism appears in other fields, and nothing in enterprise architecture seems to switch it off. Anyone who presents this as a proven fact goes beyond what is known.

## Three open discussions
**Is a return part of the work or a failure of planning?** Unger and Eppinger see both and separate them by whether they were avoidable [@unger2009, p. 389]. The difficulty is that nobody knows, at the time, whether the surprise was avoidable. Once it has appeared, it always seems plain to see. Those who judge the return after knowing the outcome tend to call an error what was a discovery.

**Does a cheap draft change the ideal number of cycles?** Artificial intelligence tools generate drawings, models and texts in minutes. A 2025 review, with 33 studies on architecture in agile settings, reports support for generating ideas and creating artefacts, and also reports outputs that are wrong for the context and turn into rework [@kooy2025, p. 1]. By the pilot sum, a cheaper draft lowers $c$. If what limits the cycle is the desk of whoever decides, it does not move faster, and the queue grows. This is our inference, and it can be tested.

**How much to freeze?** One of the companies in Unger's study used a progressive freeze: it fixed the stable parts and left the others open [@unger2009, p. 394]. It is a middle way between the waterfall and the free return. What is missing is how to recognise, early on, what is stable.

::: aberto Three questions and a path for each
**1. Does a declared reserve change what people tell?** Method: draw lots, among similar teams, for which plans carry a line of reserve for returns. Measure in which week each problem was reported and when it was noticed, through a later interview. Threat: the team knows it is being observed. **What would change this lesson:** if the date of the report does not move, the advice on the visible reserve loses its basis.

**2. Does the hard pilot reveal more than the representative one?** Method: in a set of finished initiatives, classify blindly how hard the first slice was and count the surprises that only appeared later. Threat: experienced teams choose hard slices **and** have fewer surprises.

**3. Which returns are double-loop?** Method: code a year of minutes, separating returns to the means from returns to the promise, and ask people which returns to the promise they thought necessary and did not propose. Threat: few will speak. The gap between the two counts is itself the result.
:::

## What to take from here
The ADM does not become a waterfall because of the drawing. It becomes one when the plan has no line for the return, when speaking up is expensive and when nobody writes down what is still valid. All three can be repaired with one page, one reserve and five lines of minutes.

One question is worth carrying, the same as in the rehearsal: **where does the letter go?** Those who can answer it go back seldom, go back early, and go back only as far as they need. The next lesson, [aula:prelim], deals with what comes before any return: who can order one.
