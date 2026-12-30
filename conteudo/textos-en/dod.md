# ideia
## Done is a promise about a state, not about effort
The first pass said what the list is. What remains is to say what kind of thing it is, because the confusion starts there. When somebody asks “is it done?”, three different answers tend to get mixed up. One speaks of **effort**: I put in the work I was going to put in. Another speaks of **activity**: I coded, tested and reviewed. The third speaks of the **state** of the thing: the bill opens, anybody can read it, no serious flaw is open.

The Scrum Guide chooses the third. The definition of done is a formal description of the **state of the increment** when it reaches the quality measures the product requires. The moment an item reaches that state, an increment is born [@guia2020]. Notice the verb: born. Before that there is no such thing as an increment at 80%. There is work in progress.

::: definicao Definition of done, in this lesson
A finite set of conditions $C_1, \dots, C_n$ on the state of a product, agreed **before** the work, with three properties. Each condition has a way of being checked that answers yes or no. The set applies to **every** item, not to one. And the verdict is the conjunction: done means $C_1$ and $C_2$ and ... and $C_n$.
:::

The wording is ours, and each property cuts off a known defect. Agreeing beforehand stops the line from adjusting to the result. Checking by yes or no stops the conversation from turning into taste. Applying to everything separates the definition of done from acceptance criteria, which belong to one item. And the conjunction stops a virtue from paying for a defect. The rest of the lesson examines the price of each of these demands, because they all have one.

## The list earned its place in Scrum gradually
Anyone reading the 2020 guide would think the definition of done had always been at the centre. The history published by the authors tells a different story. In earlier versions, the sprint goal and the definition of done were described without a clear identity: they were not artefacts, and hung loosely from them. In 2020 each artefact gained a **commitment**, and the definition of done became the commitment of the increment [@revisoes].

The word commitment deserves care. The 2020 guide attaches three obligations to it. Work that does not meet the definition is not part of the increment. An item that does not meet it cannot be released, or even presented at the review: it goes back to the Product Backlog. And if the organisation has a standard, it is the minimum for every team; if not, the team creates its own, suited to the product [@guia2020].

One more sentence goes against a common habit: the sprint review should never be treated as a gate to releasing value [@guia2020]. The door is the list. A handsome demonstration does not open a door that the list keeps shut, and an item that met it on Tuesday need not wait for Friday.

## The list creates a social fact, which is why the name matters so much
Saying “it is done” looks like a description. In a team it is also an act. After the sentence, support starts taking calls, finance counts on the revenue, another team builds on top. The word changes what people do, even if nothing changes in the program.

The same mechanism is visible outside software, in two places where the word has legal consequences.

In a **Brazilian public contract**, works or services are accepted in two stages. First provisionally, by whoever followed and inspected the work, with a detailed written record, once the technical requirements have been met. Then finally, by another person or a committee appointed by the authority, with a record showing that the contract was fulfilled. What was delivered may be rejected in whole or in part. And acceptance, even final acceptance, does not remove liability for the soundness and safety of what was delivered [@lei14133, art. 140].

Three ideas there are ready to carry over to software. Whoever checks first is somebody who was close to the work; whoever checks last is **another** person. The check leaves a record describing what was seen. And “accepted” does not mean “free of defects”: it means that the agreed requirements were verified, and responsibility carries on.

In **accounting**, the question is when a company may say it has earned the revenue. The Brazilian standard CPC 47 allows revenue to be recognised little by little, provided the company can reasonably measure its own progress. It also warns about the most tempting way to measure. Hours worked and costs incurred are **inputs**, and there may be no direct relationship between them and what was actually transferred to the customer [@cpc47, paragraphs 44, B18 and B19]. When there is no objective way to establish that the delivery matches what was agreed, only the customer's formal acceptance settles it [@cpc47, paragraph B85].

It is the distinction we began with, written by accountants. Effort does not prove state. The standard does allow talk of partial progress, on a condition that teams rarely meet: having a measure that describes what the customer received. “We have used 90% of the hours” does not qualify.

::: limite What these comparisons do not authorise
The law and the accounting standard appear here as relatives of the idea, not as rules for your team. We read the law in the updated text of the Chamber of Deputies and CPC 47 in the version approved by the Brazilian securities regulator in 2016. Anyone who has to apply either should start from the text in force and from qualified legal or accounting advice.
:::

## Two families of criteria: rule and standard
Compare two possible lines: “the bill opens within 2 seconds” and “the bill opens reasonably fast”. The first says everything beforehand. The second leaves the decision to the moment of checking. Lawyers have long debated this choice under the names of **rule** and **standard**.

Louis Kaplow turned it into an economic analysis in 1992. The central difference is **when** the content is decided: in a rule, before the conduct; in a standard, after it. Opposite costs follow. A rule costs more to create. A standard costs more to interpret, each time, for whoever has to act and whoever has to judge. And when a rule is cheap to consult, people tend to act in line with it more than with a standard whose content only appears afterwards [@kaplow1992].

Translated for a team, with the warning that the translation is ours:

| | Rule (“within 2 seconds”) | Standard (“reasonably fast”) |
|---|---|---|
| When you pay | Once, on agreeing it | On every item, on checking |
| Who can check | A program or anyone | Somebody experienced |
| Where it errs | Passes a 1.9 second screen that then freezes | Passes today what it would fail yesterday |
| When it is worth it | A situation that repeats a lot | A rare or very varied situation |

Frequency decides. A criterion checked thirty times a month deserves the work of becoming a rule. One that comes up twice a year, such as “the text of the membership agreement was reviewed”, can stay a standard, as long as it says **who** judges. That is why this lesson accepts lines that only a person can answer. What it does not accept is a line that nobody knows who answers.

## Five neighbours that answer other questions
| Name | Applies to | The question it answers |
|---|---|---|
| Definition of done | Every item of the product | Has the agreed state been reached? |
| Acceptance criteria | One item | Does this item do what was asked? |
| Definition of ready | Every item, before starting | Do we understand enough to start? |
| Gate or milestone | One stage of the project | Do we keep investing? |
| Service target | The product in use | Does it behave well over time? |

The second is the one most often confused. Kopczyńska and colleagues, at Poznań University of Technology, treat acceptance criteria as specific to each item and independent of the definition of done, which applies to all [@kopczynska2022, p. 3]. Even so, on examining 24 real lists sent in by practitioners, they had to create a category for lines such as “the item's acceptance criteria are met”, which appeared in 7 of them [@kopczynska2022, p. 15-16]. It is a good fit: the general list gains **one** line that calls the particular one.

Writing acceptance criteria is the subject of [aula:ticket]. The project milestone, with evidence to continue or stop, is in [aula:marcos]. What stays here is the list that applies to everything.

## What the list does best, according to those who use it
What is it good for, then? The largest survey we found on the subject asked 137 practitioners from several countries. For 93%, the definition of done was valuable in the project they had in mind [@kopczynska2022, p. 16]. The effects most often reported were getting work complete (93%), assuring quality (92%) and making sure that activities other than coding take place (90%). The least reported say as much: keeping documentation up to date (56%), balancing quick delivery with long-term quality (55%) and spending less time on manual testing (32%) [@kopczynska2022, p. 20].

One possible reading, and it is ours: the list is good at stopping something from being **forgotten**. It is much weaker at stopping something from being **badly done**, and it does not decide what is worth doing.

::: limite Who answered and who left
The questionnaire circulated in groups of agile practitioners on social networks. Of 276 responses, 139 were incomplete and were left out; the authors suspect that those who finished were the ones most interested in the subject [@kopczynska2022, p. 8 and 11]. And this is perception: nobody measured defects with and without the list. The 93% describes the opinion of interested users, not the size of an effect.
:::

# imagine
## The room gets the check right and hides who was left off the list
The guest house gets three things right. The list is the same for every room. Whoever cleans does not have to guess what reception expects. And the key that is handed over carries a promise that somebody else will rely on without checking again.

It misleads in two. One room is like another, and tomorrow's is like today's. A product changes with every item, and the new item may spoil what was done yesterday. That is why the guide asks for each increment to be added to all the earlier ones and verified with them [@guia2020]. In the guest house, it would be like finding out that making up room 7 had messed up room 3.

The second is more serious. The guest house list was written by people who sleep in an ordinary bed, can reach the tap and can see the key. If a guest uses a wheelchair, the room may meet all four items and be of no use. Nothing on the list says so. **A list only sees what its writers thought of asking.** The useful question, before arguing about limits, is who was not in the room when the criteria were agreed.

# preveja
## Almost everyone adds up what they should require
Anyone who answered “partly done” got the rule wrong, and in a familiar way. Adding is the usual way to combine marks: exams, rankings, hotel reviews. Addition has a property that goes unnoticed. It is **compensatory**: a surplus on one criterion pays for a shortfall on another.

The choice between compensating and requiring turns up even in United Nations statistics. The Human Development Index combines health, education and income. Until 2009 it did so with a simple average. In 2010 it moved to the geometric mean, and that year's report gave the reason: poor performance in any dimension would now show in the result, and one dimension would no longer be a perfect substitute for another [@anand2018]. Countries should not be able to trade years of life for income.

The change met harsh criticism, which teaches more than the praise. Sudhir Anand showed what happens when one of the marks reaches zero. With marks of 0.5, 0.4 and 0, the new index gives zero. If the first rises to 0.8, it is still zero. The old index would go from 0.3 to 0.4. The rule that never forgives also **stops seeing progress**. Anand recommends going back to the simple average [@anand2018].

Both sides are right, each about a different question. To follow the journey, add or count: “two criteria missing, yesterday it was five” is good information. To decide whether somebody else can rely on it, require them all. The mistake in the co-operative's meeting was to use the number for the journey to answer the question at the door.

## Predicting that “it is nearly there” is the costliest mistake in the subject
There is a name for the project that races to 90% and parks. David Ford and John Sterman describe the **90% syndrome**: a project reaches about 90% of its progress on the original schedule, stalls, and finishes after roughly double the time [@fordsterman1999, p. 3]. Abdel-Hamid was already treating it in 1988 as widespread in software projects [@abdelhamid1988].

One of the chip projects that Ford and Sterman followed shows the curve. On the deadline, in week 39, recorded progress stood at 73%. The pace halved, from 1.8% to 0.9% a week, and the project ended in week 69, 77% late [@fordsterman1999, p. 16].

Why do so many capable people predict badly? The study points to two causes that add up. The first is that an undiscovered error counts as finished work. While nobody checks, progress is high and false. The second is that finding an error and telling people are different things, and telling has a price. We come back to that in “Break it on purpose”.

Prediction improves when the unit changes. Ask “how many items meet the whole list?”, not “how much is left?”. The first number moves slowly, climbs in steps and can be checked by somebody else. Turning those steps into a date is what [aula:previsao] teaches.

## “Two people check and agree” is a high bet
The idea of this lesson says an item is verifiable when two people reach the same answer. It sounds like a modest requirement. The best studied case shows how demanding it is.

The international web accessibility guidelines, WCAG, were written with that care. Their criteria are worded as testable statements that do not depend on any one technology [@wcag22]. In version 2.0, the expectation was that at least 80% of knowledgeable evaluators would agree on the conclusion for each criterion tested by people. Brajnik, Yesilada and Harper put the expectation to the test. Twenty-five experienced evaluators audited four pages. Agreement of 80% **almost never happened**. The average sat between 70% and 75%, with an error rate of around 29% [@brajnik2012].

These are criteria worded with care by specialists and debated in public before publication. If they stop at three quarters, a line such as “accessible screen”, written in five minutes on a Friday, is likely to fall well below.

::: exemplo What 72% agreement does to a ten-line list
Suppose ten lines that depend on judgement, each with a 72.5% chance that two people agree, unrelated to one another. The chance of the two sheets coming out **the same on every line** is $0.725^{10} \approx 4\%$. With 95% agreement per line, it rises to 60%. With 99%, to 90%. Independence is a simplification: in real life, bad pages pull several lines at once.
:::

The lesson for whoever writes the list is practical. Before arguing about whether a criterion matters, run the two-person test on a real item. If they disagree, the problem is in the line, not in them. The technique for measuring that agreement, with chance discounted, is the subject of [aula:operacional].

# rodar
## A high pass mark turns into tolerance as the list grows
“Requiring 100% is too strict; 90% is excellent.” The sentence sounds reasonable and hides a sum. With few criteria, 90% and “all” are the same rule. With many, they stop being the same, without anybody having changed a thing.

::: teorema When a pass mark amounts to requiring everything
Each criterion $i$ counts 1 if met and 0 if not, with weight $w_i > 0$ and weights adding up to 1. An item is released when its score $\sum w_i x_i$ is at least $t$, with $0 < t \le 1$. This rule is equivalent to requiring every criterion if and only if $t > 1 - w_{\min}$, where $w_{\min}$ is the smallest weight.
:::
::: demonstracao
If all are met, the score is 1 and the item passes under both rules. It remains to see when the score fails every item with some failure. The highest score possible with at least one failure occurs when **only** the criterion with the smallest weight fails, and it equals $1 - w_{\min}$. If $t > 1 - w_{\min}$, that score does not reach the mark and no other score with a failure does, so the rules coincide. If $t \le 1 - w_{\min}$, the item that fails only on the criterion with the smallest weight is released by the score and held by the requirement, so the rules differ.
:::

With $n$ criteria of equal weight, $w_{\min} = 1/n$, and the condition becomes $t > 1 - 1/n$. The number of failures the score tolerates is the largest whole number up to $n(1-t)$.

```svg alt="Four rows of squares for lists of 5, 10, 20 and 30 criteria with a 90 per cent threshold; the list of 5 tolerates no failure, the one of 10 tolerates one, the one of 20 two and the one of 30 three" legenda="Each square is a criterion. The squares with a cross are the failures that a 90% threshold lets through. The written rule is the same in all four rows."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">criteria on the list, 90% threshold</text><text x="40" y="56.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">5</text><rect x="54" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><text x="322" y="56.0" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0 get by</text><text x="40" y="102.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">10</text><rect x="54" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="88" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M210 92l8 8M218 92l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><text x="322" y="102.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1 gets by</text><text x="40" y="158.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">20</text><rect x="54" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="224" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="241" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="258" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="275" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="292" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="54" y="154" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="154" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="154" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="154" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M108 158l8 8M116 158l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><rect x="122" y="154" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M125 158l8 8M133 158l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><text x="322" y="158.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2 get by</text><text x="40" y="224.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">30</text><rect x="54" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="224" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="241" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="258" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="275" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="292" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="54" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="224" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="241" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="258" y="220" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M261 224l8 8M269 224l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><rect x="275" y="220" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M278 224l8 8M286 224l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><rect x="292" y="220" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M295 224l8 8M303 224l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><text x="322" y="224.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3 get by</text><text x="200" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">same rule, less and less strict</text></svg>
```

The damage grows with good intentions. A team that goes from 8 to 20 criteria and keeps the 90% mark thinks it has become stricter. Before, no failure got through; now two do, and what chooses them is chance or haste. Weights make it worse: basing the mark on weights lets the light criterion, usually that of the people who complain least, be the one that is always sacrificed.

## What “done” guarantees, even when every criterion passes
Now the opposite problem. Suppose the right rule, the conjunction, applied honestly. The checking, though, is human and lets things slip. What is the word “done” worth?

Let $q$ be the chance that a criterion has truly not been met and $d$ the chance that checking notices. Suppose the criteria are independent and nothing is failed by mistake.

- The chance that an item truly is in order on all $n$ lines is $(1-q)^n$.
- The chance that it is **declared** done is $(1-qd)^n$, because each line fails only when there is a fault and somebody sees it.
- So, among items declared done, the share that is in order is the ratio of the two:

$$ \Pr[\text{in order} \mid \text{declared done}] = \left(\frac{1-q}{1-qd}\right)^{n} $$

The table gives the sum for $q = 0.10$, that is, a 10% chance of a fault on each line.

| Lines on the list | Checking sees 50% of faults | Sees 70% | Sees 90% |
|---|---|---|---|
| 5 | 76% | 85% | 95% |
| 10 | 58% | 72% | 90% |
| 20 | 34% | 52% | 80% |
| 30 | 20% | 37% | 72% |

Redo one cell, the one for ten lines with checking that sees 70%. On each line, the chance of being in order is 0.90, and the chance of being passed is $1 - 0.10 \times 0.70 = 0.93$. The ratio is $0.90 / 0.93 = 0.968$. Ten lines need that ratio multiplied by itself ten times: $0.968^{10} = 0.72$. In a spreadsheet, replace the 10% of faults with your team's figure.

With a 10% failure rate per line and checking that sees 70% of failures, a ten-line list delivers 72% of items in order among those it declares done. With twenty lines, 52%. That does **not** mean the longer list is worse: it examines more, and an item that passes it has fewer faults than it would with no checking. It means that the phrase “done, according to our twenty-line list” promises more than it can sustain.

```svg alt="Chart with three curves of the chance that an item declared done really is in order, by length of list, from 1 to 30 criteria; with 90 per cent detection it falls to 72, with 70 per cent to 37 and with 50 per cent to 20" legenda="Follow each curve from left to right. The worse the checking, the faster the word done loses value as the list grows. Values from the model."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 30V216H340" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 36H340" stroke="#334155" stroke-dasharray="3 5"/><text x="50" y="41" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M56 126H340" stroke="#334155" stroke-dasharray="3 5"/><text x="50" y="131" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="65" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="148" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="240" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="332" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><polyline points="65.2,38.0 74.4,39.9 83.6,41.9 92.8,43.8 102.0,45.7 111.2,47.5 120.4,49.4 129.6,51.2 138.8,53.0 148.0,54.8 157.2,56.6 166.4,58.4 175.6,60.1 184.8,61.8 194.0,63.5 203.2,65.2 212.4,66.8 221.6,68.5 230.8,70.1 240.0,71.7 249.2,73.3 258.4,74.8 267.6,76.4 276.8,77.9 286.0,79.4 295.2,80.9 304.4,82.4 313.6,83.9 322.8,85.4 332.0,86.8" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="332" cy="87" r="5" fill="#34d399"/><text x="344" y="93" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">72%</text><polyline points="65.2,41.8 74.4,47.4 83.6,52.9 92.8,58.1 102.0,63.2 111.2,68.1 120.4,72.9 129.6,77.5 138.8,82.0 148.0,86.3 157.2,90.5 166.4,94.6 175.6,98.5 184.8,102.3 194.0,105.9 203.2,109.5 212.4,112.9 221.6,116.2 230.8,119.5 240.0,122.6 249.2,125.6 258.4,128.5 267.6,131.3 276.8,134.1 286.0,136.7 295.2,139.3 304.4,141.7 313.6,144.1 322.8,146.4 332.0,148.7" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><circle cx="332" cy="149" r="5" fill="#facc15"/><text x="344" y="155" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">37%</text><polyline points="65.2,45.5 74.4,54.4 83.6,63.0 92.8,71.0 102.0,78.6 111.2,85.9 120.4,92.7 129.6,99.2 138.8,105.4 148.0,111.2 157.2,116.7 166.4,121.9 175.6,126.9 184.8,131.6 194.0,136.0 203.2,140.2 212.4,144.2 221.6,148.0 230.8,151.6 240.0,155.0 249.2,158.2 258.4,161.2 267.6,164.1 276.8,166.8 286.0,169.4 295.2,171.9 304.4,174.2 313.6,176.4 322.8,178.5 332.0,180.4" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><circle cx="332" cy="180" r="5" fill="#fb8b8b"/><text x="344" y="186" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">20%</text><text x="250" y="64" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">sees 90% of faults</text><text x="244" y="109" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">sees 70%</text><text x="74" y="176" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">sees 50%</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">lines on the list</text><text x="12" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">in order, among items declared done</text><text x="200" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">10% fault rate per line</text></svg>
```

The formula also shows what is most worth improving. Raising $d$, by checking with a program or with another person, holds up the promise. Lowering $q$, with a way of working that prevents the error, holds it up even more, because the fault never reaches the door. That is the subject of [aula:poka].

::: limite What the model leaves out
Faults travel in groups: a rushed day spoils several lines at once, and independence exaggerates how fast the curves fall. Checking also fails things by mistake, which costs rework and wears the list down. And the model speaks only of the lines that were written. An item in order on all $n$ lines may fail on something nobody listed.
:::

## How much a line has to earn to stay
Each criterion charges a toll on every item and gives something back on the few that fail. The two sides can be compared.

Let $c$ be the cost of checking the line on one item, $q$ the frequency of the fault, $d$ the chance of noticing it, $F$ the cost of fixing it now and $L$ the cost of fixing it after release, including the harm to users. The line pays for itself when

$$ q\,d\,(L - F) > c $$

At the co-operative, listening to the screen with the reader costs 15 minutes, or 0.25 hours. The team estimates that 8% of screens come out with a fault and that listening catches 90% of them. Fixing it now takes 2 hours; after release, 14, counting support calls and a new release. The expected gain is $0.08 \cdot 0.9 \cdot 12 = 0.86$ hours per item, more than three times the cost. The line would go on being worthwhile as long as the fault appeared on more than 2.3% of screens, which is $0.25 / (0.9 \cdot 12)$. All the figures are invented.

Two warnings change the decision. The harm in $L$ is usually counted only on the producer's side. If a screen with no text leaves somebody without the bill, and they pay a late fee, the cost exists and does not show in the team's spreadsheet. And there are lines that **do not belong in this sum**. In Brazil, accessibility on the websites of companies and public bodies is a legal obligation [@lbi, art. 63]. An obligation is not cancelled because the frequency fell.

## A line that never fails: how much silence does it take
The lesson suggests reviewing a criterion that never fails anything. Before retiring it, it is worth knowing what the silence proves. Twenty items without a failure prove less than they seem to.

::: teorema Silence and its limit
If a line has been checked on $n$ independent items and never failed one, then every failure rate $q$ greater than $1 - 0.05^{1/n}$ is incompatible with what was seen, at the 5% level. For large $n$, that limit is close to $3/n$.
:::
::: demonstracao
With rate $q$, the chance of no failure in $n$ items is $(1-q)^n$. It is below 5% exactly when $1-q < 0.05^{1/n}$, that is, $q > 1 - 0.05^{1/n}$. For the approximation, write $0.05^{1/n} = e^{\ln(0.05)/n}$. Since $\ln(0.05) \approx -2.996$ and $e^{-x} \approx 1 - x$ for small $x$, the limit is close to $2.996/n$.
:::

After 20 silent items, the fault may still occur in up to 14% of them. After 60, in up to 4.9%. Go back to the co-operative's sum: listening with the reader pays for itself above 2.3%. Not even 60 clean items would be enough to drop it on grounds of economy. It would take close to 130.

There is one more explanation that statistics cannot see. The line may never fail **because it exists**: people take care of the matter knowing it will be checked. A cheap and silent line should stay. A costly and silent one deserves a test: suspend it for a month, with a date to bring it back, and look at what turns up.

## The work the list does not cover yet does not vanish, it piles up
Not every team can meet today the list the product would need for release. The load test requires an environment that arrives in March; the legal review happens once a month. What lies between today's list and a release is **undone work**, item by item.

Suppose six sprints, eight items in each and three leftover hours per item. By the end there are $6 \cdot 8 \cdot 3 = 144$ hours hidden behind 48 “done” items. The progress chart shows 100%. If the team's capacity is 180 hours a sprint, almost a whole sprint is missing, and nobody announced it.

The honest way out has two parts. Write what is left over beside the list, with its size and who can reduce it. And treat each line that moves from the leftovers to the list as a win for the team, because it is one: it shortens the distance between “done” and “in use”. Sprint by sprint, the question “what stops us from checking this now?” yields more than “why is it late?”.

::: experimento Measure your list in an hour
Take the last ten items declared done. For each line of the list, ask two people to check it again, without talking. Write down three numbers: on how many lines they disagreed, on how many items an unseen fault appeared, and which lines never failed anyone. The first number speaks of the wording, the second of the checking, and the third opens the conversation about retiring lines. Ten items are few for estimating a rate, and enough for finding a bad line.
:::

# linhas
## Three artefacts, three commitments, three questions only they answer
The case named the three pairs. Each exists because without it the artefact becomes a store room.

**Product Backlog and product goal.** The backlog is an ordered, living list of what is needed to improve the product. Without a goal, everything seems to fit, and the order becomes a contest of volume. The guide describes the product goal as a future state that serves as a target, and asks the team to fulfil **or abandon** one before taking on the next [@guia2020]. Abandon is the useful word: a goal nobody may drop has stopped being a hypothesis.

**Sprint Backlog and sprint goal.** The sprint plan brings together the why, the what and the how. The goal is the commitment, and the number of items is not. If the work turns out to be different, the team negotiates the scope without touching the goal [@guia2020]. What that changes in the events is in [aula:scrum].

**Increment and definition of done.** The first two commitments speak of the future: where to go, why now. The third speaks of what already exists. That is why it is the only one of the three answered with yes or no.

The pairs also depend on one another, and the dependence has a direction. Without a definition of done, nobody knows how much work fits in a sprint, because “finishing” changes size with every conversation. The guide says that knowing their own definition of done makes people more confident in the sprint forecast [@guia2020]. If the sprint forecast is worth little, the order of the backlog becomes a wish. A defect in the last box climbs to the first.

| Artefact | Sign that the commitment has gone | A question to bring it back |
|---|---|---|
| Product Backlog | It has 300 items and none was refused this year | What state of the product do these items build? |
| Sprint Backlog | The sprint has 11 unrelated items | If only one result fits, which is it? |
| Increment | “It only needs testing” turns up every week | What does the list require that we have not done yet? |

## A verifiable line has five parts
The first pass asked for a measure and a limit. For a check that somebody else can repeat, there are five parts. This is a synthesis of ours, and it works as a script for reviewing a line.

1. **Object**: what it is about. “The screen”, “the help text”, “the error record”.
2. **Observable property**: what you look at. Seconds, quantity, presence, behaviour.
3. **Limit**: how far is acceptable. A number, or a “none”, or an “all”.
4. **Condition**: in what situation it is measured. Device, network, volume of data, environment.
5. **Check**: who or what answers, and where the answer is kept.

The fourth part is the most forgotten and the one that causes most arguments. “Opens within 2 seconds” on a developer's computer, with three bills in the test database, is a different statement. Compare:

| A line found in the wild | What is missing | A version you can check |
|---|---|---|
| Code reviewed | Limit and check | At least one person who did not write the change approved it, recorded on the change itself |
| No open defects | Condition and property | No known defect that prevents seeing, downloading or paying the bill |
| Documentation up to date | Almost everything | Somebody from support carries out the new procedure from the text alone |
| Fast screen | Limit and condition | The bill opens within 2 seconds on an entry-level phone, on a mobile network, with 24 months of history |
| Protected data | Almost everything | Anyone trying to open another person's bill is refused, and the attempt is recorded |

Look at the last one. “Protected data” is a family of criteria, and the verifiable version is **smaller** than it. That loss is real and does not go away with better wording. Write the small line, because it protects against something definite, and keep the large concern elsewhere, with another technique: threat review, audit, testing with people.

## What real lists contain, and what hardly appears
Twenty-four of the 137 people in the Poznań survey sent their project's list. There were 143 lines. The most frequent subject was testing (29 lines), followed by code review (15), acceptance criteria (15) and documentation (12). Compliance with a standard or regulator appeared in **one** of the 24 lists [@kopczynska2022, p. 14-17].

The systematic review by the group at the Federal University of Campina Grande, in Brazil, published in 2017, had already found the field thin: out of 2,326 papers, only 8 contained criteria used in practice, 62 criteria in all [@silva2017]. Brazilian research, as it happens, is among those that have looked hardest at this subject.

Look at the verbs in the most common lines: *reviewed*, *tested*, *completed*, *deployed*. They are **activities**. The guide's definition asks for a **state**. The difference shows when the activity happens and the state does not. “Functional tests executed” is true even if half of them failed. In the survey, some lists said only that the tests were executed; others added that they passed [@kopczynska2022, p. 18]. In the text, the difference is two words. In the product, it is the difference between having looked and having seen it work.

This does not condemn every activity line. Sometimes the state cannot be observed, and the activity is the best signal available: “two people reviewed the calculation rule” is worth having because there is no meter for a correct rule. The working rule is to ask for the state whenever it can be seen, and to admit the activity as a stand-in, knowing that it is one.

## One list, three heights
Not everything fits in each item. Measuring performance with real volume on every change of wording is waste; finding out only at release that the bill takes 9 seconds is worse. The answer found in the studies is to have **levels**. The review cited by Kopczyńska and colleagues observed four: story, sprint, release and project [@kopczynska2022, p. 4]. In the neighbouring case of the definition of ready, teams at Cisco created three: story, sprint and release [@power2014].

```svg alt="Three stacked bands: at release, real load, rehearsed rollback and notice to users; in the sprint, it all works together and support answers a question from the text; in the item, tests, review, two seconds and screen reader text; an arrow points down" legenda="Read from the bottom up: whatever is checked most often sits at the base. The arrow says where the team tries to take each line. Example from the fictional co-operative."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="74" y="14" width="312" height="76" rx="10" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="88" y="38" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Done for release</text><text x="88" y="60" font-size="15" fill="#e6edf3" text-anchor="start">real load, rollback rehearsed,</text><text x="88" y="79" font-size="15" fill="#e6edf3" text-anchor="start">notice to the users</text><rect x="52" y="102" width="334" height="76" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="66" y="126" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Done for the sprint</text><text x="66" y="148" font-size="15" fill="#e6edf3" text-anchor="start">it all works together, and support</text><text x="66" y="167" font-size="15" fill="#e6edf3" text-anchor="start">answers a question from the text</text><rect x="30" y="190" width="356" height="76" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="44" y="214" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Done for the item</text><text x="44" y="236" font-size="15" fill="#e6edf3" text-anchor="start">tests, review, 2 seconds,</text><text x="44" y="255" font-size="15" fill="#e6edf3" text-anchor="start">text for screen readers</text><path d="M16 30V250" stroke="#facc15" stroke-width="3"/><path d="M16 262l-7-13h14z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M16 30V250"/></circle><text x="200" y="294" font-size="15" fill="#facc15" text-anchor="middle">the aim: bring the lines down</text></svg>
```

Having levels brings a risk: the word “done” goes back to having three meanings. Two precautions deal with it. Each level gets a name of its own, such as “done for the item” and “done for release”. And what lies between one and the next stays visible, with a size, as in the sum of the 144 hours. The desired movement is always the same: bring lines down from above, until a release stops being an event.

## The ladder of done: one word for each rung
The list answers yes or no about an item. Management asks something else: "where is this?". In the author's practice, the team agrees one word for each rung, and nobody says "done" without saying on which.

| Rung | What is already true | What can still go wrong |
|---|---|---|
| Designed | Someone has reviewed the design | Everything that shows up only in the building |
| Working in test | It runs, with trial data | Volume, real data, permissions |
| Checked by its owner | The area that owns it looked at the result and said yes | What happens day to day |
| In production | People can use it | They may not use it, or not understand it |
| Accepted by its users | Those who use it did what they needed to do | Maintenance and change |

At the solar energy co-operative, the item now meets the team's definition of done. The release is still to come. At the council meeting, Marcos says: “the copy of the bill is live”. Zuleica, who chairs it, picks up her phone and looks for the bill for her own house. It is not there. The new system holds the data of two of the six towns, and hers is not one of them.

Marcos can explain that it was nearly so. He can say that the test environment confused everybody. Both ways out hold some truth. He chooses a third, in three sentences: “Thank you, I put that wrongly. It is in test, with two towns. In production, for all six, on the 22nd, if billing has checked the bills by the 18th.”

The price is visible. The announcement lost its shine, and the council saw the mistake. The price of the other choice would have appeared a month later, when Zuleica heard “done” from any team and picked up her phone to check.

### What each person gains from the vague word
It is worth seeing why it survives. Marcos promised the delivery, and “it is live” ends the chasing. Lia knew about the two towns and kept quiet, because correcting a colleague in front of the council looks disloyal. Zuleica had an interest in hearing the sentence: she would be speaking to the members on Saturday. An imprecise word can serve all three people at once, and that is why nobody mends it.

The agreement changes after that day. Anyone may ask “on which rung?”, and the question does not count as criticism. Lia gains a way of correcting without exposing anyone.

### A famous ladder, and where it creaks
In the 1970s NASA created a scale of technology maturity, still used to decide investments of many millions. Alison Olechowski and colleagues interviewed 19 people from seven organisations that apply it and found 15 difficulties, in three groups: the complexity of the system, planning and review, and the validity of the assessment. Users of the scale named those of **system complexity** as the most critical [@olechowski2020]. We read the abstract.

The lesson for the team is ours. A rung describes one piece. The co-operative's screen was two rungs ahead of the data it shows, and the rung Zuleica felt was that of the data. When several pieces go into the same sentence, what counts is **the rung of the piece furthest behind**, by name. The second lesson comes from the third group: someone has to say who confirms each rung. “Checked by its owner” exists only if the owner said yes, not if the team thought she would.

### Done also means proving what is not there
Some agreements are about absence. The co-operative decided that the printer who produces the paper bills does not receive anybody's date of birth. “We did not ask for that field” proves nothing. The criterion gains a search for the date of birth in the file sent, and the result has to be **zero**.

There is a trap: a search with the wrong name also returns zero. So it first runs on a trial file that **contains** the field, and there it has to find it. Zero in the real file counts only after that. The search is kept and runs on every dispatch, because a field can come back without anyone deciding so.

Whoever asks for this line is often seen as the one who holds things up. Say aloud whom it protects: the member who will never know that the risk existed.

::: exercicio On which rung?
Give the rung of each sentence and what is missing for the next one. (a) “The new report came out right on my computer.” (b) “The screen is published, and in two weeks nobody has opened it.” (c) “Finance has not looked yet, but the numbers match.” Then write how you would correct, in a meeting, a colleague who said “it is done” about sentence (c).
:::
::: solucao
(a) Working in test; the owner's check is missing. (b) In production; it remains to be seen whether it serves anyone, and perhaps to ask why nobody opened it. (c) Working in test, even with matching numbers: the owner has not said yes. A possible correction: “So that I write it down right: it is in test, and when does finance check it?”.

**Marking, from 0 to 5.** Gets the three rungs right (2). In (c), does not confuse being right with having been checked (1). The correction is a question that gives the colleague the chance to complete it (1), and asks for a date (1).
:::

**One step up.** A principal asks for the rung to appear in every team's report in the same words, and accepts that one of them may need an extra rung. A director watches what she does with the word. If she announces outside what she heard inside, she asks first: “may I say this to someone who will try to use it tomorrow?”. And, if only the top rung earns praise, teams will climb the ladder with their mouths. The line per workstream, with milestone and dependency, is in [aula:status].

## Quality requirements: general on the list, specific on the item
Security, privacy, performance and accessibility are the ones most often lost. Behutiye and colleagues cite two findings on why: teams have trouble writing the definition of done for quality requirements, and part of the trouble comes from not understanding them well [@behutiye2020, p. 2]. Felipe Ramos, in the doctoral thesis he defended in Campina Grande, starts from the same diagnosis: agile practices tend to leave non-functional requirements to the last stages, and putting them in the definition of done still leaves it to the team to **find out which they are** [@ramos2019, p. 5].

Recent work by researchers at CEFET in Minas Gerais, Brazil, and the Polytechnic Institute of Bragança, Portugal, shows a concrete path. The group took a public application security standard, OWASP ASVS, at its most basic level, with 128 requirements. One security specialist and one software engineering specialist classified each. Forty-five apply to the whole increment and went into the definition of done. Eighty-three only make sense for certain items, such as password rules, and become acceptance criteria when the item deals with them [@dalpra2025, p. 8-9].

The separation is the most useful contribution. Whoever puts all 128 on the general list creates a form that nobody reads. Whoever puts none on it hopes that somebody remembers. The question that separates them is short: **does this requirement apply even to a change of wording?** If so, general list, preferably checked by a program. If not, it becomes a question for the moment when the item is written.

::: limite One case, assessed by those who proposed it
The study applied the proposal to ten stories of one system, and it was assessed by its creators. Forty-five general lines are still a lot for human hands: the authors rely on automated penetration tests to check them [@dalpra2025, p. 9].
:::

## Who writes it, who changes it and who is left out
Under the guide, the organisation's standard is a compulsory floor; where there is none, the whole team creates its own. In reported practice, the development team takes part in 107 of the 137 projects, the product person in 77, the Scrum Master in 56, architecture in 24 and customers in 10 [@kopczynska2022, p. 14].

It is the reverse of those numbers that matters. In 22% of the projects the list was created **without** the people who develop. In 26 of them it was not even written down. In 15 it was never updated, while 72 change it only when a problem appears [@kopczynska2022, p. 14]. A list that is imposed, spoken or frozen in time is a kind of document that fulfils the ceremony and guides nobody.

Who should be in the room and rarely is? Support, which knows which faults come back. Whoever runs the system in the small hours. Somebody who uses assistive technology. The legal team, for the lines the law requires. They do not need to write the list: they need to be heard once a quarter on one question: *what reached you “done” and was not?*

On the organisation's standard, our rule of thumb is: **few lines, only those that protect people outside the team, and all of them checkable by a program or with a checking service already on offer**. Problems with a universal list appeared in 71% of the projects surveyed [@kopczynska2022, p. 23]. A corporate line that gives an order without the means shifts the cost and calls it quality.

## Several teams, one product, one list
The guide has a requirement that is often read in a hurry: if several teams work on the same product, they must define the same definition of done **together**, and comply with it [@guia2020]. The reason is the sum. One team's increment joins another's, and the user receives both. If one tests the rollback and the other does not, the whole product has no tested rollback.

The property is a hard one: in a conjunction, the whole inherits the weakest line. Three teams with ten-line lists, each leaving out a different line, together deliver a product that guarantees at most the seven lines in common. Nobody notices by looking at their own board.

The rule does not force everybody onto the **same entire list**. A team may have extra lines. What has to be equal is the minimum promised to whoever receives the sum. When teams look after different products, different lists are a sign of health, and copying the neighbour's is only the quick route to lines nobody understands.

## Ready to start: conversation or turnstile?
The first pass said that Scrum does not ask for a definition of ready. Many teams create one, and the evidence on it is small and interesting.

Mark van der Meer interviewed 14 people from Scrum teams, in fields such as public transport, education and security, for the master's dissertation he defended in Utrecht. The most curious gain was social. A product person said that, with the criteria in view, junior developers began to point out problems they used to leave to the seniors [@vandermeer2024, p. 18]. The written criterion gave those with less power a reason that was not an opinion.

The same study shows the risk. One participant said they hardly used the definition of done any more, because the definition of ready already forced everything to be broken into tasks before starting. Another summed up their definition of done as the product person's satisfaction [@vandermeer2024, p. 18]. Notice the shift: the demand moved from the result to the entrance. The team becomes strict about what it does not know yet and lenient about what it has already done.

One plain criterion separates the two uses. If an incomplete item produces a **conversation** the same day, the list of ready is helping. If it produces a **return to sender**, it has become a turnstile, and the learning that only comes from doing has been pushed ahead of the doing. Teams that receive work from outside, with little access to whoever asked for it, have more reason to use one.

## What the machine checks, and what stays with people
Automating is the best investment a list can receive, because it raises the $d$ in the formula and ends the argument. But a program's green light has a reach, and it is almost never written down.

Vigo, Brown and Conway tested six automated accessibility tools against the WCAG 2.0 guidelines. The tools covered at most half of the criteria. Their ability to find the violations that existed ranged from 14% to 38%, and the ones that found more were also wrong more often. Their conclusion, in practical terms: relying on the tool alone leaves one in two criteria not even analysed and, of those analysed, catches about four in ten [@vigo2013].

```svg alt="Ten squares stand for ten violated criteria: two caught by the tool, three analysed but missed and five never analysed" legenda="Imagine ten violated criteria on a page. With the proportion summed up by the 2013 study, the tool analyses five and catches two."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="16" y="50" width="32" height="44" rx="6" fill="#34d399"/><path d="M24 72l6 8l11-16" fill="none" stroke="#0f1419" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="50" width="32" height="44" rx="6" fill="#34d399"/><path d="M61 72l6 8l11-16" fill="none" stroke="#0f1419" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="90" y="50" width="32" height="44" rx="6" fill="#facc15"/><text x="106" y="79" font-size="20" fill="#0f1419" text-anchor="middle" font-weight="700">?</text><rect x="127" y="50" width="32" height="44" rx="6" fill="#facc15"/><text x="143" y="79" font-size="20" fill="#0f1419" text-anchor="middle" font-weight="700">?</text><rect x="164" y="50" width="32" height="44" rx="6" fill="#facc15"/><text x="180" y="79" font-size="20" fill="#0f1419" text-anchor="middle" font-weight="700">?</text><rect x="201" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="217" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="238" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="254" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="275" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="291" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="312" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="328" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="349" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="365" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><path d="M16 38V30H196V38" fill="none" stroke="#e6edf3" stroke-width="2"/><path d="M201 38V30H381V38" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="106" y="20" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">the tool analyses</text><text x="291" y="20" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">never analyses</text><rect x="24" y="110" width="20" height="20" rx="4" fill="#34d399" stroke="#94a3b8"/><text x="56" y="126" font-size="15" fill="#e6edf3" text-anchor="start">caught: 2</text><rect x="24" y="144" width="20" height="20" rx="4" fill="#facc15" stroke="#94a3b8"/><text x="56" y="160" font-size="15" fill="#e6edf3" text-anchor="start">analysed and missed: 3</text><rect x="24" y="178" width="20" height="20" rx="4" fill="#334155" stroke="#94a3b8"/><text x="56" y="194" font-size="15" fill="#e6edf3" text-anchor="start">out of reach: 5</text><text x="200" y="236" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">people using the page meet the other 8</text></svg>
```

The tools are from 2013 and have improved; today's proportion is different, and we did not measure it. The shape of the problem remains. The W3C's own material warns that testing the criteria combines machine and human evaluation. And it adds the statement every team should pin next to its list: content may satisfy **all** the criteria and still not be usable by people with certain disabilities, which is why it also recommends usability testing [@w3cconformidade].

Translated to the whole list: **done is the floor of trust, not the ceiling of quality**. Beside each automated line, write what it does *not* see. “Checks contrast and that alternative text is present; does not check whether the text makes sense.” It is half a line more, and it stops a green symbol from answering a question nobody asked.

# quebre
## Queensland: when the item does not reach the line, move the line
In March 2010, the public health service of the state of Queensland, Australia, replaced the payroll of about 78,000 people. It was the seventh date set; the previous six had been missed. Some people were not paid, some were paid wrongly and some were paid after they had left [@charette2010queensland].

The report of the state's Auditor-General, quoted at length by IEEE Spectrum, tells what happened to the criteria. Defects were classed in four severities, from 1, which stops everything, to 4, cosmetic. During the third round of acceptance testing, on 9 July 2009, the project board **revised the severity definitions**. Several severity 2 defects became severity 3. The exit criterion for the next round changed too: no severity 1 defects, and a management plan for the rest. The auditor records that the changes had a significant effect on allowing the project to pass [@charette2010queensland].

```svg alt="Two panels with the same eight dots; on the left, six sit above the line and block the release; on the right the line has moved up and only two remain above it" legenda="Compare the panels. The dots are the same in both; only the line moved. Schematic drawing: the source does not say how many defects changed class."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="10" y="36" width="184" height="180" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="102" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">before</text><circle cx="50" cy="60" r="8" fill="#fb8b8b"/><path d="M46 56l8 8M54 56l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="120" cy="72" r="8" fill="#fb8b8b"/><path d="M116 68l8 8M124 68l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="84" cy="112" r="8" fill="#fb8b8b"/><path d="M80 108l8 8M88 108l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="150" cy="126" r="8" fill="#fb8b8b"/><path d="M146 122l8 8M154 122l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="50" cy="140" r="8" fill="#fb8b8b"/><path d="M46 136l8 8M54 136l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="110" cy="152" r="8" fill="#fb8b8b"/><path d="M106 148l8 8M114 148l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="160" cy="188" r="8" fill="#94a3b8"/><circle cx="70" cy="190" r="8" fill="#94a3b8"/><path d="M16 166H188" stroke="#facc15" stroke-width="4"/><rect x="206" y="36" width="184" height="180" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="298" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">after the revision</text><circle cx="246" cy="60" r="8" fill="#fb8b8b"/><path d="M242 56l8 8M250 56l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="316" cy="72" r="8" fill="#fb8b8b"/><path d="M312 68l8 8M320 68l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="280" cy="112" r="8" fill="#94a3b8"/><circle cx="346" cy="126" r="8" fill="#94a3b8"/><circle cx="246" cy="140" r="8" fill="#94a3b8"/><circle cx="306" cy="152" r="8" fill="#94a3b8"/><circle cx="356" cy="188" r="8" fill="#94a3b8"/><circle cx="266" cy="190" r="8" fill="#94a3b8"/><path d="M212 94H384" stroke="#facc15" stroke-width="4"/><text x="102" y="240" font-size="15" fill="#fb8b8b" text-anchor="middle">6 block release</text><text x="298" y="240" font-size="15" fill="#34d399" text-anchor="middle">2 block release</text><text x="200" y="268" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">same defects; the line moved up</text></svg>
```

Now tell the case from the board's side. They judged that several of those defects had an acceptable workaround and would not produce wrong pay. Carrying on with the old system, no longer supported by its vendor, was a risk as well, and people judged it to be the greater one. The contracted company declared that the project had been a success [@charette2010queensland]. Nobody needed to lie. Reclassifying a defect with care is even a good habit.

The flaw lies in the **timing** and the **direction**. The line moved after the result was known, by those who needed the result, in the direction that improved it. Any one of those three things is common. The three together are the alarm. A one-line rule follows: a change to the definition of done applies to the **next** item, never to the one being judged. If this item has to go out, the name of the act is exception.

## Phoenix: when everyone knows and nobody writes it down
In February and April 2016, the federal government of Canada put into use a pay system called Phoenix. By June 2017 there were 494,500 pay requests outstanding, and the errors, over and under, came to 520 million Canadian dollars [@canada2018].

The public accounts committee of the House of Commons gathered the findings of the audit. Read as a definition of done, they make a list of almost everything that can go wrong with one:

- the department had identified 984 necessary functions; of 111 examined by the audit, 30 had been **removed or deferred**, among them retroactive pay;
- of the remaining 81, 20% did not pass testing before going into use, and those that failed **were not tested again**;
- the pilot with one department was **cancelled** because there were serious defects and no time to reschedule it;
- the external readiness review was carried out with questions and interviewees approved by **those under review**;
- another external report, which named as a critical risk the failure to pay people correctly, arrived less than two weeks before the first wave and was not considered;
- the decision to go ahead **was not documented**, contrary to what the project itself required [@canada2018].

The audit concluded that the weaknesses were serious enough that the system should not have been put into use, and that the project's leadership gave priority to schedule and budget [@canada2018].

Why not wait? The report offers a human clue. A representative of the supplier said she was told that delay was impossible, because the people who processed pay by hand had already been given notice [@canada2018]. The way back had been closed before anybody knew whether the way forward worked. It is the deepest flaw in the case: **a definition of done only has force if “no” is an answer the organisation can afford**. When switching off the old system, letting the team go or announcing the date comes before the check, the list has already been decided.

::: limite What the two cases do not prove
They are two failures chosen because they were audited. Projects that ignored the list and turned out well do not become reports. The cases show possible **mechanisms**, not how often they occur. And neither was a Scrum team: the transfer to your list is ours.
:::

## The drug that met the criterion and tripled the deaths
So far, the list was right and was worked around. There is a harder failure: the list is met and the result gets worse. Medicine has the classic case.

Arrhythmia after a heart attack is a known risk factor for sudden death. Two drugs, encainide and flecainide, suppressed arrhythmias very well. It seemed so clear that they would save lives that, in the United States alone, between 250,000 and 500,000 people a year were receiving them, and many doctors thought it unethical to deny them to a comparison group. A controlled trial went to check. The drugs suppressed arrhythmias, as promised, and **tripled** the death rate [@fleming2005, p. 70].

Suppressing arrhythmia was a **surrogate endpoint**: something measured early and cheaply in place of what matters and takes time. Thomas Fleming explains why the surrogate misleads. It may not be on the path that leads to the result. And the treatment may have effects on the side that the surrogate does not see [@fleming2005, p. 70].

Almost every line in a definition of done is a surrogate endpoint. Test coverage stands in for “it will rarely fail”. An approved review stands in for “somebody understood and agreed”. Opening time in the laboratory stands in for “people do not give up”. Two questions from the medical case serve for each one. What can this measure improve **without** the result improving? And what harm does it fail to see?

Coverage has an answer that has been studied. Laura Inozemtseva and Reid Holmes generated 31,000 test suites for five large Java programs. Once the size of the suite was discounted, the relationship between coverage and the ability to find faults was low to moderate. The authors' recommendation is to use coverage to find poorly tested parts, and **not** as a quality target [@inozemtseva2014, p. 1]. Many teams do the opposite: they put “80% coverage” on the list and stop looking at the other 20%.

## Charging for what is measured draws effort from what is not
Why can a good line make the whole worse? Bengt Holmström and Paul Milgrom gave the answer in 1991, with the example of teachers paid by their pupils' test scores. The critics' fear was that curiosity and writing, which the test does not measure, would lose ground to drilling [@holmstrom1991, p. 25]. Their model shows that the fear is well founded when tasks compete for the same attention, and that paying a fixed wage, with no bonus, may be the best choice [@holmstrom1991, p. 26]. A small version fits here.

::: teorema One attention, partial reward
A person divides attention between two dimensions of the work, $t_1 \ge 0$, which the list measures, and $t_2 \ge 0$, which it does not. The strain $C(t_1 + t_2)$ depends only on the total. Recognition is $\alpha t_1$, with $\alpha > 0$, and the person has no other gain from $t_2$. Then, in any optimal choice, $t_2 = 0$.
:::
::: demonstracao
Suppose an optimal choice with $t_2 > 0$. Move all of that attention to the first dimension: $t_1' = t_1 + t_2$ and $t_2' = 0$. The total is the same, so the strain is the same. Recognition rises by $\alpha t_2 > 0$. The new choice is better, which contradicts the hypothesis.
:::

The strong hypothesis is the last one: “no other gain from $t_2$”. Real people have pride, friendship and a sense of duty, and that is what holds up unmeasured quality in almost every team. The model shows what happens when the organisation **acts as if** only the list mattered. The list comes to be met to the letter and the rest disappears, without anybody having disobeyed.

Three defences follow. Do not turn the list into a bonus, a personal target or a comparison between teams. Keep an open question at the review: “what does the list miss that worries us?”. And when two dimensions compete for the same attention, measure both or neither.

## Telling the truth has a price, and the liars' club is rational
Go back to the 90% syndrome. Ford and Sterman went into the field and found weekly meetings, at a large defence company, known among participants as the liars' club. Each leader hid their own delay and waited for somebody else to confess first [@fordsterman1999, p. 19].

They insist that these are not bad people. Whoever reveals rework pays on the spot. Whoever hides it gains time, and may solve the problem during other people's delay. For each person, hiding is reasonable; for the project, it is disastrous. In the simulation of the chip project, hiding everything that was discovered gave the **appearance** of faster progress for most of the original schedule, and in the end cost 11 weeks more than hiding nothing [@fordsterman1999, p. 22].

The definition of done attacks the problem from the side of measurement: with yes or no, there is less room for “almost”. It does not attack the price of telling. If the first “not done” of the month ends in a telling-off, the list teaches people to write yes. A “no” that arrives early has to be received as good work, and whoever runs the meeting decides that, with the face they make. The subject continues in [aula:segpsico].

## When an agent does the delivering, the unwritten part shows
Programs that write code have given this subject a new laboratory. METR, a group that measures the capabilities of these systems, gave 18 real tasks from two open-source projects to an agent from 2025. The tests written by the projects' maintainers passed 38% of the attempts, with a margin of 19 points either way. Then people reviewed 15 of the contributions by hand. **None** could be merged as it stood. The faults ranged from insufficient tests and documentation to formatting and code quality [@metr2025].

In 2026 the group repeated the question with more care. Four active maintainers judged 296 contributions from agents, without knowing which were human. Roughly half of those that passed the automated tests would not be accepted. The most instructive detail is the control: the maintainers also received 47 human contributions that **had in fact** been accepted in the past, and approved only 68% of them [@metr2026].

Both halves of the result matter. The first says that the automated test is one line, not the list. The second says that human judgement, which looked like the reference standard, varies too: the same change may pass one day and not another. It is Brajnik again, now with programmers.

The consequence is practical and holds with or without agents. An experienced team carries half of its definition of done in its head: how to name things, where to put the test, when to tell support. Insiders meet it without being asked. Whoever comes from outside, person or program, meets only what is written. If an agent's contributions keep coming back for the same reason, there is a line missing, and it was missing for the person hired last month too.

::: limite What these numbers measure
The agents could not respond to the review and try again, as a person would; METR warns that it is not measuring a fundamental limit [@metr2026]. There are few projects, all of them open, and the systems change fast. Keep the shape of the result, and check the numbers when you come to use them.
:::

## The most common defects, by frequency and by damage
| Problem reported | Appeared in | Significant damage in |
|---|---|---|
| Implementing the line is difficult or slow | 77% | 33% |
| People understand the list in different ways | 76% | 40% |
| Verifying the line is difficult or slow | 75% | 27% |
| Imprecise lines | 70% | 47% |
| Lines impossible to verify | 65% | 30% |
| List too long | 61% | 43% |
| The team does not care about the list | 59% | 43% |
| List not written down | 47% | 48% |

The numbers are perceptions of the same 137 respondents, as percentages of projects [@kopczynska2022, p. 23]. Two readings. The most frequent problems, those of cost, are among the least damaging: doing things well does take work. The most damaging are those of **wording** and **recording**, and they are the cheapest to fix. Writing the list down and rewriting three vague lines fits in an afternoon.

The study also found that complaints about cost go **along with** several benefits, while neglect of the list goes against quality [@kopczynska2022, p. 23]. These are weak to moderate correlations, with no direction of cause. Even so, be wary of a list that nobody finds laborious.

## Who loses when the list becomes a weapon
**Whoever is at the end of the queue.** If testing and documenting belong to another team, “done” comes to mean “off my desk”, and the leftovers pile up with those who have least voice to refuse.

**Whoever has recently arrived.** A forty-line list, with no reason beside each line, is an exam that only veterans can sit. Write the why of each line: one sentence is enough, and it teaches.

**Whoever is always the exception.** When the same line is waived sprint after sprint, look at whom it protected. Accessibility, translation and support for old devices are frequent candidates. A repeated exception is a decision about people, taken in silence.

**Whoever does the checking.** Failing a colleague's item on a Friday has a personal cost. Leave what you can to the machine, take turns, and make the failure speak of the line, not of the person.

## A well-made exception is a short document
Sometimes releasing without meeting the list is the right decision. An urgent security fix may go out without its help text. What protects the team is the form. NASA treats the waiving of a software requirement as a formal process. The request says which requirement, why, with what risk and what mitigation; whoever answers for the project accepts the risk; and when there is a risk to people's safety, **those who will bear it**, or whoever officially speaks for them, must agree [@nasa126].

The last demand deserves copying at any scale. In ordinary software, whoever accepts the risk is usually whoever gains from the deadline, and whoever bears it never finds out. Hence the five-field model, which fits on a card:

1. **Line not met**, with today's measurement.
2. **Who is affected**, and how they will be told.
3. **Who accepts**, by name, with the authority to do so.
4. **Date** when the line applies again, and what happens if the date passes.
5. **Way back**: how to undo it, and how quickly.

If a line gathers three exceptions in a row, it is not working as a rule. Change the line openly, for the future, or remove what prevents it from being met. The record of the debt that remains is in [aula:dividaregistro].

## When not to use a definition of done
**In an experiment that will be thrown away.** A prototype to learn whether anybody wants the feature needs a question and a disposal date. The full list delays the answer. The danger is the prototype turning into the product: put the date in its name.

**In an emergency, during the emergency.** With the system down, the criterion is to restore it. The list applies again to the permanent fix.

**In place of judgement.** If the doubt is whether something is worth building, the list does not help: a useless item can meet all four lines. That conversation is about value, and it is in [aula:valor].

**As the sole clause of a contract.** “Payment is released when the definition of done is met” invites both sides to fight over the list instead of improving it. If it goes into the contract, agree as well who checks, how soon and how the list changes. The legal wording belongs to those qualified to write it.

# agora
## For Monday: the list on one sheet, with the reason beside it
The sheet below belongs to the fictional co-operative, filled in. Copy the **form**. The lines have to come from your product.

| Line | How it is checked | Why it exists | Since |
|---|---|---|---|
| No test fails | Program, on every change | A bill went out with the wrong amount | March |
| No serious security flaw open | Program, every day; “serious” is defined on sheet 2 | We hold consumption data from people's homes | March |
| The bill opens within 2 seconds, entry-level phone, 24 months of history | Program, on every release | Support heard “it froze” every Monday | May |
| Every screen has text for screen readers, and a person listened to the whole flow | Program and person | Three members could not download their bill | June |

Below the table, three short blocks. **Not checked yet**: load test with 40,000 bills, for lack of an environment; Davi is negotiating it until August. **Open exceptions**: none. **How it changes**: anybody proposes, the team decides at the retrospective, and the change applies to the next item.

The third column looks like decoration and is the one that protects most. A line with a reason and a date can be discussed with respect. A line of unknown origin can only be obeyed or ignored.

## An hour to create the first list
1. **Ten minutes, defects.** Each person writes two recent cases in which something “done” was not. Include support.
2. **Ten minutes, group.** Which condition, if checked, would have caught each case?
3. **Fifteen minutes, choose four.** Prefer those that appear in more cases and those that protect people who are not in the room.
4. **Fifteen minutes, write with the five parts.** Object, property, limit, condition and check.
5. **Ten minutes, test.** Two people check a real item, in silence. Where they disagree, rewrite.

Four lines sound like few. A team that meets four on every item is ahead of one with twenty-four on the wall. Add a line when a problem asks for it, and ask that each new line come with a proposal for how to check it.

## Exercises
::: exercicio 1. Basic: state, activity or effort?
Classify and, if it is not a state, rewrite: (a) “we spent 30 hours on tests”; (b) “the calculation tests pass on the version that will go live”; (c) “the help text was written”; (d) “the review was done”.
:::
::: solucao
(a) Effort. It says nothing about the product. Rewrite: “every tariff calculation has an example checked against the official table, and it passes”. (b) State, and well written: it says what passes and where. (c) Activity. Rewrite: “somebody from support answers the question using only the text”. (d) Activity. It may stay as a stand-in, with a limit and a record: “a person who did not write the change approved it, and the approval is on the change”. There is no way to observe directly that “somebody understood”.
:::
::: exercicio 2. Basic: the weakest line
Three teams look after the same app. Team A meets lines 1, 2, 3 and 5. B meets 1, 2, 4 and 5. C meets 1, 3, 4 and 5. Which lines does the whole product guarantee? What would you propose?
:::
::: solucao
Only lines 1 and 5, the intersection. Each team meets four out of five and thinks it is doing well; together they guarantee two. The proposal: the three choose the common minimum together, starting with lines 2, 3 and 4, each already met by two teams that can help the third. Swapping who teaches whom tends to be faster than issuing a rule.
:::
::: exercicio 3. Intermediate: the pass mark
A company uses 16 criteria of equal weight and releases at 95%. (a) How many failures get through? (b) The company wants to add criteria and keep the mark. At how many criteria does the first failure start to get through? (c) One criterion now weighs 4%, and the mark is still 95%. What changes?
:::
::: solucao
(a) $16 \cdot 0.05 = 0.8$, so no failure gets through: the best score with one failure is 93.75%. (b) When $n \cdot 0.05 \ge 1$, that is, $n = 20$. With 20 criteria, one failure gives exactly 95% and passes. (c) Now $1 - w_{\min} = 96\%$, above the mark. A failure on that criterion gives 96% and passes. The light criterion has become optional without anybody saying so. The way out is to drop the score for deciding, and use the count of failures only to follow progress.
:::
::: exercicio 4. Intermediate: is the line worth it?
A line asks for a rehearsal of rolling back to the previous version. It costs 1 hour per release. In 5% of releases the rollback would not work, and the rehearsal catches 80% of those cases. Fixing it in rehearsal takes 3 hours. Finding out in an emergency costs 40 hours. (a) Does the line pay for itself? (b) From what frequency? (c) The last failure was 50 releases ago. Does that change the conclusion?
:::
::: solucao
(a) $0.05 \cdot 0.8 \cdot (40 - 3) = 1.48$ hours of expected gain against 1 hour of cost. It pays, narrowly. (b) $q > 1/(0.8 \cdot 37) \approx 3.4\%$. (c) With 50 silent releases, the limit is $1 - 0.05^{1/50} \approx 5.8\%$, so 5% is still compatible with what was seen. The silence does not bring the line down. What weighs more is that a sum of averages hides the worst case: forty hours off the air may be unbearable even if rare. If the rehearsal can be automated, $c$ falls to minutes and the argument is over.
:::
::: exercicio 5. Advanced: the word done, with faults that travel together
In the model from the practical part, with $n = 10$, $q = 0.1$ and $d = 0.7$, 72% of the items declared done are in order. Now suppose two kinds of week. In half of them, calm ones, $q = 0.02$. In the other half, rushed ones, $q = 0.18$. The average of $q$ is still 0.1. Work out the share in order again and explain the difference.
:::
::: solucao
In a calm week, the chance of being in order is $0.98^{10} \approx 0.817$ and of being declared done is $0.986^{10} \approx 0.868$. In a rushed one, $0.82^{10} \approx 0.137$ and $0.874^{10} \approx 0.260$. Adding the halves: in order, $0.477$; declared done, $0.564$. The ratio is about 0.85, above 0.72.

Faults concentrate in bad weeks, and many items from those weeks are held back. What gets through comes more from the good weeks. The useful information is inside the average: among items declared done in rushed weeks, only $0.137/0.260 \approx 53\%$ are in order, against 94% in calm ones. The word “done” is worth little more than half as much exactly when there is a rush. A team that knows this strengthens the checking in the rushed week, which is when it is usually dropped.
:::
::: exercicio 6. Advanced: read the survey like a reviewer
A talk claims: “science has proved that 93% of projects improve with a definition of done”. Point out four problems and write the sentence the study supports.
:::
::: solucao
(1) The 93% are people who **considered** the practice valuable, not projects that improved. (2) There was no comparison with projects without the list; the study did not look for a cause. (3) The respondents came from agile groups, and half of those who started did not finish; whoever stayed tends to like the subject. (4) The question was about a project in which the list **was used**, which leaves out those who abandoned it.

Supported sentence: “in a 2020 survey of 137 practitioners recruited mostly from agile groups, 93% considered the definition of done valuable in the project they described; more than 45% reported each of the 19 problems asked about” [@kopczynska2022]. It is less rousing, and still a good reason to experiment.
:::
::: exercicio 7. Qualifying level: the hospital that wants to release on Monday
**The case, fictional.** Vila Aurora Hospital is going to replace its drug prescription system. The definition of done for release has twelve lines. On Friday, the facts are these:

- nine lines are met;
- line 4 requires the allergy alert to appear on every prescription; it fails when the allergy was typed as an abbreviation, which happens in about 3% of patient records;
- line 7 requires everyone in nursing to be trained; the night shift, 38 people, has not been;
- line 11 requires reading by screen reader; it was not tested, and the manager says that “nobody here uses one”;
- the contract for the old system ends on Tuesday; renewal costs R\$ 90,000 for three months, and the supplier will sign until Monday;
- the board proposes reclassifying line 4 as an “improvement”, since nursing checks the wristband;
- a pharmacist has written that the workaround depends on whoever is most tired;
- the company building the system reports “94% readiness”.

Write an opinion of up to one page: what is at stake, what to do on Friday and what to change in the list. Treat the board's proposal fairly.
:::
::: solucao
**What a good opinion recognises.** The 94% does not help: it is a mark for the journey, and this is a question at the door. The three unmet lines are different in kind and call for different answers.

**Line 4** is the most serious. Three per cent sounds small, but the possible harm is an allergic reaction, and the failure is silent: nobody sees the alert that did not appear. Reclassifying it now repeats Queensland: a line moved after the result, by those who need it. The board's argument has a good part, that another barrier exists. The pharmacist answers it: the barrier fails at the very moment when the risk grows.

**Line 7** is no calendar detail. Releasing with an untrained night shift concentrates the risk on those with least support nearby.

**Line 11** is badly defended. “Nobody here uses one” may be true, or it may be that nobody asked, or that the person was not hired. There may also be a legal obligation to check with the legal team. Even so, it does not carry the same clinical weight, and may be an exception with a date.

**Defensible answer A: postpone.** Renew for three months, fix the reading of abbreviations, train the night shift and release ward by ward. The cost is R\$ 90,000 and the wear on people. The defence: it is the price of being able to say no, and the offer expires on Monday, so the decision is today.

**Defensible answer B: release in part.** One ward, days only, with the trained staff, and the old system kept in the others, which **also** requires the renewal. A manual review of every record on that ward for abbreviations before starting. The defence: you learn at lower risk.

**Weak answer.** Release everything with “extra care”. Extra care has no owner, no measure and no date.

**On the list.** Line 4 should say what data the alert is tested with, abbreviations included. Line 7 should say “all shifts”. A rule goes in: nobody changes a line while an item is being judged. And a question for the next project: why did the old contract end **before** we knew whether the new system would do?

**Marking criteria, 10 points.** Separates a score from a decision (1). Distinguishes the nature of the three lines (2). Treats the reclassification with the argument for and against (2). Notices that the partial option also requires the old contract (1). Says who accepts which risk and who bears it (2). Proposes a change to the list for the future, not for this item (1). Names what is unknown, such as the true frequency of abbreviations and who uses assistive technology (1). Loses 2 points for blaming a person. A real clinical decision needs the hospital's own qualified leads; the exercise trains the reasoning.
:::

## A research project that fits in a semester
**Question.** Does rewriting vague lines with the five parts increase agreement between the people who check?

**Method.** Gather real lists from six to ten teams, with permission and without personal data. Choose twenty lines that depend on judgement. Rewrite each with the five parts. Prepare ten items from a test system. Randomly assign forty participants to two groups: one checks with the original lines, the other with the rewritten ones. Nobody talks.

**Measure.** Agreement per line, with chance discounted, time spent, and accuracy against an answer key made beforehand by three specialists.

**Analysis.** Compare line by line, with a model that takes into account that the same person answers many times and that some lines are harder than others. Publish the plan before collecting data.

**Threats.** The rewritten line may be longer, and the gain may come from reading time: measure the time. The key may carry the bias of whoever did the rewriting: keep those people apart. The rewritten line may agree more and protect **less**, because it has become narrow: ask a third group to list the risks each version leaves out. That last result, if it appears, is the most interesting one. Check with your institution whether the study needs ethics approval.

# lembrar
## What is in dispute today
::: debate Should the list be strict or allow degrees?
**For strictness.** Whoever depends on the team needs a word with a single meaning. Allowing “almost” opens a negotiation item by item, won by whoever is in a hurry. Queensland and Phoenix show where the negotiation goes under pressure.

**For degrees.** A rule that only says no hides progress, as Anand showed with the United Nations index [@anand2018]. It also encourages lists that are too short: afraid of getting stuck, the team does not write down what worries it.

**Where each side is right.** Degrees serve those who do the work; yes or no serves those who receive it. The conflict disappears when both numbers exist under different names. It comes back when somebody asks for “a single indicator”.
:::
::: debate One standard for the whole organisation?
**In favour.** Legal and security requirements cannot depend on each team's memory. People who move between teams learn it only once. The guide gives the organisation's standard the force of a floor [@guia2020].

**Against.** Defining a universal list was a problem in 71% of the projects surveyed, with significant damage in 40% [@kopczynska2022, p. 23]. A rule made far away is cheap for its author and expensive for whoever complies. As Kaplow would point out, a general rule takes in cases it should not and leaves out others it should [@kaplow1992].

**Where each side is right.** The standard wins when the requirement is the same for everybody and comes with the means to meet it. Autonomy wins in all the rest. The practical question for each corporate line: has whoever proposed it already met it on a real item?
:::

## Three open problems, and how to investigate them
::: aberto Does the definition of done improve the product, and by how much?
Kopczyńska and colleagues end by asking for finer studies of when the benefits appear and how to create an effective list [@kopczynska2022, p. 24]. In this search we did not find a study comparing defects with and without the practice. **Possible method:** staggered adoption in twenty teams of one organisation, in random order, counting problems reported by users before and after. **Threat:** the list also changes what gets *called* a defect, so the measure has to come from outside the team.
:::
::: aberto How much of the list fits in a program without losing what matters?
Accessibility tools saw half of the criteria [@vigo2013]; automated tests pass changes that maintainers refuse [@metr2026]. What is missing is **which kinds** of line lose most when they become a program. **Possible method:** take lines from real lists, implement the automated version and compare it with the opinions of several people, measuring disagreement among them too. **Threat:** treating the human opinion as the truth, when it approves only 68% of what had already been accepted.
:::
::: aberto What turns an exception into the rule?
We know how to tell cases, like those in this text, and know little about frequency. **Question:** after a line is first waived, does the chance of a second waiver rise? **Data:** exception records from companies that keep them, with date, line, who accepted and when it closed. **Method:** analysis of the time to the next waiver, by line and by team. **Threat:** there are records only where somebody records, and the most relaxed teams stay invisible.
:::

## What would make this lesson change its conclusion
The lesson argues for few lines, all of them checkable, with an all-or-nothing verdict. Three results would make it retreat.

A study with a comparison showing that long lists, even badly checked, reduce the problems reported by users. In that case the value would lie in **reminding**, and the demand for checking would lose force.

Evidence that the strict verdict makes people hide more than a verdict with degrees. The logic of Ford and Sterman allows for the possibility: the dearer the “no”, the greater the incentive to stay silent.

And a demonstration that rewriting lines to increase agreement narrows them to the point of letting through what judgement used to catch. The encainide case already warns that measuring the wrong thing well is worse than measuring the right thing badly.

## To keep
- Done speaks of the state of the product. Hours and activities are something else.
- “All” and “90%” are the same rule with nine criteria, and stop being so with ten.
- The line moves for the next item. For this one, the name is exception, with who accepts, who bears the risk, a date and a way back.
- Every line is a stand-in for what matters. Write what it does not see.
- The list is only worth having if the organisation can afford a “no”.
