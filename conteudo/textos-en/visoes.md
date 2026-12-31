# ideia
## View, viewpoint and concern are three pieces, and mixing them up is expensive
The first pass used the word view in the sense of the international standard on architecture description. It is worth separating the three pieces it brings into play, because almost every bad meeting about "the version for the board" blends two of them.

A **concern** is an interest someone has in the system: the cost, the safety, the time the bus leaves. A **viewpoint** is a set of conventions for answering certain concerns: which questions go in, which notation is used, how it is read. A **view** is the result of applying the viewpoint to a case. The dissertation by Ademir Costa Júnior, of the Federal University of Sergipe, sums up the concepts of the 2011 edition in this way [@costajunior2020, p. 23]. The 2022 edition, which is paid for and was not read for this lesson, kept the foundation; the summary by James Martin, cited in the first pass, tells what changed.

| Piece | At Linha Azul Buses | How long does it last? |
|---|---|---|
| Concern | "Who can call a halt if it goes wrong at 4 am?" | As long as there are night operations |
| Viewpoint | One page, with time, name and telephone at the top, no acronyms | Serves this change and the next ones |
| View | The night shift's sheet for D-12 | Until D-12 ends or changes |

The usefulness of the separation shows in the second decision. Without a viewpoint, each change starts from a blank page. With one, the team discusses once how to speak to the night shift and afterwards only fills it in.

::: definicao View, in this lesson
A **partial** description of a decision or a system, taken from a common source according to a declared viewpoint, so that a particular person can **decide, act or check** something without needing the rest.
:::

The last part is the lesson's own addition. It changes the test of quality. A view is not good because it is short, handsome or complete. It is good if the reader does what they would have done had they read everything.

## Each audience uses a verb
Ask what the person will do five minutes after reading. The answers fit into three verbs, and each calls for a different cut.

| Verb | Who, in D-12 | Needs to see | Will not forgive |
|---|---|---|---|
| **Decide** | Board | Options, price, what would change their mind | Finding out later about a known risk |
| **Act** | Night shift, drivers | Sequence, limit, whom to call | Having to interpret |
| **Check** | Audit, neighbouring engineers | Criterion, evidence, version | Being unable to retrace the path |

The same person changes verb. The director decides in March and checks in June. That is why "the board's view" is a weak name, and "view for approving the D-12 spending" is a good one. It says when the sheet stops being useful.

## Three ways of adapting, with three different risks
Adapting to an audience combines three operations that are better done one at a time.

**Cutting** is choosing which facts go in. The risk is leaving out what would change the decision.

**Translating** is changing the words and keeping the fact. "Journey event moves to version 2" becomes "other systems need updating before August". The risk is that the fact changes on the way.

**Framing** is choosing the comparison that travels with the fact. "Each bus is off the road for one day" and "five buses out each day, for six weeks" describe the same change in a fleet of 150. The risk is pushing the decision without saying anything false.

Each risk has its own defence. Against a poor cut, a test of sufficiency, which appears in the section on how it runs. Against unfaithful translation, a check with the owner of the fact. Against the frame, showing both.

## Where the idea of several views came from
Software architecture inherited the idea from engineering, which never tried to put up a building from a single drawing. The history of the standard, from Philippe Kruchten's 1995 text to today, and the proof that one view cannot be deduced from another are in [aula:lentes]. What matters here is the reason Kruchten gave in his abstract: to separate the concerns of those who use, develop, operate and manage [@kruchten1995, p. 1]. Views were born because of **people**, not of notations.

Outside technology, other fields arrived at the same place out of need. Medicine created material specifically for people choosing a treatment, different from the medical record. The capital market obliged funds to produce a sheet for investors, separate from the rules of the fund. The Brazilian public service gained a law on the language used with the population. All three experiences were measured or regulated with more care than architecture, and this lesson draws on all three.

## One decision with several views by law: the medicine box
There is a Brazilian example that almost everyone in the country has held in their hand. The registration of a medicine is a single decision, taken by the health regulator, Anvisa, on the basis of a body of evidence. Different documents for different audiences come out of it, and the rule says how.

Resolution RDC 47, of 2009, separates the leaflet **for the patient**, with summarised content and suitable language, from the leaflet **for the health professional**, with technical detail. The difference reaches the lettering: at least 10 points in the first and 8 in the second. There are also versions in Braille and in large type, at 24 points, and the package sold over the counter carries the patient's leaflet, while the one restricted to hospitals carries the professional's [@rdc47, art. 4, 5, 27 and 28]. The text read is the one republished in 2010, and the rule was amended later; anyone working in the field should check the current wording.

Note four design choices that would fit any company. There is a single source, the approved dossier. Each view has its **audience declared in the title**. The form changes with the moment of use: someone reading at home needs larger letters. And the right view travels with the object, without depending on the person looking for it.

What that separation achieved and what it did not appears in the section on what goes wrong. It is one of the few cases in which someone took measurements.

## Neighbours that look like views
- **Summary.** Shortens everything in the same proportion. A view may be longer than the original on one point and ignore another altogether.
- **Dashboard.** Shows what changes every day. A decision view has a date and goes out of date.
- **Frequently asked questions.** Answers what people have already asked. A view answers what the person ought to ask before deciding.
- **One sheet for everybody.** This is a serious alternative, not a mistake. Some artefacts work because each group reads something different in them, as [aula:catalogos] discusses. The choice between the two paths returns in the last part.

The best-known example of this other path comes from enterprise architecture. Jeanne Ross, Peter Weill and David Robertson call a core diagram a **one-page** picture with the main processes, the shared data, the technologies that link everything and the most important customers [@ross2006, p. 50-51]. The value they report is not in informing. The picture gives managers something concrete to debate: at Delta Air Lines, negotiating it helped management and IT staff to reach a common understanding [@ross2006, p. 52]. These are cases told by the researchers themselves, with no companies for comparison.

At Linha Azul Buses, that page would have selling a ticket, running the route and closing the day's accounts; the data on cards, buses and journeys; and the card readers that link them. It does not replace the D-12 sheet, because it carries neither price nor rollback time. It lets Renan ask Sônia: "what is missing here?".

# imagine
## What the roadworks show and what they hide
**Where it works.** The three sheets say different things and none of them lies. The passenger does not need to know about the hill, and the workshop does not need to know where the stop is.

**Where it misleads.** In the story, it is clear who each audience is. In life, the greatest failure is the sheet nobody wrote: the one for the blind person who cannot read a poster, the one for the school that misses home time.

**What it hides.** Someone decided that the passenger did not need to know about the hill. If the brakes fail, she will have reason to ask why nobody told her. Every cut is a decision about what someone else will not know, and it deserves a written line: "this sheet does not cover...".

# preveja
## People who explain believe they were understood
Before measuring whether the view works, the team usually bets that it does. The bet has a known bias.

Boaz Keysar and Anne Henly asked people to say ambiguous sentences while trying to convey a particular meaning to a listener. Afterwards, the speakers estimated whether they had been understood. The estimate was consistently too high. Observers who knew the intention and only listened did not make the same exaggeration [@keysar2002]. The university's report on the study, with 40 pairs, gives the figures: when people thought they had been understood, 46% of the time they had not. And they had been warned that the sentences were ambiguous [@schonwald2002].

Twenty years later, the same group went to the extreme. People spoke in Chinese to listeners who knew no Chinese. The speakers overestimated how well they were understood, even when told so. And the listeners believed they had understood a good deal more than they had [@lau2022].

The second half of the result is the alarming one in a meeting. "Is that clear?" gets a "yes" from someone who has not understood, and the person is not lying. Replace the question with a task: "tell me what you will do on Monday at 4 am if the reader does not switch on".

::: limite Short sentences in a laboratory
The studies use isolated sentences, with no conversation in return. A meeting lets people ask and correct. What to take from here is the direction of the error, not the percentage.
:::

## The format weighs less than the argument about it
Teams spend hours choosing between text, drawing and slides. The research recommends spending fewer.

Neil Ernst and Martin Robillard gave 65 people the documentation of the same system in one of two formats, a running narrative or a structured document, and asked questions about the architecture. They found no significant association between format and quality of answer. What weighed most was whether the person already knew the system from the inside, having seen its source code [@ernst2023, p. 1]. The participants were students at two Canadian universities, working with a diagram editor.

Rodi Jolak and colleagues compared drawing and text in four experiments with 240 students. The drawing prompted more active discussion and helped people remember details. In **understanding**, the overall difference was not significant [@jolak2020, p. 1 and 24]. When the text was rewritten with good organisation and with the reasons for the choices, people remembered more and discussed more than with the original text.

| Question | Answer from the two studies |
|---|---|
| Drawing or text? | Drawing, if the aim is to talk and remember; in understanding, no clear difference |
| Which document structure? | No difference appeared |
| So what does make a difference? | What the person already knows, and the reason written next to the choice |

The third row is the one that changes your Monday. Before choosing the format, find out what the audience has already seen of the system. And write the reason: it helps even when the format is the wrong one.

## "Likely" is a different word in every head
In translation, the most common error lies in words of chance. The engineers write "the rollback is unlikely to fail". The writer was thinking of 5%. The reader may have understood one in four.

Bonnie Wintle and colleagues tested this with 924 people, using the official table that United States intelligence services adopt to turn words into ranges of numbers. Each person said what range of numbers the sentence was meant to convey. With no help, that range overlapped the official one by 32% on average. With the full table one click away, 39%, and fewer than half the people ever clicked. With the number in brackets, **in the middle of the sentence**, the overlap rose to 66% [@wintle2019].

The design lesson is precise: the definition has to be where the eye passes. A glossary at the end of the document is the equivalent of the click nobody makes. Write "unlikely (about 5%)".

And admitting doubt in public costs less than people fear. In five experiments with 5,780 people, one of them on the BBC News website, showing the uncertainty of a number reduced trust in it and in its source only a little. The drop appeared mostly when the uncertainty came in words rather than as a range of numbers [@vanderbles2020]. A team that hides the range "so as not to lose credibility" is paying a high price for a small gain.

## Summarising saves time and may change no choice at all
Another common bet: if the board received a clear page, it would decide better. There is an experiment that tested a version of that idea, with a real rule.

The United States securities regulator allowed funds to deliver a summary prospectus in place of the full one. John Beshears, James Choi, David Laibson and Brigitte Madrian gave one or the other to people who had to put together a portfolio. Those who received the summary finished in 22.5 minutes, against 31.2 for those who received the full text. The choices were the same. And the most expensive mistake persisted: even with a one-month horizon, people chose funds with a high entry charge [@beshears2009, p. 11-14].

You can read this in two ways. The optimist: saving nine minutes without making anything worse is a good result. The severe reader: if people went wrong because they did not understand what an entry charge is, shortening the text does not teach them. **A short view solves a lack of time. It does not solve a lack of concept.** When the audience does not know the idea, the sheet needs one sentence more, not one fewer.

# rodar
## A view is sufficient when what is missing would not change the decision
The first pass distributed facts by audience and counted how many each received. Counting does not say whether the sheet works. The right question is another one: **is there something left out that would make this person choose differently?**

This can be written precisely. Call $\Omega$ the set of possible situations. In each situation $\omega$, the well-informed person would choose $d(\omega)$. The view $V$ shows a part: it turns each situation into what appears on the sheet, $V(\omega)$.

::: definicao Sufficient view
$V$ is sufficient for the decision $d$ when two situations that produce the same sheet always call for the same choice:

$$ V(\omega) = V(\omega') \;\Rightarrow\; d(\omega) = d(\omega') $$
:::

Read the other way round, the criterion becomes a test that fits into a conversation. Try to imagine two worlds in which the sheet would come out **the same** and the right choice would be **different**. If you can, a fact is missing.

D-12 has four facts that could go either way: the cost fits the budget, the risk of an outage is low, the rollback has been rehearsed, the old card is out of circulation. The decision rules below are invented. The board approves if the cost fits **and** if the risk is low or, when it is high, the rollback has been rehearsed. You can try the cuts on paper and keep the smallest ones that work.

Start with the board and write down the worlds its rule tells apart. The old card is not part of that rule, so it can stay off the list.

| Cost | Risk | Rollback | The board's right choice |
|---|---|---|---|
| Fits | Low | Rehearsed | Approve |
| Fits | Low | Not rehearsed | Approve |
| Fits | High | Rehearsed | Approve |
| Fits | High | Not rehearsed | Postpone |
| Does not fit | Either | Either | Postpone |

Suppose a sheet with only the cost. The first four rows reach the table looking the same, with the word "fits", and the fourth calls for another choice. Cost alone does not decide. Add the risk: the third and fourth still look the same. Only the rollback separates them. Repeat the exercise for each audience and this is the result.

| Audience | Invented rule | Smallest sheet that works | What happens with one fact fewer |
|---|---|---|---|
| Board | Approves if the cost fits and if the risk is low or the rollback was rehearsed | Cost, risk and rollback | Without the rollback, approve and postpone share the same sheet |
| Operations | Low risk: normal rota. High risk with a rehearsed rollback: shift with rollback. Otherwise, do not start | Risk and rollback | Without the rollback, shift and do not start share the same sheet |
| Engineering | One format if the old card has gone; two if it is still in use | Card | Without it, there is no way to choose |

Look at the board's line. Its sheet in the first pass had two facts, the cost and the day off the road. By the rule, it also needs to know whether the rollback was rehearsed, a fact that everyone would file under "operations". The challenge in the first pass showed that the risk was missing. The test shows that, even with the risk, one more would be. The border between "a matter for the board" and "a technical matter" does not follow the organisation chart. It follows the decision rule.

```svg alt="Two worlds with the same cost. In one the rollback was rehearsed, in the other it was not. The sheet is the same and the right decision is to approve in one and postpone in the other" legenda="Go down both columns. The situations differ, the sheet comes out the same, and the right choice is different. When that happens, the view is not sufficient. The missing fact is the one that separates the two worlds."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Same sheet, opposite answers</text><rect x="12" y="44" width="182" height="84" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="103" y="66" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">world 1</text><text x="103" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">cost fits</text><text x="103" y="112" font-size="15" text-anchor="middle" fill="#34d399">rollback tried</text><path d="M103 128L103 143" stroke="#94a3b8" stroke-width="2.5"/><path d="M103 152l-6 -11h12z" fill="#94a3b8"/><rect x="38" y="152" width="130" height="56" rx="4" fill="#f3ead2" stroke="#d6c9a0" stroke-width="2"/><text x="103" y="176" font-size="15" text-anchor="middle" fill="#1d2630" font-weight="700">sheet</text><text x="103" y="197" font-size="15" text-anchor="middle" fill="#1d2630">cost fits</text><path d="M103 208L103 225" stroke="#94a3b8" stroke-width="2.5"/><path d="M103 234l-6 -11h12z" fill="#94a3b8"/><rect x="38" y="234" width="130" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="103" y="256" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">approve</text><rect x="206" y="44" width="182" height="84" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">world 2</text><text x="297" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">cost fits</text><text x="297" y="112" font-size="15" text-anchor="middle" fill="#fb8b8b">rollback untried</text><path d="M297 128L297 143" stroke="#94a3b8" stroke-width="2.5"/><path d="M297 152l-6 -11h12z" fill="#94a3b8"/><rect x="232" y="152" width="130" height="56" rx="4" fill="#f3ead2" stroke="#d6c9a0" stroke-width="2"/><text x="297" y="176" font-size="15" text-anchor="middle" fill="#1d2630" font-weight="700">sheet</text><text x="297" y="197" font-size="15" text-anchor="middle" fill="#1d2630">cost fits</text><path d="M297 208L297 225" stroke="#94a3b8" stroke-width="2.5"/><path d="M297 234l-6 -11h12z" fill="#94a3b8"/><rect x="232" y="234" width="130" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="256" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">postpone</text><text x="200" y="186" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">=</text><text x="200" y="259" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">≠</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#e6edf3">With high risk in both, the sheet is missing a line.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M103 130V150"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M297 130V150"/></circle></svg>
```

::: teorema Adding facts never spoils sufficiency, and the union serves everyone
If $V$ is sufficient for $d$ and $W$ shows everything that $V$ shows, then $W$ is sufficient for $d$. As a consequence, if $V_1, \dots, V_n$ are sufficient for the decisions $d_1, \dots, d_n$, the sheet that shows everything in all of them is sufficient for each one.
:::

::: demonstracao
Suppose $W(\omega) = W(\omega')$. Since $W$ shows everything that $V$ shows, what appears in $V$ can be read off $W$, and so $V(\omega) = V(\omega')$. By the sufficiency of $V$, $d(\omega) = d(\omega')$. This proves the first part. The sheet with everything shows what each $V_i$ shows, and the first part applies to each.
:::

The theorem sides with those who defend the single document: in terms of information, it is never worse. The argument against it is a different one. Forty pages at 4 am are sufficient on paper and insufficient in practice, because the person never reaches the fact. **Sufficiency sets the lower limit; attention sets the upper one.** A good view lives between the two.

::: limite What the test does not see
It assumes that you know the audience's decision rule. It is almost never written down, and asking "which answer would make you say no?" is how you find it. It also treats every error as equal. In life, a sheet that fails in a rare and inexpensive situation may be good enough. And the smallest cut is not always unique: if two facts always travel together, either will do, and the choice falls to the one the audience understands better.
:::

## When only three lines fit, which is worth most?
The test of sufficiency answers yes or no. The real sheet has a size, and something will be left out. To choose, give each fact a price: how much you expect to lose if it is bad and the person deciding does not know.

It is a multiplication of two numbers, the chance and the loss. The numbers below are invented guesses for D-12, in thousands of pounds.

| Line on the sheet | Fact | Chance of being bad | Loss if nobody says so | What the line is worth | Loss still left |
|---|---|---|---|---|---|
| 1 | Rollback not rehearsed | 30% | 400 | 120 | 155 |
| 2 | Other systems are late | 40% | 200 | 80 | 75 |
| 3 | Supplier ends support | 90% | 50 | 45 | 30 |
| 4 | Strike in the change week | 5% | 600 | 30 | 0 |
| 5 | Device brand changes | 50% | 0 | 0 | 0 |

What the line is worth is the chance times the loss. With no sheet at all, the expected loss is 120 + 80 + 45 + 30 + 0 = 275 thousand. Each line you write takes its share away.

Three lines remove 245 of the 275 thousand. The fourth is worth 30. The fifth, the device brand, is worth nothing for this decision, even if it provides the liveliest conversation of the meeting: if changing the brand does not change the choice, the line is decoration.

The sum reverses a familiar order. The end of support is almost certain, with a 90% chance, and so it tends to open the presentations. It comes third, because the loss is small. The unrehearsed rollback has 30% and comes first. **Sort by the consequence of not knowing, not by how certain the fact is.**

Two caveats. The sum assumes that losses do not mix, and many do: another system running late **and** an unrehearsed rollback may cost more than the two apart. And the strike, with a 5% chance, vanishes from the three-line sheet although it brings the largest single loss. For that kind of fact, keep a fixed space: "the worst that can happen, even if unlikely".

## Whoever chooses what to show can move the decision without lying
So far, the person making the sheet wanted the other to decide well. Now suppose the team very much wants D-12 to be approved. It will not lie. It will only choose which trial to run before the meeting.

Emir Kamenica and Matthew Gentzkow showed in 2011 how far this goes. In the example that opens the article, a prosecutor must present the full result of the investigation he has chosen. The judge knows that he wants a conviction and reasons correctly. She also knows that 30% of the accused are guilty. With a well-designed investigation, 60% are convicted [@kamenica2011, p. 2591].

Take this to the bus company. Say that 40% of plans like this one are safe and that the board approves when the chance of the plan being safe reaches 70%. A perfect trial would separate the good from the bad, and the board would approve 40% of the time. A more "generous" trial, which always passes safe plans and also passes some unsafe ones, wins more approvals. The table gives the best trial for someone who wants a yes, in four situations.

| Safe plans | Chance required | Unsafe ones that pass | Approval with this trial | Approval with a perfect trial |
|---|---|---|---|---|
| 40% | 70% | 29% | 57% | 40% |
| 40% | 90% | 7% | 44% | 40% |
| 60% | 70% | 64% | 86% | 60% |
| 30% | 50% | 43% | 60% | 30% |

Redo the first row with 100 plans. The 40 safe ones pass. For them to be 70% of those approved, the approved plans must number 40 ÷ 0.70, about 57. So there is room for 17 unsafe ones out of the 60, or 29%. The last row is the judge's: 30% becomes 60%.

In the first row, approval rises from 40% to 57%. The board receives a true result, knows how the trial was done and still approves plans it would not approve if it saw everything. There is a ceiling to this manoeuvre, and it fits into a fraction.

::: teorema The ceiling of honest persuasion
If the initial chance of the plan being safe is $p$ and the board requires a chance of at least $t$, with $p < t$, no honest trial takes approval above $p/t$.
:::

```svg alt="Two bars of 100 plans. With a perfect trial, 40 approved, all safe. With a chosen trial, 57 approved, 17 of them unsafe" legenda="Each bar holds 100 plans. Green marks safe plans approved; dashed red marks unsafe plans approved. The yellow line is the ceiling in the theorem: with a 70% requirement, no honest trial goes beyond it."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Out of 100 plans, how many pass?</text><text x="20" y="58" font-size="15" text-anchor="start" fill="#e6edf3">perfect trial</text><rect x="20" y="66" width="360" height="38" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="20" y="66" width="144.0" height="38" rx="6" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="92.0" y="91" font-size="15" text-anchor="middle" fill="#e6edf3">40 safe</text><text x="300" y="91" font-size="15" text-anchor="middle" fill="#a9b7c6">60 refused</text><text x="20" y="142" font-size="15" text-anchor="start" fill="#e6edf3">trial chosen by those who want a yes</text><rect x="20" y="150" width="360" height="38" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="20" y="150" width="144.0" height="38" rx="6" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="92.0" y="175" font-size="15" text-anchor="middle" fill="#e6edf3">40 safe</text><rect x="164.0" y="150" width="61.2" height="38" fill="#fb8b8b" fill-opacity=".45" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 3"/><text x="194.6" y="175" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">17</text><text x="304" y="175" font-size="15" text-anchor="middle" fill="#a9b7c6">43 refused</text><text x="217" y="212" font-size="15" text-anchor="end" fill="#fb8b8b">unsafe, approved</text><path d="M225 141V200" stroke="#facc15" stroke-width="3" stroke-dasharray="4 4"/><text x="234" y="212" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">ceiling</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">No result was falsified.</text></svg>
```

::: demonstracao
Let $A$ be the total probability of approval. The board approves only when faced with results in which the chance of being safe is at least $t$. Putting all those results together, the probability of "approved and safe" is at least $tA$. It cannot exceed the probability of being safe, which is $p$. So $tA \le p$, that is, $A \le p/t$.
:::

For $p = 0.40$ and $t = 0.70$, the ceiling is $0.571$, the value in the table. Notice what the fraction says: the more demanding the person deciding, the smaller the room for manoeuvre. When the board requires 90%, the slack falls to 4 points.

The practical remedy comes out of the model itself. The advantage of the person presenting comes from choosing the trial **in silence**. Agree beforehand, with whoever decides, which test will be run and which result means "no". One question settles half the cases: "could this test have gone wrong? What would you have done?".

::: limite What the model assumes
Everyone reasons perfectly and knows the starting chances. No board is like that. The result stands as a warning for a reason that is short to state: if the manoeuvre works even on people who make no mistakes, it works on people in a hurry.
:::

## Giving a trial to someone who disagrees changes the sum
Fixing the criterion beforehand is one defence. The other is not letting one side alone choose the test. Go back to the first row of the table: out of every hundred plans, 57 are approved, 40 of them safe and 17 not.

Suppose someone who distrusts the plan, from audit or from the garage, can redo the check on part of the approved ones, drawn at random, with a trial that makes no mistakes. If they check half, you would expect between 8 and 9 of the 17 unsafe ones to fall. The chance that a plan which got through everything is safe rises from 70% to $40/(40 + 8.6) \approx 82\%$. If they check them all, the perfect separation remains, and the manoeuvre is over.

The draw has a second effect that the sum does not show. Whoever designs the first trial knows that it may be checked. Passing an unsafe plan stops being a sure gain and becomes a bet with their own name. So the checking does not have to be large. It has to be **drawn at random and done by someone who gains nothing from the yes**.

In a one-off decision, like D-12, there is nothing to draw. The equivalent is to hand half of the trial's agenda to those who are against: "you choose the bus, the time and the failure". If the team resists that invitation, the board has already learnt something.

## How many sheets are worth maintaining?
The single document is sufficient for everyone, and each extra sheet is work. There is a point at which separating pays off, and a rough sum helps to find it.

Call $n_i$ the number of readers in audience $i$ and $L_i$ the lines it needs. The single document has $U$ lines, the union of them all. If reading a line takes $r$ minutes and maintaining an extra sheet costs $m$ minutes per version, separating into $k$ sheets pays off when

$$ r \sum_i n_i \,(U - L_i) \;>\; m\,(k-1) $$

The left-hand side is the time people spend reading what they do not use. The right-hand side is the extra work for whoever maintains it.

| | Readers and lines | One 27-line document | Three sheets | Difference |
|---|---|---|---|---|
| Whole company | 8 on the board (10), 40 on the night shift (8), 12 in engineering (15) | 13.5 h | 4.8 h | 8.7 h saved |
| Small project | 5 of each, same lines | 3.4 h | 1.4 h | 2.0 h saved |

The numbers are invented, with half a minute per line. If maintaining each extra sheet costs three hours per version, two extra ones cost six. Separating is worth it in the first case and not in the second. The number of readers and the frequency of versions decide more than the wish to please.

The sum treats every minute as equal, and they are not. A minute lost at 4.40 am, with seven buses standing still, weighs more than an hour of reading the day before. When one audience acts under pressure, make their sheet even if the sum says no, and let the others share the common document.

## How many copies of the date can you keep up?
The date copied in the first pass went stale in two of three documents. If each copy has a 10% chance of being forgotten in a change, three copies give a $1 - 0.9^3 \approx 27\%$ chance of at least one being wrong. With eight, 57%. The sum assumes independent lapses and serves only to give a sense of scale.

It justifies keeping the fact once. It does not settle the way back. When operations corrects the time on its own sheet, that correction has to reach the source, and there are right and wrong ways of doing so. The laws of that round trip are the subject of [aula:tradutor]. For D-12, a modest rule will do: **nobody corrects the view; you correct the fact, and the view is generated again**.

# linhas
## Each line in the source needs four companions
The list of facts for D-12 had the text and the audiences. To stand up to a real project, each fact asks for four more pieces of information, and each one prevents a type of quarrel.

| Field | Example | Which quarrel it prevents |
|---|---|---|
| Owner | Lia, operations | "Who said that?" |
| Date and version | 12 March, version 3 | "My sheet says something else" |
| Certainty | Measured, estimated or agreed | "You promised" |
| The audience's verb | Board decides; night shift acts | "Why did you send me this?" |

The certainty field is the most often forgotten. "Each bus is off the road for 1 day" may be the average of a trial with three buses or the supplier's promise. On the engineer's sheet, the difference appears in a note. On the board's, it vanishes, and the estimate becomes a commitment. The best-known case of this erasure is the slide about the space shuttle Columbia, told in [aula:mamensageiro]: the sentence that gave the size of the ignorance was there, at the bottom of the page and in small type.

## Four rules that tie the sheets together
Keeping the fact once prevents the wrong date. It does not prevent two sheets, both up to date, from saying incompatible things. The standard calls the relations between parts of the description **correspondences**, and the sentences they have to satisfy correspondence rules. Write few of them, in plain words, and check them before publishing.

| Rule | How to check it in D-12 | What it catches |
|---|---|---|
| Every fact quoted on two sheets has the same number and the same certainty | Look for the fact's label, such as F3, on all three sheets | "40 minutes" without saying it was a single bus |
| Every promise on the board's sheet points to whoever keeps it on another sheet | Does "rollback guaranteed" have a time and a name on the night shift's sheet? | A promise with no owner |
| Every technical limit that changes an action appears on the sheet of whoever acts | Is the limit of four buses on the night shift's sheet? | Data that existed and never arrived |
| Every risk written on any sheet appears in the common list | Compare the common list with the three sheets | The risk only engineering knows about |

A tool can check the first two. The last two need someone who knows the work. How much inconsistency is tolerable while you correct it, and why bringing it to zero can be a mistake, is in [aula:lentes].

Look at the third. It is the one that saves most and appears least in ready-made templates, because it crosses the border between those who know the limit and those who suffer the consequence.

## The viewpoint sheet, filled in
The viewpoint is the part you reuse. One page is enough. This is the one for the bus company's night shift, with fictional data.

| Field | Viewpoint "small-hours shift" |
|---|---|
| Who reads it | Whoever coordinates the garage between 10 pm and 6 am |
| At what moment | Standing up, with noise, perhaps on a phone |
| What they do next | Carry on, stop or go back to the old device |
| Questions we answer | How do I know it went wrong? Until what time can I go back? Who decides with me? |
| What would change the choice | Time, number of buses already changed, rollback rehearsed |
| Conventions | One sheet; time at the top; verbs in the imperative; no system names |
| Where the facts come from | D-12 record, generated the day before |
| What this sheet does not show | Cost and contract. They are on the board's sheet |
| How we test it | Two people from the shift follow the sheet on a parked bus |
| Owner | Lia; reviewed at each change of device |

Three fields deserve a defence. **What would change the choice** is the test of sufficiency in the form of a question. **What this sheet does not show** turns an omission into information: the reader knows that something exists and where it is. **How we test it** separates the person who wrote from the person who judges.

## A good decision sheet resembles material for patients
Medicine faces the board's problem every day: a person with no technical training has to choose, with consequences, between options they have not mastered. For decades it has been testing material made for this, called **patient decision aids**.

The Cochrane review updated in 2024 brought together 209 randomised studies and 107,698 participants. Compared with usual care, the material raised knowledge by 11.9 points on a scale of 100, with an interval of 10.6 to 13.2 and high certainty. It almost doubled the chance of a person perceiving the risks correctly (1.94 times, from 1.61 to 2.34) [@stacey2024].

The very definition of the material works as an outline. At a minimum, it makes the decision explicit, sets out the options with benefits and harms and helps the person see what matters to them [@stacey2024]. Compare that with the page your board received last time. There tends to be a lot about the solution and little about three things:

1. **What is the decision?** "Approve £900 thousand over 18 months to replace the card readers, by 30 March." One sentence, with a deadline.
2. **What are the options, including doing nothing?** Each with its gain, loss and chance, in the same unit.
3. **What is at stake for the person deciding?** "If predictability matters more than cost, option B wins."

::: limite A patient is not a board
The studies are about treatments and tests. People choose for themselves, with time and no audience. The transfer is this lesson's analogy, for one reason: the information problem is similar. Take your own measurement: ask three people, two days later, what the options were.
:::

## At the change of shift, a fixed order helped
The bus company's night shift recalls another moment in medicine: the change of team in a hospital, when the information about each patient changes hands in minutes.

Amy Starmer and colleagues followed nine hospitals before and after a programme that standardised this handover, with a fixed sequence for speech and text, training and observation. Over 10,740 admissions, medical errors fell by 23%, from 24.5 to 18.8 per 100. Working time did not suffer [@starmer2014].

The study compares before and after, with no control hospitals, and the programme had several parts. You cannot credit everything to the sequence. What it supports is modest and useful: the agreed order was part of a package that worked, and it delayed nobody. A shift sheet with the same fields, in the same order, for every decision, saves the person from searching at 4 am.

## Show the same number from both sides
Equivalent sentences can lead to different choices. The most famous experiment asks people to choose between programmes against a disease, described in lives saved or in deaths. Nikolay Rachev and colleagues repeated it with 88,181 people in 47 countries, between March and May 2020. The effect appeared, larger than usual, and varied a good deal from one country to another [@rachev2021]. They recall that earlier replications, with 6,344 people in 36 samples, had given a size of 0.62 on a standardised measure, smaller than in the original study.

The same authors add a caution that guards against exaggeration. The effect was not linked to compliance with health measures, and they suggest that changing the frame of public messages may have limited reach [@rachev2021].

For your sheet, the defence costs one line. Write both sides:

- "95% of old cards stay valid for 90 days; **5%, about 4 thousand people, need to change sooner**."
- "Each bus is off the road for one day; **that is five out each day, for six weeks**."

```svg alt="On the left, one bus and the phrase 1 day off. On the right, six rows of five blocks and the phrase 6 weeks with 5 off each day" legenda="Both panels describe replacing 150 devices, five a day. Each yellow block is a working day with five buses off the road. Someone who gets only one panel imagines a different project."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The same change, two sentences</text><rect x="12" y="44" width="182" height="170" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">per bus</text><g fill="none" stroke="#6aaeff" stroke-width="3"><rect x="66" y="96" width="74" height="42" rx="7"/><path d="M66 116H140"/><circle cx="84" cy="141" r="7" fill="#0f1419"/><circle cx="122" cy="141" r="7" fill="#0f1419"/></g><text x="103" y="178" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">1 day off</text><text x="103" y="200" font-size="15" text-anchor="middle" fill="#a9b7c6">sounds small</text><rect x="206" y="44" width="182" height="170" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="297" y="68" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">for the fleet</text><rect x="224" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="80" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="94" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="108" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="122" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="136" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="224" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="254" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="284" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="314" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><rect x="344" y="150" width="24" height="10" rx="2" fill="#facc15" fill-opacity=".7"/><text x="297" y="184" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">6 weeks</text><text x="297" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">5 off each day</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">Both are true. Show both.</text></svg>
```

Someone who receives only the first half of the sentence may approve calmly and be surprised at the garage.

## Brazilian law already describes how to write for people outside the field
Since 14 November 2025, Brazil has had a National Plain Language Policy. Law 15,263 applies to communication with the population by every branch and level of government. It defines plain language as a set of techniques in which words, structure and layout allow people to find the information, understand it and use it [@lei15263, art. 4].

Article 5 lists eighteen techniques. Several concern wording: short sentences, direct order, one idea per paragraph. Three concern the architecture of the view:

- the most important information appears first;
- acronyms come after the full name, and technical terms are explained in the text itself;
- **the text is tested with its intended audience** to see whether the message can be understood.

The last is rare in a legal rule and almost non-existent in companies. And article 6 recalls an audience that most projects forget: when the communication is addressed to Indigenous communities, there should also be, whenever possible, a version in their language.

The audience affected by difficult text is large. Heloisa Fischer, Claudia Mont'Alvão and Erica Rodrigues, of PUC-Rio, cite the functional literacy indicator for 2018: 29% of people aged 15 to 64 in Brazil could only locate literal information in very simple texts, or not even that, and 12% were at the proficient level [@fischer2020, p. 212]. If D-12 changes the card of everyone who takes the bus, the poster at the stop is the view with the most readers and the one that fewest people review.

The law binds the public administration. A private bus company, whether or not it holds a public concession, should check with its legal department which consumer information and accessibility rules apply to it.

## How many people should read it before printing
The law says to test with the audience. With how many people? There is a sum that helps you to get beyond "none" and not stop at "two hundred".

Suppose a comprehension problem affects a fraction $p$ of readers. The chance of it appearing at least once in a test with $n$ people, chosen without bias, is $1 - (1-p)^n$.

| The problem affects | 3 people | 5 people | 15 people |
|---|---|---|---|
| half the readers | 88% | 97% | almost 100% |
| 3 in every 10 | 66% | 83% | almost 100% |
| 1 in every 10 | 27% | 41% | 79% |

Three readers find the big stumbling blocks. No small test finds what affects one in ten, and that is where people with visual impairments, little schooling or another language tend to be. The way out is not to draw at random: **deliberately invite** two or three people from each group with the most to lose. The table is about "appearing once". It does not measure how many understand, and for that you need a proper sample.

Reading is not testing. Ask for an action: "what would you do with this card on Monday?".

## The sheet has to work without colour, without pictures and without anyone to explain it
A view that depends on a projected slide and on someone talking exists only during the meeting. People who were absent, who use a screen reader or who open it on a phone at 4 am receive something else.

The plain language law asks for language accessible to people with disabilities and refers to the Brazilian disability statute [@lei15263, art. 5]. The rule on medicine leaflets, cited at the beginning, goes into detail and provides for Braille and large type. For a project sheet, four precautions deal with most of it:

- **Colour repeats what the word has already said.** "Late", in red. Never the red alone.
- **Every drawing has a sentence that states the conclusion.** People who cannot see the figure receive the same message, and people who can know what to look for.
- **The table has a header and one piece of information per cell.** That way it is read aloud in the right order.
- **The sheet stands on its own.** Ask someone who was not at the meeting to tell you what it says.

The fourth precaution is the best inexpensive test there is for all the others. It benefits people with disabilities and also whoever was in hospital, whoever joined the company yesterday and the author herself, a year from now.

## A regulator that fixed the order and forbade contradiction
The Brazilian fund market solved two of this lesson's problems by regulation. Resolution 175 of the securities commission, the CVM, requires funds open to the general public to have a **lâmina**, a sheet with the key information, kept up to date [@cvm175, art. 14].

The first problem is comparison. The fund's administrator may change the look of the sheet, and may not change the order of the information or the content of the template. Two sheets from different funds sit side by side, line by line. The second is contradiction. Any promotional material must be consistent with the sheet and presented together with it [@cvm175, art. 19].

Turn this into an internal rule. The board's sheet has a **fixed order**, the same for every decision of the year. And no slide circulates without pointing to it and agreeing with it. The architecture standard calls relations of this kind correspondences: written rules about how parts of the description connect. The capital market gave them the force of regulation, with supervision. Inside a company, the equivalent force is someone being able to send back a slide that contradicts the sheet.

# quebre
## The view that was missing: the pilots of the 737 MAX
The copied date in the first pass is a maintenance error. The next case is more serious, because the view was reduced on purpose, and the justification sounds like this lesson's advice.

The Boeing 737 MAX received a flight control program, MCAS, which could push the aircraft's nose down without a command from the pilot. Two aircraft crashed, in Indonesia in October 2018 and in Ethiopia in March 2019, and 346 people died. The transport committee of the United States House of Representatives investigated and published its final report in September 2020.

In March 2016, the company asked the aviation agency for the removal of references to MCAS from the operating manual and the training material, and obtained it [@house2020, p. 98]. Pilots did not know that the program existed. Over the same period, the company was holding the result of a simulator test: one of its own test pilots had taken more than ten seconds to respond to an uncommanded activation and considered the situation catastrophic. That information reached neither the agency nor the airlines [@house2020, p. 98].

Now the justification. Asked about the removal, the company's then chief executive replied that the intention was to provide the material pilots needed to fly, without teaching them the details of the system, and not to add more information than was useful [@house2020, p. 98]. Remove the context, and it is a good argument for a lean view. The committee showed the other side: internal minutes from 2013 linked the discretion to a fear of more certification, more training and more cost [@house2020, p. 98-99].

```svg alt="Two causes, the old system acting normally and the new one with a faulty reading, lead to the same sign for the pilot; the manual does not mention the new system" legenda="The two boxes at the top are different causes. Both reach the pilot as the same sign. The manual, below, did not say that the second existed. It is the sufficiency test failed in a real case."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Two causes, one sign, a silent manual</text><rect x="12" y="42" width="182" height="58" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="103" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">old system</text><text x="103" y="88" font-size="15" text-anchor="middle" fill="#34d399">normal action</text><rect x="206" y="42" width="182" height="58" rx="8" fill="#3b1f24" stroke="#fb8b8b" stroke-width="2"/><text x="297" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">new system</text><text x="297" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">faulty reading</text><path d="M103 100L150 127" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 136l-6 -11h12z" fill="#94a3b8"/><path d="M297 100L250 127" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 136l-6 -11h12z" fill="#94a3b8"/><rect x="70" y="136" width="260" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="162" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">the nose moves by itself</text><path d="M200 176L200 195" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 204l-6 -11h12z" fill="#94a3b8"/><rect x="46" y="204" width="308" height="64" rx="4" fill="#f3ead2" stroke="#d6c9a0" stroke-width="2"/><text x="200" y="230" font-size="16" text-anchor="middle" fill="#1d2630" font-weight="700">pilot's manual</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#1d2630">no mention of the new system</text><text x="200" y="298" font-size="15" text-anchor="middle" fill="#e6edf3">Same sheet, two cases, two right actions.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 178V202"/></circle></svg>
```

Apply the test of sufficiency. Are there two situations in which the pilot's sheet would come out the same and the right action would be different? Yes: the stabiliser moves because the old system acted, or because the new one acted by mistake. The report on the Indonesian accident, cited by the committee, points out that without knowing about MCAS the crew could confuse the two [@house2020, p. 99]. The sheet was short, clean and **insufficient**.

Three rules follow:

1. **Those who act need to know what can happen without their command.** That is never a technical detail.
2. **"They do not need to know" is a claim to be proved.** Whoever makes it writes down the reason and who loses if it is wrong.
3. **When cutting information also saves money for the person cutting, someone else decides the cut.**

The failure had many causes besides this one, and the committee discusses several. What the reach of the change has to do with risk is in [aula:resolvidorisco].

## Years later, the patient's leaflet is still hard to read
The two-version leaflet got the design right. Measurement tells a more modest story, and it matters to anyone who thinks that creating a view per audience closes the subject.

For a master's degree at the Federal University of Rio Grande do Sul, Juliana Didonet asked older people to read the leaflet of a blood pressure medicine. One group of 47 read the version written under the 1997 rule, and another, of 41, the version under the 2003 rule. The average comprehension score went from 66 to 68 points. In general, people understood. The obstacle came earlier: many said that they did not even read it, because of the small type, the excess of information and the technical terms [@didonet2007].

Danillo Roseno returned to the subject in 2024, in a doctoral thesis at the same university, with the 2009 rule already in force. He applied reading-difficulty formulas to the leaflets of 53 widely sold medicines. The section on how to use the medicine came out among the simplest. The one on the harm it may cause was the hardest on one of the tools. The conclusion is that the text remains out of reach for much of the population [@roseno2024].

Read the detail calmly. The part that says **what to do** is among the clearest. The part that says **what can go wrong** is still difficult. It is the same asymmetry as in a project sheet, where the plan comes in short sentences and the risk in jargon.

::: limite What these studies measure
Only the abstracts were read. The first study predates the splitting of the leaflet in two and compares small groups. The second measures the text with formulas, not people reading. A reading formula does not know whether the short sentence is correct.
:::

## Four illnesses with different cures
| Illness | Symptom | Likely cause | Cure |
|---|---|---|---|
| Orphan view | Nobody knows whether it still holds | A fact with no owner | Date and owner in the footer; delete the expired one |
| Mirror view | Two sheets say the same | Audience defined by job title, not by verb | Merge them |
| Shop-window view | Only good news | The writer gains from the "yes" | Someone else writes the part about risk |
| Warehouse view | Grows at each review | Fear of being accused of omitting | "Does not show" field, with the address of the rest |

The last is curious. The fear of omitting produces sheets nobody reads, which omits everything. The remedy is not courage; it is the field that says where the rest is.

## What people really complain about
Crescencio Lima Neto and colleagues, of the Federal University of Bahia, asked professionals what gets in the way in the architecture documentation they receive. There were 147 participants in the whole survey, 31 of them in Brazil [@limaneto2015, p. 1]. Among the Brazilians, the most cited complaints were unnecessary information, with 40% of the answers, and out-of-date documents, with 30%. "Targets too many groups" appeared with 10% [@limaneto2015, p. 6].

The sample is small, and the answers are open ones grouped by the authors. With 31 people, ten points are three answers. Even so, the order helps to set priorities: removing what is of no use and dating what remains settles more complaints than redesigning.

## The standard exists, and three organisations stopped at the first step
Costa Júnior turned the 2011 edition of the standard into a five-level ladder and assessed three organisations, one public, one private and one of mixed ownership. All three were at level 1, that of organisations without a defined way of describing the architecture [@costajunior2020, p. 57]. One of them already identified environment, system and stakeholders. Other items of the next step were missing.

These are three cases, with answers from the organisations themselves, and the ladder requires every item of a level before moving up. That punishes those who do almost everything well. The mapping in the same dissertation brings a more uncomfortable fact: of the 19 studies that said they used the standard, some spoke of views without saying which they had used [@costajunior2020, p. 36]. Citing the standard and following it are different things.

This lesson's reading is practical. A team that fills in the viewpoint sheet for two audiences is already doing what these organisations were not. The name of the standard in the footer adds little.

## Replacing the hard term may replace the fact
A sheet for people outside the field is usually born from a review with a single instruction: "take out the jargon". Three examples show what is lost when nobody checks afterwards. They are invented, based on common errors.

| In the record | On the sheet | What changed |
|---|---|---|
| "Rollback rehearsed on one vehicle: 40 min" | "The rollback takes 40 minutes" | A trial became a guarantee |
| "Data encrypted in transit" | "Your data are protected" | One stage became the whole journey |
| "No loss observed in 30 days" | "There is no data loss" | An absence of observation became an absence of fact |

The pattern is the same in all three: the simple sentence is **stronger** than the original. The jargon carried a restriction, and the restriction left with it. The reverse, a weaker sentence, also happens and causes less trouble, because nobody holds you to a modest promise.

Checking takes a minute per line. Give the sheet to the owner of the fact, without the record beside it, and ask: "would you sign this sentence?". If the answer is "more or less", ask which word is missing. It is almost always an "up to", an "on one" or a "when".

## Splitting the audience can hide disagreement
Each area with its own sheet brings comfort. It also brings a risk: if an awkward fact is only on engineering's sheet, it enters the room with one person, not with five. Groups tend to talk about what everyone already knows, and a fact known to only one person tends to be mentioned less. The evidence and the figures are in [aula:board].

The defence is inexpensive. Every D-12 sheet has, in the same place, a box that is identical for all, with **three facts nobody may ignore**. One of them is always the main reason against. If engineering thinks that eight weeks are too few for the other systems to change format, this appears on the board's sheet in engineering's words.

## The language model writes nicely and understands the reader less
Generating a sheet per audience from one source looks like a task made for a language model. Two recent studies call for calm, each for its own reason.

Miryala Sathvika, Rudra Dhar and Karthik Vaidhyanathan generated 4,137 architecture views from the source code of 340 open repositories. The views came out valid in form. They got the **level** wrong: they stayed at source-code level when the audience needed the architecture. The best approach still failed on clarity in 22.6% of cases and got the level of detail right in half [@sathvika2026, p. 1].

Yue Guo and colleagues tested plain language summaries of health texts with 150 people. In the impression ratings, the model's summaries looked the same as those written by people. In the comprehension test, those written by people led to significantly better understanding. The automatic metrics did not follow human judgement [@guo2025].

The second result is the new version of "is that clear?". The text pleases, the person thinks they have understood, and the understanding has not come. Use the model for the draft and to look for contradictions between sheets. Keep a person in two places: in choosing what goes in and in testing with those who will use it.

## Who loses when the adaptation works too well
Adapting is also deciding what someone else deserves to know. Three bad effects appear even with good intentions.

**The demoted version.** The operations sheet arrives without the reason for the change, "so as not to confuse". Those who work in the garage notice. And they lose the information that would allow them to warn that the plan does not work in the rain.

**The audience that was not invited.** The list of stakeholders is made by those in the room. In D-12, the missing ones are the blind person who uses the device's sound, the conductor whose job may end, those who pay in cash. How to find who is missing and what rights these people have is the subject of [aula:stake].

**The translation that erases doubt.** Each step removes a "perhaps". In the end, the board sees a certainty that nobody in engineering has.

::: debate One sheet per audience or one sheet for all?
**In favour of several:** each person acts at one moment, with one verb. The right sheet arrives in time. Medicine shows a gain in knowledge with material made for those who choose.

**In favour of one:** everyone sees the same thing, disagreement comes out, there is no contradiction to check, and nobody decides for another person what they will not know. This lesson's theorem says that, in information, it never loses.

**When each side is right:** use one when the group is small, talks together and has one decision to make. Use several when people act at different times and places, or when the common sheet exceeds what someone can read at the moment of acting. In both cases, keep the source open: anyone can read anyone else's sheet. That last rule removes most of the poison from adaptation.
:::

## "Take out the line about the jobs"
Renan is closing the sheets for D-12. In the common list of risks, he wrote: "The new reader makes hand collection of fares unnecessary on 9 out of 10 journeys. The company is studying what to do with 62 conductor jobs." Sônia reads it and sends it back with a note:

"Take the line about the jobs out of every sheet. There is no decision. I'm talking to the union on the 20th."

That afternoon Neide, a conductor for sixteen years, stops Renan in the yard. "I read the night shift's sheet. It says that if the reader fails, we collect by hand. And when it doesn't fail?"

The case is fictional, and so are the numbers.

### Nobody is lying yet
Sônia has a good reason. A loose number becomes a headline in the messaging group, and three alternatives are still standing: transfer, retraining for inspection, closure. Telling people before the union has heard would break an agreement. Neide needs to know whether to renew her lease in June. Lia, from the night shift, is going to ask the conductors to learn the new device, and does not want to find out alongside them that the training had another name. Renan can take a line out of a sheet. He can't take the question out of the yard.

The sufficiency test, seen earlier, gives the technical answer: for the night shift, the line changes no action in the small hours, so it can go. But Neide is not reading as the night shift. She is reading as someone who may or may not lose her job, and for that reader the sheet became insufficient the instant somebody cut it.

### Three sentences for the yard
| What Renan can say | What happens next |
|---|---|
| "There's nothing going on, don't worry." | Relief today. On the 20th, everything he wrote becomes suspect, the time limit for rolling back included |
| "It's 62 jobs." | It is the fact, and it is not the decision. It breaks the agreement with the union and hands Neide a fear with no options |
| "There is a study about the jobs. There is no decision. I can't give details, and the person who will talk to you is Sônia, on the 20th." | It is true, it has a limit and it has a date. The yard has two bad weeks |

Renan said none of them on the spot. He answered: "that's a serious question, and I'll be back here first thing tomorrow". He went upstairs and told Sônia: "I'll take the line out. I won't say there is nothing. Will you clear me for the third sentence?".

Sônia did, and changed one thing in her own plan: she brought the union meeting forward to the 12th.

**The price.** There were eight days of rumour instead of silence, and two drivers spread the word that it was two hundred jobs. Sônia lost days of preparation and went to the table with one alternative fewer worked out. Renan spent trust with her to keep Neide's. The sheet gained a line almost nobody writes: "This sheet does not cover the conductor jobs. Sônia will speak about them on the 12th."

Keeping quiet can be defended too. If the conversation were the next day, or if the law required secrecy until then, "I can't talk about that, and tomorrow you'll know" would be more honest than half an explanation. What the company must announce, to whom and when, in the case of job cuts, is a question for the legal team before it is a matter for a sheet.

### What one plant was told, and the other was not
David Schweiger and Angelo DeNisi followed a merger that had only recently been announced. One plant received a programme of realistic communication about what was coming. Another received limited information. Across four rounds of data over time, the programme reduced the bad effects of the announcement, the difference held, and some measures came back close to where they had been before [@schweiger1991].

I read the abstract. These are two plants, and any other difference between them may have helped. Nor does the study test Renan's sentence, which informs very little. It goes against a common belief among those who lead, that speaking early only spreads fear. The fear was already in the yard before Neide opened her mouth.

::: exercicio Say that there is something you can't say
Your team asks whether the office is going to close. You know there is a study and you have been forbidden to give details. Write the answer in up to five sentences, with no lie and without breaking confidentiality. Then write what you would ask of whoever imposed it.
:::

::: solucao
One example: "There is a conversation about the office, and I can't tell you what I know of it. No decision has been passed on to me. The person who will talk to you is Paula, by the 15th; if she doesn't, I'll tell you the date has gone by. Until then, nothing changes in your work. What does each of you need to know to sort out your own life this month? I'll take the questions up." The request to whoever imposed confidentiality: a date, the name of the person who will speak, and permission to say that the matter exists.

**Marking, from 0 to 5.** It does not deny what you know (1). It says there is a limit, without hinting at the content (1). It gives a date and a name (1). It collects the listeners' questions (1). It asks for something concrete from whoever decides (1).
:::

**One step up.** A principal negotiates the limit before the question arrives: on being given a secret, she leaves the room with the sentence she is allowed to say. Without it, she will improvise in the yard. A director in Sônia's chair can look at the order she chose. She approved D-12 with the price, the stoppage and the rollback, and heard about the 62 jobs in the same week. The management sheet, the one she signed, did not carry the jobs under "what is at stake". If the matter belonged in the study, it belonged in the decision. The note to Renan took a line out of other people's sheets. The first sheet it had gone missing from was her own.

# agora
## Fifteen minutes with each audience, before writing
The sheet starts with a conversation, not with a template. This script fits into fifteen minutes and works for all three verbs.

1. "What will you do right after reading?" The answer tells you whether the person decides, acts or checks.
2. "Which answer would make you say no, or stop?" This is where the decision rule comes out.
3. "Tell me about the last time you received something like this. What was missing?" Stories yield more than preferences.
4. "Where will you be, and with how much time?" This defines the size and the format.
5. "Who else will be affected and is not on this list?"

Once the sheet is ready, test it back with a task. Hand it over, wait for the person to read it and ask: "tell me what you would do if this happened". Choose one situation the sheet ought to cover and one it does not. If in the second the person invents an answer instead of looking for help, the "this sheet does not show" field is missing.

## The board's sheet for D-12, filled in
The case is fictional, and the numbers are invented.

| Part | Content |
|---|---|
| Decision | Approve by 30 March the replacement of the 150 card readers, starting on 3 May 2027 |
| Options | A: replace in six weeks, £900 thousand. B: replace in twelve weeks, £1.05 million, fewer buses out each day. C: do not replace; the supplier ends support in December |
| What differs between A and B | Five buses out each day against two or three; six more weeks with two devices in use |
| The main reason against | In engineering's opinion, eight weeks are too few for the other systems to read the new format |
| Certainty | Cost: contract. One day out per bus: trial with three vehicles. Other systems' deadline: estimate |
| Rollback | Rehearsed on 12 March on one bus: 40 minutes. Not rehearsed with five at once |
| What would change our mind | A rollback trial with five buses taking more than three hours |
| Not here | Rota, training and technical details: D-12 record, sections 3 and 5 |
| Version | 3, of 14 March; replaces the one of 2 March |

Two lines are hard work and worth the effort. The **main reason against** carries the authorship of those who disagree. **What would change our mind** protects the board from a trial chosen to succeed: the criterion was written beforehand.

## The other two sheets, taken from the same source
Compare the sheet above with these. The shared facts have the same code, F3 for the rollback and F4 for the old card.

**The night shift's sheet, one page, large type.**

| Step | What to do |
|---|---|
| Before you start | Check that there are no more than five buses on tonight's list |
| Reader does not switch on within 10 minutes | Go back to the old device. It takes about 40 minutes per bus (F3; measured on only one) |
| More than four to roll back, or it is past 5 am | Stop. Call Lia. Let the buses leave with fares collected by hand |
| Passenger with an old card | Accept until 1 August (F4) |
| This sheet does not show | Cost and contract. Anyone who wants to read them: D-12 record, on the garage noticeboard |

**The poster at the stop, for people who use the bus.**

| Part | Text |
|---|---|
| Title | The card reader is changing from 3 May |
| What changes for you | Your present card works until 1 August 2027 (F4). After that, you need a new one |
| What to do | Change it at any bus station, at no charge. Bring an identity document |
| If something goes wrong | The bus may not leave you behind because of the reader. Call the number on this poster |
| Other formats | This notice is also available as audio in the station and in Braille at the counter |

The three sheets differ in size, verbs and tone. None contradicts another. The poster makes a promise, not to leave anyone behind, and by the second correspondence rule it has to appear on the night shift's sheet. It does, as fares collected by hand. If it did not, the poster would be lying in advance.

## Exercises, from recognition to proof
::: exercicio 1. Cut, translation or frame?
Classify what happened to the original fact "the reader's failure rate rose from 0.1% to 0.3%": (a) "failures have tripled"; (b) "997 in every thousand readings work"; (c) the board's sheet does not mention the rate; (d) "in every thousand passengers, three will need to tap the card again".
:::

::: solucao
(a) Frame: true, and suggests disaster. (b) The opposite frame: true, and suggests that nothing has changed. (c) Cut: it may be right if the rate does not change the decision, and it has to be in the "does not show" field. (d) Translation, with a neutral frame: it says what happens to someone. The most honest version joins (d) with the comparison: "it was one in a thousand, it becomes three". The reader sees the size and the change.
:::

::: exercicio 2. Two worlds
A sheet for the night shift says: "If the reader does not switch on, go back to the old device". Find two situations in which the sheet would be the same and the right action would be different. Rewrite it.
:::

::: solucao
Situation 1: it is 3 am, one bus has failed, there is time to roll back. Situation 2: it is 5.30 am, twelve buses have failed, and rolling them all back delays the first departures. In the second, the right thing may be to leave with fares collected by hand. The sheet has no time and no quantity. A better version: "Until 5 am and with up to four buses: go back to the old device. After 5 am or with more than four: call Lia and let the buses leave with fares collected by hand." The limits have to come from operations, not from whoever is writing.
:::

::: exercicio 3. The ceiling
A team reckons that 50% of projects like its own succeed. The committee approves when it believes in at least 80%. What is the highest frequency of approval that an honest pilot, designed to please, can achieve? And if the committee requires the pilot to fail at least nine out of ten bad projects?
:::

::: solucao
The ceiling is $0.50/0.80 = 0.625$. A perfect pilot would approve 50%, and the difference of 12.5 points is bad projects approved. They make up 25% of the bad ones, because $0.125/0.50 = 0.25$. With the requirement, only 10% of the bad ones pass: approval falls to $0.50 + 0.10 \times 0.50 = 0.55$, and the chance of an approved project being good rises to $0.50/0.55 \approx 0.91$. The committee gained by fixing the criterion of the test, without asking for a single extra report.
:::

::: exercicio 4. The smallest sheet
A school is deciding whether to go on a trip. It goes if there is a bus **and** if the forecast is good **or** there is somewhere under cover. Families need to decide whether to send a coat: they send one if the forecast is bad. Write the smallest sheet for each and the smallest single sheet that serves both.
:::

::: solucao
For the school: bus, forecast and cover. None can be left out. Without the bus, two worlds that look the same on the sheet call for opposite answers; the same goes for each of the other two when the third is in the right position. For the families, the forecast alone is sufficient. The single sheet is the union, which coincides with the school's. Here the single document costs the families two extra lines, and it is worth it. The decision changes when the school's sheet has thirty lines.
:::

::: exercicio 5. Sufficiency with tied facts
Suppose that, in every possible case, "the supplier has signed" happens exactly when "the deadline is secured". Show that the smallest sufficient sheet may not be unique. Which of the two would you use with the board?
:::

::: solucao
Let $d$ be a decision that depends only on the deadline. Sheet $V_1$ shows the deadline and is sufficient. Sheet $V_2$ shows the signature. If $V_2(\omega) = V_2(\omega')$, the signature is the same in both worlds; by hypothesis, so is the deadline, and then $d(\omega) = d(\omega')$. So $V_2$ is also sufficient. Both have only one fact, and removing it leaves an empty sheet, which is not sufficient if $d$ varies. They are two different smallest sheets.

With the board, use the deadline, which is what it decides on, and keep the signature as evidence. There is a further reason: the link between the two facts may end, and anyone watching the signature would stay calm.
:::

::: exercicio 6. The uncomfortable review
A colleague wrote the board's sheet and left out engineering's concern, "so as not to alarm". Write what you would say to him, in four sentences.
:::

::: solucao
One possibility: "I understand the care, and the sheet is clear. Would the board approve in the same way if it knew this? If so, the sentence costs nothing and it protects us. If not, we are deciding on its behalf; let us include the point in engineering's words and with what we are doing about it." The answer uses the test of sufficiency in place of an accusation, and offers a way of writing it.
:::

## A qualifying case: three sheets and a small accident
::: exercicio 7. The night of 10 May
The change at Linha Azul has begun. In the small hours between 10 and 11 May, seven of the day's buses ended up with a dead reader. At 4.40 am, whoever was on shift took three back to the old device and left four in the garage. At 7 am, two routes had no buses for 50 minutes, in a neighbourhood with no other option. A passenger missed her haemodialysis session and was given a new appointment.

The sheets in use were older and worse than the ones shown above. You receive four documents:

- **Board's sheet, version 3:** "rollback rehearsed: 40 minutes per bus".
- **Night shift's sheet, version 2:** "if the reader fails, go back to the old device. The decision belongs to the shift until 5 am."
- **Engineering's record:** "the rollback was rehearsed on only one bus; with more than four in a queue, the charger cannot cope". Written on 20 April, on a page the night shift cannot open.
- **Message from the supplier, of 6 May:** "batch with a known defect; check serial numbers". It was sent to the procurement department.

The director writes: "The sheet said 40 minutes. Who made the mistake?" Reply in no more than two pages: (1) what each sheet failed to say and to whom; (2) the answer to the director's question; (3) the changes to the three sheets by the following night and what changes in the process within a month; (4) what to say to the passenger and to the neighbourhood.
:::

::: solucao One defensible answer, with comments
**(1) What was missing.** The board read "40 minutes per bus" without the size of the trial. A fact measured on one vehicle became a promise for the fleet. The night shift received a rule that does not distinguish one bus from seven, and did not receive the charger's limit, which existed in writing. The batch defect reached those who buy and not those who install. No document lied. Two decisive facts had no audience marked.

**(2) "Who made the mistake?"** Whoever was on shift followed the sheet. The useful question is which decision the sheet made possible. One possible answer to the director: "The sheet I signed hid from you that the trial was on one bus. The night shift's did not have the limit of four. Both facts had been in the building since April." Owning the writer's part opens room for the other areas to speak. Beware of the opposite effect: if the answer turns into a search for blame, engineering's next record will not be written.

**(3) Changes.** *By the following night:* night shift's sheet with a limit ("more than four, call Lia, let the buses leave with fares collected by hand"), a list of suspect serial numbers on the garage door, no more than four changes a night. Board's sheet with the corrected line and the change of pace: the replacement now takes longer, and either the cost rises or the date slips. Say which of the two. *Within a month:* every new fact requires an audience and a certainty; a supplier's notice goes into the record, not into a mailbox; a rollback trial with four buses, with the failure criterion written beforehand.

**(4) To those affected.** To the passenger, direct contact from a named person, what happened in two sentences, guaranteed transport for the next sessions. To the neighbourhood, a notice at the stop and on the channels people use, in plain language: what happened, what has changed, whom to call at 6 am. The legal department says what else is owed; the information does not wait for it.

**Another answer also holds up:** stop the change for a week, rehearse the rollback at scale and only then resume. It costs the supplier's slot and protects those who depend on the bus. It is preferable if the neighbourhood still has no alternative. Keeping the sheets and changing only the source, with a mandatory audience for each fact, also holds up, if the team proves that the sheets are generated from it.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Diagnosis | "Communication was lacking" | Points to the fact missing from each sheet | Shows two worlds that look the same on the sheet with different actions |
| Answer to the director | Names a person | Explains the system | Owns the writer's part and protects the next warnings |
| Change | "Improve communication" | Corrects the sheets | Corrects the source and fixes the criterion of the new trial beforehand |
| People | Do not appear | Apologises | Sorts out her transport and chooses a channel the neighbourhood uses |

## A research project that fits in a term
**Question.** Does a sheet with the field "what this sheet does not show" raise the chance of a person looking for help when the situation is not covered?

**Method.** A randomised experiment. Two groups receive the same shift sheet, one with the field and one without, at the same total length. Each person works through eight short situations: four covered by the sheet and four not covered.

**Data.** For each situation, one of three responses: acts according to the sheet, invents an action or looks for help. Register the protocol and the sample size beforehand. To detect a difference of 20 points, from 30% to 50%, with 80% power and a 5% test, you need about 93 people per group, counting one response per person.

**Analysis.** A model with person and situation effects, because the eight responses of one person resemble one another. Report accuracy in the covered ones too: if the field makes people ask for help with everything, it has a cost.

**Threats to validity.** Students sitting down are not people standing up at 4 am. Repeat a part with people who work shifts. And the field may work because it is new.

**Ethics.** Fictional situations, voluntary participation, no performance data handed to managers.

# lembrar
## What is firm, what is reasonable and what nobody has measured
**Firm, because it is a proof.** A sheet works when what is missing would not change the decision. Adding facts never removes sufficiency. An honest, hand-picked trial raises approval up to a ceiling of $p/t$.

**Measured, with limits.** Speakers overestimate how well they were understood. The number in brackets beats the word and the glossary. Material made for those who choose raises knowledge, in health. A summary saves time and may not change the choice. The format of the document weighed less than familiarity with the system, among students.

**The opinion of those who do it.** The viewpoint sheet, sorting lines by consequence and the rule of leaving every sheet open are this lesson's proposals.

**With no measurement that we have found.** Whether three views taken from one source lead to better architecture decisions than a single document, in real organisations, months later.

## The underlying discussion: to inform or to persuade?
Every sheet for the board has two readings. In the first, the technical team provides a service: it organises what it knows so that someone else can choose. In the second, it defends a proposal, and the sheet is its best exhibit.

Kamenica and Gentzkow's model shows that both can use nothing but true facts. The difference lies in when the criterion was chosen. Those who inform define which result would be a "no" and only then measure. Those who persuade choose the measure after knowing what it tends to show.

Some consider the second posture inevitable: a person who has studied for months has an opinion, and pretending to be neutral is more misleading. The argument is strong, and the possible answer is not to hide the opinion. It is to separate the places. The sheet brings the facts in the agreed order. At the end, a signed line: "the team recommends A, and what would change our mind is...". The reader knows where the account ends and the defence begins.

Legitimate influence, and the point at which it becomes manipulation, is the subject of [aula:influencia].

## Three open questions and how to investigate each
::: aberto Does a sheet per audience improve the decision or only the satisfaction?
**Why it is open:** the funds experiment found less time and the same choice [@beshears2009, p. 13], and the one on model-generated summaries found a good impression with poorer comprehension [@guo2025]. Liking the sheet is not proof.
**Method:** real committees receive, by lot, the sheet per audience or the common document, for similar decisions. Six months later, count how many surprises were facts known to someone on the date.
**Data:** minutes, sheets handed over and a log of surprises, classified by two people who do not know the group.
**Threat:** architecture decisions are few and differ from one another. Several organisations will have to be brought together.
**What would change the conclusion:** an equal number of surprises in both groups would remove the reason for the extra work.
:::

::: aberto Who reviews the level of generated text?
**Why it is open:** Sathvika and colleagues found views that were valid in form and stuck at source-code level, and call for metrics that assess abstraction, stakeholders' comprehension and coverage of concerns [@sathvika2026, p. 9].
**Method:** generate sheets for three audiences from the same source and measure what readers do, instead of asking for a rating.
**Threat:** the models change faster than the studies. Record version, instruction and date, and publish the sheets.
**What would change the conclusion:** if people act in the same way with sheets that were generated and reviewed in two minutes, the review can shrink.
:::

::: aberto Does a room with different sheets hold a worse conversation?
**Why it is open:** research on groups suggests that a fact known to only one person is mentioned less, and adaptation creates such facts. We did not find a study that tests this with architecture views.
**Method:** groups of four work on a case; half receive sheets by role, half receive sheets by role **plus** the common box with three facts.
**Data:** recording, count of facts mentioned, quality of the decision against an answer key defined beforehand.
**Threat:** in a laboratory nobody has a position to defend.
**What would change the conclusion:** if the common box does not increase the mention of exclusive facts, the defence proposed in this lesson is weak.
:::

## What would make this lesson change its advice
An experiment with shift workers showing that the single, well-indexed sheet leads to the right action in the same time as the dedicated sheet would bring down the main reason for keeping several. So would a measure of the cost of keeping source and audiences up to date that exceeded what is lost to contradictions. And, if models come to answer questions about the source with proven fidelity, the view may stop being a sheet and become a conversation. On that day, the lesson's question still stands: someone has to tell the person what they did not know they ought to ask.

## Take this with you on Monday
1. Pick up the last page you sent to the board. Imagine two worlds in which it would come out the same and the right choice would be another. Did you find them? Write the missing line.
2. Add a field to the footer: "this sheet does not show...", with the address of the rest.
3. Replace each "likely" and "unlikely" with the word **plus** a number in brackets.
4. Before the next pilot, write down and sign the result that would make the team say no.
5. Ask three people from the audience to tell you what they would do after reading. Choose one who tends to be forgotten.

**When not to use it.** With five people in the same room, a common sheet and a conversation beat three views. When the decision has already been taken, do not produce a "view for approval": announce what was decided and by whom. And when the audience asks for the whole document, hand it over. They may have noticed what you left out.
